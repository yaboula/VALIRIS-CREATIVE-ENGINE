const fs = require('node:fs/promises');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const name = (process.argv[2] || `gesture-${Date.now()}`).replace(/[^a-zA-Z0-9_-]/g, '-');
const OUT = path.join(ROOT, 'evidence/pulso/reconstruction-01', name);
const mode = process.argv[3] || 'synthetic';
(async () => {
  await fs.mkdir(OUT);
  const app = await fs.readFile(path.join(__dirname, 'app.js')); await fs.writeFile(path.join(OUT, 'app.js'), app);
  const server = http.createServer(async (req, res) => {
    const file = path.join(__dirname, new URL(req.url, 'http://local').pathname === '/' ? 'index.html' : new URL(req.url, 'http://local').pathname);
    try { const bytes = await fs.readFile(file); res.setHeader('content-type', path.extname(file) === '.css' ? 'text/css' : path.extname(file) === '.html' ? 'text/html' : 'text/javascript'); res.end(bytes); } catch { res.writeHead(404); res.end(); }
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const browser = await chromium.launch({ executablePath: '/tmp/chromium', headless: true });
  const context = await browser.newContext({ viewport: { width: 1440, height: 1100 }, hasTouch: true }); const page = await context.newPage();
  await page.addInitScript(() => {
    window.__events = [];
    for (const type of ['pointerdown', 'pointerup', 'pointercancel', 'lostpointercapture', 'click', 'keydown']) for (const capture of [true, false]) window.addEventListener(type, event => {
      if (!event.target.closest?.('#total-track')) return;
      __events.push({ type, stage: capture ? 'capture' : 'bubble', target: event.target.id, pointerId: event.pointerId, trusted: event.isTrusted, key: event.key, clientX: event.clientX, state: window.PULSO ? PULSO.snapshot() : null });
    }, capture);
  });
  try {
    await page.goto(`http://127.0.0.1:${server.address().port}/`); await page.waitForFunction(() => window.PULSO);
    await page.locator('#more').click(); const before = await page.evaluate(() => PULSO.snapshot());
    await page.locator('#total-handle').scrollIntoViewIfNeeded(); const grip = await page.locator('#total-handle').boundingBox();
    await page.mouse.move(grip.x + 22, grip.y + 22); await page.mouse.down(); const owner = (await page.evaluate(() => PULSO.snapshot())).activePointer;
    await page.mouse.move(grip.x + 82, grip.y + 22, { steps: 4 });
    if (mode === 'escape') await page.keyboard.press('Escape');
    else await page.dispatchEvent('#total-handle', 'pointercancel', { pointerId: owner, pointerType: 'mouse', isPrimary: true });
    const afterCancel = await page.evaluate(() => PULSO.snapshot());
    await page.mouse.up(); const afterUp = await page.evaluate(() => PULSO.snapshot());
    await page.screenshot({ path: path.join(OUT, 'after-release.png'), fullPage: true });
    const report = { revision: 'reconstruction-01', date: new Date().toISOString(), browser: await browser.version(), method: mode === 'escape' ? 'Playwright browser mouse down/move, real keyboard Escape and mouse release; browser-generated trusted events' : 'Playwright mouse sequence plus explicitly synthetic owner pointercancel, followed by mouse release', appSha256: crypto.createHash('sha256').update(app).digest('hex'), before, afterCancel, afterUp, events: await page.evaluate(() => __events) };
    await fs.writeFile(path.join(OUT, 'events.json'), JSON.stringify(report, null, 2));
    console.log(JSON.stringify({ output: OUT, before: before.request, afterCancel: afterCancel.request, afterUp: afterUp.request, events: report.events.map(e => ({ type: e.type, stage: e.stage, target: e.target, trusted: e.trusted, request: e.state?.request })) }, null, 2));
  } finally { await context.close(); await browser.close(); await new Promise(resolve => server.close(resolve)); }
})().catch(error => { console.error(error); process.exitCode = 1; });

const fs = require('node:fs/promises');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const name = (process.argv[2] || `render-${Date.now()}`).replace(/[^a-zA-Z0-9_-]/g, '-');
const OUT = path.join(ROOT, 'evidence/pulso/reconstruction-01', name);
async function server() {
  const instance = http.createServer(async (req, res) => {
    let file = path.resolve(ROOT, '.' + decodeURIComponent(new URL(req.url, 'http://local').pathname));
    if (!file.startsWith(ROOT + path.sep)) { res.writeHead(403); res.end(); return; }
    try {
      if ((await fs.stat(file)).isDirectory()) file = path.join(file, 'index.html');
      const body = await fs.readFile(file);
      res.setHeader('content-type', ({ '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.png': 'image/png' })[path.extname(file)] || 'application/octet-stream');
      res.setHeader('cache-control', 'no-store'); res.end(body);
    } catch { res.writeHead(404); res.end(); }
  });
  await new Promise(resolve => instance.listen(0, '127.0.0.1', resolve));
  return { instance, url: `http://127.0.0.1:${instance.address().port}/cases/pulso/` };
}
(async () => {
  await fs.mkdir(path.dirname(OUT), { recursive: true }); await fs.mkdir(OUT);
  const report = { revision: 'reconstruction-01', startedAt: new Date().toISOString(), errors: [], viewports: [], sourceHashes: {} };
  for (const file of ['index.html', 'style.css', 'app.js', 'domain.mjs', 'initial-state.js']) report.sourceHashes[file] = crypto.createHash('sha256').update(await fs.readFile(path.join(__dirname, file))).digest('hex');
  assert.equal(report.sourceHashes['initial-state.js'], '5a73c206230aeb256c4677ed1ebefb8aea7dc9cbacf2d807089cccb0c2532019');
  const { instance, url } = await server();
  const browser = await chromium.launch({ executablePath: '/tmp/chromium', headless: true });
  report.runtime = { node: process.version, browser: await browser.version(), playwright: require('playwright/package.json').version, server: 'Same Node process; ephemeral loopback port', launch: { executablePath: '/tmp/chromium', headless: true } };
  try {
    for (const [width, height, file] of [[1440, 1100, 'desktop.png'], [390, 844, 'mobile.png'], [320, 740, 'narrow.png']]) {
      const context = await browser.newContext({ viewport: { width, height }, locale: 'es-ES', reducedMotion: 'no-preference', deviceScaleFactor: 1 });
      const page = await context.newPage(); page.on('pageerror', e => report.errors.push(String(e)));
      await page.goto(url); await page.waitForFunction(() => window.PULSO); await page.screenshot({ path: path.join(OUT, file), fullPage: true });
      const geometry = await page.evaluate(() => ({ viewport: innerWidth, document: document.documentElement.scrollWidth, total: document.querySelector('#total-input').value, ready: document.documentElement.dataset.controlsReady }));
      report.viewports.push({ width, height, ...geometry }); assert(geometry.document <= width, JSON.stringify(geometry));
      if (width === 1440) {
        await page.locator('#more').click(); assert.equal((await page.evaluate(() => PULSO.snapshot())).preview.document.g2, 132);
        await page.locator('#adopt').click(); assert.equal((await page.evaluate(() => PULSO.snapshot())).adopted.g2, 132);
        await page.locator('#undo').click(); assert.equal((await page.evaluate(() => PULSO.snapshot())).adopted.g2, 120);
        report.smoke = 'Preview +12, adopt and undo passed through UI.';
      }
      await context.close();
    }
    assert.equal(report.errors.length, 0); report.status = 'passed';
  } catch (error) { report.status = 'failed'; report.failure = String(error); process.exitCode = 1; }
  finally {
    report.finishedAt = new Date().toISOString(); await fs.writeFile(path.join(OUT, 'capture.json'), JSON.stringify(report, null, 2));
    await browser.close(); await new Promise(resolve => instance.close(resolve)); console.log(JSON.stringify({ output: OUT, ...report }, null, 2));
  }
})().catch(error => { console.error(error); process.exitCode = 1; });

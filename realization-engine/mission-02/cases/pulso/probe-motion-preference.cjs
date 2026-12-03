const fs = require('node:fs/promises');
const path = require('node:path');
const http = require('node:http');
const { chromium } = require('playwright');
const mode = process.argv[2] || `sample-${Date.now()}`;
const OUT = path.resolve(__dirname, `../../evidence/pulso/reconstruction-01/motion-preference-${mode}.json`);
(async () => {
  const server = http.createServer(async (req, res) => {
    const file = path.join(__dirname, req.url === '/' ? 'index.html' : req.url);
    try { const bytes = await fs.readFile(file); res.setHeader('content-type', path.extname(file) === '.css' ? 'text/css' : path.extname(file) === '.html' ? 'text/html' : 'text/javascript'); res.end(bytes); } catch { res.writeHead(404); res.end(); }
  }); await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const browser = await chromium.launch({ executablePath: '/tmp/chromium', headless: true });
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 1100 }, reducedMotion: 'reduce' }); const page = await ctx.newPage();
  const report = { date: new Date().toISOString(), browser: await browser.version(), samples: [] };
  await page.addInitScript(() => { window.__mediaEvents = []; const query = matchMedia('(prefers-reduced-motion: reduce)'); query.addEventListener('change', event => __mediaEvents.push({ at: performance.now(), matches: event.matches, hidden: document.hidden })); });
  const sample = async label => report.samples.push({ label, ...await page.evaluate(() => ({ hidden: document.hidden, query: matchMedia('(prefers-reduced-motion: reduce)').matches, state: PULSO.snapshot(), disabled: document.querySelector('#play').disabled, events: __mediaEvents })) });
  try {
    await page.goto(`http://127.0.0.1:${server.address().port}/`); await page.waitForFunction(() => window.PULSO); await page.locator('#next').click(); await sample('initial');
    await page.emulateMedia({ reducedMotion: 'no-preference' }); if (mode !== 'deferred') await sample('immediate no-preference'); await page.waitForTimeout(300); await sample('after 300ms');
    await page.bringToFront(); await page.waitForTimeout(100); await sample('after bringToFront');
    await page.emulateMedia({ reducedMotion: 'reduce' }); await page.waitForTimeout(300); await sample('back to reduce');
    await fs.writeFile(OUT, JSON.stringify(report, null, 2), { flag: 'wx' }); console.log(JSON.stringify(report.samples.map(s => ({ label: s.label, hidden: s.hidden, query: s.query, reduced: s.state.reduced, override: s.state.motionPreference, disabled: s.disabled, events: s.events })), null, 2));
  } finally { await ctx.close(); await browser.close(); await new Promise(resolve => server.close(resolve)); }
})().catch(error => { console.error(error); process.exitCode = 1; });

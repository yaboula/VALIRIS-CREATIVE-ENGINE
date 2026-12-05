const fs = require('node:fs/promises');
const path = require('node:path');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const { observe, observationOutput } = require('../../scripts/browser.cjs');
const ROOT = path.resolve(__dirname, '../..');
const name = (process.argv[2] || `render-${Date.now()}`).replace(/[^a-zA-Z0-9_-]/g, '-');
const OUT = observationOutput(name);
(async () => {
  await fs.mkdir(path.dirname(OUT), {recursive:true}); await fs.mkdir(OUT);
  const report = { revision: '0.1.0-rc.2' , startedAt: new Date().toISOString(), errors: [], viewports: [], sourceHashes: {} };
  for (const file of ['index.html', 'style.css', 'app.js', 'domain.mjs', 'initial-state.js']) report.sourceHashes[file] = crypto.createHash('sha256').update(await fs.readFile(path.join(__dirname, file))).digest('hex');
  assert.equal(report.sourceHashes['initial-state.js'], '5a73c206230aeb256c4677ed1ebefb8aea7dc9cbacf2d807089cccb0c2532019');
  await observe(async ({browser, baseURL, runtime}) => {
  const url = baseURL + '/cases/pulso/';
  report.runtime = { node: process.version, browser: await browser.version(), playwright: require('playwright/package.json').version, server: 'Same Node process; ephemeral loopback port', launch: runtime.launch };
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
      console.log(JSON.stringify({ output: OUT, ...report }, null, 2));
  }
  }, {root:ROOT, lifecyclePath:path.join(OUT, 'observation.json')});
})().catch(error => { console.error(error); process.exitCode = 1; });

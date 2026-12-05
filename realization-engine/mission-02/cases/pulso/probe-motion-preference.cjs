const fs = require('node:fs/promises');
const path = require('node:path');
const { observe, observationOutput } = require('../../scripts/browser.cjs');
const mode = process.argv[2] || `sample-${Date.now()}`;
const OUT = observationOutput(`motion-preference-${mode}`);
(async () => {
  await fs.mkdir(path.dirname(OUT), {recursive:true}); await fs.mkdir(OUT);
  await observe(async ({browser, baseURL, runtime}) => {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 1100 }, reducedMotion: 'reduce' }); const page = await ctx.newPage();
  const report = { date: new Date().toISOString(), browser: await browser.version(), runtime, samples: [] };
  await page.addInitScript(() => { window.__mediaEvents = []; const query = matchMedia('(prefers-reduced-motion: reduce)'); query.addEventListener('change', event => __mediaEvents.push({ at: performance.now(), matches: event.matches, hidden: document.hidden })); });
  const sample = async label => report.samples.push({ label, ...await page.evaluate(() => ({ hidden: document.hidden, query: matchMedia('(prefers-reduced-motion: reduce)').matches, state: PULSO.snapshot(), disabled: document.querySelector('#play').disabled, events: __mediaEvents })) });
  try {
    await page.goto(baseURL + "/"); await page.waitForFunction(() => window.PULSO); await page.locator('#next').click(); await sample('initial');
    await page.emulateMedia({ reducedMotion: 'no-preference' }); if (mode !== 'deferred') await sample('immediate no-preference'); await page.waitForTimeout(300); await sample('after 300ms');
    await page.bringToFront(); await page.waitForTimeout(100); await sample('after bringToFront');
    await page.emulateMedia({ reducedMotion: 'reduce' }); await page.waitForTimeout(300); await sample('back to reduce');
    await fs.writeFile(path.join(OUT, "results.json"), JSON.stringify(report, null, 2), { flag: 'wx' }); console.log(JSON.stringify(report.samples.map(s => ({ label: s.label, hidden: s.hidden, query: s.query, reduced: s.state.reduced, override: s.state.motionPreference, disabled: s.disabled, events: s.events })), null, 2));
  } finally { await ctx.close();   }
  }, {root:__dirname, lifecyclePath:path.join(OUT, 'observation.json')});
})().catch(error => { console.error(error); process.exitCode = 1; });

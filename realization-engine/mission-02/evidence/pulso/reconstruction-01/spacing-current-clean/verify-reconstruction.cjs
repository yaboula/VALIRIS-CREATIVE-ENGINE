/* New verification for reconstruction-01; does not reuse historical test claims. */
const fs = require('node:fs/promises');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const KEY = 'valiris.pulso.v1';
const name = (process.argv[2] || `verify-${Date.now()}`).replace(/[^a-zA-Z0-9_-]/g, '-');
const OUT = path.join(ROOT, 'evidence/pulso/reconstruction-01', name);
const report = { revision: 'reconstruction-01', startedAt: new Date().toISOString(), checks: [], errors: [], observations: {} };
function pass(name, detail) { report.checks.push({ name, result: 'passed', detail }); console.log('PASS ' + name); }
async function serve() {
  const server = http.createServer(async (req, res) => {
    let file = path.resolve(ROOT, '.' + decodeURIComponent(new URL(req.url, 'http://local').pathname));
    if (!file.startsWith(ROOT + path.sep)) { res.writeHead(403); res.end(); return; }
    try { if ((await fs.stat(file)).isDirectory()) file = path.join(file, 'index.html'); const bytes = await fs.readFile(file); res.setHeader('content-type', ({ '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.png': 'image/png' })[path.extname(file)] || 'application/octet-stream'); res.setHeader('cache-control', 'no-store'); res.end(bytes); }
    catch { res.writeHead(404); res.end(); }
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  return { server, url: `http://127.0.0.1:${server.address().port}/cases/pulso/` };
}
(async () => {
  await fs.mkdir(path.dirname(OUT), { recursive: true }); await fs.mkdir(OUT);
  const sources = ['index.html', 'style.css', 'app.js', 'domain.mjs', 'initial-state.js'];
  report.sourceHashes = {};
  for (const file of sources) report.sourceHashes[file] = crypto.createHash('sha256').update(await fs.readFile(path.join(__dirname, file))).digest('hex');
  assert.equal(report.sourceHashes['initial-state.js'], '5a73c206230aeb256c4677ed1ebefb8aea7dc9cbacf2d807089cccb0c2532019');
  const { server, url } = await serve();
  const browser = await chromium.launch({ executablePath: '/tmp/chromium', headless: true });
  report.runtime = { node: process.version, browser: await browser.version(), playwright: require('playwright/package.json').version, axe: require('axe-core/package.json').version, locale: 'es-ES', transport: 'Same-process loopback HTTP, no-store, no CPU throttling', launch: { executablePath: '/tmp/chromium', headless: true } };
  const contexts = [];
  const fresh = async options => { const ctx = await browser.newContext({ viewport: { width: 1440, height: 1100 }, locale: 'es-ES', reducedMotion: 'no-preference', ...options }); contexts.push(ctx); const page = await ctx.newPage(); page.on('pageerror', e => report.errors.push(String(e))); return { ctx, page }; };
  const ready = async p => { await p.goto(url); await p.waitForFunction(() => window.PULSO); };
  const snapshot = p => p.evaluate(() => PULSO.snapshot());
  let page, traced;
  try {
    const main = await fresh({ hasTouch: true }); page = main.page; traced = main.ctx;
    await traced.tracing.start({ screenshots: true, snapshots: true, sources: true }); await ready(page);
    await page.locator('#total-input').fill('1080'); let s = await snapshot(page);
    assert.deepEqual(s.preview.document, { w3: 840, g2: 240 }); assert.deepEqual(s.adopted, { w3: 840, g2: 120 });
    await page.screenshot({ path: path.join(OUT, 'preview-w.png'), fullPage: true });
    await page.locator('#cancel').click(); assert.equal((await snapshot(page)).request, null); assert.equal(await page.locator('#total-input').evaluate(e => e === document.activeElement), true);
    await page.locator('input[value=g]').check(); await page.locator('#total-input').fill('961'); s = await snapshot(page); assert.deepEqual(s.preview.document, { w3: 841, g2: 120 }); assert.match(await page.locator('#equation').textContent(), /280⅓/);
    await page.locator('#total-input').press('Enter'); assert.equal((await snapshot(page)).historyLength, 1);
    await page.locator('#total-handle').focus(); await page.keyboard.press('Control+z'); assert.deepEqual((await snapshot(page)).adopted, { w3: 840, g2: 120 });
    await page.locator('#total-input').fill('400'); await page.locator('input[value=w]').check(); s = await snapshot(page); assert.equal(s.preview.ok, false); assert.equal(await page.locator('#adopt').isDisabled(), true); assert.equal(await page.locator('#total-input').inputValue(), '400');
    await page.screenshot({ path: path.join(OUT, 'incompatible-cause.png'), fullPage: true }); await page.keyboard.press('Escape');
    pass('Both inverse causes, exact thirds, provisional/adopted separation, cancel focus, adopt/undo and incompatible cause');

    await page.locator('#more').click(); const viaButton = (await snapshot(page)).preview.document; await page.locator('#cancel').click();
    await page.locator('#total-handle').focus(); await page.keyboard.press('Shift+ArrowRight'); assert.deepEqual((await snapshot(page)).preview.document, viaButton); await page.keyboard.press('Escape');
    await page.locator('#total-handle').focus(); await page.keyboard.press('End'); assert.equal((await snapshot(page)).preview.document.g2, 360); await page.keyboard.press('Home'); assert.equal((await snapshot(page)).preview.document.g2, 0); await page.keyboard.press('Escape');
    const area = await page.locator('#drawing-area').boundingBox(); const track = await page.locator('#total-track').boundingBox();
    await page.evaluate(() => document.querySelector('#total-track').addEventListener('click', event => { window.__rulerInput = { clientX: event.clientX, clientY: event.clientY }; }, { capture: true, once: true }));
    const commandedX = area.x + area.width * 1080 / 1320;
    await page.mouse.click(commandedX, track.y + 24);
    const rulerCandidate = (await snapshot(page)).preview.document; const rulerInput = await page.evaluate(() => __rulerInput); const rulerGrip = await page.locator('#total-handle').boundingBox();
    assert.equal(rulerCandidate.w3, 840); assert(Math.abs(rulerCandidate.w3 + rulerCandidate.g2 - 1080) <= 1); assert(Math.abs(rulerGrip.x + rulerGrip.width / 2 - rulerInput.clientX) <= 1);
    report.observations.ruler = { commandedX, delivered: rulerInput, candidate: rulerCandidate, handleCenterX: rulerGrip.x + rulerGrip.width / 2, note: 'Fractional mouse coordinates are delivered quantized by this browser; exact entry is tested separately.' };
    await page.locator('#cancel').click();
    pass('Keyboard and pointer without dragging share exact candidates; Home/End obey cause; ruler click operates result');

    await page.locator('#more').click(); const priorRequest = (await snapshot(page)).request;
    await page.locator('#total-handle').scrollIntoViewIfNeeded(); let grip = await page.locator('#total-handle').boundingBox();
    await page.mouse.move(grip.x + 22, grip.y + 22); await page.mouse.down(); const owner = (await snapshot(page)).activePointer; assert.notEqual(owner, null);
    await page.mouse.move(grip.x + 42, grip.y + 22, { steps: 2 }); const firstMove = (await snapshot(page)).request;
    const touchGrip = await page.locator('#total-handle').boundingBox(); const cdp = await main.ctx.newCDPSession(page);
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: touchGrip.x + 22, y: touchGrip.y + 22, id: 8 }] }); assert.equal((await snapshot(page)).activePointer, owner);
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchCancel', touchPoints: [] }); assert.equal((await snapshot(page)).activePointer, owner);
    await page.dispatchEvent('#total-handle', 'pointercancel', { pointerId: 777, pointerType: 'pen', isPrimary: true });
    await page.dispatchEvent('#total-handle', 'lostpointercapture', { pointerId: 777, pointerType: 'pen', isPrimary: true }); assert.equal((await snapshot(page)).activePointer, owner);
    await page.mouse.move(grip.x + 82, grip.y + 22, { steps: 3 }); assert.notEqual((await snapshot(page)).request, firstMove);
    await page.dispatchEvent('#total-handle', 'pointercancel', { pointerId: owner, pointerType: 'mouse', isPrimary: true }); await page.mouse.up(); assert.equal((await snapshot(page)).request, priorRequest); await cdp.detach();
    await page.locator('#cancel').click(); grip = await page.locator('#total-handle').boundingBox(); await page.mouse.move(grip.x + 22, grip.y + 22); await page.mouse.down(); await page.mouse.move(grip.x + 70, grip.y + 22, { steps: 4 }); await page.mouse.up();
    assert.equal((await snapshot(page)).historyLength, 0); assert.notEqual((await snapshot(page)).request, null); await page.locator('#adopt').click(); assert.equal((await snapshot(page)).historyLength, 1); await page.locator('#undo').click();
    grip = await page.locator('#total-handle').boundingBox(); await page.mouse.move(grip.x + 22, grip.y + 22); await page.mouse.down(); await page.mouse.move(grip.x + 82, grip.y + 22, { steps: 4 }); await page.keyboard.press('Escape'); assert.equal((await snapshot(page)).request, null); await page.mouse.up(); assert.equal((await snapshot(page)).request, null);
    pass('Single gesture owner under mixed mouse/CDP touch; foreign cancellation ignored; owner cancellation restores prior preview; real Escape plus release does not create a ruler command', 'Foreign cancel/lostcapture and owner cancel additionally use identified synthetic DOM events. Escape and mouse release are browser-generated inputs.');

    await page.locator('#total-input').fill('1080'); await page.locator('#adopt').click(); await page.locator('#total-input').fill('1100');
    await page.reload(); await page.waitForFunction(() => window.PULSO); s = await snapshot(page); assert.deepEqual(s.adopted, { w3: 840, g2: 240 }); assert.equal(s.request, null); assert.equal(s.historyLength, 0); assert.equal(s.playing, false);
    pass('Reload restores adopted relation and preferences while pending preview/history/playback are session-only');

    const widthsBefore = await page.locator('#module-row .module').evaluateAll(elements => elements.map(e => e.getBoundingClientRect().width));
    await page.locator('#play').click(); await page.waitForTimeout(1700); assert((await snapshot(page)).phase > 1000);
    const continuity = await page.evaluate(() => { const before = PULSO.snapshot(); document.querySelector('[data-target=orbita]').click(); const after = PULSO.snapshot(); return { before, after }; });
    assert.deepEqual(continuity.before.poses, continuity.after.poses); assert.deepEqual(continuity.before.velocities, continuity.after.velocities); assert.equal(continuity.after.target, 'orbita');
    await page.waitForTimeout(350); assert.notDeepEqual((await snapshot(page)).poses, continuity.after.poses);
    await page.locator('[data-target=relevo]').click(); await page.locator('[data-target=encuentro]').click(); assert.equal((await snapshot(page)).target, 'encuentro');
    await page.locator('#play').click(); const paused = await snapshot(page); await page.waitForTimeout(220); s = await snapshot(page); assert.deepEqual(s.poses, paused.poses); assert.deepEqual(s.velocities, paused.velocities); assert.equal(s.phase, paused.phase);
    const widthsAfter = await page.locator('#module-row .module').evaluateAll(elements => elements.map(e => e.getBoundingClientRect().width)); assert.deepEqual(widthsAfter, widthsBefore);
    report.observations.retarget = { method: 'DOM activation within one task to compare the same instant, in addition to Playwright UI activations', before: continuity.before, after: continuity.after };
    await fs.writeFile(path.join(OUT, 'motion-samples.json'), JSON.stringify(await page.evaluate(() => PULSO.samples()), null, 2));
    await page.locator('#timeline').focus(); await page.keyboard.press('End'); assert.equal((await snapshot(page)).phase, 8000); await page.locator('#play').click(); await page.waitForTimeout(250); assert((await snapshot(page)).phase < 1000); await page.locator('#play').click();
    for (const [ms, label] of [[0, '00'], [2000, '02'], [4000, '04'], [6000, '06']]) { await page.locator('#timeline').focus(); await page.keyboard.press('Home'); for (let i = 0; i < ms / 100; i++) await page.keyboard.press('ArrowRight'); assert.equal((await snapshot(page)).phase, ms); await page.locator('.score').screenshot({ path: path.join(OUT, `score-${label}.png`) }); }
    pass('Playback, same-instant position/velocity retargeting, latest objective, pause freeze, eight-second wrap and keyboard seeking; geometry invariant');

    await page.locator('#reduce-motion').check(); assert.equal(await page.locator('#play').isDisabled(), true); await page.locator('#previous').click(); assert.equal((await snapshot(page)).phase, 4000); await page.locator('#next').click(); assert.equal((await snapshot(page)).phase, 6000);
    await page.locator('[data-target=relevo]').click(); const reducedPose = (await snapshot(page)).poses; await page.waitForTimeout(180); assert.deepEqual((await snapshot(page)).poses, reducedPose); assert.equal((await snapshot(page)).playing, false);
    await page.locator('.score').screenshot({ path: path.join(OUT, 'score-reduced.png') });
    await page.addScriptTag({ path: require.resolve('axe-core', { paths: [ROOT] }) });
    const axe = await page.evaluate(() => axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } }));
    await fs.writeFile(path.join(OUT, 'axe-desktop.json'), JSON.stringify(axe, null, 2)); assert.equal(axe.violations.length, 0, JSON.stringify(axe.violations.map(v => ({ id: v.id, nodes: v.nodes.map(n => n.target) }))));
    report.observations.axeDesktop = { violations: axe.violations.length, incomplete: axe.incomplete.map(x => x.id), passes: axe.passes.length };
    pass('Reduced mode preserves objectives, steps and exact seeking; scoped axe rules on reduced desktop', report.observations.axeDesktop);
    await traced.tracing.stop({ path: path.join(OUT, 'interaction-trace.zip') }); traced = null;

    for (const [label, raw] of [['future-schema', JSON.stringify({ schemaVersion: 99, untouched: 'keep these original bytes' })], ['corrupt-json', '{not-json']]) {
      const fixture = await fresh(); await fixture.ctx.addInitScript(({ key, raw }) => { try { localStorage.setItem(key, raw); } catch {} }, { key: KEY, raw }); await ready(fixture.page);
      assert.equal((await snapshot(fixture.page)).storageBlocked, 'invalid'); await fixture.page.locator('#more').click(); await fixture.page.locator('#adopt').click(); assert.equal(await fixture.page.evaluate(key => localStorage.getItem(key), KEY), raw);
      await fixture.page.screenshot({ path: path.join(OUT, `${label}.png`), fullPage: true });
      await fixture.page.locator('#storage-repair').click(); assert.equal(JSON.parse(await fixture.page.evaluate(key => localStorage.getItem(key), KEY)).schemaVersion, 1); assert.equal(await fixture.page.locator('#storage-status').evaluate(e => e === document.activeElement), true); await fixture.ctx.close();
    }
    const denied = await fresh(); await denied.ctx.addInitScript(() => { Storage.prototype.setItem = function () { throw new DOMException('Deliberate test quota denial', 'QuotaExceededError'); }; }); await ready(denied.page); await denied.page.locator('#more').click(); await denied.page.locator('#adopt').click(); assert.equal((await snapshot(denied.page)).adopted.g2, 132); assert.equal((await snapshot(denied.page)).storageBlocked, 'unavailable'); assert.match(await denied.page.locator('#storage-status').textContent(), /memoria/); await denied.page.screenshot({ path: path.join(OUT, 'storage-denied.png'), fullPage: true }); await denied.ctx.close();
    pass('Future schema and corrupt JSON are preserved; explicit replacement restores focus; denied writes retain adoption in memory');

    const tabs = await fresh(); await ready(tabs.page); const second = await tabs.ctx.newPage(); await ready(second); await second.locator('#more').click(); await second.locator('#adopt').click(); await tabs.page.waitForFunction(() => PULSO.snapshot().storageBlocked === 'external');
    await tabs.page.locator('#more').click(); await tabs.page.locator('#more').click(); await tabs.page.locator('#adopt').click(); assert.equal((await snapshot(tabs.page)).adopted.g2, 144); assert.equal(JSON.parse(await tabs.page.evaluate(key => localStorage.getItem(key), KEY)).document.g2, 132);
    await tabs.page.locator('#storage-repair').click(); assert.equal(JSON.parse(await tabs.page.evaluate(key => localStorage.getItem(key), KEY)).document.g2, 144); await tabs.ctx.close();
    pass('Other-tab change prevents silent overwrite; local work continues; deliberate replacement is effective');

    const system = await fresh({ reducedMotion: 'reduce' }); await ready(system.page); assert.equal((await snapshot(system.page)).reduced, true); await system.page.locator('#next').click(); assert.equal((await snapshot(system.page)).phase, 2000);
    await system.page.emulateMedia({ reducedMotion: 'no-preference' }); await system.page.waitForFunction(() => !document.querySelector('#play').disabled); await system.page.locator('#play').click(); await system.page.waitForTimeout(100);
    await system.page.emulateMedia({ reducedMotion: 'reduce' }); await system.page.waitForFunction(() => document.querySelector('#play').disabled); const systemAfter = await snapshot(system.page); assert(systemAfter.reduced && !systemAfter.playing); report.observations.systemMotion = systemAfter; await system.ctx.close();
    pass('Initial and dynamically changed system motion preference pauses continuous movement without an explicit override');

    const mobile = await fresh({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 }); await ready(mobile.page);
    await mobile.page.locator('#more').tap(); await mobile.page.locator('#adopt').tap(); assert.equal((await snapshot(mobile.page)).adopted.g2, 132); await mobile.page.locator('#undo').tap();
    report.observations.responsive = [];
    for (const width of [390, 320, 760, 768, 1000]) {
      await mobile.page.setViewportSize({ width, height: 844 });
      const geometry = await mobile.page.evaluate(() => ({ innerWidth, clientWidth: document.documentElement.clientWidth, scrollWidth: document.documentElement.scrollWidth }));
      report.observations.responsive.push({ requestedWidth: width, ...geometry });
      if (width <= 390) await mobile.page.screenshot({ path: path.join(OUT, `mobile-${width}.png`), fullPage: true });
      assert.equal(geometry.clientWidth, width); assert(geometry.scrollWidth <= width, JSON.stringify({ requestedWidth: width, ...geometry }));
    }
    await mobile.page.setViewportSize({ width: 320, height: 740 }); await mobile.page.locator('#timeline').focus(); await mobile.page.keyboard.press('ArrowRight');
    const focus = await mobile.page.locator('#timeline').evaluate(e => { const r = e.getBoundingClientRect(), before = document.querySelector('.timeline-label').getBoundingClientRect(), after = document.querySelector('.time-labels').getBoundingClientRect(), css = getComputedStyle(e); return { active: e === document.activeElement, outline: css.outlineWidth, offset: css.outlineOffset, beforeGap: r.top - before.bottom, afterGap: after.top - r.bottom }; }); report.observations.focus = focus; assert(focus.active); assert(focus.beforeGap >= 7 && focus.afterGap >= 7); await mobile.page.locator('.score').screenshot({ path: path.join(OUT, 'mobile-timeline-focus.png') });
    await mobile.page.locator('#total-input').fill('1300'); await mobile.page.addScriptTag({ path: require.resolve('axe-core', { paths: [ROOT] }) }); const axeMobile = await mobile.page.evaluate(() => axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } })); await fs.writeFile(path.join(OUT, 'axe-mobile.json'), JSON.stringify(axeMobile, null, 2)); assert.equal(axeMobile.violations.length, 0, JSON.stringify(axeMobile.violations.map(v => ({ id: v.id, nodes: v.nodes.map(n => n.target) })))); report.observations.axeMobile = { violations: 0, incomplete: axeMobile.incomplete.map(x => x.id), passes: axeMobile.passes.length };
    await mobile.page.locator('#cancel').tap();
    await mobile.page.addStyleTag({ content: '*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}' });
    report.observations.textSpacing = [];
    for (const width of [390, 320]) {
      await mobile.page.setViewportSize({ width, height: 844 });
      const geometry = await mobile.page.evaluate(() => ({ innerWidth, clientWidth: document.documentElement.clientWidth, scrollWidth: document.documentElement.scrollWidth }));
      report.observations.textSpacing.push({ requestedWidth: width, ...geometry });
      await mobile.page.screenshot({ path: path.join(OUT, `text-spacing-${width}.png`), fullPage: true });
      assert.equal(geometry.clientWidth, width); assert(geometry.scrollWidth <= width, JSON.stringify({ requestedWidth: width, ...geometry }));
    }
    await mobile.ctx.close();
    pass('Touch preview/adopt/undo; five widths; timeline focus separation; scoped mobile axe and increased text spacing');

    report.observations.bootstrap = [];
    for (const scenario of [{ label: 'fresh-1440', width: 1440 }, { label: 'restored-972', width: 1440, saved: true }, { label: 'fresh-320', width: 320 }, { label: 'delayed-module-250ms', width: 1440, delay: true }]) {
      const fixture = await fresh({ viewport: { width: scenario.width, height: 900 } });
      await fixture.ctx.addInitScript(({ saved, key }) => {
        if (saved) { try { localStorage.setItem(key, JSON.stringify({ schemaVersion: 1, revision: 1, document: { w3: 840, g2: 132 }, controls: { keep: 'w', target: 'encuentro', reduce: null } })); } catch {} }
        window.__boot = { shifts: [], frames: [] };
        new PerformanceObserver(list => { for (const e of list.getEntries()) if (!e.hadRecentInput) __boot.shifts.push({ value: e.value, startTime: e.startTime }); }).observe({ type: 'layout-shift', buffered: true });
        const sample = t => {
          const modules = [...document.querySelectorAll('#module-row .module')];
          if (modules.length === 3 && document.querySelector('.score')) {
            const box = e => { const r = e.getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, height: r.height, visibility: getComputedStyle(e).visibility }; };
            __boot.frames.push({ t, ready: Boolean(window.PULSO), modules: modules.map(box), formula: box(document.querySelector('#causal-formula')), commit: box(document.querySelector('.commit-row')), score: box(document.querySelector('.score')), busy: document.querySelector('#instrumento').getAttribute('aria-busy') });
          }
          if (__boot.frames.length < 60) requestAnimationFrame(sample);
        }; requestAnimationFrame(sample);
      }, { saved: Boolean(scenario.saved), key: KEY });
      if (scenario.delay) await fixture.page.route('**/app.js', async route => { await new Promise(resolve => setTimeout(resolve, 250)); await route.continue(); });
      await ready(fixture.page); await fixture.page.waitForTimeout(300);
      const boot = await fixture.page.evaluate(() => __boot); assert.equal(boot.shifts.length, 0, JSON.stringify(boot.shifts)); assert(boot.frames.length > 1); assert.deepEqual(boot.frames[0].modules, boot.frames.at(-1).modules); assert.deepEqual(boot.frames[0].score, boot.frames.at(-1).score); assert.equal(await fixture.page.locator('#total-input').inputValue(), scenario.saved ? '972' : '960');
      if (scenario.delay) { assert(boot.frames.some(f => !f.ready)); assert.equal(boot.frames.find(f => !f.ready).busy, 'true'); }
      report.observations.bootstrap.push({ scenario, ...boot }); await fixture.ctx.close();
    }
    pass('First geometry stable in fresh/restored/narrow loads and a separately identified 250ms module-delay diagnostic', 'Local frame/layout-shift observations only; not field performance metrics.');
    assert.equal(report.errors.length, 0); pass('No uncaught page errors across tested contexts');
    for (const file of sources) assert.equal(crypto.createHash('sha256').update(await fs.readFile(path.join(__dirname, file))).digest('hex'), report.sourceHashes[file], 'Source changed during run: ' + file);
    report.status = 'passed';
  } catch (error) {
    report.status = 'failed'; report.failure = { message: error.message, stack: error.stack }; console.error(error); process.exitCode = 1;
    if (page) await page.screenshot({ path: path.join(OUT, 'failure.png'), fullPage: true }).catch(() => {});
  } finally {
    if (traced) await traced.tracing.stop({ path: path.join(OUT, 'interaction-trace.zip') }).catch(() => {});
    report.finishedAt = new Date().toISOString(); await fs.writeFile(path.join(OUT, 'results.json'), JSON.stringify(report, null, 2));
    for (const context of contexts) await context.close().catch(() => {}); await browser.close(); await new Promise(resolve => server.close(resolve)); console.log('RESULT ' + report.status + ' ' + OUT);
  }
})().catch(error => { console.error(error); process.exitCode = 1; });

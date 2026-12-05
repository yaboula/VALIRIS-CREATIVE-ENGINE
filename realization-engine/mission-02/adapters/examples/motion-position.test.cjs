const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {observe, observationOutput} = require('../../scripts/browser.cjs');

test('presentación nativa: trayectoria, retarget continuo, reducción dinámica y limpieza', async () => {
  const moduleSource = fs.readFileSync(path.join(__dirname, 'motion-position.mjs'), 'utf8');
  const requestHandler = (request, response) => {
    if (request.url === '/motion-position.mjs') {
      response.writeHead(200, { 'content-type': 'text/javascript' }); response.end(moduleSource); return;
    }
    response.writeHead(200, { 'content-type': 'text/html' });
    response.end(`<!doctype html><html lang="es"><meta charset="utf-8"><title>Movimiento de referencia</title>
      <style>#reference {width:40px;height:40px;background:#153e35;transform:translateX(14px)}</style>
      <div id="reference"></div><script type="module">
      import {createPositionAnimator} from '/motion-position.mjs';
      window.presentation = createPositionAnimator(document.querySelector('#reference'), {duration:1000,easing:'linear'});
      </script></html>`);
  };
  await observe(async ({browser, baseURL, runtime}) => {
    const page = await browser.newPage({ reducedMotion: 'no-preference' });
    await page.goto(baseURL + '/');
    await page.waitForFunction(() => Boolean(window.presentation));
    assert.equal((await page.evaluate(() => window.presentation.snapshot())).target, 14);
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.waitForFunction(() => window.presentation.snapshot().reduced);
    assert.equal((await page.evaluate(() => window.presentation.snapshot())).renderedX, 14);
    await page.emulateMedia({ reducedMotion: 'no-preference' });
    await page.waitForFunction(() => !window.presentation.snapshot().reduced);
    await page.evaluate(() => window.presentation.present(200));
    await page.waitForFunction(() => window.presentation.snapshot().renderedX > 19);
    const interruption = await page.evaluate(() => {
      const before = window.presentation.snapshot();
      window.presentation.present(30);
      return { before, after: window.presentation.snapshot() };
    });
    assert.ok(interruption.before.renderedX > 0 && interruption.before.renderedX < 200);
    assert.ok(Math.abs(interruption.before.renderedX - interruption.after.renderedX) < 0.1);
    assert.equal(interruption.after.target, 30);
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.waitForFunction(() => {
      const s = window.presentation.snapshot(); return s.reduced && !s.active && Math.abs(s.renderedX - 30) < 0.1;
    });
    const reduced = await page.evaluate(() => { window.presentation.present(90); return window.presentation.snapshot(); });
    assert.equal(reduced.renderedX, 90); assert.equal(reduced.active, false);
    const disposal = await page.evaluate(() => {
      window.presentation.dispose();
      try { window.presentation.present(5); } catch (error) { return error.message; }
    });
    assert.equal(disposal, 'disposed');
    console.log(JSON.stringify({ runtime, interruption, reduced, disposal }));
  }, {requestHandler, label:'motion-position.test.cjs', lifecyclePath:path.join(observationOutput(`motion-position-${Date.now()}`), 'observation.json')});
});

/* RC2 regression adapted from the preserved RC1 runner. New execution, new sources, asynchronous IndexedDB authority. */
const { observe, missionRoot } = require('../../scripts/browser.cjs');
const { expect } = require('playwright/test');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const out = path.join(__dirname, 'run-' + new Date().toISOString().replaceAll(':', '-').replaceAll('.', '-'));
fs.mkdirSync(out, { recursive: false });
console.log(JSON.stringify({ output: out, kind: 'rc2-persistence-regression' }));
const KEY = 'valiris.claros.essay.v1';
const report = { status: 'running', checks: [], errors: [], accessibility: [], conditions: {}, provenance: { kind: 'rc2-persistence-regression', adaptedFrom: 'evidence/claros/recovered-run/verify-recovered.cjs', auditedCommit: '0d09e2304643aa68a915efd847db874b6105bddd', inheritedResults: false, traceScreenshots: false, fixtures: ['known schema 1', 'known schema 2', 'unknown schema 99', 'invalid saved JSON', 'localStorage write unavailable with IndexedDB operational', 'isolated invalid/foreign recovery journal'] }, consoleErrors: [], failedRequests: [], httpErrors: [], limits: ['Chromium headless; no dispositivo táctil físico, lector de pantalla ni participantes.', 'Datos ficticios y persistencia local: no prueba de servicio remoto.', 'Deshacer de referencias: última operación, durante esta página.'] };
const hash = file => crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
function record(name, detail = {}) { report.checks.push({ name, result: 'passed', ...detail }); fs.writeFileSync(path.join(out, 'verification.json'), JSON.stringify(report, null, 2)); }
async function ready(page) { await expect(page.locator('html')).toHaveAttribute('data-storage-ready', 'true'); }
async function settled(page) { await ready(page); await expect(page.locator('#save-status')).not.toContainText('Guardando'); }
async function stored(page) {
  await settled(page);
  return page.evaluate(() => new Promise((resolve, reject) => {
    const request = indexedDB.open('valiris.claros.v3', 1);
    request.onerror = () => reject(request.error);
    request.onsuccess = () => {
      const db = request.result, tx = db.transaction(['documents']); let result;
      tx.objectStore('documents').get('essay').onsuccess = event => { result = event.target.result; };
      tx.oncomplete = () => { db.close(); resolve(result); };
      tx.onabort = tx.onerror = () => { db.close(); reject(tx.error); };
    };
  }));
}
async function rawLegacy(page) { return page.evaluate(key => localStorage.getItem(key), KEY); }
async function downloadByButton(page, name, filename) {
  const waiting = page.waitForEvent('download'); await page.getByRole('button', { name, exact: true }).click();
  await (await waiting).saveAs(path.join(out, filename));
  return fs.readFileSync(path.join(out, filename), 'utf8');
}
async function hasNoOverflow(page, name) {
  const size = await page.evaluate(() => ({ inner: innerWidth, document: document.documentElement.scrollWidth, client: document.documentElement.clientWidth, dialogs: [...document.querySelectorAll('dialog[open]')].map(d => ({ width: d.clientWidth, scroll: d.scrollWidth })) }));
  expect(size.document).toBeLessThanOrEqual(size.inner);
  for (const dialog of size.dialogs) expect(dialog.scroll).toBeLessThanOrEqual(dialog.width + 1);
  record(name, size);
}
async function axe(page, name) {
  await page.addScriptTag({ path: require.resolve('axe-core', { paths: [missionRoot] }) });
  const result = await page.evaluate(() => window.axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'] } }));
  fs.writeFileSync(path.join(out, 'axe-' + name + '.json'), JSON.stringify(result, null, 2));
  report.accessibility.push({ state: name, version: result.testEngine.version, tags: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa'], violations: result.violations.map(v => ({ id: v.id, impact: v.impact, nodes: v.nodes.map(n => n.target) })), incomplete: result.incomplete.map(v => v.id), passes: result.passes.length });
}
async function exportEssay(page, filename) {
  const promise = page.waitForEvent('download'); await page.locator('#download-essay').click();
  const download = await promise; await download.saveAs(path.join(out, filename));
  return fs.readFileSync(path.join(out, filename), 'utf8');
}

async function trackedContext(browser, options) {
  const context = await browser.newContext(options);
  context.on('page', page => {
    page.on('dialog', async dialog => {
      (report.browserDialogs ||= []).push({ type: dialog.type(), message: dialog.message() });
      if (dialog.type() === 'beforeunload') await dialog.accept(); else await dialog.dismiss();
    });
    page.on('pageerror', error => report.errors.push({ url: page.url(), message: error.message }));
    page.on('console', message => { if (message.type() === 'error') report.consoleErrors.push({ url: page.url(), text: message.text() }); });
    page.on('requestfailed', request => report.failedRequests.push({ url: request.url(), failure: request.failure() }));
    page.on('response', response => { if (response.status() >= 400) report.httpErrors.push({ url: response.url(), status: response.status() }); });
  });
  return context;
}

observe(async ({ browser, baseURL, version, runtime }) => {
  report.conditions = { runtime, browser: version, node: process.version, playwright: require('playwright/package.json').version, locale: 'es-ES', scale: 1, desktop: [1440, 1100], mobileEmulation: [390, 844], narrow: [320, 740], reducedMotion: 'no-preference', sources: {} };
  for (const name of ['app.js', 'persistence.js', 'index.html', 'style.css']) report.conditions.sources[name] = hash(path.join(missionRoot, 'cases/claros', name));
  fs.mkdirSync(path.join(out, 'sources'));
  for (const name of ['app.js', 'persistence.js', 'index.html', 'style.css']) fs.copyFileSync(path.join(missionRoot, 'cases/claros', name), path.join(out, 'sources', name));
  fs.copyFileSync(__filename, path.join(out, 'verify.cjs'));
  record('Fuentes RC2 identificadas por hash y preservadas para esta ejecución; los resultados RC1 permanecen históricos');
  const context = await trackedContext(browser, { viewport: { width: 1440, height: 1100 }, locale: 'es-ES', deviceScaleFactor: 1 });
  await context.tracing.start({ screenshots: false, snapshots: true, sources: true });
  const page = await context.newPage();
  try {
    await page.goto(baseURL + '/cases/claros/'); await ready(page);
    await expect(page.locator('#reference-count')).toHaveText('0');
    await page.screenshot({ path: path.join(out, 'after-desktop.png'), fullPage: true });
    await hasNoOverflow(page, 'Paisaje de escritorio sin desbordamiento horizontal');
    await axe(page, 'desktop-base');
    await page.keyboard.press('Tab'); await expect(page.locator('.skip')).toBeFocused();
    await page.keyboard.press('Enter');
    await page.locator('[data-filter="t04"]').focus(); await page.keyboard.press('Enter');
    await expect(page.locator('[data-filter="t04"]')).toBeFocused();
    await expect(page.locator('.clearing.related')).toHaveCount(2);
    expect(await page.locator('.clearing.dimmed').evaluate(e => getComputedStyle(e).opacity)).toBe('1');
    await expect(page.locator('#filter-status')).toContainText('El banco que volvió al patio y Las jardineras de la entrada');
    record('Seguir T-04 conserva dos referentes, foco y legibilidad de la tercera historia');
    await page.locator('[data-open="bench"]').focus(); await page.keyboard.press('Enter');
    await expect(page.locator('#story-dialog')).toBeVisible();
    await expect(page.locator('#story-dialog .close-button')).toBeFocused();
    await page.keyboard.press('Escape');
    await expect(page.locator('[data-open="bench"]')).toBeFocused();
    await expect(page.locator('#reference-count')).toHaveText('0');
    record('Explorar y salir con teclado no crea referencias; Escape devuelve foco al banco');
    await page.locator('[data-tool="unknown"]').click();
    await expect(page.locator('.clearing.related')).toHaveCount(1);
    await expect(page.locator('#filter-status')).toContainText('No se la equipara con otra aguja');
    await page.locator('[data-open="curtain"]').click();
    await expect(page.locator('#story-dialog-content')).toContainText('no sabemos si es la misma');
    await page.keyboard.press('Escape');
    record('La aguja genérica no se fusiona con otra herramienta');
    await page.locator('[data-filter="t04"]').click();
    await expect(page.locator('[data-filter="t04"]')).toHaveAttribute('aria-pressed', 'true');
    await expect(page.locator('#trace-compare')).toBeVisible();
    await page.locator('#trace-compare').focus(); await page.keyboard.press('Enter');
    await expect(page.locator('#compare-dialog')).toBeVisible();
    await expect(page.locator('#compare-title')).toHaveText('T-04, en dos trabajos.');
    await expect(page.locator('#comparison-content')).toContainText('El relato no describe cómo se sujetaron');
    await expect(page.locator('#comparison-content')).toContainText('Se utilizó un sargento antes de perforar');
    await page.screenshot({ path: path.join(out, 'after-desktop-comparison.png') });
    await axe(page, 'desktop-comparison');
    for (let i = 0; i < 8; i++) { await page.keyboard.press('Tab'); expect(await page.evaluate(() => !!document.activeElement.closest('#compare-dialog'))).toBe(true); }
    await page.locator('#compare-dialog .close-button').focus();
    await page.keyboard.press('Shift+Tab'); await expect(page.locator('#compare-essay')).toBeFocused();
    await page.keyboard.press('Tab'); await expect(page.locator('#compare-dialog .close-button')).toBeFocused();
    await page.locator('#compare-add').click();
    await expect(page.locator('#compare-add')).toBeDisabled();
    await expect(page.locator('#compare-essay')).toBeFocused();
    expect((await stored(page)).references.map(r => r.id)).toEqual(['bench', 'garden']);
    await page.locator('#compare-essay').click(); await expect(page.locator('#intention')).toBeFocused();
    record('Comparación mantiene las diferencias; elección de ambos relatos es explícita e idempotente');
    const intention = 'Reparar una jardinera';
    let notes = 'Mis palabras: antes de elegir una herramienta, quiero aclarar el material y cómo sujetar las piezas.\nTodavía puedo cambiar de idea.';
    await page.locator('#intention').fill(intention); await page.locator('#notes').fill(notes);
    await expect(page.locator('#save-status')).toHaveText(/^Guardado en este navegador · revisión \d+$/);
    await page.locator('#notes').evaluate(e => { e.focus(); e.setSelectionRange(5, 12); });
    await page.locator('[data-reference-id="bench"] [data-action="review"]').click();
    await page.locator('#story-essay').click();
    await expect(page.locator('#notes')).toBeFocused();
    expect(await page.locator('#notes').evaluate(e => [e.selectionStart, e.selectionEnd])).toEqual([5, 12]);
    await expect(page.locator('#notes')).toHaveValue(notes);
    record('Volver a la escritura conserva campo, texto y selección del cursor');
    await page.reload(); await ready(page);
    await expect(page.locator('#intention')).toHaveValue(intention); await expect(page.locator('#notes')).toHaveValue(notes);
    await expect(page.locator('#reference-count')).toHaveText('2');
    await expect(page.locator('[data-filter="t04"]')).toHaveAttribute('aria-pressed', 'true');
    record('Recarga recupera intención, notas, referencias y huella seguida');
    await page.locator('.scenario summary').click();
    await page.locator('#source-state').selectOption('changed');
    const bench = page.locator('[data-reference-id="bench"]');
    await expect(bench).toContainText('LO QUE CONSULTÉ · VERSIÓN 1');
    await expect(bench).toContainText('EL RELATO AHORA · VERSIÓN 2');
    await expect(page.locator('[data-story-card="bench"] .story-fragment')).toContainText('pino recuperado');
    await page.locator('#compare-open').click();
    await expect(page.locator('#comparison-content')).toContainText('Pino recuperado');
    await page.screenshot({ path: path.join(out, 'after-changed-comparison.png') });
    await page.keyboard.press('Escape');
    await page.locator('.essay-section').screenshot({ path: path.join(out, 'after-changed-essay.png') });
    await axe(page, 'changed-references');
    expect((await stored(page)).references.find(r => r.id === 'bench').version).toBe(1);
    await bench.getByRole('button', { name: 'Revisar relato' }).click(); await page.keyboard.press('Escape');
    await expect(bench.locator('[data-action="review"]')).toBeFocused();
    expect((await stored(page)).references.find(r => r.id === 'bench').version).toBe(1);
    record('Corregir la fuente actualiza las proyecciones sin actualizar por lectura la consulta elegida');
    await bench.getByRole('button', { name: 'Vincular a la versión 2' }).click();
    expect((await stored(page)).references.find(r => r.id === 'bench').version).toBe(2);
    notes += '\nNota escrita después de cambiar la referencia: conservar mi pregunta.';
    await page.locator('#notes').fill(notes); await expect(page.locator('#save-status')).toHaveText(/^Guardado en este navegador · revisión \d+$/);
    await page.locator('#undo-reference').click();
    await expect(page.locator('#notes')).toHaveValue(notes);
    expect((await stored(page)).references.find(r => r.id === 'bench').version).toBe(1);
    await bench.getByRole('button', { name: 'Mantener mi consulta anterior' }).click();
    expect((await stored(page)).references.find(r => r.id === 'bench').reviewedVersion).toBe(2);
    await expect(page.locator('#notes')).toHaveValue(notes);
    await page.reload(); await ready(page); await expect(bench).toContainText('Relación revisada frente a la versión 2');
    record('Vincular, deshacer y mantener la consulta tienen efectos locales precisos y persistentes');
    await page.locator('.scenario summary').click(); await page.locator('#source-state').selectOption('unavailable');
    await expect(bench).toContainText('Sin comprobar'); await expect(bench).toContainText('Las piezas estaban bien');
    await expect(page.locator('[data-story-card="bench"]')).not.toContainText('Las piezas estaban bien');
    await page.locator('#compare-open').click(); await expect(page.locator('#comparison-content')).toContainText('No se ha podido comprobar');
    await expect(page.locator('#comparison-content')).not.toContainText('Pino recuperado');
    await page.screenshot({ path: path.join(out, 'after-unavailable-comparison.png') }); await page.keyboard.press('Escape');
    expect((await stored(page)).sourceVersion).toBe(2);
    record('No comprobado conserva consulta histórica sin declarar retirada ni datos actuales');
    await page.locator('#source-state').selectOption('changed');
    await bench.getByRole('button', { name: 'Quitar referencia: El banco que volvió al patio' }).click();
    await expect(page.locator('#undo-reference')).toBeFocused();
    await page.locator('#source-state').selectOption('withdrawn');
    await page.locator('#undo-reference').click();
    expect((await stored(page)).references.find(r => r.id === 'bench').excerpt).toBe('');
    await expect(bench).toContainText('Extracto retirado');
    await expect(page.locator('[data-story-card="bench"] .footprints')).toBeHidden();
    await expect(page.locator('[data-story-card="bench"] .drawing')).toBeHidden();
    await expect(page.locator('[data-story-card="bench"]')).not.toContainText('Las piezas estaban bien');
    await expect(page.locator('[data-story-card="garden"] .footprints')).toBeVisible();
    await page.locator('#compare-open').click(); await expect(page.locator('#comparison-content')).toContainText('Contenido retirado');
    await expect(page.locator('#comparison-content')).not.toContainText('Reunir piezas que aún podían servir');
    await page.screenshot({ path: path.join(out, 'after-withdrawn-comparison.png') }); await page.keyboard.press('Escape');
    await page.locator('#paisaje').screenshot({ path: path.join(out, 'after-withdrawn-landscape.png') });
    await expect(page.locator('#notes')).toHaveValue(notes);
    const exported = await exportEssay(page, 'export-withdrawn.txt');
    expect(exported).toContain(notes); expect(exported).toContain('Extracto retirado'); expect(exported).not.toContain('Las piezas estaban bien');
    await page.reload(); await ready(page); expect((await stored(page)).references.find(r => r.id === 'bench').excerpt).toBe('');
    record('Retirada retira citas de todas las superficies; deshacer, exportar y recargar no las restauran');
    await page.locator('.scenario summary').click(); await page.locator('#source-state').selectOption('original');
    await expect(bench).toContainText('Tu extracto anterior no se ha restaurado');
    await bench.getByRole('button', { name: 'Vincular a la versión 1' }).click();
    expect((await stored(page)).references.find(r => r.id === 'bench').excerpt).toContain('Las piezas estaban bien');
    await expect(page.locator('#notes')).toHaveValue(notes);
    const finalCopy = await exportEssay(page, 'export-consultable.txt'); expect(finalCopy).toContain('Consulta: versión 1');
    record('Reapertura de la muestra requiere una consulta nueva para recuperar un extracto');
    // Exit/return in the same profile and origin; common-index integration belongs to its own final check.
    await page.goto('about:blank'); await page.goto(baseURL + '/cases/claros/#ensayo'); await ready(page);
    await expect(page.locator('#notes')).toHaveValue(notes);
    record('Volver tras salir a about:blank recupera la escritura en el mismo perfil y origen de aplicación');
    await context.tracing.stop({ path: path.join(out, 'rc2-regression-journey-trace.zip') });
    await context.close();

    const mobile = await trackedContext(browser, { viewport: { width: 390, height: 844 }, locale: 'es-ES', isMobile: true, hasTouch: true, deviceScaleFactor: 1 });
    const phone = await mobile.newPage();
    await phone.goto(baseURL + '/cases/claros/'); await ready(phone);
    await phone.screenshot({ path: path.join(out, 'after-mobile.png'), fullPage: true });
    await hasNoOverflow(phone, 'Paisaje a 390 CSS px sin desbordamiento horizontal');
    await phone.locator('[data-filter="s02"]').tap();
    await phone.locator('#trace-compare').tap(); await expect(phone.locator('#compare-title')).toHaveText('S-02, en dos trabajos.');
    await hasNoOverflow(phone, 'Comparación a 390 CSS px mantiene los dos términos');
    await phone.screenshot({ path: path.join(out, 'after-mobile-comparison-top.png') });
    await phone.locator('#compare-dialog').evaluate(e => e.scrollTop = e.scrollHeight);
    await phone.screenshot({ path: path.join(out, 'after-mobile-comparison-bottom.png') });
    await axe(phone, 'mobile-comparison');
    await phone.locator('#compare-add').tap(); await phone.locator('#compare-essay').tap();
    await phone.locator('#notes').fill('Mi pregunta sobre madera y sujeción sigue abierta. '.repeat(24));
    await expect(phone.locator('#save-status')).toHaveText(/^Guardado en este navegador · revisión \d+$/);
    await phone.locator('.scenario summary').tap(); await phone.locator('#source-state').selectOption('changed');
    await phone.locator('.essay-section').screenshot({ path: path.join(out, 'after-mobile-changed-essay.png') });
    await phone.setViewportSize({ width: 320, height: 740 });
    await hasNoOverflow(phone, 'Ensayo largo a 320 CSS px sin pérdida lateral');
    await phone.screenshot({ path: path.join(out, 'after-narrow-page.png'), fullPage: true });
    await phone.locator('#compare-open').click();
    await hasNoOverflow(phone, 'Comparación a 320 CSS px sin pérdida lateral');
    await phone.screenshot({ path: path.join(out, 'after-narrow-comparison.png') });
    await phone.keyboard.press('Escape');
    record('Recorrido móvil emulado: seguir S-02, comparar, elegir, escribir y revisar fuente');
    await mobile.close();

    // Fallos inducidos del soporte local. No son fallos de un servicio remoto.
    const corrupt = await trackedContext(browser, { viewport: { width: 1024, height: 900 } });
    await corrupt.addInitScript(key => { if (location.protocol === 'http:' && location.pathname.startsWith('/cases/claros/') && !localStorage.getItem(key)) localStorage.setItem(key, '{guardado no legible'); }, KEY);
    const broken = await corrupt.newPage(); await broken.goto(baseURL + '/cases/claros/'); await ready(broken);
    await expect(broken.locator('#storage-warning')).toBeVisible();
    await broken.locator('#notes').fill('Nueva escritura conservada en la página.');
    await settled(broken);
    expect(await broken.evaluate(key => localStorage.getItem(key), KEY)).toBe('{guardado no legible');
    expect(await exportEssay(broken, 'export-storage-error.txt')).toContain('Nueva escritura conservada');
    await broken.locator('.essay-sheet').screenshot({ path: path.join(out, 'after-corrupt-storage.png') });
    record('Guardado inválido no se sobrescribe y la escritura nueva puede exportarse');
    await corrupt.close();
    const quotaContext = await trackedContext(browser, );
    const quota = await quotaContext.newPage(); await quota.goto(baseURL + '/cases/claros/'); await ready(quota);
    await quota.evaluate(() => { Storage.prototype.setItem = function () { throw new DOMException('Cuota de prueba', 'QuotaExceededError'); }; });
    await quota.locator('#notes').fill('La cuota falló, pero estas palabras siguen aquí.');
    await expect(quota.locator('#save-status')).toHaveText(/^Guardado en este navegador · revisión \d+$/);
    expect((await stored(quota)).notes).toBe('La cuota falló, pero estas palabras siguen aquí.');
    await expect(quota.locator('#notes')).toHaveValue('La cuota falló, pero estas palabras siguen aquí.');
    expect(await exportEssay(quota, 'export-quota-error.txt')).toContain('La cuota falló');
    await quota.reload(); await ready(quota);
    await expect(quota.locator('#notes')).toHaveValue('La cuota falló, pero estas palabras siguen aquí.');
    record('El journal localStorage puede fallar sin impedir la confirmación IndexedDB ni la exportación o recuperación de escritura');
    await quotaContext.close();
    const old = await trackedContext(browser, );
    const fixture = { schema: 1, intention: 'Ensayo anterior', notes: 'Mi escritura anterior', references: [{ id: 'bench', version: 1, excerpt: 'Las piezas estaban bien.', consultedAt: '2026-11-30' }], sourceState: 'original' };
    await old.addInitScript(({ key, value }) => { if (location.protocol === 'http:' && location.pathname.startsWith('/cases/claros/') && !localStorage.getItem(key)) localStorage.setItem(key, JSON.stringify(value)); }, { key: KEY, value: fixture });
    const legacy = await old.newPage(); await legacy.goto(baseURL + '/cases/claros/'); await ready(legacy);
    await expect(legacy.locator('#notes')).toHaveValue(fixture.notes); await expect(legacy.locator('#reference-count')).toHaveText('1');
    await legacy.locator('[data-filter="t04"]').click();
    expect((await stored(legacy)).schema).toBe(3);
    expect(await rawLegacy(legacy)).toBe(JSON.stringify(fixture));
    expect((await stored(legacy)).references[0].excerpt).toBe(fixture.references[0].excerpt);
    record('Guardado v1 migra sin perder escritura, fecha ni fragmento');
    await old.close();

    // Unknown format: preserve original bytes and keep new writing in a separate schema-3 document.
    const futureContext = await trackedContext(browser, { viewport: { width: 1024, height: 900 }, locale: 'es-ES' });
    const futureRaw = JSON.stringify({ schema: 99, notes: 'Datos del formato de prueba aún desconocido', references: [] });
    await futureContext.addInitScript(({key, raw}) => { if (location.protocol === 'http:' && location.pathname.startsWith('/cases/claros/') && !localStorage.getItem(key)) localStorage.setItem(key, raw); }, { key: KEY, raw: futureRaw });
    const future = await futureContext.newPage(); await future.goto(baseURL + '/cases/claros/'); await ready(future);
    await expect(future.locator('#storage-warning')).toBeVisible();
    await future.locator('#notes').fill('Nueva escritura separada del formato desconocido.');
    await settled(future);
    expect(await future.evaluate(key => localStorage.getItem(key), KEY)).toBe(futureRaw);
    const oldDownloadPromise = future.waitForEvent('download');
    await future.getByRole('button', { name: 'Descargar el guardado anterior' }).click();
    await (await oldDownloadPromise).saveAs(path.join(out, 'unknown-format-original.txt'));
    expect(fs.readFileSync(path.join(out, 'unknown-format-original.txt'), 'utf8')).toBe(futureRaw);
    expect((await stored(future)).schema).toBe(3);
    await expect(future.locator('#storage-warning')).toBeVisible();
    expect(await rawLegacy(future)).toBe(futureRaw);
    await future.reload(); await ready(future); await expect(future.locator('#notes')).toHaveValue('Nueva escritura separada del formato desconocido.');
    expect(await rawLegacy(future)).toBe(futureRaw);
    record('Formato desconocido conserva bytes y descarga exacta; escritura nueva se guarda separadamente y el original no se reemplaza');
    await futureContext.close();

    const blankContext = await trackedContext(browser, );
    const blank = await blankContext.newPage(); await blank.goto(baseURL + '/cases/claros/'); await ready(blank);
    await blank.locator('#notes').fill('Esta nota se va a vaciar'); await expect(blank.locator('#save-status')).toHaveText(/^Guardado en este navegador · revisión \d+$/);
    await blank.locator('#notes').fill(''); await blank.reload(); await ready(blank); await expect(blank.locator('#notes')).toHaveValue('');
    record('Vaciar la última nota y recargar inmediatamente también persiste el cambio');
    await blank.locator('.scenario summary').click(); await blank.locator('#source-state').selectOption('withdrawn');
    await blank.locator('#compare-open').click();
    await expect(blank.locator('#compare-add')).toContainText('Las jardineras');
    await blank.locator('#compare-add').click();
    expect((await stored(blank)).references.map(r => r.id)).toEqual(['garden']);
    await expect(blank.locator('#compare-status')).toContainText('Las jardineras de la entrada');
    record('Con una fuente retirada, comparar sólo permite añadir el relato consultable y lo nombra');
    await blankContext.close();

    const schema2Context = await trackedContext(browser, { viewport: { width: 1024, height: 900 } });
    const schema2 = { schema: 2, intention: 'Mi segunda versión conocida', notes: 'Escritura anterior de esquema dos',
      references: [{ id: 'bench', version: 1, excerpt: 'Las piezas estaban bien.', consultedAt: '2026-11-29', reviewedVersion: 2 }],
      sourceState: 'unavailable', sourceVersion: 2, filter: 's02' };
    const schema2Raw = JSON.stringify(schema2);
    await schema2Context.addInitScript(({key, raw}) => {
      if (location.protocol === 'http:' && location.pathname.startsWith('/cases/claros/') && !localStorage.getItem(key)) localStorage.setItem(key, raw);
    }, {key: KEY, raw: schema2Raw});
    const migrated = await schema2Context.newPage(); await migrated.goto(baseURL + '/cases/claros/'); await ready(migrated);
    await expect(migrated.locator('#notes')).toHaveValue(schema2.notes);
    await expect(migrated.locator('[data-filter="s02"]')).toHaveAttribute('aria-pressed', 'true');
    await expect(migrated.locator('[data-reference-id="bench"]')).toContainText('Sin comprobar');
    const migratedDoc = await stored(migrated);
    expect(migratedDoc).toMatchObject({ schema: 3, sourceState: 'unavailable', sourceVersion: 2, filter: 's02', references: schema2.references });
    expect(typeof migratedDoc.essayId).toBe('string'); expect(migratedDoc.essayId.length).toBeGreaterThan(10);
    expect(await rawLegacy(migrated)).toBe(schema2Raw);
    await migrated.reload(); await ready(migrated);
    expect((await stored(migrated)).essayId).toBe(migratedDoc.essayId);
    expect(await rawLegacy(migrated)).toBe(schema2Raw);
    record('Esquema 2 migra manteniendo identidad posterior, referencia histórica, revisión elegida, filtro y condición; el legado conserva bytes');
    await schema2Context.close();

    const historyContext = await trackedContext(browser, { viewport: { width: 1024, height: 900 }, locale: 'es-ES' });
    const historyPage = await historyContext.newPage(); await historyPage.goto(baseURL + '/cases/claros/'); await ready(historyPage);
    const firstNote = 'Primera escritura propia para recuperar.';
    const secondNote = 'Segunda escritura propia que también debe conservarse.';
    await historyPage.locator('#intention').fill('Mi intención no cambia al recuperar notas'); await settled(historyPage);
    await historyPage.locator('#notes').fill(firstNote); await settled(historyPage);
    await historyPage.locator('#notes').fill(secondNote); await settled(historyPage);
    await historyPage.locator('#recovery-summary').focus(); await historyPage.keyboard.press('Enter');
    await expect(historyPage.locator('#writing-recovery')).toHaveAttribute('open', '');
    await expect(historyPage.locator('#writing-history .writing-version')).toHaveCount(5);
    const originalVersion = historyPage.locator('#writing-history .writing-version').filter({ hasText: firstNote });
    await originalVersion.getByRole('button', { name: 'Usar esta versión de notas', exact: true }).focus();
    await historyPage.keyboard.press('Enter');
    await expect(historyPage.locator('#notes')).toBeFocused();
    await expect(historyPage.locator('#notes')).toHaveValue(firstNote);
    expect((await stored(historyPage)).notes).toBe(firstNote);
    await expect(historyPage.locator('#intention')).toHaveValue('Mi intención no cambia al recuperar notas');
    const versionsBeforeMore = JSON.parse(await downloadByButton(historyPage, 'Descargar todas mis versiones', 'writing-history-restored.json'));
    expect(versionsBeforeMore.revisions.some(r => r.value === firstNote)).toBe(true);
    expect(versionsBeforeMore.revisions.some(r => r.value === secondNote)).toBe(true);
    await axe(historyPage, 'writing-history');
    await historyPage.locator('#writing-recovery').screenshot({ path: path.join(out, 'history-restored.png') });
    record('Historial accesible con teclado: restaurar notas devuelve foco y conserva la escritura posterior y la intención');
    for (let i = 0; i < 8; i++) { await historyPage.locator('#notes').fill('Versión propia adicional ' + i); await settled(historyPage); }
    await expect(historyPage.locator('#writing-history .writing-version')).toHaveCount(12);
    await expect(historyPage.locator('#history-more')).toBeVisible(); await historyPage.locator('#history-more').click();
    await expect(historyPage.locator('#writing-history .writing-version')).toHaveCount(14);
    await expect(historyPage.locator('#history-more')).toBeHidden();
    await expect(historyPage.locator('#writing-history')).toContainText(firstNote);
    record('Más versiones muestra el historial anterior sin truncarlo ni borrar la recuperación');
    await historyPage.locator('[data-open="bench"]').click(); await historyPage.locator('#add-reference').click();
    await expect(historyPage.locator('#reference-count')).toHaveText('1'); await historyPage.keyboard.press('Escape');
    await historyPage.locator('.scenario summary').click(); await historyPage.locator('#source-state').selectOption('withdrawn');
    await expect(historyPage.locator('[data-reference-id="bench"]')).toContainText('Extracto retirado');
    const writingOnly = JSON.parse(await downloadByButton(historyPage, 'Descargar todas mis versiones', 'writing-history-after-withdrawal.json'));
    expect(writingOnly.revisions.every(r => ['intention', 'notes'].includes(r.field) && typeof r.value === 'string')).toBe(true);
    expect(JSON.stringify(writingOnly)).not.toContain('Las piezas estaban bien');
    expect(writingOnly.revisions.some(r => r.value === secondNote)).toBe(true);
    await historyPage.reload(); await ready(historyPage);
    await expect(historyPage.locator('#notes')).toHaveValue('Versión propia adicional 7');
    await expect(historyPage.locator('[data-reference-id="bench"]')).toContainText('Extracto retirado');
    record('Descarga del historial conserva sólo escritura propia, no extractos de fuentes; retirada y recarga permanecen vigentes');
    await historyContext.close();

    const journalContext = await trackedContext(browser, { viewport: { width: 1024, height: 900 } });
    const journalPage = await journalContext.newPage(); await journalPage.goto(baseURL + '/cases/claros/'); await ready(journalPage);
    const journalDocument = await stored(journalPage);
    const fixtureJournal = {
      valid: {kind:'write', id:'rc2-valid-writing', essayId:journalDocument.essayId, field:'notes', value:'Escritura de journal válido',
        base:journalDocument.heads.notes, writer:'regression-fixture', sequence:1, createdAt:'2026-12-05T12:00:00.000Z'},
      foreign: {kind:'write', id:'rc2-foreign-writing', essayId:'otro-ensayo', field:'notes', value:'Escritura ajena conservada separada',
        base:journalDocument.heads.notes, writer:'other-fixture', sequence:1, createdAt:'2026-12-05T11:00:00.000Z'},
      malformed: {kind:'write', id:'rc2-malformed-writing', field:'notes', value:'Bytes de recuperación parcialmente ilegibles', base:journalDocument.heads.notes},
    };
    await journalPage.evaluate(fixtures => { for (const op of Object.values(fixtures)) localStorage.setItem('valiris.claros.recovery.v3.' + op.id, JSON.stringify(op)); }, fixtureJournal);
    await journalPage.reload(); await ready(journalPage);
    await expect(journalPage.locator('#notes')).toHaveValue(fixtureJournal.valid.value);
    expect((await stored(journalPage)).notes).toBe(fixtureJournal.valid.value);
    await expect(journalPage.locator('#storage-warning')).toBeVisible();
    const journalExport = JSON.parse(await downloadByButton(journalPage, 'Descargar copias pendientes de recuperación', 'unread-journal-copies.json'));
    for (const op of [fixtureJournal.foreign, fixtureJournal.malformed]) {
      expect(journalExport.entries.find(e => e.key === 'valiris.claros.recovery.v3.' + op.id)?.raw).toBe(JSON.stringify(op));
    }
    expect(journalExport.issues.length).toBe(2);
    await journalPage.locator('#notes').fill('Nueva escritura después de recuperación parcial');
    await expect.poll(async () => (await stored(journalPage)).notes).toBe('Nueva escritura después de recuperación parcial');
    await expect(journalPage.locator('#storage-warning')).toBeVisible();
    record('Journal dañado o de otra identidad no bloquea escritura válida; conserva y permite descargar originales sin ejecutarlos');
    await journalContext.close();

    const malformedContext = await trackedContext(browser, { viewport: { width: 1024, height: 900 } });
    const malformedPage = await malformedContext.newPage(); await malformedPage.goto(baseURL + '/cases/claros/'); await ready(malformedPage);
    await malformedPage.evaluate(() => localStorage.setItem('valiris.claros.recovery.v3.malformed-only', '{no es JSON'));
    await malformedPage.reload(); await ready(malformedPage);
    await expect(malformedPage.locator('#storage-warning')).toBeVisible();
    await malformedPage.locator('#notes').fill('Nueva escritura con un original aún ilegible'); await settled(malformedPage);
    await expect(malformedPage.locator('#storage-warning')).toBeVisible();
    const malformedExport = JSON.parse(await downloadByButton(malformedPage, 'Descargar copias pendientes de recuperación', 'malformed-only-after-writing.json'));
    expect(malformedExport.entries.find(e => e.key.endsWith('malformed-only'))?.raw).toBe('{no es JSON');
    record('Una edición válida posterior conserva el acceso visible al journal que sigue sin interpretarse');
    await malformedContext.close();
    report.conditions.sourcesAfter = {};
    for (const name of ['app.js', 'persistence.js', 'index.html', 'style.css']) { report.conditions.sourcesAfter[name] = hash(path.join(missionRoot, 'cases/claros', name)); expect(report.conditions.sourcesAfter[name]).toBe(report.conditions.sources[name]); }
    expect(report.errors).toEqual([]);
    expect(report.consoleErrors).toEqual([]);
    expect(report.failedRequests).toEqual([]);
    expect(report.httpErrors).toEqual([]);
    record('Fuentes sin cambios; sin errores JS, de consola o de red registrados en todos los contextos');
    report.status = report.accessibility.some(x => x.violations.length) ? 'functional-passed-accessibility-findings' : 'passed';
  } catch (error) {
    report.status = 'failed'; report.failure = error.stack;
    try { await page.screenshot({ path: path.join(out, 'verification-failure.png') }); } catch {}
    try { await context.tracing.stop({ path: path.join(out, 'failed-journey-trace.zip') }); } catch {}
    throw error;
  } finally { fs.writeFileSync(path.join(out, 'verification.json'), JSON.stringify(report, null, 2)); }
  console.log(JSON.stringify({ status: report.status, checks: report.checks.length, accessibility: report.accessibility.map(x => ({ state: x.state, violations: x.violations, incomplete: x.incomplete })), errors: report.errors }));
}, { label: 'claros-rc2-regression', lifecyclePath: path.join(out, 'lifecycle.json') }).catch(error => { console.error(error); process.exitCode = 1; });

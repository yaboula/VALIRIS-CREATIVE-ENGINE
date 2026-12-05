/* Focused RC2 recovery UI countercases. Isolated fictitious browser data only. */
const { observe, missionRoot } = require('../../scripts/browser.cjs');
const { expect } = require('playwright/test');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const out = path.join(__dirname, 'recovery-ui-' + new Date().toISOString().replaceAll(':', '-').replaceAll('.', '-'));
fs.mkdirSync(out, { recursive: false });
const KEY = 'valiris.claros.essay.v1';
const JOURNAL = 'valiris.claros.recovery.v3.unread-ui-fixture';
const rawLegacy = JSON.stringify({ schema: 99, notes: 'Original futuro conservado exactamente', extension: ['sin interpretar'] });
const rawJournal = '{copia sin interpretar';
const report = { status: 'running', kind: 'rc2-recovery-ui', checks: [], errors: [], sourceHashes: {}, limits: ['Chromium headless en un origen local, con fixtures ficticias y fallos inyectados explícitamente.', 'No equivale a lector de pantalla, dispositivo físico ni prueba de fallo del disco o del proceso del navegador.'] };
const hash = file => crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
const save = () => fs.writeFileSync(path.join(out, 'verification.json'), JSON.stringify(report, null, 2));
async function check(id, name, page, run) {
  try { const evidence = await run(); report.checks.push({ id, name, result: 'passed', ...(evidence || {}) }); }
  catch (error) { report.checks.push({ id, name, result: 'failed', error: error.stack }); await page.screenshot({ path: path.join(out, id + '-failed.png'), fullPage: true }).catch(() => {}); }
  save();
}
async function ready(page) { await expect(page.locator('html')).toHaveAttribute('data-storage-ready', 'true'); }
async function settled(page) { await expect(page.locator('#save-status')).not.toContainText('Guardando'); }
async function download(page, label, name) {
  const pending = page.waitForEvent('download'); await page.getByRole('button', { name: label, exact: true }).click();
  await (await pending).saveAs(path.join(out, name)); return fs.readFileSync(path.join(out, name), 'utf8');
}
async function context(browser) {
  const ctx = await browser.newContext({ viewport: { width: 1024, height: 900 }, locale: 'es-ES' });
  ctx.on('page', p => p.on('pageerror', e => report.errors.push(e.message)));
  await ctx.tracing.start({ screenshots: false, snapshots: true, sources: true }); return ctx;
}
observe(async ({ browser, baseURL, runtime }) => {
  report.runtime = runtime;
  fs.mkdirSync(path.join(out, 'sources'));
  for (const name of ['app.js', 'persistence.js', 'index.html', 'style.css']) {
    report.sourceHashes[name] = hash(path.join(missionRoot, 'cases/claros', name));
    fs.copyFileSync(path.join(missionRoot, 'cases/claros', name), path.join(out, 'sources', name));
  }
  fs.copyFileSync(__filename, path.join(out, 'verify-recovery-ui.cjs'));
  const legacyContext = await context(browser);
  await legacyContext.addInitScript(({key, journal, legacy, damaged}) => {
    if (location.protocol !== 'http:') return;
    if (!localStorage.getItem(key)) localStorage.setItem(key, legacy);
    if (!localStorage.getItem(journal)) localStorage.setItem(journal, damaged);
  }, {key: KEY, journal: JOURNAL, legacy: rawLegacy, damaged: rawJournal});
  const legacy = await legacyContext.newPage(); await legacy.goto(baseURL + '/cases/claros/'); await ready(legacy);
  await check('RUI-01', 'Legado ilegible y journal ilegible conservan simultáneamente sus accesos de descarga al abrir', legacy, async () => {
    await expect(legacy.getByRole('button', { name: 'Descargar el guardado anterior', exact: true })).toBeVisible();
    await expect(legacy.getByRole('button', { name: 'Descargar copias pendientes de recuperación', exact: true })).toBeVisible();
    expect(await download(legacy, 'Descargar el guardado anterior', 'legacy-original.txt')).toBe(rawLegacy);
    const copies = JSON.parse(await download(legacy, 'Descargar copias pendientes de recuperación', 'journal-original.json'));
    expect(copies.entries.find(e => e.key === JOURNAL)?.raw).toBe(rawJournal);
    await legacy.locator('.essay-sheet').screenshot({ path: path.join(out, 'combined-unread-warning.png') });
  });
  await legacy.locator('#notes').fill('Escritura nueva independiente de ambos originales'); await settled(legacy);
  const retry = await legacy.getByRole('button', { name: 'Reintentar guardado y recuperar pendientes', exact: true }).elementHandle();
  await retry.click(); await expect.poll(() => retry.evaluate(el => el.isConnected)).toBe(false);
  await check('RUI-02', 'Reintentar con journal todavía ilegible mantiene también el acceso al legado original', legacy, async () => {
    await expect(legacy.getByRole('button', { name: 'Descargar copias pendientes de recuperación', exact: true })).toBeVisible();
    await expect(legacy.getByRole('button', { name: 'Descargar el guardado anterior', exact: true })).toBeVisible();
    expect(await download(legacy, 'Descargar el guardado anterior', 'legacy-after-partial-retry.txt')).toBe(rawLegacy);
  });
  // Deliberate fixture repair, not an application action: establishes a successful retry with a legacy warning still applicable.
  await legacy.evaluate(key => localStorage.removeItem(key), JOURNAL);
  await legacy.getByRole('button', { name: 'Reintentar guardado y recuperar pendientes', exact: true }).click();
  await expect(legacy.locator('#save-status')).not.toHaveText('Guardado sin confirmar');
  await check('RUI-03', 'Reintento completado conserva acceso al legado ilegible que sigue archivado', legacy, async () => {
    await expect(legacy.getByRole('button', { name: 'Descargar el guardado anterior', exact: true })).toBeVisible();
    expect(await download(legacy, 'Descargar el guardado anterior', 'legacy-after-complete-retry.txt')).toBe(rawLegacy);
    expect(await legacy.evaluate(key => localStorage.getItem(key), KEY)).toBe(rawLegacy);
    await expect(legacy.locator('#notes')).toHaveValue('Escritura nueva independiente de ambos originales');
  });
  await legacyContext.tracing.stop({ path: path.join(out, 'legacy-and-retry-trace.zip') }); await legacyContext.close();

  const faultContext = await context(browser);
  await faultContext.addInitScript(() => {
    const original = IDBDatabase.prototype.transaction;
    IDBDatabase.prototype.transaction = function(names, mode, options) {
      const stores = typeof names === 'string' ? [names] : [...names];
      if (window.__failTextCommit && mode === 'readwrite' && stores.includes('operations')) throw new DOMException('Fallo de transacción inyectado para la prueba de Reintentar', 'UnknownError');
      if (window.__failHistory && mode !== 'readwrite' && stores.length === 1 && stores[0] === 'revisions') throw new DOMException('Fallo de lectura de historial inyectado', 'UnknownError');
      return original.call(this, names, mode, options);
    };
  });
  const fault = await faultContext.newPage(); await fault.goto(baseURL + '/cases/claros/'); await ready(fault);
  await check('RUI-04', 'Reintentar desde la interfaz confirma la escritura pendiente cuando cesa un fallo de transacción', fault, async () => {
    await fault.evaluate(() => { window.__failTextCommit = true; });
    await fault.locator('#notes').fill('Escritura rescatada desde Reintentar');
    await expect(fault.locator('#save-status')).toHaveText('Guardado sin confirmar');
    await expect(fault.locator('#storage-warning')).toBeVisible();
    await fault.evaluate(() => { window.__failTextCommit = false; });
    await fault.getByRole('button', { name: 'Reintentar guardado y recuperar pendientes', exact: true }).click();
    await expect(fault.locator('#save-status')).toHaveText(/^Guardado en este navegador · revisión \d+$/);
    await expect(fault.locator('#storage-warning')).toBeHidden();
    await fault.reload(); await ready(fault);
    await expect(fault.locator('#notes')).toHaveValue('Escritura rescatada desde Reintentar');
  });
  await check('RUI-05', 'Fallo de lectura de historial se explica y permite descargar escritura visible; un reintento reabre versiones', fault, async () => {
    await fault.evaluate(() => { window.__failHistory = true; });
    await fault.locator('#recovery-summary').focus(); await fault.keyboard.press('Enter');
    await expect(fault.locator('#history-count')).toHaveText('No se ha podido abrir el historial. Tu escritura visible sigue aquí.');
    await fault.locator('#download-history').click();
    await expect(fault.locator('#storage-warning')).toContainText('No se pudo leer el historial');
    expect(await download(fault, 'Descargar mi escritura visible', 'visible-while-history-unread.txt')).toContain('Escritura rescatada desde Reintentar');
    await fault.locator('#storage-warning').screenshot({ path: path.join(out, 'history-read-failure.png') });
    await fault.evaluate(() => { window.__failHistory = false; });
    await fault.getByRole('button', { name: 'Reintentar guardado y recuperar pendientes', exact: true }).click();
    await expect(fault.locator('#history-count')).toContainText('versiones conservadas en este navegador');
    await expect(fault.locator('#writing-history')).toContainText('Escritura rescatada desde Reintentar');
    await expect(fault.locator('#storage-warning')).toBeHidden();
  });
  await faultContext.tracing.stop({ path: path.join(out, 'retry-and-history-trace.zip') }); await faultContext.close();
  report.sourceHashesAfter = {};
  for (const name of Object.keys(report.sourceHashes)) report.sourceHashesAfter[name] = hash(path.join(missionRoot, 'cases/claros', name));
  report.sourcesStable = JSON.stringify(report.sourceHashes) === JSON.stringify(report.sourceHashesAfter);
  report.status = report.checks.every(c => c.result === 'passed') && !report.errors.length && report.sourcesStable ? 'passed' : 'failed';
  save(); console.log(JSON.stringify({output: out, status: report.status, checks: report.checks.map(c=>({id:c.id,result:c.result})), sourcesStable: report.sourcesStable}));
  if (report.status !== 'passed') throw new Error('Hay contracasos de interfaz de recuperación sin resolver; consultar verification.json.');
}, { label: 'claros-rc2-recovery-ui', lifecyclePath: path.join(out, 'lifecycle.json') }).catch(error => { report.status = 'failed'; report.failure = error.stack; save(); console.error(error.message); process.exitCode = 1; });

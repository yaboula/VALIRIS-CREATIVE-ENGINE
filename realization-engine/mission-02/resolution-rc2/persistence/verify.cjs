/* Focused RC2 evidence. The first two episodes repeat the auditor's ordinary actions. */
const { observe, missionRoot } = require('../../scripts/browser.cjs');
const { expect } = require('playwright/test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const baseline = process.argv.includes('--baseline');
const source = baseline ? path.join(missionRoot, 'resolution-rc2/header/rc1-sources') : path.join(missionRoot, 'cases/claros');
const out = path.join(__dirname, (baseline ? 'rc1-' : 'rc2-') + new Date().toISOString().replaceAll(':', '-'));
fs.mkdirSync(out, { recursive: false });
const hash = p => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const files = baseline ? ['app.js', 'index.html', 'style.css'] : ['app.js', 'index.html', 'style.css', 'persistence.js', 'persistence.css'];
const identities = () => Object.fromEntries(files.map(f => [f, hash(path.join(source, f))]));
fs.mkdirSync(path.join(out,'sources'));
for (const file of files) fs.copyFileSync(path.join(source,file),path.join(out,'sources',file));
fs.copyFileSync(__filename,path.join(out,'verify-as-run.cjs.txt'));
const report = { schema: 1, startedAt: new Date().toISOString(), candidate: baseline ? 'RC1 exacta' : 'RC2 working sources',
  sourceBefore: identities(), runnerSha256: hash(__filename), helperSha256: hash(path.join(missionRoot, 'scripts/browser.cjs')),
  audit: { commit: '0d09e2304643aa68a915efd847db874b6105bddd', archiveSha256: 'cd1a7561f9cb10d63f282d1106c57ec3590ce2af231b03c54ebe937dda5e443d',
    originals: ['VALIRIS_M3/scripts/observe_candidates.py', 'VALIRIS_M3/scripts/focused_followup.py'],
    firstTwoEpisodes: 'Mismos textos, viewport 1280×800, pestañas ordinarias, acciones y esperas 250/100 ms; sólo se añade espera de apertura para la autoridad async de RC2. Sin inyección de storage.' },
  checks: [], errors: [], limits: ['Chromium headless local; no nube, otros dispositivos ni supervivencia al borrado del almacenamiento.', 'Las inyecciones se identifican por escenario y no equivalen a fallos naturales observados.'] };
const flushReport = () => fs.writeFileSync(path.join(out, 'results.json'), JSON.stringify(report, null, 2) + '\n');
async function ready(page) { if (!baseline) await page.waitForSelector('html[data-storage-ready="true"]'); else await page.locator('#notes').waitFor(); }
async function data(page) {
  if (baseline) return page.evaluate(() => ({ document: JSON.parse(localStorage.getItem('valiris.claros.essay.v1')), revisions: [], operations: [] }));
  return page.evaluate(() => new Promise((resolve, reject) => {
    const request = indexedDB.open('valiris.claros.v3', 1);
    request.onerror = () => reject(request.error.message);
    request.onsuccess = () => {
      const db = request.result, tx = db.transaction(['documents', 'revisions', 'operations']); const result = {};
      tx.objectStore('documents').get('essay').onsuccess = e => result.document = e.target.result;
      for (const name of ['revisions', 'operations']) tx.objectStore(name).getAll().onsuccess = e => result[name] = e.target.result;
      tx.oncomplete = () => { db.close(); resolve(result); };
      tx.onabort = () => { db.close(); reject(tx.error?.message); };
    };
  }));
}
async function settled(page) { await page.waitForFunction(() => inFlight.size === 0); }
async function saved(page) { await settled(page); await expect(page.locator('#save-status')).toContainText('Guardado en este navegador'); }
async function snapshot(page, name) { await page.locator('.essay-section').screenshot({ path: path.join(out, name + '.png') }); }
async function journals(page) { return page.evaluate(() => Object.keys(localStorage).filter(k => k.startsWith('valiris.claros.recovery.v3.')).map(k => ({ key:k, raw:localStorage.getItem(k) }))); }

observe(async ({ browser, baseURL, runtime }) => {
  report.runtime = runtime;
  const url = baseURL + '/';
  async function scenario(name, fn, options = {}) {
    const context = await browser.newContext({ viewport: { width:1280, height:800 }, locale: 'es-ES', acceptDownloads:true });
    const errors = [];
    context.on('page', p => p.on('pageerror', e => errors.push(e.message)));
    try {
      const detail = await fn(context);
      assert.deepEqual(errors, [], 'No unexpected page errors');
      report.checks.push({ name, passed:true, ...options, detail });
    } catch (error) {
      report.checks.push({ name, passed:false, ...options, error:{name:error.name,message:error.message,stack:error.stack}, pageErrors:errors });
    } finally { await context.close(); flushReport(); }
  }
  async function tabs(context, count = 2) {
    const pages = [];
    for (let i=0;i<count;i++) { const p=await context.newPage(); await p.goto(url); await ready(p); pages.push(p); }
    return pages;
  }
  for (const kind of ['filter', 'reference']) await scenario('Auditor MAT-01: ' + kind, async context => {
    const [a,b]=await tabs(context);
    const text=kind==='filter'?'Texto propio guardado desde pestaña A.':'SEGUNDO ENSAYO: texto guardado A.';
    await a.locator('#notes').fill(text); await a.waitForTimeout(250);
    const before=await data(a);
    if(kind==='filter') await b.locator('[data-filter="t04"]').click();
    else { await b.locator('[data-open="garden"]').click(); await b.locator('#add-reference').click(); }
    await a.waitForTimeout(100);
    const after=await data(a), status=await a.locator('#save-status').innerText(), visible=await a.locator('#notes').inputValue();
    await snapshot(a,kind+'-before-reload');
    await a.reload();await ready(a);const reloaded=await a.locator('#notes').inputValue();
    await snapshot(a,kind+'-after-reload');
    assert.equal(before.document.notes,text);assert.equal(visible,text);
    if(baseline) { assert.equal(after.document.notes,'');assert.equal(reloaded,'');assert.equal(status,'Guardado en este navegador'); }
    else { assert.equal(after.document.notes,text);assert.equal(reloaded,text);assert(after.revisions.some(r=>r.value===text)); }
    return {before,after,status,visible,reloaded,expected:baseline?'Original defect reproduced':'Writing survives the ordinary stale-tab operation'};
  },{injection:'none'});
  if(baseline)return;

  await scenario('Different fields survive concurrent editing',async context=>{
    const[a,b]=await tabs(context);
    await a.locator('#notes').focus();await b.locator('#intention').focus();
    await Promise.all([a.locator('#notes').fill('Notas A, independientes.'),b.locator('#intention').fill('Intención B, independiente.')]);
    await Promise.all([settled(a),settled(b)]);
    const stored=await data(a);assert.equal(stored.document.notes,'Notas A, independientes.');assert.equal(stored.document.intention,'Intención B, independiente.');
    assert.equal(stored.document.conflicts.notes.length+stored.document.conflicts.intention.length,0);
    return stored;
  });
  await scenario('Same-field ordinary editing preserves two versions across reload and UI resolution',async context=>{
    const[a,b]=await tabs(context);
    await b.locator('#notes').focus();await a.locator('#notes').fill('Versión A: reparar el banco.');await saved(a);
    await b.locator('#notes').fill('Versión B: sostener las piezas.');await settled(b);
    let stored=await data(a);assert.equal(stored.document.notes,'Versión A: reparar el banco.');assert.equal(stored.document.conflicts.notes[0].value,'Versión B: sostener las piezas.');
    await b.reload();await ready(b);await b.locator('#recovery-summary').click();
    await expect(b.locator('#writing-conflicts')).toContainText('Versión A: reparar el banco.');await expect(b.locator('#writing-conflicts')).toContainText('Versión B: sostener las piezas.');
    await snapshot(b,'conflict-both-versions');
    await b.locator('#writing-conflicts .writing-version').filter({hasText:'Versión B: sostener las piezas.'}).getByRole('button').click();
    await saved(b);stored=await data(b);assert.equal(stored.document.notes,'Versión B: sostener las piezas.');assert.equal(stored.document.conflicts.notes.length,0);
    assert(stored.revisions.some(r=>r.value==='Versión A: reparar el banco.'));
    await b.reload();await ready(b);assert.equal(await b.locator('#notes').inputValue(),'Versión B: sostener las piezas.');return stored;
  });
  await scenario('Rapid input queue keeps every revision including empty text',async context=>{
    const[a]=await tabs(context,1);
    await a.locator('#notes').focus();
    const values=['Uno','Uno dos','', 'Versión tras vaciar', 'Última escritura'];
    await a.evaluate(values=>{const e=document.querySelector('#notes');for(const value of values){e.value=value;e.dispatchEvent(new Event('input',{bubbles:true}));}},values);
    await saved(a);const stored=await data(a);assert.equal(stored.document.notes,values.at(-1));assert.equal(stored.document.conflicts.notes.length,0);
    for(const value of values)assert(stored.revisions.some(r=>r.value===value));return stored;
  },{injection:'Multiple input events in one JavaScript task to force unconfirmed predecessors; actual input handler and IndexedDB.'});
  await scenario('Stale resolution retains a third branch arriving later',async context=>{
    const[a,b,c]=await tabs(context,3);
    await b.locator('#notes').focus();await c.locator('#notes').focus();
    await a.locator('#notes').fill('Rama A');await saved(a);
    await b.locator('#notes').fill('Rama B');await settled(b);
    const seen=(await data(a)).document;
    await c.locator('#notes').fill('Rama C');await settled(c);
    const result=await a.evaluate(async seen=>{
      const op=essayStore.makeOperation({kind:'write',field:'notes',value:'Rama B',base:seen.heads.notes,resolve:seen.conflicts.notes.map(x=>x.id),restore:seen.conflicts.notes[0].id});
      essayStore.stage(op);return essayStore.submit(op);
    },seen);
    assert.equal(result.document.notes,'Rama B');assert.deepEqual(result.document.conflicts.notes.map(x=>x.value),['Rama C']);
    return {seen,result};
  },{injection:'Resolution command carries the exact heads displayed before C; semantic transaction boundary, not a localStorage lock.'});
  await scenario('Conflict branch keeps later typing without overwriting canonical writing',async context=>{
    const[a,b]=await tabs(context);
    await b.locator('#notes').focus();await a.locator('#notes').fill('Principal A');await saved(a);
    await b.locator('#notes').fill('Rama B');await settled(b);
    await b.locator('#notes').fill('Rama B ampliada');await settled(b);
    const stored=await data(b);assert.equal(stored.document.notes,'Principal A');assert.deepEqual(stored.document.conflicts.notes.map(x=>x.value),['Rama B ampliada']);
    assert(stored.revisions.some(r=>r.value==='Rama B'));return stored;
  });
  await scenario('Simultaneous first migration has one essay identity and preserves the legacy key',async context=>{
    const fixture={schema:2,intention:'Legado',notes:'Escritura anterior íntegra',references:[],sourceState:'original',sourceVersion:1,filter:'all'};
    await context.addInitScript(f=>{if(location.protocol==='http:'&&localStorage.getItem('valiris.claros.essay.v1')===null)localStorage.setItem('valiris.claros.essay.v1',JSON.stringify(f));},fixture);
    const a=await context.newPage(),b=await context.newPage();await Promise.all([a.goto(url),b.goto(url)]);await Promise.all([ready(a),ready(b)]);
    const[da,db]=await Promise.all([data(a),data(b)]);assert.equal(da.document.essayId,db.document.essayId);assert.equal(da.document.notes,fixture.notes);assert.equal(da.revisions.length,2);
    assert.equal(await a.evaluate(()=>localStorage.getItem('valiris.claros.essay.v1')),JSON.stringify(fixture));return{a:da,b:db};
  },{injection:'Known schema-2 legacy fixture before navigation; concurrent bootstrap is real IndexedDB.'});
  await scenario('Legacy RC1 writes after migration cannot replace the RC2 authority',async context=>{
    const[a]=await tabs(context,1);await a.locator('#notes').fill('Autoridad RC2');await saved(a);
    await a.evaluate(()=>localStorage.setItem('valiris.claros.essay.v1',JSON.stringify({schema:2,intention:'',notes:'Pestaña RC1 obsoleta',references:[],sourceState:'original',sourceVersion:1,filter:'t04'})));
    await a.reload();await ready(a);assert.equal(await a.locator('#notes').inputValue(),'Autoridad RC2');return await data(a);
  },{injection:'Simulated legacy-version write to its old key; RC2 never reimports over an existing document.'});
  await scenario('Two concurrent reference additions both survive and never include writing payloads',async context=>{
    const[a,b]=await tabs(context);await a.locator('#notes').fill('Texto antes de dos incorporaciones');await saved(a);
    await a.locator('[data-open="bench"]').click();await b.locator('[data-open="garden"]').click();
    await Promise.all([a.locator('#add-reference').click(),b.locator('#add-reference').click()]);await Promise.all([settled(a),settled(b)]);
    const stored=await data(a);assert.deepEqual(stored.document.references.map(r=>r.id).sort(),['bench','garden']);assert.equal(stored.document.notes,'Texto antes de dos incorporaciones');return stored;
  });
  await scenario('Stale reference undo rejects a later reference edit but preserves unrelated writing',async context=>{
    const[a,b]=await tabs(context);await a.locator('[data-open="bench"]').click();await a.locator('#add-reference').click();await settled(a);await a.keyboard.press('Escape');
    await a.locator('[data-reference-id="bench"]').getByRole('button',{name:'Quitar referencia: El banco que volvió al patio'}).click();await settled(a);
    await b.reload();await ready(b);await b.locator('[data-open="bench"]').click();await b.locator('#add-reference').click();await settled(b);await b.keyboard.press('Escape');
    await b.locator('#notes').fill('Escritura posterior al quitar');await saved(b);
    await a.locator('#undo-reference').click();await settled(a);
    await expect(a.locator('#essay-status')).toContainText('cambió en otra pestaña');const stored=await data(a);assert.equal(stored.document.references.length,1);assert.equal(stored.document.notes,'Escritura posterior al quitar');return stored;
  });
  await scenario('Withdrawal and reopening cannot restore a historical excerpt through an old undo',async context=>{
    const[a,b]=await tabs(context);await a.locator('[data-open="bench"]').click();await a.locator('#add-reference').click();await settled(a);await a.keyboard.press('Escape');
    await a.locator('[data-reference-id="bench"]').getByRole('button',{name:'Quitar referencia: El banco que volvió al patio'}).click();await settled(a);
    await b.reload();await ready(b);await b.locator('.scenario summary').click();await b.locator('#source-state').selectOption('withdrawn');await settled(b);
    await b.locator('#source-state').selectOption('original');await settled(b);
    await a.locator('#undo-reference').click();await settled(a);const stored=await data(a);assert.equal(stored.document.references[0].excerpt,'');
    assert.equal(stored.document.withdrawalEpoch,1);assert(!JSON.stringify(stored.revisions).includes('Las piezas estaban bien'));return stored;
  });
  await scenario('Abort after a successful IDB request does not announce a commit or delete recovery',async context=>{
    const[a]=await tabs(context,1);await a.locator('#notes').fill('Confirmado antes del fallo');await saved(a);
    await a.evaluate(()=>{
      window.originalPut=IDBObjectStore.prototype.put;window.abortNext=true;
      IDBObjectStore.prototype.put=function(value,...rest){const req=window.originalPut.call(this,value,...rest);if(this.name==='documents'&&window.abortNext){window.abortNext=false;req.addEventListener('success',()=>this.transaction.abort());}return req;};
    });
    await a.locator('#notes').fill('Debe sobrevivir al aborto');await settled(a);await expect(a.locator('#save-status')).toHaveText('Guardado sin confirmar');
    const afterAbort=await data(a),pending=await journals(a);assert.equal(afterAbort.document.notes,'Confirmado antes del fallo');assert.equal(pending.length,1);assert.equal(await a.locator('#notes').inputValue(),'Debe sobrevivir al aborto');
    await snapshot(a,'aborted-transaction');
    await a.evaluate(()=>IDBObjectStore.prototype.put=window.originalPut);await a.getByRole('button',{name:'Reintentar guardado y recuperar pendientes'}).click();await saved(a);
    const recovered=await data(a);assert.equal(recovered.document.notes,'Debe sobrevivir al aborto');assert.equal((await journals(a)).length,0);return{afterAbort,pending,recovered};
  },{injection:'Abort on documents.put success before transaction.oncomplete; tests transaction atomicity and honest status.'});
  await scenario('Close before transaction submission recovers synchronous text journal',async context=>{
    const[a]=await tabs(context,1);
    await a.evaluate(()=>{const original=essayStore.commit.bind(essayStore);essayStore.commit=async op=>{await new Promise(r=>setTimeout(r,5000));return original(op);};});
    await a.locator('#notes').fill('Escritura al cerrar inmediatamente');const pending=await journals(a);assert.equal(pending.length,1);
    await a.close();const b=await context.newPage();await b.goto(url);await ready(b);
    assert.equal(await b.locator('#notes').inputValue(),'Escritura al cerrar inmediatamente');assert.equal((await journals(b)).length,0);return{pending,recovered:await data(b)};
  },{injection:'Delay commit entry by 5 seconds; page closes without awaiting unload, journal is created by real input handler.'});
  await scenario('Replay after commit-before-journal-cleanup is idempotent',async context=>{
    const[a]=await tabs(context,1);
    await a.evaluate(()=>{window.originalRemove=Storage.prototype.removeItem;Storage.prototype.removeItem=function(key){if(key.startsWith('valiris.claros.recovery.v3.'))return;return window.originalRemove.call(this,key);};});
    await a.locator('#notes').fill('Una operación, una revisión');await saved(a);const before=await data(a),pending=await journals(a);assert.equal(pending.length,1);
    await a.reload();await ready(a);const after=await data(a);assert.equal(after.document.revision,before.document.revision);assert.equal(after.revisions.length,before.revisions.length);assert.equal((await journals(a)).length,0);return{before,pending,after};
  },{injection:'Suppress only post-commit journal deletion to reproduce the crash window.'});
  await scenario('Unavailable IndexedDB keeps pending writing and recovers after retry',async context=>{
    const[a]=await tabs(context,1);
    await a.evaluate(()=>{window.originalTransaction=IDBDatabase.prototype.transaction;IDBDatabase.prototype.transaction=function(names,mode,...rest){if(mode==='readwrite')throw new DOMException('Injected unavailable storage','QuotaExceededError');return window.originalTransaction.call(this,names,mode,...rest);};});
    await a.locator('#notes').fill('Pendiente cuando falla IndexedDB');await settled(a);await expect(a.locator('#save-status')).toHaveText('Guardado sin confirmar');assert.equal((await journals(a)).length,1);
    await a.evaluate(()=>IDBDatabase.prototype.transaction=window.originalTransaction);await a.getByRole('button',{name:'Reintentar guardado y recuperar pendientes'}).click();await saved(a);
    assert.equal((await data(a)).document.notes,'Pendiente cuando falla IndexedDB');return await data(a);
  },{injection:'Readwrite transaction throws QuotaExceededError; journal stays available.'});
  await scenario('Both storage mechanisms unavailable keep truthful status and downloadable visible writing',async context=>{
    const[a]=await tabs(context,1);
    await a.evaluate(()=>{
      const original=IDBDatabase.prototype.transaction;IDBDatabase.prototype.transaction=function(names,mode,...rest){if(mode==='readwrite')throw new DOMException('Injected IDB failure','QuotaExceededError');return original.call(this,names,mode,...rest);};
      Storage.prototype.setItem=function(){throw new DOMException('Injected localStorage failure','QuotaExceededError');};
    });
    await a.locator('#notes').fill('Sólo en esta página: copia imprescindible');await settled(a);await expect(a.locator('#save-status')).toHaveText('Guardado sin confirmar');assert.equal((await journals(a)).length,0);
    const event=a.waitForEvent('download');await a.getByRole('button',{name:'Descargar mi escritura visible',exact:true}).click();const download=await event;await download.saveAs(path.join(out,'both-storage-failed.txt'));
    assert(fs.readFileSync(path.join(out,'both-storage-failed.txt'),'utf8').includes('Sólo en esta página: copia imprescindible'));
    return{status:await a.locator('#save-status').innerText(),visible:await a.locator('#notes').inputValue(),stored:await data(a),guarantee:'No reload guarantee claimed when both mechanisms fail.'};
  },{injection:'IDB write and localStorage setItem both throw; manual export remains available.'});
  await scenario('Concurrency remains safe without notification delivery',async context=>{
    await context.addInitScript(()=>{
      window.BroadcastChannel=undefined;
      const add=window.addEventListener.bind(window);window.addEventListener=(type,...rest)=>{if(!['storage','focus'].includes(type))add(type,...rest);};
      const docAdd=document.addEventListener.bind(document);document.addEventListener=(type,...rest)=>{if(type!=='visibilitychange')docAdd(type,...rest);};
    });
    const[a,b]=await tabs(context);await a.locator('#notes').fill('Guardado sin avisos entre pestañas');await saved(a);
    await b.locator('[data-filter="s02"]').click();await settled(b);await b.locator('[data-open="garden"]').click();await b.locator('#add-reference').click();await settled(b);
    await a.reload();await ready(a);assert.equal(await a.locator('#notes').inputValue(),'Guardado sin avisos entre pestañas');return await data(a);
  },{injection:'BroadcastChannel, storage/focus/visibility notifications suppressed; transaction remains the only correctness authority.'});
}, { root:source, label:baseline?'MAT-01 RC1 exact episodes':'MAT-01 RC2 focused concurrency', lifecyclePath:path.join(out,'observation.json') })
.catch(error=>{report.errors.push({message:error.message,stack:error.stack});})
.finally(()=>{
  report.sourceAfter=identities();report.sourcesStable=JSON.stringify(report.sourceAfter)===JSON.stringify(report.sourceBefore);
  report.finishedAt=new Date().toISOString();report.passed=report.errors.length===0&&report.checks.every(c=>c.passed)&&report.sourcesStable;flushReport();
  console.log(JSON.stringify({out,passed:report.passed,checks:report.checks.length,failed:report.checks.filter(c=>!c.passed).map(c=>c.name)}));if(!report.passed)process.exitCode=1;
});

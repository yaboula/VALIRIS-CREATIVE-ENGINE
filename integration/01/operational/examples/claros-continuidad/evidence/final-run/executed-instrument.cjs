/* New B/C/E self-verification, with real UI file selection and actual earlier export.
   This is an integration exercise, not a relabelled RC2 audit. */
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const sourceRoot = [path.resolve(__dirname,'../../..'),path.resolve(__dirname,'../../../../..')]
  .find(candidate=>fs.existsSync(path.join(candidate,'realization-engine/mission-02/scripts/browser.cjs')));
if (!sourceRoot) throw new Error('The complete VALIRIS distribution is required.');
const { observe } = require(path.join(sourceRoot,'realization-engine/mission-02/scripts/browser.cjs'));
const root = path.resolve(__dirname, '..');
const stage = process.env.CLAROS_SOURCE_STAGE || 'final';
if (!['C','final'].includes(stage)) throw new Error('CLAROS_SOURCE_STAGE must be C or final.');
const productRoot = stage === 'C' ? path.join(root,'evidence/refinement-source') : root;
const productPath = stage === 'C' ? '/evidence/refinement-source/' : '/';
const output = path.join(root, 'evidence', process.argv[2] || 'refinement-run');
if (fs.existsSync(output)) throw new Error('Use a new evidence directory.');
fs.mkdirSync(output, {recursive:true});
const sha = p => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const sourceNames = ['index.html','app.js','style.css','persistence.js','persistence.css','portable-writing.js','portable-writing.css'];
const checks = [], record = (name, data) => checks.push({name, status:'PASS', ...data});
const archivePath = path.join(root, 'evidence/before-run/claros-versiones-escritura.json');
const incoming = JSON.parse(fs.readFileSync(archivePath,'utf8'));
const importedNotes = incoming.revisions.find(r => r.field === 'notes' && r.value).value;
const report = {kind:process.env.REQUIRE_VISIBLE_ADOPTION==='1'?'new-integration-exercise-C-E':'new-integration-exercise-C',stage,status:'RUNNING',checks,
  sources:Object.fromEntries(sourceNames.map(n=>[n,sha(path.join(productRoot,n))])),instrument:sha(__filename),
  inputArchive:{path:'evidence/before-run/claros-versiones-escritura.json',sha256:sha(archivePath)},
  limits:['Chromium headless in isolated contexts; no human reception or assistive technology observation',
    'Only personal writing is continued; full essay identity, references and source state are not imported',
    'Not an independent audit or a rerun of the complete RC2 suite']};
const waitReady = page => page.waitForFunction(()=>document.documentElement.dataset.storageReady === 'true');
const settled = page => page.evaluate(async () => {await essayStore.tail; return essayStore.read();});
const openRecovery = async page => {if (!await page.locator('#writing-recovery').evaluate(e=>e.open)) await page.locator('#writing-recovery summary').click();};
const uploadObject = (page, value, name='fixture.json') => page.locator('#open-writing').setInputFiles({name,mimeType:'application/json',buffer:Buffer.from(JSON.stringify(value))});
observe(async ({browser,baseURL,runtime})=>{
  report.runtime=runtime;
  const context=await browser.newContext({viewport:{width:1365,height:900},acceptDownloads:true});
  await context.tracing.start({screenshots:true,snapshots:true,sources:true});
  const page=await context.newPage(), errors=[];
  context.on('page',p=>p.on('pageerror',e=>errors.push(e.message)));
  page.on('pageerror',e=>errors.push(e.message));
  try {
    const original=await context.newPage();
    await original.goto(baseURL+'/evidence/before-source/'); await waitReady(original);
    await original.locator('#notes').fill('Texto exclusivo de la realización canónica');
    await original.locator('#essay-title').click(); await settled(original);
    await page.goto(baseURL+productPath); await waitReady(page);
    assert.equal(await page.locator('#notes').inputValue(),'');
    record('Exercise storage is isolated from original Claros at the same origin');

    await page.getByRole('button',{name:'Comparar banco y jardineras'}).click();
    await page.getByRole('button',{name:'Llevar ambos relatos a mi ensayo'}).click();
    await page.getByRole('button',{name:'Ir a mi escritura',exact:true}).filter({visible:true}).click();
    await page.locator('#intention').fill('Averiguar qué puedo conservar de mi macetero');
    await page.locator('#notes').fill('Ya he medido mi espacio. Esta nota debe poder recuperarse.');
    await page.locator('#essay-title').click();
    await page.locator('.scenario summary').click();
    await page.locator('#source-state').selectOption('withdrawn');
    const initial=await settled(page);
    assert.equal(initial.sourceState,'withdrawn');
    assert.equal(initial.references.find(r=>r.id==='bench').excerpt,'');
    await openRecovery(page);
    await page.locator('#open-writing').setInputFiles(archivePath);
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('Copia abierta'));
    assert.deepEqual(await settled(page),initial);
    assert.equal(await page.locator('#portable-versions .writing-version').count(),incoming.revisions.length);
    assert.notEqual(initial.essayId,incoming.essayId);
    record('Actual exported history opens across essay contexts without writing or adopting identity',{incomingVersions:incoming.revisions.length});
    await page.locator('#portable-writing').screenshot({path:path.join(output,'preview-desktop.png')});

    await page.locator('#portable-versions [data-field="notes"]').filter({hasText:importedNotes}).getByRole('button').click();
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('Has traído'));
    const continued=await settled(page);
    assert.equal(continued.notes,importedNotes);
    assert.equal(continued.intention,initial.intention);
    assert.deepEqual(continued.references,initial.references);
    assert.equal(continued.sourceState,'withdrawn'); assert.equal(continued.essayId,initial.essayId);
    const history=await page.evaluate(()=>essayStore.history());
    assert(history.some(r=>r.value===initial.notes));
    assert(history.some(r=>r.value===importedNotes && r.essayId===initial.essayId));
    record('One explicit choice continues notes while preserving prior text, current identity, intention and withdrawn-source authority');
    const focus=await page.evaluate(()=>{const e=document.activeElement,r=e.getBoundingClientRect();return {id:e.id,top:r.top,bottom:r.bottom,viewport:innerHeight,fullyVisible:r.top>=0&&r.bottom<=innerHeight};});
    report.localObservation={kind:'adoption-focus',...focus};
    await page.screenshot({path:path.join(output,'after-choice-viewport.png')});
    if (process.env.REQUIRE_VISIBLE_ADOPTION==='1') {assert.equal(focus.id,'notes');assert.equal(focus.fullyVisible,true);record('E: adopting text returns the chosen writing field visibly to the viewport',{focus});}
    await page.reload();await waitReady(page);
    assert.equal(await page.locator('#notes').inputValue(),importedNotes);
    assert.equal(await page.locator('#portable-preview').isVisible(),false);
    assert.deepEqual((await settled(page)).references,initial.references);
    record('Chosen writing survives reload; preview itself is transient and references remain unchanged');
    await original.reload();await waitReady(original);
    assert.equal(await original.locator('#notes').inputValue(),'Texto exclusivo de la realización canónica');
    record('Original Claros state remains intact after variant continuation');
    await original.close();

    await openRecovery(page);
    const beforeInvalid=await settled(page);
    for (const [label,archive] of [
      ['unknown-schema',{...incoming,schema:77}],
      ['mixed-identity',{...incoming,revisions:incoming.revisions.map((r,i)=>i? r : {...r,essayId:'foreign-essay'})}],
      ['duplicate-version',{...incoming,revisions:[...incoming.revisions,incoming.revisions[0]]}],
      ['unknown-field',{...incoming,revisions:incoming.revisions.map((r,i)=>i? r : {...r,field:'sourceState'})}]
    ]) {
      await uploadObject(page,archive,label+'.json');
      await page.waitForFunction(()=>!document.querySelector('#portable-status').textContent.startsWith('Abriendo'));
      assert.equal(await page.locator('#portable-preview').isVisible(),false);
      assert.deepEqual(await settled(page),beforeInvalid);
      record('Unrecognized archive rejected without partial adoption: '+label);
    }
    await page.locator('#open-writing').setInputFiles({name:'invalid.json',mimeType:'application/json',buffer:Buffer.from('{incomplete')});
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('No se pudo leer'));
    assert.deepEqual(await settled(page),beforeInvalid);record('Malformed JSON leaves current document intact');
    await page.locator('#open-writing').setInputFiles({name:'large.json',mimeType:'application/json',buffer:Buffer.alloc(8*1024*1024+1,32)});
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.includes('supera'));
    assert.deepEqual(await settled(page),beforeInvalid);record('Documented reading size bound leaves current document intact');

    const inert='<img src=x onerror="window.portablePayloadRan=true"> texto que sigue siendo escritura';
    const synthetic={...incoming,revisions:[{...incoming.revisions[0],value:inert}]};
    await uploadObject(page,synthetic,'texto-literal.json');
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('Copia abierta'));
    assert.equal(await page.locator('#portable-versions img').count(),0);
    assert.equal(await page.locator('#portable-versions pre').innerText(),inert);
    assert.equal(await page.evaluate(()=>Boolean(window.portablePayloadRan)),false);
    assert.deepEqual(await settled(page),beforeInvalid);
    record('Imported markup is rendered as inert text during preview');
    await page.locator('#portable-close').click();
    assert.equal(await page.locator('#portable-preview').isVisible(),false);
    assert.deepEqual(await settled(page),beforeInvalid);record('Closing the copy does not mutate writing or references');

    await page.locator('#open-writing').setInputFiles(archivePath);
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('Copia abierta'));
    // Controlled same-field concurrent write injected at the transaction boundary.
    // UI initiates the adoption; an independent writer commits after its base was captured.
    await page.evaluate(priorBase=>{
      const originalSubmit=essayStore.submit.bind(essayStore); let injected=false;
      essayStore.submit=async operation=>{
        if (!injected && operation.kind==='write' && operation.restore) {
          injected=true;
          const other=new ClarosStore({freshState,readLegacy:readState});
          await other.initialize(); const doc=await other.read();
          await other.submit(other.makeOperation({kind:'write',field:'notes',value:'Rama pendiente previa conservada',base:priorBase}));
          await other.submit(other.makeOperation({kind:'write',field:'notes',value:'Edición concurrente conservada',base:doc.heads.notes}));
          other.channel?.close(); other.db?.close();
        }
        return originalSubmit(operation);
      };
    },initial.heads.notes);
    await page.locator('#portable-versions [data-field="notes"]').filter({hasText:importedNotes}).getByRole('button').click();
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('Llegó otra edición'));
    const conflicted=await settled(page);
    assert.equal(conflicted.notes,'Edición concurrente conservada');
    assert(conflicted.conflicts.notes.some(r=>r.value===importedNotes));
    assert(conflicted.conflicts.notes.some(r=>r.value==='Rama pendiente previa conservada'));
    assert.deepEqual(conflicted.references,initial.references);
    record('Concurrent write at adoption keeps both texts and does not resolve existing branches implicitly',{injection:'Independent ClarosStore writer at submit boundary; not a naturalistic timing claim'});

    await page.reload(); await waitReady(page);await openRecovery(page);
    await page.locator('#open-writing').setInputFiles(archivePath);
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('Copia abierta'));
    const snapshot=await settled(page);
    await page.evaluate(()=>{essayStore.submit=async()=>{throw new Error('Injected persistence denial');};});
    await page.locator('#portable-versions [data-field="notes"]').filter({hasText:importedNotes}).getByRole('button').click();
    await page.waitForFunction(()=>document.querySelector('#portable-status').textContent.includes('no se ha confirmado'));
    assert.equal(await page.locator('#save-status').innerText(),'Guardado sin confirmar');
    assert.deepEqual(await page.evaluate(()=>essayStore.read()),snapshot);
    assert.equal(await page.locator('#notes').inputValue(),importedNotes);
    record('Injected write denial preserves visible text and explicitly withholds saved confirmation');
    // A fresh context supplies unmodified rendering evidence after the injected failures.
    const clean=await browser.newContext({viewport:{width:320,height:900}});
    const narrow=await clean.newPage();narrow.on('pageerror',e=>errors.push(e.message));
    await narrow.goto(baseURL+productPath);await waitReady(narrow);await openRecovery(narrow);
    await narrow.locator('#open-writing').setInputFiles(archivePath);
    await narrow.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('Copia abierta'));
    await narrow.locator('#portable-writing').screenshot({path:path.join(output,'preview-narrow.png')});
    const geometry=await narrow.evaluate(()=>({innerWidth,scrollWidth:document.documentElement.scrollWidth}));
    assert.equal(geometry.scrollWidth,320);record('320px preview keeps page extent within viewport',{geometry});
    if (process.env.REQUIRE_VISIBLE_ADOPTION==='1') {
      const choose=narrow.locator('#portable-versions [data-field="notes"]').filter({hasText:importedNotes}).getByRole('button');
      await choose.focus(); await choose.press('Enter');
      await narrow.waitForFunction(()=>document.querySelector('#portable-status').textContent.startsWith('Has traído'));
      const focus=await narrow.evaluate(()=>{const e=document.activeElement,r=e.getBoundingClientRect();return {id:e.id,top:r.top,bottom:r.bottom,viewport:innerHeight,fullyVisible:r.top>=0&&r.bottom<=innerHeight};});
      assert.equal(focus.id,'notes');assert.equal(focus.fullyVisible,true);
      await narrow.screenshot({path:path.join(output,'after-choice-narrow-viewport.png')});
      record('E: keyboard adoption makes the chosen field visible at 320px',{focus});
    }
    await clean.close();
    assert.deepEqual(errors,[]);record('No page JavaScript errors observed');report.errors=errors;report.status='PASS';
  } finally {
    await context.tracing.stop({path:path.join(output,'trace.zip')});await context.close();
  }
},{root,label:'Claros integration C/E continuity',lifecyclePath:path.join(output,'lifecycle.json')})
.catch(error=>{report.status='FAIL';report.failure=error.stack;process.exitCode=1;})
.finally(()=>fs.writeFileSync(path.join(output,'results.json'),JSON.stringify(report,null,2)+'\n'));

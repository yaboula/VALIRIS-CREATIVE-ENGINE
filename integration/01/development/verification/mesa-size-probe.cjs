/* Focused cross-review reproduction: ordinary allowed notes plus retained history.
   No product-source changes and no direct application-state injection. */
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const repo=path.resolve(__dirname,'../../../..');
const {observe}=require(path.join(repo,'realization-engine/mission-02/scripts/browser.cjs'));
const root=path.join(repo,'integration/01/examples/mesa-de-montaje');
const out=path.join(__dirname,'mesa-size-probe');
if(fs.existsSync(out))throw Error('Do not overwrite an existing observation.');fs.mkdirSync(out);
const report={kind:'focused-cross-review',claim:'A state accepted and saved by ordinary editing exceeds its own recovery/import size bound',appSha256:crypto.createHash('sha256').update(fs.readFileSync(path.join(root,'app.js'))).digest('hex'),steps:[],status:'RUNNING'};
observe(async({browser,baseURL,runtime})=>{
 report.runtime=runtime;
 const context=await browser.newContext({viewport:{width:1440,height:1000},acceptDownloads:true}),page=await context.newPage();
 try{
  await page.goto(baseURL+'/');
  const ids=['umbral','manos','patio','inventario','silencio','salida'];let state;
  for(let i=0;i<36;i++){
   await page.locator('#select-'+ids[i%6]).click();
   await page.locator('#note-input').fill('n'.repeat(2996)+String(i).padStart(4,'0'));
   await page.getByRole('button',{name:'Aplicar a mi ensayo',exact:true}).click();
   state=await page.evaluate(()=>{const raw=localStorage.getItem('valiris.mesa-de-montaje.v1'),d=JSON.parse(raw);return {characters:raw.length,bytes:new TextEncoder().encode(raw).length,history:d.past.length,revision:d.revision,noteLength:d.draft[0].note.length,saveStatus:document.getElementById('save-status').textContent};});
   report.steps.push({appliedEdits:i+1,...state});
   if(state.characters>500000)break;
  }
  assert(state.characters>500000);assert.match(state.saveStatus,/Guardado en este navegador/);
  const rawBefore=await page.evaluate(()=>localStorage.getItem('valiris.mesa-de-montaje.v1'));
  const dl=page.waitForEvent('download');await page.getByRole('button',{name:'Guardar archivo',exact:true}).click();await(await dl).saveAs(path.join(out,'ordinary-export.json'));
  report.exportBytes=fs.statSync(path.join(out,'ordinary-export.json')).size;
  await page.locator('#import-file').setInputFiles(path.join(out,'ordinary-export.json'));
  report.importMessage=await page.locator('#announcement').textContent();assert.match(report.importMessage,/supera 500 KB/);
  await page.reload();
  report.afterReload={warning:await page.locator('#storage-warning-text').textContent(),saveStatus:await page.locator('#save-status').textContent(),visibleNoteLength:(await page.locator('#note-input').inputValue()).length,rawUnchanged:await page.evaluate(raw=>localStorage.getItem('valiris.mesa-de-montaje.v1')===raw,rawBefore)};
  assert.match(report.afterReload.warning,/supera el tamaño/);assert(report.afterReload.rawUnchanged);
  await page.screenshot({path:path.join(out,'after-reload.png'),fullPage:false});
  report.status='REPRODUCED';
 }finally{await context.close();}
},{root,label:'Mesa focused size-bound cross-review',lifecyclePath:path.join(out,'lifecycle.json')})
.catch(error=>{report.status='PROBE_FAILED';report.failure=error.stack;process.exitCode=1;})
.finally(()=>{fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2)+'\n');});

/* Focused M-01 regression: actual UI editing, download, reload and import.
   Synthetic large/legacy inputs are explicitly identified below. */
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),crypto=require('node:crypto'),assert=require('node:assert/strict');
let playwright;
try{playwright=require('playwright');}catch{if(!process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES)throw Error('Provide Playwright through NODE_PATH or the primary runtime.');playwright=require(path.join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES,'playwright'));}
const root=__dirname,key='valiris.mesa-de-montaje.v1';
const target=500000,archiveLimit=2*32*(48+6*(160+60+2000+3000)+128)+32*(48+6*(20+3000)+64)+4096+target;
const run='m01-run-'+new Date().toISOString().replace(/[:.]/g,'-'),out=path.join(root,'evidence',run);fs.mkdirSync(out,{recursive:true});
const hash=raw=>crypto.createHash('sha256').update(raw).digest('hex');
const report={kind:'focused-M-01-regression',startedAt:new Date().toISOString(),sourceHashes:Object.fromEntries(['app.js','index.html','styles.css','verify-size.cjs'].map(f=>[f,hash(fs.readFileSync(path.join(root,f)))])),policy:{ordinaryTargetBytes:target,archiveLimitBytes:archiveLimit,measure:'UTF-8 bytes; storage and export use identical compact JSON'},checks:[],steps:{},errors:[],cleanup:{}};
let browser,server,url;
const record=(name,detail={})=>report.checks.push({name,passed:true,...detail});
const raw=page=>page.evaluate(k=>localStorage.getItem(k),key);
const core=s=>({projectId:s.projectId,projectTitle:s.projectTitle,reference:s.reference,draft:s.draft,forms:s.forms,availableMinutes:s.availableMinutes,selectedId:s.selectedId,revision:s.revision});
async function download(page,name){const waiting=page.waitForEvent('download');await page.locator('#export-button').click();await(await waiting).saveAs(path.join(out,name));return fs.readFileSync(path.join(out,name),'utf8');}
async function open(page,text,name='copy.json'){await page.locator('#import-file').setInputFiles({name,mimeType:'application/json',buffer:Buffer.from(text)});await page.locator('#import-dialog').waitFor({state:'visible'});}
async function adopt(page){await page.locator('#confirm-import').click();await page.locator('#import-dialog').waitFor({state:'hidden'});}
async function context(){const c=await browser.newContext({viewport:{width:1280,height:1000}});c.on('page',p=>p.on('pageerror',e=>report.errors.push(String(e))));const p=await c.newPage();await p.goto(url);return {c,p};}
async function editingCase(label,makeNote){
 const {c,p}=await context();
 // Create the previous-workspace slot through the actual import controls.
 const seed=await download(p,label+'-initial.json');await open(p,seed);await adopt(p);
 const previous=await p.evaluate(k=>localStorage.getItem(k+'.previous'),key),reference=JSON.parse(seed).reference;
 const ids=reference.map(x=>x.id),expected=new Map();report.steps[label]=[];
 for(let i=0;i<29;i++){
  const id=ids[i%ids.length],note=makeNote(i);assert.equal(note.length,3000);
  await p.locator('#select-'+id).click();await p.locator('#note-input').fill(note);await p.locator('#apply-button').click();expected.set(id,note);
  const stored=await raw(p),state=JSON.parse(stored),bytes=Buffer.byteLength(stored);
  assert(bytes<=target);assert.equal(state.draft.find(x=>x.id===id).note,note);assert.deepEqual(state.reference,reference);
  assert.match(await p.locator('#save-status').innerText(),/Guardado/);
  report.steps[label].push({edit:i+1,utf8Bytes:bytes,utf16Units:stored.length,past:state.past.length,historyPruned:state.historyPruned});
 }
 let current=JSON.parse(await raw(p));for(const [id,note]of expected)assert.equal(current.draft.find(x=>x.id===id).note,note);
 assert(current.historyPruned>0);assert(current.past.length<29);
 assert.equal(await p.evaluate(k=>localStorage.getItem(k+'.previous'),key),previous);
 record(label+': 29 ordinary edits remain readable with all current notes, reference and previous recovery intact',{bytes:Buffer.byteLength(await raw(p)),past:current.past.length,historyPruned:current.historyPruned});
 // Keep an unapplied Unicode form while the history is already near its budget.
 await p.locator('#select-umbral').click();const pending='Pendiente: '+('漢🙂'.repeat(995));await p.locator('#note-input').fill(pending);
 current=JSON.parse(await raw(p));assert.equal(current.forms.umbral.note,pending);assert.deepEqual(current.reference,reference);
 const beforeReload=await raw(p),expectedCore=core(current),file=await download(p,label+'-export.json');
 assert.equal(file,beforeReload);assert(Buffer.byteLength(file)<=target);assert.equal(await p.evaluate(k=>localStorage.getItem(k+'.previous'),key),previous);
 await p.reload();assert.equal(await p.locator('#storage-warning').isVisible(),false);assert.equal(await p.locator('#note-input').inputValue(),pending);assert.match(await p.locator('#editor-state').innerText(),/aún no aplicada/);assert.deepEqual(core(JSON.parse(await raw(p))),expectedCore);
 record(label+': compact export equals stored bytes, reload preserves the complete pending form and retained horizon',{exportBytes:Buffer.byteLength(file),historyHelp:await p.locator('#history-help').innerText()});
 // Make the previous workspace distinguishable, then import and recover it.
 await p.locator('#available-minutes').fill('41');await p.locator('#available-minutes').press('Tab');const previousCore=core(JSON.parse(await raw(p)));
 await open(p,file);await adopt(p);assert.deepEqual(core(JSON.parse(await raw(p))),expectedCore);
 await p.locator('#restore-previous').click();await adopt(p);assert.deepEqual(core(JSON.parse(await raw(p))),previousCore);assert.equal(await p.locator('#note-input').inputValue(),pending);
 record(label+': exported file imports exactly and previous-workspace recovery retains current writing plus pending form');
 await p.screenshot({path:path.join(out,label+'-horizon.png'),fullPage:false});await c.close();
}
async function main(){
 server=http.createServer((req,res)=>{try{const request=decodeURIComponent(new URL(req.url,'http://localhost').pathname),file=path.resolve(root,'.'+(request==='/'?'/index.html':request));if(!file.startsWith(root+path.sep))throw Error('outside');res.writeHead(200,{'Content-Type':file.endsWith('.html')?'text/html; charset=utf-8':file.endsWith('.css')?'text/css; charset=utf-8':file.endsWith('.js')?'text/javascript; charset=utf-8':'application/octet-stream'});res.end(fs.readFileSync(file));}catch{res.writeHead(404);res.end('Not found');}});
 await new Promise((resolve,reject)=>{server.once('error',reject);server.listen(0,'127.0.0.1',resolve);});url='http://127.0.0.1:'+server.address().port;
 browser=await playwright.chromium.launch({headless:true,...(process.env.BROWSER_EXECUTABLE?{executablePath:process.env.BROWSER_EXECUTABLE}:{}),args:['--disable-dev-shm-usage']});report.runtime={node:process.version,browser:await browser.version()};
 await editingCase('ascii',i=>String(i).padStart(3,'0')+'x'.repeat(2997));
 await editingCase('unicode',i=>String(i).padStart(3,'0')+'漢🙂'.repeat(999));
 // Exact failing download from the peer's original reproduction, not a reconstruction.
 const legacyPath=path.join(root,'evidence/m01-before/ordinary-export.json'),legacyRaw=fs.readFileSync(legacyPath,'utf8'),legacy=JSON.parse(legacyRaw);
 report.legacyInput={path:'evidence/m01-before/ordinary-export.json',sha256:hash(legacyRaw),bytes:Buffer.byteLength(legacyRaw)};
 {
  const {c,p}=await context();await open(p,legacyRaw);assert.match(await p.locator('#import-description').innerText(),/retirarán.*puntos/);await adopt(p);
  const current=JSON.parse(await raw(p));assert.deepEqual(core(current),core(legacy));assert(Buffer.byteLength(await raw(p))<=target);assert(current.historyPruned>0);
  record('The exact M-01 oversized export opens with explicit history adjustment and no loss of current/reference/form data');await c.close();
 }
 {
  const {c,p}=await context();await p.evaluate(([k,v])=>localStorage.setItem(k,v),[key,legacyRaw]);await p.reload();
  assert.equal(await p.locator('#storage-warning').isVisible(),false);assert.equal(await raw(p),legacyRaw);
  const chosen=legacy.selectedId;assert.equal(await p.locator('#note-input').inputValue(),legacy.draft.find(x=>x.id===chosen).note);
  const exported=JSON.parse(await download(p,'legacy-recovered.json'));assert.deepEqual(core(exported),core(legacy));
  record('Replaying the legacy oversized storage value resumes actual work without overwriting its original bytes on read',{preparation:'Exact old export placed in localStorage to exercise the old persisted representation'});await c.close();
 }
 // Explicit synthetic boundary case: the schema already permits a core larger
 // than the ordinary history target. All such essential data must be retained.
 {
  const {c,p}=await context();const seed=JSON.parse(await download(p,'large-seed.json'));
  const items=Array.from({length:32},(_,i)=>({id:'piece-'+i,title:'Fragmento '+i,kind:'Prueba de límite',description:'漢'.repeat(2000),note:'漢'.repeat(3000),minutes:null}));
  Object.assign(seed,{reference:items,draft:structuredClone(items),selectedId:'piece-0',forms:Object.fromEntries(items.map(x=>[x.id,{minutesText:'',pending:true,note:'🙂'.repeat(1500)}])),past:[{label:'Punto lejano',draft:structuredClone(items),availableMinutes:40}],future:[]});
  const incoming=JSON.stringify(seed);assert(Buffer.byteLength(incoming)>target&&Buffer.byteLength(incoming)<archiveLimit);await open(p,incoming);await adopt(p);
  const stored=await raw(p),current=JSON.parse(stored);assert.deepEqual(core(current),core(seed));assert.equal(current.past.length,0);assert.equal(current.historyPruned,1);assert(Buffer.byteLength(stored)>target&&Buffer.byteLength(stored)<=archiveLimit);
  const exported=await download(p,'large-core-export.json');assert.equal(exported,stored);await p.reload();assert.equal(await p.locator('#storage-warning').isVisible(),false);await open(p,exported);await adopt(p);assert.deepEqual(core(JSON.parse(await raw(p))),core(seed));
  record('A structurally valid large core retains all 32 references, drafts and pending forms; only its history is retired',{preparation:'Synthetic schema-boundary input',essentialBytes:Buffer.byteLength(stored),archiveLimit});
  const before=await raw(p);await p.locator('#import-file').setInputFiles({name:'too-large.json',mimeType:'application/json',buffer:Buffer.alloc(archiveLimit+1,32)});assert.match(await p.locator('#announcement').innerText(),/archivo no se abrió.*supera/);assert.equal(await raw(p),before);
  record('An input beyond the derived byte domain leaves the existing valid document byte-identical');await c.close();
 }
 assert.deepEqual(report.errors,[]);report.passed=true;
}
(async()=>{try{await main();}catch(error){report.passed=false;report.failure=error.stack;process.exitCode=1;}finally{try{if(browser)await browser.close();report.cleanup.browser='closed';}catch(error){report.cleanup.browser=String(error);}try{if(server)await new Promise(resolve=>server.close(resolve));report.cleanup.server='closed';}catch(error){report.cleanup.server=String(error);}report.finishedAt=new Date().toISOString();report.limits=['Chromium headless; no human or physical-device observation','Only the stated regression and schema boundary cases','No claim of atomic multiwriter storage'];fs.writeFileSync(path.join(out,'result.json'),JSON.stringify(report,null,2));fs.writeFileSync(path.join(root,'evidence/latest-size-verification.json'),JSON.stringify({run,passed:report.passed},null,2));console.log(JSON.stringify({passed:report.passed,checks:report.checks.length,report:path.join(out,'result.json'),failure:report.failure,cleanup:report.cleanup},null,2));}})();

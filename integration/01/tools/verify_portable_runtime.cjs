#!/usr/bin/env node
'use strict';
/* Bootstrap-only observation of an already extracted portable distribution.
   Usage: node verify_portable_runtime.cjs /absolute/package-root /external/report.json
   Product files are served exclusively from package-root. This tool imports no
   repository helper and never writes an artifact inside the inspected package. */
const fs=require('node:fs');
const path=require('node:path');
const http=require('node:http');
const crypto=require('node:crypto');
const assert=require('node:assert/strict');
const sha=bytes=>crypto.createHash('sha256').update(bytes).digest('hex');
const within=(candidate,root)=>candidate===root||candidate.startsWith(root+path.sep);
const cases=[
  {id:'mesa-de-montaje',path:'/examples/mesa-de-montaje/',title:/Mesa de montaje/i,
    assets:['index.html','styles.css','app.js'],ready:'mesa'},
  {id:'claros-continuidad',path:'/examples/claros-continuidad/',title:/Claros/i,
    assets:['index.html','style.css','persistence.css','portable-writing.css','persistence.js','app.js','portable-writing.js'],ready:'claros'},
  {id:'claros-canonical',path:'/realization-engine/mission-02/cases/claros/',title:/Claros/i,
    assets:['index.html','style.css','persistence.css','persistence.js','app.js'],ready:'claros'},
  {id:'pulso-canonical',path:'/realization-engine/mission-02/cases/pulso/',title:/PULSO/,
    assets:['index.html','style.css','initial-state.js','app.js'],ready:'pulso'}
];
const types={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8',
  '.mjs':'text/javascript; charset=utf-8','.json':'application/json; charset=utf-8','.svg':'image/svg+xml',
  '.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg','.jpeg':'image/jpeg','.gif':'image/gif',
  '.ico':'image/x-icon','.woff':'font/woff','.woff2':'font/woff2','.txt':'text/plain; charset=utf-8','.md':'text/plain; charset=utf-8'};

let root,output;
try{
  if(process.argv.length!==4)throw Error('Usage: node verify_portable_runtime.cjs <extracted-root> <external-report.json>');
  root=fs.realpathSync(path.resolve(process.argv[2]));
  if(!fs.statSync(root).isDirectory())throw Error('The extracted root must be a directory.');
  const requested=path.resolve(process.argv[3]);let ancestor=path.dirname(requested);
  while(!fs.existsSync(ancestor)){const parent=path.dirname(ancestor);if(parent===ancestor)throw Error('Cannot resolve output location.');ancestor=parent;}
  output=path.resolve(fs.realpathSync(ancestor),path.relative(ancestor,requested));
  if(within(output,root))throw Error('The JSON output must be outside the inspected package.');
  if(fs.existsSync(output))throw Error('Choose a new report path; existing evidence is not overwritten.');
}catch(error){process.stderr.write(error.message+'\n');process.exitCode=1;return;}

const report={schemaVersion:1,kind:'portable-distribution-bootstrap',startedAt:new Date().toISOString(),status:'RUNNING',
  extractedRoot:root,output,toolSha256:sha(fs.readFileSync(__filename)),
  scope:'Only extraction-root serving, index navigation, initial application bootstrap, JavaScript errors and requested assets. No functional journey or quality/reception reassessment.',
  rootConfinement:'All product requests resolve to real paths within the supplied extracted root; no ancestor-directory fallback or repository helper is used.',
  runtime:{node:process.version},index:null,applications:[],servedFiles:[],serverFailures:[],cleanup:{browser:'not-created',server:'not-created',errors:[]},
  limits:['The caller extracts the archive; this instrument does not replace archive integrity verification.',
    'Node, Playwright and the browser are observation-runtime dependencies, not embedded application dependencies.',
    'Chromium headless bootstrap only; no new accessibility, human reception, native activation or cross-engine claim.']};
let browser,server;
const served=new Map();
function staticResponse(req,res){
  let pathname;
  try{
    pathname=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
    let file=path.resolve(root,'.'+pathname);
    if(!within(file,root))throw Error('Path outside extracted root');
    if(fs.statSync(file).isDirectory())file=path.join(file,'index.html');
    file=fs.realpathSync(file);
    if(!within(file,root))throw Error('Symlink outside extracted root');
    const body=fs.readFileSync(file),relative=path.relative(root,file).split(path.sep).join('/');
    const entry=served.get(relative)||{path:relative,bytes:body.length,sha256:sha(body),requests:0};entry.requests++;served.set(relative,entry);
    res.writeHead(200,{'Content-Type':types[path.extname(file)]||'application/octet-stream','Cache-Control':'no-store'});res.end(body);
  }catch(error){report.serverFailures.push({path:pathname||req.url,status:404,message:error.message});res.writeHead(404,{'Content-Type':'text/plain'});res.end('Not found within the supplied distribution.');}
}
async function newObservedPage(baseURL){
  const context=await browser.newContext({viewport:{width:1365,height:900}});
  const observation={javascriptErrors:[],consoleErrors:[],responses:[],requestFailures:[],externalRequests:[]};
  await context.route('**/*',async route=>{
    const url=new URL(route.request().url());
    if(url.origin!==baseURL&&!['data:','blob:'].includes(url.protocol)){
      observation.externalRequests.push({url:url.href,resourceType:route.request().resourceType()});await route.abort('blockedbyclient');
    }else await route.continue();
  });
  const page=await context.newPage();page.setDefaultTimeout(10000);page.setDefaultNavigationTimeout(15000);
  page.on('pageerror',error=>observation.javascriptErrors.push({name:error.name,message:error.message}));
  page.on('console',message=>{if(message.type()==='error')observation.consoleErrors.push({text:message.text(),location:message.location()});});
  page.on('response',response=>observation.responses.push({url:response.url(),status:response.status(),resourceType:response.request().resourceType()}));
  page.on('requestfailed',request=>observation.requestFailures.push({url:request.url(),resourceType:request.resourceType(),error:request.failure()?.errorText}));
  return {context,page,observation};
}
async function finishObservation(page,observation){
  const icons=await page.locator('link[rel~="icon"]').evaluateAll(nodes=>nodes.map(node=>node.href));
  const implicitFavicon=url=>{try{return new URL(url).pathname==='/favicon.ico'&&!icons.includes(url);}catch{return false;}};
  const failedResponses=observation.responses.filter(response=>response.status>=400);
  observation.assetFailures=[...failedResponses,...observation.requestFailures].filter(item=>!implicitFavicon(item.url));
  observation.ancillaryBrowserRequests=[...failedResponses,...observation.requestFailures].filter(item=>implicitFavicon(item.url));
  observation.applicationConsoleErrors=observation.consoleErrors.filter(item=>!implicitFavicon(item.location.url));
  assert.deepEqual(observation.javascriptErrors,[],'Uncaught JavaScript error during bootstrap');
  assert.deepEqual(observation.externalRequests,[],'Bootstrap requested a resource outside the supplied local distribution');
  assert.deepEqual(observation.assetFailures,[],'A requested document or asset failed to load');
  assert.deepEqual(observation.applicationConsoleErrors,[],'Console error during bootstrap');
}
async function run(){
  const manifest=path.join(root,'DISTRIBUTION.json');
  assert(fs.existsSync(manifest),'The supplied root does not contain DISTRIBUTION.json');
  report.distributionManifestSha256=sha(fs.readFileSync(manifest));
  let playwright,resolved;
  try{resolved=require.resolve('playwright');playwright=require(resolved);}
  catch(error){
    if(!process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES)throw Error('Provide Playwright through NODE_PATH or CODEX_PRIMARY_RUNTIME_NODE_MODULES. '+error.message);
    resolved=require.resolve(path.join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES,'playwright'));playwright=require(resolved);
  }
  report.runtime.playwrightModule=resolved;
  report.runtime.playwright=JSON.parse(fs.readFileSync(path.join(path.dirname(resolved),'package.json'),'utf8')).version;
  if(!process.env.BROWSER_EXECUTABLE)throw Error('Set BROWSER_EXECUTABLE to the exact Chromium executable; no implicit launch fallback is used.');
  report.runtime.browserExecutable=fs.realpathSync(path.resolve(process.env.BROWSER_EXECUTABLE));
  server=http.createServer(staticResponse);
  await new Promise((resolve,reject)=>{server.once('error',reject);server.listen(0,'127.0.0.1',()=>{server.off('error',reject);resolve();});});
  const baseURL='http://127.0.0.1:'+server.address().port;report.baseURL=baseURL;report.cleanup.server='open';
  browser=await playwright.chromium.launch({headless:true,executablePath:report.runtime.browserExecutable});report.cleanup.browser='open';report.runtime.browser=await browser.version();
  const index=await newObservedPage(baseURL);
  try{
    const response=await index.page.goto(baseURL+'/examples/',{waitUntil:'load'});assert.equal(response.status(),200);
    const links=await index.page.locator('a[href]').evaluateAll(nodes=>nodes.map((node,index)=>({index,text:node.textContent.trim(),href:node.getAttribute('href'),pathname:new URL(node.href).pathname})));
    report.index={path:'/examples/',title:await index.page.title(),heading:await index.page.locator('h1').innerText(),links,observation:index.observation};
    for(const spec of cases){const link=links.find(link=>link.pathname===spec.path);assert(link,'Examples index lacks '+spec.path);spec.link=link;}
    await finishObservation(index.page,index.observation);report.index.status='PASS';
  }finally{await index.context.close();}
  for(const spec of cases){
    const observed=await newObservedPage(baseURL),result={id:spec.id,path:spec.path,status:'RUNNING',observation:observed.observation};report.applications.push(result);
    try{
      await observed.page.goto(baseURL+'/examples/',{waitUntil:'load'});
      await Promise.all([observed.page.waitForURL(baseURL+spec.path,{waitUntil:'load'}),observed.page.locator('a[href]').nth(spec.link.index).click()]);
      result.navigation={from:'/examples/',link:spec.link.href,resolved:observed.page.url()};
      if(spec.ready==='mesa')await observed.page.waitForFunction(()=>document.querySelectorAll('#scene-list .scene-row').length>0&&document.querySelector('#correspondence-body')?.children.length>0);
      if(spec.ready==='claros')await observed.page.waitForFunction(()=>document.documentElement.dataset.storageReady==='true'&&typeof window.ClarosStore==='function'&&!document.querySelector('#notes').disabled);
      if(spec.ready==='pulso')await observed.page.waitForFunction(()=>window.PULSO?.revision&&document.querySelector('#instrumento')?.getAttribute('aria-busy')==='false');
      result.title=await observed.page.title();assert.match(result.title,spec.title);
      result.heading=await observed.page.locator('h1').innerText();assert(result.heading.trim().length>0);
      result.initialContent=await observed.page.evaluate(kind=>{
        const text=id=>document.getElementById(id)?.textContent.trim();
        if(kind==='mesa')return {reference:text('reference-total'),draft:text('draft-total'),fragments:document.querySelectorAll('#scene-list .scene-row').length,saveStatus:text('save-status')};
        if(kind==='claros')return {storageReady:document.documentElement.dataset.storageReady,stories:document.querySelectorAll('[data-story-card]').length,saveStatus:text('save-status'),references:text('reference-count'),writingEnabled:!document.querySelector('#notes').disabled};
        return {revision:window.PULSO.revision,busy:document.querySelector('#instrumento').getAttribute('aria-busy'),equation:text('equation'),operation:text('operation-title'),storage:text('storage-status')};
      },spec.ready);
      result.stylesheets=await observed.page.locator('link[rel="stylesheet"]').evaluateAll(nodes=>nodes.map(node=>({href:node.href,loaded:Boolean(node.sheet)})));
      assert(result.stylesheets.length>0&&result.stylesheets.every(sheet=>sheet.loaded),'Linked stylesheet did not load');
      result.requiredAssets=spec.assets.map(name=>{
        const pathname=spec.path+(name==='index.html'?'':name);
        const response=observed.observation.responses.find(item=>new URL(item.url).pathname===pathname&&item.status>=200&&item.status<300);
        assert(response,'Required bootstrap resource not observed: '+pathname);return {path:pathname,status:response.status};
      });
      await finishObservation(observed.page,observed.observation);result.status='PASS';
    }catch(error){result.status='FAIL';result.failure={name:error.name,message:error.message};}
    finally{await observed.context.close();}
  }
  assert.equal(report.applications.length,4);assert(report.applications.every(item=>item.status==='PASS'),'One or more distributed applications did not bootstrap');
  report.status='PASS';
}
(async()=>{
  try{await run();}
  catch(error){report.status='FAIL';report.failure={name:error.name,message:error.message};process.exitCode=1;}
  finally{
    try{if(browser){await browser.close();report.cleanup.browser='closed';}}catch(error){report.cleanup.errors.push({surface:'browser',message:error.message});}
    try{if(server?.listening){server.closeAllConnections();await new Promise((resolve,reject)=>server.close(error=>error?reject(error):resolve()));report.cleanup.server='closed';}}catch(error){report.cleanup.errors.push({surface:'server',message:error.message});}
    report.cleanup.serverListening=Boolean(server?.listening);report.servedFiles=[...served.values()].sort((a,b)=>a.path.localeCompare(b.path));report.finishedAt=new Date().toISOString();
    if(report.cleanup.errors.length||report.cleanup.serverListening){report.status='FAIL';process.exitCode=1;}
    try{fs.mkdirSync(path.dirname(output),{recursive:true});fs.writeFileSync(output,JSON.stringify(report,null,2)+'\n',{flag:'wx'});}
    catch(error){process.stderr.write('Report could not be saved: '+error.message+'\n');process.exitCode=1;}
    process.stdout.write(JSON.stringify({status:report.status,applications:report.applications.map(({id,status})=>({id,status})),output,cleanup:report.cleanup})+'\n');
  }
})();

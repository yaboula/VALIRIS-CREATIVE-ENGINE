/* Fresh integration after runtime recovery. App changes are not made by this runner. */
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const {execFileSync} = require('node:child_process');
const root = path.resolve(__dirname, '../..');
const sha = p => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const relative = p => path.relative(root, p).split(path.sep).join('/');
const run = path.join(__dirname, 'run-' + new Date().toISOString().replace(/[:.]/g, '-'));
fs.mkdirSync(run, {recursive:true});
const save = (name, value) => fs.writeFileSync(path.join(run,name), JSON.stringify(value,null,2)+'\n');
let temporaryVideoRuntime = null;
const systemFFmpeg = process.env.VALIRIS_FFMPEG;
if (systemFFmpeg) {
  if (process.platform !== 'linux' || !fs.existsSync(systemFFmpeg)) throw new Error('VALIRIS_FFMPEG requires an existing Linux binary');
  const registry = JSON.parse(fs.readFileSync(path.join(path.dirname(require.resolve('playwright-core/package.json')),'browsers.json'),'utf8'));
  const revision = registry.browsers.find(x=>x.name==='ffmpeg').revision;
  temporaryVideoRuntime = fs.mkdtempSync(path.join(os.tmpdir(),'valiris-video-'));
  const folder=path.join(temporaryVideoRuntime,'ffmpeg-'+revision);fs.mkdirSync(folder);
  fs.symlinkSync(systemFFmpeg,path.join(folder,'ffmpeg-linux'));
  process.env.PLAYWRIGHT_BROWSERS_PATH=temporaryVideoRuntime;
}
const {observe}=require('../../scripts/browser.cjs');
const files=['cases/index.html',...['claros/index.html','claros/style.css','claros/app.js','pulso/index.html','pulso/style.css','pulso/app.js','pulso/domain.mjs','pulso/initial-state.js'].map(x=>'cases/'+x),'scripts/browser.cjs','evidence/integration/verify.cjs'];
const sources=Object.fromEntries(files.map(p=>[p,sha(path.join(root,p))]));
const result={started:new Date().toISOString(),status:'RUNNING',sourceHashes:sources,checks:[],errors:[],screenshots:[],localLoads:[],scope:'Local Chromium execution, emulated viewports, original video and numeric state. No field percentile, physical-device, screen-reader or perceptual-fluency claim.'};
save('results.json',result);
const check=(name,detail={})=>result.checks.push({name,status:'PASS',...detail});
function watch(page,label) {
  page.on('pageerror',e=>result.errors.push({label,kind:'pageerror',message:e.message}));
  page.on('console',m=>{if(m.type()==='error')result.errors.push({label,kind:'console',message:m.text()});});
  page.on('requestfailed',q=>result.errors.push({label,kind:'requestfailed',url:q.url(),failure:q.failure()}));
  page.on('response',r=>{if(r.status()>=400)result.errors.push({label,kind:'http',url:r.url(),status:r.status()});});
}
async function screenshot(page,name) {await page.screenshot({path:path.join(run,name),fullPage:true});result.screenshots.push(name);}

observe(async({browser,baseURL,version})=>{
  result.browser=version;result.origin=baseURL;result.viewport={width:1440,height:1100};
  const context=await browser.newContext({viewport:result.viewport});const page=await context.newPage();watch(page,'cross-case');
  await page.goto(baseURL+'/cases/');await page.getByRole('link',{name:'Entrar en Claros'}).click();
  await page.locator('#intention').fill('Reutilizar una tabla para el patio');
  await page.locator('#notes').fill('Conservar estas palabras durante otra exploración.');
  await page.locator('#compare-open').click();await page.locator('#compare-add').click();
  await page.locator('#compare-essay').click();assert.equal(await page.locator('#reference-count').textContent(),'2');
  await page.getByRole('link',{name:/Otras realizaciones/i}).click();
  await page.getByRole('link',{name:'Abrir PULSO'}).click();await page.waitForFunction(()=>Boolean(window.PULSO));
  await page.locator('#more').click();assert.equal(await page.locator('#total-input').inputValue(),'972');
  await page.locator('#adopt').click();let pulso=await page.evaluate(()=>window.PULSO.snapshot());
  assert.equal(pulso.adopted.w3+pulso.adopted.g2,972);assert.equal(pulso.request,null);
  const storedPulso=await page.evaluate(()=>localStorage.getItem('valiris.pulso.v1'));
  check('index to Claros to PULSO through visible links, writing and adoption');
  await page.getByRole('link',{name:/Otras realizaciones/i}).click();await page.getByRole('link',{name:'Entrar en Claros'}).click();
  assert.equal(await page.locator('#intention').inputValue(),'Reutilizar una tabla para el patio');
  assert.equal(await page.locator('#notes').inputValue(),'Conservar estas palabras durante otra exploración.');
  assert.equal(await page.locator('#reference-count').textContent(),'2');
  await page.getByRole('link',{name:/Otras realizaciones/i}).click();await page.getByRole('link',{name:'Abrir PULSO'}).click();
  await page.waitForFunction(()=>Boolean(window.PULSO));assert.equal(await page.locator('#total-input').inputValue(),'972');
  check('each application restores its own adopted work on the same origin');await context.close();

  const narrow=await browser.newContext({viewport:{width:320,height:740}});const n=await narrow.newPage();watch(n,'narrow');
  for (const [label,url] of [['index','/cases/'],['claros','/cases/claros/'],['pulso','/cases/pulso/']]) {
    await n.goto(baseURL+url);if(label==='pulso')await n.waitForFunction(()=>Boolean(window.PULSO));
    const widths=await n.evaluate(()=>({viewport:innerWidth,scroll:document.documentElement.scrollWidth}));
    assert.ok(widths.scroll<=widths.viewport+1,JSON.stringify({label,...widths}));
    await screenshot(n,'narrow-'+label+'.png');check('320px no horizontal overflow: '+label,widths);
  }
  await narrow.close();

  for (const spec of [
    {label:'index',url:'/cases/',width:1440}, {label:'claros',url:'/cases/claros/',width:1440},
    {label:'pulso-clean',url:'/cases/pulso/',width:1440}, {label:'pulso-stored',url:'/cases/pulso/',width:1440,stored:storedPulso},
    {label:'pulso-narrow',url:'/cases/pulso/',width:320}, {label:'pulso-module-delayed-250ms',url:'/cases/pulso/',width:1440,delay:250}
  ]) {
    const c=await browser.newContext({viewport:{width:spec.width,height:900}});const p=await c.newPage();watch(p,spec.label);
    await p.addInitScript(({stored})=>{
      if(stored && location.pathname.startsWith('/cases/pulso/'))localStorage.setItem('valiris.pulso.v1',stored);
      window.__observation={longTasks:[],shifts:[],frames:[]};
      try{new PerformanceObserver(list=>{for(const e of list.getEntries())window.__observation.longTasks.push({start:e.startTime,duration:e.duration});}).observe({type:'longtask',buffered:true});}catch{}
      try{new PerformanceObserver(list=>{for(const e of list.getEntries())window.__observation.shifts.push({start:e.startTime,value:e.value,recentInput:e.hadRecentInput});}).observe({type:'layout-shift',buffered:true});}catch{}
      const sample=()=>{const el=document.querySelector('#module-row');if(el){const r=el.getBoundingClientRect();window.__observation.frames.push({time:performance.now(),active:Boolean(window.PULSO),box:{x:r.x,y:r.y,width:r.width,height:r.height},label:document.querySelector('#dimension-label')?.textContent});}if(performance.now()<1200)requestAnimationFrame(sample);};requestAnimationFrame(sample);
    },{stored:spec.stored});
    if(spec.delay)await p.route('**/cases/pulso/app.js',async route=>{await new Promise(r=>setTimeout(r,spec.delay));await route.continue();});
    const bodies=[];p.on('response',response=>{bodies.push(response.body().then(b=>({url:response.url(),bytes:b.length})).catch(e=>({url:response.url(),error:e.message})));});
    await p.goto(baseURL+spec.url);if(spec.url.includes('pulso'))await p.waitForFunction(()=>Boolean(window.PULSO));
    await p.waitForTimeout(700);const measurements=await p.evaluate(()=>({...window.__observation,windowMs:performance.now(),navigation:performance.getEntriesByType('navigation').map(n=>({domContentLoaded:n.domContentLoadedEventEnd,load:n.loadEventEnd}))}));
    measurements.responses=await Promise.all(bodies);measurements.bodyBytes=measurements.responses.reduce((sum,r)=>sum+(r.bytes||0),0);measurements.condition=spec.label;measurements.width=spec.width;
    if(spec.url.includes('pulso')){
      const frames=measurements.frames;assert.ok(frames.length>0);const first=frames[0],last=frames.at(-1);
      measurements.firstFrame=first;measurements.lastFrame=last;measurements.preControllerFrameObserved=frames.some(f=>!f.active);
      assert.deepEqual(first.box,last.box,'geometry changed in '+spec.label);
      assert.equal(first.label,last.label,'initial measurement changed in '+spec.label);
      if(spec.delay)assert.equal(measurements.preControllerFrameObserved,true);
      if(spec.stored)assert.match(last.label,/972/);
    }
    result.localLoads.push(measurements);await c.close();
  }
  check('local load observations and shared first projection',{conditions:result.localLoads.length,notFieldMetrics:true});

  const vc=await browser.newContext({viewport:{width:1280,height:900},recordVideo:{dir:run,size:{width:1280,height:900}}});
  const v=await vc.newPage();watch(v,'temporal-video');await v.goto(baseURL+'/cases/pulso/');await v.waitForFunction(()=>Boolean(window.PULSO));
  await v.locator('.score').scrollIntoViewIfNeeded();const video=v.video();const samples=[];
  samples.push({event:'before-play',state:await v.evaluate(()=>window.PULSO.snapshot())});
  await v.locator('#play').click();await v.waitForTimeout(1800);samples.push({event:'playing-encuentro',state:await v.evaluate(()=>window.PULSO.snapshot())});
  await v.locator('[data-target="relevo"]').click();await v.waitForTimeout(1800);samples.push({event:'playing-relevo',state:await v.evaluate(()=>window.PULSO.snapshot())});
  await v.locator('[data-target="orbita"]').click();await v.waitForTimeout(1800);samples.push({event:'playing-orbita',state:await v.evaluate(()=>window.PULSO.snapshot())});
  await v.locator('#play').click();const paused=await v.evaluate(()=>window.PULSO.snapshot());await v.waitForTimeout(750);const later=await v.evaluate(()=>window.PULSO.snapshot());
  assert.equal(paused.playing,false);assert.equal(later.phase,paused.phase);assert.deepEqual(later.poses,paused.poses);assert.ok(samples[1].state.playing);assert.notDeepEqual(samples[1].state.poses,samples[2].state.poses);
  samples.push({event:'paused',state:paused},{event:'paused-after-750ms',state:later});
  const trajectory=await v.evaluate(()=>window.PULSO.samples());save('temporal-state.json',{samples,trajectory,meaning:'Executed playback with two retargets and pause. Frames and trajectory are evidence, not a claim of human-perceived fluency.'});
  await vc.close();const originalVideo=await video.path();const videoFile=path.join(run,'pulso-playback.webm');fs.renameSync(originalVideo,videoFile);
  const probe=JSON.parse(execFileSync(process.env.VALIRIS_FFPROBE||'ffprobe',['-v','error','-show_format','-show_streams','-of','json',videoFile],{encoding:'utf8'}));
  result.video={file:'pulso-playback.webm',sha256:sha(videoFile),bytes:fs.statSync(videoFile).size,metadata:probe,original:true,transcoded:false,recording:'Playwright recordVideo, emitted frames encoded by available FFmpeg; container frame rate is not application frame rate.',ffmpeg:systemFFmpeg||'Playwright default registry'};
  check('playback, two target changes and an exact pause over 750ms',{trajectorySamples:trajectory.length});
  assert.deepEqual(result.errors,[]);
  assert.deepEqual(Object.fromEntries(files.map(p=>[p,sha(path.join(root,p))])),sources,'Sources changed during verification');
  check('source hashes unchanged and no console/page/request/HTTP errors');result.status='PASS';
}).catch(error=>{result.status='FAIL';result.failure={message:error.message,stack:error.stack};process.exitCode=1;}).finally(()=>{
  result.finished=new Date().toISOString();result.evidence=fs.readdirSync(run).filter(p=>p!=='results.json').map(p=>({file:p,bytes:fs.statSync(path.join(run,p)).size,sha256:sha(path.join(run,p))}));save('results.json',result);
  if(temporaryVideoRuntime)fs.rmSync(temporaryVideoRuntime,{recursive:true,force:true});
  console.log(JSON.stringify({status:result.status,run:relative(run),checks:result.checks.length,failure:result.failure||null},null,2));
});

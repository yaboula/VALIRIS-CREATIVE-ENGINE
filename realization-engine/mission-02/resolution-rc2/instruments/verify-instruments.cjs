/* RC2 targeted verification of TI-01/TI-02. Runs actual instruments in child processes. */
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const net = require('node:net');
const crypto = require('node:crypto');
const {spawn, execFileSync} = require('node:child_process');
const ROOT = path.resolve(__dirname, '../..');
const REPO = path.resolve(ROOT, '../..');
const BASE = '0d09e2304643aa68a915efd847db874b6105bddd';
const sha = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const supplied = process.env.BROWSER_EXECUTABLE || process.env.VALIRIS_BROWSER_PATH;
if (!supplied) throw new Error('Provide an executable already authorized and verified using BROWSER_EXECUTABLE.');
const EXECUTABLE = fs.realpathSync(supplied);
const OUT = path.resolve(process.argv[2] || path.join(__dirname, 'verification-' + new Date().toISOString().replace(/[:.]/g, '-')));
fs.mkdirSync(OUT, {recursive:false});
const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'valiris-instruments-'));
const alternate = path.join(temp, 'browser with spaces');
fs.symlinkSync(EXECUTABLE, alternate);
const missing = path.join(temp, 'absent-browser');
const helper = path.join(ROOT, 'scripts/browser.cjs');
const runners = ['capture-reconstruction.cjs', 'verify-reconstruction.cjs', 'probe-gesture-cancel.cjs', 'probe-motion-preference.cjs', 'probe-spacing-paint.cjs', 'probe-text-spacing.cjs', 'verify-focus-reconstruction.cjs'];
const checked = [...runners.map(f => 'cases/pulso/' + f), 'scripts/browser.cjs', 'scripts/prepare-browser.cjs', 'adapters/examples/motion-position.test.cjs', ...['index.html','app.js','style.css','domain.mjs','initial-state.js'].map(f => 'cases/pulso/' + f)];
const hashes = () => Object.fromEntries(checked.map(f => [f, sha(fs.readFileSync(path.join(ROOT, f)))]));
const report = {schemaVersion:1, candidate:'0.1.0-rc.2', startedAt:new Date().toISOString(), baselineCommit:BASE, sourceHashes:hashes(), executable:{provided:supplied, realpath:EXECUTABLE, sha256:sha(fs.readFileSync(EXECUTABLE)), alternateFixture:alternate, note:'Alternate and managed-cache paths are explicit symlinks to the same executable; no second browser build is claimed.'}, conditions:[], results:[], failures:[]};
function save() { fs.writeFileSync(path.join(OUT, 'summary.json'), JSON.stringify(report, null, 2) + '\n'); }
function envFor(extra = {}) {
  const env = {...process.env};
  delete env.BROWSER_EXECUTABLE; delete env.VALIRIS_BROWSER_PATH; delete env.PLAYWRIGHT_BROWSERS_PATH;
  return {...env, NODE_PATH:path.join(ROOT,'node_modules'), ...extra};
}
function readLifecycles(directory) {
  const found=[];
  function walk(dir) { for(const entry of fs.readdirSync(dir,{withFileTypes:true})) { const full=path.join(dir,entry.name); if(entry.isDirectory()) walk(full); else if(entry.name==='observation.json') found.push({path:path.relative(OUT,full),data:JSON.parse(fs.readFileSync(full,'utf8'))}); } }
  walk(directory); return found;
}
async function portState(url) {
  return await new Promise(resolve => {
    const socket=net.connect({host:'127.0.0.1',port:Number(new URL(url).port)});
    socket.setTimeout(600);
    socket.once('connect',()=>{socket.destroy();resolve('open');});
    socket.once('error',error=>resolve(error.code));
    socket.once('timeout',()=>{socket.destroy();resolve('timeout');});
  });
}
async function child(label, args, extraEnv={}, timeoutMs=90000, expected='normal') {
  const directory=path.join(OUT,label); fs.mkdirSync(directory);
  const env=envFor({...extraEnv, VALIRIS_EVIDENCE_ROOT:path.join(directory,'artifacts')});
  const started=Date.now(); let stdout='',stderr='',timedOut=false;
  const proc=spawn(process.execPath,args,{cwd:ROOT,env,stdio:['ignore','pipe','pipe'],detached:true});
  proc.stdout.on('data',data=>stdout+=data); proc.stderr.on('data',data=>stderr+=data);
  const timer=setTimeout(()=>{timedOut=true;try{process.kill(-proc.pid,'SIGKILL');}catch{}},timeoutMs);
  const exit=await new Promise((resolve,reject)=>{proc.once('error',reject);proc.once('close',(code,signal)=>resolve({code,signal}));}); clearTimeout(timer);
  fs.writeFileSync(path.join(directory,'stdout.txt'),stdout); fs.writeFileSync(path.join(directory,'stderr.txt'),stderr);
  const lifecycles=readLifecycles(directory);
  const result={label,args,selectedEnvironment:{BROWSER_EXECUTABLE:env.BROWSER_EXECUTABLE||null,VALIRIS_BROWSER_PATH:env.VALIRIS_BROWSER_PATH||null,PLAYWRIGHT_BROWSERS_PATH:env.PLAYWRIGHT_BROWSERS_PATH||null},durationMs:Date.now()-started,...exit,timedOut,expected,lifecycles:lifecycles.map(x=>({path:x.path,status:x.data.status,stage:x.data.stage,observationStarted:x.data.observationStarted,launch:x.data.runtime.launch,cleanup:x.data.cleanup,scope:x.data.scope})),checks:[]};
  for(const entry of lifecycles) result.checks.push({condition:'port-refuses-connections-after-exit',actual:await portState(entry.data.baseURL),expected:'ECONNREFUSED'});
  const fail=message=>{result.failure=message;report.failures.push({label,message});};
  if(expected==='normal' && (exit.code!==0 || timedOut || lifecycles.length!==1 || lifecycles[0].data.status!=='completed')) fail('Normal instrument did not finish successfully.');
  if(expected==='launch-failure' && (exit.code!==1 || timedOut || lifecycles.length!==1 || lifecycles[0].data.failure?.stage!=='browser-launch' || lifecycles[0].data.observationStarted)) fail('Launch failure was not promptly and correctly reported.');
  if(expected==='observation-failure' && (exit.code!==1 || timedOut || lifecycles.length!==1 || lifecycles[0].data.status!=='failed' || !lifecycles[0].data.observationStarted)) fail('Observation failure was not correctly reported.');
  if(lifecycles.some(x=>x.data.cleanup.serverListening || x.data.cleanup.server!=='closed')) fail('Server remained open.');
  if(result.checks.some(c=>c.actual!==c.expected)) fail('Released port remained reachable.');
  if(expected==='normal' && lifecycles.some(x=>x.data.runtime.launch.executablePath!==path.resolve(extraEnv.BROWSER_EXECUTABLE||extraEnv.VALIRIS_BROWSER_PATH||managedPath))) fail('Recorded executable differs from configured resolution.');
  report.results.push(result);save();console.log(JSON.stringify({label,code:exit.code,timedOut,failure:result.failure||null,lifecycleCount:lifecycles.length}));return {result,stdout,stderr,directory};
}
let managedPath;
(async()=>{
  report.conditions.push('All seven current PULSO instruments run with an explicit executable path containing spaces, outside the historical fixed path.');save();
  for(const runner of runners) await child('configured-'+runner.replace('.cjs',''),[path.join(ROOT,'cases/pulso',runner),'run','escape'],{BROWSER_EXECUTABLE:alternate});
  report.conditions.push('All seven instruments receive an explicitly missing BROWSER_EXECUTABLE while a valid legacy alias exists: the request must fail, with no silent fallback and no retained HTTP listener.');save();
  for(const runner of runners) await child('launch-failure-'+runner.replace('.cjs',''),[path.join(ROOT,'cases/pulso',runner),'run','escape'],{BROWSER_EXECUTABLE:missing,VALIRIS_BROWSER_PATH:alternate},12000,'launch-failure');
  await child('legacy-alias',[path.join(ROOT,'cases/pulso/capture-reconstruction.cjs'),'run'],{VALIRIS_BROWSER_PATH:alternate});
  await child('canonical-precedence',[path.join(ROOT,'cases/pulso/capture-reconstruction.cjs'),'run'],{BROWSER_EXECUTABLE:alternate,VALIRIS_BROWSER_PATH:missing});
  const cache=path.join(temp,'managed-cache');
  managedPath=execFileSync(process.execPath,['-e',"console.log(require('playwright').chromium.executablePath())"],{cwd:ROOT,env:envFor({PLAYWRIGHT_BROWSERS_PATH:cache}),encoding:'utf8'}).trim();
  fs.mkdirSync(path.dirname(managedPath),{recursive:true});fs.symlinkSync(EXECUTABLE,managedPath);
  report.conditions.push('Playwright-managed fallback is exercised with a controlled cache fixture and PLAYWRIGHT_BROWSERS_PATH, without either executable alias. This does not claim that Playwright downloaded this browser.');save();
  await child('managed-resolution',[path.join(ROOT,'cases/pulso/capture-reconstruction.cjs'),'run'],{PLAYWRIGHT_BROWSERS_PATH:cache});
  await child('motion-example-alias',['--test',path.join(ROOT,'adapters/examples/motion-position.test.cjs')],{VALIRIS_BROWSER_PATH:alternate});
  await child('motion-example-launch-failure',['--test',path.join(ROOT,'adapters/examples/motion-position.test.cjs')],{BROWSER_EXECUTABLE:missing},12000,'launch-failure');
  const fixture=path.join(OUT,'failure-fixture.cjs');
  fs.writeFileSync(fixture,`const path=require('node:path');\nconst {observe,observationOutput}=require(process.argv[2]);\nobserve(async({browser})=>{\n if(process.argv[3]==='close') { const original=browser.close.bind(browser); browser.close=async()=>{await original();throw new Error('Deliberate browser-close rejection after real closure');}; return; }\n await browser.newContext(); throw new Error('Deliberate observation setup failure');\n},{lifecyclePath:path.join(observationOutput('fixture'),'observation.json')}).catch(()=>{process.exitCode=1;});\n`);
  await child('observation-setup-failure',[fixture,helper,'setup'],{BROWSER_EXECUTABLE:alternate},12000,'observation-failure');
  await child('browser-close-failure',[fixture,helper,'close'],{BROWSER_EXECUTABLE:alternate},12000,'observation-failure');
  // Preserve and perturb an exact RC1 runner in a separate directory; no candidate file changes.
  const originalDir=path.join(OUT,'rc1-fixture','cases','pulso');fs.mkdirSync(originalDir,{recursive:true});
  for(const file of ['capture-reconstruction.cjs','index.html','style.css','app.js','domain.mjs','initial-state.js']) {
    const bytes=execFileSync('git',['show',`${BASE}:realization-engine/mission-02/cases/pulso/${file}`],{cwd:REPO,maxBuffer:1024*1024});fs.writeFileSync(path.join(originalDir,file),bytes);
  }
  const originalRunner=path.join(originalDir,'capture-reconstruction.cjs');
  report.rc1Fixture={runnerSha256:sha(fs.readFileSync(originalRunner)),source:'git show '+BASE+':realization-engine/mission-02/cases/pulso/capture-reconstruction.cjs',scope:'Independent reconstruction of the cause from original code; not an assertion that the unavailable auditor archive was read.'};
  const before=await child('rc1-configuration-ignored',[originalRunner,'configured-before'],{BROWSER_EXECUTABLE:missing},45000,'baseline');
  report.rc1Fixture.configurationIgnored=before.result.code===0 && before.stdout.includes('"executablePath": "/tmp/chromium"');
  if(!report.rc1Fixture.configurationIgnored)report.failures.push({label:'rc1-configuration-ignored',message:'Baseline did not show the expected fixed-path behavior in this environment.'});
  const preload=path.join(OUT,'rc1-launch-rejection.cjs');
  fs.writeFileSync(preload,`const http=require('node:http');\nconst listen=http.Server.prototype.listen;\nhttp.Server.prototype.listen=function(...args){this.once('listening',()=>console.log(JSON.stringify({fixture:'server-listening',port:this.address().port})));return listen.apply(this,args);};\nrequire('playwright').chromium.launch=async options=>{console.log(JSON.stringify({fixture:'injected-launch-rejection',options}));throw new Error('Isolated intentional launch rejection');};\n`);
  const leak=await child('rc1-launch-resource-leak',['--require',preload,originalRunner,'rejected-before'],{BROWSER_EXECUTABLE:missing},3500,'baseline');
  report.rc1Fixture.launchRejectionLeftProcessAlive=leak.result.timedOut && leak.stderr.includes('Isolated intentional launch rejection') && leak.stdout.includes('server-listening');
  if(!report.rc1Fixture.launchRejectionLeftProcessAlive)report.failures.push({label:'rc1-launch-resource-leak',message:'Baseline leak was not reproduced.'});
  report.rc1Fixture.perturbation='Only this isolated preload substitutes the launch method with an intentional rejection; HTTP and original runner cleanup execute unchanged. The bounded harness terminates the retained process group.';
  report.finalSourceHashes=hashes();
  if(JSON.stringify(report.sourceHashes)!==JSON.stringify(report.finalSourceHashes))report.failures.push({label:'source-identity',message:'An instrument or PULSO source changed during verification.'});
  report.finishedAt=new Date().toISOString();report.status=report.failures.length?'failed':'passed';save();
  fs.rmSync(temp,{recursive:true,force:true});
  console.log(JSON.stringify({status:report.status,checks:report.results.length,failures:report.failures,output:OUT}));
  if(report.failures.length)process.exitCode=1;
})().catch(error=>{report.failures.push({label:'harness',message:error.message,stack:error.stack});report.status='failed';save();console.error(error);process.exitCode=1;});

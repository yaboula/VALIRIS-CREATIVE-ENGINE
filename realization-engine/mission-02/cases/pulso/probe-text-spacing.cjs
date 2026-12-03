/* Diagnostic for the new reconstruction only; records requested viewport separately. */
const fs = require('node:fs/promises');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..');
const OUT = path.join(ROOT, 'evidence/pulso/reconstruction-01', (process.argv[2] || 'spacing-probe').replace(/[^a-zA-Z0-9_-]/g, '-'));
(async () => {
  await fs.mkdir(OUT);
  const hashes = {};
  for (const name of ['index.html','style.css','app.js','domain.mjs','initial-state.js','verify-reconstruction.cjs']) {
    const bytes = await fs.readFile(path.join(__dirname, name));
    hashes[name] = crypto.createHash('sha256').update(bytes).digest('hex');
    if (['style.css','verify-reconstruction.cjs'].includes(name)) await fs.writeFile(path.join(OUT, name), bytes);
  }
  const server = http.createServer(async (req,res) => {
    let file=path.resolve(ROOT,'.'+new URL(req.url,'http://local').pathname);
    if (!file.startsWith(ROOT+path.sep)) {res.writeHead(403);res.end();return;}
    try {if ((await fs.stat(file)).isDirectory()) file=path.join(file,'index.html'); res.setHeader('content-type',({'.html':'text/html','.css':'text/css','.js':'text/javascript','.mjs':'text/javascript'})[path.extname(file)]||'application/octet-stream');res.end(await fs.readFile(file));}catch{res.writeHead(404);res.end();}
  });
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  const browser=await chromium.launch({executablePath:'/tmp/chromium',headless:true});
  const report={at:new Date().toISOString(),hashes,browser:await browser.version(),scenarios:[]};
  for (const width of [390,320]) {
    const ctx=await browser.newContext({viewport:{width,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1,locale:'es-ES'});
    const page=await ctx.newPage(); await page.goto(`http://127.0.0.1:${server.address().port}/cases/pulso/`); await page.waitForFunction(()=>window.PULSO);
    const geometry=()=>({requested:null,innerWidth,clientWidth:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth,visualViewport:visualViewport.width,overflow:[...document.querySelectorAll('body *')].map(e=>{const r=e.getBoundingClientRect();return {selector:e.id?'#'+e.id:e.tagName.toLowerCase()+'.'+[...e.classList].join('.'),x:r.x,width:r.width,right:r.right,text:e.childElementCount===0?e.textContent?.slice(0,100):null};}).filter(r=>r.right>document.documentElement.clientWidth+1&&r.width>1)});
    const baseline=await page.evaluate(geometry);
    await page.addStyleTag({content:'*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}'});
    const spacing=await page.evaluate(geometry); await page.screenshot({path:path.join(OUT,`spacing-${width}.png`),fullPage:true});
    report.scenarios.push({requestedWidth:width,baseline,spacing}); await ctx.close();
  }
  await fs.writeFile(path.join(OUT,'results.json'),JSON.stringify(report,null,2));
  await browser.close(); await new Promise(resolve=>server.close(resolve)); console.log(JSON.stringify(report,null,2));
})().catch(error=>{console.error(error);process.exitCode=1;});

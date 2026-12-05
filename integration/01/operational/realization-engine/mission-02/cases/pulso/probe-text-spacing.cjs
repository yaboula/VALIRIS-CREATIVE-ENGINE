/* Diagnostic for the new reconstruction only; records requested viewport separately. */
const fs = require('node:fs/promises');
const path = require('node:path');
const crypto = require('node:crypto');
const { observe, observationOutput } = require('../../scripts/browser.cjs');
const ROOT = path.resolve(__dirname, '../..');
const OUT = observationOutput(process.argv[2] || `spacing-probe-${Date.now()}`);
(async () => {
  await fs.mkdir(path.dirname(OUT), {recursive:true}); await fs.mkdir(OUT);
  const hashes = {};
  for (const name of ['index.html','style.css','app.js','domain.mjs','initial-state.js','verify-reconstruction.cjs']) {
    const bytes = await fs.readFile(path.join(__dirname, name));
    hashes[name] = crypto.createHash('sha256').update(bytes).digest('hex');
    if (['style.css','verify-reconstruction.cjs'].includes(name)) await fs.writeFile(path.join(OUT, name), bytes);
  }
  await observe(async ({browser, baseURL, runtime}) => {
  const report={at:new Date().toISOString(),hashes,browser:await browser.version(),runtime,scenarios:[]};
  for (const width of [390,320]) {
    const ctx=await browser.newContext({viewport:{width,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1,locale:'es-ES'});
    const page=await ctx.newPage(); await page.goto(baseURL + '/cases/pulso/'); await page.waitForFunction(()=>window.PULSO);
    const geometry=()=>({requested:null,innerWidth,clientWidth:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth,visualViewport:visualViewport.width,overflow:[...document.querySelectorAll('body *')].map(e=>{const r=e.getBoundingClientRect();return {selector:e.id?'#'+e.id:e.tagName.toLowerCase()+'.'+[...e.classList].join('.'),x:r.x,width:r.width,right:r.right,text:e.childElementCount===0?e.textContent?.slice(0,100):null};}).filter(r=>r.right>document.documentElement.clientWidth+1&&r.width>1)});
    const baseline=await page.evaluate(geometry);
    await page.addStyleTag({content:'*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}'});
    const spacing=await page.evaluate(geometry); await page.screenshot({path:path.join(OUT,`spacing-${width}.png`),fullPage:true});
    report.scenarios.push({requestedWidth:width,baseline,spacing}); await ctx.close();
  }
  await fs.writeFile(path.join(OUT,'results.json'),JSON.stringify(report,null,2));
    console.log(JSON.stringify(report,null,2));
  }, {root:ROOT, lifecyclePath:path.join(OUT, 'observation.json')});
})().catch(error=>{console.error(error);process.exitCode=1;});

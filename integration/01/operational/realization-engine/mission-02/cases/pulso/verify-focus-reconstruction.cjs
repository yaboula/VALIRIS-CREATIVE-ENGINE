/* Narrow check after the visible timeline focus repair; distinct from verify-05. */
const fs=require('node:fs/promises');
const path=require('node:path');
const crypto=require('node:crypto');
const assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const {observe, observationOutput}=require('../../scripts/browser.cjs');
const ROOT=path.resolve(__dirname,'../..');
const OUT=observationOutput(process.argv[2]||`focus-${Date.now()}`);
const files=['index.html','style.css','app.js','domain.mjs','initial-state.js'];
const sha=bytes=>crypto.createHash('sha256').update(bytes).digest('hex');
function luminance(c){return c.map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0);}
function contrast(a,b){const x=luminance(a),y=luminance(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);}
(async()=>{
  await fs.mkdir(path.dirname(OUT), {recursive:true}); await fs.mkdir(OUT);
  const report={revision:'0.1.0-rc.2',purpose:'Post-verify-05 timeline focus repair only',startedAt:new Date().toISOString(),sourceHashes:{},errors:[],scenarios:[]};
  for(const file of files) report.sourceHashes[file]=sha(await fs.readFile(path.join(__dirname,file)));
  await observe(async ({browser, baseURL, runtime}) => {
  report.runtime={...runtime,node:process.version,browser:await browser.version(),playwright:require('playwright/package.json').version,pixelReader:'Python Pillow; exact pixels from original PNG'};
  try{
    for(const width of [1440,320]){
      const ctx=await browser.newContext({viewport:{width,height:width===320?740:1100},locale:'es-ES',deviceScaleFactor:1});
      const page=await ctx.newPage();page.on('pageerror',error=>report.errors.push(String(error)));
      await page.goto(baseURL + '/cases/pulso/');await page.waitForFunction(()=>window.PULSO);
      await page.locator('#next').focus();await page.keyboard.press('Tab');assert.equal(await page.locator('#timeline').evaluate(e=>e===document.activeElement),true);
      await page.keyboard.press('ArrowRight');assert.equal(await page.evaluate(()=>PULSO.snapshot().phase),100);assert.equal(await page.evaluate(()=>PULSO.snapshot().playing),false);
      const geometry=await page.locator('#timeline').evaluate(e=>{
        const box=x=>{const r=x.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height,bottom:r.bottom};};
        const range=box(e),score=box(document.querySelector('.score')),before=box(document.querySelector('.timeline-label')),after=box(document.querySelector('.time-labels')),css=getComputedStyle(e);
        return {active:e===document.activeElement,focusVisible:e.matches(':focus-visible'),outlineColor:css.outlineColor,outlineWidth:css.outlineWidth,outlineOffset:css.outlineOffset,background:getComputedStyle(document.querySelector('.score')).backgroundColor,beforeGap:range.y-before.bottom,afterGap:after.y-range.bottom,range,score,pixel:{x:Math.floor(range.x-score.x-6),y:Math.floor(range.y-score.y+range.height/2)},pageWidth:document.documentElement.scrollWidth};
      });
      const filename=`timeline-${width}.png`;await page.locator('.score').screenshot({path:path.join(OUT,filename)});
      const pixel=JSON.parse(execFileSync('python',['-c','import json,sys; from PIL import Image; print(json.dumps(Image.open(sys.argv[1]).convert("RGB").getpixel((int(sys.argv[2]),int(sys.argv[3])))))',path.join(OUT,filename),String(geometry.pixel.x),String(geometry.pixel.y)],{encoding:'utf8'}));
      const background=geometry.background.match(/\d+/g).map(Number);const measuredContrast=contrast(pixel,background);
      assert(geometry.active&&geometry.focusVisible);assert.equal(geometry.outlineWidth,'3px');assert.equal(geometry.outlineOffset,'4px');assert(geometry.beforeGap>=7&&geometry.afterGap>=7);assert.equal(geometry.pageWidth,width);assert.deepEqual(pixel,[32,34,31]);assert(measuredContrast>=3);
      report.scenarios.push({width,...geometry,filename,pngSHA256:sha(await fs.readFile(path.join(OUT,filename))),pixelRGB:pixel,contrast:measuredContrast,keyboard:'Tab from next step reaches timeline; ArrowRight seeks 100ms and stays paused'});
      await ctx.close();
    }
    assert.equal(report.errors.length,0);
    for(const file of files)assert.equal(sha(await fs.readFile(path.join(__dirname,file))),report.sourceHashes[file]);
    report.status='passed';
  }catch(error){report.status='failed';report.failure=String(error);process.exitCode=1;}
  finally{report.finishedAt=new Date().toISOString();await fs.writeFile(path.join(OUT,'results.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));}
  }, {root:ROOT, lifecyclePath:path.join(OUT, 'observation.json')});
})().catch(error=>{console.error(error);process.exitCode=1;});

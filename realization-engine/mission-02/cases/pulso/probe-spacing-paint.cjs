/* Classify one incomplete full-page screenshot; does not change application sources. */
const fs=require('node:fs/promises'),path=require('node:path'),http=require('node:http'),crypto=require('node:crypto');
const {execFileSync}=require('node:child_process');
const {chromium}=require('playwright');
const ROOT=path.resolve(__dirname,'../..'),OUT=path.join(ROOT,'evidence/pulso/reconstruction-01',(process.argv[2]||'spacing-paint-probe').replace(/[^a-zA-Z0-9_-]/g,'-'));
(async()=>{
 await fs.mkdir(OUT);
 const sourceHashes={};for(const n of ['index.html','style.css','app.js','domain.mjs','initial-state.js'])sourceHashes[n]=crypto.createHash('sha256').update(await fs.readFile(path.join(__dirname,n))).digest('hex');
 const server=http.createServer(async(req,res)=>{let file=path.resolve(ROOT,'.'+new URL(req.url,'http://local').pathname);if(!file.startsWith(ROOT+path.sep)){res.writeHead(403);res.end();return;}try{if((await fs.stat(file)).isDirectory())file=path.join(file,'index.html');res.setHeader('content-type',({'.html':'text/html','.css':'text/css','.js':'text/javascript','.mjs':'text/javascript'})[path.extname(file)]||'application/octet-stream');res.end(await fs.readFile(file));}catch{res.writeHead(404);res.end();}});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const browser=await chromium.launch({executablePath:'/tmp/chromium',headless:true}),ctx=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1,locale:'es-ES'}),page=await ctx.newPage();
 const report={at:new Date().toISOString(),sourceHashes,browser:await browser.version(),errors:[],captures:[]};page.on('pageerror',e=>report.errors.push(String(e)));
 try{
  await page.goto(`http://127.0.0.1:${server.address().port}/cases/pulso/`);await page.waitForFunction(()=>window.PULSO);
  await page.locator('#more').tap();await page.locator('#adopt').tap();await page.locator('#undo').tap();
  for(const width of [390,320,760,768,1000])await page.setViewportSize({width,height:844});
  await page.setViewportSize({width:320,height:740});await page.locator('#timeline').focus();await page.keyboard.press('ArrowRight');
  await page.locator('#total-input').fill('1300');await page.addScriptTag({path:require.resolve('axe-core',{paths:[ROOT]})});report.axeViolations=await page.evaluate(async()=>(await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})).violations.length);
  await page.locator('#cancel').tap();await page.addStyleTag({content:'*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}'});await page.setViewportSize({width:390,height:844});
  for(const name of ['immediate','two-frames','after-150ms']){
   if(name==='two-frames')await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
   if(name==='after-150ms')await page.waitForTimeout(150);
   const geometry=await page.evaluate(()=>({innerWidth,clientWidth:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth,nodes:['.commit-row h3','.commit-row p','#cancel','#adopt','.score-heading h2','.eyebrow','.score-heading>p:last-child'].map(selector=>{const e=document.querySelector(selector),r=e.getBoundingClientRect(),c=getComputedStyle(e);return {selector,text:e.textContent,x:r.x+scrollX,y:r.y+scrollY,width:r.width,height:r.height,visibility:c.visibility,display:c.display,opacity:c.opacity,color:c.color};})}));
   const filename=name+'.png';await page.screenshot({path:path.join(OUT,filename),fullPage:true});
   const counts=JSON.parse(execFileSync('python',['-c','import json,sys; from PIL import Image; im=Image.open(sys.argv[1]).convert("RGB"); boxes=json.loads(sys.argv[2]); print(json.dumps([{ "selector":b["selector"], "darkPixels":sum(1 for c in im.crop((int(b["x"]),int(b["y"]),int(b["x"]+b["width"]),int(b["y"]+b["height"]))).get_flattened_data() if max(c)<90)} for b in boxes]))',path.join(OUT,filename),JSON.stringify(geometry.nodes)],{encoding:'utf8'}));
   report.captures.push({name,geometry,darkPixelCounts:counts,sha256:crypto.createHash('sha256').update(await fs.readFile(path.join(OUT,filename))).digest('hex')});
  }
  report.status='completed';
 }catch(error){report.status='failed';report.failure=String(error);process.exitCode=1;}
 finally{await fs.writeFile(path.join(OUT,'results.json'),JSON.stringify(report,null,2));await ctx.close();await browser.close();await new Promise(r=>server.close(r));console.log(JSON.stringify({status:report.status,errors:report.errors,captures:report.captures.map(c=>({name:c.name,darkPixelCounts:c.darkPixelCounts}))},null,2));}
})().catch(error=>{console.error(error);process.exitCode=1;});

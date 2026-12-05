/* MAT-02: rendered header evidence. Uses the shared, locally configured browser. */
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { observe, missionRoot } = require('../../scripts/browser.cjs');

const phase = process.argv[2] || 'after';
if (!['before', 'after'].includes(phase)) throw new Error('Use before or after');
const output = path.join(__dirname, `run-${phase}-${new Date().toISOString().replaceAll(':', '-')}`);
fs.mkdirSync(output, { recursive: false });
fs.copyFileSync(__filename,path.join(output,'runner-source.cjs'));
fs.copyFileSync(require.resolve('../../scripts/browser.cjs'),path.join(output,'browser-helper-source.cjs'));
const sha = filename => crypto.createHash('sha256').update(fs.readFileSync(filename)).digest('hex');
const sourceRoot = phase === 'before' ? path.join(__dirname, 'rc1-sources') : path.join(missionRoot, 'cases/claros');
const sourceHashes = () => Object.fromEntries(fs.readdirSync(sourceRoot).filter(n => /\.(html|css|m?js)$/.test(n)).map(n => [n, sha(path.join(sourceRoot,n))]));
const report = {
  finding: 'MAT-02', phase, startedAt: new Date().toISOString(),
  auditedCommit: '0d09e2304643aa68a915efd847db874b6105bddd',
  auditEpisodeStatus: 'Matched to original M3 scripts/observe_candidates.py and scripts/focused_followup.py: Chromium 158, 320×720, identical spacing values; before run also repeats the temporary wrap perturbation and its removal.',
  scope: 'Rendered local Chromium header geometry, full text visibility, keyboard route, essay navigation and reference count. No screen-reader, device or universal accessibility claim.',
  sourceHashes: sourceHashes(),
  runnerHash: sha(__filename), conditions: [], checks: [], errors: [],
};
const spacing = '*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}';
const longNote = 'MEMORIA DE LOS TRABAJOS QUE HACEMOS JUNTOS Y PODEMOS VOLVER A COMPARTIR';
const check = (name, passed, detail) => { report.checks.push({ name, passed, detail }); };

async function measurements(page) {
  return page.evaluate(() => {
    const header = document.querySelector('.masthead');
    const rect = element => { const r = element.getBoundingClientRect(); return {x:r.x,y:r.y,width:r.width,height:r.height,right:r.right,bottom:r.bottom}; };
    const elements = ['.masthead','.brand','.brand-mark','.brand-stop','.masthead-note','.notebook-link','#reference-count'].map(selector=>{
      const e=document.querySelector(selector), s=getComputedStyle(e);
      return {selector,rect:rect(e),text:e.textContent.trim(),display:s.display,visibility:s.visibility,opacity:s.opacity,overflowX:s.overflowX,textOverflow:s.textOverflow,fontSize:s.fontSize,lineHeight:s.lineHeight,letterSpacing:s.letterSpacing,wordSpacing:s.wordSpacing};
    });
    const textRects=[];
    const walker=document.createTreeWalker(header,NodeFilter.SHOW_TEXT);
    while(walker.nextNode()) {
      const node=walker.currentNode;if(!node.textContent.trim())continue;
      const range=document.createRange();range.selectNodeContents(node);
      textRects.push({text:node.textContent.trim(),rects:[...range.getClientRects()].map(r=>({x:r.x,y:r.y,right:r.right,bottom:r.bottom,width:r.width,height:r.height}))});
    }
    const width=innerWidth;
    return {viewport:{width,height:innerHeight},document:{clientWidth:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth},header:{clientWidth:header.clientWidth,scrollWidth:header.scrollWidth,rect:rect(header)},elements,textRects,
      outsideHeader:elements.filter(e=>e.selector!=='.masthead'&&e.display!=='none'&&(e.rect.x<0||e.rect.right>width+.5)),
      outsideText:textRects.filter(t=>t.rects.some(r=>r.x<0||r.right>width+.5)),
      overlappingGroups:[['.brand','.masthead-note'],['.brand','.notebook-link'],['.masthead-note','.notebook-link']].filter(pair=>{
        const [a,b]=pair.map(selector=>elements.find(e=>e.selector===selector));return a.display!=='none'&&b.display!=='none'&&a.rect.x<b.rect.right&&a.rect.right>b.rect.x&&a.rect.y<b.rect.bottom&&a.rect.bottom>b.rect.y;
      })
    };
  });
}

(async () => {
  await observe(async ({browser,baseURL,version,runtime})=>{
    report.runtime={browser:version,playwright:require('playwright/package.json').version,node:process.version,...runtime};
    const cases=phase==='before'
      ? [{width:320,spaced:false},{width:320,spaced:true},{width:1440,spaced:false}]
      : [{width:320,spaced:false},{width:320,spaced:true},{width:320,spaced:true,longNote:true},{width:360,spaced:true},{width:390,spaced:false},{width:500,spaced:true},{width:671,spaced:true},{width:672,spaced:true},{width:673,spaced:true},{width:760,spaced:true},{width:1050,spaced:true},{width:1280,spaced:false},{width:1440,spaced:false},{width:1440,spaced:true}];
    for (const spec of cases) {
      const label=`${spec.width}-${spec.spaced?'spacing':'standard'}${spec.longNote?'-long-note':''}`;
      const height=spec.width===320?720:spec.width===390?844:spec.width===1280?800:spec.width===1440?1000:900;
      const context=await browser.newContext({viewport:{width:spec.width,height},locale:'es-ES',deviceScaleFactor:1});
      try {
        const page=await context.newPage();
        page.on('pageerror',error=>report.errors.push({case:label,message:error.message}));
        if(phase==='before')await page.route('**/cases/claros/**',route=>{
          const suffix=new URL(route.request().url()).pathname.split('/').pop()||'index.html';
          const filename=path.join(sourceRoot,suffix);
          return fs.existsSync(filename)?route.fulfill({path:filename,contentType:suffix.endsWith('.css')?'text/css':suffix.endsWith('.js')?'text/javascript':'text/html'}):route.continue();
        });
        await page.goto(baseURL+'/cases/claros/');
        if(phase==='after')await page.waitForFunction(()=>document.documentElement.dataset.storageReady==='true');
        await page.evaluate(()=>document.fonts.ready);
        if(phase==='before')await page.waitForTimeout(200);
        if(spec.spaced)await page.addStyleTag({content:spacing});
        if(spec.longNote)await page.locator('.masthead-note').evaluate((e,text)=>{e.textContent=text;},longNote);
        if(phase==='before')await page.waitForTimeout(100);
        const measured=await measurements(page);
        const screenshot=label+'.png';
        await page.screenshot({path:path.join(output,screenshot)});
        report.conditions.push({label,spacingCSS:spec.spaced?spacing:null,syntheticContent:spec.longNote?{selector:'.masthead-note',text:longNote,scope:'Countercase only; does not change candidate source text.'}:null,measured,screenshot});
        const clean=measured.outsideHeader.length===0&&measured.outsideText.length===0&&measured.overlappingGroups.length===0;
        check(label+' header fits without overlap',clean,measured);
        if(phase==='after') {
          check(label+' all content remains visible',measured.elements.every(e=>e.display!=='none'&&e.visibility==='visible'&&e.opacity!=='0'&&e.overflowX!=='hidden'&&e.overflowX!=='clip'&&e.textOverflow!=='ellipsis')&&measured.textRects.every(t=>t.rects.length>0),measured.elements);
          check(label+' page has no horizontal overflow',measured.document.scrollWidth<=measured.document.clientWidth,measured.document);
        }
        if(spec.width===320&&spec.spaced&&!spec.longNote) {
          if(phase==='before') {
            const perturbation=await page.addStyleTag({content:'.masthead{flex-wrap:wrap}'});
            await page.waitForTimeout(50);
            const temporaryWrap=await measurements(page);
            await page.screenshot({path:path.join(output,'320-spacing-temporary-wrap.png')});
            await perturbation.evaluate(e=>e.remove());
            await page.waitForTimeout(50);
            const restored=await measurements(page);
            report.auditorCausalEpisode={before:measured,temporaryWrap,restored};
            check('auditor causal episode repeats 340 to 320 to 340',measured.document.scrollWidth===340&&temporaryWrap.document.scrollWidth===320&&restored.document.scrollWidth===340,report.auditorCausalEpisode);
          }
          const focus=[];
          for(let i=0;i<3;i++) {
            await page.keyboard.press('Tab');
            focus.push(await page.evaluate(()=>{const e=document.activeElement,s=getComputedStyle(e),r=e.getBoundingClientRect();return {className:e.className,text:e.textContent.trim(),outlineStyle:s.outlineStyle,outlineWidth:s.outlineWidth,outlineOffset:s.outlineOffset,rect:{x:r.x,y:r.y,right:r.right,bottom:r.bottom}};}));
          }
          report.keyboard={route:focus};
          check('keyboard order is skip, identity, essay',focus[0].className==='skip'&&focus[1].className==='brand'&&focus[2].className==='notebook-link',focus);
          const f=focus[2];
          check('essay focus ring visible within viewport',f.outlineStyle==='solid'&&parseFloat(f.outlineWidth)>0&&f.rect.x>=8&&f.rect.right<=spec.width-8&&f.rect.y>=8&&f.rect.bottom<=height-8,f);
          await page.screenshot({path:path.join(output,'320-spacing-focus.png')});
          await page.keyboard.press('Enter');
          await page.waitForFunction(()=>location.hash==='#ensayo');
          await page.waitForFunction(()=>document.querySelector('#ensayo').getBoundingClientRect().top>=0&&document.querySelector('#ensayo').getBoundingClientRect().top<innerHeight);
          const navigation=await page.evaluate(()=>({hash:location.hash,rect:document.querySelector('#ensayo').getBoundingClientRect().toJSON()}));
          check('essay link reaches the real essay section',navigation.hash==='#ensayo'&&navigation.rect.top>=0&&navigation.rect.top<height,navigation);
          await page.locator('[data-open="bench"]').click();
          await page.locator('#add-reference').click();
          await page.waitForFunction(()=>document.querySelector('#reference-count').textContent==='1');
          if(await page.locator('#story-dialog').evaluate(e=>e.open))await page.keyboard.press('Escape');
          await page.evaluate(()=>scrollTo(0,0));
          await page.waitForFunction(()=>scrollY===0);
          const count=await measurements(page);
          check('reference operation updates visible counter',count.elements.find(e=>e.selector==='#reference-count').text==='1',count.elements.find(e=>e.selector==='#reference-count'));
          await page.screenshot({path:path.join(output,'320-spacing-count.png')});
          if(phase==='after') {
            for(const [source,expected] of [['garden','2'],['curtain','3']]) {
              await page.locator(`[data-open="${source}"]`).click();
              await page.locator('#add-reference').click();
              await page.waitForFunction(value=>document.querySelector('#reference-count').textContent===value,expected);
              if(await page.locator('#story-dialog').evaluate(e=>e.open))await page.keyboard.press('Escape');
            }
            await page.evaluate(()=>scrollTo(0,0));
            await page.waitForFunction(()=>scrollY===0);
            const fullCount=await measurements(page);
            check('all three available references remain counted and visible',fullCount.elements.find(e=>e.selector==='#reference-count').text==='3'&&fullCount.outsideHeader.length===0&&fullCount.outsideText.length===0,fullCount);
            await page.screenshot({path:path.join(output,'320-spacing-three-references.png')});
          }
        }
      } finally {await context.close();}
    }
    if(phase==='after') {
      const context=await browser.newContext({viewport:{width:320,height:720},locale:'es-ES',deviceScaleFactor:1});
      try {
        const a=await context.newPage(),b=await context.newPage();
        for(const [name,page] of [['A',a],['B',b]]) {
          page.on('pageerror',error=>report.errors.push({case:'recovery-'+name,message:error.message}));
          await page.goto(baseURL+'/cases/claros/');
          await page.waitForFunction(()=>document.documentElement.dataset.storageReady==='true');
        }
        const versions={a:'Versión A: reparar el banco y conservar el trabajo antes de elegir una herramienta.\nReferencia propia: '+ 'identificador'.repeat(14),b:'Versión B: sostener las piezas y comprobar el conjunto antes de perforar.\nPregunta que sigue abierta: '+ 'continuidad'.repeat(16)};
        await b.locator('#notes').focus();
        await a.locator('#notes').fill(versions.a);
        await a.waitForFunction(()=>document.querySelector('#save-status').textContent.startsWith('Guardado en este navegador'));
        await b.locator('#notes').fill(versions.b);
        await b.waitForFunction(()=>document.querySelector('#save-status').textContent.startsWith('Versiones conservadas'));
        await b.addStyleTag({content:spacing});
        await b.locator('#recovery-summary').click();
        await b.waitForFunction(()=>document.querySelectorAll('#writing-conflicts .writing-version').length===2&&document.querySelectorAll('#writing-history .writing-version').length>=4);
        const layout=await b.evaluate(()=>{
          const panel=document.querySelector('#writing-recovery');
          return {viewport:{width:innerWidth,height:innerHeight},documentWidth:document.documentElement.scrollWidth,open:panel.open,summary:document.querySelector('#recovery-summary').textContent,
            conflictTexts:[...document.querySelectorAll('#writing-conflicts .writing-version-text')].map(e=>e.textContent),
            outside:[...panel.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.x<0||r.right>innerWidth+.5);}).map(e=>({tag:e.tagName,class:e.className,text:e.textContent})),
            versionStyles:[...panel.querySelectorAll('.writing-version-text')].map(e=>{const s=getComputedStyle(e);return {whiteSpace:s.whiteSpace,overflowWrap:s.overflowWrap,overflowX:s.overflowX};})};
        });
        report.adjacentRecovery={setup:'Two normal pages share one local origin. B keeps its notes field focused while A saves, then writes a different version. The long strings are real user-field input for a layout countercase; no storage or domain injection.',versions,spacingCSS:spacing,layout,focus:[]};
        check('recovery panel exposes both complete conflicting writings',layout.open&&layout.conflictTexts.includes(versions.a)&&layout.conflictTexts.includes(versions.b),layout);
        check('recovery panel with long unbroken text fits 320 px without clipping',layout.documentWidth===320&&layout.outside.length===0&&layout.versionStyles.every(s=>s.whiteSpace==='pre-wrap'&&s.overflowWrap==='anywhere'&&s.overflowX==='visible'),layout);
        await b.screenshot({path:path.join(output,'320-spacing-recovery-full.png'),fullPage:true});
        for(let i=0;i<2;i++) {
          await b.keyboard.press('Tab');
          // Keyboard navigation can initiate native smooth scrolling. Observe its
          // delivered visible state, not the geometry in the event's first task.
          await b.waitForFunction(()=>{const e=document.activeElement,r=e.getBoundingClientRect();return !!e.closest('#writing-conflicts')&&r.y>=8&&r.bottom<=innerHeight-8;});
          const focus=await b.evaluate(()=>{const e=document.activeElement,r=e.getBoundingClientRect(),s=getComputedStyle(e);return {insideConflicts:!!e.closest('#writing-conflicts'),text:e.textContent,rect:{x:r.x,y:r.y,right:r.right,bottom:r.bottom},outlineStyle:s.outlineStyle,outlineWidth:s.outlineWidth};});
          report.adjacentRecovery.focus.push(focus);
          check('recovery choice '+(i+1)+' is reachable by keyboard with visible focus',focus.insideConflicts&&focus.rect.x>=8&&focus.rect.right<=312&&focus.rect.y>=8&&focus.rect.bottom<=712&&focus.outlineStyle==='solid'&&parseFloat(focus.outlineWidth)>0,focus);
          await b.screenshot({path:path.join(output,'320-spacing-recovery-choice-'+(i+1)+'.png')});
        }
      } finally {await context.close();}
    }
    if(phase==='after')check('no uncaught page errors',report.errors.length===0,report.errors);
  },{lifecyclePath:path.join(output,'lifecycle.json')});
  report.sourceHashesAtEnd=sourceHashes();
  check('application source stayed unchanged throughout execution',JSON.stringify(report.sourceHashes)===JSON.stringify(report.sourceHashesAtEnd),report.sourceHashesAtEnd);
  report.status=phase==='before'?'baseline_observed':report.checks.every(c=>c.passed)?'passed':'failed';
})().catch(error=>{report.status='execution_failed';report.failure={name:error.name,message:error.message,stack:error.stack};process.exitCode=1;}).finally(()=>{
  report.finishedAt=new Date().toISOString();
  fs.writeFileSync(path.join(output,'results.json'),JSON.stringify(report,null,2)+'\n');
  console.log(JSON.stringify({output,status:report.status,checks:report.checks.length,failed:report.checks.filter(c=>!c.passed).map(c=>c.name)},null,2));
  if(phase==='after'&&report.status!=='passed')process.exitCode=1;
});

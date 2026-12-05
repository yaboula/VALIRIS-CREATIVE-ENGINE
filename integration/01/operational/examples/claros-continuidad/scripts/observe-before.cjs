/* New B observation of unchanged RC2 bytes; no historical tests are relabelled. */
const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const crypto = require('node:crypto');
const sourceRoot = [path.resolve(__dirname,'../../..'),path.resolve(__dirname,'../../../../..')]
  .find(candidate=>fs.existsSync(path.join(candidate,'realization-engine/mission-02/scripts/browser.cjs')));
if (!sourceRoot) throw new Error('The complete VALIRIS distribution is required.');
const { observe } = require(path.join(sourceRoot,'realization-engine/mission-02/scripts/browser.cjs'));
const root = path.resolve(__dirname, '..');
const productRoot = path.join(root, 'evidence', 'before-source');
const output = path.join(root, 'evidence', process.argv[2] || 'before-run');
if (fs.existsSync(output)) throw new Error('Use a new evidence directory.');
fs.mkdirSync(output, {recursive:true});
const checks = [];
const record = (name, data) => checks.push({name, status:'PASS', ...data});
const sha = p => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const sources = Object.fromEntries(['index.html','app.js','style.css','persistence.js','persistence.css'].map(n=>[n,sha(path.join(productRoot,n))]));
const report = {kind:'new-integration-exercise-B', sources, checks, status:'RUNNING', limits:['Chromium headless; no human reception or assistive technology observation','Existing RC2 implementation executed anew; not a new independent audit']};
observe(async ({browser, baseURL, runtime}) => {
  report.runtime = runtime;
  const context = await browser.newContext({viewport:{width:1365,height:900}, acceptDownloads:true});
  await context.tracing.start({screenshots:true,snapshots:true,sources:true});
  const page = await context.newPage();
  const errors = []; page.on('pageerror', e=>errors.push(e.message));
  try {
    await page.goto(baseURL + '/');
    await page.waitForFunction(()=>document.documentElement.dataset.storageReady === 'true');
    assert.equal(await page.locator('#essay-references .reference').count(),0);
    record('Contemplation creates no chosen reference');
    await page.getByRole('button',{name:'Comparar banco y jardineras'}).click();
    const comparison = await page.locator('#comparison-content').innerText();
    assert(comparison.includes('El banco') && comparison.includes('Las jardineras'));
    assert(comparison.includes('no describe'));
    record('Comparison retains two referents and absent testimony',{visibleText:comparison});
    await page.getByRole('button',{name:'Llevar ambos relatos a mi ensayo'}).click();
    await page.getByRole('button',{name:'Ir a mi escritura',exact:true}).filter({visible:true}).click();
    await page.locator('#intention').fill('Reparar una jardinera que ya tengo');
    await page.locator('#notes').fill('Mi jardinera: comprobar la sujeción antes de perforar; conservar lo que averigüe.');
    await page.locator('#essay-title').click();
    await page.waitForFunction(()=>document.querySelector('#save-status').textContent.startsWith('Guardado en este navegador'));
    assert.equal(await page.locator('#essay-references .reference').count(),2);
    record('Chosen references and own writing coexist');
    await page.reload();
    await page.waitForFunction(()=>document.documentElement.dataset.storageReady === 'true');
    assert.equal(await page.locator('#notes').inputValue(),'Mi jardinera: comprobar la sujeción antes de perforar; conservar lo que averigüe.');
    assert.equal(await page.locator('#essay-references .reference').count(),2);
    record('Own writing and chosen references survive reload in same origin');
    await page.locator('.scenario summary').click();
    await page.locator('#source-state').selectOption('changed');
    await page.waitForFunction(()=>document.querySelector('#scenario-status').textContent.includes('corregido'));
    assert((await page.locator('#essay-references').innerText()).includes('versión 1'));
    assert.equal(await page.locator('#notes').inputValue(),'Mi jardinera: comprobar la sujeción antes de perforar; conservar lo que averigüe.');
    record('Reading current source does not rewrite chosen historical consultation or personal text');
    await page.locator('#writing-recovery summary').click();
    const downloadEvent=page.waitForEvent('download');
    await page.locator('#download-history').click();
    const download=await downloadEvent;
    await download.saveAs(path.join(output,'claros-versiones-escritura.json'));
    const archive=JSON.parse(fs.readFileSync(path.join(output,'claros-versiones-escritura.json'),'utf8'));
    assert(archive.revisions.some(r=>r.field==='notes' && r.value.includes('sujeción')));
    assert(!JSON.stringify(archive).includes('Las piezas estaban bien.'));
    record('Existing export preserves private writing histories without source excerpts',{exportedRevisionCount:archive.revisions.length});
    const importInputs=await page.locator('input[type=file]').count();
    record('Existing product scope observed: no file-opening input for downloaded histories',{importInputs, interpretation:'Scope observation, not an RC2 defect'});
    await page.locator('#writing-recovery summary').click();
    await page.screenshot({path:path.join(output,'desktop.png'),fullPage:true});
    await page.setViewportSize({width:320,height:900});
    await page.screenshot({path:path.join(output,'narrow.png'),fullPage:true});
    const geometry=await page.evaluate(()=>({requestedWidth:320,innerWidth,scrollWidth:document.documentElement.scrollWidth}));
    assert.equal(geometry.scrollWidth,320); record('Narrow baseline preserves page extent',{geometry});
    assert.deepEqual(errors,[]); record('No page JavaScript errors observed');
    report.status='PASS';
  } finally {
    report.errors=errors;
    await context.tracing.stop({path:path.join(output,'trace.zip')});
    await context.close();
  }
},{root:productRoot, label:'Claros integration B unchanged source', lifecyclePath:path.join(output,'lifecycle.json')})
.catch(error=>{report.status='FAIL';report.failure=error.message;process.exitCode=1;})
.finally(()=>{fs.writeFileSync(path.join(output,'results.json'),JSON.stringify(report,null,2)+'\n');});

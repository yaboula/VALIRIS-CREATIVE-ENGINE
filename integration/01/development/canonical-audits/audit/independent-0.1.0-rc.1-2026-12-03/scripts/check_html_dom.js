const fs=require('fs'),vm=require('vm'),path=require('path');
const root='/workspace/scratch/55235b97f453/audit-valiris-rc1',dir=path.join(root,'technical/deliverable-review');
const f=JSON.parse(fs.readFileSync(path.join(dir,'html-dom-fixture.json'),'utf8'));
function el(v={}){return {value:'',disabled:false,style:{},handlers:{},addEventListener(e,fn){this.handlers[e]=fn},setAttribute(k,v){this[k]=v},classList:{toggle(){}},...v}}
const tabs=f.tabs.map(t=>el({dataset:{tab:t}}));const fields={};for(const id of ['q','sp','count','empty','clear'])fields[id]=el();
const sections=Object.fromEntries(Object.entries(f.sections).map(([id,rows])=>[id,el({querySelectorAll(sel){if(sel==='.record')return rows;if(sel==='.intro,figure,.big')return[];throw Error('Unexpected selector '+sel)}})]));
const document={querySelector(sel){const id=sel.slice(1);return fields[id]||sections[id]},querySelectorAll(sel){if(sel==='nav button')return tabs;if(sel==='main>section')return Object.values(sections);throw Error('Unexpected '+sel)}};
vm.runInNewContext(f.script,{document,location:{hash:''},history:{replaceState(){}},console},{timeout:2000});
const result={method:'Actual inline JavaScript executed against a minimal DOM populated from the parsed final HTML. Checks filter logic and structural content, not browser rendering.',browser_render_status:'Unavailable: Playwright bundled Chromium absent; system Chromium wrapper references a missing binary. No environment restrictions changed.',checks:[],external_scripts:f.external_scripts,external_images:f.external_images};
function activate(id){tabs.find(t=>t.dataset.tab===id).handlers.click()}
function visible(id){return f.sections[id].filter(r=>!r.hidden).length}
for(const [id,n] of [['hallazgos',8],['conocimiento',62],['contratos',54],['pruebas',13]]){activate(id);result.checks.push({id,expected:n,observed:visible(id),passed:visible(id)===n})}
activate('conocimiento');fields.q.value='CE-F32';fields.q.handlers.input();result.checks.push({id:'search_CE-F32',expected:1,observed:visible('conocimiento'),passed:visible('conocimiento')===1});
fields.clear.handlers.click();fields.sp.value='P07';fields.sp.handlers.change();result.checks.push({id:'filter_P07',observed:visible('conocimiento'),passed:visible('conocimiento')>0&&visible('conocimiento')<62});
fields.clear.handlers.click();fields.q.value='zzzznonexistent';fields.q.handlers.input();result.checks.push({id:'empty_state',passed:visible('conocimiento')===0&&fields.empty.style.display==='block'});
fields.clear.handlers.click();fields.sp.value='P07';activate('cobertura');result.checks.push({id:'coverage_ignores_specialization_filter',passed:fields.sp.disabled&&visible('cobertura')===f.sections.cobertura.length});
result.all_pass=result.checks.every(c=>c.passed)&&!f.external_scripts.length&&!f.external_images.length;
fs.writeFileSync(path.join(dir,'html-checks.json'),JSON.stringify(result,null,2));console.log(JSON.stringify(result,null,2));

const changes=[{"row_id":"stage06","canvas_id":"i+4TFwwxCZA10o8GAn9WSRTz6kE=","before_text":"Siguiente etapa: auditoría independiente\nIntegridad, profundidad, coherencia, trazabilidad y suficiencia","after_text":"Etapa 06 · Auditoría favorable condicionada\nResolución y verificación de hallazgos · P08 abierta a aprobación","before_link":null,"after_link":"https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/main/research/piece-08/42-stage06-findings-resolution.md"}];
const generator="LQ2RrNhbd1LI";
const beforeTree=JSON.parse(JSON.stringify(skills.mindmaps.read(generator)));
const beforeRows=JSON.parse(JSON.stringify(skills.data.getCollection('gm0jKcIShujyF8haV++on0r+U30=_b')));
const inspected=JSON.parse(JSON.stringify(skills.basecanvasediting.inspect(changes.map(c=>c.canvas_id))));
for(let i=0;i<changes.length;i++){const c=changes[i],n=inspected[i];if(n.kind==='error'||n.label!==c.before_text)throw Error('Stale target '+c.row_id);if((n.lockedStatus.lockedAspects||[]).includes('content'))throw Error('Content locked '+c.row_id);if('before_link' in c&&(n.properties.Link||null)!==c.before_link)throw Error('Link differs '+c.row_id);}
for(const c of changes){await skills.basecanvasediting.setText({itemId:c.canvas_id,text:c.after_text});if('after_link' in c)await skills.hyperlink.setLinkOnBlock(c.canvas_id,c.after_link);}
const afterTree=JSON.parse(JSON.stringify(skills.mindmaps.read(generator)));
const afterRows=JSON.parse(JSON.stringify(skills.data.getCollection('gm0jKcIShujyF8haV++on0r+U30=_b')));
const patch=new Map(changes.map(c=>[c.row_id,c]));
const expectedRows=beforeRows.items.map(row=>patch.has(row.Id)?{...row,Text:patch.get(row.Id).after_text}:row);
const canonical=rs=>JSON.stringify([...rs].sort((a,b)=>a.Id.localeCompare(b.Id)));
if(canonical(expectedRows)!==canonical(afterRows.items))throw Error('Unexpected collection delta');
function flatten(tree){const d={};function f(n,parent){d[n.id]={id:n.id,text:n.text,parentId:parent||null,collapsed:n.collapsed,side:n.side,color:n.color};n.children.forEach(c=>f(c,n.id));}f(tree.root);return d;}
const a=flatten(beforeTree),b=flatten(afterTree),permitted=new Map(changes.map(c=>[c.canvas_id,c]));
if(Object.keys(a).length!==Object.keys(b).length)throw Error('Node count changed');
for(const [id,n] of Object.entries(a)){const expected=permitted.has(id)?{...n,text:permitted.get(id).after_text}:n;if(JSON.stringify(expected)!==JSON.stringify(b[id]))throw Error('Unexpected tree delta '+id);}
const validation=await skills.basecanvasediting.validateCanvas({itemIds:changes.map(c=>c.canvas_id),validators:['blockOverlap','textOverflow','textContrast']});
return {changes,allRowsPreservedExceptAuthorizedTexts:true,allNodeIdsParentsCollapseSidesColorsPreserved:true,validation,affected:skills.basecanvasediting.inspect(changes.map(c=>c.canvas_id))};

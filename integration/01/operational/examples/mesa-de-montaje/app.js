'use strict';
(() => {
  const KEY = 'valiris.mesa-de-montaje.v1';
  const BACKUP = `${KEY}.previous`;
  const RAW_BACKUP = `${KEY}.unrecognized`;
  // Keep the ordinary document near 500 KB by retiring distant history only.
  // The essential document may be larger: the existing schema admits 32 items,
  // two versions and pending forms. Six bytes bounds JSON escaping per UTF-16
  // code unit; the fixed allowances cover keys, numbers and container syntax.
  const HISTORY_TARGET_BYTES = 500000;
  const MAX_ITEM_BYTES = 48 + 6 * (160 + 60 + 2000 + 3000) + 128;
  const MAX_FORM_BYTES = 48 + 6 * (20 + 3000) + 64;
  const MAX_CORE_BYTES = 2 * 32 * MAX_ITEM_BYTES + 32 * MAX_FORM_BYTES + 4096;
  const MAX_ARCHIVE_BYTES = MAX_CORE_BYTES + HISTORY_TARGET_BYTES;
  const byteLength = raw => new TextEncoder().encode(raw).byteLength;
  const $ = id => document.getElementById(id);
  const clone = value => JSON.parse(JSON.stringify(value));
  const number = value => new Intl.NumberFormat('es-ES', { maximumFractionDigits: 2 }).format(value);
  const colors = ['#cad9c0','#a9bda4','#d9c8b4','#b9cebb','#d8c49c','#bed0c5'];
  const example = [
    {id:'umbral',title:'Un umbral, una pregunta',kind:'Entrada',minutes:4,note:'Dejar que el objeto aparezca antes de explicarlo.',description:'Una mesa vacía recibe la primera pieza. La pregunta abre el recorrido sin resolverlo.'},
    {id:'manos',title:'Lo que saben las manos',kind:'Voces',minutes:8,note:'Una voz termina antes de que entre la siguiente.',description:'Dos relatos breves acompañan objetos reparados. La escucha tiene su propio espacio.'},
    {id:'patio',title:'Atravesar el patio',kind:'Traslado',minutes:null,note:'Medir el recorrido en el lugar; no inventar una duración.',description:'La transición depende del espacio real. Mientras no se mida, su duración permanece abierta.'},
    {id:'inventario',title:'Inventario de pequeñas persistencias',kind:'Observación',minutes:12,note:'Tiempo para comparar las marcas, sin una respuesta correcta.',description:'Objetos que conservan huellas distintas se reúnen para permitir una mirada detenida.'},
    {id:'silencio',title:'Un minuto para mirar otra vez',kind:'Pausa',minutes:1,note:'No llenar el intervalo con una nueva instrucción.',description:'Una pausa breve devuelve la atención a una pieza que ya se había visto.'},
    {id:'salida',title:'Una última mirada',kind:'Salida',minutes:3,note:'Cerrar sin exigir una conclusión ni otra participación.',description:'El mismo objeto del inicio aparece desde otro lugar. El recorrido puede terminar aquí.'}
  ];
  function fresh() { return {schemaVersion:1,projectId:'lo-que-permanece',projectTitle:'Lo que permanece',revision:0,reference:clone(example),draft:clone(example),availableMinutes:40,selectedId:'umbral',forms:{},past:[],future:[],historyPruned:0}; }
  function object(value) { return value !== null && typeof value === 'object' && !Array.isArray(value); }
  function text(value,max) { return typeof value === 'string' && value.length <= max; }
  function knownKeys(value,keys) { if(Object.keys(value).some(key=>!keys.includes(key)))throw Error('El formato contiene propiedades que esta versión no reconoce.'); }
  function checkItems(items,expectedIds) {
    if (!Array.isArray(items) || items.length < 1 || items.length > 32) throw Error('La mesa necesita entre 1 y 32 fragmentos.');
    const ids = new Set();
    for (const item of items) {
      if (!object(item) || !text(item.id,48) || !/^[a-z0-9][a-z0-9-]*$/.test(item.id) || ids.has(item.id)) throw Error('Hay una identidad de fragmento ausente, repetida o inválida.');
      knownKeys(item,['id','title','kind','description','note','minutes']);
      ids.add(item.id);
      if (!text(item.title,160) || !item.title.trim() || !text(item.kind,60) || !text(item.description,2000) || !text(item.note,3000)) throw Error('Un fragmento contiene textos no admitidos.');
      if (item.minutes !== null && (typeof item.minutes !== 'number' || !Number.isFinite(item.minutes) || item.minutes < 0 || item.minutes > 240 || Math.abs(item.minutes*100-Math.round(item.minutes*100))>1e-8)) throw Error('Una duración debe estar por decidir o ser un número de 0 a 240 con hasta dos decimales.');
    }
    if (expectedIds && (ids.size !== expectedIds.size || [...ids].some(id=>!expectedIds.has(id)))) throw Error('El ensayo y su referencia no conservan los mismos fragmentos.');
    return ids;
  }
  function validate(raw) {
    if (!object(raw) || raw.schemaVersion !== 1) throw Error('El formato pertenece a otra versión o no es una mesa de montaje.');
    knownKeys(raw,['schemaVersion','projectId','projectTitle','revision','reference','draft','availableMinutes','selectedId','forms','past','future','historyPruned']);
    if(raw.historyPruned!==undefined&&(!Number.isSafeInteger(raw.historyPruned)||raw.historyPruned<0))throw Error('El horizonte del historial no es válido.');
    if (!text(raw.projectId,80) || !text(raw.projectTitle,160) || !raw.projectTitle.trim() || !Number.isInteger(raw.revision) || raw.revision < 0 || raw.revision > 1000000000) throw Error('La identidad o revisión del documento no es válida.');
    const ids = checkItems(raw.reference); checkItems(raw.draft,ids);
    if (!ids.has(raw.selectedId) || !Number.isInteger(raw.availableMinutes) || raw.availableMinutes < 1 || raw.availableMinutes > 600) throw Error('La selección o el tiempo disponible no es válido.');
    if (!object(raw.forms) || Object.keys(raw.forms).length > ids.size) throw Error('Las fichas en edición no son válidas.');
    for (const [id,form] of Object.entries(raw.forms)) {
      if (!ids.has(id) || !object(form) || !text(form.minutesText,20) || typeof form.pending !== 'boolean' || !text(form.note,3000)) throw Error('Una ficha pendiente no corresponde a esta mesa.');
      knownKeys(form,['minutesText','pending','note']);
    }
    for (const history of [raw.past,raw.future]) {
      if (!Array.isArray(history) || history.length>30) throw Error('El historial no es válido.');
      for (const point of history) {
        if (!object(point)||!text(point.label,240)||!Number.isInteger(point.availableMinutes)||point.availableMinutes<1||point.availableMinutes>600) throw Error('Un punto de recuperación no es válido.');
        knownKeys(point,['label','draft','availableMinutes']);
        checkItems(point.draft,ids);
      }
    }
    return {...clone(raw),historyPruned:raw.historyPruned||0};
  }
  function countPruned(value,count) {value.historyPruned=Math.min(Number.MAX_SAFE_INTEGER,(value.historyPruned||0)+count);}
  function limitHistoryCount(value,history) {const count=Math.max(0,history.length-30);if(count){history.splice(0,count);countPruned(value,count);}}
  function portable(value) {
    const next=clone(value),before=next.historyPruned||0;
    next.historyPruned=before;
    limitHistoryCount(next,next.past);limitHistoryCount(next,next.future);
    let raw=JSON.stringify(next);
    while(byteLength(raw)>HISTORY_TARGET_BYTES&&(next.past.length||next.future.length)) {
      // Both stacks pop their nearest point from the end. Remove the farthest
      // point from the longer side, preserving contiguous undo/redo sequences.
      (next.past.length>=next.future.length?next.past:next.future).shift();
      countPruned(next,1);raw=JSON.stringify(next);
    }
    validate(next);
    if(byteLength(raw)>MAX_ARCHIVE_BYTES)throw Error('La mesa supera el dominio de tamaño admitido; la copia anterior no se reemplazará.');
    return {state:next,raw,removed:next.historyPruned-before};
  }
  function readPortable(raw) {
    if(byteLength(raw)>MAX_ARCHIVE_BYTES)throw Error(`La copia supera ${number(MAX_ARCHIVE_BYTES)} bytes UTF-8.`);
    return portable(validate(JSON.parse(raw)));
  }
  let state = fresh(), lastRaw = null, blocked = false, blockedRaw = null, candidate = null, dirtyMemory = false;
  const rowNodes = new Map();
  const importDialog = $('import-dialog');
  const replaceDialog = $('replace-dialog');
  function announce(message) { $('announcement').textContent=message; }
  function showStorageWarning(message,raw=lastRaw) {
    blocked=true; blockedRaw=raw; $('storage-warning').hidden=false;
    $('storage-warning-text').textContent=message;
    $('download-original').hidden=typeof raw!=='string';
    $('reload-storage').hidden=typeof raw!=='string';
    $('storage-dot').classList.add('warning');
    $('save-status').textContent='Sesión conservada en memoria · guardado principal detenido';
  }
  function persist() {
    dirtyMemory=true;
    if (blocked) return false;
    try {
      const current=localStorage.getItem(KEY);
      if (current!==lastRaw) { showStorageWarning('Otra pestaña o sesión cambió la copia del navegador. Esta mesa sigue en pantalla; el guardado se ha detenido para no reemplazar ese trabajo.',current); return false; }
      const prepared=portable(state),raw=prepared.raw;
      localStorage.setItem(KEY,raw);
      if (localStorage.getItem(KEY)!==raw) throw Error('No se pudo verificar el guardado.');
      state=prepared.state;lastRaw=raw;dirtyMemory=false;
      $('storage-dot').classList.remove('warning');
      $('save-status').textContent=Object.keys(state.forms).length?'Mesa y fichas pendientes guardadas en este navegador':'Guardado en este navegador';
      return true;
    } catch { showStorageWarning('El navegador no permitió guardar. El trabajo sigue en esta sesión; usa «Guardar archivo» para solicitar una copia descargable. No se ha declarado guardado.',lastRaw); return false; }
  }
  function readInitial() {
    try {
      lastRaw=localStorage.getItem(KEY);
      if (lastRaw!==null) {
        const prepared=readPortable(lastRaw);state=prepared.state;
        $('save-status').textContent=Object.keys(state.forms).length?'Mesa recuperada con fichas todavía sin aplicar':'Mesa recuperada de este navegador';
        if(prepared.removed)$('save-status').textContent+=' · historial ajustado; escritura completa';
      }
    } catch(error) { showStorageWarning(`La copia existente no se abrió: ${error.message} Sus datos se conservan; el ejemplo que ves es una sesión temporal.`,lastRaw); }
    refreshBackupButton();
  }
  function refreshBackupButton() { try { $('restore-previous').hidden=!localStorage.getItem(BACKUP);$('retained-copy').hidden=!localStorage.getItem(RAW_BACKUP); } catch { $('restore-previous').hidden=true;$('retained-copy').hidden=true; } }
  function summarize(items) { const unresolved=items.filter(x=>x.minutes===null); return {known:Math.round(items.reduce((sum,x)=>sum+(x.minutes===null?0:x.minutes),0)*100)/100,unresolved}; }
  function formula(items) { const s=summarize(items);return `${number(s.known)} min${s.unresolved.length?` + ${s.unresolved.length} ${s.unresolved.length===1?'duración pendiente':'duraciones pendientes'}`:''}`; }
  function snapshot(label) { return {label,draft:clone(state.draft),availableMinutes:state.availableMinutes}; }
  function transact(label,change) {
    state.past.push(snapshot(label));limitHistoryCount(state,state.past);state.future=[];change();state.revision++;
    persist();render();announce(label);
  }
  function editorData(item) { return state.forms[item.id]||{minutesText:item.minutes===null?'':String(item.minutes),pending:item.minutes===null,note:item.note}; }
  function select(id,focusEditor=false) { state.selectedId=id;persist();render();if(focusEditor)$('inspector-title').scrollIntoView({block:'nearest'}); }
  function renderRibbon(id,items,scale) {
    const ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');
    svg.setAttribute('viewBox',`0 0 ${Math.max(1,scale)} 20`);svg.setAttribute('preserveAspectRatio','none');svg.setAttribute('aria-hidden','true');svg.style.width='100%';svg.style.height='100%';
    let position=0;
    for(const item of items.filter(x=>x.minutes!==null&&x.minutes>0)) {
      const node=document.createElementNS(ns,'rect');node.setAttribute('class','ribbon-segment');
      const referenceIndex=state.reference.findIndex(x=>x.id===item.id);
      node.setAttribute('x',String(position));node.setAttribute('y','0');node.setAttribute('width',String(item.minutes));node.setAttribute('height','20');
      node.setAttribute('fill',colors[referenceIndex%colors.length]);node.setAttribute('stroke','#fffdf6');node.setAttribute('stroke-width','1');node.setAttribute('vector-effect','non-scaling-stroke');node.dataset.itemId=item.id;
      svg.append(node);position+=item.minutes;
    }
    $(id).replaceChildren(svg);
  }
  function renderCorrespondence() {
    const body=document.createDocumentFragment();
    for(const [index,base] of state.reference.entries()) {
      const item=state.draft.find(x=>x.id===base.id),position=state.draft.findIndex(x=>x.id===base.id)+1;
      const row=document.createElement('tr');row.dataset.itemId=item.id;
      const label=document.createElement('th');label.scope='row';
      const marker=document.createElement('span');marker.className='comparison-marker';marker.style.background=colors[index%colors.length];marker.textContent=String(index+1).padStart(2,'0');
      const title=document.createElement('span');title.textContent=base.title;label.append(marker,title);
      const first=document.createElement('td'),second=document.createElement('td');
      for(const [cell,data,order] of [[first,base,index+1],[second,item,position]]) {
        const time=document.createElement('strong');time.textContent=data.minutes===null?'Por decidir':`${number(data.minutes)} min`;
        const at=document.createElement('span');at.textContent=`Posición ${order}`;cell.append(time,at);
      }
      const change=document.createElement('span');change.className='difference';
      if(base.minutes===null&&item.minutes!==null)change.textContent='Duración resuelta';
      else if(base.minutes!==null&&item.minutes===null)change.textContent='Duración reabierta';
      else if(base.minutes!==null&&item.minutes!==null&&base.minutes!==item.minutes){const delta=Math.round((item.minutes-base.minutes)*100)/100;change.textContent=`${delta>0?'+':''}${number(delta)} min`;}
      else if(index+1!==position)change.textContent='Nuevo lugar';
      else change.textContent='Sin cambio';
      second.append(change);row.classList.toggle('changed',base.minutes!==item.minutes||index+1!==position);row.append(label,first,second);body.append(row);
    }
    $('correspondence-body').replaceChildren(body);
  }
  function renderTotals() {
    const scale=Math.max(summarize(state.reference).known,summarize(state.draft).known);
    for(const [name,items] of [['reference',state.reference],['draft',state.draft]]) {
      const s=summarize(items);$(`${name}-total`).textContent=`${number(s.known)} min${s.unresolved.length?' + ?':''}`;
      $(`${name}-expression`).textContent=s.unresolved.length?`Por decidir: ${s.unresolved.map(x=>x.title).join(' · ')}`:'Duración completa en este modelo.';
      renderRibbon(`${name}-ribbon`,items,scale);
    }
    const s=summarize(state.draft);
    $('ribbon-note').textContent=`${formula(state.draft)}. Las dos bandas comparten escala: ${number(scale)} min de duración conocida. Omiten los intervalos pendientes; no representan una cronología completa.`;
    renderCorrespondence();
    if(document.activeElement!==$('available-minutes'))$('available-minutes').value=String(state.availableMinutes);
    const fit=$('fit-status');fit.classList.toggle('over',s.known>state.availableMinutes);
    if(s.known>state.availableMinutes)fit.textContent=`Lo conocido ya supera el tiempo disponible en ${number(s.known-state.availableMinutes)} min${s.unresolved.length?'; quedan duraciones por resolver.':'.'}`;
    else if(s.unresolved.length)fit.textContent=`Quedan ${number(state.availableMinutes-s.known)} min respecto de lo conocido. Falta resolver ${s.unresolved.length===1?'una duración':'duraciones'} para afirmar que el recorrido cabe.`;
    else fit.textContent=`El modelo completo ocupa ${number(s.known)} de ${state.availableMinutes} min; ${number(state.availableMinutes-s.known)} min de margen.`;
  }
  function makeRow(item) {
    const li=document.createElement('li');li.className='scene-row';li.dataset.itemId=item.id;
    const order=document.createElement('span');order.className='scene-order';order.setAttribute('aria-hidden','true');
    const selectButton=document.createElement('button');selectButton.className='scene-select';selectButton.type='button';selectButton.id=`select-${item.id}`;
    const title=document.createElement('strong'),meta=document.createElement('span');selectButton.append(title,meta);
    selectButton.addEventListener('click',()=>select(item.id,true));
    const duration=document.createElement('span');duration.className='scene-duration';
    const moves=document.createElement('div');moves.className='move-buttons';
    const up=document.createElement('button'),down=document.createElement('button');up.textContent='↑';down.textContent='↓';
    up.type=down.type='button';up.id=`up-${item.id}`;down.id=`down-${item.id}`;
    up.addEventListener('click',()=>move(item.id,-1));down.addEventListener('click',()=>move(item.id,1));moves.append(up,down);
    li.append(order,selectButton,duration,moves);
    return {li,order,selectButton,title,meta,duration,up,down};
  }
  function renderList() {
    const activeId=document.activeElement?.id;
    for(const [index,item] of state.draft.entries()) {
      let n=rowNodes.get(item.id);if(!n){n=makeRow(item);rowNodes.set(item.id,n);}
      n.order.textContent=String(index+1).padStart(2,'0');n.title.textContent=item.title;
      const stable=state.reference.findIndex(x=>x.id===item.id)+1;
      n.meta.textContent=`Fragmento ${String(stable).padStart(2,'0')} · ${item.kind}${state.forms[item.id]?' · ficha sin aplicar':''}`;
      n.duration.textContent=item.minutes===null?'Por decidir':`${number(item.minutes)} min`;n.duration.classList.toggle('pending',item.minutes===null);
      n.li.classList.toggle('selected',item.id===state.selectedId);n.selectButton.setAttribute('aria-pressed',String(item.id===state.selectedId));
      n.up.setAttribute('aria-label',`Subir ${item.title}`);n.down.setAttribute('aria-label',`Bajar ${item.title}`);n.up.disabled=index===0;n.down.disabled=index===state.draft.length-1;
      $('scene-list').append(n.li);
    }
    for(const [id,n] of rowNodes)if(!state.draft.some(x=>x.id===id)){n.li.remove();rowNodes.delete(id);}
    if(activeId&&$(activeId)&&!$(activeId).disabled)$(activeId).focus({preventScroll:true});
  }
  function move(id,delta) {
    const i=state.draft.findIndex(x=>x.id===id),j=i+delta;if(j<0||j>=state.draft.length)return;
    const title=state.draft[i].title;
    transact(`${title}: posición ${j+1} del ensayo.`,()=>{const [item]=state.draft.splice(i,1);state.draft.splice(j,0,item);});
    const button=$(`${delta<0?'up':'down'}-${id}`);(button.disabled?$(`select-${id}`):button).focus({preventScroll:true});
  }
  function renderEditor() {
    const item=state.draft.find(x=>x.id===state.selectedId),base=state.reference.find(x=>x.id===state.selectedId),form=editorData(item);
    $('selected-number').textContent=String(state.reference.findIndex(x=>x.id===item.id)+1).padStart(2,'0');
    $('selected-kind').textContent=item.kind;$('inspector-title').textContent=item.title;$('selected-description').textContent=item.description;
    $('reference-detail').textContent=`En la referencia: ${base.minutes===null?'duración por decidir':`${number(base.minutes)} min`} · posición ${state.reference.findIndex(x=>x.id===item.id)+1}.`;
    if($('duration-input').value!==form.minutesText)$('duration-input').value=form.minutesText;
    $('duration-pending').checked=form.pending;$('duration-input').disabled=form.pending;
    if($('note-input').value!==form.note)$('note-input').value=form.note;
    renderEditingState();
  }
  function renderEditingState() {
    const pending=Object.keys(state.forms).length,own=Boolean(state.forms[state.selectedId]);
    $('editor-state').textContent=own?'Ficha en edición · aún no aplicada al ensayo.':'Esta ficha corresponde al ensayo actual.';
    $('discard-button').disabled=!own;$('apply-button').disabled=!own;
    $('undo-button').disabled=!state.past.length||Boolean(pending);$('redo-button').disabled=!state.future.length||Boolean(pending);
    $('reset-button').disabled=Boolean(pending)||JSON.stringify(state.draft)===JSON.stringify(state.reference);
    $('history-help').textContent=pending?`${pending} ${pending===1?'ficha tiene':'fichas tienen'} cambios sin aplicar. Aplícalos o descártalos antes de usar el historial.`:state.past.length?`Último cambio: ${state.past.at(-1).label}`:'Cada cambio aplicado y cada movimiento forman una unidad de deshacer.';
    $('history-help').textContent+=` Historial disponible: ${state.past.length} para deshacer y ${state.future.length} para rehacer; hasta 30 por dirección, limitado también por tamaño.`;
    if(state.historyPruned)$('history-help').textContent+=` Se han retirado ${state.historyPruned} puntos de historial; la referencia, el ensayo y las fichas pendientes se conservan completos.`;
  }
  function render() { $('project-title').textContent=state.projectTitle;renderTotals();renderList();renderEditor();refreshBackupButton(); }
  function writeForm() {
    const item=state.draft.find(x=>x.id===state.selectedId);
    const form={minutesText:$('duration-input').value,pending:$('duration-pending').checked,note:$('note-input').value};
    const base={minutesText:item.minutes===null?'':String(item.minutes),pending:item.minutes===null,note:item.note};
    if(JSON.stringify(form)===JSON.stringify(base))delete state.forms[item.id];else state.forms[item.id]=form;
    $('duration-input').disabled=form.pending;$('duration-error').hidden=true;$('duration-input').removeAttribute('aria-invalid');
    persist();renderEditingState();
    const n=rowNodes.get(item.id);if(n)n.meta.textContent=`Fragmento ${String(state.reference.findIndex(x=>x.id===item.id)+1).padStart(2,'0')} · ${item.kind}${state.forms[item.id]?' · ficha sin aplicar':''}`;
  }
  function apply(event) {
    event.preventDefault();const form=state.forms[state.selectedId];if(!form)return;
    let minutes=null;
    if(!form.pending) {
      const normalized=form.minutesText.trim().replace(',','.');
      if(!/^(?:\d+(?:\.\d{1,2})?|\.\d{1,2})$/.test(normalized)||Number(normalized)>240) {
        $('duration-error').textContent='Escribe una duración de 0 a 240 con hasta dos decimales, o marca «Todavía está por decidir».';
        $('duration-error').hidden=false;$('duration-input').setAttribute('aria-invalid','true');$('duration-input').focus();return;
      }
      minutes=Number(normalized);
    }
    const id=state.selectedId,item=state.draft.find(x=>x.id===id);
    transact(`Ficha de «${item.title}» aplicada al ensayo.`,()=>{item.minutes=minutes;item.note=form.note;delete state.forms[id];});
    $('duration-input').removeAttribute('aria-invalid');$('duration-error').hidden=true;
  }
  function undo(redo=false) {
    if(Object.keys(state.forms).length)return;
    const source=redo?state.future:state.past,target=redo?state.past:state.future;if(!source.length)return;
    const point=source.pop();target.push(snapshot(point.label));limitHistoryCount(state,target);state.draft=clone(point.draft);state.availableMinutes=point.availableMinutes;state.revision++;persist();render();announce(`${redo?'Rehecho':'Deshecho'}: ${point.label}`);
  }
  function download(raw,name) {
    const blob=new Blob([raw],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);
  }
  function offerCandidate(raw,source) {
    const prepared=readPortable(raw);candidate={state:prepared.state,source,raw};
    $('import-title').textContent=source==='previous'?'Recuperar la mesa anterior':'Abrir otra mesa';
    $('import-description').textContent=`«${candidate.state.projectTitle}»: ${candidate.state.draft.length} fragmentos; ${formula(candidate.state.draft)}. ${Object.keys(candidate.state.forms).length} fichas con cambios todavía sin aplicar.`;
    if(prepared.removed)$('import-description').textContent+=` Se conservará toda la escritura y se retirarán ${prepared.removed} puntos lejanos del historial para limitar su tamaño. El archivo original no cambia.`;
    $('import-error').hidden=true;importDialog.showModal();$('cancel-import').focus();
  }
  function installCandidate() {
    if(!candidate)return;
    try {
      const current=localStorage.getItem(KEY);
      if(candidate.source==='storage') {if(current!==candidate.raw)throw Error('La copia del navegador volvió a cambiar. Cierra y examínala de nuevo antes de elegir.');}
      else if(blocked||current!==lastRaw)throw Error('El guardado está detenido o cambió en otra pestaña. Conserva tu archivo actual y resuelve primero la copia del navegador.');
      const backup=portable(state).raw,prepared=portable(candidate.state),incoming=prepared.raw;
      localStorage.setItem(BACKUP,backup);if(localStorage.getItem(BACKUP)!==backup)throw Error('La copia de recuperación no pudo verificarse.');
      localStorage.setItem(KEY,incoming);if(localStorage.getItem(KEY)!==incoming)throw Error('El archivo no pudo guardarse. La mesa actual sigue en pantalla.');
      state=prepared.state;lastRaw=incoming;dirtyMemory=false;blocked=false;candidate=null;importDialog.close();$('storage-warning').hidden=true;$('storage-dot').classList.remove('warning');
      $('save-status').textContent='Mesa abierta y guardada en este navegador';render();announce('Mesa abierta. La anterior está disponible en «Recuperar mesa anterior».');$('import-button').focus();
    } catch(error) {$('import-error').textContent=error.message;$('import-error').hidden=false;}
  }
  $('editor-form').addEventListener('submit',apply);
  $('duration-input').addEventListener('input',writeForm);$('note-input').addEventListener('input',writeForm);$('duration-pending').addEventListener('change',writeForm);
  $('discard-button').addEventListener('click',()=>{delete state.forms[state.selectedId];persist();render();$('duration-error').hidden=true;announce('Edición de ficha descartada. El ensayo conserva su último valor aplicado.');});
  $('undo-button').addEventListener('click',()=>undo());$('redo-button').addEventListener('click',()=>undo(true));
  $('reset-button').addEventListener('click',()=>{if(!Object.keys(state.forms).length)transact('Ensayo devuelto a la referencia; puedes deshacer este cambio.',()=>{state.draft=clone(state.reference);});});
  $('available-minutes').addEventListener('change',()=>{
    const value=Number($('available-minutes').value);
    if(!$('available-minutes').value.trim()||!Number.isInteger(value)||value<1||value>600){$('available-minutes').value=String(state.availableMinutes);announce('El tiempo disponible necesita un número entero entre 1 y 600 minutos.');return;}
    if(value!==state.availableMinutes)transact(`Tiempo disponible: ${value} minutos.`,()=>{state.availableMinutes=value;});
  });
  $('export-button').addEventListener('click',()=>{try{const prepared=portable(state);download(prepared.raw,`mesa-de-montaje-revision-${state.revision}.json`);announce(`Se ha solicitado la descarga de la mesa, con toda su escritura y las fichas pendientes.${prepared.removed?` La copia retira ${prepared.removed} puntos lejanos de historial para limitar su tamaño.`:' Incluye el historial disponible.'} Comprueba el archivo en tus descargas.`);}catch(error){announce(`No se solicitó la descarga: ${error.message} El trabajo sigue en esta sesión.`);}});
  $('import-button').addEventListener('click',()=>$('import-file').click());
  $('import-file').addEventListener('change',async()=>{
    const file=$('import-file').files?.[0];$('import-file').value='';if(!file)return;
    try {if(file.size>MAX_ARCHIVE_BYTES)throw Error(`El archivo supera ${number(MAX_ARCHIVE_BYTES)} bytes UTF-8.`);offerCandidate(await file.text(),'file');}
    catch(error){announce(`El archivo no se abrió: ${error.message} Tu mesa sigue intacta.`);}
  });
  $('confirm-import').addEventListener('click',installCandidate);$('cancel-import').addEventListener('click',()=>{candidate=null;importDialog.close();$('import-button').focus();});
  importDialog.addEventListener('close',()=>{candidate=null;});
  $('restore-previous').addEventListener('click',()=>{try{const raw=localStorage.getItem(BACKUP);if(!raw)throw Error('No hay copia anterior.');offerCandidate(raw,'previous');}catch(error){announce(`La copia anterior no se abrió: ${error.message}`);}});
  $('download-original').addEventListener('click',()=>{if(typeof blockedRaw==='string'){download(blockedRaw,'mesa-copia-conservada-sin-modificar.json');announce('Se ha solicitado la descarga exacta de la copia conservada, sin convertir su formato.');}});
  $('reload-storage').addEventListener('click',()=>{try{const raw=localStorage.getItem(KEY);if(raw===null)throw Error('La copia ya no existe.');offerCandidate(raw,'storage');}catch(error){announce(`La copia permanece conservada: ${error.message}`);}});
  $('retained-copy').addEventListener('click',()=>{try{const raw=localStorage.getItem(RAW_BACKUP);if(raw!==null){download(raw,'mesa-copia-conservada-sin-modificar.json');announce('Se ha solicitado la descarga exacta de los datos conservados antes del reemplazo.');}}catch{announce('No se pudo acceder a la copia conservada.');}});
  $('replace-storage').addEventListener('click',()=>{$('replace-error').hidden=true;replaceDialog.showModal();$('cancel-replace').focus();});
  $('cancel-replace').addEventListener('click',()=>replaceDialog.close());
  $('confirm-replace').addEventListener('click',()=>{
    try {const current=localStorage.getItem(KEY);if(current!==null){localStorage.setItem(RAW_BACKUP,current);if(localStorage.getItem(RAW_BACKUP)!==current)throw Error('No se pudo conservar la copia original.');}lastRaw=current;blocked=false;if(!persist())throw Error('No se pudo guardar; la copia anterior permanece conservada.');$('storage-warning').hidden=true;replaceDialog.close();refreshBackupButton();announce('La mesa se guardó; puedes descargar los datos anteriores con «Descargar copia conservada».');}
    catch(error){blocked=true;$('replace-error').textContent=error.message;$('replace-error').hidden=false;}
  });
  window.addEventListener('storage',event=>{if(event.key===KEY&&event.newValue!==lastRaw)showStorageWarning('La copia principal cambió en otra pestaña. Conservamos esta sesión y detenemos el guardado para evitar reemplazar trabajo ajeno.',event.newValue);});
  window.addEventListener('beforeunload',event=>{if(dirtyMemory){event.preventDefault();event.returnValue='';}});
  readInitial();render();
})();

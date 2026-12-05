/* Claros: relatos ficticios y un ensayo local. No hay un servicio remoto. */
'use strict';
const KEY = 'valiris.claros.essay.v1'; // Conserva y migra los ensayos de la primera realización.
const tools = { t04: 'T-04 · Taladro', s02: 'S-02 · Sargento', unknown: 'Aguja sin identificar' };
const stories = {
  bench: {
    title: 'El banco que volvió al patio', shortTitle: 'El banco', tools: ['t04', 's02'],
    versions: {
      1: { material: 'Madera recuperada', kicker: 'MADERA RECUPERADA · UNA TARDE', fragment: 'Las piezas estaban bien. Lo que había que volver a unir era el conjunto.', text: 'Las piezas estaban bien. Lo que había que volver a unir era el conjunto. Usamos el taladro T-04 y un sargento. El relato no describe cómo se sujetaron las piezas.' },
      2: { material: 'Pino recuperado', kicker: 'PINO RECUPERADO · RELATO CORREGIDO', fragment: 'Las piezas eran de pino recuperado. El taladro se utilizó después de presentar el conjunto.', text: 'Las piezas eran de pino recuperado. El taladro T-04 se utilizó después de presentar el conjunto. Corregimos el material; el relato sigue sin describir la sujeción.' }
    },
    purpose: 'Reunir piezas que aún podían servir.', holding: 'El relato no describe cómo se sujetaron las piezas.', unknown: 'No consta el estado actual ni la disponibilidad de las herramientas.'
  },
  garden: {
    title: 'Las jardineras de la entrada', shortTitle: 'Las jardineras', tools: ['t04', 's02'],
    versions: { 1: { material: 'Madera recuperada', kicker: 'SUJETAR ANTES DE UNIR', fragment: 'El sargento nos dejó las manos libres. Después vinieron los agujeros.', text: 'El sargento S-02 nos dejó las manos libres. Sujetamos las piezas antes de perforar con el taladro T-04. El relato no indica si el procedimiento sirve para otros materiales.' } },
    purpose: 'Construir recipientes con madera recuperada.', holding: 'Se utilizó un sargento antes de perforar.', unknown: 'El relato no indica si ese procedimiento sirve para otro material.'
  },
  curtain: {
    title: 'El telón de la fiesta', shortTitle: 'El telón', tools: ['unknown'],
    versions: { 1: { material: 'Tela', kicker: 'UNA TELA, MUCHAS MANOS', fragment: 'No recordamos de quién era la aguja. Sí cómo se sostuvo la tela.', text: 'No recordamos de quién era la aguja. Sí cómo se sostuvo la tela. La herramienta se conserva como referencia genérica: no sabemos si es la misma que aparece en otra historia.' } },
    purpose: 'Sostener y coser una tela para una fiesta.', holding: 'El relato no detalla cómo se sostuvo la tela.', unknown: 'No hay identificación suficiente para relacionar esta aguja con otra historia.'
  }
};
const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const freshState = () => ({ schema: 2, intention: '', notes: '', references: [], sourceState: 'original', sourceVersion: 1, filter: 'all' });
let state = freshState();
let writable = true, dirty = false, unreadStorage = null, saveTimer;
let sourceId = null, compareTool = 't04', undo = null, lastField = 'intention';
const dialogReturns = new WeakMap();
const knownConditions = ['original', 'changed', 'withdrawn', 'unavailable'];
function node(tag, text, className) {
  const element = document.createElement(tag);
  if (text !== undefined) element.textContent = text;
  if (className) element.className = className;
  return element;
}
function action(text, handler, className) {
  const button = node('button', text, className);
  button.type = 'button'; button.onclick = handler;
  return button;
}
function today() { return new Date().toISOString().slice(0, 10); }
function available(id) { return id !== 'bench' || ['original', 'changed'].includes(state.sourceState); }
function condition(id) { return id === 'bench' ? state.sourceState : 'original'; }
function currentSource(id) {
  const story = stories[id];
  const version = id === 'bench' ? state.sourceVersion : 1;
  return { ...story, id, version, ...story.versions[version] };
}
function conditionLabel(id) {
  return ({ original: 'Consultable · versión 1', changed: 'Corregido · versión 2', withdrawn: 'Relato retirado', unavailable: 'Sin comprobar' })[condition(id)];
}
function validReference(r) {
  return r && Object.hasOwn(stories, r.id) && Number.isInteger(r.version) && r.version > 0 &&
    typeof r.excerpt === 'string' && r.excerpt.length <= 20000 &&
    (r.consultedAt === undefined || (typeof r.consultedAt === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(r.consultedAt))) &&
    (r.reviewedVersion == null || (Number.isInteger(r.reviewedVersion) && r.reviewedVersion > 0));
}
function readState(raw) {
  const x = JSON.parse(raw);
  if (!x || ![1, 2].includes(x.schema) || typeof x.intention !== 'string' || typeof x.notes !== 'string' ||
    !Array.isArray(x.references) || x.references.length > 3 || !x.references.every(validReference) ||
    new Set(x.references.map(r => r.id)).size !== x.references.length || !knownConditions.includes(x.sourceState) ||
    (x.schema === 2 && (![1, 2].includes(x.sourceVersion) || !['all', 't04', 's02', 'unknown'].includes(x.filter)))) {
    throw new Error('Guardado no reconocido');
  }
  return { ...freshState(), ...x, schema: 2,
    sourceVersion: x.sourceState === 'changed' ? 2 : x.sourceState === 'original' ? 1 : (x.sourceVersion || 1) };
}
function download(name, text) {
  const url = URL.createObjectURL(new Blob([text], { type: 'text/plain;charset=utf-8' }));
  const anchor = node('a'); anchor.href = url; anchor.download = name;
  document.body.append(anchor); anchor.click(); anchor.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function warnStorage(message) {
  writable = false;
  $('#save-status').textContent = 'Sin guardado disponible';
  const warning = $('#storage-warning'); warning.hidden = false;
  warning.replaceChildren(node('p', message));
  if (unreadStorage !== null) warning.append(action('Descargar el guardado anterior', () => download('claros-guardado-anterior.txt', unreadStorage)));
  warning.append(action('Guardar lo que tengo como nueva copia local', () => {
    try {
      localStorage.setItem(KEY, JSON.stringify(state));
      writable = true; dirty = false; unreadStorage = null; warning.hidden = true;
      $('#save-status').textContent = 'Guardado en este navegador';
    } catch { warnStorage('El navegador sigue sin permitir guardar. Tu escritura continúa en esta página; descarga una copia antes de salir.'); }
  }));
}
try {
  unreadStorage = localStorage.getItem(KEY);
  if (unreadStorage !== null) state = readState(unreadStorage);
  unreadStorage = null;
} catch { warnStorage('No hemos podido recuperar el guardado anterior y no lo hemos sobrescrito. Puedes descargarlo antes de reemplazarlo por esta nueva copia.'); }
function purgeWithdrawn() {
  if (condition('bench') !== 'withdrawn') return false;
  let changed = false;
  for (const reference of state.references) if (reference.id === 'bench' && reference.excerpt) { reference.excerpt = ''; changed = true; }
  if (undo && undo.before && undo.before.id === 'bench') undo.before.excerpt = '';
  return changed;
}
function save() {
  clearTimeout(saveTimer);
  if (!writable) return false;
  try {
    localStorage.setItem(KEY, JSON.stringify(state)); dirty = false;
    $('#save-status').textContent = 'Guardado en este navegador'; return true;
  } catch { warnStorage('Tu escritura permanece en esta página, pero no se ha podido guardar. Descarga una copia antes de salir.'); return false; }
}
function scheduleSave() {
  dirty = true;
  if (writable) $('#save-status').textContent = 'Guardando…';
  clearTimeout(saveTimer); saveTimer = setTimeout(save, 180);
}
$('#intention').value = state.intention;
$('#notes').value = state.notes;
$('#source-state').value = state.sourceState;
if (writable && (state.intention || state.notes || state.references.length)) $('#save-status').textContent = 'Recuperado de este navegador';
for (const name of ['intention', 'notes']) {
  $('#' + name).addEventListener('focus', () => { lastField = name; });
  $('#' + name).addEventListener('input', event => { state[name] = event.target.value; scheduleSave(); });
}
window.addEventListener('pagehide', () => { if (dirty) save(); });
document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden' && dirty) save(); });
function announce(text) { $('#essay-status').textContent = text; }
function showDialog(dialog) {
  dialogReturns.set(dialog, document.activeElement);
  dialog.showModal();
}
for (const dialog of $$('dialog')) {
  dialog.addEventListener('keydown', event => {
    if (event.key !== 'Tab') return;
    const controls = [...dialog.querySelectorAll('button:not(:disabled), a[href], input, textarea, select, [tabindex="0"]')].filter(element => element.getClientRects().length);
    const first = controls[0], last = controls[controls.length - 1];
    if ((!event.shiftKey && document.activeElement === last) || (event.shiftKey && document.activeElement === first)) {
      event.preventDefault(); (event.shiftKey ? last : first).focus();
    }
  });
  dialog.addEventListener('close', () => {
    const target = dialogReturns.get(dialog);
    if (target && target.isConnected && !target.hidden) target.focus({ preventScroll: true });
  });
}
$$('[data-close]').forEach(button => { button.onclick = () => button.closest('dialog').close(); });
function returnToWriting(dialog) {
  const target = $('#' + lastField);
  dialogReturns.set(dialog, target);
  if (dialog && dialog.open) dialog.close();
  $('#ensayo').scrollIntoView({ behavior: 'instant', block: 'start' });
  target.focus({ preventScroll: true });
}
$$('[data-essay]').forEach(button => { button.onclick = () => returnToWriting(button.closest('dialog')); });
function renderLandscape() {
  for (const card of $$('[data-story-card]')) {
    const id = card.dataset.storyCard, source = currentSource(id), isAvailable = available(id);
    card.dataset.sourceCondition = condition(id);
    card.querySelector('.paper-number span').hidden = !isAvailable;
    card.querySelector('.story-kicker').textContent = isAvailable ? source.kicker : 'REFERENCIA DEL RELATO';
    card.querySelector('.story-fragment').textContent = isAvailable ? '«' + source.fragment + '»' :
      condition(id) === 'withdrawn' ? 'El relato fue retirado. Su identificación permanece; su contenido ya no se muestra.' : 'No hemos podido comprobar este relato. No sabemos si su contenido ha cambiado.';
    card.querySelector('.drawing').hidden = !isAvailable;
    let absence = card.querySelector('.clearing-absence');
    if (!absence) { absence = node('p', '', 'clearing-absence'); card.querySelector('.drawing').after(absence); }
    absence.hidden = isAvailable;
    absence.textContent = condition(id) === 'withdrawn' ? 'Queda el lugar de una historia.' : 'Una consulta pendiente.';
    let badge = card.querySelector('.story-state');
    if (!badge) { badge = node('p', '', 'story-state'); card.querySelector('.footprints').before(badge); }
    badge.textContent = condition(id) === 'changed' ? 'Relato corregido · versión 2' : !isAvailable ? conditionLabel(id) : '';
    badge.hidden = !badge.textContent;
    card.querySelector('.footprints').hidden = !isAvailable;
    for (const button of card.querySelectorAll('[data-tool]')) button.disabled = !isAvailable;
  }
  renderFilter();
}
function renderFilter() {
  const key = state.filter;
  $$('[data-filter]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === key)));
  for (const card of $$('[data-story-card]')) {
    const id = card.dataset.storyCard;
    const match = available(id) && stories[id].tools.includes(key);
    card.classList.toggle('related', key !== 'all' && match);
    card.classList.toggle('dimmed', key !== 'all' && !match);
    card.querySelectorAll('[data-tool]').forEach(button => button.setAttribute('aria-pressed', String(button.dataset.tool === key && match)));
  }
  const matches = Object.keys(stories).filter(id => available(id) && stories[id].tools.includes(key));
  const missing = Object.keys(stories).filter(id => !available(id)).length;
  if (key === 'all') $('#filter-status').textContent = missing ? 'Tres trabajos en el paisaje. El relato del banco está ' + (condition('bench') === 'withdrawn' ? 'retirado.' : 'sin comprobar.') : 'Tres trabajos, tres maneras de empezar.';
  else {
    const subject = key === 'unknown' ? 'La aguja sin identificar' : tools[key];
    $('#filter-status').textContent = subject + ' aparece en ' + matches.length + (matches.length === 1 ? ' relato consultable: ' : ' relatos consultables: ') + matches.map(id => stories[id].title).join(' y ') + '.' +
      (missing ? ' El relato del banco no se puede consultar ahora.' : key !== 'unknown' ? ' El banco no describe la sujeción; las jardineras sí.' : ' No se la equipara con otra aguja.');
  }
  $('#trace-compare').hidden = !['t04', 's02'].includes(key);
  $('#trace-compare').textContent = 'Comparar los relatos de ' + (key === 's02' ? 'S-02' : 'T-04');
}
function setFilter(key) { state.filter = key; renderFilter(); save(); }
$$('[data-filter]').forEach(button => { button.onclick = () => setFilter(button.dataset.filter); });
$$('[data-tool]').forEach(button => { button.onclick = () => setFilter(button.dataset.tool); });
function renderStory() {
  const source = currentSource(sourceId), status = condition(sourceId), content = $('#story-dialog-content');
  $('#story-dialog-title').textContent = source.title;
  content.replaceChildren();
  if (!available(sourceId)) {
    content.append(node('p', status === 'withdrawn' ? 'Este relato fue retirado. Conservamos su identificación, pero no su texto ni sus extractos históricos.' : 'No hemos podido comprobar el relato ahora. Eso no significa que se haya retirado. Tu consulta anterior, si la elegiste, sigue identificada en el ensayo.', 'source-unknown'));
  } else {
    content.append(node('p', source.text, 'story-full-text'));
    const data = node('dl', undefined, 'story-data');
    for (const [label, value] of [['Material', source.material], ['Herramientas', source.tools.map(id => tools[id]).join(' · ')], ['Procedencia', 'Relato ficticio de la muestra'], ['Versión actual', String(source.version) + ' · No informa de disponibilidad actual']]) data.append(node('dt', label), node('dd', value));
    content.append(data);
  }
  const reference = state.references.find(r => r.id === sourceId);
  const add = $('#add-reference'); add.disabled = !available(sourceId) || !!reference;
  add.textContent = reference ? 'Referencia ya en mi ensayo' : !available(sourceId) ? 'Fuente no consultable para añadir' : 'Llevar a mi ensayo';
  $('#story-status').textContent = reference ? 'Tu consulta conserva la versión ' + reference.version + '. Leer el relato no cambia esa consulta ni tus notas.' : '';
}
function openStory(id) { sourceId = id; renderStory(); showDialog($('#story-dialog')); }
$$('[data-open]').forEach(button => { button.onclick = () => openStory(button.dataset.open); });
function addReferences(ids) {
  const added = [];
  for (const id of ids) {
    if (!available(id) || state.references.some(r => r.id === id)) continue;
    const source = currentSource(id);
    state.references.push({ id, version: source.version, excerpt: source.text, consultedAt: today(), reviewedVersion: null }); added.push(id);
  }
  if (added.length) { undo = null; renderReferences(); renderUndo(); save(); }
  return added;
}
$('#add-reference').onclick = () => {
  const added = addReferences([sourceId]); renderStory();
  const text = added.length ? 'Se añadió «' + stories[sourceId].title + '» a tu ensayo. Tus palabras no han cambiado.' : 'Esta referencia ya estaba en tu ensayo.';
  $('#story-status').textContent = text; announce(text); $('#story-essay').focus();
};
function renderComparison() {
  $('#compare-title').textContent = compareTool.toUpperCase().replace(/^([A-Z])(\d)/, '$1-$2') + ', en dos trabajos.';
  const container = $('#comparison-content'); container.replaceChildren();
  const ids = ['bench', 'garden'];
  const heading = node('div', undefined, 'comparison-identities');
  for (const id of ids) {
    const item = node('div'); item.append(node('h3', stories[id].title), node('p', conditionLabel(id), 'comparison-version')); heading.append(item);
  }
  container.append(heading);
  for (const [label, property] of [['PROPÓSITO', 'purpose'], ['MATERIAL', 'material'], ['SUJECIÓN RELATADA', 'holding'], ['LO QUE NO SABEMOS', 'unknown']]) {
    const row = node('section', undefined, 'comparison-aspect'); row.append(node('h3', label));
    for (const id of ids) {
      const cell = node('div'); cell.append(node('h4', stories[id].shortTitle, 'comparison-owner'));
      const value = available(id) ? currentSource(id)[property] : condition(id) === 'withdrawn' ? 'Contenido retirado.' : 'No se ha podido comprobar.';
      cell.append(node('p', value)); row.append(cell);
    }
    container.append(row);
  }
  $('#comparison-context').textContent = !available('bench') ? 'Sólo las jardineras permiten consultar sus condiciones ahora. La ausencia del banco no borra el otro relato ni tu escritura.' : 'Una diferencia entre relatos es información útil. Lo que falta en uno no se completa con lo que cuenta el otro.';
  const pending = ids.filter(id => available(id) && !state.references.some(r => r.id === id));
  const add = $('#compare-add'); add.disabled = !pending.length;
  add.textContent = pending.length === 2 ? 'Llevar ambos relatos a mi ensayo' : pending.length === 1 ? 'Llevar «' + stories[pending[0]].shortTitle + '» a mi ensayo' : 'Los relatos consultables ya están en tu ensayo';
}
function openComparison(tool = 't04') { compareTool = tool; renderComparison(); $('#compare-status').textContent = ''; showDialog($('#compare-dialog')); }
$('#compare-open').onclick = () => openComparison();
$('#trace-compare').onclick = () => openComparison(state.filter);
$('#compare-add').onclick = () => {
  const added = addReferences(['bench', 'garden']); renderComparison();
  const text = added.length === 2 ? 'Se añadieron los dos relatos a tu ensayo.' : added.length === 1 ? 'Se añadió «' + stories[added[0]].title + '». La otra referencia no ha cambiado.' : 'No hay referencias nuevas que añadir.';
  $('#compare-status').textContent = text; announce(text); $('#compare-essay').focus();
};
function reviewLine(label, text) {
  const line = node('div', undefined, 'review-line'); line.append(node('strong', label), node('p', text)); return line;
}
function referenceSummary(reference) {
  const status = condition(reference.id), source = currentSource(reference.id);
  if (status === 'withdrawn') return 'Retirado · La fuente y su extracto histórico no están disponibles. Tu escritura permanece.';
  if (status === 'unavailable') return 'Sin comprobar · Conservas tu consulta; no conocemos el estado actual de esta fuente.';
  if (reference.version !== source.version) return reference.reviewedVersion === source.version ? 'Relación revisada frente a la versión ' + source.version + ' · Decidiste mantener tu consulta de la versión ' + reference.version + '.' : 'Ha cambiado · Consultaste otra versión. Puedes revisar la relación o dejarla pendiente.';
  if (!reference.excerpt) return 'El relato vuelve a estar consultable. Tu extracto anterior no se ha restaurado; puedes hacer una consulta nueva.';
  return 'Consulta conservada · El relato actual tiene la misma versión.';
}
function focusReference(id) {
  const target = $('[data-reference-id="' + id + '"] [data-action="review"]');
  if (target) target.focus({ preventScroll: true });
}
function mutateReference(id, kind) {
  const index = state.references.findIndex(r => r.id === id);
  if (index < 0) return;
  const reference = state.references[index], source = currentSource(id);
  undo = { id, kind, before: { ...reference }, index };
  if (kind === 'remove') state.references.splice(index, 1);
  else if (available(id) && kind === 'link') Object.assign(reference, { version: source.version, excerpt: source.text, consultedAt: today(), reviewedVersion: null });
  else if (available(id) && kind === 'keep') reference.reviewedVersion = source.version;
  else { undo = null; return; }
  purgeWithdrawn(); renderReferences(); renderUndo(); save();
  announce(kind === 'remove' ? 'Referencia quitada. Tus notas se conservan; puedes deshacer esta acción.' : kind === 'link' ? 'Referencia vinculada a la versión ' + source.version + '. Tu escritura no ha cambiado.' : 'Relación revisada. Conservas la consulta y tu escritura; no se certifica que la fuente respalde tu interpretación.');
  if (kind === 'remove') $('#undo-reference').focus({ preventScroll: true }); else focusReference(id);
}
function renderUndo() {
  const bar = $('#reference-undo'); bar.hidden = !undo;
  if (!undo) return;
  $('#undo-description').textContent = undo.kind === 'remove' ? 'Quitaste «' + stories[undo.id].shortTitle + '».' : 'Cambiaste la relación de «' + stories[undo.id].shortTitle + '».';
}
$('#undo-reference').onclick = () => {
  if (!undo) return;
  const previous = undo, restored = { ...previous.before };
  if (condition(restored.id) === 'withdrawn') restored.excerpt = '';
  if (previous.kind === 'remove') state.references.splice(Math.min(previous.index, state.references.length), 0, restored);
  else { const index = state.references.findIndex(r => r.id === previous.id); if (index !== -1) state.references[index] = restored; }
  undo = null; renderReferences(); renderUndo(); save(); focusReference(restored.id);
  announce('Relación anterior recuperada. Se respeta el estado actual de la fuente y tus notas siguen intactas.');
};
function renderReferences() {
  const container = $('#essay-references'); container.replaceChildren();
  $('#reference-count').textContent = state.references.length;
  if (!state.references.length) { container.append(node('p', 'Abre un trabajo y elige «Llevar a mi ensayo». Mirar una historia no la añade por ti.', 'empty-reference')); return; }
  for (const reference of state.references) {
    const source = currentSource(reference.id), status = condition(reference.id);
    const article = node('article', undefined, 'reference'); article.dataset.referenceId = reference.id;
    const top = node('div'); top.append(node('h4', source.title), node('p', 'Consulta: versión ' + reference.version + ' · ' + (reference.consultedAt || 'fecha no disponible'), 'reference-version'));
    const remove = action('Quitar', () => mutateReference(reference.id, 'remove')); remove.setAttribute('aria-label', 'Quitar referencia: ' + source.title);
    const summary = node('p', referenceSummary(reference), 'source-state');
    if (available(reference.id) && reference.excerpt && (reference.version === source.version || reference.reviewedVersion === source.version)) summary.classList.add('is-current');
    article.append(top, remove, summary);
    const lines = node('div', undefined, 'review-lines');
    lines.append(reviewLine('LO QUE CONSULTÉ · VERSIÓN ' + reference.version, status === 'withdrawn' ? 'Extracto retirado. Conservamos sólo la identificación de tu consulta.' : reference.excerpt || 'No podemos reconstruir el extracto consultado.'));
    if (status === 'withdrawn' || status === 'unavailable') lines.append(reviewLine('EL RELATO AHORA', status === 'withdrawn' ? 'Retirado en esta muestra. No se muestran sus condiciones.' : 'No se ha podido comprobar. Esto no acredita una retirada.'));
    else if (source.version !== reference.version || !reference.excerpt) lines.append(reviewLine('EL RELATO AHORA · VERSIÓN ' + source.version, source.text));
    article.append(lines);
    const actions = node('div', undefined, 'reference-actions');
    const review = action('Revisar relato', () => openStory(reference.id)); review.dataset.action = 'review'; actions.append(review);
    if (available(reference.id) && (source.version !== reference.version || !reference.excerpt)) {
      actions.append(action('Vincular a la versión ' + source.version, () => mutateReference(reference.id, 'link')));
      if (reference.version !== source.version && reference.reviewedVersion !== source.version) actions.append(action('Mantener mi consulta anterior', () => mutateReference(reference.id, 'keep')));
    }
    article.append(actions); container.append(article);
  }
}
$('#source-state').onchange = event => {
  state.sourceState = event.target.value;
  if (state.sourceState === 'original') state.sourceVersion = 1;
  if (state.sourceState === 'changed') state.sourceVersion = 2;
  purgeWithdrawn(); renderLandscape(); renderReferences(); renderUndo(); save();
  if ($('#story-dialog').open) renderStory();
  if ($('#compare-dialog').open) renderComparison();
  const text = 'Relato del banco: ' + conditionLabel('bench').toLowerCase() + '. Paisaje, comparación y referencias reflejan este estado. Tu escritura permanece.';
  $('#scenario-status').textContent = text; announce(text);
};
$('#download-essay').onclick = () => {
  if (dirty) save();
  const lines = ['CLAROS · MI ENSAYO', 'Copia local de una muestra con relatos ficticios', 'Exportado: ' + today(), '', 'TU ESCRITURA', 'Intención: ' + (state.intention || 'Sin intención escrita'), '', state.notes || 'Sin notas', '', 'REFERENCIAS ELEGIDAS'];
  if (!state.references.length) lines.push('No has elegido referencias.');
  for (const reference of state.references) {
    const source = currentSource(reference.id);
    lines.push('', source.title, 'Consulta: versión ' + reference.version + ' · ' + (reference.consultedAt || 'fecha no disponible'), referenceSummary(reference), 'LO QUE CONSULTÉ:', condition(reference.id) === 'withdrawn' ? 'Extracto retirado.' : reference.excerpt || 'No podemos reconstruir el extracto consultado.');
    if (available(reference.id) && (source.version !== reference.version || !reference.excerpt)) lines.push('EL RELATO AHORA · VERSIÓN ' + source.version + ':', source.text);
  }
  lines.push('', 'Estas referencias no acreditan propiedad, estado actual ni disponibilidad de herramientas. No se solicita ni reserva nada.');
  download('claros-mi-ensayo.txt', lines.join('\n'));
  announce('Copia de texto preparada con tu escritura y el estado de tus referencias.');
};
const purged = purgeWithdrawn();
renderLandscape(); renderReferences(); renderUndo();
if (purged) save();

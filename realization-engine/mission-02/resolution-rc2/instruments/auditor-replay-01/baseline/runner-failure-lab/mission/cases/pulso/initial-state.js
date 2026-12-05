/* Canonical domain and shared projection: synchronous first state, deferred controls. */
(() => {
  if (globalThis.PulsoCore) return;
const MAX_TOTAL = 1320;
const DEFAULT_DOCUMENT = Object.freeze({ w3: 840, g2: 120 });
const total = d => d.w3 + d.g2;
const same = (a, b) => a.w3 === b.w3 && a.g2 === b.g2;
const limits = (d, keep) => keep === 'w'
  ? { min: d.w3, max: d.w3 + 360 }
  : { min: 180 + d.g2, max: 960 + d.g2 };
function validDocument(d) {
  return d && Number.isInteger(d.w3) && d.w3 >= 180 && d.w3 <= 960 && Number.isInteger(d.g2) && d.g2 >= 0 && d.g2 <= 360;
}
function candidate(d, keep, requested) {
  const { min, max } = limits(d, keep);
  if (!Number.isInteger(requested)) return { ok: false, error: 'Escribe un total en unidades enteras. Los módulos pueden tener tercios y los intervalos, medias unidades.' };
  if (requested < min || requested > max) return { ok: false, error: `Conservando ${keep}, T debe estar entre ${min} y ${max} u. Cambia el total o la causa que conservas.` };
  const result = keep === 'w' ? { w3: d.w3, g2: requested - d.w3 } : { w3: requested - d.g2, g2: d.g2 };
  return validDocument(result) ? { ok: true, document: result } : { ok: false, error: 'No hay una solución dentro de los límites del instrumento.' };
}
function formatW(w3) { return `${Math.floor(w3 / 3)}${['', '⅓', '⅔'][w3 % 3]}`; }
function formatG(g2) { return Number.isInteger(g2 / 2) ? String(g2 / 2) : `${Math.floor(g2 / 2)},5`; }
function validateRecord(raw) {
  if (!raw || raw.schemaVersion !== 1 || !Number.isInteger(raw.revision) || raw.revision < 0 || !validDocument(raw.document)) return false;
  const c = raw.controls;
  return c && ['w', 'g'].includes(c.keep) && ['encuentro', 'relevo', 'orbita'].includes(c.target) && [null, true, false].includes(c.reduce);
}

function smooth(x) { return x * x * (3 - 2 * x); }
function motionPose(index, ms = 0, name = 'encuentro') {
  const t = ms / 8000;
  if (name === 'encuentro') {
    let e = t < .16 ? 0 : t < .48 ? smooth((t - .16) / .32) : t < .65 ? 1 : t < .92 ? 1 - smooth((t - .65) / .27) : 0;
    return [[-26, 0, 26][index] * (1 - e), [-25, 32, -25][index] * (1 - e), [-18, 15, 18][index] * (1 - e), 1 + .09 * e];
  }
  if (name === 'relevo') {
    const center = [.17, .50, .83][index];
    const distance = Math.min(Math.abs(t - center), 1 - Math.abs(t - center));
    const e = distance < .19 ? (1 + Math.cos(distance / .19 * Math.PI)) / 2 : 0;
    return [-14 + 28 * e, 12 - 42 * e, -12 + 32 * e, 1 + .12 * e];
  }
  const angle = 2 * Math.PI * t + index * 2 * Math.PI / 3;
  return [21 * Math.cos(angle), 30 * Math.sin(angle), 20 * Math.sin(angle), 1 + .08 * Math.sin(angle)];
}
const targetNames = { encuentro: 'Encuentro', relevo: 'Relevo', orbita: 'Órbita' };
const targetDescriptions = {
  encuentro: 'Tres voces se aproximan, comparten una pausa y regresan. El encuentro ocupa el centro del ciclo.',
  relevo: 'Un impulso pasa del primer módulo al segundo y al tercero. Cada voz sostiene a la siguiente.',
  orbita: 'Tres recorridos desfasados comparten un período. El círculo avanza mientras las otras voces se separan.'
};
globalThis.PulsoCore = Object.freeze({ MAX_TOTAL, DEFAULT_DOCUMENT, total, same, limits, candidate, formatW, formatG, validDocument, validateRecord, motionPose, targetNames });
if (typeof document === 'undefined') return;
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const KEY = 'valiris.pulso.v1';
const copy = d => ({ w3: d.w3, g2: d.g2 });
function readInitialState() {
  const state = { adopted: copy(DEFAULT_DOCUMENT), revision: 0, keep: 'w', target: 'encuentro', reducePreference: null,
    blockSave: null, storageMessage: 'Aún no hay una copia local. Al adoptar, se guardará en este navegador.', lastWritten: null };
  try {
    const raw = localStorage.getItem(KEY);
    state.lastWritten = raw;
    if (raw === null) return state;
    let parsed;
    try { parsed = JSON.parse(raw); } catch { parsed = null; }
    if (!validateRecord(parsed)) {
      state.blockSave = 'invalid';
      state.storageMessage = 'Hay una copia local incompatible o dañada. Se conserva sin modificar. Esta sesión funciona en memoria.';
      return state;
    }
    state.adopted = copy(parsed.document); state.revision = parsed.revision; state.keep = parsed.controls.keep;
    state.target = parsed.controls.target; state.reducePreference = parsed.controls.reduce;
    state.storageMessage = `Copia local recuperada · T ${total(state.adopted)} u. La reproducción comienza en pausa.`;
  } catch {
    state.blockSave = 'unavailable';
    state.storageMessage = 'No se pudo acceder al guardado local. Puedes trabajar en memoria durante esta sesión.';
  }
  return state;
}
function paintStorage({ storageMessage, blockSave }) {
  $('#storage-status').textContent = storageMessage;
  $('#storage-repair').hidden = blockSave === null;
  $('#storage-repair').textContent = blockSave === 'unavailable' ? 'Reintentar guardado' : 'Guardar esta sesión';
}
function paintGeometry(d, { request = null, result = { ok: true } } = {}) {
  const scale = $('#drawing-area').clientWidth / MAX_TOTAL;
  const t = total(d);
  const rootStyle = document.documentElement.style;
  rootStyle.setProperty('--pulso-total', `${t / MAX_TOTAL * 100}%`);
  rootStyle.setProperty('--pulso-w', `${(d.w3 / 3) / t * 100}%`);
  rootStyle.setProperty('--pulso-g', `${(d.g2 / 2) / t * 100}%`);
  $('#monitor-state').textContent = `${request === null ? 'ADOPTADO' : result.ok ? 'EN PRUEBA' : 'ADOPTADO / T NO VÁLIDO'} · T = ${t} u`;
  ['w-measure','w2-measure','w3-measure'].forEach(id => { $(`#${id}`).textContent = 'w'; });
  ['g-measure','g2-measure'].forEach(id => { $(`#${id}`).textContent = d.g2 / 2 * scale >= 12 ? 'g' : ''; });
  $('#scale-note').textContent = `Vista ajustada · 1 u = ${scale.toFixed(3).replace('.', ',')} px`;
}
function paintRelation({ adopted, keep, request, result, historyLength = 0, syncInput = true }) {
  const d = result.ok ? result.document : adopted;
  const range = limits(adopted, keep);
  const t = total(d);
  const isPending = request !== null;
  const validPending = isPending && result.ok;
  paintGeometry(d, { request, result });
  $('#dimension-label').textContent = `T = ${t} u`;
  $('#module-row').setAttribute('aria-label', `Tres módulos de ancho ${formatW(d.w3)} unidades y dos separaciones de ${formatG(d.g2)} unidades. Total ${t} unidades. ${validPending ? 'Vista provisional.' : isPending ? 'Relación adoptada. Total propuesto no válido.' : 'Relación adoptada.'}`);
  $('#canvas-state').textContent = validPending ? 'PREVISUALIZACIÓN / SIN ADOPTAR' : isPending ? 'VISTA ADOPTADA / TOTAL NO VÁLIDO' : 'VISTA ADOPTADA';
  $('#total-handle').setAttribute('aria-valuemin', range.min);
  $('#total-handle').setAttribute('aria-valuemax', range.max);
  $('#total-handle').setAttribute('aria-valuenow', t);
  $('#total-handle').setAttribute('aria-valuetext', `${t} unidades. ${isPending ? 'En prueba. ' : ''}Conserva ${keep === 'w' ? 'el ancho de módulo' : 'la separación'}.`);
  $('#total-input').min = range.min;
  $('#total-input').max = range.max;
  if (syncInput) $('#total-input').value = request === null ? total(adopted) : request;
  $('#total-input').setAttribute('aria-invalid', String(isPending && !result.ok));
  $('#total-error').hidden = result.ok;
  $('#total-error').textContent = result.ok ? '' : result.error;
  $('#total-limit').textContent = `T permitido: ${range.min}–${range.max} u. Enter adopta una prueba válida.`;
  $('#less').disabled = t <= range.min;
  $('#more').disabled = t >= range.max;
  const fixed = keep === 'w' ? `w = ${formatW(adopted.w3)} u` : `g = ${formatG(adopted.g2)} u`;
  $('#cause-explanation').textContent = `Conservas ${fixed} de la última adopción. Al cambiar T, ${keep === 'w' ? 'se abre o se cierra la separación.' : 'crecen o se estrechan los tres módulos.'}`;
  $('#w-value').innerHTML = `${formatW(d.w3)} <small>u${keep === 'w' ? ' · fijo' : ''}</small>`;
  $('#g-value').innerHTML = `${formatG(d.g2)} <small>u${keep === 'g' ? ' · fijo' : ''}</small>`;
  $('#causal-formula').textContent = keep === 'w' ? 'Causa editable: g = (T − 3w) / 2' : 'Causa editable: w = (T − 2g) / 3';
  $('#equation').textContent = `3 × ${formatW(d.w3)} + 2 × ${formatG(d.g2)} = ${t} u`;
  $$('input[name=keep]').forEach(el => { el.checked = el.value === keep; });
  $('.commit-row').dataset.pending = String(isPending);
  $('#adopt').disabled = !validPending;
  $('#cancel').disabled = !isPending;
  $('#undo').disabled = isPending || historyLength === 0;
  $('#undo').title = isPending ? 'Cancela o adopta la prueba antes de deshacer.' : historyLength ? 'Deshacer la última adopción de esta sesión.' : 'Todavía no hay una adopción que deshacer en esta sesión.';
  $('#undo-count').textContent = historyLength ? `(${historyLength})` : '';
  if (validPending) {
    $('#operation-title').textContent = `En prueba · T ${total(adopted)} → ${t} u`;
    $('#operation-detail').textContent = keep === 'w'
      ? `w queda en ${formatW(adopted.w3)} u. g pasa de ${formatG(adopted.g2)} a ${formatG(d.g2)} u. Aún no guardado.`
      : `g queda en ${formatG(adopted.g2)} u. w pasa de ${formatW(adopted.w3)} a ${formatW(d.w3)} u. Aún no guardado.`;
  } else if (isPending) {
    $('#operation-title').textContent = 'No hay candidato para ese total.';
    $('#operation-detail').textContent = 'La composición muestra la relación adoptada. Revisa el rango, cambia la causa que conservas o cancela.';
  } else {
    $('#operation-title').textContent = `Relación adoptada · T ${total(adopted)} u`;
    $('#operation-detail').textContent = 'Modifica T sobre la composición. Previsualiza, adopta y deshaz cada operación como una unidad.';
  }
}
function paintPose(poses) {
  $$('.motif').forEach(el => {
    const [x,y,r,s] = poses[Number(el.dataset.index)];
    el.setAttribute('transform', `translate(${x.toFixed(4)} ${y.toFixed(4)}) translate(120 140) rotate(${r.toFixed(4)}) scale(${s.toFixed(5)}) translate(-120 -140)`);
  });
}
function momentAt(phase, target) {
  if (target === 'relevo') return phase < 2700 ? 'Voz 01' : phase < 5400 ? 'Voz 02' : 'Voz 03';
  if (target === 'orbita') return phase < 2000 ? 'Primer cuarto' : phase < 4000 ? 'Segundo cuarto' : phase < 6000 ? 'Tercer cuarto' : 'Último cuarto';
  return phase < 1600 ? 'Preparación' : phase < 3600 ? 'Aproximación' : phase < 5200 ? 'Encuentro' : phase < 7600 ? 'Retorno' : 'Preparación';
}
function paintTime({ phase, target }) {
  $('#timeline').value = Math.round(phase);
  $('#timeline').setAttribute('aria-valuetext', `${(phase / 1000).toFixed(1).replace('.', ',')} segundos. ${momentAt(phase, target)}.`);
  $('#time-display').textContent = `${(phase / 1000).toFixed(1).replace('.', ',')} / 8,0 s`;
  $('#moment-name').textContent = momentAt(phase, target);
}
function paintMotion({ target, phase, playing, reduced, reducePreference }) {
  $$('[data-target]').forEach(el => el.setAttribute('aria-pressed', String(el.dataset.target === target)));
  $('#target-description').textContent = targetDescriptions[target];
  const captions = target === 'relevo' ? ['0 s / INICIAR','2 s / VOZ 01','4 s / VOZ 02','6 s / VOZ 03'] : target === 'orbita' ? ['0 s / ORIGEN','2 s / ¼ VUELTA','4 s / ½ VUELTA','6 s / ¾ VUELTA'] : ['0 s / PREPARAR','2 s / ACERCAR','4 s / COINCIDIR','6 s / RETORNAR'];
  $$('.time-labels span').forEach((el, i) => { el.textContent = captions[i]; });
  $('#reduce-motion').checked = reduced;
  $('#play').disabled = reduced;
  $('#play').innerHTML = `<span class="play-icon" aria-hidden="true"></span> ${reduced ? 'Por pasos' : playing ? 'Pausar' : 'Reproducir'}`;
  $('#play').dataset.playing = String(playing);
  $('#play').setAttribute('aria-label', reduced ? 'Por pasos. Reproducción continua desactivada. Usa los pasos o la línea de tiempo.' : playing ? 'Pausar composición' : 'Reproducir composición');
  $('#motion-status').textContent = reduced
    ? `Modo por pasos${reducePreference === null ? ' · preferencia del sistema' : ''}. Usa ←, → o la posición exacta; no hay movimiento automático.`
    : playing ? `${targetNames[target]} en reproducción. Puedes cambiar el objetivo o pausar.` : 'En pausa. Puedes explorar cualquier instante.';
  paintTime({ phase, target });
}
// Only the initial projection is critical. Interaction and the animation loop load separately.
let initialState = null;
let storageChangedBeforeClaim = false;
const earlyStorageChange = event => {
  if (event.key === KEY || event.key === null) storageChangedBeforeClaim = true;
};
window.addEventListener('storage', earlyStorageChange);
function paintInitial() {
  if (initialState) return;
  initialState = readInitialState();
  const state = initialState;
  const reduced = state.reducePreference === null ? matchMedia('(prefers-reduced-motion: reduce)').matches : state.reducePreference;
  paintRelation({ ...state, request: null, result: { ok: true, document: state.adopted, pending: false } });
  paintMotion({ ...state, phase: 0, playing: false, reduced });
  paintPose([0,1,2].map(i => motionPose(i, 0, state.target)));
  paintStorage(state);
  // The result is readable while the control module is pending; unavailable controls are honest.
  $('#instrumento').setAttribute('aria-busy', 'true');
  $$('#instrumento button, #instrumento input').forEach(el => {
    if (!el.disabled) { el.dataset.bootPending = ''; el.disabled = true; }
  });
  $('#total-handle').tabIndex = -1;
  $('#total-handle').setAttribute('aria-disabled', 'true');
  document.documentElement.dataset.initialState = 'painted';
}
function takeInitialState() {
  if (!initialState) paintInitial();
  window.removeEventListener('storage', earlyStorageChange);
  const state = { ...initialState, adopted: copy(initialState.adopted) };
  if (storageChangedBeforeClaim) {
    state.blockSave = 'external';
    state.storageMessage = 'Otra pestaña cambió o borró la copia local. Tu trabajo sigue en memoria. Recarga para abrir esa copia o guarda esta sesión para reemplazarla.';
  }
  return state;
}
function activateControls() {
  $$('[data-boot-pending]').forEach(el => { el.disabled = false; delete el.dataset.bootPending; });
  $('#total-handle').tabIndex = 0;
  $('#total-handle').removeAttribute('aria-disabled');
  $('#instrumento').setAttribute('aria-busy', 'false');
  document.documentElement.dataset.controlsReady = 'true';
}
globalThis.PulsoInitial = Object.freeze({ paint: paintInitial, take: takeInitialState, activate: activateControls,
  paintRelation, paintGeometry, paintPose, paintMotion, paintTime, paintStorage, momentAt });
})();

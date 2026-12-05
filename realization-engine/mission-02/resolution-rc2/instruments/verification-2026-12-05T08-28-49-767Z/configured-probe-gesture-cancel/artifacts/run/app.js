/* PULSO reconstruction-01. Newly authored interaction and temporal engine. */
const { MAX_TOTAL, total, same, limits, candidate, formatW, formatG, motionPose } = globalThis.PulsoCore;
const projection = globalThis.PulsoInitial;
const initial = projection.take();
const $ = selector => document.querySelector(selector);
const $$ = selector => [...document.querySelectorAll(selector)];
const copy = d => ({ w3: d.w3, g2: d.g2 });
const clone = value => JSON.parse(JSON.stringify(value));
const KEY = 'valiris.pulso.v1';

let adopted = copy(initial.adopted);
let revision = initial.revision;
let keep = initial.keep;
let target = initial.target;
let reducePreference = initial.reducePreference;
let storageMessage = initial.storageMessage;
let blockSave = initial.blockSave;
let lastWritten = initial.lastWritten;
let request = null;
let history = [];
let gesture = null;
let announcement = 0;
const mediaReduce = matchMedia('(prefers-reduced-motion: reduce)');
const reduced = () => reducePreference === null ? mediaReduce.matches : reducePreference;

function announce(message) {
  const token = ++announcement;
  $('#announcer').textContent = '';
  requestAnimationFrame(() => { if (token === announcement) $('#announcer').textContent = message; });
}
function computation() {
  if (request === null) return { ok: true, document: adopted, pending: false };
  const number = request.trim() === '' ? NaN : Number(request);
  return { ...candidate(adopted, keep, number), pending: true };
}
function render(syncInput = true) {
  projection.paintRelation({ adopted, keep, request, result: computation(), historyLength: history.length, syncInput });
}
function renderStorage() { projection.paintStorage({ storageMessage, blockSave }); }
function blockedMessage() {
  const reason = blockSave === 'invalid'
    ? 'La copia local incompatible se conserva sin modificar.'
    : 'Otra pestaña cambió o borró la copia local. Recarga para abrirla o guarda esta sesión para reemplazarla.';
  storageMessage = `T ${total(adopted)} u está adoptado en memoria. ${reason}`;
  renderStorage();
}
function saveLocal(force = false) {
  if (!force && (blockSave === 'invalid' || blockSave === 'external')) { blockedMessage(); return false; }
  try {
    // Detect a change even when its storage event has not yet been delivered.
    const currentRaw = localStorage.getItem(KEY);
    if (!force && currentRaw !== lastWritten) {
      blockSave = 'external'; blockedMessage(); return false;
    }
    const record = { schemaVersion: 1, revision, document: copy(adopted), controls: { keep, target, reduce: reducePreference }, savedAt: new Date().toISOString() };
    const raw = JSON.stringify(record);
    localStorage.setItem(KEY, raw);
    lastWritten = raw;
    blockSave = null;
    storageMessage = `Adoptado guardado en este navegador · T ${total(adopted)} u. Las pruebas pendientes no se guardan.`;
    renderStorage();
    return true;
  } catch {
    blockSave = 'unavailable';
    storageMessage = `T ${total(adopted)} u está adoptado en memoria. No se pudo guardar en este navegador; se perdería al recargar.`;
    renderStorage();
    return false;
  }
}
window.addEventListener('storage', event => {
  if (event.key !== KEY && event.key !== null) return;
  if (event.key !== null && event.newValue === lastWritten) return;
  blockSave = 'external'; blockedMessage(); announce(storageMessage);
});
$('#storage-repair').addEventListener('click', () => {
  const saved = saveLocal(true);
  announce(saved ? 'La relación adoptada quedó guardada en este navegador.' : storageMessage);
  if (saved) $('#storage-status').focus({ preventScroll: true });
});

function setRequest(raw, syncInput = true) {
  request = String(raw);
  const result = computation();
  if (result.ok && same(result.document, adopted)) request = null;
  render(syncInput);
}
function clearGesture(restore) {
  if (!gesture) return;
  const old = gesture;
  gesture = null;
  const handle = $('#total-handle');
  if (handle.hasPointerCapture(old.id)) handle.releasePointerCapture(old.id);
  if (restore) { request = old.previous; render(); }
}
function cancelPreview() {
  clearGesture(false);
  request = null;
  render();
  $('#total-input').focus({ preventScroll: true });
  announce(`Prueba cancelada. Sigue adoptado T ${total(adopted)} unidades.`);
}
function adoptPreview() {
  const result = computation();
  if (request === null) return;
  if (!result.ok) { announce(result.error); $('#total-input').focus(); return; }
  clearGesture(false);
  history.push(copy(adopted));
  if (history.length > 30) history.shift();
  adopted = copy(result.document);
  revision += 1;
  request = null;
  const saved = saveLocal();
  render();
  $('#total-input').focus({ preventScroll: true });
  announce(`Adoptado T ${total(adopted)} unidades. w ${formatW(adopted.w3)}, g ${formatG(adopted.g2)}. ${saved ? 'Guardado en este navegador.' : 'Conservado en memoria.'} Puedes deshacer.`);
}
function undo() {
  if (request !== null || !history.length) return;
  clearGesture(false);
  adopted = history.pop();
  revision += 1;
  saveLocal();
  render();
  if ($('#undo').disabled) $('#total-input').focus({ preventScroll: true });
  announce(`Última adopción deshecha. T ${total(adopted)} unidades.`);
}
function currentTotal() { const result = computation(); return total(result.ok ? result.document : adopted); }
function constrained(value) { const range = limits(adopted, keep); return Math.max(range.min, Math.min(range.max, Math.round(value))); }
function increment(amount) { clearGesture(false); setRequest(constrained(currentTotal() + amount)); }
$('#total-input').addEventListener('input', event => { clearGesture(false); setRequest(event.target.value, false); });
$('#total-input').addEventListener('keydown', event => {
  if (event.key === 'Enter' && !event.isComposing) { event.preventDefault(); adoptPreview(); }
});
$('#less').addEventListener('click', () => increment(-12));
$('#more').addEventListener('click', () => increment(12));
$('#adopt').addEventListener('click', adoptPreview);
$('#cancel').addEventListener('click', cancelPreview);
$('#undo').addEventListener('click', undo);
$$('input[name=keep]').forEach(input => input.addEventListener('change', () => {
  clearGesture(false);
  keep = input.value;
  render();
  saveLocal();
  announce(`Se conserva ${keep === 'w' ? 'el ancho del módulo' : 'la separación'} de la relación adoptada. ${computation().ok ? '' : 'El total propuesto no es válido con esta causa.'}`);
}));
document.addEventListener('keydown', event => {
  if (event.isComposing) return;
  if (event.key === 'Escape' && (request !== null || gesture)) { event.preventDefault(); cancelPreview(); }
  const editing = event.target instanceof Element && (event.target.matches('input,textarea') || event.target.isContentEditable);
  if ((event.ctrlKey || event.metaKey) && !event.shiftKey && event.key.toLowerCase() === 'z' && !editing) { event.preventDefault(); undo(); }
});

const handle = $('#total-handle');
handle.addEventListener('keydown', event => {
  let value;
  const step = event.shiftKey ? 12 : 1;
  if (event.key === 'ArrowRight' || event.key === 'ArrowUp') value = currentTotal() + step;
  if (event.key === 'ArrowLeft' || event.key === 'ArrowDown') value = currentTotal() - step;
  if (event.key === 'PageUp') value = currentTotal() + 60;
  if (event.key === 'PageDown') value = currentTotal() - 60;
  if (event.key === 'Home') value = limits(adopted, keep).min;
  if (event.key === 'End') value = limits(adopted, keep).max;
  if (value !== undefined) { event.preventDefault(); clearGesture(false); setRequest(constrained(value)); }
  if (event.key === 'Enter') { event.preventDefault(); adoptPreview(); }
});
// A release after a cancelled handle drag must not become a fresh ruler command.
let rulerPress = null;
$('#total-track').addEventListener('pointerdown', event => {
  rulerPress = !gesture && !event.target.closest('#total-handle') && event.isPrimary && event.button === 0 ? event.pointerId : null;
}, true);
$('#total-track').addEventListener('pointercancel', event => { if (event.pointerId === rulerPress) rulerPress = null; });
$('#total-track').addEventListener('click', event => {
  const beganOnRuler = rulerPress !== null && (typeof event.pointerId === 'number' ? event.pointerId === rulerPress : event.detail > 0);
  rulerPress = null;
  if (!beganOnRuler || event.target.closest('#total-handle') || gesture) return;
  const box = $('#drawing-area').getBoundingClientRect();
  if (box.width <= 0) return;
  setRequest(constrained((event.clientX - box.left) / box.width * MAX_TOTAL));
  handle.focus({ preventScroll: true });
});
handle.addEventListener('pointerdown', event => {
  // isPrimary is per pointer type, so ownership also needs its own guard.
  if (gesture || !event.isPrimary || event.button !== 0) return;
  gesture = { id: event.pointerId, startX: event.clientX, startTotal: currentTotal(), previous: request };
  try { handle.setPointerCapture(event.pointerId); } catch { gesture = null; return; }
  event.preventDefault();
  handle.focus({ preventScroll: true });
});
handle.addEventListener('pointermove', event => {
  if (!gesture || event.pointerId !== gesture.id) return;
  const width = $('#drawing-area').getBoundingClientRect().width;
  if (width > 0) setRequest(constrained(gesture.startTotal + (event.clientX - gesture.startX) / width * MAX_TOTAL));
});
handle.addEventListener('pointerup', event => {
  if (!gesture || event.pointerId !== gesture.id) return;
  clearGesture(false);
  if (request !== null) announce('Prueba preparada. Puedes adoptar o cancelar.');
});
for (const name of ['pointercancel', 'lostpointercapture']) handle.addEventListener(name, event => {
  if (!gesture || event.pointerId !== gesture.id) return;
  clearGesture(true);
  announce('Gesto cancelado. Se ha recuperado la prueba anterior.');
});

let phase = 0;
let playing = false;
let frame = 0;
let lastFrame = 0;
let poses = [0, 1, 2].map(index => motionPose(index, phase, target));
let velocities = poses.map(() => [0, 0, 0, 0]);
const motionSamples = [];
function renderMotion() { projection.paintMotion({ target, phase, playing, reduced: reduced(), reducePreference }); }
function draw() { projection.paintPose(poses); }
function snapPose() { poses = [0, 1, 2].map(index => motionPose(index, phase, target)); velocities = poses.map(() => [0, 0, 0, 0]); draw(); }
function pause() {
  playing = false;
  cancelAnimationFrame(frame);
  frame = 0;
  renderMotion();
}
function tick(now) {
  if (!playing) return;
  const elapsed = Math.max(0, (now - lastFrame) / 1000);
  lastFrame = now;
  phase = (phase + elapsed * 1000) % 8000;
  // The score uses elapsed time; physics caps catch-up after an unusually long frame.
  const dt = Math.min(elapsed, .064);
  const steps = Math.max(1, Math.ceil(dt / (1 / 120)));
  const h = dt / steps;
  for (let step = 0; step < steps; step++) {
    const samplePhase = (phase - (steps - step - 1) * h * 1000 + 8000) % 8000;
    for (let i = 0; i < 3; i++) {
      const desired = motionPose(i, samplePhase, target);
      for (let j = 0; j < 4; j++) {
        velocities[i][j] += (-95 * (poses[i][j] - desired[j]) - 18 * velocities[i][j]) * h;
        poses[i][j] += velocities[i][j] * h;
      }
    }
  }
  draw();
  projection.paintTime({ phase, target });
  motionSamples.push({ time: now, phase, target, poses: clone(poses), velocities: clone(velocities) });
  if (motionSamples.length > 600) motionSamples.shift();
  frame = requestAnimationFrame(tick);
}
function play() {
  if (reduced() || playing || document.hidden) return;
  playing = true;
  lastFrame = performance.now();
  renderMotion();
  frame = requestAnimationFrame(tick);
}
function seek(ms) {
  pause();
  phase = Math.max(0, Math.min(8000, ms));
  snapPose();
  renderMotion();
}
$('#play').addEventListener('click', () => playing ? pause() : play());
$('#timeline').addEventListener('input', event => seek(Number(event.target.value)));
$('#previous').addEventListener('click', () => seek(phase <= 0 ? 6000 : Math.max(0, (Math.ceil(phase / 2000) - 1) * 2000)));
$('#next').addEventListener('click', () => seek(((Math.floor(phase / 2000) + 1) * 2000) % 8000));
$$('[data-target]').forEach(button => button.addEventListener('click', () => {
  target = button.dataset.target;
  // Retargeting while playing does not reset current positions or velocities.
  if (!playing) snapPose();
  renderMotion();
  saveLocal();
  announce(`${button.textContent.trim().replace(/\s+/g, ' ')}. ${playing ? 'Nuevo objetivo en reproducción.' : 'Objetivo presentado en pausa.'}`);
}));
$('#reduce-motion').addEventListener('change', event => {
  reducePreference = event.target.checked;
  if (reduced()) pause();
  renderMotion();
  saveLocal();
  announce(reduced() ? 'Movimiento reducido. Puedes usar pasos, objetivos y la posición exacta.' : 'Reproducción continua disponible; permanece en pausa.');
});
mediaReduce.addEventListener('change', () => {
  if (reducePreference !== null) return;
  if (reduced()) pause();
  renderMotion();
});
document.addEventListener('visibilitychange', () => { if (document.hidden) { pause(); clearGesture(true); } });
window.addEventListener('pagehide', () => { pause(); clearGesture(true); });
let resizeFrame = 0;
let lastDrawingWidth = $('#drawing-area').getBoundingClientRect().width;
const resizeObserver = new ResizeObserver(() => {
  cancelAnimationFrame(resizeFrame);
  resizeFrame = requestAnimationFrame(() => {
    const width = $('#drawing-area').getBoundingClientRect().width;
    if (gesture && width !== lastDrawingWidth) clearGesture(true);
    lastDrawingWidth = width;
    const result = computation();
    projection.paintGeometry(result.ok ? result.document : adopted, { request, result });
  });
});
resizeObserver.observe($('#drawing-area'));

projection.activate();
render();
draw();
renderMotion();
renderStorage();
Object.defineProperty(window, 'PULSO', { value: Object.freeze({
  revision: 'reconstruction-01',
  snapshot: () => clone({ adopted, preview: request === null ? null : computation(), request, keep, revision, historyLength: history.length, storageBlocked: blockSave, target, reduced: reduced(), motionPreference: reducePreference, systemReduced: mediaReduce.matches, phase, playing, poses, velocities, activePointer: gesture ? gesture.id : null }),
  samples: () => clone(motionSamples)
}), writable: false });

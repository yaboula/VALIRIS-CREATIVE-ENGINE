import test from 'node:test';
import assert from 'node:assert/strict';
import { validateDraft, readDraft, writeDraft, makeLatestQuery, commitMove, undoMove,
  evaluateDuration, durationFromRule } from './continuity.mjs';

const draft = () => ({ schemaVersion: 1, id: 'board', revision: 0, selectedId: 'a',
  items: [{ id: 'a', title: 'A', x: 0, y: 1, revision: 0 }, { id: 'b', title: 'B', x: 2, y: 3, revision: 0 }] });
const memory = (initial = null) => {
  let raw = initial;
  return { getItem: () => raw, setItem: (_key, value) => { raw = value; } };
};
const deferred = () => {
  let resolve, reject;
  const promise = new Promise((res, rej) => { resolve = res; reject = rej; });
  return { promise, resolve, reject };
};

test('guardar localmente permite recuperar identidad y selección', () => {
  const storage = memory();
  assert.equal(readDraft(storage, 'key').kind, 'absent');
  assert.equal(writeDraft(storage, 'key', draft()).kind, 'saved-local');
  assert.deepEqual(readDraft(storage, 'key'), { kind: 'loaded', document: draft() });
});

test('formato desconocido e inválido se conservan y no se vuelven ausencia', () => {
  const future = '{"schemaVersion":2,"unrecognized":"keep"}';
  const storage = memory(future);
  assert.equal(readDraft(storage, 'key').kind, 'unsupported');
  assert.equal(storage.getItem('key'), future);
  assert.equal(readDraft(memory('{broken'), 'key').kind, 'invalid');
  assert.equal(readDraft(memory('null'), 'key').kind, 'invalid');
});

test('rechazar identidades duplicadas y selecciones huérfanas', () => {
  const duplicated = draft(); duplicated.items[1].id = 'a';
  assert.throws(() => validateDraft(duplicated), /item.id/);
  const dangling = draft(); dangling.selectedId = 'gone';
  assert.throws(() => validateDraft(dangling), /selectedId/);
  const invalidNumber = draft(); invalidNumber.items[0].x = Infinity;
  assert.throws(() => validateDraft(invalidNumber), /item.position/);
});

test('fallo de almacenamiento conserva borrador sin declarar guardado', () => {
  const storage = { getItem() { throw new Error('denied'); }, setItem() { throw new Error('quota'); } };
  assert.equal(readDraft(storage, 'key').kind, 'unavailable');
  const result = writeDraft(storage, 'key', draft());
  assert.equal(result.kind, 'unavailable');
  assert.deepEqual(result.document, draft());
});

test('consulta antigua no reaparece aunque ignore cancelación', async () => {
  const a = deferred(), b = deferred();
  const query = makeLatestQuery(input => input === 'A' ? a.promise : b.promise);
  const first = query.run('A'), second = query.run('B');
  b.resolve('B-result'); assert.deepEqual(await second, { kind: 'value', input: 'B', value: 'B-result', generation: 2 });
  a.resolve('A-result'); assert.deepEqual(await first, { kind: 'superseded' });
});

test('un resultado resuelto deja de ser vigente antes de una aplicación diferida', async () => {
  const query = makeLatestQuery(async input => input + '-result');
  const first = await query.run('A');
  assert.equal(query.isCurrent(first), true);
  const second = await query.run('B');
  assert.equal(query.isCurrent(first), false);
  assert.equal(query.isCurrent(second), true);
  query.cancel();
  assert.equal(query.isCurrent(second), false);
});

test('cancelación y error vigente no se confunden con resultado', async () => {
  const item = deferred(); const query = makeLatestQuery(() => item.promise);
  const pending = query.run('A'); query.cancel(); item.resolve('late');
  assert.deepEqual(await pending, { kind: 'cancelled' });
  const failing = makeLatestQuery(async () => { throw new Error('network'); });
  assert.equal((await failing.run('B')).kind, 'error');
});

test('un error conserva su generación y no desplaza una consulta posterior con igual entrada', async () => {
  let attempt = 0;
  const query = makeLatestQuery(async () => {
    if (++attempt === 1) throw new Error('network');
    return 'recovered';
  });
  const failed = await query.run('same-input');
  assert.equal(failed.kind, 'error');
  assert.equal(failed.generation, 1);
  assert.equal(query.isCurrent(failed), true);
  const recovered = await query.run('same-input');
  assert.equal(query.isCurrent(failed), false);
  assert.equal(query.isCurrent(recovered), true);
  assert.equal(recovered.value, 'recovered');
});

test('cancelar invalida también un error ya resuelto antes de presentarlo', async () => {
  const query = makeLatestQuery(async () => { throw new Error('network'); });
  const failed = await query.run('A');
  query.cancel();
  assert.equal(query.isCurrent(failed), false);
});

test('deshacer A conserva una modificación posterior de B', () => {
  const a = commitMove(draft(), 'a', { x: 10, y: 20 }, 0);
  const b = commitMove(a.document, 'b', { x: 30, y: 40 }, 0);
  const undone = undoMove(b.document, a.receipt);
  assert.equal(undone.kind, 'undone');
  assert.deepEqual(undone.document.items.map(({ x, y }) => [x, y]), [[0, 1], [30, 40]]);
  assert.equal(undone.document.selectedId, 'a');
});

test('deshacer detecta cambio posterior del mismo objeto y recibo de otro documento', () => {
  const a = commitMove(draft(), 'a', { x: 10, y: 20 }, 0);
  const later = commitMove(a.document, 'a', { x: 15, y: 20 }, 1);
  assert.equal(undoMove(later.document, a.receipt).kind, 'conflict');
  assert.throws(() => undoMove(a.document, { ...a.receipt, documentId: 'other' }), /receipt/);
  assert.equal(commitMove(a.document, 'a', { x: 100, y: 100 }, 0).kind, 'conflict');
});

test('residual conserva término conocido y operación pendiente', () => {
  const expr = { kind: 'sum', terms: [ { kind: 'minutes', value: 12 },
    { kind: 'hole', id: 'travel', instance: 'a-b', context: { distance: 80 } } ] };
  const partial = evaluateDuration(expr);
  assert.equal(partial.kind, 'partial'); assert.equal(partial.knownMinutes, 12);
  assert.deepEqual(partial.expression, expr);
  assert.equal(evaluateDuration(expr, () => 2).knownMinutes, 14);
});

test('una regla resuelta conserva contexto diferente de cada instancia', () => {
  const expr = { kind: 'sum', terms: [
    { kind: 'hole', id: 'travel', instance: 'a-b', context: { distance: 80 } },
    { kind: 'hole', id: 'travel', instance: 'b-c', context: { distance: 120 } },
    { kind: 'hole', id: 'travel', instance: 'c-d', context: {} }
  ] };
  const result = evaluateDuration(expr, hole => hole.context.distance === undefined ? undefined : hole.context.distance / 40);
  assert.equal(result.kind, 'partial'); assert.equal(result.knownMinutes, 5);
  assert.equal(result.holes[0].instance, 'c-d');
});

test('cálculo no convierte ausencia, negativos ni lenguaje no admitido en duración', () => {
  assert.throws(() => evaluateDuration({ kind: 'minutes', value: -1 }), /minutes/);
  assert.throws(() => evaluateDuration({ kind: 'hole', id: 't', instance: 'x', context: {} }, () => null), /minutes/);
  assert.throws(() => evaluateDuration({ kind: 'effect', name: 'send' }), /unsupported/);
  assert.throws(() => evaluateDuration({ kind: 'sum', terms: [
    { kind: 'minutes', value: Number.MAX_VALUE }, { kind: 'minutes', value: Number.MAX_VALUE }
  ] }), /overflow/);
});

test('regla nueva conserva excepción y detecta origen cambiado', () => {
  const rule = { id: 'gap', revision: 2, minutes: 1 };
  const app = { ruleId: 'gap', sourceRevision: 4, local: { kind: 'override', minutes: 3.5 } };
  assert.equal(durationFromRule(rule, app, 4).minutes, 3.5);
  assert.equal(durationFromRule(rule, { ...app, local: null }, 4).minutes, 1);
  assert.equal(durationFromRule(rule, app, 5).kind, 'needs-reference-review');
});

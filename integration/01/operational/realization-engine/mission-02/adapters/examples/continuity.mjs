/**
 * VALIRIS — ejemplos pequeños de ingeniería, sin framework ni efectos remotos.
 * No son un almacén global, un motor colaborativo o un solver general.
 */

const plainObject = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const validId = value => typeof value === 'string' && value.length > 0 && value.length <= 128;
const validRevision = value => Number.isSafeInteger(value) && value >= 0;
const coordinate = value => Number.isFinite(value) && Math.abs(value) <= 1_000_000;
const nextRevision = value => {
  if (!validRevision(value) || value === Number.MAX_SAFE_INTEGER) throw new RangeError('revision');
  return value + 1;
};

export function validateDraft(value) {
  if (!plainObject(value)) throw new TypeError('document');
  if (value.schemaVersion !== 1) throw new RangeError('schemaVersion');
  if (!validId(value.id) || !validRevision(value.revision)) throw new TypeError('identity');
  if (!Array.isArray(value.items) || value.items.length > 10_000) throw new TypeError('items');
  const ids = new Set();
  const items = value.items.map(item => {
    if (!plainObject(item) || !validId(item.id) || ids.has(item.id)) throw new TypeError('item.id');
    if (typeof item.title !== 'string' || item.title.length > 4096) throw new TypeError('item.title');
    if (!coordinate(item.x) || !coordinate(item.y) || !validRevision(item.revision)) throw new TypeError('item.position');
    ids.add(item.id);
    return { id: item.id, title: item.title, x: item.x, y: item.y, revision: item.revision };
  });
  if (value.selectedId !== null && !ids.has(value.selectedId)) throw new TypeError('selectedId');
  return { schemaVersion: 1, id: value.id, revision: value.revision, items, selectedId: value.selectedId };
}

export function readDraft(storage, key) {
  let raw;
  try { raw = storage.getItem(key); }
  catch (error) { return { kind: 'unavailable', reason: String(error.message || error) }; }
  if (raw === null) return { kind: 'absent' };
  if (typeof raw !== 'string') return { kind: 'invalid', raw, reason: 'storage-value' };
  let value;
  try { value = JSON.parse(raw); }
  catch { return { kind: 'invalid', raw, reason: 'json' }; }
  if (plainObject(value) && value.schemaVersion !== 1) {
    return { kind: 'unsupported', raw, schemaVersion: value.schemaVersion ?? null };
  }
  try { return { kind: 'loaded', document: validateDraft(value) }; }
  catch (error) { return { kind: 'invalid', raw, reason: error.message }; }
}

export function writeDraft(storage, key, document) {
  let canonical;
  try { canonical = validateDraft(document); }
  catch (error) { return { kind: 'invalid', reason: error.message }; }
  try {
    storage.setItem(key, JSON.stringify(canonical));
    return { kind: 'saved-local', revision: canonical.revision };
  } catch (error) {
    return { kind: 'unavailable', reason: String(error.message || error), document: canonical };
  }
}

/** Lectura reemplazable: la dependencia recibe {signal}; jamás usar para escribir por reflejo. */
export function makeLatestQuery(fetcher) {
  let active = null;
  let generation = 0;
  return {
    async run(input) {
      if (active) { active.reason = 'superseded'; active.controller.abort(); }
      const current = { controller: new AbortController(), reason: null, generation: ++generation };
      active = current;
      try {
        const value = await fetcher(input, { signal: current.controller.signal });
        if (current.reason) return { kind: current.reason };
        return { kind: 'value', input, value, generation: current.generation };
      } catch (error) {
        if (current.reason) return { kind: current.reason };
        return { kind: 'error', input, error, generation: current.generation };
      } finally {
        if (active === current) active = null;
      }
    },
    cancel() {
      generation++;
      if (active) { active.reason = 'cancelled'; active.controller.abort(); }
    },
    isCurrent(result) { return (result?.kind === 'value' || result?.kind === 'error') && result.generation === generation; }
  };
}

/** Comprometer una transformación local; el receipt no acredita efectos remotos. */
export function commitMove(document, id, point, expectedItemRevision) {
  const current = validateDraft(document);
  if (!plainObject(point) || !coordinate(point.x) || !coordinate(point.y)) throw new TypeError('point');
  const item = current.items.find(item => item.id === id);
  if (!item) return { kind: 'missing', id };
  if (item.revision !== expectedItemRevision) return { kind: 'conflict', id, actualRevision: item.revision };
  if (item.x === point.x && item.y === point.y) return { kind: 'unchanged', document: current };
  const revisionAfter = nextRevision(item.revision);
  const receipt = {
    kind: 'move', documentId: current.id, itemId: id,
    before: { x: item.x, y: item.y }, after: { x: point.x, y: point.y }, revisionAfter
  };
  return {
    kind: 'committed', receipt,
    document: {
      ...current, revision: nextRevision(current.revision),
      items: current.items.map(candidate => candidate.id === id
        ? { ...candidate, ...receipt.after, revision: revisionAfter } : candidate)
    }
  };
}

export function undoMove(document, receipt) {
  const current = validateDraft(document);
  if (!plainObject(receipt) || receipt.kind !== 'move' || receipt.documentId !== current.id ||
      !validId(receipt.itemId) || !validRevision(receipt.revisionAfter) ||
      !plainObject(receipt.before) || !plainObject(receipt.after) ||
      !coordinate(receipt.before.x) || !coordinate(receipt.before.y) ||
      !coordinate(receipt.after.x) || !coordinate(receipt.after.y)) throw new TypeError('receipt');
  const item = current.items.find(item => item.id === receipt.itemId);
  if (!item) return { kind: 'missing', id: receipt.itemId };
  if (item.revision !== receipt.revisionAfter || item.x !== receipt.after.x || item.y !== receipt.after.y) {
    return { kind: 'conflict', id: item.id, actualRevision: item.revision };
  }
  return {
    kind: 'undone',
    document: {
      ...current, revision: nextRevision(current.revision),
      items: current.items.map(candidate => candidate.id === item.id
        ? { ...candidate, ...receipt.before, revision: nextRevision(candidate.revision) } : candidate)
    }
  };
}

/**
 * Álgebra deliberadamente limitada a minutos no negativos, huecos y sumas.
 * resolveHole recibe id, instance y context de CADA uso; no ejecuta efectos.
 */
export function evaluateDuration(expression, resolveHole = () => undefined) {
  let visited = 0;
  function visit(node, depth) {
    if (++visited > 10_000 || depth > 64 || !plainObject(node)) throw new TypeError('expression');
    if (node.kind === 'minutes') {
      if (!Number.isFinite(node.value) || node.value < 0) throw new TypeError('minutes');
      return { kind: 'complete', knownMinutes: node.value, expression: { kind: 'minutes', value: node.value }, holes: [] };
    }
    if (node.kind === 'hole') {
      if (!validId(node.id) || !validId(node.instance) || !plainObject(node.context)) throw new TypeError('hole');
      const hole = structuredClone({ kind: 'hole', id: node.id, instance: node.instance, context: node.context });
      const resolved = resolveHole(structuredClone(hole));
      if (resolved !== undefined) return visit({ kind: 'minutes', value: resolved }, depth + 1);
      return { kind: 'partial', knownMinutes: 0, expression: hole, holes: [hole] };
    }
    if (node.kind === 'sum' && Array.isArray(node.terms)) {
      const parts = node.terms.map(term => visit(term, depth + 1));
      const knownMinutes = parts.reduce((total, part) => total + part.knownMinutes, 0);
      if (!Number.isFinite(knownMinutes)) throw new RangeError('duration-overflow');
      const holes = parts.flatMap(part => part.holes);
      return {
        kind: holes.length ? 'partial' : 'complete', knownMinutes, holes,
        expression: holes.length
          ? { kind: 'sum', terms: parts.map(part => part.expression) }
          : { kind: 'minutes', value: knownMinutes }
      };
    }
    throw new TypeError('unsupported-expression');
  }
  return visit(expression, 0);
}

/** Un ejemplo de regla + excepción; sourceRevision evita conservar una referencia inválida. */
export function durationFromRule(rule, application, sourceRevision) {
  if (!plainObject(rule) || !validId(rule.id) || !validRevision(rule.revision) ||
      !Number.isFinite(rule.minutes) || rule.minutes < 0) throw new TypeError('rule');
  if (!plainObject(application) || application.ruleId !== rule.id ||
      !validRevision(application.sourceRevision) || !validRevision(sourceRevision)) throw new TypeError('application');
  if (application.sourceRevision !== sourceRevision) return { kind: 'needs-reference-review' };
  if (application.local?.kind === 'override') {
    if (!Number.isFinite(application.local.minutes) || application.local.minutes < 0) throw new TypeError('override');
    return { kind: 'local', minutes: application.local.minutes, ruleRevision: rule.revision };
  }
  if (application.local !== null) throw new TypeError('local-mode');
  return { kind: 'linked', minutes: rule.minutes, ruleRevision: rule.revision };
}

/* Focused review of recover(), using in-memory dependencies; no browser/IDB claim. */
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const crypto = require('node:crypto');
const sourcePath = process.argv[2] || path.resolve(__dirname, '../../cases/claros/persistence.js');
const source = fs.readFileSync(sourcePath, 'utf8');
const prefix = 'valiris.claros.recovery.v3.';

function createStore(operations) {
  const rows = new Map(operations.map(op => [prefix + op.id, JSON.stringify(op)]));
  const context = {
    structuredClone,
    crypto: crypto.webcrypto,
    window: { addEventListener() {} },
    localStorage: {
      get length() { return rows.size; },
      key(index) { return [...rows.keys()][index] ?? null; },
      getItem(key) { return rows.get(key) ?? null; },
      setItem(key, value) { rows.set(key, value); },
      removeItem(key) { rows.delete(key); },
    },
  };
  vm.runInNewContext(source, context, { filename: sourcePath });
  return new context.window.ClarosStore({ freshState() {}, readLegacy() {} });
}

async function observe(name, operations, rejectIdentity) {
  const store = createStore(operations), submitted = [];
  store.document = { essayId: 'current-essay' };
  store.submit = async operation => {
    submitted.push(operation.id);
    if (rejectIdentity && operation.essayId !== 'current-essay') throw new Error('IdentityError fixture');
    return { id: operation.id };
  };
  let error = null, result;
  try { result = await store.recover(); } catch (problem) { error = String(problem); }
  return { name, submitted, error, validWritingReachedSubmit: submitted.includes('valid-writing'),
    recoveryIssues: result?.issues || [], pass: !error && submitted.includes('valid-writing') && result?.issues?.length === 1 };
}

(async () => {
  const valid = { kind: 'write', id: 'valid-writing', essayId: 'current-essay', field: 'notes',
    value: 'Trabajo propio válido', base: 'base', writer: 'page-a', sequence: 1, createdAt: '2026-12-05T12:00:00.000Z' };
  const malformed = { kind: 'write', id: 'malformed-envelope', field: 'notes', value: 'Texto recuperable sin sobre completo', base: 'base' };
  const foreign = { ...valid, id: 'foreign-writing', essayId: 'previous-essay', createdAt: '2026-12-05T11:00:00.000Z' };
  const cases = [
    await observe('Malformed recovery envelope must not block valid writing', [valid, malformed], false),
    await observe('Rejected foreign identity must not block later valid writing', [foreign, valid], true),
  ];
  const result = {
    source: sourcePath,
    sourceSha256: crypto.createHash('sha256').update(source).digest('hex'),
    scope: 'Original recover() method evaluated with an in-memory localStorage and submit boundary. This isolates enumeration/validation/error propagation; it does not execute IndexedDB or the rendered UI.',
    cases,
    status: cases.every(c => c.pass) ? 'PASS' : 'FAIL',
  };
  const destination = process.argv[3];
  if (destination) fs.writeFileSync(destination, JSON.stringify(result, null, 2) + '\n');
  process.stdout.write(JSON.stringify(result, null, 2) + '\n');
  process.exitCode = result.status === 'PASS' ? 0 : 1;
})();

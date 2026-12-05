/* Local transactional authority for one Claros essay. No network or account. */
'use strict';
(() => {
  // Isolate this integration exercise from a canonical Claros served at the same origin.
  const DB = 'valiris.integration01.claros.v3';
  const LEGACY = 'valiris.integration01.claros.essay.v1';
  const JOURNAL = 'valiris.integration01.claros.recovery.v3.';
  const SIGNAL = 'valiris.integration01.claros.changed.v3';
  const FIELDS = ['intention', 'notes'];
  const IDS = ['bench', 'garden', 'curtain'];
  const CONDITIONS = ['original', 'changed', 'withdrawn', 'unavailable'];
  const clone = value => structuredClone(value);
  const uuid = () => typeof crypto.randomUUID === 'function' ? crypto.randomUUID() :
    [...crypto.getRandomValues(new Uint8Array(24))].map(x => x.toString(16).padStart(2, '0')).join('');
  const failure = (message, name = 'PersistenceError') => Object.assign(new Error(message), { name });

  function validDocument(d) {
    return d && d.schema === 3 && d.id === 'essay' && typeof d.essayId === 'string' && Number.isSafeInteger(d.revision) && d.revision >= 0 &&
      FIELDS.every(f => typeof d[f] === 'string' && typeof d.heads?.[f] === 'string' &&
        Array.isArray(d.conflicts?.[f]) && d.conflicts[f].every(r => typeof r.id === 'string' && typeof r.value === 'string')) &&
      Array.isArray(d.references) && d.references.length <= 3 &&
      d.references.every(r => IDS.includes(r.id) && Number.isInteger(r.version) && r.version > 0 && typeof r.excerpt === 'string') &&
      new Set(d.references.map(r => r.id)).size === d.references.length &&
      CONDITIONS.includes(d.sourceState) && [1, 2].includes(d.sourceVersion) &&
      ['all', 't04', 's02', 'unknown'].includes(d.filter) &&
      Number.isSafeInteger(d.withdrawalEpoch) && d.withdrawalEpoch >= 0 && d.referenceHeads && typeof d.sourceHead === 'string';
  }

  class ClarosStore {
    constructor({ freshState, readLegacy }) {
      this.freshState = freshState;
      this.readLegacy = readLegacy;
      this.writer = uuid(); // A document instance, never copied from sessionStorage on tab duplication.
      this.sequence = 0;
      this.tail = Promise.resolve();
      this.pending = new Map();
      this.listeners = new Set();
      this.recoveryIssues = [];
      this.channel = typeof BroadcastChannel === 'function' ? new BroadcastChannel(SIGNAL) : null;
      if (this.channel) this.channel.onmessage = () => this.changed();
      window.addEventListener('storage', event => { if (event.key === SIGNAL) this.changed(); });
      this.durability = 'strict-requested';
    }
    changed() { for (const listener of this.listeners) listener(); }
    subscribe(listener) { this.listeners.add(listener); return () => this.listeners.delete(listener); }
    transaction(names, mode = 'readonly') {
      if (mode === 'readwrite') {
        try { return this.db.transaction(names, mode, { durability: 'strict' }); }
        catch (error) {
          if (!(error instanceof TypeError)) throw error;
          this.durability = 'browser-default';
        }
      }
      return this.db.transaction(names, mode);
    }
    async open() {
      if (this.db) return;
      if (!this.opening) this.opening = new Promise((resolve, reject) => {
        let request, blocked = false;
        try { request = indexedDB.open(DB, 1); } catch (error) { reject(error); return; }
        request.onupgradeneeded = () => {
          for (const name of ['documents', 'revisions', 'operations', 'archives']) request.result.createObjectStore(name, { keyPath: 'id' });
        };
        request.onblocked = () => { blocked = true; reject(failure('Otra versión mantiene abierto el almacenamiento. Cierra esa página y vuelve a intentar.', 'BlockedError')); };
        request.onerror = () => reject(request.error);
        request.onsuccess = () => {
          if (blocked) { request.result.close(); return; }
          this.db = request.result;
          this.db.onversionchange = () => { this.db.close(); this.db = null; this.opening = null; this.changed(); };
          resolve();
        };
      }).catch(error => { this.opening = null; throw error; });
      await this.opening;
    }
    async initialize() {
      await this.open();
      let raw = null, legacy = null, legacyError = null;
      try { raw = localStorage.getItem(LEGACY); if (raw !== null) legacy = this.readLegacy(raw); }
      catch (error) { legacyError = error.message; }
      return new Promise((resolve, reject) => {
        const tx = this.transaction(['documents', 'revisions', 'archives'], 'readwrite');
        let result, problem;
        const request = tx.objectStore('documents').get('essay');
        request.onsuccess = () => {
          const previous = request.result;
          if (previous) {
            if (!validDocument(previous)) { problem = failure('La versión guardada no se reconoce. No se ha reemplazado.', 'UnknownDocumentError'); tx.abort(); return; }
            result = previous; return;
          }
          const initial = legacy || this.freshState();
          const id = uuid(), now = new Date().toISOString();
          result = { ...clone(initial), schema: 3, id: 'essay', essayId: id, revision: 0,
            heads: {}, conflicts: { intention: [], notes: [] }, referenceHeads: {}, sourceHead: 'initial',
            withdrawalEpoch: initial.sourceState === 'withdrawn' ? 1 : 0, legacyIssue: legacyError,
            createdAt: now, updatedAt: now };
          for (const field of FIELDS) {
            const revision = { id: uuid(), essayId: id, field, value: initial[field], base: null,
              writer: 'migration', createdAt: now, documentRevision: 0, outcome: legacy ? 'migrated' : 'initial' };
            result.heads[field] = revision.id;
            tx.objectStore('revisions').add(revision);
          }
          for (const ref of result.references) {
            result.referenceHeads[ref.id] = 'initial';
            if (ref.id === 'bench' && result.sourceState === 'withdrawn') ref.excerpt = '';
          }
          // Known legacy writing is in the text history. Unknown bytes remain recoverable, never executed.
          if (raw !== null && !legacy) tx.objectStore('archives').put({ id: 'unread-legacy', raw, error: legacyError, createdAt: now });
          tx.objectStore('documents').put(result);
        };
        tx.oncomplete = () => { this.document = clone(result); resolve(clone(result)); };
        tx.onabort = tx.onerror = () => reject(problem || tx.error || failure('No se pudo abrir el ensayo.'));
      });
    }
    async read() {
      await this.open();
      return new Promise((resolve, reject) => {
        const tx = this.transaction(['documents']);
        let result;
        tx.objectStore('documents').get('essay').onsuccess = event => { result = event.target.result; };
        tx.oncomplete = () => {
          if (!validDocument(result)) { reject(failure('La versión guardada no se reconoce.', 'UnknownDocumentError')); return; }
          this.document = clone(result); resolve(clone(result));
        };
        tx.onabort = tx.onerror = () => reject(tx.error || failure('No se pudo leer el ensayo.'));
      });
    }
    makeOperation(action) {
      return { ...clone(action), id: uuid(), essayId: this.document?.essayId || null,
        writer: this.writer, sequence: ++this.sequence, createdAt: new Date().toISOString() };
    }
    stage(operation) {
      // Separate immutable key per text operation: no shared read/modify/write or localStorage lock.
      if (operation.kind !== 'write') return false;
      try { localStorage.setItem(JOURNAL + operation.id, JSON.stringify(operation)); return true; }
      catch { return false; }
    }
    submit(operation) {
      this.pending.set(operation.id, operation);
      const task = this.tail.catch(() => {}).then(async () => {
        if (!this.document) await this.initialize();
        const result = await this.commit(operation);
        this.pending.delete(operation.id);
        // A crash before this deletion only causes an idempotent replay of the same operation.
        if (operation.kind === 'write') { try { localStorage.removeItem(JOURNAL + operation.id); } catch {} }
        this.channel?.postMessage({ revision: result.document.revision });
        try { localStorage.setItem(SIGNAL, operation.id); } catch {}
        return result;
      });
      this.tail = task;
      return task;
    }
    async commit(operation) {
      await this.open();
      return new Promise((resolve, reject) => {
        const tx = this.transaction(['documents', 'revisions', 'operations'], 'readwrite');
        let result, problem;
        const receipts = tx.objectStore('operations');
        const prior = receipts.get(operation.id);
        prior.onsuccess = () => {
          const request = tx.objectStore('documents').get('essay');
          request.onsuccess = () => {
            try {
              const doc = request.result;
              if (!validDocument(doc)) throw failure('No se reconoce el documento; se conserva sin cambios.', 'UnknownDocumentError');
              if (operation.essayId && operation.essayId !== doc.essayId) throw failure('La operación pertenece a otro ensayo. Conserva su copia de recuperación.', 'IdentityError');
              if (prior.result) { result = { ...prior.result, duplicate: true, document: clone(doc) }; return; }
              const change = this.reduce(doc, operation);
              if (!validDocument(doc)) throw failure('La operación produciría un documento no reconocido.');
              if (change.changed) {
                doc.revision += 1; doc.updatedAt = operation.createdAt;
                tx.objectStore('documents').put(doc);
              }
              if (change.textRevision) tx.objectStore('revisions').add({ ...change.textRevision, documentRevision: doc.revision });
              const receipt = { id: operation.id, kind: operation.kind, revision: doc.revision,
                applied: change.applied, reason: change.reason || null, conflict: !!change.conflict };
              receipts.add(receipt); // No source excerpts in the receipt/history stores.
              result = { ...receipt, undo: change.undo, document: clone(doc) };
            } catch (error) { problem = error; tx.abort(); }
          };
        };
        tx.oncomplete = () => { this.document = clone(result.document); resolve(result); };
        tx.onabort = tx.onerror = () => reject(problem || tx.error || failure('La transacción no se confirmó.'));
      });
    }
    reduce(doc, op) {
      const yes = extra => ({ changed: true, applied: true, ...extra });
      const no = reason => ({ changed: false, applied: false, reason });
      if (op.kind === 'write') {
        if (!FIELDS.includes(op.field) || typeof op.value !== 'string' || typeof op.base !== 'string') throw failure('Escritura no reconocida.');
        const revision = { id: op.id, essayId: doc.essayId, field: op.field, value: op.value,
          base: op.base, writer: op.writer, createdAt: op.createdAt };
        if (op.base === doc.heads[op.field]) {
          doc[op.field] = op.value; doc.heads[op.field] = op.id;
          if (Array.isArray(op.resolve)) doc.conflicts[op.field] = doc.conflicts[op.field].filter(r => !op.resolve.includes(r.id));
          return yes({ textRevision: { ...revision, outcome: op.restore ? 'restored' : 'current' } });
        }
        const branch = doc.conflicts[op.field].findIndex(r => r.id === op.base);
        if (branch >= 0) doc.conflicts[op.field][branch] = revision;
        else doc.conflicts[op.field].push(revision);
        return yes({ conflict: true, textRevision: { ...revision, outcome: 'conflict' }, reason: 'Se conservaron ambas escrituras; elige cómo continuar.' });
      }
      if (op.kind === 'filter') {
        if (!['all', 't04', 's02', 'unknown'].includes(op.value)) throw failure('Huella desconocida.');
        doc.filter = op.value; return yes();
      }
      if (op.kind === 'source') {
        if (!CONDITIONS.includes(op.value)) throw failure('Estado de fuente desconocido.');
        if (op.base !== doc.sourceHead) return no('La fuente cambió en otra pestaña. Revisa su estado antes de volver a cambiarla.');
        doc.sourceState = op.value; doc.sourceHead = op.id;
        if (op.value === 'original') doc.sourceVersion = 1;
        if (op.value === 'changed') doc.sourceVersion = 2;
        if (op.value === 'withdrawn') {
          doc.withdrawalEpoch += 1;
          for (const ref of doc.references) if (ref.id === 'bench') ref.excerpt = '';
        }
        return yes();
      }
      if (op.kind === 'add') {
        let added = 0;
        for (const reference of op.references) {
          if (!IDS.includes(reference.id) || typeof reference.excerpt !== 'string' || !Number.isInteger(reference.version)) throw failure('Referencia desconocida.');
          if (doc.references.some(r => r.id === reference.id)) continue;
          if (reference.id === 'bench' && (!['original', 'changed'].includes(doc.sourceState) || op.withdrawalEpoch !== doc.withdrawalEpoch)) continue;
          doc.references.push(clone(reference)); doc.referenceHeads[reference.id] = op.id; added++;
        }
        return added ? yes() : no('No se añadió ninguna referencia: ya estaba elegida o la fuente cambió.');
      }
      if (op.kind === 'reference' || op.kind === 'undo') {
        if (!IDS.includes(op.referenceId)) throw failure('Referencia desconocida.');
        if ((doc.referenceHeads[op.referenceId] || null) !== op.base) return no('Esta referencia cambió en otra pestaña. Se conserva la relación más reciente; revísala antes de actuar.');
        const index = doc.references.findIndex(r => r.id === op.referenceId);
        const before = index < 0 ? null : clone(doc.references[index]);
        const undo = { referenceId: op.referenceId, before, index, base: op.id, withdrawalEpoch: doc.withdrawalEpoch };
        if (op.kind === 'undo') {
          const restored = op.before && clone(op.before);
          if (restored && restored.id === 'bench' && (doc.sourceState === 'withdrawn' || op.withdrawalEpoch !== doc.withdrawalEpoch)) restored.excerpt = '';
          if (restored) {
            if (index >= 0) doc.references[index] = restored;
            else doc.references.splice(Math.max(0, Math.min(op.index, doc.references.length)), 0, restored);
          } else if (index >= 0) doc.references.splice(index, 1);
        } else {
          if (index < 0) return no('La referencia ya no está en el ensayo.');
          if (op.action === 'remove') doc.references.splice(index, 1);
          else {
            if (op.referenceId === 'bench' && (!['original', 'changed'].includes(doc.sourceState) || op.withdrawalEpoch !== doc.withdrawalEpoch)) return no('La fuente dejó de estar disponible para esta consulta.');
            if (op.action === 'link') doc.references[index] = clone(op.reference);
            else if (op.action === 'keep') doc.references[index].reviewedVersion = op.reviewedVersion;
            else throw failure('Acción de referencia desconocida.');
          }
        }
        if (doc.sourceState === 'withdrawn') for (const ref of doc.references) if (ref.id === 'bench') ref.excerpt = '';
        doc.referenceHeads[op.referenceId] = op.id;
        return yes({ undo });
      }
      throw failure('Operación desconocida.');
    }
    async recover() {
      const operations = new Map(this.pending);
      this.recoveryIssues = [];
      try {
        for (let i = 0; i < localStorage.length; i++) {
          const key = localStorage.key(i);
          if (!key?.startsWith(JOURNAL)) continue;
          try {
            const op = JSON.parse(localStorage.getItem(key));
            if (!op || op.kind !== 'write' || typeof op.id !== 'string' || key !== JOURNAL + op.id ||
                !FIELDS.includes(op.field) || typeof op.value !== 'string' || typeof op.base !== 'string' ||
                typeof op.writer !== 'string' || !Number.isSafeInteger(op.sequence) || op.sequence < 1 ||
                typeof op.createdAt !== 'string' || !Number.isFinite(Date.parse(op.createdAt)) ||
                !(op.essayId === null || typeof op.essayId === 'string') ||
                (op.resolve !== undefined && (!Array.isArray(op.resolve) || !op.resolve.every(x => typeof x === 'string')))) throw failure('Formato de recuperación no reconocido.');
            operations.set(op.id, op);
          } catch (error) { this.recoveryIssues.push({ key, error: error.message }); }
        }
      } catch {}
      const ordered = [...operations.values()].sort((a, b) => a.createdAt.localeCompare(b.createdAt) || (a.writer === b.writer ? a.sequence - b.sequence : a.id.localeCompare(b.id)));
      const recovered = [];
      for (const op of ordered) {
        try { recovered.push(await this.submit(op)); }
        catch (error) { this.recoveryIssues.push({ key: JOURNAL + op.id, error: error.message }); }
      }
      return { recovered, issues: clone(this.recoveryIssues) };
    }
    recoveryCopies() {
      const entries = [];
      try {
        for (let i = 0; i < localStorage.length; i++) {
          const key = localStorage.key(i);
          if (key?.startsWith(JOURNAL)) entries.push({ key, raw: localStorage.getItem(key) });
        }
      } catch {}
      return { entries, pending: [...this.pending.values()], issues: clone(this.recoveryIssues) };
    }
    async history() {
      await this.open();
      return new Promise((resolve, reject) => {
        const tx = this.transaction(['revisions']); let rows;
        tx.objectStore('revisions').getAll().onsuccess = event => { rows = event.target.result; };
        tx.oncomplete = () => resolve(rows.sort((a, b) => b.documentRevision - a.documentRevision || b.createdAt.localeCompare(a.createdAt)));
        tx.onabort = tx.onerror = () => reject(tx.error || failure('No se pudo abrir el historial.'));
      });
    }
    async unreadLegacy() {
      await this.open();
      return new Promise((resolve, reject) => {
        const tx = this.transaction(['archives']); let result;
        tx.objectStore('archives').get('unread-legacy').onsuccess = event => { result = event.target.result; };
        tx.oncomplete = () => resolve(result?.raw ?? null);
        tx.onabort = tx.onerror = () => reject(tx.error || failure('No se pudo abrir el original.'));
      });
    }
  }
  window.ClarosStore = ClarosStore;
})();

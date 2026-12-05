/* A local reading surface for the existing Claros writing export.
   Preview is transient. A deliberate choice becomes one ordinary write operation
   in this essay; no imported reference or source state is applied. */
'use strict';
(() => {
  const maxBytes = 8 * 1024 * 1024;
  const input = $('#open-writing');
  const status = $('#portable-status');
  const preview = $('#portable-preview');
  const list = $('#portable-versions');
  let archive = null, fileName = '', limit = 12, generation = 0, adopting = false;
  const validDate = value => typeof value === 'string' && Number.isFinite(Date.parse(value));
  const nonempty = value => typeof value === 'string' && value.trim().length > 0;

  function readArchive(text) {
    let value;
    try { value = JSON.parse(text); }
    catch { throw new Error('No se pudo leer este archivo de versiones. Elige la copia JSON que descargaste desde Claros.'); }
    if (!value || value.schema !== 1 || !nonempty(value.essayId) || !validDate(value.exportedAt) || !Array.isArray(value.revisions)) {
      throw new Error('Esta copia tiene un formato que no reconocemos. Su archivo sigue intacto; no se ha cambiado tu ensayo.');
    }
    const ids = new Set();
    const revisions = value.revisions.map(row => {
      if (!row || !nonempty(row.id) || ids.has(row.id) || row.essayId !== value.essayId ||
          !['intention', 'notes'].includes(row.field) || typeof row.value !== 'string' ||
          !validDate(row.createdAt) || !Number.isSafeInteger(row.documentRevision) || row.documentRevision < 0) {
        throw new Error('No se pueden reconocer todas las versiones de esta copia. No se ha abierto parcialmente ni se ha cambiado tu ensayo.');
      }
      ids.add(row.id);
      // Only personal writing is read. Other archive properties acquire no authority.
      return {id: row.id, field: row.field, value: row.value, createdAt: row.createdAt, documentRevision: row.documentRevision};
    });
    revisions.sort((a, b) => b.documentRevision - a.documentRevision || b.createdAt.localeCompare(a.createdAt));
    return {exportedAt: value.exportedAt, revisions};
  }

  async function choose(revision) {
    if (adopting) return;
    if (!persisted) { status.textContent = 'Aún no se ha podido abrir el guardado de este ensayo. Conserva tu archivo y vuelve a intentarlo cuando el guardado esté disponible.'; return; }
    adopting = true;
    for (const button of list.querySelectorAll('button')) button.disabled = true;
    const field = revision.field, fieldLabel = field === 'intention' ? 'intención' : 'notas';
    const base = fieldBases[field];
    $('#' + field).value = revision.value;
    const result = await writeField(field, revision.value, {base, restore: revision.id});
    if (result) {
      const message = result.conflict ? 'Llegó otra edición mientras elegías. Ambas escrituras están conservadas; revisa las versiones para continuar.' :
        'Has traído esta versión de ' + fieldLabel + ' a tu ensayo. La escritura anterior sigue en el historial.';
      status.textContent = message; announce(message);
      $('#' + field).focus({preventScroll: true});
      $('#' + field).scrollIntoView({block: 'center', behavior: 'instant'});
    } else {
      status.textContent = 'La versión elegida está visible, pero su guardado no se ha confirmado. Conserva la copia original y revisa el aviso de guardado.';
    }
    adopting = false;
    for (const button of list.querySelectorAll('button')) button.disabled = false;
  }

  function render() {
    list.replaceChildren();
    if (!archive) return;
    $('#portable-origin').textContent = fileName + ' · copia descargada el ' + new Date(archive.exportedAt).toLocaleString('es-ES') +
      ' · ' + archive.revisions.length + ' versiones.';
    for (const revision of archive.revisions.slice(0, limit)) {
      const fieldLabel = revision.field === 'intention' ? 'intención' : 'notas';
      const card = node('article', undefined, 'writing-version');
      card.dataset.field = revision.field; card.dataset.revision = revision.id;
      card.append(node('h4', (revision.field === 'intention' ? 'Intención' : 'Notas') + ' · ' + new Date(revision.createdAt).toLocaleString('es-ES')),
        node('pre', revision.value || '(Texto vacío)', 'writing-version-text'),
        action(fieldLabel === 'notas' ? 'Traer estas notas a mi ensayo' : 'Traer esta intención a mi ensayo', () => choose(revision), 'text-button'));
      list.append(card);
    }
    $('#portable-more').hidden = limit >= archive.revisions.length;
    preview.hidden = false;
  }

  input.addEventListener('change', async () => {
    const current = ++generation, file = input.files[0];
    archive = null; preview.hidden = true; list.replaceChildren(); limit = 12;
    if (!file) { status.textContent = ''; return; }
    status.textContent = 'Abriendo la copia para leerla…';
    try {
      if (file.size > maxBytes) throw new Error('Esta copia supera los 8 MB que puede abrir esta muestra. Tu archivo y tu ensayo siguen intactos.');
      const text = await file.text();
      if (current !== generation) return;
      archive = readArchive(text); fileName = file.name; render();
      status.textContent = archive.revisions.length ? 'Copia abierta para leer. Todavía no has cambiado tu ensayo.' : 'La copia se ha abierto, pero no contiene versiones de escritura.';
    } catch (error) {
      if (current !== generation) return;
      archive = null; preview.hidden = true;
      status.textContent = error.message;
    }
  });
  $('#portable-more').onclick = () => { limit += 12; render(); };
  $('#portable-close').onclick = () => {
    ++generation; archive = null; fileName = ''; input.value = '';
    preview.hidden = true; list.replaceChildren();
    status.textContent = 'Copia cerrada. Tu ensayo y el archivo original se conservan.';
    input.focus({preventScroll: true});
  };
})();

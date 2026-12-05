# P08 etapa 06 — Revisión focal de precisión musical H06

Fecha: 2026-12-02. Base auditada: `2e79471417775433cb6a2e09d4653fe6c0dfa5e7`.

**Resultado:** la corrección editorial recuperada resuelve la ambigüedad localizada sin cambiar el ejemplo armónico ni reescribir su fuente histórica. No hace falta una nueva corrección.

El hallazgo independiente `artistic:ART-F04`, integrado como H06, distingue duración y alteración cromática: en este ejemplo se mantiene un **do natural (C)**, fundamental respecto de C–E–G y quinta respecto de F–A–C. La expresión española «C sostenida» podía leerse como do sostenido. El contexto del ejemplo no justificaba diagnosticar un error armónico; necesitaba precisión editorial.

## Qué cambió y qué se comprobó

| Desarrollo vigente | Cambio exacto | Comprobación |
| --- | --- | --- |
| [CE-A06](../../consolidated/creative/lenguaje-composicion.md#ce-a06) | «C sostenida» pasa a «Un do natural mantenido (C)». | El archivo completo coincide con la base auditada aplicando únicamente esa sustitución en el pasaje previsto. |
| [RE-T03](../../consolidated/realization/02-time-sound-and-expressive-development.md#re-t03) | «Una nota C sostenida» pasa a «Un do natural mantenido (C)». | El archivo completo coincide con la base auditada aplicando únicamente esa sustitución en el pasaje previsto. |

Los conjuntos C–E–G y F–A–C permanecen intactos. Se conserva el mecanismo de recontextualización: un elemento relativamente estable cambia de papel al cambiar sus relaciones. También permanecen los límites del juicio musical: la notación no acredita emoción, belleza, escucha ni recepción; faltan las condiciones materiales y temporales del ejemplo realizado.

El [expediente original S025](../../analyses/S025-music-composition.md) permanece idéntico al commit auditado, incluida la expresión histórica. Su SHA-256 es `e43e41f3fea4d8e15933a51ccac37278b3f20b6b39ab27b0defeb78a4b428bd5`. La aclaración posterior queda en la fila `S025-K02` de las matrices [JSON](../37-origin-traceability.json) y [CSV](../37-origin-traceability.csv), así como en el [registro de resolución recuperado](../stage06-recovery/prior-local-work/art-resolution/H06-resolution.json). No se modifica la auditoría independiente ni su dictamen para presentar la corrección como si precediera al examen.

## Evidencia reproducible y límite

La lectura focal contrasta el hallazgo, la explicación recuperada y los dos pasajes. [verify_preservation.py](verify_preservation.py) reproduce contra `git show` las dos sustituciones completas, la integridad de S025 y la presencia de la aclaración posterior; el resultado de esta ejecución está en [preservation-check.json](preservation-check.json). Es una comprobación editorial y documental acotada, no una composición, interpretación, escucha o nueva auditoría musical. P08 permanece abierta a la aprobación del propietario.

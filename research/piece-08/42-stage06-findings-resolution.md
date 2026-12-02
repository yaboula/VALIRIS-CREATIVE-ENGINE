# P08 · Etapa 06 — Resolución de los hallazgos independientes

Fecha: 2026-12-02, Europe/Madrid. Versión auditada: `2e79471417775433cb6a2e09d4653fe6c0dfa5e7`.

Este registro continúa el [mandato original recuperado](40-stage06-resolution-mandate.md) y el [punto de recuperación efectiva](41-stage06-recovery.md). Explica las correcciones encontradas en el trabajo local anterior, su revisión focal actual y lo que todavía necesita comprobación. **No repite la auditoría integral ni atribuye a esta conversación correcciones que ya estaban hechas.** Las correcciones recuperadas están publicadas en [5bf86f7](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/commit/5bf86f782705a3f7e39b7a09687cf49b06e4f1e7), con [lectura remota de sus 34 rutas](evidence/stage06-recovery/first-publication.json). El [informe 43](43-stage06-owner-report-and-checkpoint.md) reúne la continuidad y las publicaciones posteriores; ninguna cabeza Git exclusivamente local se presenta como publicación confirmada.

El [informe independiente](audit/stage06-independent/originals/VALIRIS_P08_Auditoria_Independiente_Etapa06.pdf), sus [evidencias JSON](audit/stage06-independent/originals/VALIRIS_P08_Evidencias_Auditoria.json) y el [registro completo HTML](audit/stage06-independent/originals/VALIRIS_P08_Registro_Completo.html) permanecen íntegros. Su dictamen **favorable condicionado** corresponde a la versión que examinó. Las correcciones posteriores no reescriben sus diagnósticos ni sustituyen la aprobación definitiva del propietario.

| Hallazgo | Estado de esta resolución |
| --- | --- |
| H01a — Foco, selección y compromiso | Corrección recuperada; aceptada documentalmente tras revisión focal. |
| H01b — Experiencias modales complejas | Corrección recuperada; aceptada documentalmente tras revisión focal. |
| H01c — Entrada efectiva y geometría | Corrección recuperada; aceptada documentalmente tras revisión focal. |
| H02 — Memoria y opciones visibles | Corrección recuperada; aceptada documentalmente tras revisión focal. |
| H03 — Seis localizadores | Corrección recuperada; destinos y fuentes precisos comprobados. |
| H04 — Semántica de trazabilidad | Capa recuperada; alcance y atribución comprobados focalmente. |
| H05 — Verificación integral de Lucid | **PENDIENTE: integrar lectura, comparación, inspección visual y navegación actuales.** |
| H06 — Precisión musical | Dos sustituciones recuperadas; aceptadas editorialmente con fuente histórica intacta. |

## H01a — Foco, selección, efecto y compromiso

**Problema y fundamento.** El auditor encontró preservación dual incompleta, no pérdida total de conocimiento. [S016-K01](analyses/S016-apple-design-skill.md) y [S003-K01](analyses/S003-mblode-product-design.md) distinguían elección, selección y consecuencia; [CE-F06](consolidated/creative/accion-continuidad.md#ce-f06) conservaba esa especialización. Los destinos RE trataban geometría, causalidad de estados e identidad, sin desarrollar suficientemente cuándo recorrer, escuchar e insertar producen relaciones diferentes. Filas afectadas: `S016-K01`, `S016-N01` y `S003-K01`.

**Antes y después.** La continuidad general de una selección no explicaba por sí sola el destinatario de la próxima entrada ni el momento del compromiso. El desarrollo recuperado de [RE-O02](consolidated/realization/03-operations-state-and-continuity.md#re-o02) los separa por sus consecuencias: una pista permanece seleccionada mientras el teclado recorre muestras. Escuchar provisionalmente una muestra produce sonido, pero no inserta ni reemplaza material. Insertarla constituye otra operación y puede convertir el fragmento nuevo en objeto de trabajo. Esa acción puede ser directa y reconocible; no exige un diálogo adicional.

El texto relaciona cardinalidad, exclusión, combinación, comparación y momento del efecto con el comportamiento del control. Una opción marcada puede representar estado existente, distinto de un valor predeterminado inventado. Cambiar de panel, volver de la escucha o perder el referente requiere conservar o explicar qué selección sigue vigente y dónde continúa la entrada.

**Aceptación y límite.** La revisión focal confirma que el conocimiento es recuperable desde RE, con remisión recíproca a CE-F06. Un anillo visible no acredita que la entrada llegue al objeto indicado. El instrumento inmediato permanece como contraejemplo: exigir selección, previsualización y confirmación entre contacto y sonido destruiría su valor. Se corrige una distinción documental; no se ha construido ni probado ese instrumento.

## H01b — Una experiencia modal puede sostener edición compleja

**Problema y fundamento.** [S016](analyses/S016-apple-design-skill.md) documentaba una diferencia entre la envoltura, que resumía modalidad como tarea breve y única, y su guía detallada, que admitía experiencias complejas a pantalla completa. [CE-F07](consolidated/creative/accion-continuidad.md#ce-f07) conservaba el contraste; los destinos de `RE-N-S016-04` no lo desarrollaban. El auditor no atribuyó a RE una prohibición falsa expresamente formulada.

**Cambio recuperado.** RE-O02 hace explícita la edición modal compleja y sus condiciones. El ejemplo permite recorrer fragmentos, escucharlos, ajustar límites y comparar cambios antes de volver al montaje. Deben conservarse objeto, selección, operaciones del ámbito, contexto interrumpido y significado de la salida. Cerrar, cancelar, guardar y deshacer no son equivalentes: si el mecanismo aplica cambios durante la actividad, cerrar no promete revertirlos.

**Aceptación y límite.** El pasaje recupera el contraste preciso y remite a CE-F07. Si la modalidad impide consultar o manipular material necesario, debe reconsiderarse esa disponibilidad o la presentación. No se inventa persistencia de borradores para resolverlo ni se establece una preferencia universal por superficies modales o no modales. RE-M05 conserva continuidad de identidad, pero su afinidad no sustituye este desarrollo operativo.

## H01c — La entrada efectiva no se deduce de la pantalla

**Problema y fundamento.** La precisión de [S017](analyses/S017-shreyas-design-ui.md) permanecía en origen y matriz: una tableta puede tener teclado, un portátil admitir tacto y una sesión combinar entradas. Mencionar «distintas entradas» no conservaba toda esa especialización. Las filas afectadas son `ARTNC-S017-04`, `RE-N-S010-08` y `RE-N-S017-05`; las dos últimas reúnen además otros contenidos válidos.

**Antes y después.** [RE-M02](consolidated/realization/01-material-form-and-identity.md#re-m02) distingue ahora dimensiones, familia de dispositivo, entradas disponibles, entrada usada en un momento y combinación durante una actividad. El caso concreto conserva un corte localizado por contacto, afinado con teclado y continuado mediante puntero. Referente, selección, precisión y consecuencias deben sostenerse entre esas entradas; tres controles aislados que responden no demuestran esa continuidad.

[CE-F11](consolidated/creative/accion-continuidad.md#ce-f11) conserva la distinción conceptual y RE-M02 enlaza su realización con [RE-T06](consolidated/realization/02-time-sound-and-expressive-development.md#re-t06). Cambiar anchura puede requerir otra distribución sin justificar cambiar la selección. Las consultas CSS aportan señales situadas; no identifican automáticamente todo lo disponible, lo efectivamente utilizado o el acceso completo a una operación.

**Aceptación y límite.** La revisión confirma los ejemplos y la independencia de variables. No hay receta responsive universal ni certificación con dispositivos. La fila compuesta `RE-N-S017-05` conserva también en RE-O01 el optimismo condicionado a bajo riesgo: poder revertir un dato no elimina efectos externos, y reconocer una intención no confirma el resultado remoto.

## H02 — Memoria de trabajo y opciones visibles

**Problema y fundamento.** [S015](analyses/S015-impeccable.md) cuestionaba extrapolar una estimación de memoria de trabajo a cuatro opciones visibles, grupos o niveles de navegación. Los destinos rechazaban cuotas en general, pero no explicaban el cambio de tarea. Filas afectadas: `ARTNC-S015-12` y `RE-N-S015-04`. No se había adoptado expresamente aquella regla en los capítulos.

**Cambio recuperado.** [CE-F19](consolidated/creative/representaciones-razonamiento.md#ce-f19) distingue recordar elementos ausentes, reconocer entre elementos presentes, comparar relaciones y actuar. La representación puede exteriorizar condiciones o dificultar encontrarlas; ni la presencia ni el conteo miden por sí solos el trabajo cognitivo. Comparar seis horarios en una escala común puede permitir inspeccionar coincidencias, mientras repartirlos en pasos puede exigir reconstruir relaciones entre vistas.

[RE-C01](consolidated/realization/04-representations-and-computation.md#re-c01) concreta las condiciones materiales: referencias estables, rótulos distinguibles y escalas comparables. Mostrar seis opciones tampoco sirve si los nombres se solapan o se pierde la selección. La precisión se localiza en estos dos destinos, mientras los anteriores conservan funciones contextuales o de juicio.

**Aceptación y límite.** Se recupera la objeción específica, sin convertir seis en otra cuota ni defender toda densidad. Importan tarea, familiaridad, diferenciación, organización y acceso. La revisión no mide memoria, carga o rendimiento ni amplía la investigación psicológica original.

## H03 — Seis localizadores que conducen al pasaje preciso

**Problema.** Los seis controles enlazaban contenidos afines, pero omitían el desarrollo o registro que sustentaba el matiz concreto. El conocimiento ya existía. La corrección mejora su recuperación sin duplicar capítulos ni reabrir investigación.

| Control | Antes | Corrección recuperada y fundamento |
| --- | --- | --- |
| `RE-N-S019-02` | RE-O03/O04 trataban recuperación y transferencia. | Añade [RE-O02](consolidated/realization/03-operations-state-and-continuity.md#re-o02): retirar pertenencia no equivale a borrar la entidad. |
| `RE-N-S009-02` | RE-E01/E07 aportaban clase de evidencia y alcance. | Añade [RE-E03](consolidated/realization/06-material-evidence-and-craft-judgment.md#re-e03): tickets y opiniones no representan automáticamente frecuencia poblacional. |
| `RE-N-C001-02` | RE-O06 conservaba fijaciones. | Añade [RE-O05](consolidated/realization/03-operations-state-and-continuity.md#re-o05) para igual verbo con distinta semántica y [CE-F25](consolidated/creative/operaciones-construcciones.md#ce-f25) para la precisión de fijaciones y *currying*. |
| `ROOTNC-LIN02` | Sólo la fuente 20 como ruta inmediata. | Añade [registro 14](14-candidate-reconciliation.md), apartado OOUX: alias, licencia del paquete y atribución. |
| `ROOTNC-COV01` | Sólo la fuente 15 como ruta inmediata. | Añade [registro 26](26-stage04-discovery-register.md): las 764 rutas históricas pendientes y su denominador. |
| `ROOTNC-COV02` | Sólo la fuente 15 como ruta inmediata. | Añade [registro 20](20-generative-discovery-register.md): Hypernatural como pista sin cobertura primaria. |

Se mantienen las relaciones anteriores que tienen función pertinente. Las fuentes adicionales conservan blob y localizador; una afinidad temática no se vuelve desarrollo directo por añadirla al mismo conjunto.

**Verificación y límite.** La revisión nueva contrastó los seis pasajes y sus roles. El verificador reproducible confirma fuentes, rutas, anclas y localizadores de datos. Estos controles acreditan recuperación precisa; no representan una aportación intelectual nueva ni demuestran por sí solos suficiencia semántica de cualquier otra fila.

## H04 — Precisar qué conserva realmente cada relación

**Problema y fundamento.** Las 168 filas artísticas compartían una declaración uniforme de desarrollo consolidado; otras 34 tenían una frase contextual distinta y 307 carecían de ese campo. La auditoría encontró desarrollo directo, crítica abreviada, caso material y procedencia por remisión, además de las insuficiencias localizadas. El estado común permitía confundir recuperabilidad con desarrollo íntegro.

**Cambio recuperado.** El [documento 37](37-integral-traceability.md) y sus matrices describen formas de conservación que pueden coexistir: desarrollo explícito, mecanismo con detalle en origen, crítica abreviada, caso material, contexto o procedencia, remisión documental, exclusión razonada e incorporación parcial. No son grados, puntuaciones ni capacidades independientes. La nota individual, su ámbito y los roles de los destinos deben leerse conjuntamente.

Cada `audit_basis` conserva el frente, categoría, razón y puntero al registro independiente. `current_resolution` identifica la precisión posterior sin cambiar el juicio histórico. Una valoración favorable del conjunto de una K no acredita idéntico desarrollo en todos sus destinos. Las declaraciones uniformes se sustituyen por alcance específico; los valores anteriores permanecen en la versión auditada y en `original_record` del archivo independiente.

**Antes y después de un caso sensible.** `ARTNC-C007-22` podía interpretarse como desarrollo íntegro de todo el ejemplo de persiana/sombra. La descripción recuperada reconoce crítica abreviada y mecanismo con detalle en origen: el mecanismo se conserva mediante otros casos, mientras aquel ejemplo no se reproduce. Los seis niveles, CP8/I3/F2, enlaces simbólicos y afinidad 27:1 tampoco se atribuyen como procedimientos íntegros a todos los capítulos relacionados. Las remisiones parciales a contratos preservan originales completos y no se convierten en pérdidas por su forma abreviada.

Las notas permitieron cinco localizaciones adicionales sobre contenido existente: `ARTNC-S009-03` y `RE-N-S004-02` hacia RE-E03; `S003-N08` hacia CE-F09; `RE-N-S019-03` y `RE-N-C005-04` hacia RE-A04. También se conserva una discrepancia localizada del auditor: en `ARTNC-S017-11` y `RE-N-S017-01`, el pasaje de 18/14 puntos está en RE-E01, aunque la nota histórica lo atribuía a RE-M02. La nota original sigue intacta y la precisión posterior se registra separadamente, sin nueva comprobación normativa externa.

**Verificación y límite.** La lectura íntegra de las valoraciones pertenece al trabajo anterior documentado. La revisión nueva confirma su identidad y examina los cambios focales; no declara una segunda auditoría semántica integral. El control reproducible comprueba correspondencia CSV/JSON, atribuciones, punteros, destinos, localizadores y hashes del manifiesto. Las relaciones anteriores se conservan; las añadidas tienen un objeto explicable. El recuento no sustituye el juicio de conservación.

## H05 — Verificación integral y reproducible de Lucid

**Estado: PENDIENTE de completar por el responsable de integración.** Esta sección no declara comprobados los mapas actuales ni una modificación remota.

La auditoría distinguió una [especificación local completa](evidence/34-intellectual-map-specification.json), una [verificación histórica declarada](evidence/39-lucid-browser-verification.json) y un [fragmento remoto incompleto](evidence/39-lucid-partial-read.json). El informe histórico no conservaba las filas crudas completas que permitirían reproducir su comparación. Metadata, especificación e informe no acreditaban por sí solos textos, padres, enlaces, render y navegación actuales.

No se deduce de esta ausencia documental que faltaran nodos, que los mapas fueran incorrectos o que la lectura anterior no ocurriera. El trabajo previo recuperado tampoco aportó una nueva exportación íntegra de etapa 06.

**Para completar este apartado:** registrar lectura íntegra de ambos documentos con fecha y versión; conservar exportación suficiente; comparar identificadores, rótulos, jerarquía y enlaces con su especificación y el corpus; documentar diferencias; inspeccionar legibilidad y organización visual; comprobar navegación pertinente y persistencia tras recarga. Deben distinguirse especificación, observación remota y juicio visual. El responsable añadirá aquí los resultados y enlaces de evidencia efectivos antes de declarar resuelto H05; repetir el conteo local no satisface la condición.

## H06 — Precisión editorial de un ejemplo musical

**Problema y fundamento.** «C sostenida» podía confundirse con do sostenido, cuando el ejemplo describe un do natural mantenido: fundamental respecto de C–E–G y quinta respecto de F–A–C. El hallazgo es terminológico, no un diagnóstico de error armónico.

**Cambio recuperado.** [CE-A06](consolidated/creative/lenguaje-composicion.md#ce-a06) y [RE-T03](consolidated/realization/02-time-sound-and-expressive-development.md#re-t03) dicen ahora «Un do natural mantenido (C)». Se conservan acordes, mecanismo de recontextualización y límites sobre emoción y juicio musical. Son exactamente dos sustituciones canónicas.

El [expediente S025](analyses/S025-music-composition.md) permanece íntegro históricamente, incluida su expresión original. La aclaración posterior queda en `S025-K02`, en las matrices JSON/CSV y en el [registro H06 recuperado](evidence/stage06-recovery/prior-local-work/art-resolution/H06-resolution.json). No se corrige retrospectivamente el material auditado.

**Verificación y límite.** Se comprobaron los dos archivos completos contra la base aplicando únicamente las sustituciones previstas y se confirmó la identidad de S025. La [revisión H06](evidence/stage06-verification/H06-review.md) explica su aceptación. No hubo composición, ejecución, escucha ni evaluación de recepción.

## Evidencia de resolución y condiciones de continuidad

El [delta recuperado](evidence/stage06-recovery/recovered-delta.json) identifica los archivos anteriores. Los registros de [interacción](evidence/stage06-recovery/prior-local-work/interaction-resolution.json) y [trazabilidad](evidence/stage06-recovery/prior-local-work/traceability-resolution.json) conservan antes/después, razones y comprobaciones históricas. Las nuevas revisiones focales de [H01/H02](evidence/stage06-verification/interaction-review.md) y [H03/H04](evidence/stage06-verification/traceability-review.md) separan recuperación, repetición mecánica y juicio actual.

Los verificadores [de preservación](evidence/stage06-verification/verify_preservation.py) y [de trazabilidad](evidence/stage06-verification/verify_traceability.py) utilizan Git y biblioteca estándar, sin depender de los espacios temporales anteriores. Sus resultados de [preservación](evidence/stage06-verification/preservation-check.json) y [trazabilidad](evidence/stage06-verification/traceability-check.json) no contienen errores en la copia examinada. Confirman integridad de la base, fuentes, contratos y auditoría; preservación de identidades; y correspondencia documental de los cambios. La cabeza local registrada por cada ejecución identifica su contexto de trabajo, no prueba publicación remota. Esa publicación requiere confirmación separada.

H01–H04 y H06 quedan aceptados con alcance documental; H05 conserva su pendiente explícito. No se infiere eficacia creativa, usabilidad o acceso operativo de estos resultados. P01–P07 siguen cerradas; P08 continúa abierta a aprobación del propietario. No se diseña la arquitectura global, no se construyen skills ni Realization Engine y Creative Behavior permanece en pausa. La siguiente continuidad debe fijar el resultado efectivo de H05, el commit remoto final y cualquier límite que permanezca.

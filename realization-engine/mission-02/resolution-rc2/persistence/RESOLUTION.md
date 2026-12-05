# MAT-01 · Escritura conservada entre pestañas

## Objeto y causa comprobada

La candidata auditada es `0d09e2304643aa68a915efd847db874b6105bddd`. El registro independiente identifica dos acciones ordinarias: seguir T-04 e incorporar las jardineras desde una segunda pestaña ya abierta. En ambos episodios A había escrito y recibido confirmación de guardado; B conservaba un `state` anterior y `save()` serializaba ese objeto completo. El texto se sustituía por vacío aunque la acción de B no afectaba a la escritura. A seguía anunciando guardado hasta recargar.

Los originales se conservan en el [expediente M3 íntegro](../audit-original/manifest.json): `VALIRIS_M3/scripts/observe_candidates.py`, `scripts/focused_followup.py`, `evidence/candidate-observation-01/results.json` y `evidence/focused-followup-02/results.json`. La segunda variante independiente también heredó el fallo; permanece como evidencia histórica, sin incorporarla a la candidata.

El [runner focal](verify.cjs) reproduce esos dos episodios con los mismos textos, viewport 1280 × 800, acciones y esperas de 250/100 ms. RC1 sirve las tres fuentes byte idénticas guardadas en `../header/rc1-sources/`. RC2 añade únicamente espera de apertura para su autoridad asíncrona. Las acciones de estos dos casos no inyectan fallos ni escrituras directas de almacenamiento. Los contracasos instrumentados están identificados individualmente.

## Corrección material

Claros continúa siendo una aplicación local de HTML, CSS y JavaScript, con las mismas historias, huellas, comparación y ensayo. El nuevo módulo [persistence.js](../../cases/claros/persistence.js) sostiene la operación; [app.js](../../cases/claros/app.js) presenta confirmación, versiones y recuperación. No hay cuenta, servicio remoto ni sincronización entre dispositivos.

| Relación | Decisión implementada |
|---|---|
| Identidad | UUID de ensayo, UUID nuevo por instancia de página y UUID por operación. Una pestaña duplicada no copia la identidad del escritor desde sessionStorage. |
| Formato y revisión | Esquema 3 separado de revisión creciente del documento y de los tokens de cada campo/referencia. |
| Autoridad | IndexedDB con transacciones `readwrite` sobre documento, revisiones y recibos. La lectura de la versión y su modificación ocurren dentro de la misma transacción. |
| Confirmación | Sólo `transaction.oncomplete` confirma guardado. El éxito de una petición individual no se presenta como confirmación de toda la transacción. Se solicita durabilidad `strict`; la alternativa de compatibilidad usa la política del navegador. |
| Alcance | Filtrar modifica el filtro; incorporar modifica referencias. Ninguna de esas operaciones incluye intención o notas. |
| Edición compatible | Intención y notas tienen tokens distintos; cambios en campos distintos se conservan juntos. |
| Edición incompatible | Una escritura contra una base ya superada crea o continúa una rama de conflicto. Se conservan ambas versiones y todas las revisiones anteriores. No se inventa una combinación textual. |
| Resolución | La persona puede recuperar una versión. La operación comprueba la base en la transacción y retira únicamente las ramas vistas: una tercera rama llegada después sigue pendiente. La versión desplazada continúa en el historial. |
| Recuperación temprana | Cada input intenta escribir una copia con clave exclusiva por UUID antes de esperar IndexedDB. El journal sólo contiene escritura propia. No es un lock ni una transacción de localStorage. |
| Replay | Recibo e historia se guardan atómicamente. Sólo después se retira la copia pendiente. Una interrupción entre commit y limpieza produce un replay idempotente. |
| Fallo | Si el journal falla, IndexedDB puede confirmar por separado. Si falla la transacción, queda el texto visible y, cuando pudo escribirse, la copia pendiente. Si fallan ambos, la interfaz no garantiza recarga y permite descargar la escritura visible. |
| Comunicación | BroadcastChannel, storage y retorno/foco actualizan vistas. La corrección no depende de recibir esas notificaciones: la transacción vuelve a consultar la autoridad. |

La especificación [IndexedDB](https://www.w3.org/TR/IndexedDB/#transaction-scheduling) describe la exclusión de escrituras con ámbitos superpuestos y las opciones de durabilidad. [Using IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB) explica por qué no debe iniciarse el primer guardado al abandonar la página. Estas fuentes fundamentan la elección de mecanismo; las pruebas propias acreditan los comportamientos concretos de Claros.

## Recuperación visible y límites honestos

La hoja incorpora «Versiones de mi escritura». La incidencia de conflicto permanece visible y el panel permite leer las versiones, recuperar una y descargar todo el historial de intención y notas. La lista se amplía progresivamente; no se eliminan revisiones para imponer un límite arbitrario. El texto vacío también es una revisión legítima.

El campo activo conserva escritura y selección durante actualizaciones ajenas. Una respuesta anterior no reemplaza input posterior pendiente. Si otra pestaña guardó algo distinto de lo que sigue visible, la indicación local nombra esa diferencia. Un conflicto informa «Versiones conservadas»; un fallo informa «Guardado sin confirmar».

El legado de esquemas 1/2 se importa una vez, dentro de la transacción de creación de identidad. La clave RC1 se conserva. Un formato anterior ilegible tampoco se reemplaza: sus bytes quedan recuperables y su aviso tiene un espacio propio, distinto del aviso de operaciones pendientes. Una copia de journal desconocida o perteneciente a otra identidad no bloquea la recuperación de las demás ni se elimina. Los originales pendientes se pueden descargar.

El almacenamiento pertenece al navegador y al origen, incluido el puerto. Borrar esos datos, cambiar de origen o perder el perfil no equivale a conservar una copia externa. `strict` es una opción solicitada al navegador, no una promesa absoluta frente a daños del dispositivo. No se afirma persistencia remota ni supervivencia cuando ambos mecanismos rechazan escritura. El historial puede alcanzar cuota: el fallo se trata sin poda silenciosa y con exportación disponible.

## Referencias, retirada y deshacer

El historial de escritura nunca almacena extractos de fuentes. Referencias y recibos tienen alcances propios. Deshacer compara el token de la referencia —incluido su estado retirado de la lista— antes de invertir la operación, para no anular una edición posterior de otra pestaña. Escribir notas después de modificar una referencia no se revierte al deshacer esa referencia.

La retirada del banco purga el extracto y aumenta una época de retirada. Un undo antiguo puede recuperar la identificación de una consulta, pero no su extracto, incluso si la fuente volvió a abrirse después. La nueva consulta explícita sigue siendo necesaria. El estado actual de fuente se consulta dentro de la transacción; su control también rechaza una base superada. El resto de relatos, consultas históricas no retiradas, comparación y exportación conservan su semántica.

## Conocimiento y utilización

No se ha añadido una nueva instrucción de concurrencia a las cinco especializaciones. El recurso de estado y recuperación ya advertía explícitamente que localStorage no ofrece compare-and-swap, que `storage` no resuelve conflictos y que IndexedDB puede proporcionar una autoridad transaccional local. El núcleo también exigía separar esquema/revisión, conservar base/identidad y deshacer por alcance.

RC1 aplicó una protección de parseo/cuota y probó recarga y recuperación dentro de una página, pero no convirtió ese conocimiento en un modelo de edición entre pestañas. El problema fue de utilización y cobertura, no la ausencia de esa distinción. El [análisis intelectual](../knowledge/MAT-01-knowledge-use.md) relaciona las fuentes, las decisiones de código y las pruebas históricas. El registro independiente M3 confirma esa misma diferencia.

## Evidencia de cierre

La [verificación final](../verification.json) fija la corrida focal vigente y la batería de regresión; identifica las cinco fuentes finales y la cobertura exacta de hashes de cada corrida. La focal y la cabecera registran las cinco; la regresión general y su complemento de interfaz registran cuatro, sin un hash individual de `persistence.css`. Conserva además las corridas intermedias, sus fallos de instrumento y los defectos de recuperación detectados y corregidos durante la resolución. Una prueba intermedia no se acredita a la fuente final sin cotejar su identidad.

La batería focal cubre los dos episodios del auditor, campos distintos, conflicto ordinario del mismo campo, escritura rápida y vacía, tercera rama durante resolución, continuación de una rama, migración simultánea, protección frente a la clave antigua, referencias simultáneas, undo obsoleto, retirada/reapertura, aborto después del éxito de una petición, cierre temprano, replay idempotente, fallo de IndexedDB, fallo de ambos mecanismos y ausencia de notificaciones. La regresión complementaria ejercita los recorridos históricos de Claros y el acceso a la recuperación.

### Reproducción

Desde `realization-engine/mission-02/`, con las dependencias opcionales instaladas y un ejecutable autorizado:

```bash
BROWSER_EXECUTABLE=/ruta/chromium node resolution-rc2/persistence/verify.cjs --baseline
BROWSER_EXECUTABLE=/ruta/chromium node resolution-rc2/persistence/verify.cjs
BROWSER_EXECUTABLE=/ruta/chromium node resolution-rc2/persistence-regression/verify.cjs
BROWSER_EXECUTABLE=/ruta/chromium node resolution-rc2/persistence-regression/verify-recovery-ui.cjs
```

Cada ejecución crea un directorio nuevo. Las observaciones pertenecen a Chromium headless local; no acreditan recepción humana, lector de pantalla físico, otro motor o colaboración remota.

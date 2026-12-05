# Claros · continuar una escritura conservada

Este ejercicio reúne **B, C y E** sobre la concepción previa de Claros. Parte de la realización RC2 exacta, la ejecuta antes de cambiarla, añade una continuación delimitada de la escritura propia y corrige una dificultad de foco observada en ese recorrido nuevo. La aplicación final se abre en [index.html](index.html).

Son estudio, realización y autoverificación de la integración. La ampliación responde a un **briefing de ejercicio aprobado durante esta misión**, no a investigación con vecinos ni a una necesidad real atribuida al propietario del producto. No se presenta como auditoría independiente, nueva concepción de Claros o reapertura de hallazgos cerrados de RC2.

## La concepción que se continúa

Las fuentes completas, disponibles desde la raíz de la distribución, son:

- `collection/evidence/exercises/E02-representation-response.md`.
- `collection/evidence/exercises/E05-continuity-context.md`.
- `realization-engine/mission-02/cases/claros/CASE.md` y sus cinco archivos de aplicación.

E02 concibe un paisaje de trabajos relatados y ensayos privados. Una huella relaciona una herramienta con un uso contado; no representa geografía, propiedad, disponibilidad ni préstamo. La herramienta, el episodio y el ensayo tienen identidades distintas. Comparar conserva la información que falta en cada relato. Mirar puede ser una actividad completa: no obliga a preparar nada. La dirección sensible propone una mesa recordada, con papeles e impresiones, títulos precisos y quietud disponible.

E05 adopta esa dirección **dentro de un escenario ficticio** y deja pendiente cómo retomar un ensayo cuando cambia o se retira la fuente. La realización RC2 ya desarrolla esa continuidad: distingue consulta anterior, estado actual y palabras propias. El ejercicio actual no se atribuye ese trabajo previo.

Se leyeron los tres documentos íntegros, el puente y los recursos de realización pertinentes antes de intervenir. [sources-contributions.json](sources-contributions.json) registra rutas canónicas, bytes, SHA-256, lectura y contribución. Las frases históricas de E02/E05 sobre una concepción aún no implementada describen sus revisiones originales; la implementación RC2 es un estado posterior expresamente identificado.

## B · materialización existente, observada de nuevo

Se tomaron cinco archivos de `realization-engine/mission-02/cases/claros/` en `558b1c7ec45a7c4ed9dc1b2c8a5f61851ed58e38`. La [instantánea inicial](evidence/before-source.json) conserva sus hashes y [before-source](evidence/before-source/index.html) sus bytes completos. Esta es reutilización explícita de una realización existente y ejecución nueva; no se presenta como una implementación escrita desde cero durante B.

El [instrumento B](scripts/observe-before.cjs) recorre controles reales: contempla el paisaje, compara banco y jardineras, lleva ambos a un ensayo, escribe intención y notas, recarga, cambia la fuente a su versión corregida y descarga el historial personal. La comparación conserva la sujeción no relatada; la consulta histórica sigue en versión 1 aunque la fuente muestre versión 2; las palabras propias sobreviven. No apareció un defecto significativo que justificara alterar el canon.

El [resultado B](evidence/before-run/results.json) contiene **9 comprobaciones favorables**, entorno y límites. Se conservan [captura amplia](evidence/before-run/desktop.png), [captura de 320 px](evidence/before-run/narrow.png), [traza](evidence/before-run/trace.zip), [ciclo de ejecución y cierre](evidence/before-run/lifecycle.json) y el [JSON realmente descargado](evidence/before-run/claros-versiones-escritura.json). Ese mismo archivo es la entrada de C; no se sustituyó por un fixture que imitara una exportación.

## C · perfeccionamiento con una necesidad explícita de ejercicio

La observación encontró una capacidad existente útil: descargar todas las versiones personales, sin extractos automáticos de las fuentes. También constató su alcance: la aplicación no ofrecía abrir ese archivo para continuar desde él. La falta de un importador **no se clasifica como defecto de RC2**. El briefing nuevo pide poder abrir esa copia en otro contexto local y elegir una sola intención o unas notas para continuar el ensayo actual.

La virtud que se protege es concreta: historia consultada, relato actual y escritura propia siguen separados, mientras el paisaje permite contemplar y comparar. El cambio entra dentro de «Versiones de mi escritura», en la hoja existente. No reorganiza el paisaje ni su dirección artística. `app.js`, `style.css` y `persistence.css` mantienen exactamente los bytes originales.

### Decisiones materiales

| Relación | Decisión realizada | Consecuencia comprobable |
|---|---|---|
| Leer y adoptar son actos distintos | Elegir un archivo abre una vista transitoria; cada versión tiene su botón para traer sólo ese campo. | Abrir o cerrar la copia deja el documento persistido idéntico. |
| La copia no es la autoridad del ensayo actual | Se leen intención/notas; no se importan identidad de ensayo, referencias ni condición de fuentes. | Una referencia retirada continúa retirada, incluso después de elegir escritura de una copia anterior. |
| Continuar no debe borrar el trabajo actual | La elección usa `writeField` y la transacción/historial originales. | El texto previo queda en el historial; el texto elegido es una nueva revisión del ensayo actual. |
| Una actualización concurrente cambia la situación | La operación conserva la base de edición; no resuelve ramas pendientes por el hecho de venir de un archivo. | Una edición concurrente y las ramas de texto se conservan para revisión. |
| Un archivo desconocido no autoriza una migración inventada | Se valida el conjunto antes de mostrarlo; formato desconocido, identidad mezclada o IDs duplicados no se aplican parcialmente. | El ensayo no cambia y el archivo original permanece fuera del almacenamiento de la aplicación. |
| Una lectura tardía no debe reemplazar la copia elegida después | La lectura conserva una generación propia. | Sólo la selección de archivo vigente puede producir la vista previa. Este mecanismo está implementado; la carrera de lectura no se ensayó específicamente. |
| El texto importado no es marcado ejecutable | La vista usa `textContent` mediante los constructores originales. | Una etiqueta con manejador queda como texto literal, sin crear imagen ni ejecutar el contenido. |
| La copia del ejercicio puede convivir con Claros canónico | Se aíslan los cuatro nombres de IndexedDB, diario, legado y señal. | Dos páginas del mismo origen mantienen ensayos distintos. |

El archivo se limita a 8 × 1024 × 1024 bytes para esta muestra y la vista presenta doce versiones por tramo. Abrir la copia no conserva todo el archivo dentro del nuevo ensayo. El nombre y fecha del archivo se muestran durante la lectura; la revisión elegida pasa a ser escritura local. Tras recargar, permanece esa escritura y desaparece la vista del archivo. Para revisar sus demás versiones, se vuelve a abrir la copia original. No se promete una restauración completa de identidad, historial importado o fuentes.

El [diff C](evidence/change-C.diff) delimita la intervención: módulo y estilo nuevos, una sección en la hoja y nombres de almacenamiento aislados. La [instantánea C](evidence/refinement-source.json) y los [archivos de C](evidence/refinement-source/index.html) se conservan antes de E. El núcleo transaccional original no se reescribió.

### Fuentes que cambiaron decisiones

| Responsabilidad seleccionada para C | Lectura próxima | Contribución concreta |
|---|---|---|
| Diagnóstico y perfeccionamiento | `references/material-judgment.md` | Observar el estado anterior y desarrollar una capacidad positiva sin inventar una avería; conservar comparación, carácter y distinción de fuentes. |
| Ingeniería de realización | `references/state-and-recovery.md` | Separar archivo, identidad actual y proyección; rechazar formatos no comprendidos; reutilizar base/transacción; declarar el guardado no confirmado. |
| Interacción y acceso | `references/operations-and-continuity.md` | Separar lectura de compromiso, definir el alcance de un campo y conservar continuación y recuperación. |

Los tres núcleos están bajo `realization-engine/mission-02/skills/`. El puente Creative↔Realization conserva la autoridad del escenario y permite desarrollar este detalle dentro del briefing concedido. No se activaron siete capacidades Creative para volver a concebir un producto que ya tenía dirección.

El [resultado C](evidence/refinement-run/results.json) reúne **17 comprobaciones favorables** y conserva una observación que dio lugar a E. Están disponibles la [vista previa amplia](evidence/refinement-run/preview-desktop.png), la [vista de 320 px](evidence/refinement-run/preview-narrow.png), la [traza](evidence/refinement-run/trace.zip) y el [ciclo de ejecución](evidence/refinement-run/lifecycle.json).

## E · una intervención local de interacción

En C, el botón de adopción llevó el foco al campo de notas, siguiendo el patrón existente `focus({preventScroll: true})`. El campo quedó fuera de la vista. Esto se observó en la aplicación nueva: `activeElement` era `notes`, pero su borde superior estaba a **−1799,5 px** en un viewport de 900 px. La [captura previa](evidence/refinement-run/after-choice-viewport.png) muestra que la página seguía presentando el archivo, aunque el siguiente lugar de escritura ya era otro.

La relación por realizar era clara y suficiente para **una sola especialización: Interacción y acceso**. Su recurso `references/access-and-input.md`, «Construir una trayectoria de foco», exige que el destino se vea en contexto. No hacía falta cambiar concepción, estado, tipografía o fuentes ni añadir otra capacidad.

El [diff E](evidence/change-E.diff) contiene una línea de producto: después del foco, el campo se lleva al centro de la vista mediante `scrollIntoView`, sin animación. La elección ya expresaba continuar la escritura, por lo que hacer visible su destino acompaña esa misma acción.

Tras el ajuste, el campo quedó entre **388,5 y 531,9 px** en el viewport de 900 px. En la comprobación de teclado a 320 px, Enter activó el mismo botón y el campo quedó entre **388,2 y 531,5 px**. Se conservan [captura amplia posterior](evidence/local-adjustment-run/after-choice-viewport.png) y [captura estrecha posterior](evidence/local-adjustment-run/after-choice-narrow-viewport.png).

El [resultado E](evidence/local-adjustment-run/results.json) da **19 comprobaciones favorables** al añadir las dos de presencia del foco. El recorrido denominado [final-run](evidence/final-run/results.json) registró esos 19 puntos con el instrumento adaptado a la distribución y una rama pendiente adicional en el ensayo de concurrencia. Una revisión cruzada encontró una insuficiencia concreta en la preparación de ese último recorrido, descrita y cerrada a continuación. Sus resultados y capturas se conservan intactos. No cambió ningún archivo de producto entre esos dos recorridos ni en el cierre posterior; sus hashes son idénticos. El [estado final](evidence/final-source.json) permite relacionar la evidencia con los bytes entregados.

Que E seleccione una responsabilidad no significa que el agente ignorara todo lo demás: había leído las cinco capacidades Realization durante el estudio de integración. El registro distingue esa lectura previa de la contribución efectivamente movilizada en este cambio. No es un experimento de contexto vacío ni una demostración de activación nativa.

## Cierre de la reserva de evidencia tras revisión cruzada

La revisión de la traza y captura de `final-run` encontró que la nota previa pretendida no había quedado en Notas: el campo estaba vacío y ambas frases aparecían concatenadas en Intención. La aserción que buscaba `initial.notes` en el historial encontraba, por tanto, un valor vacío. Ese recorrido conserva sus otras observaciones, pero no demuestra por sí solo la recuperación de la nota previa no vacía que se quería preparar. Las trazas anteriores de C y E sí contenían los dos campos correctos; la anomalía de preparación no acredita una pérdida causada por el importador.

Se reforzó exclusivamente el instrumento. Antes de escribir espera que termine la incorporación de referencias, observa el evento `close` del diálogo ya procesado y comprueba el foco en Intención. No presupone que `open=false` signifique que terminó el retorno de foco y no usa una demora arbitraria. Después de cada escritura exige valores literales tanto en DOM como en el documento persistido.

El [nuevo recorrido focalizado](evidence/post-review-focused-run/results.json) completó **8 comprobaciones favorables** sobre los mismos siete archivos de producto. No repitió las pruebas de archivos inválidos, concurrencia, cuota o anchuras ya cubiertas. Sus precondiciones fueron:

| Campo | Valor literal comprobado en pantalla y guardado antes de adoptar |
|---|---|
| Intención | Averiguar qué puedo conservar de mi macetero |
| Notas | Ya he medido mi espacio. Esta nota debe poder recuperarse. |

La apertura del archivo dejó ese documento idéntico. Elegir la versión importada añadió **exactamente una revisión de Notas** y una revisión al documento. La cabeza de Intención, la identidad del ensayo, sus referencias y el estado de retirada no cambiaron. Todas las revisiones anteriores conservaron sus registros exactos, incluida la nota previa no vacía. Tras recargar, esa nota seguía disponible en el historial visible. El campo adoptado tenía el foco y quedó completamente dentro de la vista, entre 388,5 y 531,9 px del viewport de 900 px.

Se conservan [documento anterior](evidence/post-review-focused-run/before-document.json), [documento posterior](evidence/post-review-focused-run/after-document.json), [historial anterior](evidence/post-review-focused-run/before-history.json), [historial posterior](evidence/post-review-focused-run/after-history.json), [preparación visible](evidence/post-review-focused-run/prepared-writing.png), [adopción y foco](evidence/post-review-focused-run/after-choice-viewport.png), [nota previa en el historial](evidence/post-review-focused-run/exact-previous-note-in-history.png), [traza](evidence/post-review-focused-run/trace.zip) e [instrumento ejecutado](evidence/post-review-focused-run/executed-instrument.cjs). Las tres capturas del cierre se inspeccionaron visualmente.

El informe registra además los hashes de los ocho archivos de `final-run` y comprueba que permanecen intactos. **La reserva de preparación queda cerrada por esta evidencia posterior**, sin modificar producto ni atribuir causalidad probada al comportamiento original del diálogo. Permanecen las reservas de navegador, accesibilidad y recepción humana.

## Qué se comprobó y con qué límites

Los recorridos abren el JSON mediante el control de archivo y eligen versiones mediante botones reales. Se prueba el documento persistido, la vista, el historial y el resultado después de recargar. El ensayo final incluye entrada desconocida, JSON mal formado, identidades mezcladas, IDs duplicados, campo no admitido, límite de tamaño, texto con marcado inerte y cierre sin escritura.

La concurrencia es una preparación **sintética y declarada**: un segundo `ClarosStore` escribe en el límite de `submit`, después de haberse capturado la base de la adopción. El ensayo final conserva tanto una rama pendiente previa como la edición concurrente y la versión importada. La negativa de persistencia también se inyecta en ese límite; se comprueba que la escritura siga visible y que la interfaz no diga que está guardada. No se presenta ninguna de estas preparaciones como fallo observado en un uso natural.

Las ejecuciones usaron Node **24.22.3**, Playwright **1.62.1** y Chromium **158.0.8127.0** headless. El ejecutable `/tmp/chromium` se obtuvo mediante el preparador canónico ya disponible. El helper original abre servidor loopback y navegador y registra su cierre. Los informes indican versiones, hashes, URL efímera y estado de limpieza. Las capturas B, C y E fueron inspeccionadas materialmente; no se dedujo calidad visual sólo del DOM.

Estas observaciones no prueban recepción humana, comprensión vecinal, accesibilidad integral, funcionamiento con lectores de pantalla, hardware físico ni otros motores de navegador. No se amplía la cobertura histórica de RC2, no se levantan sus reservas y no se atribuye superioridad general al sistema. La selección de archivos y la lectura de fundamentos tampoco prueban eficacia de una skill por sí solas.

## Reproducir

La aplicación es HTML, CSS y JavaScript nativos. Se sirve la distribución en un origen HTTP local y se abre `examples/claros-continuidad/`. Los instrumentos usan el helper y las dependencias opcionales canónicas de `realization-engine/mission-02/`; no necesitan copias de esas dependencias dentro del ejemplo.

En un entorno Linux compatible, las instrucciones canónicas permiten instalar las dependencias fijadas y preparar el ejecutable:

```bash
npm --prefix realization-engine/mission-02 ci
node realization-engine/mission-02/scripts/prepare-browser.cjs
```

Se fija `BROWSER_EXECUTABLE` a la ruta exacta que devuelve el preparador. También puede utilizarse el Chromium gestionado por Playwright cuando esté instalado; el helper no oculta un fallo del ejecutable seleccionado sustituyéndolo silenciosamente. Desde la raíz de la distribución:

```bash
node examples/claros-continuidad/scripts/observe-before.cjs replay-B-01
CLAROS_SOURCE_STAGE=C node examples/claros-continuidad/scripts/verify-continuity.cjs replay-C-01
REQUIRE_VISIBLE_ADOPTION=1 node examples/claros-continuidad/scripts/verify-continuity.cjs replay-CE-01
CLAROS_SCOPE=focused REQUIRE_VISIBLE_ADOPTION=1 node examples/claros-continuidad/scripts/verify-continuity.cjs replay-evidence-01
```

En el repositorio de desarrollo, las mismas rutas empiezan por `integration/01/examples/` en lugar de `examples/`. Los instrumentos reconocen ambas disposiciones. Cada ejecución exige un nombre de salida nuevo y escribe debajo de `evidence/`; no sobrescribe pruebas previas. B sirve siempre `before-source`, aunque la aplicación principal haya avanzado. `CLAROS_SOURCE_STAGE=C` sirve la instantánea anterior a E. `CLAROS_SCOPE=focused` limita la ejecución a la preparación literal y continuidad necesarias para el cierre posterior. El instrumento congelado junto a C documenta la ejecución histórica; para repetir se usa el instrumento actual de `scripts/`.

## Continuidad y preservación

El siguiente trabajo útil, si el ejercicio se quisiera convertir en producto, sería observar con personas si la distinción entre abrir una copia y adoptar una versión se comprende, y probar las modalidades y navegadores que se pretendan sostener. Este ejercicio no autoriza ni promete sincronización, cuentas, préstamo, publicación o importación completa de ensayos.

La [comprobación de entradas canónicas](evidence/canonical-input-preservation.json) contrasta las dos concepciones, `CASE.md` y los cinco archivos de aplicación con el commit de origen: **8 coincidencias exactas**. Los originales permanecen separados de este ejemplo. La entrada integrada se consultó al cerrar el trabajo para situar las responsabilidades y los límites; no se atribuye retrospectivamente a esa consulta la selección inicial de fuentes.

El caso conserva en un único lugar concepción, decisión del ejercicio, intervención, contribución de lecturas, antes/después, instrumentos y evidencia. Para volver al conjunto: [índice de ejemplos](../index.html).

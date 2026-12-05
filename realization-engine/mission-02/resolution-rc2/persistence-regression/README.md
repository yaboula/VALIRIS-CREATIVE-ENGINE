# Claros RC2 · Regresión y recuperación desde la interfaz

**Resultado sobre las fuentes finales: 32 grupos de comprobación de regresión y 5 contracasos de recuperación desde la interfaz, todos satisfactorios.** Documento, controles, descargas y recarga se observaron en Chromium. Los hashes de `app.js`, `persistence.js`, `index.html` y `style.css` coinciden antes y después de ambas ejecuciones. No se reutiliza el resultado de RC1 para atribuirlo a RC2.

Este trabajo es una revisión interna del constructor. Complementa la reproducción de los episodios del auditor y la matriz de concurrencia de [MAT-01](../persistence/); no sustituye la comprobación independiente de cierre. La [síntesis estructurada](execution-summary.json) identifica resultados, fuentes, procedencia y estatuto de cada intento. El [índice de artefactos finales](closure-index.json) permite seleccionar y comprobar los archivos necesarios para el expediente reducido.

## Ejecuciones que sostienen el resultado

| Instrumento | Ejecución final | Resultado y alcance |
|---|---|---|
| [Regresión](verify.cjs) | [run-2026-12-05T08-36-37-208Z](run-2026-12-05T08-36-37-208Z/verification.json) | 32 grupos satisfactorios; cinco estados examinados con axe; ningún error de JavaScript, consola ni red registrado. |
| [Recuperación desde la interfaz](verify-recovery-ui.cjs) | [recovery-ui-2026-12-05T08-36-37-297Z](recovery-ui-2026-12-05T08-36-37-297Z/verification.json) | Cinco contracasos satisfactorios; los fallos de transacción y lectura se provocan sólo dentro de contextos aislados con datos ficticios. |
| [Sonda de envelopes de recuperación](probe-recovery-envelope.cjs) | [recovery-envelope-after.json](recovery-envelope-after.json) | Dos casos satisfactorios del método original `recover()`, con `localStorage` simulado y frontera `submit` controlada. Comprueba aislamiento de errores y validación; no ejecuta IndexedDB ni la interfaz. El hash de persistencia coincide con la fuente final. |

Ambos runners de navegador usan [el ciclo de observación común](../../scripts/browser.cjs). Sus `lifecycle.json` registran el ejecutable autorizado, entorno, cierre del navegador y cierre del servidor, sin errores de limpieza. En esta ejecución: Node 24.22.3, Playwright 1.62.1, Chromium 158.0.8127.0, `BROWSER_EXECUTABLE=/tmp/chromium`. Esa ruta es configuración de la ejecución, no una ruta fija del runner. Los mecanismos alternativos se documentan en [TI-01](../instruments/TI-01.md).

| Fuente final | SHA-256 |
|---|---|
| `app.js` | `31c79c45044c0bb59f1e8b94cd65cf7c65fa35d8df8dd1e5276ac03a8805f27e` |
| `persistence.js` | `3031962c76c913a08f332a6474683c4bae5987e48621d1e885d6d1d9eda5ad06` |
| `index.html` | `f30c3f7f07a387f393ee819ec11a975697000d887b9c939dfa6151b61afc5273` |
| `style.css` | `5cea3980f90ad3fd5974b6a81a7035c450cb622e965d758a64ffdb14bc0b0484` |

Cada ejecución conserva copias exactas de esas fuentes y de su propio runner. Las capturas, exportaciones y trazas pertenecen a esas ejecuciones. La traza principal recorre escritorio; los casos posteriores tienen sus aserciones y exportaciones específicas. No se presenta la traza principal como registro de cada contexto de la batería.

## Qué conserva la regresión

Se adaptaron los 26 grupos del [runner histórico de Claros](../../evidence/claros/recovered-run/verify-recovered.cjs), conservado íntegro en RC1. La adaptación espera a que se abra la autoridad de almacenamiento y a la finalización visible de las operaciones; consulta el documento real `documents/essay` de IndexedDB. No usa la antigua clave de `localStorage` como prueba de guardado de RC2.

| Grupos de la ejecución final | Relación comprobada |
|---|---|
| 1 y 32 | Identidad de fuentes y estabilidad durante la ejecución; ausencia de errores registrados. |
| 2–7 | Paisaje, huellas T-04, identidad de aguja genérica, exploración sin incorporación involuntaria, comparación y elección explícita e idempotente, retorno por teclado y conservación de campo, texto y selección. |
| 8–14 | Recarga, escritura propia, referencias históricas, corrección de fuente sin sustitución implícita de consulta, vincular/deshacer/mantener, estado sin comprobar, retirada, exportación, reapertura y salida/retorno al mismo origen. |
| 15–19 | Recorridos a 390 y 320 CSS px, términos de la comparación, ensayo largo y elección/revisión en emulación móvil. Estas comprobaciones usan el espaciado ordinario; MAT-02 tiene su evidencia específica de espaciado aumentado. |
| 20–25 | JSON anterior inválido, fallo de escritura en `localStorage` con IndexedDB operativo, esquema 1, formato futuro 99, vaciado de la última nota con recarga inmediata y restricción de incorporación de fuente retirada. |
| 26–31, añadidos | Esquema 2 e identidad tras migración; recuperación de una nota por teclado; paginación sin eliminación de versiones; historial y descarga de escritura propia después de retirada; journal válido junto a entradas dañadas o de otra identidad; acceso persistente a una copia ilegible después de una edición válida. |

Tres expectativas históricas cambian de manera deliberada porque cambia el mecanismo. La prueba de identidad ahora vincula cada resultado a las fuentes de RC2, conservando las evidencias de RC1 como históricas. Impedir `localStorage.setItem` ya no debe impedir confirmar una transacción IndexedDB lograda: la batería lo comprueba y recarga la escritura. El fallo real de transacción se comprueba por separado y mantiene la señal «Guardado sin confirmar». Ante un formato anterior desconocido, RC2 permite continuar en un documento nuevo y separado, manteniendo el original descargable; no reemplaza sus bytes mediante la escritura nueva. La prueba histórica de reemplazo explícito se adapta a esa política de conservación.

## Recuperación comprensible y practicable

La apertura del historial y la adopción de una versión se ejecutaron con teclado. Después de elegir una nota anterior, el foco vuelve al campo de notas; la intención no cambia y la nota posterior sigue en el historial y en su descarga. La [captura del historial restaurado](run-2026-12-05T08-36-37-208Z/history-restored.png), revisada visualmente, muestra ambos textos, el campo de cada versión, fecha, acción, contador y explicación del alcance local. Las versiones vacías aparecen como «Texto vacío» y pueden elegirse. Ver más versiones amplía la lista de 12 a 14 en el caso observado, sin eliminar las anteriores.

Las versiones descargadas contienen intención y notas. La prueba de retirada confirma que el historial no introduce extractos de la fuente y que el contenido retirado no reaparece en referencia o recarga. Esta afirmación se refiere al almacenamiento de las referencias por la aplicación: no se interpreta ni borra un texto que la persona haya escrito voluntariamente dentro de sus propias notas.

La [combinación de originales ilegibles](recovery-ui-2026-12-05T08-36-37-297Z/combined-unread-warning.png), también revisada visualmente, mantiene simultáneamente la explicación de copias pendientes y la del guardado anterior, con acciones de descarga diferenciadas. Sus archivos descargados se comparan byte a byte con las fixtures. Escribir algo nuevo y reintentar no suprime ninguno de esos accesos mientras siga siendo aplicable.

| Contracaso | Observación final |
|---|---|
| RUI-01 | Un esquema legado 99 y un journal que no es JSON muestran ambos originales descargables al abrir. |
| RUI-02 | Reintentar con la copia de journal todavía ilegible conserva también el acceso al legado. |
| RUI-03 | Después de reparar deliberadamente la fixture del journal, el reintento completado mantiene el acceso al legado que sigue archivado y no cambia su contenido. |
| RUI-04 | Un fallo de transacción inyectado deja la escritura sin confirmar. Cuando cesa, el botón de reintento confirma la operación y la recarga la recupera. |
| RUI-05 | Un fallo de lectura del historial se explica. La descarga de escritura visible sigue funcionando. Cuando cesa el fallo, reintentar vuelve a abrir las versiones. |

La lectura visual no convierte estas capturas en una auditoría de accesibilidad completa. Axe 4.14.1 no registró violaciones automáticas en cinco estados, pero dejó `color-contrast` incompleto en cuatro. No se ha eliminado esa reserva ni se afirma evaluación con lector de pantalla o participantes.

## Intentos y correcciones durante la verificación

Se conservan los intentos previos con su resultado original; ninguno cuenta como ejecución final.

| Intento | Resultado original | Interpretación |
|---|---|---|
| [08:33:11](run-2026-12-05T08-33-11-618Z/verification.json) | Interrumpido después de cinco grupos. | Defecto del runner adaptado: intentaba enfocar y activar la comparación antes de que terminara el cambio asíncrono de huella. Se añadieron esperas al estado visible y al diálogo abierto. No acredita un defecto de la aplicación. |
| [08:33:52](run-2026-12-05T08-33-52-483Z/verification.json) | 30 grupos satisfactorios; falla el siguiente. | Defecto observado de la aplicación durante la resolución: una copia de journal ilegible perdía su aviso y descarga visible después de guardar otra edición. Los bytes seguían almacenados. Se corrigió la condición de limpieza del aviso para conservar las incidencias de recuperación. El grupo 31 pasa sobre la fuente final. |
| [08:35:27](run-2026-12-05T08-35-27-620Z/verification.json) | 32 grupos satisfactorios. | Verificación intermedia de esa corrección. La separación posterior de los avisos de legado y operaciones motivó repetir la batería sobre los archivos definitivos. |

La posible desaparición del acceso al legado al reintentar se identificó por lectura del código y se corrigió antes de ejecutar la combinación. Por ello no se afirma reproducción previa de ese defecto: RUI-01 a RUI-03 son comprobaciones del código corregido. El borrador inicial de persistencia preservado en `review-sources/persistence-initial.js.txt` pertenece a la revisión de construcción, contiene un cierre de clase incompleto y no es una fuente de RC1 ni de la candidata final.

## Reproducción y límites

Desde la raíz del repositorio, con las dependencias de `mission-02` instaladas y un navegador disponible por el resolver documentado:

```bash
node realization-engine/mission-02/resolution-rc2/persistence-regression/verify.cjs
node realization-engine/mission-02/resolution-rc2/persistence-regression/verify-recovery-ui.cjs
node realization-engine/mission-02/resolution-rc2/persistence-regression/probe-recovery-envelope.cjs
```

Cada runner de navegador crea un directorio nuevo. No sobrescribe resultados anteriores. Puede elegirse un ejecutable con `BROWSER_EXECUTABLE` según la política del entorno. Las pruebas utilizan contextos nuevos y no manipulan datos reales de personas.

El historial y el journal pertenecen al navegador y al origen. Borrar los datos del sitio puede eliminarlos. Una descarga permite conservar una copia externa, pero una operación cuya persistencia no ha sido confirmada no adquiere por ello garantía de recarga. Las revisiones no se podan; la retención consume almacenamiento y las pruebas de fallo inducido no acreditan una duración ilimitada ni un volumen de uso prolongado. No se ensayan aquí fallos físicos del disco, corte de energía o terminación forzada del proceso completo.

Las pruebas con varios escritores y la resolución condicional de ramas se documentan en [la matriz de persistencia](../persistence/). El [contraste de diseño](../knowledge/MAT-01-design-review.md) conserva contracasos propuestos, sin convertir su mera enumeración en resultados ejecutados. La activación nativa, la eficacia comparativa y las limitaciones audiovisuales permanecen fuera del alcance de esta evidencia.

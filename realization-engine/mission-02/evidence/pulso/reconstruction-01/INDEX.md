# Evidencia de PULSO — reconstrucción 01

Esta carpeta acredita la nueva realización. Los PNG históricos situados fuera de ella pertenecen a la revisión anterior y no aportan resultados de prueba a la reconstrucción. No se han reescrito ni recortado los originales aquí referidos.

## Selección principal

| Registro | Alcance y estado |
| --- | --- |
| [native-manifest.json](native-manifest.json) | Cinco fuentes nativas finales, bytes y SHA-256. `initial-state.js` es exacto recuperado; las otras cuatro son nuevas. |
| [verify-05/results.json](verify-05/results.json) y [log](verify-05.log) | Batería nueva de 12 grupos aprobados. Última batería completa antes del ajuste exclusivo de color del foco. Incluye hashes, runtime, medidas, retarget, arranques y clasificación de eventos. |
| [verify-05/interaction-trace.zip](verify-05/interaction-trace.zip) | Traza original canónica del recorrido principal, desde las relaciones hasta movimiento reducido/axe. **No cubre todos los fixtures posteriores** de persistencia, otra pestaña, móvil y bootstrap: éstos tienen JSON/capturas. |
| [render-final/capture.json](render-final/capture.json) | Smoke +12/adoptar/deshacer y tres anchos, antes del ajuste exclusivo del foco. No había foco de timeline en estas capturas. |
| [desktop](render-final/desktop.png), [390 px](render-final/mobile.png), [320 px](render-final/narrow.png) | PNG originales observados con `view_image`. |
| [focus-after/results.json](focus-after/results.json), [1440](focus-after/timeline-1440.png), [320](focus-after/timeline-320.png) | Verificación posterior y acotada del último CSS: teclado, rectángulos, píxel original y contraste del foco. Hashes finales; ambas capturas observadas. |
| [focus-after/style.patch](focus-after/style.patch) | Diferencia exacta de la única regla añadida tras verify-05. |
| [spacing-current-clean/results.json](spacing-current-clean/results.json), [390](spacing-current-clean/spacing-390.png), [320](spacing-current-clean/spacing-320.png) | Presentación completa del espaciado en páginas limpias con las cinco fuentes finales; capturas observadas. |
| [spacing-paint-probe/results.json](spacing-paint-probe/results.json) y [comparación](spacing-paint-probe/comparison.json) | Diagnóstico acotado de una captura parcial anterior; no se reprodujo la omisión ni se modificó producción. |
| [binary-manifest.json](binary-manifest.json) | PNG/ZIP actuales de evidence/pulso deduplicados por contenido, con rutas, bytes, SHA-256 y Git blob SHA-1 para publicación. |
| [CASE.md](../../../cases/pulso/CASE.md) | Procedencia, decisiones, capacidades, fuentes de oficio, observación y límites. |

## Estados y acceso

`verify-05/preview-w.png` y `incompatible-cause.png` muestran separación entre prueba y adopción, conservación de w y rechazo de un total incompatible. `future-schema.png`, `corrupt-json.png` y `storage-denied.png` muestran memoria/copia local diferenciadas y recuperación explícita; las cinco imágenes se observaron.

`score-00.png`, `score-02.png`, `score-04.png`, `score-06.png` y `score-reduced.png` fueron observadas como hitos estáticos. `motion-samples.json` conserva muestras de ejecución. Esto no acredita percepción temporal continua. La traza no se presenta como un vídeo visto.

`axe-desktop.json` y `axe-mobile.json` conservan resultados completos: cero violaciones notificadas, treinta reglas aprobadas y dos categorías incompletas (`color-contrast`, `label-content-name-mismatch`) en cada estado. No son un certificado integral. `mobile-timeline-focus.png` documenta el contorno previo, luego sustituido por la comprobación específica de `focus-after/`.

`verify-05/text-spacing-390.png` conserva una **anomalía observada de pintado parcial**: faltan textos aunque el ancho sea correcto. No se usa como prueba completa de legibilidad. `text-spacing-320.png` se observó completo. El diagnóstico `spacing-after/` mostró reflujo correcto; las imágenes seleccionadas del estado final son `spacing-current-clean/spacing-390.png` y `spacing-320.png`, ambas observadas. La medición de la batería compara contra el ancho solicitado, no contra `innerWidth`.

## Antes/después y clasificación de incidentes

| Registro original conservado | Qué ocurrió | Resolución |
| --- | --- | --- |
| `render-01/`, `render-02/` | Etiquetas sobrepuestas a motivos y anotación superior a 320 px en la primera captura. | Respaldo cromático de las etiquetas y ajuste de la anotación. Los renders posteriores muestran el cambio. |
| `verify-01/`, `verify-01.log` | Expectativa demasiado estricta de T1080 para una coordenada fraccionaria de ratón entregada como entero. | Defecto del ensayo; tolerancia espacial/unidad declarada, prueba exacta por campo y teclado conservada. |
| `verify-02/`, `gesture-before/` | `pointercancel` sintético seguido de mouseup real produjo un clic; no demostraba cancelación nativa del navegador. | Se separó fixture DOM de entrada real. No se atribuye al navegador un contrato incumplido por ese fixture. |
| `gesture-escape-before/`, `gesture-escape-after/` | Escape real restauraba la prueba pero el clic de liberación generaba T1043; ambos directorios conservan app.js, eventos y captura. | Defecto de aplicación. La regla sólo acepta clics que comenzaron en ella. Antes: request null→1043; después: null→null. |
| `verify-03/`, `verify-03.log`, `motion-preference-probe.json`, `motion-preference-deferred.json` | Lectura inmediata del modelo/MQL y lectura diferida produjeron observaciones distintas de entrega del evento en este runtime. | Cambio del ensayo: esperar el estado DOM del control. No hubo parche de aplicación. La captura genérica `verify-03/failure.png` es de la página principal, no del fixture de media; no usarla como evidencia visual de ese incidente. |
| `verify-04/`, `verify-04.log`, `spacing-before/` | La batería escribió «passed», pero su comprobación de espaciado era un falso positivo. Captura de 492 px para viewport 390; sonda de 407 px para 320. | Defecto de aplicación y de medición. No usar verify-04 como resultado final. Conservar su salida sin reescribirla permite auditar el hallazgo. |
| `spacing-after/`, `verify-05/` | Título y controles con reflujo; medidas estrictas 390/320. | Defecto material y ensayo corregidos. Código CSS anterior y posterior archivado en las sondas. |
| `verify-05/text-spacing-390.png`, `spacing-paint-probe/`, `spacing-current-clean/` | Captura parcial de texto, pese a geometría correcta. La sonda posterior registra DOM/estilos/rectángulos correctos, título y párrafos presentes en captura inmediata, 2 rAF y 150 ms; páginas limpias finales completas. | Origen de la omisión no aislado, no reproducido. Se conserva la anomalía; no hubo parche ni atribución causal al navegador. |
| `focus-before/`, `verify-05/score-00.png` | Contorno nativo gris sobre coral, contraste de píxeles 1,074:1; separación correcta pero poca visibilidad. | Regla de color localizada y verificación posterior 5,891:1 en `focus-after/`. |

Las trazas `verify-03/interaction-trace.zip` y `verify-04/interaction-trace.zip` repiten el recorrido principal y son **redundantes para la selección de publicación**. Los fallos posteriores se conservan en sus JSON, logs, PNG y sondas, no en esos ZIP, cuya captura había finalizado antes. Se trasladaron sin alterar bytes a `dist/noncanonical-pulso/` y no se publican ni se incluyen en el paquete. La traza principal seleccionada es verify-05. Las trazas tempranas verify-01/02 contienen interrupciones del recorrido y se identifican como fallidas.

## Reproducción y alcance

Los scripts están en `cases/pulso/`: `capture-reconstruction.cjs`, `verify-reconstruction.cjs`, `verify-focus-reconstruction.cjs`, `probe-gesture-cancel.cjs`, `probe-motion-preference.cjs`, `probe-text-spacing.cjs` y `probe-spacing-paint.cjs`. Sirven la aplicación y lanzan Playwright en el mismo proceso Node. Cada corrida necesita un nombre nuevo. Los probes guardan las condiciones reales o sintéticas; no deben mezclarse sus atribuciones.

La batería verifica lógica y proyección en Chromium local; las capturas se observan por separado. Sin pruebas de dispositivo físico, lector de pantalla, red de usuario ni medidas de rendimiento de campo. La integración entre las dos aplicaciones pertenece al expediente del coordinador y no se suma a estos doce grupos.

## Trazas redundantes conservadas fuera de la publicación

No se enlazan como archivos de entrega. JSON/log/PNG/probes de las corridas siguen intactos. Las dos trazas finalizaron antes de los fallos posteriores y duplican el recorrido principal.

| Ruta original | Retención local | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `evidence/pulso/reconstruction-01/verify-03/interaction-trace.zip` | `dist/noncanonical-pulso/verify-03-interaction-trace.zip` | 12387043 | `3f4fc7ee9604a10c9ff2a754493f9d201c5a4615e823ddea6d1219b4e848276f` |
| `evidence/pulso/reconstruction-01/verify-04/interaction-trace.zip` | `dist/noncanonical-pulso/verify-04-interaction-trace.zip` | 12705352 | `d2a644f32338bd0b51822c64ed152f75810213df3d0677de42ac6b2b08044bb1` |

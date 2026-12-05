# Claros · revisión nueva tras recuperación

**3 de diciembre de 2026 · revisión interna de equipo.** Las fuentes recuperadas de Claros permanecen intactas. La nueva ejecución terminó satisfactoriamente y se inspeccionaron sus manifestaciones visuales. Este informe fue escrito después de la pérdida del filesystem temporal; no se presenta como el informe original ni como auditoría independiente.

## 1. Qué se recuperó y qué no

El [manifiesto de recuperación](recovered-run/recovery-manifest.json) identifica los tres archivos de aplicación del commit `aa1faa888eb71ccddbdbf3684efc1d92acae2da2`, las dos trazas originales y los textos extraídos de la principal. Los SHA-256 de la aplicación son:

| Archivo | SHA-256 conservado antes y después de esta ejecución |
|---|---|
| `app.js` | `eb7ea4d84ba6bb299628baa9583f8ed67c59301bf94cb599ccd2194fb3083a7d` |
| `index.html` | `4d7e775f9e9b5e7bd2b6d6def72bbb050537091cd5bece3426738c7fda91f0cb` |
| `style.css` | `7b4606f324efb0eb9c468efb47d6f3a1a68ceaa9f3f57276f53bfd5ff1df8a85` |

[attempt-01-trace.zip](attempt-01-trace.zip), de 3.641.443 bytes, conserva el blob Git `c60c81f2defa7ecde37fcd8d5e590b106709e039`; el [índice de partes de main-journey-trace.zip](main-journey-trace.parts.json) identifica el original de 13.935.194 bytes y blob Git `d633a8deba4b1a982e450c274ae29ef074b14588`. Se reconstruyeron desde el base64 original conservado, sin editar ni recomprimir sus contenidos, y se verificaron hashes y lectura de todos los miembros. Ninguno contiene el PNG rechazado exacto `after-trace.png`, identificado previamente por tamaño y SHA-256. No se usa un ZIP como otra vía de publicación de ese archivo.

La traza principal se transporta en dos partes porque su base64 ocupa 18.580.260 bytes y supera el límite de transporte de 16 MiB del conector GitHub. Este límite no es una denegación de permisos. Las partes no se presentan como otra traza: al concatenarlas se recuperan los bytes exactos del original, SHA-256 `ca7c3187485fc0f2b89532b25797e1ff05e734bd1a95cc9d5f2f80418b8ac01e`. Desde la raíz de `mission-02`, materializarla antes de abrirla:

```bash
python3 scripts/materialize_archive.py evidence/claros/main-journey-trace.parts.json
```

La utilidad comprueba tamaños y hashes de cada parte y del total, escribe de forma atómica y no sobrescribe un archivo diferente. Funciona con archivos locales, sin red ni instalación.

La traza principal incluía fuentes mediante `sources: true`. Se recuperó [verify.cjs](recovered-run/archive-sources/verify.cjs), de 21.140 bytes, SHA-256 `8870c23d99703cd3f64f90111c73df5a8edb0436571c4dfeca975b4feeff5968`, y el [helper de aquella ejecución](recovered-run/archive-sources/browser.cjs). `trace.stacks` y el identificador `src@` vinculan esos textos a sus rutas originales. Están archivados sin cambios; no se deben ejecutar desde esa carpeta como si mantuvieran sus rutas relativas originales.

El antiguo informe y su JSON de resultados no se recuperaron con estos textos. Tampoco se fabrica un estado anterior ni se atribuye a imágenes regeneradas el carácter de originales anteriores. Las capturas que sobrevivieron como blobs y las dos trazas preservadas tienen una procedencia distinta de los archivos nuevos de `recovered-run/`.

## 2. Ejecución nueva y corrección de su instrumento

El [runner nuevo](recovered-run/verify-recovered.cjs) adapta el texto recuperado: crea un destino nuevo, coteja las fuentes y trazas preservadas, escucha errores en todos los contextos y registra una traza con snapshots y fuentes, sin el vídeo de capturas sucesivas. El original extraído permanece separado.

La [primera ejecución nueva](recovered-run/run-2026-12-03T16-35-40-552Z/verification.json) alcanzó 24 controles funcionales, pero **terminó fallida**. La instrumentación ampliada detectó dos errores de los fixtures: los scripts de preparación intentaban acceder a `localStorage` en `about:blank`, antes de navegar a Claros. También registró un 404 al visitar `/cases/`, cuyo índice común aún no estaba restaurado. Se conservaron el [log](recovered-run/execution-01.log), el [runner de ese intento](recovered-run/run-2026-12-03T16-35-40-552Z/verify-recovered.cjs), sus resultados y capturas.

La reparación se limitó al instrumento: las preparaciones se aplican sólo a HTTP y a la ruta de Claros; la salida y el regreso se comprueban pasando por `about:blank`, sin atribuir integración al índice ausente. No se filtran después los errores para convertir el resultado en aprobado. Se añadieron dos discriminaciones pertinentes: escribir después de cambiar una referencia y deshacer sin perder esa escritura; descargar un formato desconocido antes de reemplazarlo explícitamente.

La [segunda ejecución](recovered-run/run-2026-12-03T16-36-56-968Z/verification.json), con [log completo](recovered-run/execution-02.log), terminó **PASS: 26 comprobaciones**. No hubo errores JavaScript, de consola, solicitudes fallidas ni respuestas HTTP de error registradas en sus contextos. Los tres archivos de aplicación conservaron sus hashes. Este resultado es nuevo y no sustituye por identidad el resultado original perdido.

## 3. Riesgos comprobados mediante operación

| Relación examinada | Evidencia observada en la ejecución nueva |
|---|---|
| Explorar frente a elegir | Seguir una huella conserva los referentes y el foco. Abrir/cerrar un relato no crea referencias. La elección de dos relatos es explícita e idempotente. |
| Comparar sin completar lo desconocido | La sujeción no relatada en el banco no se rellena con la información de las jardineras. La aguja genérica no se fusiona con otra herramienta. |
| Escritura y regreso | Se preservan intención, notas, campo y rango de selección al volver de una fuente. Recarga y salida/regreso recuperan el ensayo. Vaciar la última nota y recargar inmediatamente también guarda el cambio. |
| Corrección y nueva vinculación | La fuente corregida actualiza paisaje y comparación. Leerla no actualiza la consulta. Vincular, mantener y deshacer afectan a la relación elegida; deshacer conserva notas escritas después del cambio. |
| Incertidumbre y retirada | «Sin comprobar» conserva la consulta histórica sin mostrarla como contenido actual. Retirar elimina el fragmento en paisaje, referencia y exportación; deshacer y recargar no lo restituyen. Volver a consultar requiere otra elección. |
| Guardado adverso | El esquema 1 migra conservando escritura y fragmento. JSON ilegible y esquema 99 no se sobrescriben silenciosamente. El formato desconocido se descarga idéntico antes del reemplazo explícito. El fallo de cuota conserva texto y permite exportar sin anunciar guardado. |
| Foco y ancho | Escape devuelve al activador; Tab y Shift+Tab permanecen dentro del diálogo. Se recorren escritorio, móvil emulado de 390 px y ancho de 320 px sin desbordamiento horizontal en las superficies medidas. |

Los datos se preparan por mutación directa sólo para los fixtures declarados de almacenamiento y cuota. Las elecciones, la escritura, el cambio de fuente, los diálogos y las descargas se operan por controles. La inspección de almacenamiento complementa esas acciones y no las sustituye.

## 4. Renders y acceso

Se abrieron con el visor de imágenes ocho capturas nuevas: [escritorio](recovered-run/run-2026-12-03T16-36-56-968Z/after-desktop.png), [390 px](recovered-run/run-2026-12-03T16-36-56-968Z/after-mobile.png), [320 px con ensayo y fuente cambiada](recovered-run/run-2026-12-03T16-36-56-968Z/after-narrow-page.png), [ensayo corregido](recovered-run/run-2026-12-03T16-36-56-968Z/after-changed-essay.png), comparación móvil [superior](recovered-run/run-2026-12-03T16-36-56-968Z/after-mobile-comparison-top.png) e [inferior](recovered-run/run-2026-12-03T16-36-56-968Z/after-mobile-comparison-bottom.png), [comparación de 320 px](recovered-run/run-2026-12-03T16-36-56-968Z/after-narrow-comparison.png) y [paisaje con retirada](recovered-run/run-2026-12-03T16-36-56-968Z/after-withdrawn-landscape.png).

El contorno, la ilustración y el escalonamiento siguen diferenciando los relatos. En estrecho, el paisaje pasa a una columna y la comparación conserva ambos términos por aspecto. El ensayo mantiene el contraste entre consulta anterior y fuente actual junto a la escritura propia. La retirada deja una ausencia situada y conserva la identificación, sin suprimir las jardineras. El texto largo usa el desplazamiento interior normal del textarea; la captura completa de página no equivale a mostrar todo su contenido interior simultáneamente.

Axe-core 4.14.1 analizó base de escritorio, comparación de escritorio, referencias cambiadas y comparación móvil, con etiquetas `wcag2a`, `wcag2aa`, `wcag21aa`, `wcag22aa`. Los cuatro informes registran cero violaciones y permanecen íntegros: [base](recovered-run/run-2026-12-03T16-36-56-968Z/axe-desktop-base.json), [comparación](recovered-run/run-2026-12-03T16-36-56-968Z/axe-desktop-comparison.json), [referencias](recovered-run/run-2026-12-03T16-36-56-968Z/axe-changed-references.json) y [móvil](recovered-run/run-2026-12-03T16-36-56-968Z/axe-mobile-comparison.json).

Se conservan incompletos de contraste para los signos decorativos de huellas, el rótulo corregido sobre una región rotada y cabeceras fuera del área visible del diálogo móvil desplazado; también para el carácter corto de cierre. Las capturas superior e inferior muestran regiones complementarias del diálogo. La inspección visual no se convierte en una auditoría de todos los píxeles, ni los incompletos se reclasifican silenciosamente como aprobados. No se excluyeron nodos ni se cambiaron umbrales del detector.

## 5. Condiciones y límites

Node 24.22.3, Playwright 1.62.1 y Chromium 158.0.8127.0. Servidor y navegador se ejecutan juntos mediante el helper común, sin flags añadidos. Los recorridos principales usan `es-ES`, escala 1, escritorio de 1440 × 1100, móvil emulado de 390 × 844 y estrecho de 320 × 740; los contextos aislados de fallos usan los tamaños/opciones explícitos del runner o los defaults de Playwright. Las capturas son salidas originales de `page.screenshot`, sin edición. La [traza nueva](recovered-run/run-2026-12-03T16-36-56-968Z/recovered-journey-trace.zip) corresponde al recorrido principal; los fixtures posteriores están documentados por el runner y el resultado, no se atribuyen a esa traza.

No se observaron personas, teléfonos físicos, lectores de pantalla, otros motores, colaboración entre pestañas, backend o autorización remota. La retirada simula estado local y no revoca copias previamente descargadas. El recorrido focalizado no acredita la navegación al índice común; su ausencia en el primer intento fue comunicada a integración. No se afirma fluidez desde capturas estáticas, conformidad total ni excelencia universal.

No apareció un defecto nuevo de Claros que requiriera modificar su implementación. La revisión se detiene al cubrir los riesgos anteriores. Una continuación pertinente sería observar si las personas distinguen consulta anterior, fuente actual y escritura propia al volver, junto con una sesión real de tecnología de asistencia; esos trabajos no se fingen en esta entrega.

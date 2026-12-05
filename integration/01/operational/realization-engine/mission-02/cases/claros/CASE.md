# Claros · una mesa de trabajo que permite volver

Claros reúne tres trabajos ficticios, las huellas de las herramientas que participaron y una hoja propia para preparar otra posibilidad. La realización conserva un paisaje de relatos, la comparación de usos y la diferencia entre una fuente y lo que una persona escribe a partir de ella. Procede de [la concepción E02](../../../../collection/evidence/exercises/E02-representation-response.md) y [el contexto E05](../../../../collection/evidence/exercises/E05-continuity-context.md) de Creative.

**Estado de esta entrega:** los tres archivos ejecutables se recuperaron íntegros y están en el commit `aa1faa888eb71ccddbdbf3684efc1d92acae2da2`. La verificación posterior no los modificó. Este documento y [la revisión](../../evidence/claros/REVIEW.md) son nuevos: identifican qué se recuperó, qué volvió a ejecutarse y qué evidencia anterior se perdió. No reconstruyen retrospectivamente el informe original.

## Abrir y utilizar

Desde `realization-engine/mission-02/`, servir los archivos por HTTP:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Abrir [Claros en el servidor local](http://127.0.0.1:8000/cases/claros/). No necesita compilación, cuenta ni servicio remoto. El guardado depende del navegador y del origen —protocolo, dirección y puerto—; cambiarlo no recupera automáticamente el mismo ensayo.

Mirar un relato no lo añade al ensayo. «Llevar a mi ensayo» conserva una consulta elegida con identidad, versión, fecha y fragmento. Escribir, revisar una fuente, cambiar la referencia y mantener una consulta anterior son operaciones distintas. El control de muestra situado al final permite observar una fuente corregida, retirada o sin comprobar. Son estados ficticios de la aplicación, no una operación editorial sobre datos externos.

## Relaciones realizadas

| Relación | Comportamiento que puede observarse |
|---|---|
| Paisaje y huellas | T-04 y S-02 relacionan el banco y las jardineras; la aguja sin identificar conserva su referente sin equipararse con otra herramienta. Seguir una huella no convierte la elección en préstamo o disponibilidad. |
| Comparación | Los dos relatos permanecen comparables por propósito, material, sujeción y desconocimiento. A 320 y 390 CSS px se repiten sus nombres cortos junto a cada par, reduciendo la dependencia de recordar la cabecera. |
| Consulta y escritura | Una corrección actualiza paisaje y comparación, pero leerla no cambia la consulta elegida. Vincular a otra versión o mantener la anterior son decisiones explícitas; volver a la escritura conserva campo y selección. |
| Recuperación | Deshacer restaura la última relación quitada o cambiada durante la página. Conserva las notas escritas después y respeta el estado actual de la fuente. No es un historial ilimitado del documento. |
| Retirada e incertidumbre | Una retirada elimina los fragmentos de presentación, referencias y exportación sin borrar palabras propias. No poder comprobar una fuente conserva la consulta histórica, pero no presenta su contenido como actual. |
| Guardado | El esquema anterior conocido migra. JSON ilegible y formato desconocido permanecen intactos hasta una elección explícita; se pueden descargar antes de reemplazarlos. Un fallo de cuota no se anuncia como guardado. |

La composición mantiene contornos de papel, ilustraciones propias y un escalonamiento de los relatos. La hoja de escritura tiene un lugar distinto del paisaje. Su adaptación estrecha conserva esa relación sin imponer a todas las regiones la misma densidad.

## Evidencia vigente

La [nueva ejecución aprobada](../../evidence/claros/recovered-run/run-2026-12-03T16-36-56-968Z/verification.json) completó **26 comprobaciones**, con las tres fuentes idénticas antes y después y sin errores de JavaScript, consola o red registrados. Ese número pertenece exclusivamente a la ejecución posterior a la recuperación. El [runner](../../evidence/claros/recovered-run/verify-recovered.cjs) crea un directorio nuevo por corrida:

```bash
node evidence/claros/recovered-run/verify-recovered.cjs
```

Requiere Node, Playwright, axe-core y Chromium. El [helper común](../../scripts/browser.cjs) sirve HTTP y abre el navegador en el mismo proceso. Los requisitos del entorno están en [observación](../../adapters/observation.md). Las acciones funcionales pasan por los controles; sólo los formatos de almacenamiento y el fallo de cuota son preparaciones inducidas, declaradas por el runner.

Se inspeccionaron los renders de [escritorio](../../evidence/claros/recovered-run/run-2026-12-03T16-36-56-968Z/after-desktop.png), [390 px](../../evidence/claros/recovered-run/run-2026-12-03T16-36-56-968Z/after-mobile.png), [320 px](../../evidence/claros/recovered-run/run-2026-12-03T16-36-56-968Z/after-narrow-page.png), consulta corregida, comparación y retirada. Los cuatro estados analizados por axe 4.14.1 tuvieron cero violaciones de las reglas ejecutadas, con resultados incompletos conservados. La revisión explica su alcance.

Las dos trazas originales se preservan completas y con hashes verificados. El runner original estaba incluido en la principal y se extrajo sin modificarlo. Su recuperación no recupera automáticamente el antiguo JSON de resultados ni las capturas perdidas. [El manifiesto](../../evidence/claros/recovered-run/recovery-manifest.json) distingue esos materiales de la ejecución nueva.

## Límites

La observación se realizó en Chromium headless, con escritorio y entrada móvil emulada. No acredita teléfono físico, lector de pantalla, participantes, otros motores, comprensión de las distinciones por personas ni accesibilidad integral. No hay cuentas, autorización remota, sincronización entre dispositivos ni revocación de copias descargadas anteriormente. El retiro es una simulación local de estado y presentación: los datos de muestra siguen en el código.

La verificación focalizada prueba salida y regreso al mismo origen; el índice común de realizaciones corresponde a la revisión de integración. El juicio visual de esta revisión se limita a los renders abiertos y no declara superioridad estética ni eficacia general de la colección.

# Omisiones de esta selección y disponibilidad completa

**No quedan archivos originales irrecuperables dentro de los árboles y manifiestos comprobados.** La fuente original contiene 1.501 entradas y la entrega posterior, 1.557. La conciliación recupera exactamente las dos modificaciones y 222 adiciones que faltaban en el overlay parcial. [Registro completo](PROVENANCE.json) · [Conciliación exacta](integrity/reconciliation.json).

Este expediente reducido selecciona resultados y recibos decisivos. Su omisión de un archivo no significa pérdida histórica:

| Contenido no duplicado aquí | Conservación y acceso |
|---|---|
| Distribución operativa original completa | ZIP original, 46.128.147 bytes, identificado en `ARTIFACTS.json`. |
| Desarrollo completo y todas las ejecuciones históricas | ZIP original de 187.100.007 bytes, conservado en Drive mediante tres fragmentos nuevos de transporte y manifiesto. Las 23 partes Git históricas siguen conservadas como originales; fuente y entrega son restaurables por bundles. |
| Expediente M3 completo | ZIP original y diez partes exactas en el árbol fuente; no se reedita ni se transforma su evidencia. |
| Trazas, capturas y exportaciones nuevas no seleccionadas | Paquetes completos Claros y TI/IH, con tamaños, SHA-256 y enlaces verificados en `ARTIFACTS.json`. |
| Duplicados de snapshots y archivos de contexto | Se conserva su identidad en los paquetes completos y el catálogo de procedencia; la selección incluye copias exactas de las fuentes e instrumentos pertinentes. |

Las cuatro capturas incluidas son una selección de observaciones nuevas, descritas en `summaries/visual-selection.json`. Los informes y JSON históricos continúan disponibles con sus fechas, incluso los intentos intermedios que fallaron. No se presentan como nuevas ejecuciones ni se borran por ser anteriores al resultado final.

El bundle RC2 histórico contiene el commit fuente y requiere RC1; no contiene el posterior commit de entrega. Los respaldos nuevos de base RC1 y delta de entrega permiten recuperar ambos commits exactos, como confirma `integrity/independent-drive-restoration.json`.

La vía independiente de GitHub también recuperó ambos commits exactos desde el pack de objetos y los blobs publicados, sin importar objetos de Drive ni del entorno histórico. El recibo `integrity/independent-github-transport-readback.json` conserva esta comprobación y la recuperación íntegra de los paquetes nuevos de evidencia, las entradas ZIP recuperadas, los recibos originales y M3.

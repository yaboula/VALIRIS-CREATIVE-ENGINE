# H05 · Inspección visual y navegación actuales

Fecha: 2026-12-02, Europe/Madrid. Revisión propia posterior a la auditoría independiente; no constituye un segundo dictamen independiente. Los PNG son exportaciones reales de los documentos Lucid, conservadas sin modificación. El responsable de integración inspeccionó las imágenes enumeradas y utilizó el editor en navegador; la revisión adicional del atlas se registra separadamente.

## Exportaciones examinadas por integración

| Imagen | Observación efectiva y escala | Resultado limitado a lo observado |
|---|---|---|
| [Estado general después](images/general-status-after.png) | PNG de 1350 × 308, a tamaño legible. | Rótulo vigente completo, P08 abierta y aprobación del propietario pendiente. Las tres ramas de antecedente se distinguen; no se observa texto superpuesto. |
| [Continuidad del atlas después](images/atlas-continuity-after.png) | PNG de 1132 × 578, a tamaño legible. | Cinco ramas diferenciadas: fronteras, mapa general, corpus, P08 abierta y etapa 06. Se lee el nuevo estado de auditoría favorable condicionada y resolución de hallazgos sin recorte del texto. |
| [P08 en el mapa general después](images/general-p08-after.png) | Original de 2958 × 1911, examinado también en una copia temporal de 1800 × 1163; región equivalente leída en navegador al 50 % y 75 %. | Las ramas de etapas anteriores se distinguen de la continuidad 40–43. El nodo de previsión de etapa 05 se identifica como histórico. No se observan solapes que oculten los rótulos de P08. Los extremos de ramas ajenas cortados por el límite del recorte no se interpretan como pérdida del documento. |
| [Vista general completa después](images/general-overview-after.png) | Original de 5709 × 8048, vista temporal reducida a 1064 × 1500 para organización. | Estructura histórica y rama actual P08 reconocibles, con separación espacial. Esta escala no acredita legibilidad de todas las etiquetas pequeñas. Las nueve ramas colapsadas conservan su estado; sus descendientes se comprueban en los datos íntegros, no en esta vista. |
| [Vista completa del atlas después](images/atlas-overview-after.png) | Original de 5452 × 7538, vista temporal de 1085 × 1500 para organización. | Creative, Realization, enriquecimientos, continuidad y trazabilidad permanecen diferenciados; no se aprecian cruces o concentraciones que oculten una rama completa. La lectura detallada corresponde a los recortes y al editor. |

También se inspeccionaron las vistas completas anteriores de ambos mapas, reducidas para comparar organización, y el recorte anterior de continuidad del atlas. Las copias reducidas son únicamente medios temporales de inspección; los PNG enlazados conservan los bytes exportados por Lucid.

La [revisión visual adicional del atlas](visual-atlas-review.md) registra la inspección efectiva de las regiones Creative, Realization y enriquecimientos mediante bandas solapadas, con dimensiones y hashes de los originales.

## Editor, recarga y enlaces

El [registro de observaciones del navegador](browser-observations.json) conserva método, destinos, resultado, fecha y límites. Antes de las actualizaciones se examinó P08 del mapa general al 50 % y las regiones RE-T/RE-O del atlas al 60 %. Después se leyó la continuidad del atlas al 75 %, P08 general al 50 % y la rama de trazabilidad/continuidad general al 75 %. Las regiones examinadas conservan texto legible, ramas separadas y rótulos correspondientes al estado documental.

Se recargaron ambos editores. Tras terminar la carga se observaron de nuevo los textos actuales: continuidad 40–43 en el mapa general y auditoría favorable condicionada/resolución de hallazgos en el atlas. La inspección por API posterior a esa recarga comprueba por separado la persistencia de datos y versiones; una captura del lienzo no sustituye esa comparación.

Se accionaron los controles de enlace de los nodos y sus vínculos reales, sin modificar los destinos. Funcionaron **cinco de seis recorridos**: atlas→general, general→atlas, general→informe 43, atlas→registro 42 y atlas→directorio P08. Para los dos informes se observó contenido renderizado y commit 628e246, cuyo H05 todavía estaba marcado pendiente durante la publicación intermedia. Para el directorio se comprobó título y URL de destino, sin realizar otra auditoría de su listado.

**Reserva abierta:** el vínculo general→documento 37 presenta la URL correcta, pero GitHub respondió con su página de error «Unicorn» y HTTP 503. Se registró el fallo y un único reintento por recarga obtuvo el mismo resultado. No hay evidencia para afirmar que ese recorrido renderizara el documento en el navegador. La consulta posterior mediante el conector de GitHub recuperó el contenido completo del archivo en 628e246, literalmente igual al local: 19168 caracteres, blob `93251a8da074edb80ea5dcbd533fedd0b05dde62`. Esa igualdad acredita publicación y contenido, no sustituye el resultado de navegación pendiente. No se alteró una URL correcta para encubrir la incidencia del destino.

## Alcance de la conclusión

La lectura remota íntegra, la comparación reproducible y esta inspección tienen funciones distintas. La primera permite contrastar todos los IDs, textos, padres y enlaces; la segunda permite repetir esa comparación sobre los archivos conservados; la inspección visual acredita únicamente las regiones, escalas y recorridos realmente observados. No certifica todos los dispositivos, todas las vistas ni accesibilidad o usabilidad universales.

La ausencia histórica de un readback completo no puede repararse retrospectivamente. Sí queda documentada la correspondencia actual con el corpus y el delta autorizado. H05 debe presentarse **verificado con una reserva de navegación externa**, sin declarar seis recorridos satisfactorios ni un cierre sin limitaciones. Para levantar esa reserva sólo falta abrir correctamente el documento 37 desde el enlace conservado cuando el servicio lo permita; no requiere rehacer la investigación, la consolidación o los mapas.

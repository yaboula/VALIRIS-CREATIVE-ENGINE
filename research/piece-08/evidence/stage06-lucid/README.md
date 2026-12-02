# H05 · Recuperación, correspondencia y verificación de los mapas de Lucid

**Etapa 06 · 2 de diciembre de 2026.** Este expediente completa la evidencia de los mapas, sin repetir la auditoría intelectual ni modificar su dictamen original. P08 permanece abierta a la aprobación del propietario. La especificación de etapa 05 y los registros `39-lucid-*` se conservan como antecedentes.

## Estado de esta verificación

La recuperación completa y la comparación estructural están comprobadas. Se han preservado los datos crudos de ambos mapas, las identidades de sus nodos, sus relaciones de parentesco, sus rótulos, los enlaces de bloque y los enlaces dentro del texto. Cinco textos de continuidad y dos vínculos se actualizaron mediante el delta explícito de [expected-changes.json](expected-changes.json).

**Estado final: H05 verificado con reserva de navegación externa; sin cierre íntegro mientras el documento 37 no renderice desde su enlace.** La observación visual, la recarga y la correspondencia de datos actuales están comprobadas. Cinco de los seis recorridos de navegación abrieron su destino; el sexto devolvió HTTP 503 en GitHub. La URL y el contenido publicado del documento 37 están confirmados por separado mediante el conector de GitHub. La incidencia del destino no se oculta ni se convierte en una navegación satisfactoria.

## 1. Qué se recuperó y qué no se reconstruye retrospectivamente

La auditoría señaló que el informe histórico declaraba la comprobación de las 151 filas del atlas, pero no había conservado las filas completas que permitieran reproducirla. La especificación local y el fragmento remoto no bastaban para acreditar por sí solos la correspondencia actual. Esa observación se mantiene intacta.

En esta continuación se obtuvo una lectura actual completa por el conector de Lucid. La recuperación no prueba retrospectivamente una lectura histórica no conservada, ni demuestra que el informe anterior fuese falso. Tampoco reconstruye una instantánea completa de las 314 filas del mapa general anteriores a etapa 05. Sí fija un estado basal de 315 filas, lo coteja con el estado remoto y permite demostrar exactamente qué cambió en esta resolución.

| Documento | Revisión basal observada | Contenido recuperado | Revisión tras cambios y verificación íntegra |
| --- | ---: | --- | ---: |
| [Mapa general](https://lucid.app/lucidchart/11d7af78-b7c7-47e3-8fd1-05bd0e5cd467/edit) | 1378 | 315 filas y nodos; un árbol; nueve ramas colapsadas; tres enlaces de bloque; ningún enlace dentro del texto | 2356 |
| [Atlas intelectual](https://lucid.app/lucidchart/97430b24-8e7d-4e7e-aaa9-19e90c9e32b2/edit) | 399 | 151 filas y nodos; 53 CE, 42 RE y ocho EN; dos enlaces de bloque basales; ningún enlace dentro del texto | 402 |

Las revisiones finales son las observadas por el servicio después de las operaciones descritas, no números calculados a partir de acciones. Lucid incrementa su revisión también al expandir y volver a colapsar ramas: un incremento de revisión no equivale por sí solo a una alteración intelectual. La actividad provisional de inspección y las modificaciones de contenido se distinguen en los registros.

## 2. Integridad de los datos recuperados

### Atlas: lectura paginada y correspondencia literal

La lectura del atlas se recuperó en seis fragmentos de una misma instantánea remota, `399`. Los desplazamientos son contiguos; la concatenación contiene exactamente **102.743 caracteres** y forma un JSON completo. El último fragmento declara `complete: true` y `has_more: false`. Se preservan los fragmentos y el contenido ensamblado; el verificador reproduce su equivalencia.

Las 151 filas basales coinciden literalmente en `Id`, `Text` y `ParentId` con [la especificación de etapa 05](../34-intellectual-map-specification.json). No hay IDs ausentes o adicionales, padres desconocidos, ciclos ni diferencias de rótulos. Los 95 rótulos CE/RE coinciden además con [el manifiesto de unidades](../37-unit-manifest.json), y sus rutas y anclas existen en el corpus. Esta comprobación es de correspondencia documental; no convierte el recuento en un juicio de suficiencia intelectual.

### General: ramas colapsadas y enlaces realmente leídos

La colección enlazada `gm0jKcIShujyF8haV++on0r+U30=_b` contiene las 315 filas efectivas. Su fuente `topics.csv`, de 38 filas, es un antecedente de importación y no describe por sí sola el mapa vigente. Se conserva la colección enlazada completa y el árbol autoritativo que devuelve `skills.mindmaps.read`.

Con nueve ramas colapsadas, la vista semántica materializa 170 nodos; 145 descendientes siguen perteneciendo al árbol aunque no sean legibles mediante la inspección de figuras. Esos 145 resultados no se interpretaron como nodos o enlaces ausentes. Para leer sus propiedades se expandió temporalmente el mapa, se recuperaron los 315 nodos y se restauraron exactamente los nueve estados de colapso en la misma operación atómica. Se comprobó igualdad exacta del árbol y del objeto de filas antes y después de la inspección.

El inventario basal de enlaces dentro del texto se capturó **antes** de cambiar el contenido, también sobre los 315 nodos materializados. Se observaron cero enlaces inline. Los enlaces de bloque eran los tres esperados: atlas, documento 37 y documento 39. La lectura final íntegra confirma tres enlaces, conservando atlas y documento 37 y sustituyendo únicamente el vínculo de continuidad por el documento 43.

Cada nodo tiene dos identidades que no deben confundirse: la clave de su fila (`Id`, por ejemplo `ElMRtTdcTypG`) y su identificador de figura en Lucid. La correspondencia se obtiene del propio contenido remoto, no de una equivalencia supuesta de nombres. El verificador contrasta ambas representaciones, incluidas todas las relaciones padre–hijo.

## 3. Cambios efectuados y preservación comprobada

| Mapa / fila | Cambio de contenido | Vínculo |
| --- | --- | --- |
| General / `status` | Estado de etapa 06: resolución y verificación de hallazgos; P08 abierta y aprobación del propietario pendiente | Sin nuevo vínculo |
| General / `w9LRhr1RX2Z1` | Rama actual de P08 alineada con la resolución y verificación de etapa 06 | Sin nuevo vínculo |
| General / `ElMRtTdcTypG` | Continuidad 06, documentos 40–43, recuperación y resolución; P08 abierta | Documento 39 → [documento 43](../../43-stage06-owner-report-and-checkpoint.md) |
| General / `cN1RFop60dog` | La antigua previsión de etapa 06 se identifica expresamente como previsión histórica de etapa 05 | Sin nuevo vínculo |
| Atlas / `stage06` | Auditoría favorable condicionada; resolución y verificación; P08 abierta a aprobación | Se añade [documento 42](../../42-stage06-findings-resolution.md) |

El [delta literal](expected-changes.json) contiene los textos completos anteriores y nuevos, las dos identidades de cada nodo y los destinos exactos. El script de modificación rechaza un texto de origen inesperado o un bloqueo de contenido; no sobrescribe un avance concurrente sin comprobarlo.

Se conservaron los **315 nodos del general y los 151 del atlas**, sus identidades, padres, estados de colapso, lado de la rama y color de la rama. El verificador contrasta las diferencias de texto y enlaces con el delta autorizado. No se crearon ni eliminaron nodos, no se reordenaron ramas ni se cambiaron títulos de documentos. Se mantienen los enlaces recíprocos entre mapas, el enlace general al documento 37 y el enlace del atlas al corpus.

Las operaciones no realizaron cambios de estilo. La preservación comprobada explícitamente comprende las propiedades enumeradas; no se presenta como comparación de cada propiedad interna no expuesta de Lucid. El tamaño y la posición automática de las figuras pueden adaptarse a la longitud de los textos nuevos.

## 4. Evidencias y reproducción

| Evidencia | Función |
| --- | --- |
| [acquisition-baseline.json](acquisition-baseline.json) | Alcance de recuperación, limitaciones del conector y distinción entre estado basal e inspección provisional |
| `raw/*-before-row-data.json` | Filas crudas completas de ambos documentos |
| `raw/*-before-authoritative-tree.json` | Árboles completos, incluidos descendientes colapsados |
| [atlas-before-fetch-fragments.json](raw/atlas-before-fetch-fragments.json) y [atlas-before-semantic.json](raw/atlas-before-semantic.json) | Paginación coherente y contenido completo ensamblado |
| [general-before-full-readback.json](raw/general-before-full-readback.json) | Correspondencia completa entre figura, fila, texto, parentesco y enlace de bloque, tras materializar los 315 nodos |
| `raw/*-before-inline-readback.json` | Enlaces de texto observados antes de editar el contenido; no se deducen de URLs escritas |
| `raw/*-content-mutation.json` | Resultado de los cambios, precondiciones e invariantes; validación focal de geometría y texto |
| `raw/*-after-*.json` | Filas, árboles, enlaces y metadatos completos del estado final; los metadatos finales se denominan `general-after-metadata.json` y `atlas-after-metadata.json` |
| `raw/*-reload-*.json` y [reload-acquisition.json](reload-acquisition.json) | Lecturas nuevas después de recargar, estabilidad de revisión y procedencia explícita de los enlaces no materializados |
| [verify_lucid_readback.py](verify_lucid_readback.py) | Comparador portátil de Python, sin red ni dependencias adicionales |
| [verification-before.json](verification-before.json), [verification-after.json](verification-after.json) y [verification-reload.json](verification-reload.json) | Resultados reproducibles y hashes SHA-256 de las entradas realmente usadas, incluidos especificación, manifiesto, unidades y versión del comparador |
| [scripts](scripts) | Fuentes de las operaciones del conector, incluida la lectura de nodos colapsados con restauración |
| [images](images) y [after-crop-regions.json](after-crop-regions.json) | PNG exportados realmente por Lucid y regiones calculadas a partir de su geometría |

Desde la raíz del repositorio:

```bash
python research/piece-08/evidence/stage06-lucid/verify_lucid_readback.py --phase before
python research/piece-08/evidence/stage06-lucid/verify_lucid_readback.py --phase after
python research/piece-08/evidence/stage06-lucid/verify_lucid_readback.py --phase reload
```

Cada ejecución devuelve un JSON con los controles, el resultado y los hashes de entrada; termina con código distinto de cero si falla una condición. No sustituye una recuperación en vivo: reproduce exactamente la comparación del material preservado. Las instrucciones para una lectura nueva están en los scripts y en el registro de adquisición. Cualquier nueva captura debe registrar su versión y sus límites, y debe completar la paginación.

Como contexto de publicación, los documentos 42 y 43 estaban disponibles en `main` en el checkpoint `628e246116ed437b4b101376a3d3df0e0fb947bf`. Ese identificador es un punto de continuidad de esta sesión, no se presenta aquí como el commit final de toda la resolución.

## 5. Alcance visual, navegación y recarga

**Datos completos e inspección visual situada son evidencias diferentes.** Los datos cubren todas las filas y relaciones. Los PNG permiten revisar la disposición y el texto en las regiones indicadas; una vista global reducida sirve para observar la organización, pero sus letras pequeñas no se califican como legibles sólo por aparecer en la imagen.

Antes de los cambios, el agente de recuperación inspeccionó las exportaciones de continuidad del atlas, sus ocho enriquecimientos y la rama P08 del general: observó rótulos legibles, separación de ramas y ausencia de solapes en esos recortes. El responsable de integración observó además el general al 50 % y las regiones RE-T/RE-O del atlas al 60 % en el navegador; estos alcances no se extrapolan a toda escala o a todos los nodos. La [inspección visual final](visual-review.md) registra las cinco exportaciones examinadas por integración y las escalas efectivas; la [revisión detallada del atlas](visual-atlas-review.md) documenta separadamente los recortes Creative, Realization y enriquecimientos. Las acciones reales de navegación se preservan en [browser-observations.json](browser-observations.json).

Las validaciones focales tras modificar los cinco textos y los dos enlaces no reportaron incidencias de `blockOverlap`, `textOverflow` o `textContrast`. La comprobación de la restauración de colapsos usó `textOverflow` y `textContrast`. No son pruebas de comprensión, suficiencia, uso accesible integral ni de legibilidad en cualquier zoom.

### Recarga y persistencia

El responsable de integración terminó la verificación de navegador a las `18:30:32.821Z`. Después se efectuaron nuevas lecturas mediante el conector, **sin mutar los documentos**. Los metadatos al inicio y al final de esta adquisición mantienen exactamente las revisiones **2356** y **402**. Las 315 filas y el árbol completo del general, y las 151 filas y el árbol del atlas, coinciden con el estado final esperado. Se conservan el orden de hijos, los nueve colapsos del general, los lados y colores de rama y la orientación/posición de ambos generadores.

En el atlas, las propiedades de enlace de sus 151 nodos se recuperaron de nuevo directamente. En el general se recuperaron directamente las propiedades de los 170 nodos materializados; las de los 145 descendientes colapsados se refieren a su captura completa anterior **bajo esa misma revisión 2356**. Cada nodo declara su modo de lectura, y el comparador comprueba tanto la procedencia como la igualdad de revisión y de valores. El archivo combinado está identificado como derivado; no atribuye una nueva lectura materializada a los nodos colapsados. Si otra revisión sustituyera a 2356, esta justificación no sería suficiente.

La comparación reproducible posterior a la recarga pasa todos sus controles documentales y estructurales. Su JSON declara expresamente que ese resultado no decide el cierre de H05 ni sustituye la observación visual y la aceptación de navegación.

### Navegación funcional y reserva del documento 37

El método final fue seleccionar el nodo, accionar su control circular de enlace, leer la URL persistida y pulsar el vínculo real del cuadro emergente. Se observaron cinco destinos correctos: atlas → general, general → atlas, general → documento 43, atlas → documento 42 y atlas → directorio P08. En el directorio se comprobó título y URL; no se afirma una nueva auditoría de su listado.

El sexto recorrido, general → documento 37, conservó la URL exacta pero GitHub respondió con su página «Unicorn» y **HTTP 503**. Un único reintento por recarga produjo el mismo resultado. El conector de GitHub recuperó después el contenido completo del archivo en `628e246116ed437b4b101376a3d3df0e0fb947bf`: **19.168 caracteres**, iguales literalmente al archivo local, blob `93251a8da074edb80ea5dcbd533fedd0b05dde62`. Eso confirma publicación y contenido, no el render que falló en el navegador.

Por tanto, se documenta **cinco de seis recorridos funcionales**, con una reserva externa explícita. Para levantarla resta abrir correctamente el documento 37 desde el enlace conservado cuando el servicio lo permita. No exige repetir la investigación, la consolidación, la auditoría ni las correcciones de los mapas, y no autoriza a declarar un cierre íntegro mientras ese resultado siga pendiente.

## 6. Límites que permanecen incluso al completar H05

La verificación de un mapa acredita la correspondencia del contenido y la navegación en el alcance observado; no cierra P08 ni convierte sus hipótesis en eficacia demostrada. Las cinco ramas del atlas y sus 53/42/8 rótulos no constituyen una propuesta de arquitectura global. P01–P07 permanecen cerradas operativamente, Creative Behavior sigue en pausa y no se construye ninguna skill ni Realization Engine.

La evidencia nueva completa la verificabilidad actual. Los fallos del conector y la ausencia histórica de un readback completo siguen documentados; no se reescribe el resultado de la auditoría independiente original.

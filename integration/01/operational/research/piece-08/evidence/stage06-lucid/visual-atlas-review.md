# H05 — Inspección visual focal de las ramas del atlas

## Alcance y condición de la revisión

Inspección realizada el **2 de diciembre de 2026** por el agente documental de recuperación de H01/H02, sobre las exportaciones posteriores a los ajustes de continuidad del atlas. Es una comprobación nueva y focal de estas evidencias visuales, **no una nueva auditoría independiente**, ni una repetición de la auditoría integral de P08.

Se observaron efectivamente las imágenes mediante un visor. Se examinaron la lectura de los rótulos, la integridad visible de sus líneas, la separación entre textos y conectores y la posibilidad de reconocer los padres y las ramas dentro de cada región exportada. El resultado se refiere a los píxeles identificados abajo. No se deduce de los recuentos del mapa ni de la mera existencia de archivos.

## Evidencias identificadas

| PNG observado | Dimensiones | Bytes | SHA-256 |
| --- | --- | --- | --- |
| [Creative Engine](images/atlas-creative-after.png) | 2563 × 5888 | 305110 | `f9022dbb6b59de15b84b8aa7d0576cfbc744c788b8c53c275bf3c77e6642ef6b` |
| [Realization Engine](images/atlas-realization-after.png) | 2088 × 4759 | 287381 | `ce9b1bb57e74bc44a88ede0231ab54cc84fa10d1908ca8a5b41ab59780797248` |
| [Enriquecimientos propios](images/atlas-enrichments-after.png) | 1264 × 920 | 43089 | `31b6e811df635b9d5a3b5cbe94a35725e81ffa94fe9fe075e49205fb1daad9d2` |

Los tres originales se mantuvieron intactos. Para evitar que la altura de las dos primeras imágenes obligara a reducir excesivamente el texto, se observaron bandas temporales de anchura completa, obtenidas con `PIL.Image.crop` sin reescalado. Las coordenadas siguientes usan la convención `(izquierda, superior, derecha, inferior)`, con origen en la esquina superior izquierda del PNG:

| Evidencia | Regiones realmente observadas |
| --- | --- |
| Creative Engine | Imagen completa; bandas `(0, 0, 2563, 2000)`, `(0, 1944, 2563, 3944)` y `(0, 3888, 2563, 5888)`; detalle de CE-F29 `(0, 2340, 700, 2450)` |
| Realization Engine | Bandas `(0, 0, 2088, 2000)`, `(0, 1450, 2088, 3450)` y `(0, 2759, 2088, 4759)` |
| Enriquecimientos propios | Imagen completa `(0, 0, 1264, 920)` |

Las bandas se solapan y cubren toda la altura de sus respectivos PNG. Un rótulo que cruza el borde de una banda se comprueba en la banda contigua; ese corte temporal no se atribuye al original. Los recortes son auxiliares reproducibles a partir de estas coordenadas y no son una dependencia del informe.

## Creative Engine

La rama violeta conserva una jerarquía perceptible de hojas, agrupaciones temáticas y padre **CREATIVE ENGINE — Concebir e imaginar; discernir el valor**. Se pudieron seguir visualmente las cuatro familias principales: realidades, acción y transformación; representaciones, computación y creación compartida; observación, lenguaje y expresión artística; y juicio, referencias y evidencia.

En la zona superior se leen completos los rótulos de acción y continuidad, incluidas CE-F06, CE-F07 y CE-F11, y sus conexiones a «Acción, compromiso y continuidad». También son visibles las agrupaciones de identidad y relaciones, tiempo y memoria, y transformación de mecanismos. Los textos largos se distribuyen en dos líneas con separación respecto a la hoja siguiente; no se observaron líneas de texto cubiertas por los conectores.

La zona intermedia permite distinguir las hojas de mediación, evidencia, operaciones y representaciones, y sus respectivos padres. CE-F19 conserva completo el rótulo «Operación intelectual y distribución del trabajo entre persona y medio». Se comprobó además CE-F29 en un recorte específico: se lee entero «Evidencia, afirmación, interpretación y posición pueden divergir», incluido su identificador. La proximidad aparente al margen en una vista reducida no corresponde a un rótulo truncado; el detalle conserva espacio blanco a su izquierda.

En la zona inferior se leen las descripciones del atlas de materiales y los rótulos CE-A01–CE-A10 y CE-J01–CE-J05. Las ramas de composición, apertura interpretativa y juicio permanecen diferenciables. CE-J05 ocupa dos líneas sin colisionar con los rótulos cercanos. No se observó truncamiento de una hoja Creative, solapamiento entre textos ni un cruce de curvas que ocultara el nombre de una agrupación.

La conexión que sale del padre Creative continúa fuera del borde derecho de esta exportación regional. En el borde inferior aparece contexto de la rama roja vecina EN01, cuyo conector continúa fuera del encuadre. Esos límites no muestran la totalidad del lienzo; no constituyen, en esta imagen, evidencia de una pérdida de nodos Creative.

## Realization Engine

Las bandas cubren la rama magenta desde las hojas de forma material hasta las de evidencia de oficio. Se observa el padre **REALIZATION ENGINE — Patrimonio independiente de oficio artístico y técnico**, con sus seis familias: forma material; tiempo y sonido; operaciones y continuidad; representaciones y computación; referencias y agencia compartida; y evidencia material.

Los rótulos de RE-M01–RE-M07 y RE-T01–RE-T06 se leen completos. RE-M02 mantiene ambas líneas de «Dibujo, área de acción y geometría significativa pueden ser diferentes». La familia temporal conserva separados sus seis conectores y las descripciones de sonido, desarrollo de identidad, contrapunto, forma abierta y acceso al tiempo.

En las bandas centrales se distinguen los ocho rótulos de operaciones, incluido RE-O02, y su reunión en «Operaciones, estado y continuidad». Las nueve hojas de representaciones conservan sus identificadores y líneas completas; RE-C01 se lee hasta «persona y medio», sin recorte en el borde derecho. Los conectores de esa familia convergen en su padre sin pasar sobre los textos.

La zona inferior muestra completas las cinco hojas de referencias y agencia compartida y las siete de evidencia. RE-E04 distingue registro material y experiencia equivalente; RE-E07 mantiene la delimitación de qué quedó resuelto y qué sigue sin evidencia. No se observaron colisiones entre esos rótulos, sus curvas o los nombres de las agrupaciones.

La imagen incorpora contexto de continuidad en su parte superior y de «Fuentes, decisiones y trazabilidad» en la inferior. Los trazos que conducen hacia el resto del atlas salen por los límites de la región. Esta inspección no trata esos fragmentos de contexto como una exportación completa de aquellas otras ramas.

## Enriquecimientos propios

Se observaron completas las ocho hojas EN01–EN08, sus dos líneas de texto y la unión de sus conectores rojos al padre **ENRIQUECIMIENTOS PROPIOS**. La separación vertical permite distinguir cada hoja; las curvas no cubren texto. El subtítulo del padre se lee entero: «Correspondencias desarrolladas; no eficacia demostrada».

EN02 conserva la diferencia entre transformar una propuesta y transformar un compromiso; EN03 mantiene el estatuto de lo que falta; EN08 distingue continuidad de acción, razonamiento y expresión. Estas son observaciones de los rótulos visibles, no una nueva validación de los desarrollos intelectuales enlazados. La conexión del padre hacia el resto del atlas sale por el borde derecho, coherente con el alcance regional de esta exportación.

## Resultado y límites

**No se detectó un defecto visual bloqueante en las tres regiones revisadas.** Los rótulos propios se pudieron leer completos y sus agrupaciones se pudieron seguir; no se observaron solapes que ocultaran contenido ni recortes de las hojas propias en los bordes de los PNG. Quedan registrados los conectores y fragmentos de ramas vecinas que exceden el encuadre.

Este resultado no certifica legibilidad a cualquier escala: las dos ramas altas requieren ampliación o desplazamiento para leerlas cómodamente. Tampoco acredita accesibilidad universal, comportamiento con lectores de pantalla, contraste conforme a una norma, interacción por teclado o uso en todos los dispositivos. La disposición observada en una exportación no demuestra por sí sola la persistencia posterior del documento vivo.

La comprobación de navegación y la comparación integral de datos pertenecen a los registros específicos de H05. Este agente no realizó esas pruebas y no convierte un enlace escrito o un rótulo visible en un destino abierto con éxito. La aceptación conjunta de H05 debe integrar esos registros con esta inspección focal, manteniendo las reservas que efectivamente resulten de ellos. El dictamen independiente original y la potestad del propietario para aprobar P08 permanecen sin alteración.

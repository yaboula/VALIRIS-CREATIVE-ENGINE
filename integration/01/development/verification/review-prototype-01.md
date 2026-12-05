# Revisión proporcionada de la primera distribución integrada

**Objeto:** `prototype-01`, manifiesto SHA-256 `881715b65933bd145ced603cc5b398203d7f6736a31a2f9a6f36a249bf5b5db9`. Es una versión de trabajo; los ejemplos continúan refinándose. Esta revisión pertenece a la autoverificación del equipo constructor y no constituye una auditoría independiente.

## Resultado y pruebas ejecutadas

La distribución pasa el verificador integrado antes y después de las pruebas negativas. Las ocho mutaciones, aplicadas exclusivamente a copias temporales, se detectaron con el error previsto: corrupción, skill ausente, escape de ruta, nombre duplicado, archivo adicional, núcleo truncado con hashes recalculados, enlace operativo roto con hashes recalculados y symlink hacia fuera. La prueba de núcleo recortado falló exclusivamente por la identidad canónica fija; la de enlace roto, por su dependencia real. No dependen de dejar deliberadamente un manifiesto desactualizado. Registro: [negative-prototype-01.json](negative-prototype-01.json).

Se corroboraron además **712 declaraciones de procedencia**, consultando cada par `source_commit:source` en los objetos Git exactos y comparando el blob observado con el manifestado: **cero discrepancias**. Esto verifica una relación que el control autónomo de hashes no puede autenticar por sí solo. Las identidades de la entrada y del instrumental revisado se conservan en [source-claims-prototype-01.json](source-claims-prototype-01.json).

Se reconstruyó efectivamente la traza multipartes incluida, en una copia temporal: dos partes, **13.935.194 bytes**, SHA-256 `ca7c3187485fc0f2b89532b25797e1ff05e734bd1a95cc9d5f2f80418b8ac01e`. Se comprobaron partes, suma concatenada y archivo final. No hubo red, cambios de fuentes ni nueva ejecución del ensayo histórico. Registro: [recovery-prototype-01.json](recovery-prototype-01.json).

## Entrada, autonomía y preservación

La entrada común distingue las responsabilidades Creative/Realization, selecciona por contribución situada y separa disponibilidad, pertinencia, lectura, uso y aportación. Las doce filas del catálogo son alternativas de juicio. Los tres pasos de START se identifican expresamente como instrucciones de entrada, sin convertirlos en una metodología universal.

La continuidad reutiliza los dos recursos originales sobre un mismo soporte de proyecto; no añade una memoria paralela ni una entrega entre motores. El puente existente delimita refinamiento y reconsideración conceptual, con adopción dentro de la autoridad ya concedida. Los estados históricos de las fuentes —incluida la referencia a un Realization futuro— quedan contextualizados por la entrada actual y no se borran.

El constructor exige un destino nuevo fuera del repositorio fuente y coteja los bytes y modos seleccionados con la base aprobada. La selección reutiliza el inventario Creative y el cierre operativo RC2. Las proyecciones afectan navegación/estado administrativo; sus originales exactos se conservan como texto inerte con procedencia. No hay copias `.agents` activas; los doce núcleos canónicos se usan directamente. El acceso por archivos no depende de instalación nativa ni de un proveedor. Las reservas se mantienen en LIMITATIONS y en los expedientes originales.

No se identificó un motivo para modificar fundamentos, fusionar especializaciones o añadir coordinación. Los siguientes hallazgos son correcciones administrativas pequeñas sobre la distribución en curso.

## Hallazgos puntuales

| ID | Observación concreta | Ajuste recomendado |
|---|---|---|
| INT-V01 | El manifiesto Realization proyectado conserva `distribution_policy.verify_integrity_and_resources = scripts/verify_distribution.py`. Ese verificador original exige cinco entradas `.agents` y campos del manifiesto anterior, ausentes por diseño en la raíz integrada. README/USAGE ya explican que no debe aplicarse al conjunto; el campo operativo sigue indicando lo contrario. | Proyectar el campo al comando integrado y conservar explícitamente la referencia anterior como histórica. El original del manifiesto ya está preservado; no requiere cambiar el verificador histórico. |
| INT-V02 | USAGE recomienda mantener los archivos materializados fuera de la copia limpia, pero el recuperador original escribe obligatoriamente el `output` del índice dentro de su raíz de misión. El comando `--help` no ofrece destino externo. La recuperación funciona; falta concretar dónde ejecutarla. | Indicar que se utilice una copia de trabajo completa para reconstruir, o que se aparte después el resultado. No sugerir un parámetro de destino inexistente. |
| INT-V03 | Los ejemplos de consulta muestran `catalog.py --skill …`; ese comando devuelve metadatos/ruta y no lee el núcleo. El programa dispone de `--read`, que no aparece en los ejemplos de entrada. | Añadir una muestra `--skill … --read` o precisar que la consulta entrega una ruta cuya lectura es un paso distinto. No implica activación automática. |

Los hallazgos no invalidan los dictámenes canónicos. INT-V01 sí conviene cerrar antes de etiquetar la navegación administrativa definitiva. INT-V02/03 aclaran el uso sin añadir mecanismos.

## Economía de acceso y profundidad

Medición exacta de bytes y recuento `len(text.split())`, que incluye metadatos, tablas y código. **No se han medido ni estimado tokens**, latencia o consumo de contexto por tarea. Todas las rutas y hashes de las superficies medidas están en [context-economy.json](context-economy.json).

| Superficie de lectura | Archivos | Bytes | Unidades separadas por espacios |
|---|---:|---:|---:|
| Primera entrada explícita: START + ORIENTATION | 2 | 11.374 | 1.367 |
| Incluyendo además AGENTS | 3 | 12.509 | 1.511 |
| Orientación común sola | 1 | 7.944 | 964 |
| Catálogo JSON, como alternativa de consulta | 1 | 6.568 | 548 |
| Todos los núcleos Creative | 7 | 89.454 | 11.824 |
| Todos los núcleos Realization | 5 | 75.391 | 10.368 |
| Todos los recursos próximos Markdown | 26 | 435.237 | 54.908 |
| Los ocho recursos compartidos originales | 8 | 72.050 | 7.979 |
| Lectura indiscriminada de núcleos y recursos próximos | 38 | 600.082 | 77.100 |

La entrada común añade un coste pequeño pero real, que resulta relativamente más visible en un encargo localizado. Su diseño permite seleccionar un núcleo y profundizar según la decisión, sin exigir leer las 38 piezas. Tampoco obliga a releer todos los recursos comunes al cambiar de oficio. Esto describe superficies disponibles; no demuestra un ahorro neto frente a los motores anteriores, que ya permitían lectura progresiva.

AGENTS, START y ORIENTATION comparten algunos principios con propósitos distintos: puntero de entrada, instrucciones de utilización y juicio de pertinencia. La tabla humana y el catálogo JSON ofrecen dos accesos al mismo conjunto; no deben interpretarse como cargas acumulativas obligatorias. Los dos textos de continuidad profundizan en perspectivas complementarias del mismo registro.

La unión de fuentes contiene **545 rutas Creative y 570 rutas de la selección Realization**, con **411 rutas compartidas**, por lo que se conservan **704 rutas originales únicas**. Esas rutas comunes suman **30.570.548 bytes** almacenados una sola vez. Es una economía real de archivo, no una estimación de tokens.

El paquete de trabajo completo ocupa 80.289.918 bytes e incluye 790 archivos. Hay 18 grupos de bytes idénticos en rutas distintas, equivalentes a 723.791 bytes adicionales. Los grupos mayores son copias de fuente y capturas que preservan estados de los ejemplos, y registros históricos que conservan momentos distintos de verificación. Su identidad binaria no justifica borrar su procedencia. Los ejemplos aún cambian, por lo que estas cifras deben identificarse como medición de `prototype-01`.

El patrimonio normal se recupera directamente como archivos locales completos. Los índices remiten a núcleos, capítulos, condiciones y expedientes; una lectura de índice no se cuenta como lectura de esos contenidos. La única traza histórica seleccionada en partes es opcional para utilizar los motores y su recuperación real ha quedado verificada. La documentación evita confundir toda la colección almacenada con contexto cargado.

## Alcance final de esta revisión

Se han comprobado estructura, integridad, procedencia declarada, fallos concretos del verificador, recuperación documental y claridad de la entrada. No se han evaluado aquí los resultados artísticos de los ejemplos en curso ni su ejecución completa, recepción humana, activación nativa o superioridad comparativa. Esas afirmaciones deben corresponder a sus evidencias propias, conservando las reservas ya establecidas.

# S021 — oma-brainstorm / TRIZ-lite: transformar un acoplamiento funcional

Fecha: 2026-12-02. Candidata D044. Estudio documental de la unidad delimitada, **completo en su contenido intelectual y dependencias de interpretación declaradas**; no auditoría del runtime OMA, instalación, ejecución ni prueba de eficacia. Añade **una formulación candidata**, S021-K01. Las distribuciones equivalentes y el benchmark histórico no cuentan como nuevas skills.

## 1. Identidad, versión y cobertura

Repositorio [first-fluke/oh-my-agent](https://github.com/first-fluke/oh-my-agent), commit fijado `7911db81de9a69094effe36a53692d8f080d5735` (2026-12-01). No pertenece a las 790 rutas históricas: D044 se descubrió en la tanda anterior y tenía lectura preliminar de entrada y TRIZ-lite. La selección actual responde a una laguna de invención funcional, no al título de la colección ni a su popularidad.

| Material | Lectura y objeto | Blob |
|---|---|---|
| [Entrada canónica](https://github.com/first-fluke/oh-my-agent/blob/7911db81de9a69094effe36a53692d8f080d5735/.agents/skills/oma-brainstorm/SKILL.md) | Íntegra; 7497 bytes. Propósito, transiciones, dependencias y reglas. | `b4657d85c0cd7b71a685aca88fdbd0dde2874055` |
| [resources/triz-lite.md](https://github.com/first-fluke/oh-my-agent/blob/7911db81de9a69094effe36a53692d8f080d5735/.agents/skills/oma-brainstorm/resources/triz-lite.md) | Íntegra; 5007 bytes. Núcleo generador seleccionado. | `75a34f05169270dd34c1196cf0ddc55eb15612b4` |
| [.agents/workflows/brainstorm.md](https://github.com/first-fluke/oh-my-agent/blob/7911db81de9a69094effe36a53692d8f080d5735/.agents/workflows/brainstorm.md) | Íntegra. Clarificación, propuestas, selección, revisión y persistencia. | `194507a7292b11bfc6df2e5f2d00b80fe9ecb74a` |
| `_shared/core/context-loading.md`, `clarification-protocol.md`, `quality-principles.md`, `skill-routing.md` | Íntegros. Distinguen índice de carga y dependencias condicionales de instrucciones siempre activas. | `2b0f41c6…`, `716d1b31…`, `1c69aa0c…`, `733d1091…` |
| `_shared/core/execution-policy.md`, `code-intelligence.md` | Íntegros. Autorización, verificación y proveedor de navegación de código. | `50cf00c7…`, `05915ed0…` |
| `_shared/runtime/memory-protocol.md`, `event-spec.md` | Íntegros. Estado durable, decisiones y condiciones de gates; no contenido de invención. | `3040e685…`, `fcef4ec5…` |
| README raíz y LICENSE | Íntegros. Contexto de colección, afirmaciones y permiso MIT, copyright 2026 Eunkwang Shin y Gahyun Kim. | `04db832f…`, `f07f5a94…` |
| Tres entradas de distribución/histórica y `benchmarks/README.md` | Íntegros o comparación textual íntegra con la entrada leída. Delimitan equivalencia y evidencia. | Véase §2. |

Son 17 textos inspeccionados; la cifra acredita cursor documental, no cobertura disciplinar. El árbol recursivo no truncado se verificó en el mismo commit. El manifiesto de integración conserva hashes completos.

**Fuera del alcance:** implementaciones CLI y hooks, instaladores, protocolos por proveedor, agentes PM/QA/arquitectura completos, referencias compartidas condicionales no activadas por el contenido generador, imágenes y artefactos ejecutables del benchmark. No bloquean la comprensión de TRIZ-lite; sí impiden afirmar que se auditó o validó el sistema OMA. El protocolo de carga dice que las referencias condicionales se cargan por necesidad, por lo que no se trató todo el repositorio como dependencia inseparable.

## 2. Distribuciones y linaje: qué es realmente la misma unidad

La entrada en `skills/oma-brainstorm/SKILL.md`, blob `53872a3d27a2829852a1c16faddcb3cbbfc45655`, conserva el cuerpo y reescribe rutas de dependencias a `references/_shared/`, además del formato YAML de la descripción. La entrada `.claude-plugin/directory/skills/oma-brainstorm/SKILL.md`, blob `f8c46bb79514e066d3258bf8d7c54429034f23de`, cambia sólo ese formato de frontmatter. El árbol confirma el mismo blob para la distribución frontend. Las cuatro copias actuales de TRIZ-lite comparten el blob `75a34f…`; no son corroboraciones independientes. El workflow distribuido en `com.firstfluke.oma/` tiene el mismo blob que el canónico.

La entrada guardada en `benchmarks/runs/oma/.agents/skills/oma-brainstorm/SKILL.md`, blob `c1f81bb9a132b3f6dc7f133133b4fa9ea867b811`, es diferente: fuerza dos o tres propuestas, conserva un flujo antiguo de aprobaciones y **no incluye el mecanismo TRIZ-lite ni su referencia**. El árbol de esa instantánea tampoco contiene ese recurso. La comparación evita atribuir al componente actual un resultado de una versión anterior.

La fuente se presenta como adaptación ligera de TRIZ para software/UX. No identifica bibliografía primaria para cada reformulación ni prueba filiación textual con otra skill. No se la presenta como el método TRIZ completo, como obra original de sus principios ni como equivalente a [S026](S026-thinking-triz.md). La licencia MIT permite reconocer un permiso explícito para esta distribución; no convierte toda la literatura TRIZ o todo material enlazado en contenido MIT.

## 3. Lógica efectiva: localizar el generador dentro de la orquestación

La entrada prepara una decisión de diseño para planificación: entender intención, aclarar restricciones, explicar alternativas, seleccionar, detallar, revisar y guardar. El workflow exige comentarios por secciones y revisión con varias perspectivas, pero reutiliza autorización y decisiones existentes. Sería incorrecto describir la versión estudiada como una petición ciega de permiso en cada paso.

La revisión con perspectivas separadas puede examinar una propuesta. El propio workflow reconoce que una revisión en el mismo contexto conserva conocimiento del autor y no es realmente ciega; propone contexto fresco para ciertos casos. Todo ello pertenece al control del trabajo. **No explica de dónde sale una alternativa funcional distinta.** Ni los eventos de decisión, ni el documento aprobado, ni el número de revisores prueban invención.

El componente generador está en TRIZ-lite:

1. Una mejora produce un deterioro bajo la solución actual, o las alternativas sólo ajustan el mismo parámetro.
2. Se explicita el beneficio buscado, lo que empeora y por qué el compromiso actual resulta insuficiente.
3. Un resultado ideal orienta la búsqueda hacia el beneficio con poca maquinaria adicional.
4. Se traducen principios pertinentes a semillas concretas y se comprimen por mecanismo.
5. Cada propuesta vuelve a restricciones, esfuerzo, riesgo residual y razón de elección.

La fuente conserva doce principios adaptados: segmentar, retirar, diferenciar localmente, combinar, anticipar, preparar protección, invertir, dinamizar, actuar periódicamente, intermediar, autoservicio y sustituir un acoplamiento directo. Su valor no está en recitar esos nombres. Por ejemplo, retirar trabajo de una consulta, anticiparlo cuando cambia la información y compartir su resultado pueden describir **un solo mecanismo**, aunque se etiqueten con tres principios.

El ejemplo de métricas es pequeño pero reconstruible: reducir el intervalo de consulta aumenta frescura y carga; un agregador que recibe cambios y conserva un resultado de lectura modifica esa relación; un sondeo compartido reduce multiplicación por lectores, aunque conserva periodicidad y obsolescencia. La fuente admite que ajustar el intervalo puede ser suficiente y que una opción de menor alcance puede convenir. No equipara «estructural» con mejor.

## 4. Delta frente al patrimonio

R04 ya separa finalidad y forma habitual, y permite variar actor, tiempo, escala o método ante una tensión pertinente. S004-K05 protege variación sustancial; R01 distingue mecanismos bajo títulos; R03 reclama comparación; P02 ya exige dependencias, condiciones y cobertura de valor. No se recuentan como descubrimientos de OMA.

La diferencia conservable es más específica: **hacer del acoplamiento que produce la pérdida el objeto de transformación**, en lugar de limitarse a variar dimensiones de la solución. El beneficio no procede de usar la palabra contradicción. Procede de proponer otra relación causal: qué dispara trabajo, qué se comparte, dónde reside una decisión, qué debe permanecer unido y qué podría dejar de estarlo.

Se volvió a leer el R04 literal y el resultado P02-01 en la base `a4613cb991a23520abfe78f459a36561a982f134`: aquella comparación no mostró un mecanismo sustancialmente distinto atribuible a R04. Esta investigación documental no invalida ese resultado ni demuestra que TRIZ-lite hubiera cambiado el piloto. Tampoco reutiliza sus comprobaciones de materiales como un hallazgo nuevo.

El resultado ideal no recibe una K independiente: separar fin y forma y evitar maquinaria innecesaria ya está presente en R04 y S003. La lista de principios tampoco se convierte en doce K. Su utilidad depende de concretar una transformación; S026 desarrolla dos operaciones con mayor precisión.

## 5. S021-K01 — Transformar la relación que hace costoso conseguir el beneficio

**Formulación propia.** Cuando satisfacer una necesidad deteriora otra bajo el mecanismo actual, puede abrirse una alternativa identificando la regla o dependencia que las acopla y cambiando esa relación. La propuesta debe explicar por qué la mejora deja de producir el mismo perjuicio, en qué condiciones y qué coste o pérdida reaparece en otro lugar.

**Mecanismo generador.** Una expresión como «más frescura exige más carga» todavía puede esconder que cada lector vuelve a calcular lo mismo. Variar el intervalo recorre el compromiso. Hacer que la producción de un cambio prepare un resultado compartido altera quién provoca el coste y cuándo. Esta explicación permite generar una familia distinta sin afirmar que el coste desaparece: puede desplazarse a cada escritura, al mantenimiento de un resultado derivado o a la recuperación tras fallo.

**Ejemplo hipotético de producto.** Una herramienta de ensayo musical comparte un orden de piezas que puede cambiar hasta el último momento. El sistema actual comunica cualquier edición a todos los participantes. Aumentar avisos preserva actualización y perturba concentración; reducirlos deja a intérpretes trabajando con un orden antiguo. Cambiar sólo la frecuencia conserva ese acoplamiento.

Una transformación posible separa *editar el borrador* de *declarar un cambio que afecta al ensayo*: quien coordina puede acumular cambios exploratorios y publicar una revisión identificable; cada participante ve qué parte de su intervención cambia y puede reconocer esa revisión. El beneficio no nace de un botón de confirmar, sino de que un movimiento exploratorio deja de tener por consecuencia automática interrumpir a todos, mientras una modificación comprometida sí tiene un destinatario y un significado definidos. Otra transformación usa el cambio de turno como ocasión de actualización: puede convenir cuando existe un relevo claro, pero fallar si una pieza empieza inmediatamente.

Son propuestas analíticas, no funciones adoptadas ni experimentos. Ninguna asegura que todos reciban, lean o recuerden el cambio. Si la promesa exige sincronización instantánea de todas las personas sin interrupción alguna, la contradicción sigue sin resolverse. El sistema necesita expresar el estado de recepción y sus límites, y puede requerir otro acuerdo de trabajo.

**Contraejemplos.** Si un ajuste moderado ya satisface las necesidades, introducir borradores, revisiones y reconocimientos puede empeorar el producto. Si la tensión procede de objetivos humanos incompatibles —por ejemplo, una persona exige veto y otra independencia total sobre la misma decisión— cambiar un canal de notificación no resuelve el desacuerdo. Y añadir un estado «actualizado» sin un hecho que lo sustente sólo oculta el perjuicio.

**Cuándo aporta.** Con una pérdida concreta y una relación manipulable: trabajo repetido, propagación automática, sincronía innecesaria, acoplamiento entre exploración y compromiso. No necesita que se cumpla una plantilla rígida de estados opuestos ni que toda tensión sea eliminable.

**Conexiones y destino.** R04 ofrece dimensiones de variación; esta K orienta cuál merece variarse por su función causal. S018 permite explicar la nueva cadena intención–efecto; S019 ayuda a decidir si revisión y participación tienen identidad propia; S016 distingue selección y compromiso. Destino principal Creative P01/P02 y, según el caso, P03/P05. Realization necesitaría implementar y comprobar propagación, identidad y recuperación; esa realización no se decide aquí.

**Estatuto de evidencia.** Derivación conceptual de los pasos de contradicción, resultado ideal, semillas y compresión de propuestas de `resources/triz-lite.md`, más elaboración propia. No se afirma que el procedimiento produzca novedad o superioridad frente a la capacidad nativa.

## 6. Tensiones, no transferencia y evidencia

El número de archivos no mide trivialidad conceptual. La prohibición de TRIZ-lite para cambios de uno o dos archivos pertenece al contexto de coding de la fuente y no sirve como criterio de pertinencia creativa. La selección obligada de tres a cinco principios tampoco se transfiere: una transformación fecunda puede bastar y una lista mayor no mejora por sí sola el pensamiento.

La frase «resultado ideal» puede inducir a borrar restricciones constitutivas. Conviene conservar qué beneficio se persigue y qué condición se imagina cambiada. Suponer información perfecta no produce un mecanismo para obtenerla; suponer confianza no resuelve autoridad ni consentimiento. Tampoco toda mejora que desplaza trabajo tiene menor coste total.

El [benchmark publicado](https://github.com/first-fluke/oh-my-agent/blob/7911db81de9a69094effe36a53692d8f080d5735/benchmarks/README.md), blob `aa816149274a1f589870c0dbfb328aa1bb49562c`, compara cinco configuraciones en una construcción por configuración y reconoce límites de comparabilidad. Sus cinco ejes mezclan funcionamiento, entregables, aspecto, ingeniería y eficiencia. No aísla TRIZ-lite; la entrada histórica inspeccionada ni siquiera lo contiene. Se leyó el informe, no se reprodujeron ejecuciones, inspeccionaron capturas ni auditaron evaluadores. Sus cifras no acreditan eficacia generadora de S021.

No se transfieren el workflow de planificación, las revisiones obligatorias, gates de runtime, cuotas, selección de proveedores o política general del agente. P01–P07 permanecen cerradas operativamente, Creative Behavior en pausa y el contenido de esta K queda como patrimonio candidato.

## 7. Cierre del estudio y cursor

El pendiente intelectual D044 queda resuelto para la unidad actual delimitada. No resta lectura material del núcleo, workflow o ocho dependencias de interpretación seleccionadas. La colección, el runtime y el corpus visual del benchmark conservan exclusión expresa; no se convierten en unidades cerradas por asociación.

La aportación es acotada: una forma más precisa de buscar cambios de mecanismo a partir de una pérdida causal, con ejemplo y límites. No demuestra suficiencia de P08 en invención. La separación de estados y la reutilización funcional de recursos se desarrollan en S026; provocación, familias de posibilidades y desplazamiento de restricciones en S027. Las fuentes científicas complementarias permanecen aparte en C004.


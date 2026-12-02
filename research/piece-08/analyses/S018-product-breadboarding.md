# S018 — Breadboarding: explicación funcional de una experiencia y sus límites

Fecha del estudio: 2026-12-02. Estado: **estudio documental completo de la unidad delimitada**, con contraste de linaje y de una unidad hermana. No se instaló, invocó ni ejecutó ninguna skill o script externo. No se ha comprobado eficacia creativa, usabilidad ni corrección de los sistemas usados como ejemplos.

## 1. Identidad, alcance y procedencia

Unidad inventariada: `shreyas-makes/agent-skills/product-breadboarding/SKILL.md`, fila **0076** del inventario histórico de 790 rutas. Snapshot: commit `3864a12cc72e5b74d77ab898a2102bad9a433ac1`, blob `f6a0d648de30aad84680437c0072f7f28e3cb39d`. [Archivo fijado](https://github.com/shreyas-makes/agent-skills/blob/3864a12cc72e5b74d77ab898a2102bad9a433ac1/product-breadboarding/SKILL.md).

El cuerpo completo coincide con `rjs/shaping-skills/breadboarding/skill.md`, commit `23e32c1ee2293595906d0d55f44424427afa7bac`, blob `61c4728710174bebbde060adaec8201231121b44`. Un diff estático muestra únicamente cambios de `name` y `description` en el frontmatter. [Fuente de la familia](https://github.com/rjs/shaping-skills/blob/23e32c1ee2293595906d0d55f44424427afa7bac/breadboarding/skill.md). El repositorio de rjs vincula el trabajo a Ryan Singer y a Shape Up. Esto verifica equivalencia documental del mecanismo; no se ha reconstruido el commit concreto de importación entre repositorios, y no se presenta la relación como un fork GitHub demostrado.

El [README de rjs](https://github.com/rjs/shaping-skills/blob/23e32c1ee2293595906d0d55f44424427afa7bac/README.md) declara obsoletas estas skills y dice que su autor dejó de utilizarlas después de Opus 4.6. Es una declaración de vigencia de su práctica, no un experimento que invalide el conocimiento del documento. Los formatos de automatización tampoco quedan avalados por ser una adaptación de una metodología conocida.

**Licencia:** no se localizó LICENSE/NOTICE de alcance general en ninguno de los dos árboles completos, y las metadatas GitHub no identificaron licencia global. Las licencias existentes en shreyas corresponden a otras unidades o recursos y no se extienden a esta. Se conserva análisis original y enlaces; no se recomienda reutilización literal de instrucciones. No es un dictamen jurídico.

### Archivos pertinentes y cobertura

| Fuente y archivo | Blob | Cobertura y función |
| --- | --- | --- |
| shreyas: `product-breadboarding/SKILL.md` | `f6a0d648de30aad84680437c0072f7f28e3cb39d` | Íntegro, 1.655 líneas del contenido recuperado: conceptos, procedimientos, notación, ejemplos A/B y slicing. |
| shreyas: `product-breadboard-review/SKILL.md` | `99ab24c038879e71725567f5b9659a8f8ba663cf` | Íntegro; contraste de una unidad hermana, fila 0075. No se contabiliza como segundo estudio S completo. |
| shreyas: `README.md` | `aec2fa34ca3d2523b0f7615f91cd5dc8bad555cd` | Íntegro; organización de la colección. No ofrece atribución ni permiso general que resuelvan esta unidad. |
| rjs: `breadboarding/skill.md` | `61c4728710174bebbde060adaec8201231121b44` | Texto completo recuperado y comparado; cuerpo idéntico al ya leído, frontmatter examinado. |
| rjs: `breadboard-reflection/skill.md` | `5e33fb29827ae1f73fe979cb2c2a04b18e3d37fe` | Texto completo comparado con review: cambia frontmatter añadido y nombre de invocación; mecanismo restante equivalente. |
| rjs: `README.md` | `43e3598a5144c5cf493929e8f4f8e090859bdb55` | Íntegro; origen declarado, alcance, obsolescencia y hook opcional. |
| rjs: `hooks/shaping-ripple.sh` | `3153851bb1a27e9f3ff11b2255f25d95bb61b9a6` | Íntegro, inspección estática. Emite recordatorio si detecta frontmatter `shaping: true`; no verifica coherencia causal. No ejecutado. |
| rjs: `test-gfm.sh` | `26d1717a6916c0a7c2888eaeca4254612f573fd4` | Íntegro, inspección estática. Envía Markdown al renderizador GitHub y cuenta indicios de formato; no evalúa calidad del diseño. No ejecutado. |

Los árboles se recuperaron sin truncamiento. No hay referencias, activos ni evaluaciones adicionales dentro de los directorios de las dos unidades principales. Los documentos `shaping`, `framing-doc` y `kickoff-doc` de rjs son unidades distintas, no dependencias textuales necesarias para entender este mapa; no se estudiaron íntegramente. El enlace del README a un caso en X y a `rjs/tick` no se abrió: queda como antecedente localizado, no evidencia de eficacia. Los diagramas Mermaid de los ejemplos se leyeron como especificaciones; no se renderizaron ni se comprobó su interacción. Ocho archivos pertinentes leídos o cubiertos íntegramente por comparación textual, sin contar las dos copias como dos fuentes intelectuales independientes.

## 2. Qué hace realmente

La unidad transforma un recorrido o solución previamente esbozada en relaciones entre contextos, posibilidades de acción, comportamiento y estado. Distingue pertenencia, desencadenamiento y retorno de datos. Para sistemas existentes exige nombres y conexiones verificables en código; para propuestas solicita completar la explicación del comportamiento. Las tablas son su artefacto normativo; el diagrama es una vista. Después permite agrupar comportamiento en incrementos demostrables.

Su contribución potencial es explicativa: hace visibles saltos entre una intención y el resultado que se promete. No descubre por sí misma la necesidad, la idea generadora o la mejor organización de la experiencia. La activación presupone un recorrido concreto; la variante de diseño presupone partes ya concebidas. La completitud local de conexiones es el criterio de salida, acompañado de ejemplos, sin una evaluación de valor o comprensión con personas. El vocabulario técnico y la división en incrementos sitúan una parte considerable en Realization. Esta reconstrucción procede de las secciones `Use Cases`, `Core Concepts`, `Procedures`, `Key Principles`, `Slicing a Breadboard` y `Examples` de la fuente fijada.

## 3. Evaluación crítica

### La explicación causal puede enriquecer concepción sin convertirla en especificación

P02 ya exige mecanismos, condiciones y cobertura de la cadena de valor. P05 ya exige relación entre intención, acción y efecto. Por tanto, añadir una tabla de nodos no es una nueva capacidad. El aporte especializado aparece cuando obliga a identificar **qué relación falta**: quién aporta información, qué cambia, qué resultado queda disponible y cómo llega a la persona. Esa pregunta puede revelar una oportunidad funcional. La misma pregunta deja de ayudar cuando exige nombrar funciones o componentes antes de que exista una decisión conceptual suficiente.

La unidad confía en que todo resultado visible tenga un origen identificable. En una aplicación real esto permite detectar pantallas que aparentan saber algo que ningún mecanismo produce. No autoriza inventar el servicio, algoritmo o actor que falta para cerrar el dibujo. Una fuente incierta debe seguir incierta. Tampoco una obra expresiva necesita descomponer cada cualidad sensible en una cadena utilitaria.

### Tres significados de “lugar” que no deben confundirse

El texto principal define el contexto por disponibilidad perceptiva de acciones y usa el bloqueo como test; también considera backend un lugar. La unidad review identifica contextos por coacceso a estado y responsabilidad. Son criterios útiles para preguntas diferentes, pero no equivalentes. Una ventana nativa no modal puede constituir otro contexto conservando interacción con la anterior. Un inspector puede cambiar drásticamente qué puede hacerse sin que cambie una URL. Un backend puede ser una frontera de responsabilidad sin ser un lugar que la persona visite.

La inferencia propia es conservar separadas organización experiencial, visibilidad/operabilidad y responsabilidad de implementación. P03 no debe convertirse en arquitectura de módulos ni P05 en la reproducción de lo que ya hace el código. La convención de que cada posibilidad de acción pertenece exactamente a un lugar puede servir al diagrama, pero no describe todos los productos con múltiples perspectivas simultáneas.

### La abstracción necesita una razón, no una prohibición fija

`Mechanisms aren't affordances` pide omitir transformaciones internas y mecanismos de navegación; `breadboard-review` exige mostrar transformaciones significativas, configuraciones estáticas y responsabilidades reales. El principal excluye configuración fija del tipo de almacén; review la incluye si produce efectos. Se observa una tensión material, no dos fuentes que se corroboren mutuamente.

Puede resolverse intelectualmente preguntando qué transformación o condición explica una consecuencia relevante en este nivel. Normalizar un formato interno puede omitirse al concebir. Decidir qué propuestas cuentan como compatibles, anonimizar un nombre o resolver permisos cambia el resultado disponible y no puede esconderse bajo “procesar”. La respuesta no exige un nodo por función ni un sustantivo por variable.

### Completar el mapa no equivale a completar el producto

Los ejemplos revelan entradas manuales, procesos por lotes, señales y consumo posterior. Pero el formato no garantiza que estén representadas latencias, conflictos concurrentes, invariantes de permisos, cancelación, pérdida o causalidad temporal. Se puede dibujar una conexión que parece explicativa y seguir ocultando el problema principal. En el propio ejemplo A aparece `update_last_modified()` sin salida/retorno, aunque el criterio general sospecha de nodos sin conexiones. Los ejemplos no son un certificado de consistencia del método.

La prescripción de un máximo de nueve incrementos, el límite orientativo de affordances y la exigencia de UI visible son decisiones de gestión del autor. No permiten excluir una capacidad accesible por voz, una notificación, un proceso automático o una mejora de infraestructura cuyo efecto se demuestra de otra forma. El conocimiento sobre demostración transversal queda en Realization y se conecta con S003-K08/S008-K02; no se añade una K para repetirlo.

### Evidencia disponible

Hay instrucciones, diagramas y dos ejemplos extensos, no resultados de comparación con/sin skill. El hook recuerda consistencia, no la prueba. El script de Markdown detecta señales de render, no causación, creatividad o usabilidad. La equivalencia de cuerpos entre repositorios impide sumar sus apariciones como corroboraciones. Los mecanismos siguientes son formulaciones propias candidatas, no adopción de tablas, nombres, límites ni workflow.

## 4. Conocimiento candidato

### S018-K01 — Hacer explicable la transformación de intención en resultado

**Problema y mecanismo.** Ante una función que promete un resultado compuesto, seguir qué aporta cada actor o información y qué transformación permite el siguiente efecto. Buscar saltos explicativos, sin exigir detalle técnico cuando una relación conceptual basta. Se conserva la pregunta causal del breadboard; no su notación obligatoria.

**Ejemplo original.** Un sistema para compartir restos de material entre talleres promete reservar una pieza compatible. Antes de concebir una confirmación elegante, preguntar de dónde proceden medidas y estado, quién resuelve compatibilidad, cuándo deja de estar disponible y qué recibe el taller receptor. Si solo existe un anuncio libre, “reserva compatible” es una promesa sin mecanismo suficiente. La concepción puede requerir una verificación situada, una condición explícita de reserva o reconocer una incertidumbre, según decisiones autorizadas.

**Contraejemplo y límite.** Completar el mapa inventando reconocimiento automático de materiales para que todas las flechas tengan destino; o exigir que el concepto creativo incluya endpoints y handlers. La trazabilidad no demuestra que la función sea deseada ni que el algoritmo exista.

**Destino y delta.** Creative P02/P05: explicación de la cadena de efectos y detección de huecos. Realization: contraste con implementación real. Especializa la suficiencia de P02 y S003-K05; no repite R04 como técnica de invención ni demuestra ventaja frente al razonamiento nativo. Fuentes: `Procedures`, `Two flows`, `Every U that displays data needs a source`, ejemplo A.

### S018-K02 — Separar pertenencia, contexto de acción, navegación y flujo de información

**Problema y mecanismo.** En aplicaciones con vistas simultáneas, identificar qué cosa pertenece a qué ámbito, qué acción está disponible, qué cambia de contexto y qué información se actualiza sin navegación. Una relación espacial no implica control; una actualización no implica traslado.

**Ejemplo original.** En una herramienta nativa para ordenar fotografías, una colección, un montaje y un inspector pueden mostrar la misma fotografía. Cambiar exposición en el inspector no debería interpretarse automáticamente como trasladar la fotografía de colección; seleccionar un conjunto y abrir una confirmación introduce otro alcance de acción. La concepción necesita hacer comprensible qué sigue seleccionado, dónde actúa el cambio y qué permanece disponible, aunque todo viva en una ventana.

**Contraejemplo y límite.** Declarar cada componente técnico un ámbito de experiencia o decidir que cualquier ventana no bloqueante pertenece necesariamente al mismo contexto. Tampoco es preciso duplicar toda acción en todas las vistas por compartir objeto.

**Destino y delta.** Creative P03/P05/P06: distinguir relaciones antes de elegir estructura o comportamiento. Realization: modelos de estado y navegación separados cuando corresponda. Aporta vocabulario relacional al mandato de continuidad de P03; se cruza con S003-K01 y con la distinción foco/selección/activación de S016 sin sustituirla. Fuentes: `Containment vs Wiring`, `Navigation Wiring`, `Modes as Places`, contraste con `Question the places` de review.

### S018-K03 — Identificar el portador y el ámbito de continuidad de un estado

**Problema y mecanismo.** Cuando una experiencia puede retomarse, compartirse o salir del producto, distinguir quién produce estado, quién lo consume y qué soporte lo conserva. La continuidad relevante no se deduce del sitio donde se ejecutó una acción. El historial, un enlace o el portapapeles pueden portar parte de la experiencia; su alcance no es equivalente.

**Ejemplo original.** Una comparación de documentos conserva dos referencias y un filtro temporal. Un enlace compartido podría guardar esa selección, pero no las notas privadas ni un borrador local. El receptor puede ver otro resultado si sus permisos o la versión de un documento difieren. La dirección conceptual debería explicar qué se conserva y qué se recalcula, y no llamar “misma comparación” a dos realidades incompatibles.

**Contraejemplo y límite.** Prometer recuperación completa porque existe una URL, o hacer global un borrador que solo debe existir dentro de una revisión. El principio del autor de colocar el almacén donde se lee no se adopta como regla de arquitectura de datos: un estado puede tener varios consumidores y distintos regímenes de acceso.

**Destino y delta.** Creative P03/P05: ámbito semántico de continuidad y recuperación. Realization: persistencia, lectura, escritura y fronteras externas. Especializa S003-K05 y S003-K02; el estudio S016 de copia/vínculo y unidad de undo es complementario. Fuentes: `Side effects need stores`, `Place stores where they enable behavior`, `Only extract to shared areas`, ejemplo B de URL/retorno.

### S018-K04 — Abstraer sin ocultar la decisión que cambia el resultado

**Problema y mecanismo.** Decidir el nivel de detalle por la consecuencia que se necesita comprender. Un subsistema puede permanecer resumido si sus entradas, resultado, condiciones y efectos relevantes quedan visibles. Una transformación merece hacerse explícita cuando altera significado, elegibilidad, alcance o control, aunque técnicamente sea pequeña.

**Ejemplo original.** En un archivo de memoria familiar, “reunir testimonios” puede resumir búsqueda y carga de datos, pero no debe ocultar que dos relatos con nombres parecidos se fusionan automáticamente. Esa decisión modifica identidad y evidencia. El concepto puede conservarla como propuesta revisable, distinguir coincidencia de equivalencia y mantener procedencia, sin diseñar todavía la implementación del cotejo.

**Contraejemplo y límite.** Modelar cada función de formato y cada componente de layout hasta hacer ilegible la decisión; en el extremo opuesto, llamar “IA” a un nodo que decide pertenencia, confianza y publicación. Una entrada y una salida no bastan para garantizar una buena abstracción si hay efectos laterales o restricciones compartidas.

**Destino y delta.** Creative P02/P03/P05: explicación proporcional de mecanismos. Realization: fronteras y contratos técnicos verificables. Es una resolución crítica propia de la tensión entre el principal y review; no una nueva regla textual común a ambos. Complementa S009-K01 sobre madurez, pero añade el criterio de transformación semánticamente decisiva. Fuentes: `Mechanisms aren't affordances`, `Chunking`, review `Function signatures are contracts` y `Trace the full call chain`.

### S018-K05 — Concebir la convergencia de entradas distintas sobre una misma realidad

**Problema y mecanismo.** Cuando varias acciones o participantes modifican una entidad compartida, examinar cómo confluyen sus efectos, qué condiciones deben mantenerse y qué consumidores necesitan conocer el cambio. El recorrido de una sola persona puede parecer completo mientras el producto global resulta contradictorio.

**Ejemplo original.** En un huerto colectivo una necesidad de riego puede cambiar por una observación de campo, una contribución declarada o una revisión tras lluvia. Los tres sucesos no significan lo mismo. La concepción debe preservar quién observó qué, cuándo cambió la necesidad y qué ocurre con un compromiso pendiente; no basta con que los tres caminos terminen en una casilla “completado”. Este examen puede descubrir una distinción funcional entre necesidad, compromiso y contribución, si el concepto confirmado la permite.

**Contraejemplo y límite.** Añadir colas, roles administrativos y sincronización distribuida a una aplicación local de un solo autor sin necesidad. Dibujar todos los caminos hacia la misma variable tampoco resuelve por sí solo conflictos o prioridad.

**Destino y delta.** Creative P02/P03/P05: coherencia entre mecanismos y perspectivas. Realization: concurrencia, propagación y reglas de actualización. Amplía la causa de estados de S003-K03 y efectos posteriores de S004-K03 con un foco específico en entradas convergentes. Fuente: ejemplo A, manual/checkbox/batch y consumo downstream; review `Trace User Stories Through the Wiring`. El ejemplo es una hipótesis de diseño propia, no un cambio a P02/P03 ni un resultado del piloto del huerto.

## 5. Conclusión y continuidad

Se conservan cinco formulaciones candidatas. Su valor potencial es hacer investigables relaciones funcionales y experienciales que un catálogo de pantallas suele ocultar. Las fuentes no aportan una técnica demostrada para generar ideas extraordinarias, y una explicación completa puede describir perfectamente un producto mediocre.

No se transfieren el lenguaje de tablas como obligación, la equivalencia entre lugares perceptivos y módulos, la implementación de código durante concepción, los colores de notación, los límites de slicing, el hook ni el script de render. El corpus mantiene una sola familia de breadboarding con equivalencia documental verificada. La fila 0075 queda identificada como lectura contextual íntegra de review, pendiente de decisión sobre expediente independiente; no se marca automáticamente como otro estudio acabado.

La siguiente consolidación debería cruzar K01/K05 con P02 y S003/S004, K02/K03 con P03/P05 y S016, y K04 con la separación concepción/realización. No exige reabrir contratos cerrados ni construir arquitectura de la colección. Cierre documental de S018: completo dentro del alcance declarado; sin evaluación causal y con licencia de reutilización literal no resuelta.

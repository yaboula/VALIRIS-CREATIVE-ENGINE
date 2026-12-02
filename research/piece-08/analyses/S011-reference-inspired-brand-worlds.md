# S011 — MengTo / Generate Reference-Inspired Brand Worlds

Fecha de estudio: 2026-12-02. Procedencia de descubrimiento: D029; registro histórico 0422. Estado: estudio documental y visual completo de los archivos pertinentes distribuidos, con una limitación material de comparación: la referencia original y las versiones V1 no están disponibles en la unidad. No se ha generado ninguna imagen, ejecutado código externo, instalado la skill ni adoptado su procedimiento.

## 1. Identidad, versión, licencia y delimitación

Unidad canónica: [agent-skills/codex/generate-reference-inspired-brand-worlds](https://github.com/MengTo/Skills/tree/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds), repositorio MengTo/Skills. Commit fijado a207db3baf42c07aa13323ee6830da1081da4a24, fechado 2026-12-01T17:07:36Z. El árbol explícito b6e2cb5723a3357e33a597db528c99b784ee070e se recuperó sin truncamiento. El blob de la entrada coincide con el de la inspección preliminar del registro; no se ha cambiado de versión para completar el estudio.

La [licencia MIT de la raíz](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/LICENSE) atribuye copyright a Meng To, 2026. Se leyó íntegramente. No se observa una licencia específica adicional en el directorio de esta unidad. La licencia del repositorio no acredita los derechos de una futura referencia aportada por terceros, ni demuestra por sí misma la procedencia de todas las imágenes de entrada que pudiera utilizar un operador. Este expediente conserva síntesis propias y enlaces; no redistribuye los textos ni los JPG.

El objeto efectivo es la dirección de imágenes de campaña y familias de marcas a partir de una referencia, mediante un flujo externo de generación de imágenes. No es un sistema de invención funcional ni una dirección completa de aplicaciones. Su interés para P08 es cómo articula parentesco expresivo, identidad de cada concepto y revisión con varias referencias. Su realización, generación, validación de activos y entrega corresponden al patrimonio Realization.

### Inventario de cobertura

Las rutas de la tabla son relativas al directorio de la unidad, salvo LICENSE. Todos los enlaces y blobs remiten al commit fijado.

| Archivo | Blob SHA | Cobertura efectiva |
|---|---|---|
| [SKILL.md](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds/SKILL.md) | 706eb71f5620a264cdab12f2f095c0dbf6d9db15 | Lectura íntegra; 155 líneas de contenido y salto final. |
| [references/example-prompts.md](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds/references/example-prompts.md) | 149aecb60009a44656ac38cda738064559116795 | Lectura íntegra de los cinco ejemplos y revisión V2. |
| [agents/openai.yaml](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds/agents/openai.yaml) | 84298c082685dcb368e817481dd7036ae1a11792 | Lectura íntegra; el prompt por defecto solicita cinco conceptos. |
| LICENSE, raíz | b3a5f823a69b4b010f92930ac09e8a776daf65c6 | Lectura íntegra. |
| [assets/examples/mossweft-v2.jpg](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds/assets/examples/mossweft-v2.jpg) | 11f9e31080e4523102f41caaad6de5b5648f2585 | Imagen descargada e inspeccionada visualmente. |
| [assets/examples/kintra-v2.jpg](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds/assets/examples/kintra-v2.jpg) | e9a695e2bd1bb2b16f194b96855811f41fa44f19 | Imagen descargada e inspeccionada visualmente. |
| [assets/examples/nightjar-v2.jpg](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds/assets/examples/nightjar-v2.jpg) | c40dfc23b65eaf8485fac40ffbc396183eaa51ce | Imagen descargada e inspeccionada visualmente. |
| [assets/examples/tideturn-v2.jpg](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds/assets/examples/tideturn-v2.jpg) | 4a06723392b87c33cb418a588a879a2cc1587d6b | Imagen descargada e inspeccionada visualmente. |
| [assets/examples/emberhouse-v2.jpg](https://github.com/MengTo/Skills/blob/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/generate-reference-inspired-brand-worlds/assets/examples/emberhouse-v2.jpg) | 4e5d6452b68233400b87defc194728696e1c853d | Imagen descargada e inspeccionada visualmente. |

Comprobación mecánica propia: los cinco JPG son RGB de 1280 × 720, proporción 16:9. Se recalculó el SHA de blob Git sobre sus bytes recuperados y coincide con cada entrada del árbol. Esto confirma qué archivos se examinaron y sus dimensiones; no certifica calidad artística, resolución suficiente para cualquier uso o procedencia de generación.

Se recuperó además el README raíz, blob 48a08309b1f43f202ac5654c594d2b086cdc3ff1, con lectura selectiva de la entrada de la unidad y la licencia. Las demás unidades de la colección quedan fuera de este expediente; no se contabiliza ese README como lectura íntegra. No hay scripts ni evaluaciones locales en el subárbol delimitado. La invocación a un flujo imagegen es una dependencia operativa externa y dependiente del entorno, no contenido instalado o ejecutado en este estudio.

## 2. Reconstrucción del mecanismo

La entrada es una imagen de referencia, una intención de proximidad expresiva y el significado de una o varias marcas. En una revisión puede añadirse el concepto previo como segundo anclaje. La fuente diferencia el lenguaje formal reutilizable de los rasgos distintivos que exige transformar; combina constantes de familia con variación de significado, entorno, acción y motivo. Traduce esa matriz a prompts separados, genera mediante una herramienta externa, inspecciona el resultado y revisa conservando identidad y versiones.

La separación de papeles entre referencia formal y concepto confirmado es más precisa que una orden genérica de inspirarse. También resulta pertinente distinguir los invariantes de una familia de la identidad que debe desarrollar cada miembro. Son operaciones de juicio expresivo, no algoritmos de originalidad.

El instrumento de proximidad usa cuatro porcentajes nominales; el propio autor declara que comunican intención y no son medidas. Aun así, su uso repetido en prompts y aceptación puede inducir una lectura cuantitativa injustificada. El número no describe qué relaciones conservar, qué puede transformarse ni qué diferencia sería significativa para un producto concreto. Esas decisiones residen en las listas y el juicio del operador.

Los ejemplos fijan una estética y composición muy concretas. Esto puede ser adecuado para el encargo de una familia de campaña, pero no constituye un lenguaje general de P07. El prompt de agents/openai.yaml, que pide cinco conceptos, añade una cantidad predeterminada que no deriva de una necesidad de VALIRIS.

## 3. Examen visual de los ejemplos

Se observaron las cinco imágenes reales, no únicamente sus nombres o descripciones. El cuadro separa observación visual e interpretación del texto del autor.

| Ejemplo | Observación de la imagen a 1280 × 720 | Límite respecto al significado declarado |
|---|---|---|
| MOSSWEFT | Tres figuras manipulan fibras o grandes cintas entre formas vegetales y textiles. Textura tejida visible; rótulo MOSSWEFT blanco, dominante y legible. | La materialidad textil es visible. La imagen no permite comprobar por sí sola el laboratorio, la regeneración o el origen agrícola de los materiales. |
| KINTRA | Cuatro figuras en posturas de movimiento, cintas azules y naranjas, vegetación abundante y rótulo KINTRA. | La acción compartida se representa. Recuperación, pertenencia y organización como colectivo son interpretaciones del brief, no resultados observados en espectadores. |
| NIGHTJAR | Tres figuras, receptor/antenas, anillos concéntricos y cielo oscuro; rótulo NIGHTJAR. | Hay indicios de escucha y emisión. No se deduce de la imagen que se trate de radio independiente, ensayos o grabaciones de campo. |
| TIDETURN | Tres figuras con equipo de inmersión, algas, líneas de siembra y entorno submarino; rótulo TIDETURN. | El cuidado marino es una lectura plausible. El mecanismo de financiación mediante productos cotidianos no está demostrado ni explicado por la imagen. |
| EMBERHOUSE | Tres figuras asociadas a pintura, cerámica y tejido; un edificio al fondo y vegetación; rótulo EMBERHOUSE. | Hay actividades creativas y un lugar compartido. El régimen de residencia, la convivencia o el intercambio de ideas permanecen en la narrativa del autor. |

En las cinco imágenes aparecen los nombres esperados una vez de forma visible y no se aprecia otra copia legible en la inspección realizada. No se aplicó OCR ni búsqueda de marcas ocultas. Comparten texturas análogas a tapiz, profundidad por capas, vegetación o formaciones abundantes, contrastes cromáticos relacionados y grandes letras blancas geométricas. Se observan diferencias de sujetos, acciones y motivos; la semejanza de familia es reconocible como juicio visual de este estudio.

Los originales de referencia se excluyen deliberadamente según example-prompts.md. Las V1 tampoco están en el subárbol. Por tanto, no es posible comprobar la proximidad nominal del 70%, las diferencias frente a la composición original, los supuestos rasgos preservados, la transformación de al menos cuatro elementos ni el progreso entre versiones. Esta ausencia no invalida el examen entre los cinco resultados, pero impide un veredicto bilateral de originalidad. No se buscó adivinar una fuente mediante semejanza estética.

La inspección muestra una tensión útil: el texto de un prompt puede contener un significado más rico que los indicios que presenta la imagen. No se exige que toda proposición comercial o conceptual se ilustre literalmente; belleza, atmósfera y carácter conservan valor propio. Sí debe evitarse atribuir a los espectadores una comprensión que no se ha observado.

## 4. Evaluación crítica frente al patrimonio existente

### Aportación y límites de transferencia

P07 ya exige identidad generadora, variación, manifestaciones concretas y referencias críticas. S001-K02 y S007-K04 ya sitúan fuentes expresivas en el mundo del producto; S005-K01/K03 distinguen variación e invariantes; S006-K01–K04 exigen procedencia, transformación y evidencia bilateral. S011 precisa algunas operaciones de combinación y revisión, pero no descubre de nuevo esos principios.

El caso de familias paralelas aporta una pregunta distinta de la de simple coherencia de pantallas: qué relación formal permite reconocer parentesco sin borrar la identidad y situación de cada miembro. Su traslado a una aplicación requiere justificar que tal familia exista. No hay que inventar marcas para cada sección, convertir cada estado en una escena ni anteponer la imagen de campaña a la actividad central.

Los ejemplos ofrecen evidencia de manifestaciones diferentes dentro de un lenguaje compartido. No son un ensayo controlado de mejora creativa ni prueban que el procedimiento las cause. No están documentados el modelo efectivo, parámetros, prompts finales ejecutados, selección de descartes, número de iteraciones, tiempos o reacciones de personas. La fuente no aporta evaluaciones independientes.

### Prescripciones que no se transfieren

- Los porcentajes de proximidad, la cuota de cuatro elementos distintos, cuatro a seis constantes y cinco marcas no son criterios de excelencia o límites de derechos. Una composición puede conservar su firma aunque cambien varios detalles; también puede transformarse sustancialmente mediante una relación decisiva.
- La categoría de rasgo protegido del autor no equivale a una determinación de derechos. Comparar semejanza, verificar atribución y evaluar permisos son cuestiones diferentes.
- La lista de rasgos de alto nivel incluye a veces composición, escala tipográfica, presencia humana y textura simultáneamente. Su combinación puede ser justamente una firma distintiva; no basta con llamar abstracto a cada elemento aislado.
- Los ejemplos pueden orientar demasiado hacia tapices, jardines, teatralidad y grandes rótulos. Una aplicación de edición densa, una experiencia íntima de escucha o una herramienta de análisis pueden necesitar otro lenguaje y otra escala expresiva.
- Exigir que toda marca tenga una acción humana y un motivo único puede enriquecer unas escenas y empobrecer otras. Una identidad puede construirse mediante ausencia, espacio, tipografía, sonido, relaciones abstractas o materiales, sin personajes ni emblema dominante.
- La supuesta visibilidad del significado sin explicación es una hipótesis interpretativa. El observador puede reconocer una actividad sin inferir la promesa, y una gran imagen puede comunicar carácter sin narrar una función.
- La ausencia de marcas o texto adicional puede ser una condición de un activo solicitado; no autoriza a eliminar atribuciones, metadatos de procedencia o señales obligatorias. Tampoco garantiza originalidad.
- La revisión de una imagen por una sola corrección es una heurística de trabajo. Algunas correcciones afectan varias relaciones formales; otras requieren revisar el concepto y explicarlo al propietario. No imponer iteración indefinida.

No se identifica en esta unidad una mejora directa y específica de invención funcional, arquitectura de experiencia, interacción compleja o representación analítica de información. Sus aportaciones potenciales se concentran en sensibilidad/juicio, composición y universos expresivos, principalmente P07 y Realization.

## 5. Unidades propias de conocimiento candidato

Todas las unidades siguientes son formulaciones de VALIRIS derivadas críticamente de la fuente y del examen de ejemplos. No se proponen como pasos universales. Sus vínculos con K anteriores deben conservarse al consolidar.

### S011-K01 — Diferenciar los papeles de una referencia formal y un concepto que debe conservarse

**Fuente:** SKILL.md, Start correctly (líneas 10–18) y Revise without losing the concept (110–125); example-prompts.md, Closer-V2 iteration.

**Escenario y mecanismo:** al revisar una dirección con varias imágenes, declarar qué aporta cada una: relaciones expresivas, contenido confirmado, identidad o estado de una realización. Contrastar la nueva propuesta con esos papeles por separado para evitar que la referencia formal sustituya inadvertidamente el significado propio.

**Ejemplo original:** una aplicación de archivos orales ya concibe la escucha como encuentro entre una voz, su lugar y su procedencia. Una fotografía de escenografía aporta profundidad y luz; una muestra aprobada conserva la relación voz/lugar. La revisión puede acercar el clima sensible a la primera sin convertir la interfaz en una reproducción del escenario ni perder la procedencia.

**Contraejemplo y condiciones:** una referencia de cartel con figuras centrales no autoriza a reemplazar el contenido documental por personajes ficticios. El recurso exige acceso a las referencias pertinentes y decisiones confirmadas identificables; no introducir dos imágenes por obligación.

**Contribución y destino:** concreta S006-K01 y la preservación de P07 mediante papeles de entrada diferenciados. Creative P07 decide qué relación transfiere; Realization utiliza y comprueba los anclajes en la realización. No prueba originalidad ni mejora de fidelidad causal.

### S011-K02 — Expresar la proximidad a una referencia mediante relaciones elegidas y transformaciones observables

**Fuente:** SKILL.md, Set the similarity dial, Extract visual DNA y Validate every output.

**Escenario y mecanismo:** cuando una petición de mayor cercanía es ambigua, convertirla en decisiones cualitativas sobre densidad, profundidad, ritmo, relaciones cromáticas, materialidad o escala, junto con lo que debe transformarse. Revisar la combinación de rasgos y no sólo su presencia aislada.

**Ejemplo original:** para una herramienta de composición sonora se desea la tensión de una partitura experimental. Se puede explorar distribución de pausas y ritmo de marcas en vistas de exploración, preservando la escala temporal exacta donde representa datos. No copiar una página concreta ni llamar 70% a esa decisión.

**Contraejemplo y condiciones:** conservar la misma silueta, jerarquía, gestos y letra singular y cambiar cuatro objetos no demuestra transformación. Tampoco conviene forzar distancia cuando una convención común comunica mejor. La comparación necesita material de ambos lados; sin la fuente, el estado es no comprobado.

**Contribución y destino:** reformulación cualitativa de un mecanismo del autor, vinculada a S006-K02–K04 y S005-K01. Creative P06/P07 explora relaciones; Realization compara manifestaciones. No se retienen porcentajes, umbrales o veredictos jurídicos.

### S011-K03 — Diseñar parentesco expresivo y diferencia semántica como decisiones relacionadas

**Fuente:** SKILL.md, Build a distinct-brand matrix (60–83); example-prompts.md y cinco imágenes examinadas.

**Escenario y mecanismo:** si un producto necesita una familia de manifestaciones con identidades situadas, determinar qué relaciones sostienen el parentesco y cuáles expresan contenido, actividad o contexto propio. Probar si la variación cambia algo reconocible más allá de recolor o nombre.

**Ejemplo original:** en una plataforma de talleres creativos, las áreas de cerámica, grabado y tejido comparten proporciones tipográficas y un modo de mostrar huellas del trabajo; sus imágenes expresan operaciones, materiales y ritmos distintos. Las relaciones de participación y los controles confirmados se conservan.

**Contraejemplo y condiciones:** adjudicar mascotas, motivos y nombres a cada sección de una herramienta técnica puede fragmentar orientación sin aportar valor. La identidad compartida tampoco obliga a repetir la misma composición en un estado de riesgo. No fijar número de constantes o variantes.

**Contribución y destino:** especialización de P07, S005-K03 y S007-K05 para parentesco entre miembros, no nueva ley de identidad. Creative decide la gramática y variación; Realization produce muestras representativas y comprueba su continuidad. Los ejemplos de campaña no demuestran reconocimiento por usuarios.

### S011-K04 — Buscar situaciones y acciones expresivas vinculadas al significado del producto

**Fuente:** SKILL.md, campos Meaning, Environment, Human ritual y Signature motif; ejemplos MOSSWEFT–EMBERHOUSE.

**Escenario y mecanismo:** cuando una imagen o escena debe expresar una actividad, explorar relaciones entre actores, objetos, entorno y acción que pertenezcan a esa actividad. El objetivo es dar material a la imaginación y a la composición, no ilustrar literalmente todas las prestaciones.

**Ejemplo original:** un archivo de memoria familiar puede explorar la relación entre escuchar, señalar una procedencia y dejar abierta una duda mediante gestos, disposición de objetos o una composición abstracta de huellas. Una imagen de un grupo sonriente sin relación con esas actividades aporta poca especificidad por sí sola.

**Contraejemplo y condiciones:** representar cooperación armoniosa para ocultar conflictos reales o introducir un ritual social inexistente sería una afirmación falsa. También puede ser mejor una expresión sin figuras. Investigar prácticas reales cuando la decisión dependa de ellas; distinguir muestras inventadas de documentación.

**Contribución y destino:** concreta S001-K02/S007-K04 mediante relaciones de escena; se solapa con ellas y no cuenta como corroboración independiente. Creative P07 y, si afecta a la experiencia confirmada, P04; Realization para imagen/animación. No inferir emociones universales ni añadir funciones a partir de la escena.

### S011-K05 — Separar significado escrito en el brief, indicios presentes y comprensión comprobada

**Fuente:** SKILL.md, Validate every output (127–141); lectura crítica de example-prompts.md frente a los cinco JPG.

**Escenario y mecanismo:** al valorar una manifestación visual, distinguir lo que el texto pretende, lo que efectivamente muestra y lo que una persona podría interpretar. Identificar dónde la propuesta necesita otra manifestación, contexto o comprobación, sin exigir que toda idea se convierta en símbolo literal.

**Ejemplo original:** una aplicación de préstamo puede mostrar cuidado y circulación mediante manos, marcas de uso y relaciones espaciales. Esa imagen no demuestra que los préstamos sean gratuitos, estén asegurados o que exista un mecanismo de devolución. Esos hechos requieren información y mecanismos propios.

**Contraejemplo y condiciones:** declarar ineficaz una dirección abstracta porque no explica el modelo de negocio confunde expresión y explicación. A la inversa, atribuir comprensión a un espectador porque el autor conoce el prompt convierte intención en resultado. La lectura visual propia debe declararse como juicio, no medición.

**Contribución y destino:** concreta S007-K06/S008-K02 y P07 con una discrepancia observada entre riqueza del brief y evidencia de imagen. Creative P07 formula y revisa intención; Realization comprueba artefactos; la recepción efectiva permanece pendiente de evidencia adecuada. No es una nueva métrica de significado.

## 6. Decisión individual y continuidad

Se conservan cinco formulaciones candidatas, ninguna adoptada. Su valor potencial reside en precisar relaciones entre referencias, significado, parentesco y manifestación. La separación de papeles de entrada y el contraste entre intención descrita e indicios visibles merecen comparación posterior; no se atribuye al conjunto ventaja creativa causal.

No se retienen cuotas de variantes o rasgos, porcentajes de semejanza, estética de los ejemplos, obligación de presencia humana, marca legible como condición de toda dirección artística, flujo de generación/guardado, ni validación de derechos por conteo. Se preserva para Realization la necesidad de comprobar texto exacto, dimensiones, activos y revisiones en el artefacto real, vinculada al conocimiento ya registrado en S005/S008/S010 y sin duplicarlo como nueva capacidad.

Cobertura: cuatro archivos textuales íntegros —incluida licencia— y cinco imágenes inspeccionadas; README de colección selectivo, no contabilizado como íntegro. Referencia original y V1 ausentes por el diseño de publicación; originalidad bilateral, porcentaje de proximidad y progreso de versiones no evaluables. Herramienta generadora, ejecución y eficacia no comprobadas. La unidad puede pasar de inspección preliminar a estudio documental completo de lo distribuido, conservando explícitamente esas carencias de evidencia.

El estudio cubre una unidad real del corpus, no la colección MengTo. Su parentesco de repositorio con S006 no demuestra dependencia causal; se comparan las ideas sin tratarlas como validaciones independientes. No se ha modificado P01–P07 ni diseñado la arquitectura de P08.

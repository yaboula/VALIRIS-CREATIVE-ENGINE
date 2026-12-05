# S020 — NTCoding/data-visualization: representación para razonar y actuar

Fecha: 2026-12-02. Estado: **estudio documental completo de la unidad delimitada**, con contraste primario selectivo de afirmaciones materiales. No se instalaron librerías, no se ejecutó código externo y no se probaron visualizaciones o eficacia de la skill.

## 1. Identidad, licencia y delimitación

Unidad nueva respecto de las rutas históricas: `NTCoding/claude-skillz/data-visualization/SKILL.md`, versión declarada 1.0.0. [Fuente fijada](https://github.com/NTCoding/claude-skillz/blob/21c61010e6081ced1eac8e45e3f788b2c4358bcf/data-visualization/SKILL.md).

Snapshot: commit `21c61010e6081ced1eac8e45e3f788b2c4358bcf`, fecha 2026-03-24; árbol `bb207368d3a9f2a51f12ca4556e1c50b9ae9ac09`, sin truncamiento. Blob principal `750aa1355af9946c8bff0cab6c7968c4e7c9e49e`, 15.430 bytes. Se llegó a la fuente mediante una referencia cruzada de `aboul3ata/lazyweb-skill` encontrada en búsqueda de mecanismos de representación. La recomendación del directorio o del tercero no se toma como prueba de calidad.

No se localizó archivo LICENSE/NOTICE/COPYING en el árbol, no hay declaración de licencia en el principal y las metadatas GitHub no identifican una. El README no resuelve este punto. Se estudia conocimiento y se conserva análisis original; no se recomienda reutilización literal de instrucciones ni se extiende a esta unidad la licencia de un repositorio con título similar.

| Archivo o recurso | Identificador | Cobertura y límite |
| --- | --- | --- |
| `data-visualization/SKILL.md` | `750aa1355af9946c8bff0cab6c7968c4e7c9e49e` | Íntegro, 454 líneas recuperadas. Único archivo dentro del directorio. |
| `README.md` | `f5b59755b088869a4f767417dd505cf129fc2ff9` | Íntegro; composición de personas y listado de skills. No ejecución de launchers. |
| Cleveland y McGill, 1984, *Graphical Perception* | DOI `10.1080/01621459.1984.10478080` | Resumen e introducción recuperados de fuente primaria; el artículo completo de 24 páginas no se ha estudiado íntegramente. Alcance suficiente para contrastar que la ordenación trata extracción cuantitativa, no toda finalidad de una visualización. |
| Documentación oficial `d3-force` | [d3js.org/d3-force](https://d3js.org/d3-force), consulta 2026-12-02 | Texto explicativo del módulo leído. El contenido de un ejemplo interactivo y sus datos no se evaluaron visualmente. |

Los enlaces a otras obras y galerías al final del principal se inventariaron como referencias externas, no se declaran leídos: Shneiderman 1996, Gansner 1993, Fruchterman/Reingold 1991, Sugiyama 1981, Barth 2002, Brewer 1994, libros de Munzner/Kirk/Tufte, ColorBrewer, Data to Viz y D3 Gallery. No hay referencias locales, scripts, datasets, imágenes ni evaluaciones de la unidad que hayan quedado pendientes. El personaje `frontend-visualization-expert` y launchers del repositorio son envoltorios opcionales de composición; no son dependencias invocadas por este SKILL y no forman parte del estudio de ejecución.

### Relación con SvaraNova y otras rutas históricas

Se leyó íntegramente, para contraste de contenido, la fila **0734**, `SvaraNova/skills/frontend/data-visualization/SKILL.md`, commit `11500cb05b44fc01eac8537ad656006727146abb`, blob `4e8c8021f0d3b8eeb8aa5e7deac1af4da598f75b`. **No es una copia equivalente de esta unidad.** Su propósito, workflow, plantilla React/SVG, formateadores y cuatro referencias locales son distintos. La proximidad de tamaño y el mismo nombre no justifican deduplicación. Coinciden convenciones generales, pero no se ha establecido una genealogía textual.

SvaraNova queda como inspección preliminar por contenido: su principal se leyó, sus cuatro referencias no, y la licencia MIT declarada/identificada en metadatas requiere lectura del LICENSE para completar su expediente. No hereda el cierre de S020. También se localizó y leyó el principal de la fila 0636 de `openai/plugins`, con un cuerpo de dependencias mucho mayor: permanece en estudio preliminar separado. No se mezclan las tres implementaciones bajo una única etiqueta “visualización”.

## 2. Reconstrucción de la lógica

La unidad enlaza pregunta, tipos de datos, canales perceptivos, forma gráfica, interacción, layout y realización técnica. Ofrece repertorios de comparación, tendencia, distribución, relaciones, jerarquía y geografía, junto con patrones de exploración y acceso. Su criterio declarado es favorecer comprensión y elegir recursos establecidos; el cierre es una lista de comprobaciones, no una evaluación con personas.

El texto combina fundamentos, decisiones de diseño y reglas de implementación. Buena parte de las instrucciones más enfáticas son umbrales de número de elementos, listas de librerías, máximos de colores o prohibiciones generales. Sus ejemplos son tablas de correspondencias y un fragmento ARIA, no casos de producto desarrollados ni resultados. No hay proceso específico que demuestre que traducir esas listas mejora concepción frente al conocimiento nativo. Fuentes: §§1–12 del principal fijado.

## 3. Evaluación crítica

### La precisión de un juicio no es toda la calidad de una representación

El principal convierte una jerarquía perceptiva en una preferencia general de tipos de gráfico. El artículo de Cleveland/McGill estudia un aspecto acotado: precisión de extracción cuantitativa, y señala que no es el único aspecto relevante. [Fuente primaria: resumen y publicación](https://doi.org/10.1080/01621459.1984.10478080); [copia académica del artículo](https://faculty.washington.edu/aragon/classes/hcde511/s12/readings/cleveland84.pdf).

La inferencia crítica es que una representación debe juzgarse por la operación relevante. Comparar dos cantidades con precisión, reconocer una conexión, detectar una región o seguir una trayectoria plantean problemas diferentes. Un gráfico de barras puede ofrecer excelente comparación de magnitudes y destruir una relación espacial imprescindible. El color categórico no debe clasificarse como “malo” por no ser adecuado para estimar cantidades exactas. No se convierte el orden de canales del documento en una escala universal de calidad.

### El layout puede facilitar una inferencia o sugerir una falsa

El repertorio de árboles, grafos dirigidos, redes, matrices y treemaps es más interesante para Creative que una elección anticipada de librería. Cada disposición hace perceptibles ciertas relaciones a costa de otras. Que un algoritmo disponga cerca dos nodos no demuestra similitud conceptual; que una rama se vea arriba no prueba prioridad; que una relación tenga dirección no implica causalidad. La selección exige decidir qué puede y qué no puede inferirse de proximidad, continuidad, área y orden.

La afirmación de que los problemas de layout están “resueltos” confunde disponibilidad de algoritmos con adecuación a una tarea concreta. Una representación nueva puede requerir una combinación o un algoritmo distinto. La documentación oficial de D3 describe `d3-force` mediante un integrador velocity Verlet y fuerzas configurables; el emparejamiento abreviado de nombres históricos y librerías en la skill no debe usarse como documentación técnica exacta. Este contraste no pretende auditar todos los algoritmos citados.

### Interacción: una lista de gestos no constituye una lógica analítica

La fuente nombra brushing/linking, selección, filtros, zoom y detalle. Esto ofrece vocabulario, pero no especifica alcance de selección, propagación entre vistas, composición de filtros, reversibilidad ni control compartido. Tampoco resuelve cuándo una persona debe ver panorama antes de poder buscar. El orden overview–zoom–details es una orientación conocida, no una secuencia necesaria para toda consulta.

Un cambio de vista debe preservar o explicar el conjunto de datos sobre el que se razona. De otro modo, la interfaz puede parecer fluida y cambiar silenciosamente el denominador de una comparación. Esta consecuencia es elaboración propia a partir de los patrones, no eficacia demostrada ni una capacidad completa contenida en la skill. El ámbito de interacción compleja sigue requiriendo más fuentes específicas.

### Densidad, rendimiento y significado son decisiones relacionadas pero diferentes

Los umbrales fijos SVG/Canvas/WebGL y la agregación por número de puntos no vienen acompañados de benchmarks, dispositivos o condiciones de escena. Contar elementos no describe complejidad de dibujo, frecuencia de actualización, accesibilidad, coste de interacción o tamaño de la pantalla. No se transfieren como límites normativos.

Para concepción, reducir datos solo tiene sentido si conserva lo que se necesita distinguir. En una serie de eventos, promediar puede borrar la anomalía buscada; en un panorama de millones de mediciones puede ser imprescindible representar distribución en vez de puntos aislados. Culling técnico no equivale a filtrado semántico, y simplificar una marca no equivale a eliminar la entidad. La fuente aproxima estos problemas y deja abierta su separación.

### Acceso, semántica y oficio

No depender del color, ofrecer lectura alternativa y permitir operación con teclado son compatibles con P05/P06 y S003-K06. Pero una tabla de todos los valores no conserva automáticamente la operación que permite una vista: comparar una tendencia y consultar un valor no son lo mismo. La especialización de granularidad accesible se conserva cruzada con S016, sin añadir otra K por el mismo principio.

Contraste, paletas, tiempos, proporciones, porcentajes poblacionales y máximos categóricos no se adoptan como hechos generales. Algunas son convenciones útiles, otras simplificaciones y otras afirmaciones que requieren contexto o fuente actual. Los números técnicos pertenecen a Realization y necesitan verificación apropiada. La norma de que todo elemento sirva a comprensión tampoco autoriza eliminar el valor artístico propio reconocido por P07.

### Evidencia y delta sobre patrimonio

S010-K05 ya protege escala, unidades, incertidumbre, comparabilidad y semántica de datos. S001-K03 trata señales estructurales; S005-K01, alternativas representacionales; S003-K06, continuidad accesible. La aportación de S020 es especialización condicional en operaciones perceptivas, topologías, exploración coordinada y cambio de granularidad. No se retienen como nuevas las reglas generales de claridad, contraste, honestidad o prueba real. Las cuatro formulaciones siguientes no son cuatro mejoras causales comprobadas.

## 4. Conocimiento candidato

### S020-K01 — Elegir la relación perceptiva según la operación de razonamiento

**Problema y mecanismo.** Precisar qué debe poder distinguir la persona: cuánto difieren valores, qué coincide, qué se relaciona, dónde aparece una excepción o cómo cambia algo. Escoger una relación perceptible que permita esa operación y valorar qué errores favorece. El tipo de dato limita posibilidades, pero no determina por sí solo el gráfico.

**Ejemplo original.** Para comparar consumo de agua de varios sectores de un huerto, posiciones alineadas pueden ayudar a estimar diferencias. Para encontrar qué sectores comparten la misma conducción, una relación espacial o una red puede ser decisiva. Para decidir si una diferencia es preocupante, quizá haga falta mostrar superficie, periodo y variación, no solo litros. Son preguntas distintas sobre datos relacionados.

**Contraejemplo y límite.** Elegir un mapa porque existe una columna de coordenadas cuando la tarea consiste en ordenar magnitudes; o sustituir toda red por barras por una jerarquía de precisión cuantitativa. Ningún ejemplo demuestra qué representación entenderán mejor los participantes reales.

**Destino y delta.** Creative P06 y P05 cuando implica exploración: operación, relación y coste de interpretación. Realization: escalas, codificación y comprobación perceptiva. Especializa S010-K05 y S005-K01; no es una nueva teoría frente a Cleveland/McGill ni una tabla universal de chart selection. Fuentes: §1 `Marks & Channels`, §3 `By Question Type`, contraste primario indicado.

### S020-K02 — Comparar topologías por las relaciones que dejan ver y las que distorsionan

**Problema y mecanismo.** Antes de escoger un layout, examinar si lo esencial es dirección, pertenencia, vecindad, múltiples relaciones o cantidad. Considerar representaciones alternativas que conserven la misma realidad y hagan visibles inferencias diferentes. No confundir la posición calculada con un significado que los datos no tienen.

**Ejemplo original.** Un archivo de investigación reúne testimonios y afirmaciones. Una red ayuda a seguir el trayecto entre una afirmación y sus fuentes; una matriz puede hacer más fácil detectar que varias afirmaciones dependen del mismo testimonio. Un árbol podría fingir dependencia única y ocultar fuentes compartidas. La elección depende de si se busca explorar conexión o evaluar independencia de evidencia.

**Contraejemplo y límite.** Mantener una red animada cuando el movimiento deshace las referencias de comparación; elegir una matriz para seguir una trayectoria larga y hacer la lectura innecesariamente difícil; interpretar un cluster geométrico como comunidad demostrada. Tampoco se obliga a construir varias vistas si una basta.

**Destino y delta.** Creative P03/P06: organización y representación de relaciones, respetando los mecanismos confirmados. Realization: layout, estabilidad y navegación concreta. Se apoya en repertorio §5 y en los límites inferidos de sus correspondencias; amplía S001-K03 y S019-K02 con alternativas topológicas específicas. Las librerías no se convierten en decisiones de arquitectura del motor.

### S020-K03 — Definir la transformación analítica de una interacción y su alcance

**Problema y mecanismo.** Describir qué hace una acción al espacio de información: enfoca, selecciona, filtra, cambia escala, muestra detalle o modifica datos. Si coordina varias vistas, explicar qué se conserva y qué se propaga. El gesto físico no determina esas consecuencias.

**Ejemplo original.** En una herramienta para explorar grabaciones de campo, seleccionar una franja temporal podría resaltar las grabaciones correspondientes en un mapa conservando las demás como contexto. Filtrar podría retirar las restantes del conjunto de comparación. Recortar modificaría el objeto de audio y tendría otro efecto. Presentar los tres como el mismo arrastre ocultaría una diferencia funcional crucial.

**Contraejemplo y límite.** Hacer que pasar el puntero por una marca cambie permanentemente el filtro, o llamar zoom a una operación que descarta casos y cambia un porcentaje sin explicarlo. Brushing/linking no resuelve por sí solo persistencia, permisos, accesibilidad ni undo; estos requieren las decisiones pertinentes.

**Destino y delta.** Creative P05/P06: contrato de interacción sobre representaciones. Realization: sincronización, teclado, estado y pruebas. Profundiza la relación intención–efecto de P05 en análisis de información. Cruce con S016 sobre foco/selección/activación y con S018-K02/K03: no sumar como corroboraciones independientes. Fuente: §2 `Interaction Patterns`; alcance y contraejemplos son elaboración crítica propia.

### S020-K04 — Cambiar granularidad conservando el fenómeno que importa

**Problema y mecanismo.** Al pasar de detalle a panorama o adaptar densidad, explicitar qué se agrupa, resume, oculta o mantiene consultable y cómo cambia la interpretación. Elegir la simplificación por la pregunta y la incertidumbre relevante, no únicamente por número de marcas o tecnología disponible.

**Ejemplo original.** Un registro ambiental muestra miles de mediciones. Para revisar una tendencia estacional pueden servir bandas o agregados; para detectar una interrupción de un sensor hay que preservar huecos y duración, y para investigar un pico hay que poder volver a las mediciones que lo forman. Promediar y unir con una línea continua puede producir una historia plausible pero falsa.

**Contraejemplo y límite.** Agrupar automáticamente todos los puntos al superar un umbral aunque la tarea sea identificar un incidente raro; en el extremo opuesto, conservar todas las marcas superpuestas y concluir que se preservó información porque ninguna fila desapareció. Mantener acceso a detalle no garantiza que el panorama sea interpretado correctamente.

**Destino y delta.** Creative P06/P05: significado de los niveles y formas de explorarlos. Realization: agregación, muestreo, nivel de detalle, culling y rendimiento comprobado. Especialización de S010-K05, con relación a S003-K05 por estados de conocimiento; no nueva norma técnica. Fuentes: §3 `By Data Volume`, §6 `Performance Patterns`, §11 `Overplotting`, evaluadas críticamente.

## 5. Conclusión y continuidad

Se conservan cuatro formulaciones candidatas. La utilidad intelectual está en relacionar una pregunta con lo que una persona debe poder ver y hacer, y en reconocer que organización, interacción y granularidad cambian las inferencias posibles. El documento ofrece un repertorio de base; no demuestra capacidad creativa extraordinaria ni resuelve por completo herramientas complejas.

No se adoptan reglas numéricas universales, selección automática de librería, prohibiciones absolutas, equivalencia entre render y acceso, ni el supuesto de que los algoritmos disponibles agotan las representaciones posibles. La licencia de reutilización literal queda sin resolver. La unidad está documentalmente cerrada porque su único principal y contexto pertinente se han leído; no se declara auditada toda su bibliografía externa.

SvaraNova 0734 y OpenAI 0636 conservan estado preliminar y cursores independientes. La fuente de manipulación directa localizada en el rastreo es una propuesta académica complementaria, no una skill confirmada ni evidencia experimental. Esas fronteras evitan presentar el cierre de S020 como cierre de representación o interacción en P08.

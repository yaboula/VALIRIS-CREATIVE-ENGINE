# C004 — Evidencia complementaria para generative-thinking

Fecha: 2026-12-02. Relacionado con [S027](../analyses/S027-generative-thinking.md). **Cinco fuentes primarias o profesionales; lectura selectiva en cuatro artículos científicos y completa del artículo profesional delimitado. Cero K nuevas.** Esta revisión comprueba qué respaldan las referencias de una skill y dónde cambia indebidamente el significado de sus resultados. No es un experimento de VALIRIS, una revisión sistemática exhaustiva ni una validación de la skill.

## 1. Preguntas y regla de interpretación

S027 combina operaciones potencialmente fértiles con afirmaciones sobre diversidad, extrapolación, azar y originalidad. Se contrastaron cuatro preguntas: ¿la analogía estructural cambia las soluciones recuperadas? ¿verbalizar probabilidades permite certificar que una idea escapa del marco anterior? ¿una cadena generada por el propio modelo produce mejores estímulos que una fuente externa? ¿un resultado geométrico sobre aprendizaje demuestra una superioridad de los extremos frente a las combinaciones creativas?

La respuesta exige conservar el objeto de cada estudio. Diversidad de textos, diversidad de conceptos, novedad respecto de literatura, razonabilidad de una propuesta y valor funcional no son medidas intercambiables. Un aumento en una de ellas puede convivir con una pérdida en otra. La inferencia pertinente para P08 es condicional: una operación puede ampliar lo que se recupera sin acreditar que el resultado funcione o merezca realizarse.

Las fuentes se recuperaron por sus URLs públicas, sin enviar documentos ni información privada del proyecto. Se comprobaron los historiales de versión disponibles antes de fijar la lectura. No se ejecutó código de las publicaciones, de sus repositorios ni de las skills.

## 2. Analogía científica: ampliar recuperación no garantiza preservar razonabilidad

**Fuente.** Shen, Druckmann y Zou, [*Unlocking LLM Creativity in Science through Analogical Reasoning*, v1, 2026-05-11](https://arxiv.org/html/2605.11258v1). El registro consultado declara CC BY 4.0.

El estudio selecciona 50 problemas desde 266 trabajos biomédicos ya publicados con analogías. Compara tres modelos y una generación con extracción de estructura y búsqueda en otro dominio. Sus resultados de diversidad semántica y novedad percibida favorecen ese procedimiento bajo las condiciones estudiadas. La selección de problemas ya asociados a analogías limita la generalización.

El contraste humano es particularmente relevante: cuatro investigadores juzgan 50 pares; la preferencia de novedad favorece AR en el 78 %, mientras la razonabilidad alcanza 67 % para AR y 86 % para el comparador entre dominios. Los acuerdos entre evaluadores también difieren. Estos resultados no establecen que distancia entre dominios, novedad y plausibilidad crezcan juntas. Los cuatro casos implementados por los autores fueron seleccionados; no estiman la tasa de éxito de todas las ideas generadas.

**Consecuencia interpretativa propia.** R02 conserva una analogía como importación de una relación con precondiciones. La fuente aporta evidencia situada compatible con ese interés, sin convertir «más lejano» en un objetivo autónomo ni una idea conocida en un fracaso. Para inventar una función importa qué relación hace posible un efecto y qué supuesto de esa relación puede trasladarse.

**Cobertura.** Leídos abstract y cuerpo principal §§1–7; apéndices A, B y C1–C3; F1 sobre curación; G1 sobre extracción y búsqueda. Se leyeron los textos de instrucciones que la página ofrece codificados como descargas, sin ejecutarlos. Se resolvieron los fragmentos truncados de §5.2–5.3 mediante lectura específica. No se auditaron implementaciones, todos los ejemplos de H, los demás prompts de G, D completo ni imágenes. Tablas y pies se leyeron como texto.

## 3. Verbalized Sampling: probabilidad de respuesta y contrafactual creativo son objetos distintos

**Fuente.** Jiayi Zhang y colaboradores, [*Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity*, v4, 2026-07-15](https://arxiv.org/html/2510.01171v4). El registro declara CC BY-NC-ND 4.0. La v3 inicialmente recuperada quedó desplazada tras comprobar el historial.

La técnica solicita respuestas con probabilidades asociadas a su distribución bajo un prompt. La publicación distingue varias formulaciones de esa probabilidad y estudia umbrales, modelos y tareas. Sus medidas creativas incluyen distancia semántica, solapamiento textual y juicios de diversidad y calidad. Incluye evaluación humana para poemas, historias y chistes. No mide directamente invención de mecanismos funcionales.

El significado de esa probabilidad no es «probabilidad de que el marco anterior hubiera producido esta propuesta». Tampoco el estudio calibra el umbral 0,3 empleado por S027 para ese contrafactual. Los efectos dependen de capacidad del modelo, tarea, presupuesto de muestras y formulación; generar una distribución tiene costes respecto de una sola respuesta.

**Consecuencia interpretativa propia.** La diferencia semántica impide trasladar un número por semejanza de vocabulario. Un juicio autodeclarado puede servir como estímulo de reflexión, pero no prueba una procedencia contrafactual. Si una idea desarrolla una función distinta por una relación identificable, ese contenido puede examinarse directamente sin fingir que una probabilidad certifica su originalidad.

**Cobertura.** Leídos §§4–5, límites del apéndice B, definiciones de probabilidad F4 y experimentos de umbrales F5. En §4 se cubrieron formulación y métodos; las tareas creativas se resolvieron con §5. No se auditó la demostración formal del apéndice D, todos los prompts, código ni figuras. De la v3 se revisó el inventario antes de corregir versión; no se atribuye una segunda lectura científica completa.

## 4. String Seed of Thought: una intervención de diversidad con condiciones y fallos propios

**Fuente.** Kou Misaki y Takuya Akiba, [*String Seed of Thought: Prompting LLMs for Distribution-Faithful and Diverse Generation*, v3, 2026-02-05](https://arxiv.org/html/2510.21150v3). El registro usa la licencia no exclusiva de arXiv; no se presume una licencia abierta general. Se corrigió la v1 inicialmente recuperada.

La técnica antepone una cadena alfanumérica generada por el modelo. Los experimentos incluyen seguimiento de distribuciones de elección y diversidad evaluada mediante NoveltyBench. Los resultados son dependientes del modelo y admiten excepciones. El apéndice documenta un modelo que repite un primer carácter en 947 de 1000 cadenas y fallos cuando la decisión se deriva de rasgos superficiales de la cadena.

La comparación con una herramienta externa también incluye fallos de llamadas y argumentos. No todas las categorías favorecen la generación interna: ProductRecs favorece la alternativa externa en la comparación presentada. Por tanto, aquella tabla no aísla una superioridad universal de la fuente de azar. Tampoco valida el vocabulario de 128 sustantivos, la longitud mínima de 40 caracteres ni el valor funcional de las asociaciones de S027.

**Consecuencia interpretativa propia.** Variar una entrada puede alterar la búsqueda sin garantizar una distribución uniforme, distancia conceptual o pertinencia. El estímulo sólo alcanza valor generador cuando conduce a una relación desarrollable. La cadena y su transformación son medios; que parezcan aleatorios no sustituye esa relación.

**Cobertura.** Leídos abstract e introducción; §3; introducción experimental y §5.1.1; §§5.2–5.3; conclusión y límites; D5 y parte narrativa/tabla de D6. No se leyó como prueba el código posterior de D6 ni se ejecutó; tampoco se auditaron teoría de §4, demostraciones, todos los prompts ni restantes subexperimentos de §5.1. De la v1 sólo se inspeccionó el inventario antes de corregir versión.

## 5. Extrapolación geométrica: una cita pertinente para aprendizaje, insuficiente para una jerarquía creativa

**Fuente.** Balestriero y colaboradores, [*Learning in High Dimension Always Amounts to Extrapolation*, v1, 2021-10-18](https://arxiv.org/html/2110.09485v1). El registro declara CC BY 4.0.

El artículo define interpolación mediante pertenencia a la envolvente convexa de muestras de entrenamiento. Analiza cómo la dimensión y el número de muestras afectan a esa relación geométrica y por qué generalización no puede identificarse sin más con interpolación.

No compara mezclar conceptos, recorrer una familia creativa ni concebir funciones en sus extremos. La similitud entre las palabras «interpolación» y «extrapolación» no mantiene el mismo objeto matemático al pasar de muestras en un espacio a ideas con relaciones semánticas.

**Consecuencia interpretativa propia.** S027-K01 conserva un razonamiento por familia explícita y cambio de régimen. Su mérito conceptual depende de poder derivar qué posibilidad cambia y bajo qué supuestos, no de esta cita. No se usa el artículo para preferir siempre extremos, negar la fecundidad de una recombinación ni afirmar que una habilidad creativa tiene garantía matemática.

**Cobertura.** Leídos abstract y cuerpo §§1–4, incluidas las partes recuperadas específicamente tras truncamiento de salida. Se inspeccionaron ecuaciones en su representación textual; no se rederivaron las demostraciones ni se inspeccionaron visualmente figuras. Las obras de la bibliografía y el código no se auditaron.

## 6. Provocación y movimiento: contenido histórico ya conservado

**Fuente profesional.** Edward de Bono, [*Serious Creativity*, artículo reproducido con permiso](https://www.debono.com/serious-creativity-article). La página atribuye la publicación a *Journal for Quality and Participation*, volumen 11-3, con copyright de la asociación editora. No se infiere una licencia abierta.

El texto distingue plantear una provocación de obtener movimiento a partir de ella. Entre sus operaciones están extraer una propiedad o principio, seguir consecuencias, atender una diferencia y buscar condiciones de valor. Sus ejemplos permiten entender cómo una premisa inviable puede producir una relación que sí se reformula bajo condiciones reales.

Es una exposición profesional del autor con ilustraciones y testimonios, no un ensayo controlado de esta skill o de modelos actuales. Sus explicaciones sobre funcionamiento cerebral no se adoptan como prueba neurocientífica.

**Consecuencia para el patrimonio.** Este contenido ya tiene antecedente directo en Hermes y SP-05: producción de ficción, seguimiento de consecuencias y retorno a una transferencia real. Se conservan las rutas históricas y sus resultados en S027. No se cuenta una nueva K, no se reabre el resultado operativo de SP-05 y no se transforma el interés intelectual de una técnica en eficacia acreditada.

**Cobertura.** Leído íntegro el texto del artículo recuperado, con relectura de su tramo intermedio para resolver una salida truncada. No se leyeron por extensión todos los libros de de Bono ni las otras obras enlazadas.

## 7. Estado de evidencia, cobertura y continuidad

La unidad local de S027 está completa dentro del alcance delimitado. Su bibliografía permanece **parcial**. La afirmación «unidad leída íntegra» no implica «todas sus referencias verificadas» y mucho menos «sus promesas confirmadas».

| Afirmación evaluada | Resultado documental |
|---|---|
| Una búsqueda por estructura puede ampliar las posibilidades recuperadas. | Evidencia situada, compatible con R02; selección y tareas limitan generalización. |
| Una probabilidad verbalizada certifica que una idea escapa del marco previo. | No respaldada por el objeto probabilístico estudiado. |
| Una cadena propia siempre supera una fuente externa de azar. | Generalización incompatible con condiciones y excepciones de la comparación. |
| Un resultado de geometría del aprendizaje demuestra que explorar extremos crea más que recombinar. | Cambio de objeto; esa comparación no fue estudiada. |
| La provocación produce valor por el solo hecho de ser absurda. | La exposición exige movimiento y traducción; antecedente ya conservado. |

Quedan sin leer las obras completas de Osborn, Eberle, Duncker y Gentner citadas por la skill, el artículo CHI sobre fijación visual, los restantes apéndices y activos señalados y la sesión original del autor. Son cursores explícitos, no bloqueos de acceso ni fuentes tácitamente cubiertas. No se amplía la búsqueda por cantidad.

Los cinco documentos no generan cinco formulaciones nuevas. Su aportación en esta tanda es conservar el significado de la evidencia y limitar atribuciones. Las dos K de S027 se sostienen como formulaciones conceptuales propias, con ejemplos hipotéticos y contraejemplos, sin adjudicarles una eficacia experimental que no se ha medido.


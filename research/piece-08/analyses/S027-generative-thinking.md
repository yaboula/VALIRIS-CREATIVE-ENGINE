# S027 — generative-thinking: familias de posibilidades y cambio del objeto restringido

Fecha: 2026-12-02. Candidata D051, nueva respecto de las 790 rutas históricas. **Lectura completa de la unidad local delimitada**, con contraste bibliográfico selectivo y explícitamente parcial en [C004](../complementary/C004-generative-thinking-evidence.md). Añade **dos formulaciones candidatas**. No adopción del procedimiento, política de razonamiento, instalación o experimento.

## 1. Identidad, versión y materiales

Repositorio [oaustegard/claude-skills](https://github.com/oaustegard/claude-skills), commit `5f5e754cedb3f0c6ba92ff2775e9d28fb5374125` (2026-11-30), tree `c5131423a454ff3c0be84ebe796181c42b95b2be`. La entrada declara versión 0.3.0. El árbol recursivo no truncado contiene cuatro textos en `generative-thinking/`; todos se leyeron íntegros, junto con README y LICENSE raíz.

| Archivo | Blob | Papel |
|---|---|---|
| [SKILL.md](https://github.com/oaustegard/claude-skills/blob/5f5e754cedb3f0c6ba92ff2775e9d28fb5374125/generative-thinking/SKILL.md) | `09cf3d6b41992605cd8bf02e277edd9b4092d510` | 23117 bytes; diagnóstico, ocho movimientos, reglas, ejemplos y bibliografía. |
| `README.md` de la unidad | `064be9e02b8ba65d14d1b9ef0071af0e95282d6d` | Propósito, atribuciones y complementos. |
| `CHANGELOG.md` | `69b19d40e3618d3eee85884b8bbc9671509a414c` | Historia declarada de family traversal y añadidos de 0.3.0. |
| `references/stimulus-vocabulary.md` | `07dad86140342087427ceab0ed9726f694450bbf` | Vocabulario de 128 entradas y ejemplo de reducción de una semilla textual. |
| README raíz | `6f9be33c2d455e8342a6699bf7dcede79efd13d3` | Distribución como marketplace y ZIP. |
| LICENSE raíz | `7faa7b23bd9147d42593956924cf22bdaecf58f6` | MIT, copyright 2025 Oskar Austegard. |

La copia en `plugins/ai-and-reasoning/skills/generative-thinking/` comparte **el mismo tree de unidad** `58efa02a14141c0d77d1253a6e2b909c1cead633` y los cuatro blobs. Es otra distribución de la misma unidad, no una corroboración. Los ZIP de releases, instaladores y otros plugins no se auditaron. `challenging`, `convening-experts` y `tiling-tree` aparecen como complementos para tareas diferentes, no como dependencias del movimiento estudiado; no se incorporan a la unidad por asociación.

El changelog atribuye family traversal a una sesión del autor y a una referencia a `llm-as-computer#120`. Ese episodio y sus resultados no se verificaron independientemente. Registra fechas duplicadas con un día de diferencia para 0.2.0 y 0.3.0; la identidad queda fijada por commit y blobs, no por elegir arbitrariamente una de esas fechas.

## 2. Reconstrucción del mecanismo real

La fuente intenta interrumpir una exploración que sigue dando variantes próximas. Ofrece reencuadre, provocación, estímulo aleatorio, SCAMPER, inversión, analogía estructural, modificación de restricciones y recorrido de una familia. Sus ejemplos precisan operaciones: cambiar una relación causal, buscar un método real en un dominio análogo, explorar un extremo de una familia o cambiar qué objeto está sujeto a un límite.

A la vez, impone una política general: un movimiento por invocación, generar antes de juzgar, umbrales de candidatos, prueba de que el movimiento «se disparó», probabilidades de que el marco anterior produjera una idea y descartes por umbral. Esta política no se adopta. La tarea de P08 es extraer conocimiento especializado, y Creative Behavior sigue separado.

La parte más diferenciada es *family traversal*: tratar dos ejemplos como miembros de una familia con una variable identificable, examinar límites y cambiar el objeto restringido si el límite impide avanzar. Mezclar ejemplos puede ser útil, pero la fuente lo relega por una jerarquía de rendimiento que no está demostrada para esta skill. El criterio conservable no es ir siempre al extremo; es entender qué posibilidad aparece o desaparece al modificar una relación precisa.

## 3. Comparación histórica que impide contar novedades falsas

Se recuperaron y leyeron íntegramente los antecedentes de la base `a4613cb991a23520abfe78f459a36561a982f134`:

- [Estudio de Cross-Domain Analogy Finder](../../strategic-pause/04-analogy-finder-study.md), base de R02.
- [Hermes Creative Ideation](../../strategic-pause/15-hermes-creative-ideation-study.md).
- [Resultado SP-05 Hermes Pataphysics](../../strategic-pause/17-sp-05-hermes-pataphysics-result.md).
- [Deliberación P02 y R04 literal](../../piece-02/02-research-deliberation-and-design.md) y [resultado P02-01](../../piece-02/05-p02-01-result.md).

**Analogía: cero K nueva.** R02 ya contenía objetos, operador, invariante y dinámica; búsqueda por relaciones y función; importación de un resultado real; fuente primaria; precondiciones y diferencias. S027 ofrece una presentación operativa y nueva evidencia complementaria, pero buscar un método en el dominio análogo no es un descubrimiento nuevo para VALIRIS.

**Provocación y regreso a lo posible: cero K nueva.** Hermes ya documentaba negar, invertir, exagerar, desear lo imposible, seguir consecuencias y traducir un principio. SP-05 conservó dos transferencias legítimas según registro, sin ventaja comparativa convincente, y excluyó el método como capacidad operativa. La lectura de de Bono en C004 precisa cómo se obtiene movimiento; no reabre ese resultado ni convierte una técnica histórica en capacidad aprobada.

**SCAMPER, variación y reencuadre: sin recuento nuevo por etiqueta.** R04 ya separa finalidad y forma y permite variaciones pertinentes. R01, S004-K05 y los contratos protegen diversidad sustancial. La novedad del expediente se limita a las dos operaciones más específicas de §5–6; sus relaciones con el patrimonio quedan explícitas.

## 4. Contraste de las afirmaciones que sustentan el método

C004 contiene versiones, alcance de lectura y límites de cinco fuentes primarias/profesionales. No valida toda la bibliografía de S027.

- El estudio de **analogía científica** aporta evidencia situada de mayor diversidad y novedad percibida. Estudia problemas biomédicos seleccionados desde ejemplos publicados de analogía; el juicio humano de razonabilidad también favoreció más al comparador que a AR. No demuestra que un dominio más lejano produzca un mejor mecanismo ni que se deba rechazar una solución conocida.
- **Verbalized Sampling** estudia respuestas con probabilidades verbalizadas y diversidad bajo tareas y modelos concretos. La probabilidad de una respuesta bajo un prompt no equivale a la probabilidad contrafactual de que «el marco anterior habría llegado a ella». S027 transforma una técnica de generación en un filtro de novedad que no queda calibrado por aquel estudio.
- **String Seed of Thought** estudia seguimiento probabilístico y diversidad. Sus comparaciones con herramientas incluyen fallos de llamadas y sus resultados no son uniformes por categoría. No demuestra que una semilla textual propia sea universalmente superior a aleatoriedad externa, ni que seleccionar un sustantivo distante produzca función valiosa.
- **Learning in High Dimension Always Amounts to Extrapolation** trata envolventes convexas de datos y generalización. No compara combinaciones conceptuales frente a extremos creativos. Usarlo para demostrar que «mezclar promedia y explorar límites crea más» excede su objeto.
- El artículo profesional de **de Bono** describe provocación y movimiento, con ejemplos y testimonios. No es una evaluación controlada de esta skill ni una prueba sobre modelos actuales.

También hay tensiones internas: no volver a sortear el estímulo frente a repetir el sorteo si resulta próximo; exigir varios marcos frente a aceptar uno decisivo; no juzgar durante generación frente a descartar por una probabilidad estimada. No se resuelven imponiendo el ritual más largo. El diagnóstico de convergencia puede ser útil sin esa maquinaria.

## 5. S027-K01 — Explorar una familia hasta el punto donde cambia lo que el mecanismo puede hacer

**Formulación propia.** Cuando varias alternativas difieren según una relación o variable comprensible, puede generarse conocimiento explorando la familia que las contiene, incluidos sus límites. El interés está en localizar dónde cambia la función posible, qué supuesto deja de sostenerse y qué otra organización podría conservar el valor. Un extremo es una herramienta para descubrir una transición, no una propuesta preferible por ser extremo.

**Operación generadora.** Se necesita nombrar qué varía y qué permanece fijo. Dos productos no pertenecen a una familia útil sólo porque ambos sean «colaborativos». La variable debe permitir derivar consecuencias: cantidad de información disponible, alcance de una referencia, duración de una validez, número de relaciones independientes, grado de pérdida tolerado. Si esas consecuencias no pueden formularse, la familia puede ser sólo una clasificación verbal.

**Ejemplo hipotético desarrollado.** Una instalación permite que participantes se indiquen mutuamente piezas digitales mediante una clave corta. Dos propuestas usan claves de dos o tres dígitos. En esta familia se mantiene la pretensión de identificar una pieza globalmente y cambia la longitud. Con un alfabeto de diez símbolos y longitud fija L existen como máximo diez elevado a L claves distintas. Si hay más piezas que claves, ninguna mejora visual del selector puede preservar a la vez aquella longitud y aquella unicidad global.

Examinar el límite L=0 revela otra cosa: sin información nueva en la clave, la pieza sólo puede identificarse por contexto ya compartido. Eso abre un mecanismo diferente: una referencia a la pieza que está bajo atención común en una mesa o sesión. Ya no se trata de acortar una clave global; se trata de utilizar un ámbito de atención común como parte de la referencia. Una opción intermedia puede usar una clave breve dentro de una sesión y una referencia completa al llevarla fuera.

El descubrimiento no consiste en recomendar «cero dígitos». Consiste en advertir que las propuestas originales pertenecían a una familia cuyo coste crece con la unicidad global, y que puede cambiarse la relación entre referencia y contexto. La nueva posibilidad requiere que el ámbito compartido sea inequívoco y que su cambio sea perceptible. Si dos mesas enfocan piezas diferentes, «esa» ya no identifica lo mismo. Si se guarda una referencia para otra fecha, debe conservarse el objeto al que apuntaba y no sólo la atención actual.

**Contraejemplos.** Si una referencia debe funcionar fuera de la sesión sin contexto adicional, el mecanismo local no conserva el beneficio. Si la clave sólo necesita reducir una lista y una persona resuelve después la ambigüedad, la unicidad global nunca fue el requisito: el supuesto inicial estaba mal elegido. Y si las dos propuestas difieren en público, autoridad y propósito, tratarlas como puntos de una sola escala falsea el espacio.

**Delta.** R04 permite cambiar escala; esta K añade la relación entre **familia explícita, límite y cambio de régimen funcional**. S019 distingue identidad y proyecciones; aquí se usa un límite para descubrir una forma distinta de referirse a esa identidad. S020 conserva granularidad pertinente; no se duplica como una recomendación de mostrar más o menos detalle.

**Destino y evidencia.** Creative P01/P02/P03/P05/P06. El ejemplo es una deducción conceptual bajo supuestos declarados, no un producto probado. No presupone algoritmos, sensores ni sincronización automática del foco.

## 6. S027-K02 — Cambiar qué entidad soporta una restricción conservando la prestación necesaria

**Formulación propia.** Ante un límite real, puede concebirse otro mecanismo preguntando si la restricción debe aplicarse al objeto actualmente elegido o a otra entidad que pueda sostener la prestación. La operación no elimina la ley o el presupuesto: cambia qué se conserva, representa, transmite o coordina, y hace explícito qué debe reconstruirse después.

**Operación generadora.** No es pedir más recursos ni bajar silenciosamente calidad. Es reconsiderar la unidad sobre la que se paga el coste. Si se exige conservar alternativas, quizá se estén conservando realizaciones completas cuando la diferencia reside en decisiones que pueden volver a realizarse. Si se exige coordinar personas, quizá una parte de la coordinación pueda ligarse al relevo de un objeto, siempre que eso preserve la responsabilidad pertinente. No toda sustitución conserva lo que importa.

**Ejemplo hipotético desarrollado.** Una herramienta de composición audiovisual quiere permitir que se conserven y comparen muchas variantes. La solución inicial guarda una copia completa por variante. El límite de almacenamiento pronto fuerza a borrar pruebas o impedir exploración.

Cambiar el objeto conservado puede hacer que una variante sea la relación entre una fuente fijada y decisiones de transformación: intervalo elegido, orden, superposición y parámetros pertinentes. Compartir la variante podría transmitir esa relación y producir una nueva realización cuando se necesita. La posibilidad funcional que aparece es conservar alternativas revisables sin convertir cada intento en una copia material completa; además permite discutir *qué decisión cambia* entre dos versiones.

La restricción no desaparece. Se necesita conservar la fuente exacta y las condiciones suficientes para reconstruir; producir el resultado cuesta tiempo y recursos. Una operación dependiente de un servicio cambiante, de una elección humana no registrada o de aleatoriedad no conservada puede no reconstruirse. En esos casos haría falta conservar también un resultado o alguna evidencia adicional. La idea no obliga a que toda variante se guarde así.

**Contraejemplo.** Si la prestación exige entregar inmediatamente todas las realizaciones completas a una persona que no tendrá acceso a las fuentes ni capacidad de cálculo, conservar sólo relaciones de transformación incumple la tarea. Lo mismo ocurre si el valor está en una ejecución irrepetible: una receta no sustituye el acontecimiento. El cambio puede ser inaplicable aunque reduzca almacenamiento.

**Delta.** R04 ya separa fin y forma y permite variar método. Esta K identifica una operación más precisa: **mover el lugar al que se liga el coste o límite mediante una entidad sustituta y su relación de reconstrucción**. S026-K02 pregunta qué recurso disponible puede cumplir otro papel; aquí puede requerirse una nueva entidad conceptual y un nuevo régimen de realización. S019 ayuda a comprender identidad, pero no propone por sí sola mover la restricción de copias completas a decisiones reproducibles.

**Destino y evidencia.** Creative P01/P02/P03/P06, con fuerte patrimonio potencial para Realization. No se elige formato, algoritmo de diferencias, motor de render o política de caché. El ejemplo desarrolla una posibilidad computacional conocida de manera conceptual; no se proclama invención inédita ni implementación realizada.

## 7. Conocimiento valioso sin K nueva y límites de conservación

La provocación sigue siendo comprensible como una relación imaginada cuya consecuencia puede traducirse. Por ejemplo, imaginar que un archivo «devuelve preguntas en vez de documentos» podría desplazar atención desde acumular resultados a descubrir qué distinción falta para resolver una búsqueda. Eso aún no es un mecanismo suficiente: debe precisarse qué información permite formular la pregunta y cuándo esa pregunta ayuda. Un absurdo sin esa traducción sólo cambia la retórica. Esta elaboración no se cuenta de nuevo, porque el retorno a condiciones reales ya fue examinado en Hermes/SP-05.

La analogía puede aportar conocimiento especializado cuando recupera un mecanismo real y preserva su régimen causal. Ignorar atributos en el emparejamiento no permite ignorar propiedades materiales necesarias para que el mecanismo funcione. Un flujo físico y una relación de información pueden compartir estructura aparente y diferir en conservación, reversibilidad o agencia. R02 ya protege esa distinción.

La prueba «¿podría haberse producido sin el movimiento?» no demuestra causalidad: el autor no observa ese contrafactual. Tampoco una probabilidad autodeclarada acredita originalidad. Se conservan las operaciones de familia y cambio del objeto restringido por su contenido y condiciones; no por una validación inexistente de la política completa.

## 8. Cierre y cursor

D051 puede pasar de candidata nueva a estudio completo de la unidad local. Se resolvieron los cuatro textos, contexto/licencia y equivalencia de la distribución; no hay una dependencia local generadora sin leer.

C004 conserva lecturas primarias selectivas. Quedan fuera las obras completas de de Bono, Eberle, Osborn, Duncker y Gentner; el artículo CHI de fijación visual citado por la skill no fue verificado en esta tanda; tampoco la sesión original del autor, su issue de capacidad numérica, los ZIP y los plugins complementarios. No se les atribuye cobertura ni evidencia por anticipado. No se declara saturación o suficiencia de P08.

La contribución incremental es pequeña en número y específica en contenido. El resto del estudio mantiene procedencia, reconoce conocimiento ya presente y localiza afirmaciones que no deben pasar a VALIRIS como hechos demostrados.


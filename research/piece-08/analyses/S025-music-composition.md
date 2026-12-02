# S025 — Music Composition Agent Skill: desarrollo, contexto, contrapunto y formas abiertas

Fecha de estudio: 2026-12-02. Descubrimiento D049, fuera del inventario histórico de 790 rutas. Estado: **estudio parcial de la unidad**. Se leyeron íntegramente 22 documentos; el árbol del repositorio contiene 137 archivos. Los 115 restantes no están cubiertos por este expediente. No se instaló la skill, no se ejecutaron scripts ni se compuso, reprodujo o evaluó música con ella. Las formulaciones retenidas son hipótesis de conocimiento para Creative Engine, no capacidades demostradas.

## 1. Identidad, licencia, linaje y alcance

Unidad canónica: [SJY051/music-composition](https://github.com/SJY051/music-composition/tree/07cecf9c8fd15249ea3da311dc9a7c7893ff801f), con SKILL.md en la raíz y referencias distribuidas. Commit `07cecf9c8fd15249ea3da311dc9a7c7893ff801f`, fechado 2026-04-28T08:43:31Z; árbol `a08196728ef42010e32bc7976d0b1ebfc17f4160`, recuperado sin truncamiento. La versión anunciada es v1.0, publicación 2026-04-27. Blob de entrada `5b9dfc0700af28d4af0b1f325ad4ab8aab208da4`.

La entrada se define como asesoría de composición, teoría, arreglo y revisión. Delimita expresamente fuera de su objeto la operación de DAW, exportación MIDI y transcripción de audio. Su conocimiento está repartido entre archivos de fundamentos, armonía, melodía, ritmo, forma, instrumentos, géneros, procedimientos creativos y validación. La navegación es una dependencia sustantiva y se leyó completa. El script de comprobación es una dependencia de mantenimiento, no ejecutada ni leída en este avance.

La [licencia](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/LICENSE.md), íntegramente leída, asigna **CC BY 4.0** a documentación y materiales escritos, y MIT al código de scripts. Atribución: análisis crítico propio a partir de *Music Composition Agent Skill v1.0*, por SJY051 y colaboradores, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Las reformulaciones, ejemplos y juicios de este expediente son de VALIRIS. No se redistribuyen los archivos ajenos completos. La licencia no concede derechos sobre músicas, letras, grabaciones o marcas de terceros mencionadas en ellos.

La bibliografía propone libros y recursos para comprobar afirmaciones, incluidos manuales de composición, armonía, contrapunto y fuentes culturales. Una lista de autores recomendados no demuestra que cada afirmación del corpus proceda de una lectura concreta ni constituye una validación independiente. No se estableció un linaje de copia respecto de otras skills. Las consultas complementarias a Alan Belkin se registran separadamente en [C003](../complementary/C003-artistic-perception-and-composition.md); no se presentan como dependencias distribuidas de esta skill ni como lecturas de todos los libros de su bibliografía.

### Inventario de lectura efectiva

Rutas relativas a la raíz del repositorio. Todos los enlaces y blobs remiten al commit fijado.

| Archivo | Blob SHA | Cobertura |
|---|---|---|
| [SKILL.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/SKILL.md) | 5b9dfc0700af28d4af0b1f325ad4ab8aab208da4 | Entrada completa. |
| [README.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/README.md) | a19302bf2609bfc683007fbb2c7570fcd2749cd5 | Texto íntegro. |
| [LICENSE.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/LICENSE.md) | 5565599e6dff519786b9b5ddd680a83fb36b8e0e | Texto íntegro. |
| [KNOWN-LIMITATIONS.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/KNOWN-LIMITATIONS.md) | b6076a45313a82de8972b0d485ee4ad4109b83cb | Texto íntegro. |
| [references/00-navigation.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/00-navigation.md) | 11bebde6b4be1282da9ca3f84fab1f817614f505 | Texto íntegro. |
| [references/source-bibliography.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/source-bibliography.md) | f28fa3d694cacd9f4c4263ec76978e48b0e5fc47 | Texto íntegro. |
| [references/melody/motivic-development.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/melody/motivic-development.md) | 03669face82510d360df74a146a7c8a891e5537a | Texto íntegro. |
| [references/techniques/theme-and-variation.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/techniques/theme-and-variation.md) | 3b59c7a6b204afa6bf73e9a08034a01fdaee1c80 | Texto íntegro. |
| [references/techniques/constraint-based-composition.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/techniques/constraint-based-composition.md) | eb8981960e094eb4a21714ebdb785a9d82be9cac | Texto íntegro. |
| [references/form/narrative-and-transitions.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/form/narrative-and-transitions.md) | 283f4d65e1944faa7a32f12c74feeafe562f2e96 | Texto íntegro. |
| [references/counterpoint.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/counterpoint.md) | c215c6c0bd3024e32186c94616a281b51dd66135 | Texto íntegro. |
| [references/creative-workflows/musical-brainstorming.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/creative-workflows/musical-brainstorming.md) | 080e3022f11e077fd0e7e4fb3576e46411bd5d82 | Texto íntegro. |
| [references/orchestration/voicing-and-texture.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/orchestration/voicing-and-texture.md) | e613feb83b3c9fcf112bee674ea609ac5b421809 | Texto íntegro. |
| [references/production-aware/energy-and-dynamics.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/production-aware/energy-and-dynamics.md) | 8bcf75d5bc4c6b6932c93b2f1f052c88d29d3fbe | Texto íntegro. |
| [references/melody/melodic-construction.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/melody/melodic-construction.md) | 27362cc12c04c9416eb85e43190e99cb5155f859 | Texto íntegro. |
| [references/melody/phrase-structure.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/melody/phrase-structure.md) | c63309b329cf315b04de0d8471e4ef26313cbac5 | Texto íntegro. |
| [references/harmony/reharmonization.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/harmony/reharmonization.md) | c524747f068ad2aad747da7ac1e75fb4b4c72c89 | Texto íntegro. |
| [references/workflow.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/workflow.md) | 569ae0396cce0c7eca494c4e78499abf47d8bbf1 | Texto íntegro. |
| [assets/musical-brainstorming-cards.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/assets/musical-brainstorming-cards.md) | 7d0e18e02b0c68938cc1b4494424165d57577aca | Texto íntegro. |
| [references/genres/game-music.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/genres/game-music.md) | 390c3bc736ff673694f374857116175f94731fc8 | Texto íntegro; ampliación por pregunta sobre duración y recorrido abiertos. |
| [references/techniques/algorithmic-and-AI-assisted.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/techniques/algorithmic-and-AI-assisted.md) | 217cab8572c9184a12cba89438b028c6f45521ff | Texto íntegro; ampliación por pregunta sobre autoría de reglas y selección. |
| [references/techniques/20th-century-techniques.md](https://github.com/SJY051/music-composition/blob/07cecf9c8fd15249ea3da311dc9a7c7893ff801f/references/techniques/20th-century-techniques.md) | a2a236e58996f842e0fef6e51a6ed2f9286a4f3a | Texto íntegro; contraste de proceso, indeterminación e interpretación. |

Los gráficos de benchmarks insertos en el README, el SVG de notación de la carpeta de evaluación y sus transcripciones no se examinaron. La lectura íntegra del **texto** del README no equivale a estudiar esos medios o los experimentos enlazados. No se verificaron los ejemplos de canciones mediante partituras o grabaciones originales. No se atribuye aquí escucha a ninguna pieza.

## 2. Reconstrucción del núcleo generador

El núcleo estudiado convierte una intención amplia en variables que pueden cambiarse de forma concreta. En lugar de limitarse a una etiqueta de estilo, distingue contorno, ritmo, registro, textura, armonía, extensión y relación entre partes. Su interés para P08 aparece cuando esas distinciones permiten producir materiales diferentes, conservar una identidad durante el desarrollo o modificar el papel de algo que permanece reconocible.

**Desarrollar una idea.** Los archivos de motivo y variación describen operaciones sobre materiales: ampliar o comprimir duración, invertir dirección, extraer fragmentos, extenderlos o cambiar el acompañamiento. Las operaciones son posibilidades; su pertinencia depende de qué permite reconocer la idea y de qué trayectoria desea construir la obra. Que una transformación pueda describirse matemáticamente no demuestra que se perciba como parentesco.

**Cambiar el contexto.** La reharmonización ofrece un caso especialmente preciso: una nota o una línea puede permanecer mientras su relación con el bajo y las demás notas cambia. Se abre así una vía de invención distinta de cambiar el objeto protagonista. La pregunta pasa a ser qué nueva relación adquiere en otro contexto. El texto acierta al separar aquello que se conserva de aquello que se transforma, pero sus asociaciones emocionales no deben tratarse como consecuencias garantizadas.

**Componer coexistencias.** Contrapunto y textura distinguen el número de partes de sus relaciones. Dos capas no producen automáticamente dos líneas independientes, y varias líneas pueden agruparse perceptivamente. Hay posibilidades de alternar, responder, sostener, desplazar o intercambiar protagonismo. Esto abre formas de riqueza que no se reducen a un elemento destacado con acompañamiento inerte.

**Dar continuidad.** Los archivos de forma y frase aportan nociones de preparación, interrupción, superposición y llegada. Sin embargo, las recetas de clímax y crecimiento que los acompañan son demasiado específicas para convertirse en una teoría de toda experiencia. Una obra puede cultivar repetición, quietud, irregularidad o un final abierto. Se conserva la pregunta por la relación temporal; se rechaza imponer un arco obligatorio.

**Componer posibilidades.** La ampliación sobre videojuegos distingue variar capas simultáneas, cambiar el orden de fragmentos y responder a parámetros continuos. El archivo algorítmico añade la decisión sobre qué dimensiones fijar y cuáles delegar a un proceso; el de técnicas del siglo XX introduce indeterminación y elección del intérprete. En conjunto permiten pensar una obra cuya identidad reside parcialmente en las relaciones que pueden producirse, sin una realización única predeterminada. Se trata de una reconstrucción crítica de VALIRIS: no se adopta el modelo técnico de middleware ni se afirma que cualquier combinación genere una obra valiosa.

La diferencia decisiva no es «música fija frente a música variable» en abstracto. Es si una duración diferente, una pausa, un encuentro inesperado entre líneas o una decisión de quien participa forman parte de la posibilidad expresiva. Un procedimiento puede generar materiales que después se seleccionan y fijan; otra obra puede conservar la apertura durante su experiencia. Las fuentes alternan ambas situaciones y a veces prescriben selección final para toda producción algorítmica, aunque también describen instalaciones abiertas. Esa tensión necesita conservarse.

### Generación, descripción, evaluación y realización

| Contenido | Tipo predominante | Qué cambia realmente |
|---|---|---|
| Transformaciones de motivos | Generador | Material, escala temporal, contorno o papel de una célula. |
| Reharmonización | Generador | Relaciones del mismo elemento con su entorno. |
| Contrapunto y distribución de textura | Generador y compositivo | Dependencia, independencia, alternancia y coexistencia de partes. |
| Restricciones sobre material | Generador posible | Campo de posibilidades; valor condicionado por lo que descubre. |
| Capas, reordenación, proceso e indeterminación | Generador y compositivo | Relaciones posibles entre realizaciones; decisión sobre qué permanece y qué se abre. |
| Catálogos de géneros y asociaciones emocionales | Descriptivo/prescriptivo | Orientación inicial, con riesgo de recetas y simplificaciones. |
| Diagnóstico de una pieza existente | Evaluador | Identificación de una dificultad; no genera por sí mismo una visión. |
| Configuración de respuesta, sesiones y carga de archivos | Procedimental | Organización de la asistencia; no se transfiere como Creative Behavior. |
| Producción, mezcla y parámetros de entrega | Realización o contexto técnico | Materialización del sonido; no prueba de calidad artística. |

No se retiene como K nueva la idea general de generar alternativas, empezar con una restricción o revisar mediante ejemplos. R01, R02, S005, S009 y los contratos ya contienen conocimiento pertinente sobre variación, transferencia, conservación y crítica. Las nuevas formulaciones necesitan un objeto compositivo más preciso.

## 3. Evaluación crítica de la fuente

La filosofía de la entrada pide tratar técnicas como opciones y respetar el contexto. Parte de las referencias contradice esa cautela al convertir convenciones locales en juicios generales. El problema no se resuelve anteponiendo «normalmente» a cualquier receta.

- `melodic-construction` propone ubicaciones porcentuales del clímax y apela a la proporción áurea; no aporta una base que permita convertirlas en criterios de excelencia.
- `narrative-and-transitions` asocia el éxito con un arco, prescribe un momento de silencio en una construcción EDM y atribuye a los oyentes límites de picos sin evidencia desarrollada. No se trasladan esos umbrales.
- `constraint-based-composition` alterna una defensa de restricciones flexibles con la obligación de obedecer el proceso; además conserva una etiqueta genérica de carácter «folk/world» para cierta selección de notas, pese a advertir contra simplificaciones culturales. No se adopta esa equivalencia.
- `counterpoint` y `voicing-and-texture` ofrecen recursos para independencia y claridad, pero en ocasiones califican de débil, monótona o inadecuada una opción que podría ser deliberada. La duplicación, la homofonía o la fusión densa también tienen posibilidades artísticas.
- Las tablas que relacionan modos, contornos, acordes o timbres con emociones son hipótesis contextuales. No permiten inferir automáticamente la experiencia de una persona ni de una tradición.
- `energy-and-dynamics` entra en compresión, niveles y mezcla, aunque la entrada excluye esos ámbitos. Sus cifras y afirmaciones sobre plataformas o producción no se han verificado y **no se incorporan** al patrimonio técnico Realization.
- Las tarjetas incluyen una traducción de «más caro» a decisiones de arreglo. Ese valor comercial no fundamenta una calidad sensible y no responde al encargo de P08.
- Las menciones a obras conocidas son ilustraciones del autor. No se ha comprobado su exactitud; no se utilizan aquí para afirmar análisis históricos o musicales propios.
- `game-music` presenta como necesarias la transición suave, la coherencia de cada capa aislada y determinadas duraciones. Son soluciones de ciertos contextos. Una interrupción audible, una capa que sólo tenga sentido con otra o una repetición reconocible también pueden ser decisiones expresivas. La matriz de estado e intensidad no explica por sí misma qué experiencia artística interesa crear.
- `algorithmic-and-AI-assisted` mezcla operaciones duraderas con afirmaciones sobre capacidades, derecho, mercado y escucha de modelos. Estas últimas no se verificaron y no se incorporan como hechos. Sus cuotas de variantes, repartos obligatorios entre humano e IA y equivalencias entre intervención manual y voz artística tampoco se trasladan a las responsabilidades de Creative Engine.
- `20th-century-techniques` reconoce que es orientativo, pero comprime tradiciones y técnicas diferentes en etiquetas de efecto; llega a atribuir al oyente una percepción del rigor o a asociar una técnica con espiritualidad. No se retienen esas equivalencias. Su historia, atribuciones y análisis de obras necesitarían fuentes especializadas y escucha; aquí sólo ayudan a localizar preguntas de proceso, material e interpretación.

El README anuncia evaluaciones comparativas. En este avance se leyó esa afirmación, pero no se auditaron metodología, transcripciones, adjudicaciones o gráficos. Tampoco una evaluación de respuestas escritas demostraría automáticamente mejor música. **No se formula una conclusión de eficacia de la skill.**

La fuente sigue siendo pertinente como repertorio de operaciones concretas, siempre que se reconstruyan sus condiciones y se examinen resultados. El repertorio es una ayuda para imaginar; no reemplaza la experiencia sensible del material, la competencia musical ni el juicio artístico. Una explicación técnicamente articulada puede acompañar una idea pobre, del mismo modo que una pieza sencilla puede contener una decisión muy rica.

## 4. Formulaciones candidatas originales

Las cuatro unidades siguientes amplían conocimientos anteriores; no representan cuatro principios sin antecedentes. Todos sus ejemplos son **hipotéticos, no compuestos ni materializados en este estudio**. Las analogías entre medios son propuestas de VALIRIS, no evidencia aportada por la skill.

### S025-K01 — Desarrollar una identidad mediante transformaciones que conservan relaciones perceptibles

**Fuentes:** `melody/motivic-development`, `techniques/theme-and-variation`, `melody/melodic-construction`, `melody/phrase-structure` y tarjetas de mutación.

**Escenario y problema.** Una propuesta ya contiene una idea con carácter, pero su expansión produce repeticiones literales o una sucesión de ocurrencias desconectadas. Se necesita desarrollo: permitir que la idea viva situaciones nuevas, conserve parentesco y adquiera otra dimensión.

**Mecanismo.** Determinar qué relaciones hacen reconocible el material —un ritmo, un contorno, una manera de interrumpirse o una proporción entre partes— y qué operaciones pueden transformarlo. La identidad puede permanecer en una dimensión mientras cambia otra; también puede fragmentarse, desplazarse o disolverse de forma deliberada. Conviene distinguir dos preguntas: si la transformación conserva una relación formal y si esa relación continúa siendo perceptible. No son equivalentes.

Las transformaciones no tienen por qué sucederse de una en una en la obra. Separarlas conceptualmente ayuda a comprender qué posibilidad abre cada una, pero después pueden combinarse. La creación no consiste en agotar una lista de operadores.

**Delta respecto al patrimonio.** S005-K01/K03 distingue dimensiones e invariantes; S011-K03 desarrolla parentesco entre miembros de una familia; S015-K03 permite variar composición preservando identidad. Esta K añade **desarrollo temporal o serial de una idea**, con atención a qué parte de su identidad permanece accesible tras la transformación. No se limita a producir alternativas paralelas ni a mantener consistencia.

**Ejemplo musical hipotético.** Una célula propia de dos ataques breves seguidos de una duración sostenida puede reaparecer con otros intervalos, pasar a otra voz o ampliar todas sus duraciones. Si el rasgo que interesa es la interrupción tras los dos ataques, rellenar ese hueco con adornos puede destruir justamente su carácter aunque se conserven las notas. Si más tarde sólo vuelve la pareja de ataques, su fragmentación podría preparar una ausencia de la nota sostenida. Esa función dependería de cómo se presentó antes y de su escucha; no se afirma aquí un efecto emocional.

**Ejemplo aplicado, desarrollado.** Una colección digital sobre mareas parte de una forma que se aproxima a un borde, retrocede y deja una huella. La primera manifestación hace visible la relación completa. Otra podría conservar el ritmo de aproximación y retirada, pero usar masas tipográficas; una tercera mantendría la huella y suprimiría la forma que la originó. La continuidad del universo nacería de esa relación transformada, no de pegar la misma ola en cada superficie.

La dirección de una secuencia podría pasar de la presencia a la huella; otra, igualmente válida, de huellas dispersas a una presencia compartida. Ambas utilizarían un material parecido y construirían experiencias distintas. El sentido se desarrolla mediante el orden y las transformaciones, no mediante la cantidad de efectos.

**Contraejemplo específico.** Rotar, invertir, recolorear y deformar simultáneamente un símbolo hasta volverlo irreconocible, y declarar unidad porque todos los archivos proceden del mismo original. La genealogía técnica no garantiza parentesco sensible. El error opuesto sería exigir variación permanente a una experiencia cuyo interés reside en volver al mismo ritmo.

**Condiciones y límites.** Es una vía especialmente útil cuando el retorno y la memoria participan de la experiencia. No obliga a que toda composición tenga motivo, tema, clímax o cierre. La estabilidad también puede producir profundidad. La identidad puede ser una relación difícil de verbalizar; no necesita reducirse a una regla. Queda por observar materializaciones para juzgar reconocimiento, riqueza y ritmo.

**Destino.** Creative, especialmente P07, conserva la idea y sus posibilidades de desarrollo, las diferencias entre direcciones y los rasgos cuya continuidad importa. Realization tendría que producir el medio efectivo y comprobar qué relaciones sobreviven a escala, tiempo, dispositivo y condiciones de acceso. No se prescribe un sistema de animación ni un procedimiento obligatorio.

### S025-K02 — Transformar la lectura de un elemento modificando sus relaciones, aunque el elemento permanezca

**Fuentes:** `harmony/reharmonization`, `melody/motivic-development`, `orchestration/voicing-and-texture`.

**Escenario y problema.** Se busca ampliar el carácter o la profundidad de una identidad sin sustituir continuamente su material. Añadir novedades al protagonista puede destruir su fuerza, mientras conservarlo en el mismo contexto produce una repetición inerte.

**Mecanismo.** Distinguir el elemento de la función que adquiere respecto de otros. Conservarlo permite explorar cambios en su apoyo, distancia, acompañamiento, densidad circundante o posición dentro de una secuencia. La transformación sucede en la relación: un mismo detalle puede dejar de funcionar como centro, convertirse en respuesta o permanecer como un resto. La emoción no viene dada por el operador; debe juzgarse en el conjunto.

**Delta respecto al patrimonio.** R02 transfiere relaciones entre dominios y S015-K03 varía composición. Esta formulación aísla un mecanismo generador adicional: **recontextualizar lo que no cambia**, de modo que la invariancia sea el recurso expresivo de la transformación. Tiene parentesco con S023-K01, pero allí se transforma una relación observada; aquí interesa probar qué hace el entorno con un elemento conservado.

**Ejemplo musical hipotético.** Una nota C sostenida sobre un conjunto C–E–G ocupa el papel de fundamental. Si el entorno pasa a F–A–C, esa misma nota pasa a ser la quinta del conjunto. La relación puede describirse con precisión sin atribuir de antemano tristeza, esperanza o belleza al cambio. Para juzgarlo musicalmente faltan duración, registro, timbre, dinámica, contexto anterior y escucha. La notación por sí sola no prueba el efecto.

**Ejemplo aplicado, desarrollado.** En una experiencia sobre una casa que cambia de habitantes, una misma fotografía de una ventana podría aparecer primero aislada en un campo amplio, después entre pequeñas huellas de uso y finalmente junto a una voz textual que habla de otro lugar. No sería necesario manipular la ventana para transformar su papel. En una dirección, las huellas hacen que parezca un centro de vida; en otra, su inmovilidad frente a las transformaciones la convierte en testigo; en una tercera, la voz discrepante abre una distancia entre lugar e identidad.

La composición decidiría qué relaciones se mantienen y cuáles cambian. Una ventana que conserva escala y posición mientras se modifican densidades cercanas plantea un contraste distinto del de una ventana que migra hacia un margen. La comparación puede producir conocimiento sobre la dirección que se quiere cultivar, aunque ninguna alternativa mejore una métrica instrumental.

**Contraejemplo específico.** Llamar recontextualización a sustituir una paleta sin cambiar las relaciones que sostienen la lectura. Otro fallo sería mantener un elemento por fidelidad nominal cuando su nuevo contexto lo vuelve irrelevante o produce asociaciones ajenas al proyecto. Preservar el objeto no es un fin obligatorio.

**Condiciones y límites.** La relación debe examinarse en su escala y medio real. El conocimiento previo, la cultura y el orden de aparición pueden cambiar la lectura. Una comparación de variantes puede ayudar a identificar diferencias, pero no convierte las preferencias en leyes. No se usa este recurso para ocultar el significado de estados operativos que necesitan estabilidad.

**Destino.** Creative puede imaginar relaciones alternativas y justificar por qué interesa conservar cierto material. Realization desarrolla sus manifestaciones y comprueba continuidad, contraste y recepción cuando sea pertinente. No se deduce una política de componentes ni una arquitectura de estados.

### S025-K03 — Crear riqueza mediante líneas con carácter propio y relaciones compuestas entre ellas

**Fuentes:** `counterpoint`, `orchestration/voicing-and-texture`, `melody/phrase-structure` y `form/narrative-and-transitions`. El contraste profesional complementario sobre planos se documenta en C003, sin contarlo como otra skill.

**Escenario y problema.** Una propuesta pretende sostener varios materiales, voces o temporalidades. Subordinarlos todos a un único gesto puede empobrecerla; hacer que cada uno reclame atención continuamente puede impedir percibir sus relaciones.

**Mecanismo.** Imaginar cada línea como algo que tiene continuidad y carácter propios, y componer además sus encuentros: cuándo una sostiene mientras otra cambia, cuándo se responden, cuándo coinciden, cuándo divergen y cuándo una pasa a primer plano. La riqueza no resulta del número de capas. Surge de diferencias y relaciones que pueden seguirse o descubrirse en varias visitas. Una masa fusionada también puede ser una elección legítima; la independencia no es una virtud universal.

**Delta respecto al patrimonio.** S015-K04 distingue continuidad material de competencia por atención. Esta K amplía el lado generador: producir **relaciones entre líneas activas**, en vez de resolver siempre la competencia suprimiendo material o fijando una jerarquía permanente. S011-K03 trata parentesco de miembros separados; aquí las partes coexisten e influyen en la forma total.

**Ejemplo musical hipotético.** Una línea mantiene duraciones largas mientras otra articula movimientos breves. En un punto, la primera interrumpe su continuidad y la segunda sostiene una nota, intercambiando temporalmente sus papeles. El recurso no equivale a añadir más instrumentos: incluso dos voces pueden ofrecer ese desarrollo. Si ambas duplican siempre ataques y dirección, la relación sería otra, posiblemente valiosa como fusión o afirmación conjunta.

**Ejemplo aplicado, desarrollado.** Una obra editorial digital reúne fragmentos de correspondencia y dibujos de un jardín. La voz textual puede tener repeticiones y pausas propias; la línea gráfica puede organizarse por crecimiento, vacíos y cruces. En una dirección, ambas coinciden en algunos encuentros y permanecen independientes en otros. Una palabra reaparece donde una forma se bifurca; en otro pasaje la forma continúa mientras el texto calla. La persona puede seguir una voz o contemplar su tejido conjunto.

Otra dirección podría hacer que dibujo y texto compartan progresivamente un mismo ritmo. Eso construiría una relación de aproximación. Si por el contrario una voz se vuelve más regular mientras la otra pierde continuidad, el universo adquiriría una tensión distinta. El criterio artístico es qué relación interesa y cómo se desarrolla, no que todos los medios estén siempre sincronizados o que toda superficie tenga un foco único.

**Contraejemplo específico.** Superponer varias animaciones, música, textos y texturas con ciclos independientes y llamar contrapunto a su simultaneidad. Sin decisiones sobre relaciones, se ha agregado material. El error inverso sería borrar siempre una voz por considerarla secundaria, aunque su autonomía sea precisamente el valor de la obra.

**Condiciones y límites.** Las analogías entre música y visión no son equivalencias perceptivas demostradas. Dos planos visuales no se separan necesariamente como dos timbres. Deben considerarse duración, posibilidad de volver, escala, control de reproducción y condiciones de acceso. Una persona debe poder pausar o recorrer a su ritmo cuando el medio lo permita; la riqueza no necesita convertirse en sobrecarga involuntaria. También existen belleza y profundidad en la unificación o la quietud.

**Destino.** Creative puede concebir voces, papeles y relaciones expresivas, especialmente en P07 y en su diálogo con P04. Realization debe resolver medios, sincronías o independencias efectivas, condiciones de pausa y formas alternativas de acceso. No se crea una orquestación de agentes ni un protocolo de producción.

### S025-K04 — Componer un campo de posibilidades cuyo carácter persista entre realizaciones diversas

**Fuentes:** `genres/game-music`, `techniques/algorithmic-and-AI-assisted` y `techniques/20th-century-techniques`. No se adopta una atribución histórica concreta ni se afirma haber estudiado las obras citadas.

**Escenario y problema.** Una propuesta invita a permanecer, recorrer o participar sin una duración ni un orden únicos. Si toda su fuerza depende de contemplar exactamente una secuencia, puede perder su sentido en los encuentros reales. Pero variar contenidos al azar tampoco produce por sí mismo una forma abierta con carácter.

**Mecanismo.** Componer tanto materiales como relaciones posibles: qué puede coexistir, qué necesita preparación, qué puede interrumpirse o prolongarse y qué cualidades se conservan entre realizaciones. Decidir qué queda fijado, qué puede cambiar por el tiempo o por un proceso, y qué está abierto a la interpretación o participación. La autoría incluye estas decisiones y el examen sensible de sus consecuencias; no desaparece por no determinar cada instante.

Hay que distinguir una regla empleada para producir variantes que después se seleccionan de una apertura que permanece en la obra. También se puede elegir una forma fija. Lo generador es concebir esas posibilidades como direcciones distintas, no atribuir superioridad al azar, a la interactividad o a la ausencia de cierre.

**Delta respecto al patrimonio y a los estudios contemporáneos.** S005 y R02 ya permiten distinguir invariantes y transferir relaciones; S025-K01 desarrolla una identidad y K03 compone coexistencias. Aquí se añade el problema de **sostener una forma expresiva a través de realizaciones que el autor no ordena completamente**. [S022](S022-storylet-system.md) concibe disponibilidad, consecuencias y memoria de oportunidades; no se vuelve a contar ese mecanismo funcional. [C001-K03](../complementary/C001-instrumental-interaction.md) abre formas de acción mediante fijaciones y acoplamientos; este parentesco no es corroboración independiente. La pregunta presente concierne al carácter de la obra entre encuentros distintos, no a la geometría del control.

**Ejemplo hipotético desarrollado: un patio de sombras y escritura.** Una obra digital reúne sombras dibujadas y fragmentos de escritura sobre la luz de un patio. Una primera dirección podría fijar una secuencia breve, con pausas y encuentros decididos. Otra podría permitir que cada visita encontrara duraciones y coincidencias diferentes. En esta segunda, no bastaría con asignar intervalos aleatorios a los mismos elementos.

La composición podría preservar la diferencia material entre un borde de sombra blando y un trazo seco, así como una relación de interrupción ocasional: una línea de texto atraviesa la continuidad de una sombra; una sombra vuelve difícil reconocer por un momento parte de una palabra que sigue siendo recuperable. Lo abierto sería cuándo coinciden, cuánto dura una zona vacía y qué fragmento reaparece cerca de otro. Un encuentro puede permanecer silencioso y escaso; otro, reunir varias presencias. Ninguno tendría que recorrer todo el repertorio ni llegar a un clímax.

Una dirección alternativa podría reducir la coincidencia y cultivar la separación: los materiales rara vez se tocan, pero sus intervalos permiten percibir afinidades. Ambas serían composiciones defendibles. La elección dependería de si interesa la interferencia o la vecindad distante, de lo que sus materiales permiten sentir y de la riqueza de sus desarrollos; no de cuál produce más combinaciones.

Si una persona puede intervenir, habría que decidir qué parte de la apertura se le ofrece. Podría cambiar el tiempo de un encuentro conservando los materiales, o proponer una proximidad sin determinar todos sus efectos. Esa decisión requiere el conocimiento de interacción pertinente; no se presume que arrastrar, pulsar o esperar sea más expresivo por sí mismo. La contemplación sin intervención también sería una forma válida de encuentro.

**Contraejemplo específico.** Crear una biblioteca de fragmentos elegantes y sortearlos en cualquier orden, esperando que su calidad aislada garantice la de todas sus combinaciones. Otro fallo sería admitir una duración libre, pero reservar la única relación significativa para el final de una secuencia obligatoria. Y una variación continua puede destruir una quietud que constituía el valor de la obra.

**Condiciones y límites.** No es necesario enumerar cada realización, pero sí examinar qué ocurre cuando coinciden materiales, falta una parte, se prolonga una estancia o se interrumpe una transición. Estas preguntas no son una prueba exhaustiva ni una exigencia de variación permanente. Pueden revelar que la apertura debe estrecharse, que una forma fija tiene más fuerza o que ciertas combinaciones necesitan revisarse. No se confunde continuidad técnica con continuidad expresiva, ni se promete que todas las realizaciones sean igualmente bellas. La apertura artística tampoco justifica hacer ambiguas las consecuencias de una operación práctica.

**Destino.** Creative P07, en relación con P04, puede concebir la identidad del campo, las diferencias entre direcciones y el papel de duración, silencio, encuentro e interpretación. P05 participa si se desea una intervención concreta. Realization tendría que materializar las variaciones y condiciones de acceso, observar encuentros efectivos y conservar la capacidad de detener o recuperar la experiencia cuando corresponda. No se define aquí un motor generativo, una arquitectura de estados ni un proceso obligatorio.

## 5. Qué permanece pendiente y cómo retomar con precisión

El estudio deja **115 archivos sin leer o inspeccionar**, incluidos contenidos de géneros, gran parte de armonía, ritmo, instrumentos, restantes assets, validaciones, transcripciones, imágenes y scripts. El denominador de 137 es un inventario de archivos del repositorio, no 137 referencias equivalentes ni una medida porcentual de conocimiento. La parcialidad responde al alcance priorizado; no se encontró un impedimento de acceso.

El seguimiento sobre duración no lineal y autoría de reglas añadió tres lecturas a las diecinueve iniciales y permitió formular K04. No aportó evidencia sensible sobre una obra generativa real: ésa sigue siendo una laguna. En el mismo commit quedan, entre otros:

| Ruta pendiente | Blob SHA | Pregunta que justificaría leerla |
|---|---|---|
| `references/orchestration/arrangement-density.md` | b14bf07e788ee050a00ea0aa7dba277adcccfa78 | ¿Distingue densidad, actividad e independencia con más precisión? |
| `references/rhythm-groove/odd-meters-polyrhythm.md` | 845434e25ecb389f42d0c84d91fa256b4dcb0cf7 | ¿Cómo se componen relaciones entre ciclos y acentos sin reducirlas a rareza? |
| `benchmarks/README.md` y transcripciones enlazadas | 864379bcacf1dc4a7c90bdb792d0ffbea8ebdd9d | ¿Qué se comparó realmente y qué puede concluirse de respuestas escritas? |

No se presupone que cerrar toda esta colección sea la mejor continuación. Una fuente más pequeña con partitura, audio, variantes y razonamiento del compositor podría aportar mayor profundidad. Sigue abierta la necesidad de observar materiales sonoros reales y de estudiar tradiciones específicas sin reducirlas a una paleta de efectos.

Este expediente amplía composición y universos expresivos, sobre todo su desarrollo y coexistencia. No prueba invención funcional, no completa sensibilidad artística, no decide la arquitectura de la colección y no cierra P08.


# C008 — Situaciones posibles, modelos discutibles y decisiones bajo incertidumbre

Fecha: 2026-12-02. **Expediente complementario de la etapa 04; dos formulaciones candidatas, C008-K01/K02.** Parte del patrimonio de 119 K y contrasta especialmente S004, S020, S027, S028 y C002. No es una skill, una implementación ni evidencia de que VALIRIS produzca mejores concepciones.

## 1. Pregunta y alcance

La laguna no consistía en conocer más nombres de gráficos. Faltaba profundizar cómo un producto puede permitir pensar y actuar cuando varias situaciones son posibles, distintas explicaciones siguen siendo compatibles con la evidencia y el resultado de una decisión depende de lo que todavía no sabemos.

El estudio distingue tres preguntas: qué podría ocurrir dentro de un modelo; qué sabemos sobre la adecuación de ese modelo; y qué consecuencias tendría una acción para una persona o un colectivo. Una representación puede hacer bien una de esas tareas y mal otra. La incertidumbre no convierte cualquier dato ausente en una distribución de probabilidad, ni una simulación transforma sus hipótesis en conocimiento del mundo.

Se estudiaron cinco fuentes primarias. Dos desarrollan representaciones concretas; una plantea un cambio de objeto desde el modelo único hacia familias de modelos; dos contrastan las inferencias que sería tentador universalizar. D058/S031 y D060 aportan contraste de skills, con procedencia y cobertura separadas.

## 2. Fuentes y lectura efectiva

| Fuente | Versión y acceso | Alcance efectivo |
|---|---|---|
| Jessica Hullman, Paul Resnick y Eytan Adar, *Hypothetical Outcome Plots Outperform Error Bars and Violin Plots for Inferences about Reliability of Variable Ordering* | PLOS ONE 10(11), e0142444, 2015. [Artículo](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0142444), [DOI](https://doi.org/10.1371/journal.pone.0142444). | Prosa completa, métodos, resultados, discusión, limitaciones y bibliografía; PDF de 25 páginas. Figuras 1/2 inspeccionadas en página 2. Animaciones, datos y suplementos no ejecutados ni reanalizados. Algunas fórmulas del HTML se extraen como imágenes vacías: no se declara verificación integral de la matemática. |
| Matthew Kay, Tara Kola, Jessica Hullman y Sean Munson, *When (ish) is My Bus?* | CHI 2016. [Página del laboratorio](https://idl.uw.edu/papers/when-ish-is-my-bus), [PDF de autores](https://idl.cs.washington.edu/files/2016-WhenIsMyBus-CHI.pdf), [DOI](https://doi.org/10.1145/2858036.2858558). | Texto completo de 12 páginas y bibliografía. Páginas 4/5/6/7/9 inspeccionadas visualmente; figuras 1–7. No uso de la aplicación ni ensayo de sus controles. |
| Steve Bankes, *Exploratory Modeling for Policy Analysis* | Operations Research 41(3), 435–449, 1993. [Registro editorial](https://pubsonline.informs.org/doi/10.1287/opre.41.3.435), [copia del artículo original](https://www.pipelinephysics.com/DiscussionGroup/Papers/DMDU/Bankes%201993.pdf). | Texto completo de 15 páginas impresas, más portada bibliográfica del PDF. La extracción mezcla algunos finales de columna; se contrastaron directamente las páginas impresas 440–442, núcleo de distinción, familias y restricciones. No ejecución ni auditoría de las técnicas citadas. |
| Lace M. K. Padilla, Maia Powell, Matthew Kay y Jessica Hullman, *Uncertain About Uncertainty* | Publicado 22/01/2021, volumen 11 de 2020, artículo 579267. [Artículo íntegro](https://pmc.ncbi.nlm.nih.gov/articles/PMC7868089/), [DOI](https://doi.org/10.3389/fpsyg.2020.579267). | Texto completo de los dos experimentos, discusión, límites y bibliografía. PDF de 23 páginas; páginas 3/7 y figuras 1/4/5 inspeccionadas. Sin reanálisis de datos. |
| Alex Kale, Matthew Kay y Jessica Hullman, *Visual Reasoning Strategies for Effect Size Judgments and Decisions* | Versión de autores arXiv:2007.14516v3, 12/09/2020, 11 páginas; publicación vinculada a [DOI](https://doi.org/10.1109/TVCG.2020.3030335). [PDF leído](https://idl.cs.washington.edu/files/2021-EffectSizeJudgments-VIS.pdf), [página del laboratorio](https://idl.uw.edu/papers/effect-size-judgments). | Texto completo, incluidos diseño, exclusiones, análisis cualitativo, límites y bibliografía. Páginas 1/7 inspeccionadas: figuras 1/5/6/7/8. No se confunde el nombre de archivo 2021 con la versión de autor 2020 observada. |

Las cinco copias se conservaron temporalmente para lectura y huellas; no se redistribuyen artículos, figuras o código en GitHub. HOP y Padilla declaran CC BY; Bus y Kale conservan avisos de derechos de autor/publicación. El acceso a Bankes mediante una copia no establece licencia abierta. Las bibliografías se leyeron como bibliografías, no como estudios adicionales completados.

La extracción de PDF reconstruyó algunas figuras como tablas con valores. **Esas tablas automáticas no se aceptan como datos publicados.** Las observaciones visuales y las cifras citadas aquí proceden del texto del artículo o de páginas inspeccionadas. En Kale las fórmulas extraídas contienen errores de espaciado y símbolos: se estudió el argumento y el diseño, sin afirmar una auditoría de su modelo estadístico.

## 3. Qué aportan realmente las fuentes

### Evidencia delimitada

**HOP, 2015.** En el experimento, 288 participantes completaron tareas sobre distribuciones de una, dos y tres variables. La ventaja de HOP se concentró en determinadas comparaciones entre variables; algunas estimaciones univariantes fueron peores. En la condición correlacionada, HOP además contenía información conjunta que las representaciones marginales no expresaban: no puede atribuirse toda diferencia a la animación. Los autores reconocen límites de muestra, tareas, alternativas comparadas, integración temporal y muestreo finito. No se deduce que animar sea siempre superior.

**Bus, 2016.** El trabajo combina una encuesta de 172 usuarios, diseño iterativo y un estudio con 541 participantes completos. Los dotplots de 20 puntos redujeron la dispersión de estimaciones frente a densidades en ese contexto; los de 100 no ofrecieron la misma ventaja y las densidades resultaron más atractivas. Se evaluó estimación y valoración de representaciones, no una mejora longitudinal comprobada de decisiones al desplazarse. La proporción aproximada 1,15 corresponde a la comparación de desviaciones estándar que presenta el análisis, no a una mejora universal del 15 % del producto.

**Bankes, 1993.** Es un argumento metodológico, no un ensayo con usuarios. Explica cómo explorar implicaciones de supuestos mediante múltiples modelos cuando uno solo no puede representar con fiabilidad el sistema para la pregunta planteada. Incluye variaciones de estructura, funciones y resolución, además de parámetros. La selección de casos puede buscar condiciones, límites o excepciones pertinentes. Su utilidad depende de la estrategia y de las restricciones que hacen plausibles los modelos; no demuestra que más simulaciones produzcan automáticamente conocimiento válido.

**Padilla y colaboradores, 2021.** Dos experimentos, cada uno con 90 participantes, combinaron dispersión de pronósticos y confianza cualitativa del pronosticador. Cambiaron las decisiones, con mayor cautela en determinadas condiciones de mayor incertidumbre. Tipo de incertidumbre y formato —gráfico frente a texto— estaban confundidos; hubo heterogeneidad y mayor variabilidad de respuesta en el segundo estudio. La tarea y sus incentivos eran experimentales. El hallazgo no calibra la confianza de un experto ni acredita que ser más conservador sea mejor para cualquier situación.

**Kale y colaboradores, 2020.** El análisis cuantitativo final incluyó 622 participantes y el cualitativo 442. Comparó estimación de efecto y decisiones incentivadas con ocho diseños. Las representaciones que facilitaron las estimaciones menos sesgadas no fueron necesariamente las mejores para decidir. Las estrategias se autorreportaron; los incentivos, distribuciones y escalas limitan generalización. La estimación no estaba incentivada igual que la decisión. Es un contraste empírico contra convertir exactitud perceptiva en garantía de calidad decisoria, no una nueva jerarquía universal de gráficos.

### Lo observado en los materiales

En HOP se observa la misma escala para resúmenes y una secuencia representada de resultados individuales. Se vio la figura estática; no se experimentó la animación.

En Bus se observan dos agrupaciones distintas: un autobús por fila o varios de una ruta en la misma fila. La elección cambia qué comparación queda próxima. La propuesta descartada separa el número puntual del gráfico de incertidumbre; las propuestas posteriores los aproximan. La figura de cuantiles muestra por qué extracciones aleatorias distintas pueden variar de apariencia y propone posiciones de cuantiles estables. Las figuras de resultados permiten contrastar dispersión y preferencias sin confundirlas.

En Padilla, una misma distribución aparece acompañada por distintas etiquetas de confianza. Esto hace visible que el conocimiento sobre el pronóstico puede cambiar sin que se haya ensanchado la distribución mostrada. La figura es un estímulo experimental, no evidencia de calibración del modelo.

En Kale se observan variantes con y sin marcas explícitas de media, y ejemplos de distintas estrategias de lectura. La alternativa visual existe; su efecto no se determina mirándola una vez.

**Interpretación de VALIRIS:** estos materiales enriquecen el repertorio de relaciones concebibles. La traducción a las siguientes posibilidades de producto es nuestra elaboración y permanece sin probar.

## 4. C008-K01 — Permitir explorar situaciones conjuntas conservando las dependencias entre sus partes

**Problema que abre.** Un producto muestra intervalos separados para duración, disponibilidad, demanda o resultados. La persona necesita comprender qué puede suceder conjuntamente. Conocer la incertidumbre de cada variable por separado puede ser insuficiente para imaginar una situación coherente.

**Mecanismo generador.** Convertir una situación posible en un objeto explorable: sus entidades, relaciones y consecuencias se mantienen vinculadas dentro de un recorte declarado. Cambiar de situación permite comparar cómo varía el conjunto; observar o fijar una condición pertinente permite examinar qué otras posibilidades siguen siendo compatibles con ella. Condicionar una representación y actuar para cambiar esa condición en el mundo son operaciones distintas: la segunda necesita una justificación causal que la primera no aporta. La unidad puede mostrarse como escena, estado, mapa, recorrido o configuración, según el dominio. No exige animación, una estética de simulador ni un número fijo de muestras.

**Distinción decisiva, ejemplo lógico propio.** Supongamos dos cantidades A y B. A puede valer 1 o 3; B, 2 o 4. Comparamos dos modelos, cada uno con dos parejas igualmente probables. Si las parejas son (1,2) y (3,4), B supera siempre a A. Si son (1,4) y (3,2), sucede en la mitad de los casos. Las distribuciones individuales son iguales; la relación conjunta cambia la respuesta. Mostrar dos rangos iguales no permite reconstruir esa diferencia.

El ejemplo es una construcción matemática ilustrativa, no datos de usuarios ni del artículo. También indica por qué emparejar cuantiles de variables diferentes sin justificarlo puede inventar dependencia, y por qué variarlas independientemente puede destruirla.

**Ejemplo de producto, elaboración propia.** Una aplicación para organizar un encuentro vecinal podría permitir explorar configuraciones conjuntas del día, con su alcance explícito. La lluvia modifica a la vez el espacio utilizable, el montaje y determinadas actividades; una llegada tardía afecta una preparación y a quienes dependen de ella. La persona podría recorrer situaciones coherentes y observar qué partes del encuentro permanecen viables, en lugar de consultar una lista de riesgos inconexos.

La acción creativa sería poder conservar una propuesta, fijar «esta actividad debe seguir siendo posible» y explorar situaciones que la comprometen. La respuesta podría revelar una relación que conviene rediseñar: separar una actividad de un recurso único, introducir una modalidad reversible o reducir una dependencia. Si solo existen escenarios cualitativos, se presentan como tales. Mostrar diez escenas no autoriza a decir que cada una tiene una probabilidad del 10 %.

**Delta frente al patrimonio.** S020-K01/K02 ya relaciona razonamiento y forma; C002-K01 redistribuye trabajo cognitivo y ya propone representar disponibilidad incierta como un conjunto de situaciones; C002-K02 permite cuestionar supuestos; S028 conserva diferencias entre conocimiento y posiciones. La candidata precisa ese objeto: preservar dependencias conjuntas que no pueden reconstruirse a partir de distribuciones marginales y permitir preguntas condicionadas sobre el conjunto. No se cuenta de nuevo la mera presentación de escenarios. Si una formulación posterior eliminara la dependencia conjunta y sus consecuencias para las preguntas posibles, el delta desaparecería y debería integrarse como especialización de C002-K01.

**Condiciones.** Debe poder saberse qué relación proviene de observaciones, de un modelo o de una suposición. Las situaciones deben conservar las dependencias pertinentes y declarar las exclusiones. Una secuencia finita puede omitir casos raros; una imagen convincente puede hacer parecer observado lo simulado. Cuando la pregunta necesita una respuesta exacta, un resumen, tabla o cálculo explícito puede ser más apropiado que recorrer escenas. Explorar no equivale a reservar, prometer o ejecutar.

**Contraejemplos.** Animar valores con variaciones aleatorias independientes aunque compartan una causa; presentar una secuencia de futuros como trayectoria temporal inevitable; mostrar escenarios plausibles como muestra calibrada; sustituir una probabilidad desconocida por opacidad; ocultar un resultado decisivo porque no apareció en pocas muestras. En experiencias contemplativas, la ambigüedad puede tener valor propio; esta formulación no obliga a convertirla en incertidumbre estadística.

**Destino.** Creative P02/P03/P04/P05/P06. Realization recibe representación de dependencia, muestreo o enumeración, comparación estable, precisión y accesibilidad. No se implementó el ejemplo.

## 5. C008-K02 — Hacer explorable dónde una decisión resiste y dónde cambia al variar las explicaciones del mundo

**Problema que abre.** Dos modelos explican lo observado pero sugieren decisiones distintas. Un producto que entrega una media o el resultado del modelo preferido puede esconder la discrepancia que más importa. También puede ocurrir lo contrario: los modelos discrepan sobre cifras y, aun así, sostienen la misma decisión.

**Mecanismo generador.** Concebir una experiencia donde acciones candidatas, modelos, supuestos, observaciones y consecuencias tengan relaciones inspeccionables. La pregunta pasa de «¿cuál es el pronóstico?» a «¿en qué condiciones esta opción conserva el valor que buscamos y en cuáles deja de hacerlo?». La aplicación puede permitir encontrar una situación que contradice la propuesta, identificar una zona de acuerdo práctico o descubrir qué información cambiaría una elección.

No se necesita imponer un promedio de modelos, probabilidades inventadas o una función única de utilidad. Puede haber varias interpretaciones del beneficio y del coste, y varias personas afectadas. Una decisión robusta respecto de los casos examinados no está garantizada frente a todos los futuros posibles.

**Ejemplo de producto, elaboración propia.** Un colectivo quiere transformar una nave en taller abierto. Una explicación de la baja participación actual atribuye el problema al horario; otra, a que las actividades requieren conocimientos previos; otra, a que falta una persona que ayude a incorporarse. Una aplicación de exploración podría permitir concebir y comparar propuestas que responden de modo diferente a esas explicaciones: ampliar horas, cambiar el formato de actividad o crear formas de acogida.

No bastaría con tres pestañas de predicciones. La relación fértil sería descubrir que una propuesta sigue siendo útil bajo varias explicaciones, mientras otra solo tiene sentido bajo una de ellas; o que una observación accesible distinguiría las explicaciones antes de asumir un compromiso difícil de revertir. El producto puede conservar lo que se aprendió, señalar qué inferencia pierde apoyo y permitir revisar una propuesta. No puede inferir efectos causales solo porque alguien dibuje una flecha entre «acogida» y «participación».

Una variación más expresiva podría presentar posibles configuraciones del taller, con las actividades que cada una permite y las renuncias que implica. La exploración no necesita reducir el valor comunitario, el carácter del espacio o el placer de crear a una cifra única.

**Delta frente al patrimonio.** C002-K02 ya permite modificar el fundamento de un argumento e incluso cuestionar su modelo. S004-K01/K02 ya identifica incertidumbre y premisas críticas; S027-K01 ya explora límites donde cambia un régimen funcional. La aportación aquí es la relación explícita entre una familia de explicaciones y un conjunto de decisiones: localizar acuerdo práctico, fragilidad y diferencias relevantes para actuar sin exigir una explicación única. «Recoger más evidencia» y «variar un supuesto» no se contabilizan como K adicionales.

**Condiciones.** La familia examinada necesita una justificación y un límite; no representa todos los modelos posibles. Las alternativas deben compararse con unidades, horizontes y consecuencias compatibles. Si varían simultáneamente valores y creencias, hace falta reconocer ambas diferencias. El modelo puede transformar una hipótesis en una consecuencia condicional; corroborar causalidad o trasladarla a otra población requiere evidencia adicional.

**Contraejemplos.** Promediar modelos que representan fenómenos o supuestos incompatibles; tratar como mejor una opción porque funciona en más modelos duplicados; elegir casos solo favorables; presentar un mapa de fragilidad sin explicar qué queda fuera; usar una etiqueta de confianza para legitimar una predicción. Si existe una relación bien conocida y la decisión es simple, una familia compleja de modelos puede añadir trabajo sin abrir ninguna posibilidad útil.

**Destino.** Creative P01/P02/P03/P04/P05/P06. El conocimiento permite concebir instrumentos de exploración, no decide una arquitectura técnica. Realization recibe modelos, comparabilidad, trazabilidad, búsquedas, actualización y comprobación de las inferencias. El ejemplo no fue construido ni evaluado.

## 6. Especializaciones que no incrementan K

| Aporte conservado | Relación con el patrimonio | Razón para no duplicar |
|---|---|---|
| Separar observación, hipótesis, predicción, calidad de evidencia y posición. | S028 y C002; D060 refuerza el vocabulario. | Precisa objetos existentes; no abre por sí solo un mecanismo nuevo. |
| Buscar una observación cuyos resultados esperados difieran entre explicaciones. | S004-K01/K02, S028, C008-K02; S031. | Especialización útil de contraste y adquisición de conocimiento, desarrollada en el ejemplo, sin nueva K separada. |
| Distinguir distribución de resultados y calidad del modelo. | C002-K02/S028; Padilla aporta contraste experimental. | Condición de interpretación y representación, no una escala universal de confianza. |
| Seleccionar representación por la pregunta y la situación de uso. | S020 y C002-K01. | Bus y Kale añaden alternativas efectivas y límites empíricos; no sustituyen el principio por un gráfico recomendado siempre. |
| Relacionar precisión, lectura rápida, atractivo y esfuerzo. | S020, S017 y patrimonio artístico. | Confirma que las ganancias no se reducen a un único indicador. |
| Diferenciar consecuencia simulada, predicción y efecto causal. | S004, C002, S028; contraste S031/D060. | Profundización semántica y límite de la transferencia, sin prometer identificación causal automática. |

## 7. Crítica, convergencia y culminación de este frente

Las búsquedas de skills produjeron numerosas unidades de visualización genérica, sensibilidad numérica, simulación técnica y organización de investigación. Algunas fueron útiles como control de límites; muchas repitieron selección por tarea, separación de hechos e hipótesis o verificación. El expediente S031 completo aporta cero K nuevas y D060 conserva su lectura parcial sin elevarla a condición de suficiencia.

Los resultados situados de HOP, Bus y Kale refuerzan la necesidad de considerar conjuntamente la operación buscada, las estrategias de lectura y el contexto. Las diferencias entre estudios desaconsejan deducir de ellos una técnica ganadora para toda incertidumbre. Padilla profundiza la distinción de capas; Bankes amplía el objeto de exploración a modelos y decisiones. Para las preguntas de esta investigación, añadir otra familia de gráficos sin identificar una diferencia sustancial de mecanismo tendría un rendimiento intelectual marginal; ese es un juicio sobre el alcance actual, no una ley sobre productos o visualizaciones.

**Dictamen del frente:** la laguna de concepción sobre incertidumbre y comparación de modelos está suficientemente atendida para consolidar el patrimonio en etapa 05. Ahora existen mecanismos, ejemplos, diferencias semánticas y contraejemplos para concebir aplicaciones que mantengan posibilidades conjuntas, permitan discutir explicaciones y exploren decisiones condicionadas.

Esto no significa dominar todos los modelos causales, sistemas complejos o métodos de simulación. La elección y validación de un modelo para una aplicación real exige conocimiento específico; cuando falte, el producto debe reconocerlo. La plausibilidad, pertinencia o identificabilidad causal pueden limitar ya P01/P02 si sostienen el valor diferencial prometido. Haría falta investigación contextual antes de afirmar ese valor, además de las comprobaciones técnicas y empíricas de realización. Esta frontera no impide consolidar formulaciones generales condicionales ni justifica prolongar P08 sin una pregunta sustancial. La mejora creativa de la colección y la suficiencia integral de P08 quedan fuera del dictamen de este expediente.

## 8. Persistencia y relación con Realization

El [registro de lectura](../evidence/stage04-C008-S031-read-register.json) conserva identidades, huellas, versiones, alcance visual y cursores. Las búsquedas y cualificaciones se conservan en el [registro del frente](../evidence/stage04-root-search-log.json).

Los requisitos técnicos y artísticos derivados se incorporan a 30-stage04-realization-increment.md. Aquí se preserva el conocimiento para concebir la posibilidad; no se ejecutaron scripts de las fuentes, modelos, controles interactivos ni experimentos nuevos.


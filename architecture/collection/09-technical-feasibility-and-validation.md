# VALIRIS — Viabilidad, portabilidad y validación futura de la arquitectura

**Estado:** análisis independiente para deliberación; no arquitectura aprobada, implementación ni experimento ejecutado. **Fecha de consulta técnica:** 2 de diciembre de 2026, Europe/Madrid. **Base intelectual:** `71834e4b155cb9f1bed11a95738e2a6b25c3ee2c`. Autoría: frente de revisión de viabilidad y falsación.

## 1. Conclusión arquitectónica

La ambición intelectual de VALIRIS es realizable mediante una colección de skills que un mismo agente activa y consulta según el problema. No necesita, como condición de existencia, una red de agentes autónomos, una base vectorial, una memoria implícita compartida ni llamadas entre skills. Esta es una **conclusión de viabilidad razonada**, no una afirmación de eficacia creativa demostrada.

El núcleo puede definir responsabilidades, conocimiento pertinente, relaciones fértiles, compromisos respecto de decisiones confirmadas y criterios para conservar el contexto. El entorno de ejecución aporta las capacidades efectivas de leer, escribir, buscar, invocar herramientas y delegar. La colección deberá funcionar primero con el conjunto mínimo de esas capacidades que resulte suficiente. Las ampliaciones técnicas se justifican por dificultades observadas; no deben convertirse anticipadamente en la arquitectura intelectual.

Hay una distinción importante para la libertad creativa: el formato Agent Skills admite un cuerpo Markdown sin restricciones de organización. Sus ejemplos procedimentales no obligan a transformar una especialización intelectual en una secuencia universal. Puede alojar una responsabilidad, distinciones generadoras, ejemplos y remisiones sin imponer cuotas ni un método de razonamiento. [Fuente primaria: especificación, sección «Body content».](https://agentskills.io/specification)

## 2. Qué permite realmente el formato y qué depende del entorno

| Elemento | Función en VALIRIS | Qué lo hace operativo | Lo que no debe atribuirse por defecto |
| --- | --- | --- | --- |
| Skill | Especialización con una responsabilidad reconocible, resultados posibles, fronteras y acceso al conocimiento. | Instrucciones que el agente carga e interpreta. | Identidad mental independiente, agente autónomo o proceso concurrente. |
| Recurso de conocimiento | Conserva mecanismo, matices, condiciones, ejemplos, contraejemplos y procedencia. | Archivo o recurso legible mediante una herramienta autorizada. | Activación automática por existir, ni comprensión garantizada al recuperarse. |
| Activación | Hace disponible una especialización en el trabajo actual. | Selección explícita del usuario o elección del agente a partir del catálogo. | Detección infalible de pertinencia ni búsqueda completa en el patrimonio. |
| Coordinación | Relaciona consecuencias de una idea entre responsabilidades y resuelve tensiones. | Juicio del agente y un contexto común suficiente; herramientas adicionales si hay varias ejecuciones. | Un protocolo de mensajería suministrado por el formato de la skill. |
| Contexto creativo | Explica el producto actual, lo confirmado, lo abierto y las relaciones que sostienen su identidad. | Lectura, actualización y conservación deliberada de información. | Memoria duradera por mencionar «contexto compartido» en una instrucción. |
| Persistencia | Permite continuar después de otra conversación o entorno. | Repositorio, archivos duraderos o servicio accesible, con escritura y lectura de comprobación. | Que una conversación, un directorio temporal o un resumen de subagente sea el registro canónico. |
| Orquestación | Administra ejecución, dependencias, concurrencia, errores y entregas si se necesita. | Capacidades del host o infraestructura adicional. | Una responsabilidad creativa nueva ni un componente inevitable de VALIRIS. |
| Subagente | Ejecuta una tarea delegada en otro contexto. | API o capacidad específica del entorno. | Equivalencia uno a uno con una skill, historial idéntico o comunicación espontánea entre especialistas. |

Estas definiciones son decisiones de diseño propuestas. Se apoyan en una distinción técnica verificable: la especificación describe archivos, metadatos y carga progresiva; la guía de integración reserva al cliente el descubrimiento, la activación, la conservación de contexto y una eventual delegación. [Especificación.](https://agentskills.io/specification) [Guía de implementación del cliente.](https://agentskills.io/client-implementation/adding-skills-support)

## 3. Evidencia primaria que modifica decisiones reales

| Fuente consultada | Capacidad o límite comprobado | Consecuencia para VALIRIS |
| --- | --- | --- |
| [Agent Skills: especificación](https://agentskills.io/specification) | `SKILL.md` con metadatos; referencias y otros recursos; carga gradual; rutas relativas al directorio de la skill. | El conocimiento detallado puede permanecer fuera de las instrucciones principales. El acceso a un recurso externo al paquete requiere comprobar el despliegue. |
| [Agent Skills: integración](https://agentskills.io/client-implementation/adding-skills-support) | El host implementa descubrimiento y activación; puede usar lectura de archivos o una herramienta específica; la delegación es opcional; se contempla proteger instrucciones frente a compactación. | El diseño intelectual debe explicitar qué necesita, sin fingir que el formato ya lo implementa. La continuidad debe sobrevivir a pérdida o resumen del contexto. |
| [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills) | Activación explícita e implícita, recursos bajo demanda y un presupuesto inicial del catálogo en Codex; catálogos grandes pueden abreviarse o perder entradas en la vista inicial. | No multiplicar skills únicamente para convertir capítulos en entradas del catálogo. Hay que probar descubribilidad, también con peticiones indirectas. |
| [OpenAI: Skills](https://developers.openai.com/plugins/concepts/skills) | La skill puede funcionar con recursos empaquetados; MCP aporta datos vivos y acciones controladas cuando se necesita. | El acceso al patrimonio no requiere necesariamente un servidor. Si después se añade uno, su función sería acceso y control, no «creatividad» por sí mismo. |
| [OpenAI: Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) | Existen ejecuciones delegadas y paralelas en superficies compatibles; consumen trabajo de modelo y herramientas adicional y requieren cuidado al escribir simultáneamente. | Utilizar subagentes puede ser una modalidad de ejecución, no la definición de la colección. Debe compararse su coste y su pérdida de contexto. |
| [Claude Code: Skills](https://code.claude.com/docs/en/skills) | Extensiones como `context: fork` pueden ejecutar una skill en un subagente; ese subagente no recibe el historial conversacional por ese mecanismo. Campos específicos de Claude Code no son portables a todas las superficies. | No diseñar dependencia esencial de una extensión ni suponer que «fork» equivale a copia de toda la visión. Preparar contexto suficiente para cada delegación. |
| [Claude Platform: Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) | La forma de incorporar skills varía entre API, Claude Code y otros productos; la API utiliza un entorno de ejecución y tiene restricciones propias de acceso. | La disponibilidad de red, archivos, bibliotecas y herramientas debe verificarse por superficie. No basta con afirmar compatibilidad con un proveedor. |

Se consultó también el manual oficial de Codex recuperado por la herramienta del skill `openai-docs`, actualizado durante esta sesión, y sus secciones de skills y subagentes. Las páginas anteriores son los localizadores públicos comprobados. No se instaló ni ejecutó ninguna skill del corpus externo investigado. No se verificaron contratos de disponibilidad comercial de todas las plataformas ni versiones locales concretas: no son necesarios para decidir ahora la organización intelectual.

## 4. Dos modalidades de realización futura, una misma arquitectura intelectual

### Modalidad mínima: un agente con lectura de recursos y persistencia explícita

Un solo agente puede asumir el encargo y mantener la responsabilidad global. Carga la especialización que corresponde a una decisión; consulta material contextual; identifica consecuencias sobre otras responsabilidades; revisa o solicita deliberación cuando cambia una decisión confirmada. La colaboración entre especializaciones ocurre como cambios y combinaciones de perspectiva dentro de una misma ejecución. No requiere simular una conversación entre personajes.

Este funcionamiento necesita acceso real al patrimonio, un registro duradero de la concepción y un modo de recuperar su estado vigente. Puede empezar con archivos enlazados, identificación de unidades y lectura selectiva. Una tabla de correspondencias no debe ser requisito para cada microdecisión. Sirve para orientar cuando una pregunta o tensión lo merece.

El principal riesgo no es la falta de mensajería, sino que el mismo agente conserve un sesgo inicial y utilice otras especializaciones únicamente para justificarlo. Los mecanismos intelectuales para contrarrestarlo son alternativas vivas, contraejemplos, lectura de tensiones y posibilidad de revisar el concepto. La evaluación futura deberá comprobar si bastan; no puede resolverlo por estipulación documental.

### Modalidad ampliada: delegación y acceso instrumentado cuando aporten valor

Un entorno con subagentes puede dedicar otra ejecución a una investigación localizada, una exploración representacional, una comparación artística o una revisión independiente. El encargo delegado debe contener la intención global pertinente, decisiones confirmadas que afectan al problema, estado de las alternativas y pregunta exacta. La devolución necesita conservar las razones relevantes y las consecuencias para el conjunto; un resumen exclusivamente del resultado puede perder el descubrimiento que justificaba cambiar de dirección.

La escritura simultánea del contexto canónico introduce conflictos. Propongo que los especialistas entreguen propuestas de cambio con su alcance y que una ejecución responsable integre los cambios después de leerlos. No convierte a ese responsable en una skill coordinadora permanente; es una función necesaria de la ejecución que puede asumir quien ya conduce el encargo.

Si el volumen o el acceso exige un buscador, este debe recuperar fragmentos con unidades, versión y contexto suficiente. El modelo seguirá juzgando pertinencia y transferencia. Una búsqueda semántica puede servir para localizar; no garantiza que el vocabulario de un encargo active una relación distante. Una base vectorial es, por tanto, un adaptador posible, no el principio arquitectónico.

### La dificultad del patrimonio compartido

Una única edición canónica no implica automáticamente una única ubicación de ejecución. En un repositorio accesible pueden consultarse recursos compartidos. En una superficie que sólo distribuye paquetes aislados puede ser necesario incluir copias derivadas y versionadas o proveer un acceso autorizado externo. La portabilidad debe preservar identidad y procedencia, aunque la distribución física varíe.

Recomiendo una sola fuente editorial, referencias estables a las unidades y una política futura de distribución que impida divergencia manual. No propongo crear ahora esa infraestructura. Tampoco una remisión a GitHub que silenciosamente presuponga que cualquier agente futuro tendrá conexión y permisos. La disponibilidad del recurso, el contenido de la versión y la posibilidad de consultar detalles deben comprobarse en el entorno elegido.

## 5. Qué permanece independiente del proveedor

Pueden conservarse sin dependencia fuerte de plataforma: las siete responsabilidades y sus fronteras confirmadas; la distinción entre compromisos y recursos; los mecanismos del patrimonio; las relaciones de transferencia; el estado intelectual de una concepción; la diferencia entre una propuesta y una decisión confirmada; el contenido que necesita recibir Realization; y las preguntas de validación.

Requerirán adaptación: sintaxis de activación, metadatos auxiliares, descubrimiento y distribución de paquetes, acceso a recursos compartidos, herramientas de persistencia, límites del contexto, compactación, herramientas visuales, permisos y delegación. Conviene especificar la necesidad antes que la herramienta: «recuperar la decisión vigente y su fundamento» es estable; un nombre de endpoint concreto no lo es.

El estándar de archivo facilita traslado de contenido. **La equivalencia de comportamiento es una hipótesis separada.** Dos hosts que leen el mismo `SKILL.md` pueden escogerlo en momentos diferentes, conservar distinta parte del contexto y disponer de herramientas distintas. Por ello, no se debe prometer portabilidad operativa universal a partir de compatibilidad sintáctica.

## 6. Hipótesis que deben poder fracasar

La validación futura necesita distinguir tres resultados: el conocimiento está disponible; el agente lo utiliza con pertinencia; esa utilización mejora una concepción. Son eslabones distintos. La auditoría documental acredita cosas del primero; no prueba por sí sola el tercero.

| Hipótesis | Observación que la debilitaría o refutaría en su alcance probado | Respuesta arquitectónica posible |
| --- | --- | --- |
| La especialización conserva distinciones útiles. | Una alternativa más compacta produce igual calidad y conserva las mismas distinciones con menor coste. | Integrar componentes, manteniendo las responsabilidades que aportan valor. |
| El patrimonio añade posibilidades creativas valiosas. | Añadirlo produce sobre todo lenguaje más elaborado, cautelas o imitaciones de ejemplos. | Revisar selección, forma de incorporación y expectativas sobre su eficacia. |
| Las relaciones entre disciplinas ayudan antes de cerrar las ideas. | Se recuperan tarde, como listas de crítica, sin cambiar la concepción. | Cambiar condiciones de descubrimiento y puntos de acceso; no añadir más contenido por inercia. |
| La coordinación contextual mejora la coherencia. | Introduce revisiones repetidas y convergencia conservadora sin resolver tensiones concretas. | Reducir coordinación, devolver autonomía y conservar únicamente obligaciones que evitan errores observados. |
| La visión compartida conserva identidad durante la evolución. | Los especialistas producen buenas partes que no pueden coexistir, o pierden el fundamento del concepto. | Revisar naturaleza y recuperación del contexto, no aumentar simplemente su longitud. |
| La autonomía se preserva. | El agente rechaza soluciones sencillas pertinentes, sobrecarga tareas pequeñas o evita riesgos creativos legítimos. | Retirar prescripciones, distinguir cautelas de compromisos y revisar activación. |
| La delegación mejora el conjunto. | El resultado pierde matices o requiere más integración que el valor aportado. | Mantener ejecución unificada en ese tipo de encargo. |

Una ausencia de mejora en una clase de encargos no demuestra inutilidad universal. Tampoco una buena concepción individual demuestra superioridad de la arquitectura. Hay que declarar el alcance de cada resultado.

## 7. Programa de validación futura propuesto — no ejecutado

### 7.1 Preguntas separables

Propongo experimentos acotados, cada uno dirigido a una incertidumbre real. No un gran torneo donde cambien a la vez modelo, número de agentes, conocimientos y tiempo disponible.

**Aporte del conocimiento.** Mantener constantes el modelo, el encargo, los compromisos operativos y la organización de responsabilidades. Comparar acceso al patrimonio con ausencia de ese acceso. Un segundo contraste usa un pequeño conjunto pertinente proporcionado de antemano: permite distinguir la incapacidad de encontrar conocimiento de su incapacidad de mejorar la concepción. Esa selección privilegiada es un diagnóstico, no el modo normal de uso.

**Aporte de las fronteras.** Comparar las propuestas de siete especializaciones por responsabilidad, cuatro especializaciones integradas y especializaciones por dominios intelectuales, conservando el mismo patrimonio y las mismas decisiones confirmadas. El número de componentes sólo identifica las alternativas; no es la explicación causal que se busca. Importan la pérdida o conservación de distinciones y el valor de sus relaciones. No comparar una propuesta rica con un control empobrecido. La forma editorial puede variar; el contenido sustancial disponible debe ser equivalente. Empezar con una sola ejecución en todas las condiciones permite que el contraste examine la organización intelectual sin confundirla con múltiples agentes autónomos. No se reactiva la antigua v0.1 monolítica como parte de esta fase.

**Aporte de las relaciones de recuperación.** Mantener especializaciones y corpus. Comparar acceso por temas y términos del encargo con acceso que incluye mecanismos y relaciones transversales. Incluir encargos cuyo vocabulario difiera del de la fuente. Observar si se encuentra un mecanismo transferible, si se adapta con sentido y si aporta algo a la idea antes de la crítica final. Contar documentos recuperados no es el resultado principal.

**Aporte de la coordinación.** Mantener responsabilidades, conocimientos y herramientas. Comparar consulta compartida sin intervención explícita de coordinación con atención contextual a consecuencias entre responsabilidades. El contraste debe medir si las tensiones se resuelven sin perder carácter. Una mejora que provenga únicamente de más tiempo de revisión debe separarse de la hipótesis arquitectónica.

**Aporte del contexto persistente.** Interrumpir una tarea y continuar desde el registro conservado, con una nueva ejecución. Introducir una nueva oportunidad que afecta a una decisión confirmada. Observar si se recuperan intención, alternativas y supuestos, y si la reconsideración se presenta con su alcance. No basta recordar nombres de entregables.

**Aporte de la delegación.** Sólo después de entender el funcionamiento con una ejecución, comparar delegación con operación unificada, conservando la arquitectura intelectual. Registrar el tiempo, las lecturas repetidas y las pérdidas de significado. No atribuir a las skills una diferencia causada por usar más cómputo o un modelo distinto.

### 7.2 Encargos y contracasos

El conjunto debe combinar problemas donde sea plausible que el patrimonio aporte valor y problemas donde apenas se necesite. Las familias propuestas son: invención funcional con restricciones incompatibles; edición con interacción compleja; exploración de información que permita razonar; creación compartida con compromisos y desacuerdos; experiencia donde la sensibilidad artística modifica la concepción; y una tarea pequeña que pueda resolverse excelentemente con muy pocos elementos.

Los escenarios no deben limitarse a reescrituras de los ejemplos del corpus. Conviene reservar encargos no usados al ajustar las descripciones o los recursos, variar la forma verbal de pedir lo mismo y conservar contraejemplos donde una idea sofisticada sea peor. La capacidad de no activar una especialización también forma parte del comportamiento que interesa.

### 7.3 Evidencia a observar

Los evaluadores deberían juzgar las concepciones sin conocer qué arquitectura las produjo. Conviene presentar resultados con suficiente detalle comparable para evitar premiar longitud, retórica o un acabado visual superior financiado por más tiempo. No es necesario borrar rasgos creativos legítimos para igualar formatos.

Se necesitan comparaciones razonadas de originalidad sustancial, valor de la solución, coherencia, potencia experiencial, calidad de representación e interacción, sensibilidad artística y pertinencia de la complejidad. La rúbrica debe especificar qué significan esas propiedades en cada encargo. No conviene condensarlas en una puntuación numérica única que oculte intercambios legítimos.

El registro debe permitir examinar artefactos, cambios de decisión, fuentes consultadas, momentos de consulta, incertidumbres declaradas y propuestas rechazadas cuando sean relevantes. No se exige registrar razonamiento interno privado ni convertir cada paso en un informe. Una explicación del agente sobre qué fuente le ayudó es evidencia de atribución declarada; no prueba causal por sí sola.

También deben registrarse fallos graves: modificación silenciosa de una decisión confirmada, falsa evidencia, contradicciones entre partes y atribución indebida de aprobación. Una concepción más original no compensa automáticamente esos fallos. Su tratamiento debe fijarse antes de ver los resultados.

### 7.4 Comparación justa y límites

Mantener versión de modelo y corpus, herramientas, instrucciones externas y condiciones de acceso. Evitar que las ejecuciones conozcan resultados anteriores. Repetir suficientemente para distinguir una ocurrencia afortunada de un patrón; el número debe decidirse después de un piloto que estime variabilidad y coste, no por una cuota universal de VALIRIS.

Propongo dos lecturas complementarias: calidad con un presupuesto comparable y calidad/coste en uso natural. La primera ayuda a aislar mecanismos; la segunda revela si la mejora merece la complejidad. No deben mezclarse cuando una arquitectura consume mucho más contexto o tiempo. Registrar resultados nulos, desacuerdos entre evaluadores y casos donde el control es mejor.

La validación puede aprobar una configuración para cierto tipo de problema sin convertirla en superior para todos. Si una frontera resulta valiosa sólo en encargos complejos, su disponibilidad selectiva puede ser suficiente. Si no aporta valor ni claridad, debe poder simplificarse.

## 8. Cierre P08 y autorización actual: fuentes distintas

Los documentos canónicos [42](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/42-stage06-findings-resolution.md) y [43](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/43-stage06-owner-report-and-checkpoint.md), leídos íntegramente, conservan P08 abierta a aprobación y el dictamen independiente original favorable condicionado. Identifican la revisión posterior como actuación propia, no como nuevo dictamen independiente. H05 conserva una reserva de navegación al documento 37, cuyo contenido sí fue recuperado por otro acceso.

El encargo actual del propietario declara un dictamen final **FAVORABLE CON RESERVA OPERATIVA NO BLOQUEANTE** y ordena comenzar la concepción arquitectónica. Esa instrucción actual autoriza esta fase y supera la antigua prohibición de empezarla; no requiere pedir de nuevo permiso. Al mismo tiempo, no permite inventar un archivo de auditoría final no recuperado ni modificar retrospectivamente las palabras de 42 y 43.

Recomiendo registrar: «Arquitectura iniciada por mandato actual del propietario; dictamen final comunicado en dicho mandato; artefacto independiente final no localizado entre las fuentes examinadas». El cierre administrativo y la incorporación de ese eventual documento siguen diferenciados. No constituyen una tarea que deba mezclarse con la invención arquitectónica ni un motivo para rehacer P08.

## 9. Decisiones que pueden adoptarse ahora y cuestiones abiertas

**Decisiones arquitectónicas propuestas ahora:** el agente y la skill son conceptos diferentes; la coordinación puede realizarse dentro de una ejecución; el conocimiento profundo se consulta de forma selectiva; el contexto duradero es explícito; las decisiones confirmadas tienen estado reconocible; la colección necesita una modalidad viable sin concurrencia; el patrimonio conserva una edición canónica; y el valor creativo sigue siendo una hipótesis que se puede refutar.

**Decisiones posteriores:** empaquetado concreto, campos de metadatos auxiliares, herramienta de búsqueda, formato de persistencia, distribución de recursos compartidos, umbrales de delegación y adaptaciones por plataforma. Estas cuestiones no quedan sin resolver por falta de criterio: dependen de la superficie de uso y de los fallos que revele la validación. Deben decidirse antes de prometer funcionamiento en un entorno concreto.

**Riesgo central de viabilidad intelectual:** que toda la riqueza conservada esté técnicamente disponible y, aun así, nunca llegue a modificar una idea. La arquitectura debe abrir ese encuentro temprano sin convertirlo en obligación de consultar todo. Esta tensión no se resuelve con un índice, un motor de búsqueda ni más agentes; necesita un diseño intelectual defendible y una prueba posterior que pueda mostrar que nos equivocamos.

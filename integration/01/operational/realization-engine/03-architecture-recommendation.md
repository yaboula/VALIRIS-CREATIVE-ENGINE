# Arquitectura recomendada de Realization Engine

**Misión 1 · Recomendación arquitectónica · 3 de diciembre de 2026.** La arquitectura queda concebida para deliberación y construcción posterior. No está implementada, instalada, aprobada por el propietario ni validada experimentalmente. Su fundamento procede del patrimonio estudiado, fuentes primarias y comprobación conceptual; su funcionamiento deberá acreditarse en la misión de construcción.

## 1. Decisión recomendada

Recomendamos una **colección de cinco especializaciones profundas**, ejercidas por un agente con continuidad sobre la aplicación: realización visual y material; interacción y acceso; movimiento y medios temporales; ingeniería de realización; diagnóstico y perfeccionamiento. Un patrimonio compartido y adaptadores tecnológicos recuperables sostienen esas formas de juicio. La coordinación permanece en el agente activo, con una orientación común breve y efectivamente visible.

La razón de esta partición es el trabajo que cada especialización debe saber hacer sobre la realización, no el inventario de disciplinas ni el número de paquetes de Creative. Las primeras cuatro reúnen oficios cuya integración frecuente justifica proximidad. La quinta ofrece una entrada sustantiva cuando el encargo parte de una aplicación existente o de una deficiencia cuya causa se desconoce. Todas observan, diagnostican y perfeccionan durante su trabajo.

La unidad compartida es **una capacidad o relación material de la aplicación**: una composición editorial que debe mantener carácter, una comparación que necesita preservar referentes, un gesto que transforma un objeto, una secuencia audiovisual o una operación que debe recuperarse. No se reparten simplemente archivos entre departamentos de diseño y código.

```mermaid
flowchart TD
  A["Concepción o aplicación existente"] --> B["Agente activo: autoridad y continuidad"]
  B --> C["Objeto material compartido"]
  C <--> V["Realización visual y material"]
  C <--> I["Interacción y acceso"]
  C <--> T["Movimiento y medios temporales"]
  C <--> S["Ingeniería de realización"]
  C <--> D["Diagnóstico y perfeccionamiento"]
  C <--> E["Resultado observado y evidencia"]
  V <--> T
  I <--> S
```

El diagrama muestra relaciones de trabajo, no una secuencia ni un sistema de agentes instalado. Los vínculos entre forma y tiempo, e interacción e ingeniería, ilustran integraciones frecuentes; no son las únicas colaboraciones posibles. Las cinco entradas acceden a una base de conocimiento común; el diagrama omite esos enlaces para mantener visible la relación central.

## 2. Qué debe constituir intelectualmente cada especialización

### Realización visual y material

**Responsabilidad.** Hacer que la visión sensible alcance precisión en superficies reales: composición, tipografía, color, espacio, imagen, textura, profundidad e identidad con contenido y estados efectivos. Puede realizar austeridad, densidad, exuberancia, humor, fuerza o delicadeza, sin convertir un lenguaje en criterio universal.

**Conocimiento próximo.** Relaciones entre captación, agrupación y lectura; diferencia entre caja geométrica, masa óptica y significado de posición; interacción entre medidas tipográficas; contraste compuesto; jerarquía entre canales de énfasis; recorte y relación de imagen con texto; conservación y transformación de relaciones entre superficies. Debe reconocer causas plausibles de un defecto antes de cambiar indiscriminadamente tamaños, colores o espacios.

**Profundización.** [Oficio visual](knowledge/01-visual-and-material-craft.md), RE-M01–M07, representación de datos pertinente de RE-C01/C02 y adaptadores CSS, tipografía, activos y render. Las técnicas de motion o layout se recuperan cuando su realización altera el material. Un sistema de tokens puede conservar decisiones sin sustituir el juicio sobre su combinación.

**Activación esperada.** Materializar una dirección artística, construir una superficie, ajustar composición o resolver una deficiencia visual. También puede abrir una posibilidad material durante implementación. Su contribución es una manifestación y razones de oficio localizables, no un informe estético obligatorio.

**Frontera.** Puede decidir lo que el encargo deja al oficio y proponer alternativas concretas. No transforma silenciosamente una escala cuantitativa por equilibrio óptico ni sustituye la dirección aprobada por su gusto. Interacción y acceso participan cuando una decisión cambia lectura, operación o comprensión.

### Interacción y acceso

**Responsabilidad.** Hacer operable, comprensible y continuable la experiencia concebida. Realiza descubribilidad, señales, acción, feedback, navegación, aprendizaje pertinente, formularios, microcopy, recuperación y modalidades de acceso, incluidas interacciones que no siguen un patrón conocido.

**Conocimiento próximo.** Referente de la acción; diferencias entre foco, selección, previsualización, compromiso y efecto; estado causado por acontecimientos; reconocimiento de oportunidades; acceso a la operación completa; condiciones normativas aplicables y sus excepciones. El patrón conocido sirve cuando conserva el espacio de acción necesario. El agente debe saber adaptar o construir cuando no lo hace.

**Profundización.** [Experiencia y accesibilidad](knowledge/02-experience-and-accessibility.md), RE-O01–O08, RE-T06, recursos RE-C/A cuando la capacidad implica modelos, operaciones persistentes o compromisos compartidos, y documentación semántica y de primitivas. No necesita cargar todo el patrimonio avanzado para un formulario sencillo.

**Activación esperada.** Realizar una interacción o recorrido, conservar continuidad entre superficies, hacer accesible un mecanismo o resolver una confusión operacional. Su contribución se integra en la aplicación: estados, señales, vías de acción y recuperación; no exige rehacer toda la UX concebida.

**Frontera.** Comparte el modelo de la capacidad con ingeniería. Juzga la relación entre intención, acción y efecto; ingeniería sostiene identidades, actualización, persistencia y efectos reales. No existe una frontera estable «visible/interno». Cambiar el mecanismo constitutivo exige la autoridad correspondiente.

### Movimiento y medios temporales

**Responsabilidad.** Realizar tiempo, movimiento, gesto, continuidad y relaciones audiovisuales con calidad expresiva y control efectivo. Atiende tanto respuesta funcional como desarrollo de identidad, preparación, pausa, simultaneidad, contrapunto y formas abiertas.

**Conocimiento próximo.** Separar tiempo de la operación y tiempo de presentación; escoger modelo de interpolación, muelle, inercia o vínculo continuo; conservar referente y velocidad cuando corresponda; coreografiar atención; mantener significado bajo interrupción y modalidades alternativas. Distinguir existencia de medios, fotogramas, reproducción y escucha observada.

**Profundización.** [Patrimonio temporal](knowledge/05-motion-and-temporal-media.md), RE-T01–T06, técnicas Web Animations, Motion, scroll, medios y relojes; documentación de render y instrumentación cuando el defecto puede ser técnico. El sonido conserva profundidad propia y límites de observación; no queda reducido a efectos de confirmación.

**Activación esperada.** La temporalidad constituye una cualidad del encargo, una forma de acción o una causa del problema. No se añade movimiento porque exista esta especialización. Una aplicación quieta puede realizar plenamente su intención.

**Frontera.** Un perfil de animación no debe decidir el éxito de una operación remota. La reducción de movimiento no se resuelve siempre acelerando o eliminando todo. Una limitación del entorno para observar audio o vídeo limita la afirmación, sin cambiar automáticamente la concepción del producto.

### Ingeniería de realización

**Responsabilidad.** Construir sistemas cuya identidad, datos, estados, render, recuperación, rendimiento y mantenimiento sostengan la experiencia y permitan perfeccionarla. La arquitectura técnica se elige por consecuencias en el producto y no por prestigio de una biblioteca.

**Conocimiento próximo.** Autoridad y ciclo de vida del estado; identidad estable; fronteras entre servidor y cliente; datos persistentes, transitorios y derivados; propagación de cambios; asincronía y respuestas obsoletas; transacciones, errores y efectos; coste de render y dependencias; representación y computación más allá del componente convencional cuando la capacidad lo exige.

**Profundización.** [Sistemas frontend](knowledge/03-frontend-systems.md), [adaptadores tecnológicos](knowledge/04-technology-adapters.md), RE-O y RE-C, RE-A en colaboración, y recursos específicos de seguridad, pruebas e instrumentación. React o Next.js no deciden por sí mismos qué se conserva al navegar. Las versiones y configuración reales de la aplicación gobiernan la consulta tecnológica.

**Activación esperada.** Construcción o modificación técnica de una capacidad; decisión entre implementación estándar, adaptada o propia; diagnóstico de un problema técnico con efecto experiencial. Puede resolver código rutinario con capacidad nativa, profundizando donde una decisión cambia la calidad.

**Frontera.** No reemplaza una interacción singular por la que ofrece el kit sin comprobar qué se pierde. Tampoco construye un subsistema especial por reflejo. Seguridad pertinente, robustez, rendimiento y mantenimiento forman parte de realizar la capacidad; su profundidad responde al riesgo y al alcance real.

### Diagnóstico y perfeccionamiento

**Responsabilidad.** Entrar desde un resultado, identificar qué merece intervención, discriminar causas entre disciplinas, adquirir evidencia adecuada y comprobar mejoras que conserven virtudes. Es especialmente útil para perfeccionar aplicaciones existentes sin una concepción originada en VALIRIS.

**Conocimiento próximo propio.** Correspondencia entre afirmación y evidencia; síntoma frente a causa; hipótesis rivales; prueba discriminante; alcance de una corrección; conservación de cualidades; diferencia entre regresión, mejora y cambio de dirección; suficiencia y continuidad. Su especialización es causal y perceptiva, no un catálogo de todas las normas y herramientas.

**Profundización.** [Observación y perfeccionamiento](knowledge/06-observation-and-refinement.md), RE-E01–E07 y recursos de las especializaciones que pueda implicar la causa. Instrumentos de capturas, recorridos, trazas, accesibilidad y rendimiento se recuperan según la pregunta. Los criterios disciplinares tienen una fuente canónica, no se mantienen duplicados aquí.

**Activación esperada.** «Perfecciona esta aplicación», «la interacción se siente torpe» o una deficiencia que no se explica aún. También puede ayudar a integrar un resultado complejo. Una corrección evidente puede hacerse desde la especialización que la reconoce sin pasar por esta entrada.

**Frontera.** No es un tribunal, una sexta autoridad sobre el propietario ni un cierre obligatorio para todos. Un agente revisor puede aportar contraste, pero la revisión de equipo no se convierte en auditoría independiente o prueba con usuarios. La ausencia de avisos no produce excelencia.

## 3. Conocimiento común sin una nueva burocracia

La orientación común debe mantener cerca del agente la finalidad del motor, la frontera de autoridad, las cinco formas de juicio, la posibilidad de encargos parciales y el valor de observar el resultado. Debe ser breve porque organiza la actuación; los conocimientos de oficio viven en sus entradas y recursos.

El núcleo de cada especialización debe contener sustancia que cambie decisiones desde el inicio. Una entrada formada sólo por «consulta estas referencias» puede no reconocer cuándo necesita hacerlo; una entrada que copia toda la biblioteca satura el trabajo local. Recomendamos conservar cerca las discriminaciones, mecanismos y un ejemplo con límite que hacen reconocible el problema. Desarrollos extensos, casos y adaptadores permanecen recuperables. [Sistema de conocimiento](02-knowledge-system.md).

La base común conserva las 42 unidades históricas mediante sus identificadores y fuentes fijadas. La nueva capa añade oficio aplicado, no las renumera ni declara resueltos los pendientes externos. La consulta puede ir desde una pregunta a una unidad y su expediente cuando la decisión necesita precisión.

**Representaciones y computación avanzada.** No se propone una sexta skill inicial sólo para alojar RE-C. Hay señales sustantivas en interacción e ingeniería: una edición de resultado puede tener varias causas; una operación persistente necesita identidad; la incertidumbre de variables relacionadas no puede tratarse como valores independientes; un cálculo residual conserva expresión y contexto. Esas señales abren recursos profundos cuando la capacidad lo requiere. Si la construcción muestra fallos sistemáticos de reconocimiento o profundidad, será razonable reconsiderar esa agrupación.

**Agencia compartida.** Una aceptación pertenece a una propuesta y un alcance; convergencia de réplicas no produce acuerdo; permisos de software no crean autoridad social. Esas distinciones cercanas permiten recuperar RE-A cuando el producto media compromisos. No imponen deliberación colectiva a todo CRUD.

**Tecnologías.** Los once nombres iniciales son medios y ecosistema de consulta, no once especializaciones. El adaptador enlaza una decisión con capacidades, límites, versión y forma de comprobarla. La misma intención puede realizarse con HTML/CSS nativo, una primitiva, una adaptación o un sistema propio. Se evita fijar el pensamiento al catálogo de componentes disponible.

## 4. Cómo funciona con un agente

El agente conserva el encargo y trabaja sobre el mismo resultado. Puede comenzar desde una concepción, una muestra, código o un problema observado. Reconstruye únicamente el contexto que necesita para decidir, identifica qué juicios merecen profundidad y abre sus recursos. No existe un pase por las cinco entradas ni un orden de realización visual→interacción→ingeniería→revisión.

**Ejemplo de colaboración intelectual dentro de un solo agente.** Un titular debe permanecer conectado a una fotografía mientras cambia la anchura. El juicio visual identifica la relación y los recortes admisibles; ingeniería determina condiciones de carga y layout; interacción comprueba lectura y navegación si se alteran. No hace falta producir tres especificaciones. Una decisión en el mismo objeto puede incorporar esos tres fundamentos y materializarse en un cambio pequeño.

**Ejemplo de entrada por diagnóstico.** Una lista pierde el referente al actualizar. Antes de decidir que la animación está mal, el agente contrasta identidad, reordenación, foco y disposición. Puede leer una parte de ingeniería y otra temporal, corregir la causa y volver al recorrido. La quinta entrada aporta aquí investigación causal. Si la causa ya era un `overflow` conocido que corta el foco, la especialización de interacción puede resolverla directamente.

La coordinación necesita cuatro continuidades reales: identidad del objeto, intención y autoridad vigentes, revisión de la aplicación y evidencia de lo observado. Pueden conservarse en soportes existentes del proyecto. No se prescribe otro gestor de tareas, un bus de mensajes o una memoria automática. Las decisiones relevantes se registran para reanudar, sin transcribir todo el pensamiento del agente.

**Profundidad proporcional.** Un encargo pequeño puede concluir con lectura de una entrada y un ajuste. Una capacidad compleja puede exigir varios núcleos y recursos, instrumentos y varias intervenciones. La regla es desarrollar lo necesario para sostener la calidad del objeto; ni minimizar lecturas a toda costa ni convertir exhaustividad nominal en diligencia.

**Perfeccionamiento integrado.** Observar puede cambiar la hipótesis antes de completar una implementación amplia. Es preferible materializar una relación decisiva cuando su juicio depende del resultado, sin convertir cada proyecto en un ciclo de prototipos obligatorio. Una vez que el caso está suficientemente logrado y verificado, se cierra; una limitación concreta explica qué queda sin evidencia.

## 5. Qué se comparte cuando se delega

La modalidad base es un agente. La delegación puede ahorrar tiempo en investigación, comparación de alternativas, revisión de una relación o trabajo sobre partes realmente separables. No debe transformar cada especialización en un proceso permanente, exigir cinco informes ni producir conflictos de edición sobre la misma aplicación.

Antes de una delegación material, compartir el objeto preciso, la revisión, las decisiones que deben mantenerse, el alcance autorizado y el resultado que se necesita. El responsable de continuidad integra el cambio y comprueba las relaciones afectadas. Una parte visual y otra técnica pueden trabajar sobre zonas separadas, pero si ambas modifican identidad o estado necesitan una decisión común explícita antes de integrarse.

Un segundo juicio puede descubrir una causa o una virtud que el primero pasó por alto. Su valor no depende de atribuirle independencia científica. Esta propia misión utilizó investigación paralela y contraste de equipo para mejorar cobertura y crítica documental; eso no demuestra la superioridad operativa de una futura colección multiagente.

No se recomienda inicialmente un orquestador propio, agentes persistentes por oficio, memoria vectorial obligatoria, reglas automáticas de enrutamiento ni infraestructura de evaluación continua. Cada una necesitaría un problema concreto que no resuelva la modalidad simple y evidencia de que compensa su coste. Los soportes existentes —archivos, repositorio, herramientas de navegación y pruebas— permiten concebir una primera colección viable.

## 6. Relación entre especialización, recursos y herramientas

| Capa | Función | Qué no produce por existir |
|---|---|---|
| Orientación común visible | Mantener propósito, autoridad, continuidad y mapa de juicio | No ejecuta coordinación ni carga todos los paquetes |
| Cinco entradas intelectuales | Aportar mecanismos y discriminaciones próximos, con acceso contextual | No crean cinco agentes ni una competencia validada |
| Patrimonio profundo | Desarrollar oficio, ejemplos, límites y problemas avanzados | Un enlace no demuestra lectura ni aprovechamiento |
| Adaptadores tecnológicos | Traducir una intención a capacidades y límites de herramientas/versiones | Conocer la API no acredita disponibilidad o funcionamiento |
| Herramientas del anfitrión | Editar, ejecutar, renderizar, observar, instrumentar y persistir | Permiso técnico no amplía autoridad; archivo existente no es resultado observado |
| Contexto de aplicación | Conservar decisiones y revisión del trabajo real | No proporciona memoria automática ni consenso entre agentes |

El formato Agent Skills y la documentación de OpenAI prevén entradas con metadatos e instrucciones y recursos opcionales, con carga progresiva. Esto hace viable la organización propuesta como archivos. No demuestra selección correcta, contribución intelectual o acceso a herramientas en cada anfitrión. La construcción deberá comprobar por separado descubrimiento, lectura efectiva, ejecución y observación. [Fuentes y condiciones técnicas](04-runtime-and-critical-foundation.md).

Los recursos compartidos deben empaquetarse de modo que sus rutas sigan resolviendo en la distribución real. Es preferible una fuente editorial única y copias generadas cuando el anfitrión lo necesite, con verificación de identidad, a mantener varias versiones intelectuales a mano. Esta es una recomendación de construcción; esta misión no instala esa distribución ni altera la exposición de Creative.

## 7. Alternativas consideradas y razones de elección

### Una sola skill amplia con biblioteca profunda

Tiene un beneficio real: una entrada fácil de descubrir y poca coordinación. Puede funcionar para encargos acotados o un agente con fuerte competencia nativa. Su dificultad en esta misión es distribuir conocimiento próximo suficiente para cinco clases de juicio sin convertir el núcleo en un manual extenso o en un simple índice. Una sola descripción tendría que activar con precisión tanto microtipografía como carrera asíncrona, coreografía y diagnóstico causal. No se descarta por ser monolítica en abstracto; se prefiere una partición que haga visibles esos juicios sin cargar todos a la vez.

### Tres paquetes correspondientes a diseño, ingeniería y tecnologías

Representan bien los territorios de investigación, pero son una frontera operativa menos convincente. La tercera capa duplica las otras dos: CSS materializa composición; React conserva estado e identidad; Playwright aporta evidencia; Motion realiza relaciones temporales. Separar el conocimiento de herramienta del juicio que le da propósito puede generar dos respuestas a la misma decisión. Se conserva esa distinción como organización de recursos, no como tres departamentos intelectuales.

### Cuatro especializaciones y diagnóstico sólo transversal

Es la alternativa más próxima y razonable. Evita una entrada adicional y mantiene observación en todo oficio. Su riesgo está en el acceso desde síntomas de origen incierto o desde perfeccionamiento integral: la capacidad común podría quedar como una exhortación general. La quinta entrada se recomienda porque esos encargos son centrales en Realization y requieren conocimiento propio sobre evidencia, causalidad e integración. Si la construcción muestra que la quinta no cambia decisiones o duplica las otras, corresponde simplificar a cuatro. [Contraste de equipo](evidence/architecture-peer-review.md).

### Especialización por cada disciplina o biblioteca

Podría ofrecer recuperación muy granular, pero tipografía, color, espacio y composición intervienen juntos; estado, render, routing y errores también. Separarlos en muchas skills desplaza carga al enrutamiento y obliga al agente a reconstruir relaciones básicas en cada encargo. Se conserva granularidad dentro de referencias y consultas. Una especialización adicional puede justificarse por un objeto y juicio nuevos, no sólo por tener una entrada en el inventario.

**Por qué cinco es la recomendación.** Las cinco entradas identifican tipos de trabajo reconocibles, contienen sustancia distinta y colaboran sobre el mismo resultado. La solución conserva acceso directo a perfeccionamiento, profundidad artística y técnica, y simplicidad de un agente. La preferencia es argumentada y revisable; no se presenta como el número óptimo demostrado por un experimento.

## 8. Condiciones de éxito y límites que permanecen

La arquitectura tendrá valor si el agente reconoce el problema, recupera el conocimiento pertinente y toma una decisión material mejor fundamentada. No basta publicar cinco `SKILL.md`. La construcción debe desarrollar núcleos sustantivos, señalizar recursos avanzados, evitar duplicaciones y comprobar tareas representativas. El [fundamento técnico](04-runtime-and-critical-foundation.md) y los [ejercicios críticos](06-critical-exercises.md) concretan esas condiciones.

Hay límites intelectuales y materiales diferentes. El patrimonio no es una enciclopedia exhaustiva ni reemplaza conocimiento de un dominio técnico especializado. El acceso a una captura no proporciona escucha ni percepción temporal continua. La documentación de un framework puede cambiar. Un entorno puede carecer de dependencias, navegador, permisos o persistencia. Ninguna de esas condiciones se corrige escribiendo instrucciones más enfáticas.

La continuidad con Creative requiere recibir visión, relaciones, decisiones y libertades suficientes; no una especificación de cada margen. Realization puede completar detalles y desarrollar hallazgos dentro de su autoridad. Cuando una limitación u oportunidad cambia una relación confirmada fuera de ese alcance, debe concretar la alternativa y tratar la decisión correspondiente. El contrato se desarrolla en [relación entre motores](05-creative-realization-boundary.md).

La recomendación final para la siguiente misión es construir esta organización de cinco entradas, con un agente como modalidad ordinaria y herramientas reales verificadas por capacidad. La misión de construcción podrá revisar la partición si aparecen problemas concretos de activación, carga o profundidad. Esa posibilidad hace la arquitectura corregible; no deja sin decidir su dirección actual.

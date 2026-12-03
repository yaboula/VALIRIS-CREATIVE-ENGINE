# Realización de experiencia, interacción y accesibilidad

## Alcance y fundamento

Este capítulo convierte las concepciones de actividad, interacción e interfaz en obligaciones de realización: qué debe poder reconocer y hacer una persona, qué referencia conserva cada acción, cómo se comprende una respuesta y qué ocurre al continuar, equivocarse o volver. Desarrolla conocimiento aplicado, con especial atención a interfaces que no pueden resolverse copiando un patrón convencional.

Parte de [RE-O01–O08](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/03-operations-state-and-continuity.md), de RE-M02/M06 y de las distinciones de evidencia RE-E. Sus principios permanecen en el patrimonio canónico. La aportación nueva es precisar decisiones, técnicas de diagnóstico, condiciones de accesibilidad y conexiones entre experiencia e implementación. Los ejemplos son propios e hipotéticos. No se han ejecutado interacciones, realizado pruebas con usuarios ni certificado conformidad durante esta investigación documental.

Las fuentes primarias se consultaron el **3 de diciembre de 2026**. Las recomendaciones de este capítulo se distinguen de los requisitos citados; el inventario de fuentes y cobertura está en [design-sources.json](../evidence/design-sources.json). Los aspectos visuales de texto, contraste y reflujo se desarrollan en [Oficio visual y material](01-visual-and-material-craft.md).

## 1. Realizar la capacidad concebida sin exigir una especificación exhaustiva

Creative Engine puede entregar una relación suficientemente clara sin fijar cada control, transición, frase y estructura técnica. Realization necesita reconstruir el objeto de trabajo y sus compromisos a partir de lo que efectivamente exista: concepción, muestras, decisiones, aplicación actual o conversación autorizada. No debe exigir siete documentos formales para poder trabajar, ni deducir libertad para cambiar el propósito de una ausencia de detalle.

**Aplicación propuesta.** Para la parte que se va a realizar, identificar qué intenta hacer la persona, sobre qué objeto, qué transformación busca, qué condiciones la limitan y cómo reconocerá que ocurrió. Añadir qué debe poder conservar o recuperar cuando eso sea pertinente. Esta estructura organiza pensamiento y código sin imponer una plantilla al usuario. En un botón sencillo puede quedar resuelta en una frase; en un editor colaborativo puede requerir un mapa explícito de operaciones.

La autonomía legítima incluye elegir cómo presentar una ayuda, cómo mantener visible un referente, cómo resolver una colisión, qué implementación sostiene la interacción y qué valores de realización preservan una dirección. Cambiar qué objetos existen, qué compromisos genera una acción o qué participantes tienen autoridad puede alterar la concepción. Si el encargo ya concede esa libertad, se ejerce. Si no, el agente debe preparar una alternativa concreta, con beneficios y pérdidas, antes de pedir la decisión que corresponda.

**Ejemplo.** Una concepción permite agrupar fotografías por semejanza para construir un relato. Realization puede resolver selección, previsualización, foco y feedback. Reemplazar la agrupación deliberada por una clasificación automática obligatoria cambia quién construye el relato. Añadir una sugerencia reversible puede ser otra posibilidad, pero su pertinencia y autoridad dependen de la concepción; la disponibilidad de un algoritmo no decide la experiencia.

**Contraejemplo.** Una herramienta ya existente tiene una tecla inaccesible por colisión de eventos. Corregir el manejo de teclado para realizar la operación prevista no exige reabrir el concepto del producto. Tampoco una revisión de espaciado debe terminar inventando un onboarding, un historial y una nueva navegación para justificar la intervención.

La frontera se entiende por consecuencias, no por el nombre del archivo modificado. Una línea de código puede cambiar la autoridad de una acción; una gran reorganización técnica puede conservar exactamente su significado. Esta distinción debe formar parte de la coordinación común y no quedar encerrada en una especialización de UX.

## 2. Hacer descubrible una interacción no convencional

Shneiderman formuló la manipulación directa alrededor de objetos visibles, acciones incrementales y reversibles y efectos perceptibles. El artículo original también discute límites de las representaciones gráficas; no establece que toda actividad deba resolverse arrastrando objetos. Se revisaron sus pasajes de definición y problemas, sin trasladar sus resultados históricos a una aplicación actual. [DC26]

El conocimiento aplicado necesario consiste en distinguir cinco posibles pérdidas: la persona no detecta que puede actuar; detecta una acción pero no comprende su efecto; conoce el efecto pero no puede ejecutarla; ejecuta pero no reconoce el resultado; reconoce el resultado pero pierde cómo continuar. Una animación de ayuda podría resolver la primera y no las otras. Un texto largo puede describir todo y seguir sin dar una forma operable de actuar.

**Procedimiento de diagnóstico propuesto.** Seguir un intento concreto, desde su estado inicial, con una modalidad de entrada definida. Registrar en qué punto se rompe la relación entre intención y consecuencia. Examinar entonces el canal adecuado: indicio, relación espacial, nombre, respuesta, semántica, alcance o control. La intervención más pertinente puede ser pequeña: una etiqueta contextual, una previsualización, una zona de acción más clara o una cancelación fiable.

**Ejemplo.** Un atlas creativo permite conectar dos fragmentos sonoros trazando un vínculo. La concepción no necesita convertirse en una lista convencional. La realización puede hacer reconocibles los puntos conectables, mostrar la relación en preparación, distinguir vínculo provisional y confirmado y ofrecer selección de origen y destino mediante dos activaciones. El teclado puede recorrer referencias y ejecutar la misma operación; la salida debe identificar qué conexión se creó. Si la interfaz solo dibuja una línea, pero no conserva las identidades conectadas, el fallo ya es de mecanismo.

**Descubrimiento y aprendizaje.** Una interacción puede tener una entrada accesible y una profundidad aprendida. Conviene permitir un primer éxito con pocas dependencias, revelar recursos cuando son pertinentes y mantener recuperación durante la exploración. No existe obligación de explicar toda la herramienta al inicio. Tampoco debe ocultarse permanentemente una acción importante detrás de un gesto cuya existencia solo conoce su autor.

**Contraejemplo.** En un instrumento de dibujo, exigir seleccionar el objeto, confirmar el modo y aprobar cada trazo puede destruir la relación inmediata que constituye su valor. El oficio debe diferenciar los momentos en que el contacto produce la obra de los momentos en que prepara una acción posterior. La protección no se resuelve imponiendo la misma fricción a todas las operaciones.

Una inferencia del agente acerca de descubribilidad debe mantenerse como tal. Que el realizador pueda operar una interfaz que acaba de construir no prueba que una persona nueva la comprenda. Cuando la afirmación importante sea comprensión, aprendizaje o recepción, se necesita evidencia pertinente de personas, además del examen técnico.

## 3. Arquitectura de información y orientación durante la actividad

La arquitectura de experiencia recibida puede organizar ámbitos y relaciones; su materialización debe hacer localizables objetos, acciones y contexto. La jerarquía del menú no es necesariamente la jerarquía de componentes ni la del sistema de archivos. Una colección, una pieza y una anotación pueden necesitar presencia distinta en una búsqueda y en un editor sin perder identidad.

La guía cognitiva COGA del W3C aporta recomendaciones sobre propósito, orientación, relaciones entre controles y contenido y familiaridad. Es una *Working Group Note* de 2021, orientación complementaria que excede los requisitos de WCAG; sus layouts habituales no constituyen una prohibición normativa de interfaces nuevas. Se conserva la necesidad que intenta atender, y se juzga cómo atenderla en la concepción particular. [DC24]

**Aplicación propuesta.** En cada cambio de ámbito significativo, verificar si sigue siendo comprensible qué objeto se trabaja, cuál es el alcance de las acciones y cómo regresar o continuar. Una barra de navegación global puede indicar lugar y no aclarar que el inspector está editando una selección antigua. Un breadcrumb puede reconstruir categorías y no el recorrido de una actividad. Hay que elegir el apoyo que explique la relación real.

**Ejemplo.** En una tienda, una misma pieza aparece en búsqueda, ficha y pedido. La ficha puede permitir cambiar variante, y el pedido debe conservar la variante realmente elegida. El título idéntico no demuestra continuidad si al volver se ha perdido tamaño, acabado o disponibilidad. La solución de experiencia debe coordinar identidad, contexto visible e implementación de estado; no basta con que las rutas naveguen.

Para un taller audiovisual, el problema puede ser otro: al abrir un inspector lateral, ¿la selección sigue siendo destino de los comandos? ¿Cambiar foco cambia también reproducción? ¿Cerrar el inspector revierte una edición o solo cambia la presentación? Las respuestas deben coincidir entre comportamiento, nombres y señales. Si cerrar no cancela, la interfaz no debe insinuar lo contrario.

**Desglose y búsqueda.** Una taxonomía puede funcionar para especialistas y resultar opaca a recién llegados. Añadir buscador no repara automáticamente nombres y asociaciones. Conviene examinar consultas y recorridos representativos, distinguir falta de etiqueta de falta de contenido y permitir más de una vía cuando el uso lo justifique. El aprendizaje del producto puede ser valioso; la arbitrariedad de categorías no lo es por definición.

**Contraejemplo.** Convertir toda interfaz en una navegación por carpetas para hacer visible su estructura puede cambiar una concepción basada en relaciones espaciales o actividad situada. Puede ser suficiente una referencia del objeto activo, un retorno al contexto y una vista alternativa de consulta. Si la nueva vía genera otros estados o permisos, debe compartir la misma realidad operacional, en vez de construir una experiencia paralela que se desincronice.

## 4. Estados y feedback que correspondan a hechos

RE-O01 establece que estados de apariencia semejante pueden tener causas diferentes. La ampliación práctica consiste en relacionar cada manifestación importante con una condición verificable y una posibilidad real de acción. Los nombres de componentes —empty, loading, success— no prueban esa correspondencia.

| Situación | Qué puede comunicarse | Error frecuente de realización |
|---|---|---|
| Todavía no hay objetos creados. | Ausencia inicial y, si existe, la forma pertinente de empezar. | Mostrar un mensaje de fallo de búsqueda. |
| Un filtro válido no encuentra coincidencias. | Resultado del filtro y acceso a sus condiciones. | Afirmar que la colección está vacía. |
| La consulta está incompleta. | Progreso o resultado parcial conocido. | Presentar cero como resultado definitivo. |
| Hay contenido previo mientras se actualiza. | Referencia disponible y condición de actualización. | Confundir contenido visible con confirmación reciente. |
| La intención fue recibida, falta confirmación remota. | Recepción o preparación, dentro de lo que se conoce. | Mostrar publicación completada. |
| Falló una operación con datos conservados. | Fallo, alcance y recuperación realmente disponible. | Obligar a reintroducir trabajo o prometer una recuperación inexistente. |
| No hay autoridad o acceso suficiente. | Lo que legítimamente puede explicarse y la vía disponible. | Inventar que el objeto no existe o invitar a duplicarlo sin fundamento. |

Esta tabla no obliga a incluir todos esos estados en todo producto. Sirve para detectar confusiones cuando esas condiciones existen. Las formas de presentación pueden variar con el mundo artístico; la relación entre afirmación y hecho debe conservarse.

El feedback debe ofrecer información proporcional al acontecimiento. Un cambio local inmediato puede ser evidente en el propio objeto. Un efecto remoto necesita una condición de confirmación. Un proceso largo puede requerir progreso y posibilidad de continuar; un proceso incierto no debe dibujar un porcentaje ficticio. Una animación que reconoce la entrada no demuestra que la operación concluyó.

WCAG 4.1.3 pide que los mensajes de estado comprendidos en su alcance puedan determinarse programáticamente para presentarse mediante tecnología asistida sin recibir foco. La explicación distingue mensajes de resultado, espera o error de otros cambios de contenido y advierte contra interfaces excesivamente locuaces. No se deduce que toda actualización de DOM necesite una alerta. [DC23]

**Ejemplo.** Al añadir una nota a un montaje, la interfaz puede mostrarla inmediatamente y señalar que la sincronización sigue pendiente. Si aparece un conflicto, debe conservar la nota y explicar el alcance de las opciones concebidas. Una notificación que desaparece sola no puede ser el único lugar donde quede comprensible una decisión todavía pendiente. En cambio, anunciar cada movimiento de un control continuo puede interrumpir la actividad y saturar la lectura asistida.

**Diagnóstico diferencial.** Si el usuario repite una acción, podría no haber recibido feedback, no comprenderlo, haber perdido el objeto afectado o estar ante una latencia real. Deshabilitar el botón evita un segundo evento y puede ocultar la causa. Hay que examinar eventos, estado visible y continuidad. El remedio técnico y el experiencial pueden ser el mismo cambio visto desde responsabilidades distintas.

## 5. Escritura operativa y microcopy

El texto que acompaña una acción pertenece a su mecanismo. Debe conservar verbo, objeto, alcance, estado y posibilidad de recuperación cuando importen. Su voz puede ser sobria, cálida, juguetona o solemne; la precisión no exige una voz corporativa neutra.

GOV.UK recomienda mensajes específicos que expliquen el problema y la reparación y que mantengan correspondencia con las etiquetas. Su guía contiene elecciones de tono propias de servicios públicos. Se conserva la precisión operacional; no se adopta una prohibición universal de humor ni una fórmula verbal obligatoria para toda aplicación creativa. [DC21]

**Aplicación propuesta.** Escribir a partir del efecto real. «Guardar copia» y «Publicar cambios» requieren resultados distintos. «Reintentar» solo es correcto si repetir la operación es seguro y útil en ese estado. «Continuar sin guardar» debe corresponder al alcance de lo que se pierde. Cuando el sistema desconoce la causa de un fallo, una frase segura es más exacta que una explicación tranquilizadora inventada.

**Ejemplos propios.** Para un archivo de fotografías, «No pudimos subir esta imagen. La selección sigue aquí» solo debe aparecer si la selección efectivamente se conserva. «La imagen pesa más de 20 MB» requiere que ese sea el límite real; no se inventa una cifra por parecer informativa. «Esta pieza acaba de venderse» necesita evidencia de ese acontecimiento; una falta de disponibilidad podría tener otra causa.

El nombre visible y el nombre accesible deben sostener la misma intención. Añadir una etiqueta técnica invisible que contradiga el texto puede dificultar control por voz y comprensión. Las instrucciones deben permanecer disponibles cuando se necesitan; un placeholder que desaparece al escribir no reemplaza automáticamente una etiqueta ni una condición relevante.

**Tono situado.** Una voz juguetona puede acompañar un descubrimiento o una acción liviana. Si una operación amenaza trabajo, el texto debe ayudar a comprender y decidir. Eso no exige abandonar toda identidad, pero sí evitar que una broma o metáfora oculte la consecuencia. Una experiencia poética puede mantener ambigüedad interpretativa en la obra y claridad sobre si una carta se envió o se guardó.

**Perfeccionamiento.** Revisar copy en contexto, junto a objeto, estado y control. Una frase breve aislada puede parecer elegante y resultar ambigua dentro de una secuencia. Si hacen falta párrafos para explicar un botón, preguntar si la complejidad pertenece a la operación o a su realización. A veces el texto debe ser extenso; otras, la interfaz está trasladando al usuario un problema que podría resolver materialmente.

## 6. Formularios, prevención y recuperación de errores

Una buena validación empieza por saber qué información hace falta y qué formatos son realmente utilizables. No debe rechazar nombres o direcciones porque una simplificación de código resulte cómoda. Tampoco debe normalizar de manera silenciosa datos cuyo cambio altera significado. El criterio se deriva de la operación y de las restricciones técnicas verdaderas.

GOV.UK propone preservar respuestas, relacionar resumen e incidencias locales y evitar validaciones prematuras que interrumpan la escritura. También distingue validación de datos de elegibilidad o permisos. Es un patrón de servicios; su recomendación de desactivar la validación HTML nativa no se importa automáticamente a cualquier stack. La realización debe elegir y comprobar el comportamiento completo que use. [DC22]

**Aplicación propuesta.** Separar error de entrada, condición de negocio, fallo de red y conflicto de versión. Un campo vacío requerido puede corregirse en ese campo; una plaza agotada después del envío exige otra explicación; una respuesta incierta de red puede requerir comprobar si la operación ocurrió antes de repetirla. Presentar los cuatro casos como «datos no válidos» impide una recuperación razonada.

El momento de comunicar importa. Un dato claramente imposible puede admitir feedback temprano, pero un valor incompleto mientras se escribe no es necesariamente un error. En un editor de código o un instrumento creativo, una expresión incompleta puede ser un estado de trabajo legítimo. La aplicación debe distinguir el momento de exploración del compromiso que requiere una condición completa.

**Ejemplo.** Una reserva admite varias personas. Un error en un correo no debe borrar el resto del formulario. Si la disponibilidad cambia, el sistema necesita indicar qué elección sigue conservada y qué requiere revisión. Reducir el formulario a un mensaje genérico puede evitar mostrar una combinación inválida, pero también hacer perder trabajo. La solución exige coordinar estados, datos, foco y texto.

**Autenticación.** WCAG 3.3.8 aborda pruebas cognitivas en autenticación y sus alternativas o mecanismos de ayuda. Permitir gestores y pegado puede evitar exigir memoria o transcripción. Un código dividido en casillas que impide pegarlo completo puede introducir una barrera aunque visualmente parezca cuidado. La comprobación debe abarcar los pasos pertinentes, no solo el primer formulario. [DC25]

La prevención de errores debe ser proporcional a consecuencia y recuperabilidad. Confirmar cada acción reversible puede volver pesada una herramienta. Ejecutar una acción externa con una etiqueta ambigua puede comprometer algo que el usuario no pretendía. No se establece una regla de «siempre confirmar» o «nunca confirmar»: se conserva la semántica del compromiso, su autoridad y la recuperación real.

## 7. Foco, selección y compromiso: tres relaciones que deben coordinarse

El foco indica dónde llegará la siguiente entrada de teclado; la selección indica un conjunto o valor; la activación puede producir un efecto distinto. Deben coincidir cuando la operación lo pida y permanecer diferenciados cuando sus consecuencias diverjan. La separación conceptual de RE-O02 necesita una implementación verificable, no solo tres nombres en el modelo.

APG describe convenciones para movimiento entre componentes e interior de widgets, y distingue foco y selección. La elección de selección automática depende del patrón y de sus consecuencias. Un widget personalizado necesita implementar el teclado prometido por su semántica; asignar un rol ARIA no añade ese comportamiento. [DC16], [DC17]

**Aplicación propuesta.** Definir el destino de foco al entrar, actuar, abrir una región, cerrarla y retirar el objeto actual. Verificarlo mediante recorrido real. Un menú que se cierra visualmente puede dejar el foco en un elemento oculto. Una lista que vuelve a renderizarse puede enviarlo al comienzo y romper continuidad. Un panel que toma foco sin necesidad puede interrumpir una operación que solo necesitaba feedback.

**Ejemplo.** Una biblioteca de muestras permite recorrer sonidos mientras una pista continúa seleccionada. Cambiar el foco entre muestras no debe sustituir la pista de destino. Escuchar una muestra puede ser provisional y producir un efecto audible; insertarla es otro compromiso. Después de insertar, el nuevo fragmento puede convertirse en objeto activo si así se concibe. La interfaz debe sostener esas relaciones en señales, teclado y datos.

**Contraste.** Un instrumento que emite una nota al contacto no necesita una activación posterior para «confirmar» la nota. Introducirla por aplicar indiscriminadamente una separación entre foco y compromiso modificaría el instrumento. La obligación es corresponder al mecanismo, no multiplicar fases.

WCAG 2.4.11, nivel AA, exige que un componente al recibir foco no quede completamente oculto por contenido creado por el autor, con sus notas de alcance. No es el mismo criterio que visibilidad del indicador; tampoco equivale a la exigencia AAA de ausencia total de ocultación. Cabeceras adheridas, paneles y capas translúcidas requieren comprobación concreta. [DC20]

El perfeccionamiento de foco une oficio visual y comportamiento. Un indicador técnicamente presente puede confundirse con selección, perder contraste o quedar fuera del área visible. Corregir solo su color no resuelve una transición hacia un objeto inexistente. La prueba adecuada conserva estado inicial, acción y objeto final, además de imagen.

## 8. Accesibilidad para interacciones creativas

La accesibilidad necesita actuar desde las decisiones de realización. Puede requerir otra forma de alcanzar una misma capacidad, no una copia empobrecida de la interfaz. Si una alternativa altera precisión, alcance, continuidad o expresión de manera significativa, esa diferencia debe reconocerse y desarrollarse.

### Tamaño de acción y geometría

WCAG 2.5.8 establece un objetivo AA de al menos 24 × 24 píxeles CSS para puntero, con excepciones de separación, alternativa equivalente, contexto en línea, control del agente de usuario y presentación esencial. La explicación distingue este mínimo del umbral de 44 × 44 del criterio AAA 2.5.5. Cumplir una excepción no demuestra comodidad óptima. [DC18]

**Aplicación propuesta.** Examinar dibujo, área operable, separación y foco por separado. Un punto temporal puede conservar una marca fina y una zona mayor; esa zona no debe robar la acción de la marca vecina. En una superficie muy densa puede ser necesario acercar la escala, seleccionar mediante otro control o permitir precisión numérica. Aumentar todas las zonas sin resolver colisiones no completa el trabajo.

### Arrastre, teclado y puntero simple

WCAG 2.5.7 pide que la funcionalidad realizada mediante arrastre pueda hacerse con un solo puntero sin arrastrar, salvo excepciones aplicables. La alternativa de teclado se evalúa por separado: ofrecer flechas de teclado no satisface automáticamente el criterio de puntero simple. Tampoco un gesto basado en una trayectoria sustituye necesariamente esa alternativa. [DC19]

**Ejemplo.** En un tablero, mover una tarjeta puede admitir arrastre, selección de destino mediante activaciones y teclado. Las tres vías deben resolver la misma identidad y restricciones. Una alternativa que mueve la tarjeta visualmente pero no aplica permisos o dependencias es una segunda implementación incompleta. Una alternativa que fuerza recorrer cien destinos sin organización puede cumplir una parte técnica y seguir necesitando perfeccionamiento experiencial.

En una curva creativa, introducir solo el valor final puede no conservar la exploración de una trayectoria. Una representación mediante puntos editables o pasos puede abrir otra forma de trabajarla. La equivalencia se juzga por la capacidad concebida, y no por haber añadido un input. Cuando el propio gesto sea esencial, esa condición necesita fundamento; la novedad estética no basta para declararlo esencial.

### Semántica accesible y pruebas

APG advierte que sus ejemplos requieren comprobar interoperabilidad con combinaciones relevantes de navegador y tecnología asistida. Leer un patrón no acredita esa compatibilidad, y reutilizar un componente no elimina la responsabilidad de comprobar su integración. [DC16]

Una superficie gráfica puede necesitar estructura alternativa para navegar objetos, consultar valores o ejecutar acciones. Esa estructura debe corresponder a los mismos datos, selección y operaciones. Un texto alternativo genérico como «gráfico interactivo» no ofrece acceso a una actividad compleja. A la inversa, cargar miles de elementos invisibles sin organización puede producir una representación técnicamente extensa y prácticamente inutilizable.

La selección de pruebas depende de qué se afirma. El análisis automático puede localizar una relación ausente; el recorrido de teclado comprueba una secuencia; una prueba con lector de pantalla permite examinar lo anunciado y operable en esa combinación. Ninguno representa por sí solo todos los usuarios, estados o tecnologías. Es legítimo informar una mejora comprobada y dejar límites explícitos; no lo es llamar accesible a toda la aplicación porque una herramienta no encontró avisos.

## 9. Cognición, aprendizaje y apoyo sin fórmulas universales

El motor necesita distinguir esfuerzo necesario para la actividad de carga introducida por una realización confusa. Una interfaz de composición puede exigir atención sostenida y aprendizaje; eliminar toda dificultad puede eliminar también el trabajo creativo. Lo que merece reparación es la carga que no aporta a la capacidad ni a la experiencia buscada, o que impide injustificadamente acceder a ella.

Las convenciones ayudan cuando sus asociaciones son conocidas; no garantizan comprensión en otro dominio o cultura. Las leyes o modelos cognitivos deben utilizarse dentro de sus supuestos. No se adopta un número universal de opciones, un recorrido ocular obligatorio ni la idea de que todas las acciones deben ser instantáneas y sin fricción. Una elección entre tres alternativas incompatibles puede ser más difícil que encontrar un elemento entre veinte bien organizados.

**Aplicación propuesta.** Preguntar qué debe recordarse, inferirse o mantenerse presente para completar una acción. Mostrar referencias ya conocidas puede ayudar; mantener todo visible puede producir competencia. Revelar contenido progresivamente puede apoyar aprendizaje; ocultarlo puede impedir comparar. La solución depende de qué información debe coexistir para la actividad real.

**Ejemplo.** Un configurador de instrumentos muestra la consecuencia sonora de cambiar una pieza. Una explicación contextual puede ayudar a relacionar control y efecto. Si la explicación tapa el control y desaparece al tocarlo, introduce otra carga. Un modo de comparación puede conservar dos configuraciones; si obliga a memorizar nombres arbitrarios para recuperarlas, pierde parte de su valor.

Las preferencias de ayuda, densidad o presentación pueden ser valiosas cuando responden a necesidades identificadas. No se añade un panel de personalización a cada aplicación como sustituto de hacer buenas elecciones iniciales. Tampoco se utiliza adaptación silenciosa para reorganizar controles cada vez que cambia una señal de actividad: la memoria del usuario y la continuidad del producto también son material de realización.

**Contraejemplo.** Una experiencia artística busca exploración y ambigüedad. Convertir todo indicio en una instrucción puede debilitarla. Sin embargo, ocultar cómo salir, si una compra se realizó o si el trabajo se guardó traslada ambigüedad a consecuencias operacionales distintas. Preservar misterio en la obra y claridad en la agencia son decisiones compatibles cuando se desarrollan con cuidado.

## 10. Cómo observar y diagnosticar la experiencia efectiva

El punto de partida es una afirmación delimitada: «se puede mover un objeto sin arrastrar», «volver conserva el filtro», «el mensaje permite corregir este error» o «la primera interacción se comprende sin ayuda». Cada afirmación requiere evidencia distinta. No se valida una experiencia completa por disponer de una pantalla para cada estado.

| Pregunta | Observación o instrumento pertinente | Qué no permite concluir por sí solo |
|---|---|---|
| ¿La operación es alcanzable? | Recorrido real con estado, entrada y permisos definidos. | Que toda persona la descubrirá. |
| ¿El teclado conserva continuidad? | Secuencia de entrada, acción, retorno y cambio de contenido. | Compatibilidad completa con todos los lectores de pantalla. |
| ¿El estado anunciado coincide con el real? | Relación entre eventos, datos, presentación y anuncios. | Que el texto resulta claro para todos los públicos. |
| ¿La alternativa conserva la capacidad? | Comparación de alcance, precisión y resultados de ambas vías. | Identidad de vivencia artística entre modalidades. |
| ¿Una persona nueva comprende el gesto? | Observación pertinente con participantes y tarea definidos. | Generalización universal desde una muestra pequeña. |
| ¿La corrección conserva la dirección artística? | Inspección material del conjunto y sus estados. | Que un score de accesibilidad mide calidad artística. |

WAI recomienda combinar evaluación de conformidad e implicación de usuarios y advierte contra generalizar la experiencia de una persona con discapacidad a otras. También distingue problemas de contenido, navegador, tecnología asistida y uso de esas herramientas. Se conserva esa prudencia al diagnosticar; no todo fallo observado tiene la misma causa. [DC27]

**Diagnóstico diferencial propio.** Si una persona no puede cerrar un panel, comprobar si existe una salida reconocible, si el evento llega, si otro elemento lo intercepta, si el estado cambia, si el foco queda atrapado y si se entiende qué significa cerrar. Una captura revela parte del problema; un registro de eventos revela otra. La solución puede ser semántica, visual, técnica o integrada. Debe volver a probarse en la condición que falló, conservando el contexto que permitió reproducirla.

**Conservación.** Cuando se corrige un problema, no basta con que desaparezca de la siguiente lista. Hay que comprobar el resultado y las relaciones cercanas que podían alterarse: selección, trabajo pendiente, permisos, traducción, anuncios o retorno. Esa verificación es proporcional a la intervención. Cambiar una etiqueta local no justifica volver a auditar toda la aplicación; modificar la máquina de estados de un editor sí puede tener consecuencias más amplias.

La evaluación de experiencia debe servir a una decisión. No se necesita documentar cada clic ni producir matrices exhaustivas sin relación con riesgos o promesas. Un registro breve con estado inicial, acción, resultado observado y alcance puede ser suficiente. Cuando falta un navegador, una tecnología asistida, un dispositivo o participantes, el agente delimita lo que pudo comprobar y conserva el examen pendiente; no transforma ausencia de evidencia en fallo observado ni en éxito.

## 11. Situaciones de integración conceptual

### Aplicación editorial exuberante

La portada contiene varios focos y un gesto tipográfico fuerte. La realización conserva esa pluralidad y hace distinguibles navegación, lectura y compra de una entrada. El diagnóstico no obliga a eliminar ornamento: puede ajustar una región de acción, un contraste local o un nombre. La comprobación debe incluir lectura, ampliación y acceso a navegación dentro de esa composición. Una estética editorial no exime de sostener operaciones precisas.

### Herramienta densa de producción

La simultaneidad de pistas, referencias y controles tiene valor funcional. Sustituirla por un wizard puede destruir la actividad. El oficio trabaja selección, agrupación, foco y alcance de comandos; la ingeniería sostiene identidad y actualización. Las vías alternativas necesitan eficiencia proporcional al uso, además de presencia técnica. La densidad se juzga por relaciones y actividad, no por número de píxeles vacíos.

### Servicio sencillo

Un formulario breve necesita preguntas claras, envío fiable y recuperación de errores. Puede bastar con controles nativos, estructura semántica y una pequeña revisión material. La arquitectura futura debe permitir ese recorrido sin movilizar una colección completa de especializaciones, generar múltiples variantes ni construir infraestructura de observación innecesaria.

### Interacción artística nueva

Una obra permite combinar recuerdos mediante trayectorias. La realización investiga indicios, correspondencia entre gesto y efecto, recuperación, modalidades alternativas y condiciones temporales. Si la alternativa solo conserva el valor final y pierde el recorrido, se registra esa pérdida y se busca otra forma de acceso. La limitación puede exigir una decisión creativa explícita; no se resuelve declarando que cualquier formulario es equivalente.

Estos ejercicios comprueban coherencia conceptual, no comportamiento ejecutado. Su función es exigir a la arquitectura capacidad de integrar disciplinas sin convertir cada caso en un proceso obligatorio.

## 12. Implicaciones arquitectónicas

El conocimiento próximo debe incluir semántica de acciones, diferencia entre foco, selección y compromiso, lectura causal de estados, precisión de lenguaje, descubribilidad situada y correspondencia entre capacidad concebida y vías de acceso. Los patrones específicos, detalles normativos, combinaciones de tecnología asistida y ejemplos tecnológicos deben poder recuperarse según la intervención.

Accesibilidad requiere profundidad propia de conocimiento y responsabilidad explícita, pero no una fase final que repare decisiones ya irreversibles. Una futura especialización de experiencia debe poder trabajar con las de forma, tiempo e ingeniería sobre el mismo objeto. Un responsable de integración debe impedir que una corrección local pierda identidad, autoridad o continuidad.

Las herramientas tienen que permitir observar: estados reales, orden de foco, nombres accesibles, eventos, recorrido de puntero, contenido ampliado y comportamiento temporal cuando sea pertinente. Un archivo de instrucciones no concede esas capacidades. La arquitectura debería reconocer disponibilidad y límites del entorno al comienzo de una intervención significativa y elegir evidencia alcanzable, sin afirmar capacidades ausentes.

El criterio de cierre une realización y juicio: las operaciones relevantes están efectivamente disponibles, la información necesaria para actuar se mantiene comprensible, las barreras examinadas se han corregido y las cualidades de la concepción siguen presentes. Cuando el encargo exige afirmaciones sobre usuarios, su evidencia debe corresponder. Esta misión deja preparado el conocimiento; la construcción y evaluación de la colección corresponden a una misión posterior.

## Fuentes de este capítulo

Los códigos enlazan a las fuentes primarias. El [registro de fuentes](../evidence/design-sources.json) identifica versión, acceso, pasajes utilizados y límites de cada lectura.

[DC16]: https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/ "W3C APG, Read Me First"
[DC17]: https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/ "W3C APG, Developing a Keyboard Interface"
[DC18]: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum "W3C, Understanding 2.5.8 Target Size (Minimum)"
[DC19]: https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements "W3C, Understanding 2.5.7 Dragging Movements"
[DC20]: https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html "W3C, Understanding 2.4.11 Focus Not Obscured (Minimum)"
[DC21]: https://design-system.service.gov.uk/components/error-message/ "GOV.UK Design System, Error message"
[DC22]: https://design-system.service.gov.uk/patterns/validation/ "GOV.UK Design System, Recover from validation errors"
[DC23]: https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html "W3C, Understanding 4.1.3 Status Messages"
[DC24]: https://www.w3.org/TR/2021/NOTE-coga-usable-20210429/ "W3C, Making Content Usable for People with Cognitive and Learning Disabilities, Working Group Note 29 April 2021"
[DC25]: https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html "W3C, Understanding 3.3.8 Accessible Authentication (Minimum)"
[DC26]: https://www.cs.umd.edu/~ben/papers/Shneiderman1983Direct.pdf "Shneiderman (1983), Direct Manipulation: A Step Beyond Programming Languages"
[DC27]: https://www.w3.org/WAI/test-evaluate/involving-users/ "W3C WAI, Involving Users in Evaluating Web Accessibility"

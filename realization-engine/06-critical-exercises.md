# Comprobación crítica mediante situaciones de realización

**Misión 1 · 3 de diciembre de 2026.** Los casos siguientes son ejercicios de razonamiento construidos para cuestionar la arquitectura. No son aplicaciones implementadas, recorridos ejecutados, ensayos con usuarios ni una demostración comparativa de cinco especializaciones frente a otra partición. La evidencia de cada caso se formula como lo que haría falta observar al construir. Los casos se seleccionaron por tensiones diferentes, sin establecer una cuota futura de pruebas.

La pregunta común es concreta: **¿la organización propuesta ayuda a reconocer y resolver la relación material decisiva sin sustituir la concepción, esconder conocimiento necesario o movilizar una estructura desproporcionada?** La [recomendación arquitectónica](03-architecture-recommendation.md) ya incorpora las correcciones que estos contrastes y la revisión de equipo justificaron.

## 1. Una publicación exuberante que debe conservar su carácter entre superficies

### Situación e intención

Una publicación cultural hipotética utiliza titulares como masas, fotografías recortadas abruptamente y varias voces editoriales. La portada debe expresar abundancia y energía; las páginas de lectura permiten otra densidad. La vista amplia parece convincente, pero en una pantalla estrecha se pierde el parentesco entre titular y fotografía y todos los acentos compiten. Una solución automática basada en apilar tarjetas uniformes haría localizable el contenido, pero borraría relaciones constitutivas de la dirección.

### Decisión material y conocimiento necesario

Realización visual distingue captación, agrupación y lectura. Debe decidir qué relaciones conservan identidad —la asociación de una voz con cierta imagen, la tensión entre masas, el contraste entre apertura y lectura— y cuáles pueden cambiar. Puede recomponer el titular, transformar el recorte, desplazar una anotación y hacer variar densidad. Conservar carácter no exige conservar coordenadas. Tampoco basta sustituir todos los tamaños por valores fluidos.

Ingeniería sostiene esas decisiones con layout que dependa de condiciones materiales y contenido efectivo. La anchura del contenedor, el repertorio de la fuente, la sustitución durante carga y el tamaño de las imágenes pueden alterar la composición. Interacción y acceso comprueban que el orden de lectura, la pertenencia de las acciones y el foco sigan siendo comprensibles. La capacidad compartida es una publicación concreta, no tres especificaciones separadas.

La adaptación también debe considerar cambios de entrada: una acción revelada al pasar un puntero preciso necesita una vía pertinente con tacto o teclado, conservando el objeto, su alcance y la posibilidad de continuar. La anchura no describe por sí sola el dispositivo ni la actividad.

La perfección puede consistir en desarrollar mejor una virtud: reservar un contraste de escala para una aparición decisiva, dar a una voz secundaria un ritmo propio o mejorar la relación de textura e imagen. El agente no necesita inventar un defecto para justificar ese desarrollo. Si la intensidad expresiva se vuelve uniforme, el problema puede ser falta de articulación entre intensidades, no exceso absoluto de expresividad.

### Qué permitiría juzgarla y qué cuestiona de la arquitectura

Habría que ver la composición renderizada con su contenido, cambios de anchura que revelen sus relaciones vulnerables, ampliación pertinente, estados de carga y navegación real donde cambie el orden. Una miniatura sirve para masas; no acredita lectura. Una captura amplia no acredita adaptación. Si aparecen desplazamientos por fuentes, una investigación técnica resulta más pertinente que otra ronda de retoque de márgenes.

Este caso descarta organizar «responsive» sólo bajo ingeniería, o «accesibilidad» sólo como comprobación final. También cuestiona una especialización visual formada por prohibiciones: debe disponer de técnicas positivas para realizar lenguajes distintos. No justifica movilizar movimiento si el encargo no lo requiere. [Fundamento de oficio](knowledge/01-visual-and-material-craft.md), [adaptación y render](knowledge/03-frontend-systems.md).

## 2. Una representación que permite actuar sobre un resultado

### Situación e intención

En una herramienta hipotética de composición espacial, mover un resultado visible puede modificar varias causas: separación, escala y posición de elementos relacionados. La concepción quiere una relación directa entre acción y representación. Sustituirla por un formulario de parámetros perdería una parte central de la capacidad; permitir un arrastre que elija silenciosamente cualquier solución también la alteraría.

### Decisión material y conocimiento necesario

Interacción identifica el referente, qué acción se está proponiendo, qué permanece fijo y cuándo se confirma. Ingeniería reconoce que invertir una transformación puede admitir varias soluciones, ninguna solución dentro de las restricciones o una solución inestable. Antes de escoger un mecanismo, necesita el modelo de dependencias y las condiciones de la capacidad. Una animación fluida no resuelve esa indeterminación.

El agente puede decidir dentro del alcance recibido una previsualización, un anclaje visible y un mecanismo de cancelación. Si varias soluciones son legítimas, puede hacer explícito qué variable permanece estable o permitir seleccionar una alternativa. Debe comprobar si esa elección pertenece a la realización o modifica qué significa operar sobre el resultado. Una política que cambie el mecanismo constitutivo se plantea como decisión concreta, con su consecuencia, en la [frontera con Creative](05-creative-realization-boundary.md).

La vía de teclado o entrada numérica debe permitir operar sobre la misma capacidad. No basta añadir un control que produce un resultado parecido pero elimina las restricciones importantes. A la vez, equivalencia funcional no obliga a simular físicamente cada trayectoria del puntero. Foco, selección, previsualización y compromiso pueden coincidir en ciertos momentos sin ser el mismo estado.

### Qué permitiría juzgarla y qué cuestiona de la arquitectura

La construcción necesitaría observar perturbaciones que distingan soluciones, continuidad del referente, restricciones activas, cancelación, compromiso y operación mediante las entradas pertinentes. Una story puede aislar la representación; sólo el flujo conectado permite saber qué se persistió. Si la exactitud del cálculo es decisiva, necesita además evidencia adecuada del modelo y sus límites, no sólo inspección visual.

El caso obliga a conservar señales de acceso a RE-C cerca de interacción e ingeniería. Guardar toda computación avanzada en una carpeta profunda sin señales haría difícil reconocer la pregunta. No obliga todavía a crear una sexta especialización: la operación y la representación se benefician de un mismo objeto compartido. Si la futura colección falla reiteradamente en este reconocimiento, la agrupación deberá reconsiderarse. [Patrimonio individual](evidence/heritage-map.json), [representación avanzada](knowledge/03-frontend-systems.md).

## 3. Una forma temporal expresiva, interrumpible y con sonido

### Situación e intención

Una pieza digital hipotética desarrolla un motivo visual entre varias voces. El usuario puede alterar el orden de ciertos encuentros, detenerse y volver. El movimiento participa en la identidad; el sonido crea relaciones de preparación y respuesta. Un montaje lineal con una única transición prefabricada reduciría el espacio expresivo concebido.

### Decisión material y conocimiento necesario

Movimiento y medios temporales decide qué conserva identidad a través de transformaciones: una relación de velocidades, una pausa, una respuesta entre voces o una variación del contorno. Puede desarrollar ese motivo sin repetirlo mecánicamente. Necesita distinguir secuencia prescrita, comportamiento reactivo y forma abierta. Cada modelo conserva relaciones diferentes; una duración fija no produce por sí sola ritmo.

La ingeniería debe separar tiempo de operación y tiempo de presentación. Un efecto persistido no puede depender de que termine la animación. Ante una nueva acción a mitad de recorrido, la respuesta puede continuar desde el estado mostrado y, cuando el modelo lo exige, desde su velocidad. Si existe una confirmación remota, su verdad procede de la operación. La coreografía no debe presentar éxito por haber llegado a su último fotograma.

Interacción conserva control y orientación, incluido el acceso sin el patrón de movimiento original cuando corresponda. Una alternativa de movimiento reducido puede preservar cambios de pertenencia o estado mediante otra manifestación. La elección exige conocimiento de lo que ese movimiento comunicaba. En sonido, programación temporal, reproducción efectiva y percepción son hechos distintos; un reloj de JavaScript y el de audio no son intercambiables.

### Qué permitiría juzgarla y qué cuestiona de la arquitectura

Harían falta observación temporal suficiente, interrupciones reales, relación con el gesto, condiciones de carga y escucha cuando se juzgue sonido. Los fotogramas seleccionados pueden mostrar posiciones y colisiones, pero no acreditan aceleración, pausa o sincronía percibida. La instrumentación debe registrar si congela o suprime animaciones para estabilizar una captura. Si el entorno carece de reproducción u observación adecuada, se conserva esa limitación y se acota la afirmación.

El caso justifica profundidad temporal propia, más amplia que conocer Motion. También cuestiona que diagnóstico sea el único acceso a evidencia: todo oficio debe contrastar las propiedades que realiza. Por ello, el diagrama arquitectónico conecta evidencia con el objeto compartido. No se convierte la disponibilidad de FFmpeg o Playwright en una observación que no ocurrió. [Conocimiento temporal](knowledge/05-motion-and-temporal-media.md), [evidencia pertinente](knowledge/06-observation-and-refinement.md).

## 4. Perfeccionar una aplicación existente sin documentación de su concepción

### Situación e intención

El encargo hipotético es «mejora esta aplicación; la búsqueda se siente torpe y la composición ha perdido fuerza». Existe un producto con usuarios y código, pero no procede de Creative Engine y carece de una dirección escrita. El agente no conoce todavía si el problema es latencia, foco, información, estado obsoleto o una relación visual débil.

### Decisión material y conocimiento necesario

Diagnóstico y perfeccionamiento ofrece una entrada adecuada porque la causa atraviesa posibles disciplinas. Reconstruye lo suficiente: actividad central, alcance del cambio, comportamientos que ya funcionan y cualidades que conviene conservar. El comportamiento actual aporta evidencia de lo existente; no prueba que cada accidente sea una decisión aprobada. Las dudas que cambian la dirección se concretan; no se exige redactar retrospectivamente una concepción completa.

La investigación separa hipótesis. Si el resultado llega a tiempo pero el foco se pierde al actualizar, reducir latencia no resolverá el problema. Si la lista muestra primero una respuesta obsoleta, cambiar la curva de aparición puede ocultar el síntoma. Si la tipografía carga tarde, ajustar repetidamente el ancho sobre la fuente sustituta puede deshacer la composición final. El agente busca una observación que distinga causas con un coste proporcionado.

La corrección conserva virtudes explícitas: densidad útil, estabilidad de comparaciones, voz de marca o rapidez en el caso ordinario. La mejora visual puede aumentar contraste entre funciones, recomponer una región o dar más presencia a un objeto; no tiene por qué reducir densidad ni homogeneizar todo. Una vez localizada una causa, el conocimiento de la especialización pertinente orienta la intervención y la comprobación.

### Qué permitiría juzgarla y qué cuestiona de la arquitectura

Un recorrido reproducible permitiría comparar la relación problemática antes y después. Según la hipótesis, necesitaría registro de foco, cronología de peticiones, perfil de render, contenido efectivo o comparación de composiciones. La ausencia de avisos automáticos no demuestra una experiencia excelente. Una opinión del agente sobre claridad tampoco acredita la respuesta de una población.

Este caso aporta la razón más fuerte para la quinta entrada: iniciar una investigación causal desde un síntoma o una intención de mejora. Su valor desaparecería si sólo recitara criterios de las otras cuatro. Tampoco debe transformarse en una inspección universal al final de cualquier tarea. La revisión de equipo mantiene esa objeción abierta a resultados de construcción. [Conocimiento de perfeccionamiento](knowledge/06-observation-and-refinement.md), [alternativa de cuatro especializaciones](03-architecture-recommendation.md).

## 5. Una operación optimista que aparenta éxito y pierde la última intención

### Situación e intención

En una aplicación hipotética, una persona cambia dos veces un atributo. La interfaz refleja cada cambio inmediatamente. Las respuestas llegan fuera de orden; una versión anterior vuelve a mostrarse como actual. La story del control funciona y la captura coincide con su referencia. En otra visita, el servidor entrega una representación desactualizada por una política de caché distinta de la que asumía la receta aplicada.

### Decisión material y conocimiento necesario

Ingeniería debe identificar la autoridad de la entidad, la relación entre borrador y versión confirmada, y qué política gobierna operaciones concurrentes. Ignorar una respuesta obsoleta puede resolver una lectura local y no resolver el orden de escrituras remotas. Cancelar una petición no demuestra reversión de un efecto ya producido. La solución depende del contrato real: versiones, serialización, precondiciones, reconciliación u otra política pertinente.

Interacción traduce esos hechos en feedback veraz. Puede distinguir «cambio mostrado», «guardando» y «confirmado» sin convertir cada estado interno en un mensaje. Un fracaso no debe destruir el trabajo recuperable ni afirmar que la operación nunca ocurrió si el resultado remoto es incierto. Una respuesta técnicamente correcta puede seguir siendo experiencialmente engañosa.

El adaptador Next.js necesita manifiesto, configuración y versión reales del proyecto antes de escoger una estrategia de caché. El principio estable es conservar la frescura y la autoridad necesarias para la capacidad. La API y sus defaults pertenecen a la consulta tecnológica. El mismo cuidado se aplica al alcance de claves y reinicios de estado en React: identidad visual y conservación efectiva no son sinónimos.

### Qué permitiría juzgarla y qué cuestiona de la arquitectura

La comprobación necesaria observa el flujo integrado, respuestas fuera de orden, resultado autoritativo y visita posterior pertinente. Las stories y capturas siguen siendo útiles para estados aislados y regresión visual; no responden por sí solas a la concurrencia. Hace falta evidencia del servidor o del límite responsable cuando la afirmación se refiere a persistencia remota.

El caso refuta una separación rígida entre UX visible y lógica interna. También justifica separar conocimiento estable de adaptadores versionados. No demuestra qué solución de concurrencia es correcta para todos los productos. Si el motor adopta una política sólo porque está en un ejemplo, habrá fallado el juicio de realización aunque el código compile. [Sistemas frontend](knowledge/03-frontend-systems.md), [adaptadores](knowledge/04-technology-adapters.md), [contraste técnico](evidence/technical-review.md).

## 6. Una propuesta compartida cuyas réplicas coinciden pero cuyo acuerdo no existe

### Situación e intención

Una aplicación hipotética permite proponer, revisar y aceptar una composición compartida. Después de una edición concurrente, todas las pantallas convergen en el mismo documento. Sin embargo, la aceptación de una persona pertenecía a una versión anterior y a un alcance menor. Mostrar «aprobado por todos» sería un error material, aunque la sincronización funcionara.

### Decisión material y conocimiento necesario

Interacción e ingeniería necesitan distinguir propuesta, versión, alcance, participación y compromiso. La aceptación debe referirse al objeto pertinente y conservar su procedencia. Una modificación sustantiva puede hacer que una aceptación anterior siga siendo un hecho histórico, pero no una aceptación de la nueva propuesta. Convergencia de datos no decide ese significado social.

Visual puede ayudar a reconocer el alcance de lo que cambió; temporal puede apoyar continuidad cuando la transformación lo requiere. No necesitan intervenir siempre. El problema central pide recuperar RE-A y, según la operación, recursos de identidad y persistencia de RE-O/C. Una autorización técnica para modificar el documento tampoco resuelve por sí sola quién puede decidir por el grupo.

### Qué permitiría juzgarla y qué cuestiona de la arquitectura

Habría que examinar historias de cambio y aceptación, la vinculación a versiones y lo que la interfaz comunica a cada participante. Una prueba de sincronización no acredita acuerdo; una captura del estado final tampoco acredita su procedencia. Si la aplicación modela reglas institucionales reales, esas reglas deben conocerse y no inventarse como una conveniencia de software.

Este caso protege una parte del patrimonio que una arquitectura frontend convencional podría relegar. La recomendación conserva señales próximas de agencia compartida sin imponer colaboración a todo producto. Si esta familia constituyera el trabajo habitual de una futura colección especializada, podría justificar una partición distinta. Esa posibilidad contextual no obliga a ampliar hoy el número de entradas. [Integración de herencia](01-heritage-integration.md), [mapa de las 42 unidades](evidence/heritage-map.json).

## 7. Un ajuste pequeño que debe seguir siendo pequeño

### Situación e intención

Un icono se percibe descentrado en un botón. La caja está alineada, pero el contorno visible tiene más peso a un lado. El encargo autoriza corregir esa relación, conservando el tamaño y el comportamiento del control.

### Decisión material y conocimiento necesario

Realización visual distingue caja, masa óptica y área operable. Puede ajustar el dibujo o su posición interna y observarlo con su etiqueta y vecinos. Si el movimiento afecta al foco, recorta el contorno o altera el área de acción, comprueba esa consecuencia local. No necesita reconstruir el concepto, abrir los once adaptadores, consultar las 42 unidades ni convocar las cinco especializaciones.

### Qué permitiría juzgarla y qué cuestiona de la arquitectura

La inspección del control renderizado en sus estados pertinentes puede ser suficiente. Una nueva infraestructura de evaluación o un proceso de cinco revisiones sería desproporcionado. La prueba conceptual de este caso consiste en que la arquitectura permite terminar desde una entrada y el conocimiento nativo necesario. Si la futura distribución fuerza lecturas repetidas o un cierre universal, habrá que simplificarla.

## 8. Revisiones resultantes y dudas que siguen abiertas

Los ejercicios sustentan modificaciones concretas: unidad de trabajo compartida entre diseño e ingeniería; conocimiento artístico positivo junto al diagnóstico; señales próximas para RE-C y RE-A; observación distribuida; adaptadores dependientes del proyecto; quinta entrada causal sin monopolio ni cierre obligatorio; y modalidad sencilla de un agente.

La alternativa de cuatro especializaciones sigue siendo plausible. Se eligen cinco porque el encargo de perfeccionar y la entrada desde síntomas merecen conocimiento constitutivo propio. La decisión deberá revisarse si la quinta no mejora reconocimiento o intervención. También permanece abierta la cantidad de sustancia que cada núcleo puede mantener próxima sin saturar el contexto; se resolverá al construir y ejercitar la colección, no por una cifra de palabras fijada ahora.

No se ha medido superioridad estética, tasa de activación, rendimiento de ejecución ni impacto sobre usuarios. Estos ejercicios identifican relaciones que la arquitectura debe preservar y modos concretos en que podría fallar. El [fundamento técnico](04-runtime-and-critical-foundation.md) establece cómo convertir esas dudas en comprobaciones proporcionadas durante Misión 2.

# Ingeniería de continuidad, comportamiento y representación

**VALIRIS Realization Engine · Misión 1 · Investigación y concepción.** Consulta documental: 3 de diciembre de 2026. Este documento desarrolla conocimiento aplicado; no acredita una implementación, una prueba ejecutada ni una arquitectura experimentalmente validada.

La ingeniería de realización conserva las relaciones que hacen que una concepción sea verdadera cuando una persona actúa: qué objeto cambia, con qué autoridad, durante cuánto tiempo, bajo qué condiciones y con qué posibilidades de continuar. Componentes, cachés, rutas y pruebas son medios para sostener esas relaciones. Su organización debe permitir que composición, movimiento y comportamiento se perfeccionen conjuntamente.

El patrimonio histórico ya distingue causa de un estado, identidad, recuperación semántica y persistencia de relaciones en [RE-O01–RE-O08][P08-O]. También conserva representación, conocimiento parcial, dependencia, cálculo residual e inversión de construcciones en [RE-C01–RE-C09][P08-C]. Aquí se desarrolla el oficio técnico adicional que permite llevar esas distinciones a una aplicación. Los ejemplos siguientes son construcciones conceptuales propias, no resultados observados.

## 1. Autoridad de las decisiones técnicas

Conviene distinguir seis clases de conocimiento, porque no autorizan la misma afirmación:

| Clase | Qué puede justificar | Cómo utilizarla |
|---|---|---|
| Contrato de plataforma o API | Qué sucede al llamar una operación bajo sus condiciones documentadas | Respetar firma, ciclo de vida y compatibilidad de la versión efectiva. |
| Invariante del producto | Qué debe permanecer verdadero para cumplir la concepción | Expresarlo en datos, transiciones y evidencia; no sacrificarlo por comodidad del componente. |
| Principio de ingeniería | Una explicación causal de un fallo o de una solución | Aplicarlo al sistema concreto, conservando excepciones pertinentes. |
| Heurística | Una opción generalmente útil con costes conocidos | Comparar su beneficio con complejidad, contenido y riesgo del encargo. |
| Decisión expresiva | Qué ritmo, densidad, carácter o comportamiento material se desea | Juzgarla respecto de la dirección artística y la experiencia, no como corrección universal. |
| Medida observada | Qué ocurrió en una ejecución y condiciones determinadas | Conservar dispositivo, datos, versión, escenario y límites de inferencia. |

Por ejemplo, conservar una clave estable para el mismo componente obedece al contrato de identidad de React; conservar el borrador al cambiar de vista obedece a la experiencia acordada; escoger dónde reside ese borrador es una decisión arquitectónica. Ninguna de las tres autoriza por sí misma almacenamiento indefinido o sincronización entre personas. [FE02]

### Qué debe permanecer próximo al agente

El conocimiento constitutivo comprende identidad, autoridad del estado, compromiso, recuperación, tiempo, límites de renderizado y naturaleza de la evidencia. La sintaxis de un caché, la API de un router o la configuración exacta de un runner puede recuperarse cuando se conozca el proyecto. Recordar nombres de bibliotecas sin esas distinciones deja al agente incapaz de reconocer una realización técnicamente válida que incumple su promesa.

## 2. Estado: conservar autoridad, identidad y alcance

### Mecanismo

El estado no es todo lo que cambia en pantalla. Hay hechos del dominio, copias de esos hechos, decisiones locales, material provisional, referencias de navegación y valores derivados. Mezclarlos crea contradicciones difíciles de detectar visualmente.

Una forma útil de separar responsabilidades es preguntar, para cada valor relevante: quién puede cambiarlo, dónde es verdadero, cuánto debe durar y qué lo invalida. La respuesta debe ser proporcional. Un acordeón local no necesita un sistema de eventos distribuido; una operación colaborativa no puede resolverse con varios booleanos independientes.

La documentación de React recomienda eliminar estado redundante y contradicciones, agrupar valores que cambian juntos y evitar duplicaciones innecesarias. Esos criterios ayudan a representar hechos coherentes, pero no deciden la semántica del producto. [FE01]

### Aplicación

En un explorador de obras:

| Información | Autoridad y duración propuesta | Consecuencia |
|---|---|---|
| Obra, permisos, versión del original | Servicio autorizado | La interfaz puede conservar una copia; no puede confirmar una modificación ajena al servicio. |
| Filtros compartibles y obra abierta | URL cuando esa continuidad forme parte del encargo | Recargar, abrir un enlace y volver deben reconstruir el contexto pertinente. |
| Selección provisional de un grupo | Actividad actual | Cambiar de presentación no debería convertir la selección en otros objetos. |
| Arrastre en curso | Gesto local | No se confunde cada coordenada con una operación persistente. |
| Inspector expandido | Presentación local | Puede reiniciarse sin alterar el documento si la experiencia lo permite. |
| Total visible derivado del conjunto filtrado | Cálculo | Se recalcula desde una fuente común; no necesita una segunda verdad editable. |

Representar una operación como “preparando, pendiente, confirmada, rechazada” puede eliminar combinaciones imposibles de indicadores. Sin embargo, “cargando” y “error” a veces coexisten legítimamente: puede haber datos válidos anteriores mientras falla su actualización. El modelo debe permitir esa situación si sirve al producto. No se convierte toda pantalla en una máquina de estados extensa.

### Diagnóstico y perfeccionamiento

Si un inspector pierde la selección después de ordenar la lista, comprobar primero la identidad utilizada para vincular filas, selección y datos. Si una edición aparece en otra obra, investigar reutilización de posición o claves, no únicamente la lógica de guardado. React conserva estado según la posición, el tipo y las claves de su árbol; desmontar o cambiar esa identidad puede reiniciarlo. Las claves distinguen posiciones dentro del mismo padre: una clave estable no conserva por sí sola el estado al mover el componente a otro padre. [FE02]

Un fallo de selección puede requerir identificadores de dominio; un fallo de entrada de texto puede requerir mantener el componente; un borrador que debe sobrevivir a navegación puede necesitar elevar su propietario. Poner todo en un almacén global oculta diferencias entre esas causas y aumenta el alcance de cada cambio.

**Contraejemplo.** Un sistema guarda todos los filtros, menús, errores y formularios en una única estructura persistente. Al regresar semanas después reproduce un error resuelto, una selección eliminada y un panel que ya no existe. Ha conservado datos sin conservar una continuación válida.

**Evidencia necesaria.** Secuencia real de editar, ordenar, cambiar de vista y volver; identificación de la entidad afectada; estados antes y después; contenido que finalmente confirma el servicio. Una captura final no prueba la continuidad intermedia.

## 3. Asincronía: la respuesta más reciente no siempre es la correcta

### Mecanismo

La red puede devolver resultados en un orden distinto del de las intenciones. Cancelar una espera, ignorar una respuesta y revertir una operación son acciones diferentes. Fetch permite cancelar peticiones y lectura del cuerpo mediante una señal; además, una respuesta HTTP de error puede resolver la promesa y exige examinar su estado. Esas capacidades no garantizan deshacer un efecto que el servidor ya ejecutó. [FE19][FE20]

Para lecturas reemplazables, como una consulta de búsqueda, una respuesta debe conservar la identidad de la consulta que la produjo. Una petición posterior puede volver obsoleta la anterior. Para escrituras, “la última intención prevalece” puede ser insuficiente: cada cambio podría depender del anterior, acumularse o representar un compromiso distinto.

### Aplicación

La operación necesita una política explícita cuando la concurrencia importe:

- **Reemplazar:** una consulta nueva hace irrelevante la anterior.
- **Acumular:** añadir tres piezas significa tres incorporaciones, aunque las respuestas se crucen.
- **Serializar:** un cambio depende de la versión confirmada por el anterior.
- **Reconciliar:** dos cambios pueden coexistir, fusionarse o requerir una decisión situada.
- **Rechazar por versión:** una modificación obsoleta no debe sobrescribir trabajo posterior.

Estas políticas describen significado. Las materializaciones pueden usar identificadores de operación, versiones, colas, cancelación, transacciones o mecanismos ya existentes. No se introducen todos en cada producto.

En una mesa de muestras, mover rápidamente un control puede actualizar una previsualización local mientras el cálculo costoso procesa la última configuración. La pantalla debe distinguir la posición solicitada de la representación correspondiente al último cálculo completo cuando la diferencia pueda inducir error. Un indicador discreto de actualización puede preservar continuidad; desplazar el control de vuelta a un resultado antiguo la rompe.

### Optimismo y reversión

La interfaz puede anticipar una respuesta si la acción es recuperable, su rechazo es tratable y la anticipación no se interpreta como una confirmación más fuerte. Debe conservarse la operación pendiente y una política para un fracaso posterior. Restaurar una instantánea completa puede borrar cambios válidos ocurridos después; deshacer suele necesitar una unidad semántica y dependencias, como establece RE-O03.

**Ejemplo.** Reordenar piezas en una colección privada puede admitir respuesta inmediata y reconciliación por versión. Enviar una invitación a otra persona no se vuelve reversible por borrar el mensaje local. La realización conserva las condiciones de compromiso acordadas; no promete un “deshacer” universal.

**Diagnóstico.** Introducir latencias distintas, provocar dos acciones sucesivas y verificar qué respuesta se aplica a qué intención. Un control que “rebota” puede sufrir una respuesta obsoleta, una conversión de unidades, una corrección autorizada del servidor o una animación que reutiliza un objetivo anterior. Cambiar la curva de movimiento sin distinguir esas causas puede empeorar el problema.

React advierte que las actualizaciones asíncronas dentro de una transición pueden llegar desordenadas; prioridad de renderizado y orden de resultados son problemas diferentes. [FE04]

## 4. Componentes: fronteras de responsabilidad material

Un componente útil concentra una responsabilidad que puede comprenderse, variarse y verificarse. La mera repetición de píxeles no garantiza esa unidad: dos superficies semejantes pueden tener autoridad, recuperación o semántica distintas.

### Contrato mínimo pertinente

Para un componente con comportamiento relevante, interesa conservar:

- Qué estado recibe, qué estado posee y qué operación solicita.
- Qué elementos tienen nombre, foco y función operable.
- Cómo actúa con contenido largo, ausencia, error y demora.
- Qué parte de su composición puede variar sin romper el comportamiento.
- Qué referencias, eventos y medidas necesita exponer.
- Qué ocurre al desmontarlo durante una operación.

No es necesario formalizar todos esos aspectos para un separador decorativo. Sí conviene hacerlo para un editor que contiene trabajo, un selector que compromete una elección o un diálogo que interrumpe otra actividad.

Radix muestra una frontera concreta: al componer sus primitivas con elementos propios, el componente debe transmitir las propiedades y las referencias necesarias, y conservar un elemento adecuado para la interacción. Sustituir su disparador por un elemento incapaz de recibir foco no hereda accesibilidad por el hecho de usar la biblioteca. [FE36]

### Estándar, adaptación o realización propia

| Elección | Condición favorable | Coste que debe reconocerse |
|---|---|---|
| Elemento nativo | La semántica y el comportamiento coinciden con la operación | Adaptar su apariencia tiene límites; las diferencias de plataforma pueden ser pertinentes. |
| Primitiva especializada | Encaja la relación de foco, teclado, selección y apertura | Revisar su contrato, composición y estados; el producto sigue siendo responsable del conjunto. |
| Componente de código disponible | Conviene partir de una implementación editable | Asumir mantenimiento, procedencia y comprobación después de modificarlo. |
| Construcción propia | La operación concebida no cabe sin pérdidas sustantivas | Resolver semántica, entradas, recuperación, geometría, accesibilidad y pruebas que antes aportaba la base. |

La elección se realiza sobre la operación, no sobre prestigio o familiaridad de una herramienta. shadcn/ui entrega código que puede modificarse y distribuirse; eso amplía la libertad de realización, pero también transfiere responsabilidad sobre los cambios. [FE35]

**Contraejemplo.** Un instrumento para explorar una curva se reemplaza por un formulario porque el catálogo contiene campos y botones. Puede ser una alternativa legítima para introducir un valor exacto; no conserva necesariamente la exploración continua que constituye el concepto. La técnica debe demostrar esa conservación o presentar claramente la pérdida.

## 5. Renderizado: calidad desde la primera aparición hasta el siguiente gesto

El renderizado decide cuándo existe una representación visible, cuándo puede actuar la persona y qué cambia entre ambas condiciones. Una aplicación puede producir HTML pronto y mantener interacciones sin preparar; también puede responder al gesto y mostrar temporalmente datos de otra versión.

### Integración de composición y datos

Separar lo estable de lo que espera permite conservar puntos de referencia. El límite de espera debe seguir una unidad de comprensión: envolver toda la aplicación en una pantalla vacía puede eliminar navegación y contexto que no dependían de esa carga. Fragmentar cada cifra en su propio indicador puede destruir una lectura coherente.

En Next.js, Server Components y Client Components describen fronteras de código y datos. Un Client Component también puede participar en el renderizado inicial del servidor; su nombre no significa ejecución exclusiva en el navegador. Los datos serializados al cliente cruzan esa frontera y necesitan un alcance deliberado. [FE05]

**Aplicación conceptual.** En una exposición editorial, título, recorrido y marco visual pueden existir antes que una representación pesada. Reservar la geometría del medio mantiene el ritmo de la página. Si una fotografía concreta es constitutiva del primer encuentro, cargar otra y sustituirla después puede cumplir una métrica sin conservar la experiencia.

### Diagnóstico diferencial

| Síntoma | Causas que conviene separar | Observación discriminante |
|---|---|---|
| El título cambia de línea al cargar | Fuente tardía, ancho incorrecto, contenido cambiado | Comparar fuente realmente usada, medidas y contenido antes/después. |
| El formulario pierde texto | Desmontaje, clave distinta, restauración de datos, reset explícito | Seguir identidad del componente y eventos de actualización. |
| Una vista “parpadea” al filtrar | Sustitución global de contenido, vaciado de copia válida, espera mal delimitada | Capturar la secuencia de estados y requests. |
| La interacción tarda tras aparecer | JavaScript pendiente, hidratación, tarea larga, geometría costosa | Traza de carga y primera interacción; una captura no discrimina. |
| El resultado antiguo reaparece | Caché desactualizada, respuesta obsoleta, versión autoritativa distinta | Inspeccionar versión y origen de cada actualización. |

La corrección se dirige a la causa. Añadir una transición a una pérdida de estado no la convierte en continuidad.

## 6. Navegación: volver, enlazar y reconstruir son capacidades distintas

El historial del navegador permite añadir o reemplazar entradas y recuperar estados asociados al navegar. La distinción entre añadir una entrada y sustituir la actual afecta al significado de “volver”. [FE09]

La realización debe decidir qué merece dirección: un objeto, una actividad, un filtro, una comparación o un punto editorial. No toda apertura de menú necesita URL; tampoco debe quedar encerrada en memoria una actividad que la concepción permite compartir.

**Procedimiento pertinente.** Elegir un recorrido importante y realizarlo por tres vías: desde el inicio, mediante enlace directo y mediante regreso del historial. Comprobar qué referente, foco, scroll y datos persisten. Esta comprobación localiza diferencias que una navegación ideal mediante clicks puede ocultar.

Una transición de ruta debe respetar la causa del cambio. Avanzar hacia otro ámbito puede pedir un nuevo punto de entrada; regresar puede necesitar el contexto anterior. La restauración automática del scroll no garantiza que el objeto al que se vuelve siga existiendo. Si cambia el contenido, la aplicación necesita una continuación comprensible, sin inventar una correspondencia.

**Contraejemplo.** Cada pulsación en un filtro genera una entrada y obliga a recorrer veinte estados triviales para volver a la lista. El extremo opuesto sustituye siempre la entrada y elimina decisiones de navegación que la persona esperaba deshacer. No existe una política universal: interesa conservar la unidad de desplazamiento de la actividad.

En una aplicación existente, el motor debe estudiar la semántica ya establecida antes de cambiar rutas para simplificar componentes. Reestructurar el código no autoriza romper enlaces utilizados, borradores o referencias compartidas.

## 7. Formularios: conservar intención durante la corrección

Un formulario realiza una transformación de intención en datos aceptables. La calidad depende tanto de su semántica y recuperación como de alineaciones, etiquetas y estados.

Las restricciones HTML proporcionan validación local y semántica de controles; no sustituyen validación y autorización del servidor. La forma en que se envía también importa: requestSubmit sigue el comportamiento de envío mediante botón y validación, mientras submit no reproduce todas esas etapas. [FE10][FE11]

### Oficio aplicado

Separar el texto que la persona está escribiendo del valor ya interpretado evita convertir cada estado intermedio en un error. Un signo menos aislado, una fecha aún incompleta o una composición mediante método de entrada pueden ser pasos legítimos. La validación inmediata puede ayudar en un criterio simple, pero interrumpir una expresión en formación puede producir saltos de cursor, correcciones prematuras y pérdida de trabajo.

Conservar un borrador durante un fallo de red y asociar cada error al alcance correcto permite reparar sin recomenzar. Si cambió una condición del servidor, explicar esa condición es más útil que marcar todos los campos como incorrectos. Un resultado desconocido después de una desconexión tampoco debe tratarse como fracaso seguro: puede requerir consultar el estado de la operación antes de repetirla.

### Caso aplicado

Un editor permite introducir un intervalo de tiempo sobre una pieza audiovisual. Durante la escritura, el texto puede estar incompleto; al salir del campo o comprometer el cambio se interpreta en la unidad acordada. El intervalo válido actual puede permanecer visible mientras el borrador se corrige. Si se rechaza por exceder la duración disponible, conservar lo escrito y señalar el límite facilita la reparación. Una corrección automática silenciosa a otro intervalo puede alterar la decisión artística.

**Contraejemplo.** El sistema reemplaza inmediatamente “1:” por “00:01”, mueve el cursor y declara listo un intervalo que la autora quería completar como “1:30”. La sintaxis final es válida y la intención se ha perdido.

**Prueba significativa futura.** Edición parcial, pegado, entrada con teclado, error de rango, fallo de red y retorno a corregir. La biblioteca de formularios elegida debe servir a esos comportamientos, sin dictarlos.

## 8. Adaptación: conservar relaciones con otra geometría y otra entrada

Responsive comprende más que ancho. Intervienen densidad de contenido, dimensiones disponibles, orientación, zoom, tipo de puntero, posibilidad de hover, teclado virtual y preferencias de la persona. Las condiciones relevantes se derivan de la aplicación; no hace falta fingir cobertura exhaustiva de dispositivos.

Las consultas de contenedor permiten que una composición local responda al espacio del contexto donde aparece. Subgrid permite compartir pistas de una retícula entre estructuras anidadas. Ambas capacidades reducen la necesidad de sincronizar medidas con JavaScript cuando la relación es geométrica. [FE13][FE14]

### Decisión aplicada

En una comparación simultánea, apilar las dos obras puede destruir una relación que dependía de verlas juntas. La adaptación puede conservar una referencia fijada, permitir alternancia estable o cambiar la operación de comparación con autorización suficiente. No basta probar que ningún elemento desborda.

Las imágenes también tienen dos problemas distintos: ofrecer resolución adecuada y conservar el encuadre que importa. Las alternativas de resolución y la selección de composiciones mediante picture sirven a relaciones diferentes; la imagen efectivamente elegida y el recorte deben inspeccionarse en la superficie pertinente. [FE16]

El gesto debe coexistir con la navegación del dispositivo. Pointer Events proporciona un modelo para varios tipos de puntero, captura y cancelación. Un gesto puede ser cancelado cuando el navegador asume desplazamiento o zoom; debe terminar limpiamente, sin dejar un objeto atrapado en “arrastrando”. [FE12]

**Diagnóstico.** Si un arrastre se corta, inspeccionar captura, cancelación, desmontaje y competencia con scroll. Si la alternativa táctil exige mantener un hover, existe una suposición de entrada mal conservada. Si el mismo botón cambia de función según anchura sin hacer comprensible el cambio, el problema es experiencial además de técnico.

## 9. Internacionalización como estructura material

Internacionalizar implica separar lenguaje, dirección, formato, zona horaria y convenciones de datos. El idioma por sí solo no define todas esas decisiones. W3C distingue explícitamente lang y dir, y recomienda propiedades lógicas para facilitar adaptación de dirección. [FE24]

Intl aporta formatos y operaciones sensibles a configuración regional: números, fechas, comparación, plurales y segmentación. No sustituye una política de traducción ni decide qué significa la fecha que se representa. [FE22]

### Aplicación y límites

Un instante absoluto, una fecha civil y una duración son tipos de información diferentes. El calendario de una sesión y la fecha impresa en una obra no deben convertirse de la misma manera por comodidad de una API. Cuando servidor y navegador generan el mismo contenido inicial, necesitan un acuerdo sobre locale, zona y datos; dejar que ambos elijan defaults distintos puede producir texto discordante.

No construir frases traducibles mediante fragmentos cuya posición está fijada por el castellano. Mantener el significado de mensajes y variaciones gramaticales permite trabajar con otra estructura. La expansión real del contenido debe probarse; una cuota fija de caracteres no garantiza composición en otros sistemas de escritura.

Segmenter distingue unidades como grafemas y palabras, lo que puede evitar romper una unidad visible al cortar o recorrer texto. La API y su soporte deben verificarse en el entorno objetivo. [FE23]

**Ejemplo.** Una cartela vertical editorial usa writing-mode con intención artística; una versión árabe requiere además dirección y tratamiento bidireccional adecuados. Rotar todo el bloque no resuelve esas diferencias. Los ejes lógicos de CSS ayudan a expresar relaciones de inicio y final sin suponer izquierda y derecha. [FE15]

**Contraejemplo.** Geolocalizar a alguien en un país y fijarle un idioma sin posibilidad de cambiarlo. Ubicación y preferencia lingüística no son equivalentes, como advierte la guía de negociación de idioma de W3C. [FE25]

## 10. Representación avanzada: separar modelo, transformación y superficie

Una aplicación creativa puede requerir instrumentos, escenas, diagramas, simulaciones o medios computables. No debe limitarse por la disponibilidad de componentes convencionales.

La decisión DOM, SVG, Canvas, WebGL u otra técnica necesita considerar cantidad y complejidad de marcas, frecuencia de actualización, interactividad, precisión, acceso alternativo, consumo y portabilidad. El patrimonio RE-C02 rechaza convertir un número de objetos en umbral universal.

### Arquitectura que conserva significado

Separar cuando resulte útil:

1. **Modelo semántico:** objetos, relaciones, unidades, procedencia y restricciones.
2. **Transformación:** cálculo, agregación, escala, coordenadas y correspondencias.
3. **Presentación:** marcas, profundidad, medios, texto y distribución.
4. **Operación:** qué intención expresa una entrada y qué efecto compromete.
5. **Acceso equivalente:** cómo se realiza la actividad mediante otras entradas o representaciones.

No son cinco microservicios ni cinco archivos obligatorios. Son distinciones que evitan que las coordenadas del dibujo se conviertan en la única verdad del producto.

Canvas permite optimizar dibujo mediante reutilización de resultados y separación de capas con ritmos de actualización distintos; OffscreenCanvas puede desplazar parte del trabajo a un worker. Ninguna técnica garantiza una mejora sin medir el coste total, la transferencia y el dispositivo. [FE30][FE31]

### Capacidades heredadas que necesitan especialización profunda

**Operación persistente.** Conservar una regla general y excepciones locales implica definir qué cambios propagan y cuáles respetan una decisión local. Reaplicar la regla a todo puede producir código limpio y borrar deliberación.

**Cálculo residual.** Un total incompleto debe conservar los términos conocidos y la operación pendiente. Tratar un hueco como cero fabrica precisión; bloquear todo elimina trabajo útil. Un tipo de resultado puede distinguir completo, parcial y no calculable, con sus causas. La continuación de cálculo puro no autoriza ejecutar efectos externos mientras faltan condiciones.

**Edición inversa.** Si una persona cambia una consecuencia visible, pueden existir varias causas compatibles que modificar. Una solución necesita procedencia, fijaciones y comparación; no debe adivinar silenciosamente cuál intención era correcta.

**Incertidumbre conjunta.** Muestrear variables relacionadas de forma independiente puede destruir el escenario que el modelo debía representar. Conservar semillas ayuda a comparar cambios bajo las mismas muestras, pero no demuestra que la distribución sea adecuada.

**Ejemplo.** Una herramienta de montaje conserva “la imagen aparece al terminar la frase”. Acortar la frase puede desplazar la imagen; prolongar una pausa fija puede cambiar otra relación. Si hay una incompatibilidad, el sistema la presenta o pide la decisión pertinente. Sustituirla por una coincidencia visual accidental elimina la capacidad de seguir trabajando.

Estas capacidades no deben activarse en un sitio editorial sencillo. Sí necesitan un recurso de profundidad recuperable que impida reducir un instrumento computacional a controles sobre un estado plano.

### Colaboración: compartir estado no produce acuerdo

El patrimonio [RE-A01–RE-A05][P08-A] añade una condición técnica decisiva: respuestas, autorizaciones y compromisos se refieren a materiales y relaciones determinados. Una aceptación de un paquete no puede convertirse en aceptación de cualquier recombinación de sus campos. La sincronización de réplicas puede conseguir que todas muestren el mismo conflicto; no resuelve por sí sola el desacuerdo.

Una realización colaborativa puede necesitar referencias versionadas, ámbitos de modificación, vigencia de respuestas y una política de cambio sobre material ya compartido. Esas capacidades se eligen según la actividad. No se impone renovar confirmación por toda corrección ni añadir negociación a una tarea que ya tiene una regla de decisión suficiente.

**Ejemplo.** Dos creadoras acuerdan una secuencia condicionada a conservar una pausa. Una edición concurrente reduce la pausa y otra confirma la secuencia anterior. Aunque la base de datos converja, la aplicación debe conservar a qué versión pertenecía la confirmación y qué condición cambió. Presentar un estado global «aprobado» borraría el objeto de la respuesta.

La extensibilidad plantea una continuidad semejante: que una herramienta nueva abra archivos anteriores no demuestra que preserve sus operaciones o el alcance con que fueron compartidos. Migración de datos, mantenimiento de materiales y adopción de una práctica son problemas relacionados que no deben confundirse.

## 11. Rendimiento: localizar el coste que deteriora la experiencia

El rendimiento tiene varias dimensiones: aparición del contenido, disponibilidad para actuar, respuesta a una entrada, fluidez durante un gesto, estabilidad de composición, memoria y consumo sostenido. Una puntuación única no las sustituye.

INP divide la latencia de interacción en espera antes del procesamiento, tiempo de manejadores y demora hasta presentar el siguiente frame. Esa separación permite intervenir sobre la causa. La recomendación publicada de INP igual o inferior a 200 ms corresponde al percentil 75 de visitas, segmentadas por dispositivo; no acredita por sí sola excelencia temporal de un instrumento. [FE26]

LCP considera la aparición del mayor bloque de contenido elegible visible; su objetivo publicado de 2,5 segundos para al menos el 75 % de visitas orienta la carga, con diferencias entre laboratorio y campo. Tampoco decide si el primer encuentro conserva la intención artística. [FE27]

### Diagnóstico causal

| Coste dominante | Señal que lo distingue | Intervención candidata |
|---|---|---|
| Espera de red o cascada de dependencias | Requests empiezan tarde o de forma innecesariamente secuencial | Iniciar dependencias independientes antes; reducir trabajo solicitado; revisar caché según frescura. |
| JavaScript que ocupa el hilo principal | Una tarea larga precede al feedback | Reducir cálculo, dividir trabajo o evaluar worker cuando compense. |
| Renderizado reiterado | Actualizaciones que vuelven a derivar y copiar el mismo dato | Simplificar estado y flujo; perfilar antes de añadir memoización. |
| Layout forzado | Escrituras y lecturas geométricas alternadas disparan cálculos | Agrupar lecturas y escrituras; expresar relaciones en CSS cuando corresponda. |
| Pintura o composición costosa | El evento termina, pero el frame llega tarde | Examinar área, efectos, capas y actualización; simplificar con la dirección artística presente. |
| Dibujo repetido de una escena | Se rehace material invariable | Reutilizar resultados o separar ritmos; comprobar memoria y calidad. |
| Contenido fuera de pantalla | Trabajo significativo sobre material aún irrelevante | Considerar contención o virtualización, conservando búsqueda, foco y continuidad. |

La documentación del navegador explica que alternar lecturas y escrituras puede provocar layout síncrono; no se deduce que toda modificación geométrica esté prohibida. [FE28] Content-visibility puede omitir trabajo sobre subárboles fuera de pantalla y utilizar una dimensión intrínseca de referencia; un tamaño incorrecto puede alterar la continuidad del scroll. [FE29]

**Contraejemplo.** Reemplazar una tipografía, imagen o movimiento decisivo para mejorar una métrica sin comprobar qué valor se pierde. Otra posibilidad es eliminar una carga redundante, reducir resolución excesiva o limitar el cálculo al área pertinente. La mejora debe conservar la cualidad que justificaba el coste o hacer explícito el compromiso.

## 12. Seguridad pertinente: preservar autoridad y contenido

La seguridad sostiene la experiencia cuando evita que una representación editable, un archivo compartido o una función remota adquiera una autoridad que no le corresponde.

La interfaz puede explicar permisos, pero ocultar un botón no protege la operación. Next.js documenta que las Server Actions deben tratarse como puntos de entrada invocables y verificar autenticación, autorización y datos de entrada en cada operación pertinente. Los datos devueltos al cliente deben limitarse a lo necesario. [FE07]

Texto, HTML, URL, CSS y código son contextos distintos. OWASP recomienda evitar que datos no confiables entren en contextos ejecutables y utilizar APIs seguras o saneamiento apropiado según el caso. CSP y Trusted Types son capas adicionales; Trusted Types no limpia contenido por sí mismo. [FE44][FE45]

### Ejemplo aplicado

Una revista permite previsualizar textos enriquecidos e ilustraciones aportadas por colaboradores. La realización necesita conservar el contenido admitido sin convertirlo en scripts activos ni exponer datos internos en propiedades serializadas. El renderer del contenido, la política de recursos y la autorización del envío deben tener responsabilidades reconocibles.

**Diagnóstico.** Si un componente recibe un registro completo “por comodidad”, comprobar qué campos cruzan al navegador. Si una plantilla combina cadenas en HTML, examinar el contexto real de inserción. Si se añade un componente desde un registro de terceros, leer su código y dependencias; instalarlo no es evidencia de calidad ni de confianza.

Este conocimiento no convierte cada ajuste visual en una auditoría de seguridad completa. Se activa con los datos, operaciones y superficies de exposición reales del encargo.

## 13. Evidencia: cada afirmación necesita un medio adecuado

| Afirmación | Evidencia pertinente | Lo que esa evidencia no demuestra |
|---|---|---|
| Un modelo conserva un invariante | Pruebas sobre casos y transiciones relevantes | Que la interfaz permita comprenderlo. |
| Una operación se puede realizar | Interacción en aplicación o componente con dependencias representativas | Que el servicio real esté correctamente integrado si se sustituyó. |
| La composición mantiene una cualidad | Inspección renderizada con contenido y superficies pertinentes | Fluidez, orden de eventos o ausencia de pérdida de estado. |
| No cambió una región acordada | Comparación visual controlada y revisión del cambio | Excelencia artística de la referencia. |
| Una respuesta es rápida | Traza o medida de la secuencia y condiciones relevantes | Rendimiento de toda la población. |
| Existe acceso operativo | Pruebas de teclado y tecnologías pertinentes, con revisión humana cuando corresponda | Conformidad total deducida de un análisis automático. |
| Un movimiento conserva continuidad | Observación temporal e interrupciones representativas | Sensación en dispositivos no examinados. |

Playwright aconseja localizar elementos mediante contratos próximos a la experiencia y dispone de esperas y comprobaciones de acción. Sus trazas pueden conservar estados DOM, acciones y consola. Esto mejora el diagnóstico, pero un test que fuerza variables internas puede eludir la operación que afirma verificar. [FE39][FE41][FE43]

La comparación visual exige condiciones controladas: navegador, plataforma, fuentes, datos y estado influyen en los píxeles. Actualizar automáticamente la referencia para que el test pase puede eliminar justamente la señal buscada. [FE40]

Storybook permite construir estados reproducibles de componentes y ejecutar interacciones mediante stories. Es especialmente útil cuando un componente tiene variaciones sustantivas, pero una story aislada no demuestra continuidad entre rutas, autorización real ni comportamiento de una aplicación completa. [FE37]

Las comprobaciones automáticas de accesibilidad detectan parte de los problemas; la propia documentación de Playwright recomienda combinarlas con evaluación manual y pruebas inclusivas. No se hereda un certificado por obtener cero incidencias de axe. [FE42]

### Perfeccionamiento con término

Una intervención debe tener una relación que mejorar o un síntoma que resolver, un mecanismo o causa plausible, un cambio acotado y una observación que permita juzgarlo. Desarrollar una cualidad positiva no requiere inventar primero un defecto. Después de intervenir, comprobar la cualidad afectada y las relaciones cercanas con riesgo de regresión. Ampliar a toda la aplicación solo cuando aparezca una razón concreta.

Es razonable detener el refinamiento cuando las cualidades decisivas del encargo están materialmente sostenidas, los fallos relevantes están resueltos, los cambios recientes conservan lo ya conseguido y las limitaciones restantes están identificadas. No hace falta convertir cada preferencia en una nueva ronda de implementación.

## 14. Consecuencias para la arquitectura del motor

Este conocimiento favorece una especialización profunda de **sistemas y comportamiento de la realización**, conectada con el juicio de experiencia, forma y tiempo. Debe poder reconocer cuándo un defecto visible exige cambiar el modelo y cuándo una refactorización innecesaria amenaza una cualidad ya lograda.

La representación computacional merece profundidad recuperable dentro de esa competencia, con posible intervención especializada cuando la promesa depende de escenas, relaciones persistentes, cálculo parcial, inversión o modelos de incertidumbre. No necesita convertirse en requisito para todos los encargos.

Los adaptadores tecnológicos deben explicar posibilidades, restricciones y observación de cada herramienta. Su recuperación ha de seguir el proyecto y su versión; no debe existir una especialización distinta por cada dependencia. Un único agente puede utilizar estas formas de juicio y conservar la responsabilidad por el resultado. Delegar pruebas o un subsistema tiene valor si reduce una incertidumbre concreta y conserva contratos claros; no sustituye la integración.

## Referencias

Las fuentes primarias se consultaron mediante documentación y pasajes pertinentes, con el alcance registrado en [engineering-sources.json](../evidence/engineering-sources.json). La síntesis, los diagnósticos y los ejemplos son elaboración propia. No se ha instalado ni ejecutado material de terceros.

[P08-O]: https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/03-operations-state-and-continuity.md
[P08-C]: https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/04-representations-and-computation.md
[P08-A]: https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/05-shared-agency.md
[FE01]: https://react.dev/learn/choosing-the-state-structure
[FE02]: https://react.dev/learn/preserving-and-resetting-state
[FE04]: https://react.dev/reference/react/useTransition
[FE05]: https://nextjs.org/docs/app/guides/server-and-client-boundary
[FE07]: https://nextjs.org/docs/app/guides/data-security
[FE09]: https://developer.mozilla.org/en-US/docs/Web/API/History_API/Working_with_the_History_API
[FE10]: https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation
[FE11]: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit
[FE12]: https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events
[FE13]: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries
[FE14]: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Subgrid
[FE15]: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Logical_values_and_writing_modes
[FE16]: https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images
[FE19]: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
[FE20]: https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort
[FE22]: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl
[FE23]: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter
[FE24]: https://www.w3.org/International/questions/qa-html-dir.en.html
[FE25]: https://www.w3.org/International/questions/qa-site-conneg.en.html
[FE26]: https://web.dev/articles/optimize-inp
[FE27]: https://web.dev/articles/optimize-lcp
[FE28]: https://web.dev/articles/avoid-large-complex-layouts-and-layout-thrashing
[FE29]: https://web.dev/articles/content-visibility
[FE30]: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas
[FE31]: https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas
[FE35]: https://ui.shadcn.com/docs
[FE36]: https://www.radix-ui.com/primitives/docs/guides/composition
[FE37]: https://storybook.js.org/docs/writing-tests/interaction-testing
[FE39]: https://playwright.dev/docs/best-practices
[FE40]: https://playwright.dev/docs/test-snapshots
[FE41]: https://playwright.dev/docs/trace-viewer
[FE42]: https://playwright.dev/docs/accessibility-testing
[FE43]: https://playwright.dev/docs/locators
[FE44]: https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html
[FE45]: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html


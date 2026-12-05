---
name: valiris-movimiento-medios
description: "Realizar y perfeccionar movimiento, gesto, continuidad temporal, coreografía, sonido y medios audiovisuales en aplicaciones. Usar cuando el tiempo constituya una cualidad o una operación, al implementar animaciones interrumpibles, formas abiertas, acceso temporal, sincronización o al investigar ritmo, latencia, deformaciones y pérdidas de continuidad."
---

# Movimiento y medios temporales

Hacer que el tiempo conserve significado, control y carácter. Construir trayectorias, pausas, encuentros y respuestas con el material real; juzgar lo que ocurre al entrar, permanecer, interrumpir, volver o cambiar de referencia. No añadir movimiento porque exista la especialización: una realización quieta puede alcanzar plenamente su intención.

Trabajar con el agente activo sobre la misma aplicación. Leer la [orientación](../../shared/orientation.md) si aún no forma parte del contexto vigente; usar el [puente con Creative](../../shared/creative-bridge.md) para conservar relaciones, libertades y decisiones adoptadas. Resolver parámetros y técnica dentro del encargo; no exigir a Creative cada duración. Una limitación para escuchar o reproducir en el entorno limita la afirmación disponible, no demuestra que la obra deba perder sonido o movimiento.

## Dar forma temporal a una relación

### Separar acontecimiento y presentación

Distinguir recepción de entrada, cambio de estado, presentación del cambio y confirmación de consecuencia externa. Una pulsación puede recibir respuesta inmediata mientras el cálculo sigue pendiente. La curva de una barra sólo representa progreso cuantitativo si existe una magnitud que lo sustente. No asociar éxito a `animationend`, a una promesa `finished` o a un temporizador ornamental.

Mantener el estado semántico correcto aunque no se ejecute el efecto: preferencia reducida, pestaña suspendida, navegación interrumpida o animación cancelada. Al llegar una confirmación temprano, mostrarla sin esperar un montaje que ya no aporta; al llegar tarde, conservar pendiente veraz. Una pausa expresiva puede pertenecer a la obra; no usarla para ocultar error o retener un control práctico.

### Elegir qué debe permanecer continuo

Antes de elegir biblioteca, decidir qué continuidad importa: identidad del objeto, posición, velocidad, relación de escala, referencia temporal o correspondencia con el gesto. Conservar posición no garantiza conservar velocidad. Reiniciar un easing desde el valor actual evita un salto espacial y puede introducir una detención perceptible; para un movimiento que debe incorporar impulso, mantener velocidad y modelo físico pertinentes.

| Relación | Modelo útil | Condición de oficio |
|---|---|---|
| Acento de duración fijada | Interpolación con curva | Juzgar distancia, tamaño, pico de velocidad y llegada juntos. |
| Objeto que recibe nuevas fuerzas o gestos | Muelle físico | Mantener posición y velocidad al cambiar objetivo; no reiniciar desde reposo sin intención. |
| Liberación con impulso y límites | Inercia seguida de restricción o asentamiento | Separar trayectoria propuesta de posición semánticamente admitida. |
| Valor explorado mediante gesto o scroll | Función directa entrada→salida | Conservar dominio, límites y reversibilidad; el suavizado no debe falsear el valor editado. |
| Varias voces con pausas y encuentros | Partitura de relaciones | Modelar dependencias y permanencias; no sumar retrasos por índice sin límite. |

Usar parámetros como relaciones, no recetas. En un muelle ideal, `m·x″ + c·x′ + k·(x−objetivo)=0`; variar rigidez y amortiguación cambia rapidez, oscilación y asentamiento. Un rebote puede ser parte de juego o materia; puede perjudicar una lectura precisa. No declarar que una curva o una duración produce confianza, lujo o naturalidad universal.

### Construir interrupción, inversión y cancelación

La transición vigente puede dejar de serlo antes de terminar. Conservar referente, estado actual y nueva intención. Cancelar sólo las animaciones que controla este mecanismo; no borrar indiscriminadamente todas las de la página. Proteger los callbacks contra versiones superadas para que una salida antigua no oculte un objeto ya reabierto.

Para una interpolación interrumpible, tomar el valor presentado antes de retirar el efecto anterior, fijar el nuevo estado final y animar desde el valor actual. Esa técnica mantiene posición; si la velocidad importa, elegir retargeting físico u otra continuidad de derivadas. Para un gesto, conservar captura de puntero, cancelación y retorno con la semántica definida en interacción. Una liberación visual no autoriza adoptar un destino inválido.

Si una animación de salida mantiene un fantasma visual, retirar su interactividad y semántica duplicadas mientras el objeto real conserva la actividad. No dejar foco dentro de contenido oculto ni demorar una acción permitida hasta que termine un adorno. Probar inversión a mitad, repetición rápida y retirada de referente cuando puedan ocurrir en el producto. [Mecánica temporal](references/temporal-mechanics.md) desarrolla modelos y procedimientos implementables.

### Coreografiar relaciones de atención

Identificar qué necesita percibirse unido y qué puede tener independencia. Etiqueta y control suelen formar una unidad operativa; varias voces artísticas pueden sostener contrapunto. Un cambio de filtro puede necesitar resultados disponibles juntos para comparar. Escalonar cien filas introduce una espera acumulativa aunque cada retraso parezca pequeño.

Organizar llegada y permanencia por su papel: preparación, presencia, encuentro, suspensión, retirada o resto. No exigir un arco de clímax y resolución. Conservar el acceso a controles prácticos mientras una escena se desarrolla. Una portada exuberante puede mantener un gesto amplio y retirar movimientos que compiten con la lectura; un taller puede conservar continuidad espacial y omitir celebraciones repetidas. La corrección no debe convertir toda propuesta en sobriedad.

Si el conjunto parece nervioso, separar inicios competidores, aceleración, rebotes reiterados y falta de referencia. Si parece pesado, separar espera acumulada, distancia excesiva, entrada tardía de controles y coste de render. Cambiar todas las duraciones a la vez impide saber qué mejoró. Aislar una relación y después observar el conjunto.

### Desarrollar motivos, voces y formas abiertas

Un motivo puede ser una relación entre ataques, pausas, retornos y huellas. Conservar lo que debe reconocerse y decidir qué cambia de papel. Trasladar una figura a otra voz, sostener una ausencia o repetir literalmente en otro contexto son recursos distintos. Una genealogía común del código no demuestra parentesco sensible; variar más no produce mejor desarrollo.

**Aplicación de oficio.** En una publicación de «mareas», una figura se aproxima, retrocede y deja huella. Una segunda escena puede conservar aproximación y retirada en la tipografía, mientras la imagen queda quieta; una tercera mostrar sólo la huella y demorar la aparición del texto. Materializar esos encuentros y juzgar si la relación reaparece. Reutilizar un icono de ola en cada pantalla mantendría marca, pero no desarrollaría por sí solo esa temporalidad. La decisión final depende del resultado observado.

Para varias voces, trabajar encuentros concretos: una sostiene mientras otra cambia, una interrumpe, ambas coinciden o dejan de responderse. Dos loops independientes producen coincidencias, no necesariamente contrapunto logrado. No trasladar automáticamente distancia visual a pausa musical ni asumir que dos colores se separan como dos timbres. Juzgar el medio receptor.

Si orden, duración o participación permanecen abiertos, decidir las relaciones que deben sobrevivir a entrada tardía, prolongación y cambio durante una suspensión. Distinguir variantes generadas para fijar una secuencia de apertura que continúa durante el uso. Una regla puede admitir variaciones desiguales; no prometer belleza uniforme ni imponer suavidad o autonomía de cada capa. Conservar condiciones de entrada, persistencia y salida que eviten acumulación accidental sin borrar la apertura buscada. Ver [composición y medios](references/composition-and-media.md).

### Materializar layout sin deformar la relación

Antes de animar un cambio de disposición, conservar un anclaje significativo y la identidad del contenido. Una tarjeta que crece puede mantener su imagen y deformar texto o radios si todo escala junto. Elegir por elemento: transformar contenedor, mantener texto a escala, recortar, recolocar o revelar en otro momento. Probar contenido corto y largo: un caso favorable puede ocultar cambios bruscos de línea.

En una transición FLIP, medir estado inicial y final en el mismo sistema, aplicar transformación inversa y llevarla a identidad. No medir entre escrituras que fuercen layout repetido. Una transformación no cambia el flujo: comprobar colisiones y hit testing durante el efecto. El contenido debe permanecer operable donde el producto promete que lo está. Una captura de transición nativa y la transformación de elementos vivos tienen consecuencias diferentes; elegir por interacción requerida, soporte real y coste.

Para scroll, distinguir disparar una secuencia al entrar de vincular el progreso al desplazamiento. Si la escena depende de geometría, actualizar dominio tras carga de fuentes, medios, cambio de tamaño o contenido. Un suavizado que sigue avanzando después de detener scroll puede romper correspondencia. Mantener acceso a la representación desde enlaces, retorno y modalidad reducida; no introducir distancia artificial sin valor para el recorrido.

### Dar acceso al tiempo

Identificar qué hace el movimiento: localizar, explicar estado, conservar continuidad, permitir explorar o constituir materia artística. Si sólo localiza un objeto, una señal estática persistente puede sustituir desplazamiento amplio. Si el recorrido es la capacidad, ofrecer pausa, pasos, posición o comparación que mantengan esa exploración. Una imagen final no basta para una transformación intermedia que se necesita examinar.

Implementar movimiento reducido como una modalidad completa. Mostrar estados finales correctos, conservar controles, foco y referencias y eliminar dependencias de eventos de fin. No reducir todas las duraciones a una cifra mínima: eso puede conservar estímulo innecesario o acelerar una secuencia ilegible. La interfaz de un editor de animación puede reducir su propio movimiento mientras el material editado permanece bajo control.

Los criterios de WCAG tienen alcances distintos: 2.2.2 trata condiciones de movimiento y actualización automática; 2.3.3, AAA, animación de movimiento iniciada por interacción; 1.4.2 trata control de audio automático. No convertir una media query en certificación ni usar «es artístico» como excepción automática. Consultar condiciones en [composición y medios](references/composition-and-media.md); comprobar la modalidad alternativa materialmente.

### Trabajar sonido y audiovisual con su material

Tratar ataque, envolvente, timbre, dinámica, densidad y silencio como relaciones de composición. Un fundido sin clic puede ser correcto técnicamente y no conservar el carácter del encuentro. Al editar testimonios, mantener origen y decisiones locales: recortar todas las pausas puede borrar vacilación significativa. No adoptar parámetros de mastering ni volúmenes universales que el patrimonio no haya contrastado.

Elegir el reloj que gobierna el significado. Una anotación de vídeo sigue posición del medio, no milisegundos desde un clic. Audio necesita planificación con su reloj y respuesta a pausa/salto/reinicio; un `setTimeout` de interfaz no garantiza precisión sonora. Al cambiar una fuente o edición, reconstruir referencias de intervalos o reconocer invalidez: el mismo número de segundos puede señalar otro acontecimiento.

Separar archivo disponible, decodificación, reproducción solicitada, reproducción iniciada, salida capturada y escucha observada. Un `play()` resuelto o un AudioContext activo no acredita audición en la sesión. Conservar subtítulos/transcripción y control adecuados al material, sin prometer identidad tímbrica o estética entre modalidades. Si no se puede escuchar, entregar la realización técnica y declarar pendiente el juicio sonoro específico.

## Recursos y integración

| Necesidad concreta | Leer | Qué conserva |
|---|---|---|
| Elegir modelo, retargeting, gesto, layout, scroll o coste | [Mecánica temporal](references/temporal-mechanics.md) | RE-T01/T06; continuidad y estado RE-O02/O03/O06 |
| Motivo, contrapunto, forma abierta, audio, vídeo o acceso temporal | [Composición y medios](references/composition-and-media.md) | RE-T02–T06; decisiones artísticas y límites |
| API o biblioteca temporal en el stack real | [Adaptador temporal](../../adapters/motion.md) y [web nativa](../../adapters/native-web.md) | Versiones, capacidades y ejecución verificable |
| Foco, adopción, cancelación y vías de entrada | [Interacción y acceso](../valiris-interaccion-acceso/SKILL.md) | Semántica de la acción y operación completa |
| Evidencia temporal e instrumentación | [Observación](../../adapters/observation.md) | Qué se ejecutó y qué se observó |

Abrir unidades y condiciones mediante el [índice de patrimonio](../../shared/heritage-index.md). No cargar el corpus completo por rutina; leer la relación cuyo conocimiento puede cambiar la realización. Consultar ingeniería cuando identidad, planificación, recursos o carga causen el defecto, y realización visual cuando la transformación cambie composición y material.

## Observar y perfeccionar el resultado temporal

Ejecutar el pasaje relevante e interacciones que puedan cambiarlo; conservar revisión, estado inicial, configuración y medio de evidencia. Una captura estática sirve para una configuración. Un montaje de fotogramas sirve para comparar posiciones. Una serie de valores demuestra ciertas propiedades numéricas. Ninguno sustituye reproducción temporal observada para juzgar ritmo continuo, ni escucha para juzgar sonido. Una grabación generada pero no reproducida debe declararse como tal.

Correlacionar tirón, retraso o deformación con su causa plausible. Si una animación parece lenta, observar si tarda en empezar, recorre demasiado, espera a otra o pierde fotogramas. Si el audio llega tarde, separar planificación, decodificación, salida y desfase visual; no compensar a ciegas con un retraso CSS. Si desaparece la identidad al expandir, comprobar anclaje, recorte, texto y cambio de referente antes de tocar easing.

Intervenir sobre la causa, conservar la virtud y volver a examinar el encuentro afectado. Favorecer `transform` y `opacity` cuando permitan la materia buscada, sin atribuirles fluidez automática: capas grandes, filtros y carga del hilo también importan. Reducir trabajo fuera de vista y separar textura estática del movimiento puede conservar carácter con menos coste. No eliminar la dirección para mejorar una cifra.

Cerrar cuando la relación temporal pertinente esté realizada, sus condiciones decisivas funcionen y el juicio disponible corresponda al material observado. No añadir rondas que sólo cambien preferencias. Registrar límites concretos —grabación sin inspección continua, audio sin escucha, emulación sin dispositivo físico— y continuidad necesaria en el [soporte común](../../shared/continuity.md). Esta skill ofrece conocimiento y procedimientos; la ejecución, observación y persistencia dependen de capacidades efectivas del entorno.

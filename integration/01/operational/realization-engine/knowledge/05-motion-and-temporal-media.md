# Movimiento, temporalidad y medios

Estado: patrimonio aplicado nuevo, síntesis documental y ejemplos conceptuales. No se ha ejecutado ni observado una animación o pieza sonora como validación de este capítulo. Consulta: 3 de diciembre de 2026. Las referencias del final identifican los pasajes técnicos consultados; sus APIs deben contrastarse con el entorno de la aplicación concreta.

Este desarrollo amplía [RE-T01–T06](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/02-time-sound-and-expressive-development.md), especialmente su distinción entre tiempo semántico, expresión y acceso. Su objeto es decidir, realizar, observar y corregir relaciones temporales. Las duraciones y los muelles son medios para ello.

## 1. Separar cuatro hechos temporales

En una operación interactiva conviene reconocer: recepción de la entrada, cambio de estado, presentación del cambio y confirmación de una consecuencia externa. Pueden coincidir, pero no son intercambiables. Un botón puede reconocer la pulsación antes de que el servidor acepte una reserva. La presentación puede completar su recorrido después de esa aceptación; su final no crea la reserva. Esta separación prolonga RE-T01 y RE-O03 en una decisión de implementación: la animación no debe ser la única autoridad del estado de negocio.

**Aplicación.** En una compra, definir qué significa cada señal antes de elegir su curva: contacto recibido, solicitud pendiente, pedido confirmado o rechazo. Cuando la confirmación llega pronto, una transición puede terminar limpiamente sin retener la información para satisfacer un cronómetro. Cuando llega tarde, mantener un estado pendiente veraz. La animación de una barra sólo representa progreso cuantitativo si existe una magnitud que lo justifique.

**Diagnóstico.** Si aparece éxito antes del fallo remoto, revisar primero quién emite la señal; cambiar colores o duración no resuelve la causalidad. Si el mismo control permite duplicar solicitudes mientras sale, revisar idempotencia, estado de interacción y permisos. Si la interfaz ignora una entrada durante un movimiento ornamental, comprobar si el bloqueo pertenece a la operación o sólo al montaje.

**Contraejemplo.** Un instrumento artístico puede hacer del transcurso una parte sustantiva de la actividad. El objetivo no es eliminar su duración. Hace falta distinguir la espera elegida por la experiencia del retraso accidental de una respuesta práctica. Una revelación narrativa puede tener ritmo propio y, aun así, ofrecer acceso al control o a una salida.

## 2. Elegir un modelo temporal por lo que debe conservar

| Modelo | Es adecuado cuando | Conocimiento que debe guiarlo | Fallo característico |
|---|---|---|---|
| Interpolación con duración y curva | Interesa un intervalo fijado o coordinar un acento con otro acontecimiento | Relacionar distancia, tamaño, duración, velocidad máxima y llegada | Usar la misma duración para un desplazamiento mínimo y un cambio de superficie completa sin volver a juzgar |
| Muelle físico | La continuación debe incorporar velocidad de gesto o de movimiento anterior | Ajustar rigidez, amortiguación y masa en conjunto; comprobar asentamiento e interrupción | Reiniciar desde reposo y producir un quiebre al invertir el gesto |
| Inercia y restricciones | Una liberación conserva impulso y encuentra límites o posiciones admisibles | Separar desplazamiento libre, colisión, ajuste y compromiso semántico | Que un rebote aparente una operación aceptada aunque el objeto vuelva a su origen |
| Relación directa con desplazamiento o gesto | El progreso pertenece a una entrada continua | Definir dominio, límites y reversibilidad de la función entrada→resultado | Añadir suavizado que aleja la representación del valor que se está editando |
| Secuencia o partitura | Importan preparación, simultaneidad, pausa y encuentro entre varias líneas | Coordinar acontecimientos con dependencias explícitas | Encadenar retrasos independientes que se desincronizan cuando cambia el contenido |

Motion documenta interpolaciones, muelles e inercia, y distingue muelles físicos de variantes gobernadas por duración. La velocidad entrante no participa del mismo modo en todas ellas. Esa diferencia es operativa: una API con la palabra *spring* no basta para justificar continuidad física. [M01]

Los parámetros expresan relaciones. En el modelo lineal ideal `m·x'' + c·x' + k·(x−objetivo)=0`, la razón de amortiguamiento `c/(2√(km))` ayuda a comprender por qué variar sólo una cifra puede cambiar a la vez rapidez y oscilación. Es una explicación mecánica, no una recomendación estética de amortiguamiento crítico para todo. Un rebote puede expresar juego; una llegada sin rebote puede servir a precisión o solemnidad. El juicio final pertenece al movimiento observado en su contexto.

**Ejemplo de referencia contextual.** Carbon propone, dentro de su lenguaje, 70 ms para ciertas microinteracciones, 150 ms para expansiones pequeñas y 240 ms para otras comunicaciones. También relaciona duración con recorrido y escala. Son referencias útiles para iniciar un ajuste de ese sistema, no límites perceptivos universales. Su preferencia por ciertas aceleraciones no excluye movimiento lineal cuando éste representa un reloj, una velocidad constante o una decisión artística. [M02]

## 3. La interrupción forma parte del movimiento

Una transición se especifica también por lo que ocurre cuando deja de ser la transición vigente. Reconocer el objeto estable, el valor actual, la nueva intención y la autoridad para comprometer un cambio. En una superficie arrastrable, separar estado transitorio del gesto de la posición aceptada por el modelo; al cancelar, decidir qué estado se conserva. Al llegar una actualización remota, no reemplazar inadvertidamente el objeto que el gesto aún controla.

**Procedimiento contextual.** Para un panel que puede abrirse y cerrarse repetidamente: observar una apertura completa; invertir antes de terminar; repetir con contenido más alto; cerrar desde teclado; revisar el foco cuando acaba o se interrumpe la salida. No son cinco pruebas obligatorias para toda animación: son condiciones distintas que pueden invalidar la promesa de ese panel.

El mecanismo de captura de puntero permite seguir recibiendo eventos al salir del objetivo. Deben contemplarse también `pointercancel` y liberación de captura. `touch-action` determina qué gestos conserva el navegador; desactivar indiscriminadamente su comportamiento puede suprimir una forma de desplazarse o ampliar. Escogerlo por la superficie que realmente necesita arbitrar el gesto. [M03]

**Ejemplo conceptual.** En un tablero de mezclas, arrastrar una fuente entre regiones modifica una preescucha. La liberación puede adoptar la posición, mientras cancelar restaura el valor previo. Una alternativa de teclado debe permitir recorrer posiciones relevantes y comparar, no sólo saltar al destino final. Si la preescucha requiere tiempo para renderizar, etiquetar la versión audible y evitar que una respuesta antigua reemplace la más reciente. Aquí movimiento, estado asíncrono y oficio sonoro son un mismo problema de realización con responsabilidades diferenciadas.

## 4. Coreografiar relaciones de atención

La coreografía puede hacer explícito qué permanece y qué cambia. Antes de escalonar todo, identificar las unidades que necesitan ser percibidas juntas. Una etiqueta y su control pueden constituir una unidad; una sucesión de filas puede necesitar estar disponible inmediatamente para comparar. Un retraso por elemento que funciona en cuatro tarjetas puede convertir una lista larga en una espera sin propósito.

Distinguir sincronía funcional de sincronía expresiva. La aparición del resultado y el anuncio de estado deben referirse a la misma operación; dos voces artísticas pueden, en cambio, cultivar desfase. Ni una plantilla de *stagger* ni mover todo a la vez decide esa relación. Esta es la ampliación operativa de RE-T04: las dependencias se modelan antes de convertirse en retrasos.

**Diagnóstico diferencial.** Si el conjunto parece nervioso, puede haber demasiados inicios competidores, aceleraciones excesivas, pequeños rebotes repetidos o un objetivo de atención indefinido. Si parece pesado, puede haber espera acumulada, entrada tardía de controles, distancia innecesaria o un problema de rendimiento. Reducir todas las duraciones no discrimina esas causas. Aislar una relación y comprobar el conjunto después de corregirla.

**Perfeccionamiento con conservación.** Una portada exuberante puede conservar un gran gesto inicial y reducir sólo los movimientos que compiten con la lectura. Una herramienta técnica puede conservar una transición de continuidad espacial y eliminar la celebración de cada filtro. Un trabajo contemplativo puede mantener pausas largas; sus controles prácticos siguen necesitando respuesta comprensible. Estos son juicios situados, no predicciones de emoción de la audiencia.

### 4.1. Desarrollar motivos, voces y formas abiertas

Un motivo temporal puede ser una relación entre ataques, pausas, trayectorias y retornos; no necesita coincidir con un objeto gráfico. Su desarrollo exige decidir qué reconocimiento interesa conservar y qué transformación debe adquirir peso. Mantener el nombre del archivo o derivar todas las variantes de una misma función demuestra parentesco técnico, no continuidad sensible. Tampoco variar más produce necesariamente un desarrollo mejor: una repetición literal puede adquirir fuerza por insistencia, distancia o ausencia intermedia. Esta distinción procede de [RE-T03](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/02-time-sound-and-expressive-development.md#re-t03).

**Ejemplo conceptual: «Arena de papel».** Una publicación interactiva sobre un campeonato ficticio de lucha libre combina tipografía desbordante, siluetas y fragmentos de declaraciones. Su motivo inicial consiste en dos contracciones breves, una suspensión y una expansión lateral del nombre de un personaje. En otro pasaje, el nombre permanece quieto y la misma relación temporal pasa a las bandas que lo rodean. En un tercero, se retiene la suspensión y se omite la expansión. Estas decisiones proponen continuidad, transferencia y expectativa interrumpida; habrá que examinar su manifestación para saber si el parentesco buscado se sostiene. Añadir el mismo rebote a todos los controles sólo extendería un efecto.

**Recontextualizar sin transformar el motivo.** La misma entrada tipográfica puede aparecer junto a una silueta expansiva y, más tarde, sobre el espacio que esa silueta ha abandonado. El motivo conserva su ejecución, pero cambia su relación con presencia y ausencia. La corrección pertinente podría estar en la duración del vacío, la persistencia del texto anterior o el tamaño de la figura, aunque la curva del motivo no cambie. Atribuirle una emoción estable, separada del montaje, impediría trabajar precisamente esa diferencia. El ejemplo plantea una posibilidad expresiva, no una respuesta empírica del público.

**Componer encuentros.** La silueta puede sostener una acción mientras los textos alternan intervenciones; una aparición verbal puede coincidir con una detención y otras pasar sin respuesta visual. La sincronía agrupa acontecimientos, el contrapunto trabaja la continuidad y las relaciones de varias voces, y la independencia deja márgenes de desarrollo propio. Son posibilidades de composición, no grados de calidad. Para este pasaje serviría una partitura breve que marque entradas, permanencias y encuentros elegidos: qué coincide, qué continúa y qué queda suspendido. No hace falta convertir cada fotograma en instrucción. Dos bucles con periodos distintos generan encuentros, pero no garantizan que éstos sostengan la dirección; sincronizar cada palabra con cada golpe gráfico puede borrar una independencia buscada. [RE-T04](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/02-time-sound-and-expressive-development.md#re-t04)

**Mantener apertura con carácter.** Si la persona puede entrar por cualquier personaje, prolongar una declaración o interrumpir una escena, el montaje no puede presuponer inadvertidamente un recorrido único. Se pueden conservar contrastes entre voces y permitir que cambien coincidencias, orden y duración; también admitir cortes abruptos si pertenecen a la propuesta. Conviene distinguir las variantes generadas para seleccionar una secuencia fija de una apertura que permanece durante la experiencia. En «Arena de papel», examinar una entrada tardía, una permanencia larga y un cambio durante la suspensión permitiría preguntar si la libertad produce relaciones valiosas o destruye el motivo sin intención. No se exige que toda combinación sea equivalente ni que cada línea funcione aislada. [RE-T05](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/02-time-sound-and-expressive-development.md#re-t05)

**Diagnóstico diferencial.** Si las reapariciones parecen inconexas, separar pérdida del rasgo reconocible, intervalo excesivo para este montaje, competencia de otra voz y cambio de contexto deliberado. Si parecen mecánicas, ensayar otro papel para el mismo material antes de multiplicar variaciones. Si las líneas se estorban, observar un encuentro concreto: bajar toda la intensidad puede eliminar la exuberancia sin resolverlo. Si la forma abierta deriva hacia acumulación indistinta, revisar condiciones de entrada, persistencia y salida; un reinicio periódico arbitrario puede ocultar la deriva y romper continuidades valiosas.

Estas correcciones requieren observar pasajes y encuentros concretos, incluidos los que nacen de la interacción. Una partitura permite razonar relaciones; una captura acredita una configuración; ninguna demuestra por sí sola el desarrollo temporal. La identidad puede buscarse, disolverse o reaparecer según la dirección concebida. Realization trabaja esa decisión en el material y plantea explícitamente cualquier cambio sustancial de intención. Las alternativas de acceso pueden conservar operaciones, posiciones o comparaciones sin prometer una experiencia sensible idéntica.

## 5. Materializar cambios de disposición

Cuando un objeto cambia de tamaño o lugar, mantener identidad visual exige más que interpolar sus bordes. Importan recorte, texto interior, radios, sombras, escala de imagen y posición de anclaje. Una tarjeta que crece hasta convertirse en artículo puede conservar su referente y, a la vez, deformar la tipografía durante la transición.

Motion realiza sus animaciones de disposición mediante transformaciones y documenta correcciones para distorsiones de hijos y bordes, además de casos que requieren contexto de scroll o contenedor fijo. Esto sirve para localizar causas técnicas de una deformación; no garantiza calidad ni compatibilidad de una implementación particular. [M04]

**Aplicación.** Decidir si el contenido debe escalar, recolocarse, recortarse o aparecer después de la transformación del contenedor. Conservar un anclaje significativo —por ejemplo, la imagen seleccionada— puede ser más importante que mantener equivalencia geométrica de todos los elementos. Probar con título corto y largo: una altura de ejemplo favorable puede ocultar un cambio brusco de líneas.

La API nativa View Transition y una biblioteca que transforma elementos vivos tienen mecanismos diferentes. MDN documenta transiciones entre estados y documentos, estados de preparación/finalización y posibilidad de omitirlas. La comparación debe hacerse contra las capacidades presentes del navegador: no se adopta sin contraste una tabla de ventajas de un proveedor, particularmente cuando ya existen desarrollos como transiciones acotadas a elementos. [M05]

**Regla de elección.** Preferir el mecanismo que conserva la interacción, el coste y la continuidad requeridos con menos complejidad real. Para una transición de navegación, una API nativa puede ser suficiente. Para un objeto que responde continuamente al gesto, exigir comportamiento durante interrupciones. Para una página estable, quizá no haga falta una biblioteca temporal.

## 6. Vincular una escena al desplazamiento sin perder su dominio

Motion diferencia una animación que se dispara al entrar en una zona de otra cuyo valor está ligado a la posición del desplazamiento. La diferencia no es sólo de API: en el segundo caso, retroceder modifica el estado temporal; en el primero, puede limitarse a activar una secuencia. [M06]

**Aplicación.** En una explicación de un mecanismo, nombrar la relación entre posición de lectura y estado de la representación. Conservarla al cambiar de altura el texto, al cargar una fuente, al girar el dispositivo o al saltar mediante un enlace. Calcular el dominio después de que existan dimensiones pertinentes y actualizarlo cuando éstas cambien. Si no puede garantizarse continuidad, ofrecer el contenido en una forma operable estable y tratar la coreografía como mejora.

**Diagnóstico.** Una escena que se precipita puede tener un tramo de scroll demasiado corto, una medición anterior a la carga de medios o un suavizado que sigue llegando cuando la persona ya se detuvo. Una escena bloqueada puede depender de un contenedor distinto del que se desplaza. Inspeccionar esas causas antes de añadir más efectos. Una larga distancia artificial de scroll puede dar tiempo al montaje y empeorar la navegación; su coste debe pertenecer a la experiencia elegida.

**Contraejemplo.** No toda lectura necesita una escena vinculada al scroll. En una tabla densa, mantener encabezados y orientación puede aportar más que convertir el desplazamiento en espectáculo. En una obra cuyo objeto sea recorrer transformaciones, esa relación puede ser constitutiva y merece una alternativa que conserve exploración, no sólo una imagen final.

## 7. Acceso temporal: preservar significado y control

Antes de sustituir una animación, identificar su función: estado, continuidad, localización, exploración o materia artística. Si indica dónde quedó un objeto, una señal estática persistente puede conservar información al retirar un desplazamiento amplio. Si el recorrido mismo es el objeto, ofrecer pausa, pasos, posición o comparación puede preservar parte de la actividad. No se promete equivalencia estética entre modalidades distintas.

WCAG 2.2 distingue tres condiciones relevantes. El criterio 2.3.3, de nivel AAA, trata la posibilidad de desactivar animación de movimiento iniciada por interacción, con excepción de la esencial. El 2.2.2, nivel A, tiene condiciones específicas para movimiento automático de más de cinco segundos y para actualización automática; esta última no comparte sin más el umbral temporal. El 1.4.2, nivel A, establece control independiente para audio automático de más de tres segundos. Los documentos *Understanding* explican los criterios y no son por sí mismos la norma de conformidad. [M07–M09]

El ajuste de movimiento reducido no equivale a pasar una auditoría. Motion ofrece una política global y una lectura de preferencia que permiten adaptar el comportamiento; hacen falta decisiones para aquello que una desactivación automática no sustituye. Revisar también medios, CSS y elementos que no pasan por esa biblioteca. [M10]

**Ejemplo conceptual.** En un catálogo, un producto seleccionado se transforma en su detalle. La modalidad reducida puede mostrar directamente el detalle con título y contexto de origen, conservando retorno y foco. En un laboratorio de animación, el movimiento que se edita puede ser esencial, pero su reproducción debe mantenerse bajo control y las animaciones de interfaz pueden reducirse. El argumento de que la marca es expresiva no convierte cada movimiento ornamental en esencial.

**Perfeccionamiento.** Revisar la modalidad alternativa como realización con intención propia: disposición, continuidad, estados, controles y lectura. Quitar toda animación mediante una regla global y dar por terminada la tarea puede dejar contenido oculto, eventos de finalización ausentes o un estado ambiguo. La semántica debe sobrevivir incluso cuando un efecto no se ejecuta.

## 8. Rendimiento que conserve la cualidad

Comenzar por el defecto observado: tirones, retraso entre gesto y respuesta, exceso de repintado, pérdida de resolución, pausas al cargar o consumo continuo sin necesidad. Un promedio puede ocultar un bloqueo breve precisamente en el punto de contacto. Relacionar el acontecimiento perceptible con una traza y condiciones de dispositivo, contenido y carga.

La guía de web.dev recomienda favorecer `transform` y `opacity` cuando permiten el efecto deseado, comprobar las fases de render y usar `will-change` con moderación. Es una heurística de ingeniería: una transformación con una superficie enorme, sombras o contenido complejo puede seguir costando, y la necesidad artística puede justificar otras propiedades. No se deriva que añadir GPU o capas garantice fluidez. [M11]

**Ejemplo conceptual.** Un fondo granuloso repinta toda la pantalla en cada movimiento de puntero. Posibles intervenciones: separar textura estática del elemento móvil, reducir resolución de una capa imperceptible a su escala real, actualizar sólo donde cambia o evitar trabajo fuera de vista. Elegir la que conserve el grano, la profundidad y la respuesta deseados. Eliminar toda textura resuelve coste a costa de la visión; tampoco se justifica conservar un coste desproporcionado si una técnica equivalente funciona.

**Verificación pertinente.** Registrar la interacción que falla, comparar condiciones equivalentes y volver a observar el material completo. Una emulación de CPU ayuda a reproducir una limitación; no reproduce automáticamente GPU, pantalla, térmica o latencia de un dispositivo físico. Chrome DevTools documenta investigación de rendimiento en ejecución; su tutorial fija una versión de interfaz y no garantiza que cada control siga en el mismo sitio. [M12]

## 9. Sonido y sincronía audiovisual

El sonido necesita oficio propio: ataque, envolvente, timbre, dinámica, densidad, silencio y relación entre capas. Este capítulo no prescribe parámetros de mastering ni volúmenes universales. Una variación medida de nivel no demuestra presencia, carácter ni inteligibilidad. Una captura de forma de onda no acredita escucha. Se mantienen los límites de RE-T02 y del expediente S025.

**Aplicación sonora conceptual.** En una herramienta de comparación, mantener intervalos y referencias al cambiar de versión. Un corte que elimina una respiración puede alterar la lectura del testimonio; conservar una cola puede ser parte de una dirección musical. Registrar qué se transformó y qué se escuchó, sin confundir la misma duración numérica con el mismo acontecimiento.

La temporización de audio no debe depender exclusivamente de que el hilo principal despierte a tiempo. El método documentado por Chris Wilson combina planificación anticipada y el reloj de audio; una ventana mayor resiste retrasos del hilo y también demora cambios que afectan a eventos ya planificados. Sus 100 ms de horizonte y 25 ms de consulta son un punto de partida del ejemplo, no un estándar de latencia. [M13] MDN desarrolla carga, decodificación, cola de eventos y actualización visual, y contempla reanudar un contexto suspendido ante una acción de reproducción. [M14]

**Decisión de realización.** Elegir qué reloj gobierna el significado. En vídeo, una anotación corresponde a la posición del medio, no al tiempo transcurrido desde un clic. `requestVideoFrameCallback()` expone información de presentación útil para sincronización e inspección; sus callbacks no convierten una grabación en medición perfecta de lo que percibe la persona. [M15] En una experiencia generativa, identificar qué puede cambiar inmediatamente, qué ya se programó y cómo se resuelve pausa, salto y reinicio.

**Diagnóstico diferencial.** Un golpe audible tardío puede proceder de planificación, decodificación, salida de audio o interacción; una marca visual desfasada puede proceder del reloj elegido o de repintado. Cambiar sólo el retraso de CSS puede compensar una condición y empeorar otra. Separar causas, medir donde sea posible y escuchar el resultado en condiciones pertinentes. El soporte futuro deberá permitir reproducción y observación sonora; si el agente sólo recibe texto o imágenes, esa parte del juicio queda explícitamente pendiente.

## 10. Saber qué se ha observado

| Pregunta | Evidencia adecuada | Evidencia insuficiente por sí sola |
|---|---|---|
| ¿La jerarquía se conserva al final? | Captura final en superficie y estado identificados | Código que declara tamaños |
| ¿El recorrido es continuo y tiene el ritmo buscado? | Reproducción continua o registro temporal que se haya observado, con contexto | Montaje de fotogramas |
| ¿Responde a una interrupción? | Secuencia ejecutada de entrada, inversión/cancelación y resultado | Vídeo de un recorrido sin interrupción |
| ¿Se mantiene el foco y el estado? | Inspección y aserciones de la secuencia operativa pertinente | Buena apariencia de la salida |
| ¿Hay tirones y qué los causa? | Observación temporal más instrumentación correlacionada | Tiempo total de un test o una captura estática |
| ¿El sonido tiene la relación deseada? | Escucha de versión/fragmento identificado y, cuando haga falta, medición | Forma de onda, partitura o archivo existente |

Hay una diferencia concreta entre las vías de captura de Playwright: `page.screenshot()` permite animaciones por defecto, mientras `toHaveScreenshot()` las desactiva por defecto; la documentación describe además el avance de animaciones finitas hasta su final. Una regresión estable puede por ello saltarse precisamente el movimiento que interesa. [M16–M17] Las trazas conservan acciones y estados, útiles para investigar; su película de muestras no se presenta como inspección continua perfecta. [M18]

**Criterio de suficiencia.** Cerrar cuando la relación temporal relevante está realizada y observada con el medio adecuado, sus condiciones decisivas funcionan y una intervención adicional no promete una mejora proporcional sin dañar lo conseguido. Si falta observación sonora o un dispositivo determinante, delimitar la afirmación y el pendiente. No imponer un número fijo de rondas ni fingir que todas las combinaciones posibles se han examinado.

## Fuentes y alcance

Todas consultadas el 03-12-2026. Las menciones a bibliotecas describen la documentación recuperada, no una instalación verificada. Las recomendaciones y los ejemplos que no son requisitos normativos son síntesis de oficio o propuestas de VALIRIS.

- **M01** · [Motion — Transitions](https://motion.dev/docs/react-transitions), secciones de tipos, muelles, velocidad y parámetros.
- **M02** · [IBM Carbon — Motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview), estilo, curvas y duración; valores propios del sistema, no leyes generales.
- **M03** · [MDN — Pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events), captura, cancelación y `touch-action`.
- **M04** · [Motion — Layout animations](https://motion.dev/docs/react-layout-animations), mecanismo, deformación, scroll y limitaciones.
- **M05** · [MDN — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API), conceptos, interfaces y transiciones acotadas.
- **M06** · [Motion — Scroll animations](https://motion.dev/docs/react-scroll-animations), distinción entre disparo y vínculo continuo.
- **M07** · [W3C — Understanding 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html), explicación del criterio AAA; [norma WCAG 2.2](https://www.w3.org/TR/WCAG22/#animation-from-interactions).
- **M08** · [W3C — Understanding 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html), condiciones de movimiento y actualización automática.
- **M09** · [W3C — Understanding 1.4.2](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html), audio automático y control independiente.
- **M10** · [Motion — Accessibility](https://motion.dev/docs/react-accessibility), política global y adaptación de preferencias.
- **M11** · [web.dev — High-performance CSS animations](https://web.dev/articles/animations-guide), fases de render, diagnóstico y capas.
- **M12** · [Chrome DevTools — Analyze runtime performance](https://developer.chrome.com/docs/devtools/performance), instrumentación; tutorial con versión declarada.
- **M13** · [Chris Wilson — A tale of two clocks](https://web.dev/articles/audio-scheduling), mecanismo de planificación y compromiso entre resiliencia y respuesta; artículo histórico, no prueba actual de un producto.
- **M14** · [MDN — Creating and sequencing audio](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Advanced_techniques), secuenciación, decodificación y reloj.
- **M15** · [MDN — requestVideoFrameCallback](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestVideoFrameCallback), timestamps y límites de observación.
- **M16** · [Playwright — Page screenshot](https://playwright.dev/docs/api/class-page#page-screenshot), opciones de captura.
- **M17** · [Playwright — PageAssertions](https://playwright.dev/docs/api/class-pageassertions#page-assertions-to-have-screenshot-1), estabilización y animaciones desactivadas por defecto.
- **M18** · [Playwright — Trace viewer](https://playwright.dev/docs/trace-viewer), acciones, snapshots y película de muestras.

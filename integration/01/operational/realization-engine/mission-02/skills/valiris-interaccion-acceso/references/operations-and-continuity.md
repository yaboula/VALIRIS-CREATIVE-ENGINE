# Operaciones, estado y continuidad material

Recurso de oficio para construir la relación entre intención, efecto, representación y continuación. Elaboración de Misión 2 desde RE-O01–O08, RE-A01–A05 y el capítulo aplicado 02. Los ejemplos de este documento son modelos originales de construcción; su presencia no acredita que un producto que los copie esté probado.

## Contenido

- [Describir una operación con sus consecuencias](#describir-una-operación-con-sus-consecuencias)
- [Un vínculo, tres vías de entrada](#un-vínculo-tres-vías-de-entrada)
- [Pendiente, fallo y respuestas fuera de orden](#pendiente-fallo-y-respuestas-fuera-de-orden)
- [Recuperación sin destruir trabajo posterior](#recuperación-sin-destruir-trabajo-posterior)
- [Ámbitos, vistas y transferencias](#ámbitos-vistas-y-transferencias)
- [Reglas mantenidas y exploración continua](#reglas-mantenidas-y-exploración-continua)
- [Oportunidades, memoria y recomposición](#oportunidades-memoria-y-recomposición)
- [Agencia compartida con referencias vigentes](#agencia-compartida-con-referencias-vigentes)
- [Investigar una deficiencia concreta](#investigar-una-deficiencia-concreta)

## Describir una operación con sus consecuencias

Trabajar con una frase suficiente para el objeto. «Mover la pieza A a la sala B» contiene más realidad que «ejecutar drag-and-drop». Determinar qué es A, qué significa estar en B, si la pertenencia anterior termina, qué restricciones se comprueban y cuándo ocurre el cambio. Elegir detalles técnicos después de entender esas relaciones.

En una operación compleja, mantener un pequeño registro de transiciones que guíe implementación y prueba. No rellenar estados que el producto no tiene. Para una edición con publicación remota:

| Acontecimiento | Realidad que cambia | Realidad que se conserva | Manifestación y siguiente acción |
|---|---|---|---|
| Editar localmente | Borrador y su revisión | Versión publicada | Diferencia visible; poder continuar o publicar. |
| Solicitar publicación | Solicitud vinculada a una revisión | Borrador y publicación anteriores | Pendiente; impedir duplicado si la operación no es idempotente. |
| Confirmación de esa revisión | Versión publicada confirmada | Ediciones locales posteriores, si las hay | «Publicado r7; hay cambios posteriores» cuando sea cierto. |
| Rechazo de esa revisión | Estado de solicitud | Trabajo local | Motivo conocido, alcance y opción realmente disponible. |
| Respuesta de solicitud superada | Registro de aquella solicitud | Intención actual | No reemplazar el borrador ni atribuir éxito a la nueva revisión. |

Un booleano `saved` pierde qué se guardó y dónde. Usar revisiones o identidad de solicitud cuando esa diferencia exista. Si el producto es sólo local, no inventar un servidor: nombrar persistencia local y sus condiciones. Guardar en memoria y guardar tras recarga son promesas distintas.

**Hacer visible la diferencia sin cargar la interfaz.** El estado principal puede seguir siendo la obra. Situar una señal de borrador en el ámbito editado; el estado de conexión pertenece a su canal, no al título de la pieza. Cuando una respuesta reclama decisión, mantener acceso a sus detalles. Reservar la alerta intrusiva para lo que justifique interrumpir. Una incidencia importante puede necesitar persistencia sin necesitar un modal.

## Un vínculo, tres vías de entrada

### Relación a conservar

Un atlas permite unir dos fragmentos distintos mediante un vínculo dirigido. El enlace es una entidad con identidad, origen y destino. En este ejemplo no se permiten enlaces duplicados; la restricción pertenece al caso, no a toda interfaz de nodos. Las tres modalidades deben construir la misma entidad y cumplir las mismas condiciones.

Diseñar primero la orden. El siguiente núcleo es una función pura de ejemplo, independiente del DOM. `commandId` debe identificar un intento, no cada evento de movimiento. La validación de autoridad remota, cuando exista, sigue siendo responsabilidad del sistema real.

```js
function connect(state, command) {
  const { commandId, fromId, toId, expectedRevision } = command;
  if (![commandId, fromId, toId].every(value => typeof value === "string" && value.length)) {
    return { state, kind: "invalid", reason: "Falta identidad de la operación" };
  }
  const prior = state.links.find(link => link.commandId === commandId);
  if (prior) {
    return prior.fromId === fromId && prior.toId === toId
      ? { state, kind: "already-applied", link: prior }
      : { state, kind: "invalid", reason: "La identidad pertenece a otra operación" };
  }
  if (expectedRevision !== state.revision) {
    return { state, kind: "stale", reason: "La referencia cambió" };
  }
  const from = state.fragments.find(item => item.id === fromId);
  const to = state.fragments.find(item => item.id === toId);
  if (!from || !to) return { state, kind: "invalid", reason: "Falta un fragmento" };
  if (fromId === toId) return { state, kind: "invalid", reason: "Elegir otro fragmento" };
  if (state.links.some(link => link.fromId === fromId && link.toId === toId)) {
    return { state, kind: "invalid", reason: "El vínculo ya existe" };
  }
  const link = { id: commandId, commandId, fromId, toId };
  return {
    kind: "connected", link,
    state: { ...state, revision: state.revision + 1, links: [...state.links, link] }
  };
}
```

Mantener aparte el estado de interacción: `idle`, `choosingTarget` o `dragging`, con `fromId`, revisión de partida y destino provisional si existe. Ese estado no es todavía un vínculo. No almacenar una línea de cada `pointermove` en la historia de enlaces.

| Entrada | Preparación | Adopción | Cancelación |
|---|---|---|---|
| Arrastre | Capturar origen y puntero; trazar línea provisional | Soltar sobre destino válido llama a `connect` | `pointercancel`, Escape o salida que el producto defina retiran la previsualización. |
| Dos activaciones | Botón del origen prepara; conservar su nombre visible | Botón del destino llama a la misma `connect` | «Cancelar vínculo» permanece disponible; no requiere arrastrar. |
| Teclado | Activar origen con el comportamiento del botón; recorrer destinos operables | Activar destino llama a la misma `connect` | Escape si se documenta y no colisiona; botón de cancelación accesible. |

La captura de puntero cambia a quién llegan eventos; no identifica el destino bajo el puntero. Resolver el hit testing por geometría vigente o por el elemento bajo coordenadas, sin confundirlo con `event.target` mientras hay captura. Si la línea provisional tapa los destinos, darle un comportamiento que no intercepte hit testing. Con zoom o scroll, usar el mismo sistema de coordenadas al medir y representar; convertir explícitamente al espacio local del lienzo.

Al llegar `stale`, reconstruir si ambos referentes siguen válidos y presentar lo que cambió; no reintentar a ciegas con la revisión nueva si cambió el significado. Una revisión global puede invalidar demasiado: en un atlas grande, llevar versión por entidad o por relación pertinente puede conservar más continuidad. Elegir granularidad por conflicto real, sin fingir que un contador resuelve todos los cambios semánticos.

### Materialización del feedback

Durante preparación, conservar un identificador de origen junto a la línea y un estado visual distinto del enlace confirmado. Hacer perceptibles destinos admitidos y el motivo de un destino no admisible cuando sea útil. Tras confirmar, nombrar ambos extremos, añadir el vínculo al modelo y mantener una representación accesible que permita recorrerlo y retirarlo. Si la confirmación no exige cambiar de ámbito, no secuestrar el foco para anunciarla.

El foco puede continuar en el destino y la selección quedarse en el nuevo vínculo si esa es la siguiente actividad; deben ser señales distintas. Una única clase `.active` para todo dificulta expresar esa diferencia. Preferir atributos y estilos que correspondan a relaciones explícitas (`data-origin`, `aria-selected` cuando el patrón lo admita, `:focus-visible`), sin añadir roles inapropiados sólo para conseguir selectores.

### Comprobación que discrimina errores

Ejecutar un vínculo con cada modalidad desde datos equivalentes y comparar origen, destino y restricciones en el modelo; inspeccionar además cómo se reconoce y continúa. Probar cancelación tras abandonar el área y una referencia retirada durante preparación si ese acontecimiento puede ocurrir. Confirmar que no queda línea huérfana ni enlace falso. Esa prueba examina la operación; la facilidad de descubrirla para alguien nuevo requiere otra evidencia.

## Pendiente, fallo y respuestas fuera de orden

Evitar que una respuesta cambie un objeto por posición. Una consulta que empezó sobre A puede terminar después de seleccionar B. La identidad de la solicitud debe conservar A y su alcance; la pantalla de B no debe recibir resultados sólo porque comparte componente.

Para un control que produce previsualizaciones asíncronas, conservar `{requestId, sourceRevision, parameterRevision}`. Mostrar la versión a la que corresponde el resultado mientras llega el siguiente. Si la petición puede abortarse, abortar reduce trabajo; verificar la identidad al aplicar la respuesta sigue siendo necesario porque la cancelación puede llegar tarde. No hacer depender la corrección del orden de resolución de promesas.

**Señales pertinentes.** «Preparando la versión actual» describe el proceso. «Previsualización anterior» describe lo que aún puede verse. «No se pudo actualizar; la última versión sigue disponible» sólo es válido si eso ocurre. Un spinner sobre contenido no aclara por sí solo si se edita una copia antigua, un resultado provisional o el estado definitivo.

En el envío de un formulario, una pérdida de conexión puede dejar desconocido si el efecto se produjo. Un reintento puede duplicarlo. Usar la identidad de operación o la consulta de estado que el backend soporte; si no existe, expresar la incertidumbre y limitar el efecto permitido. El copy no puede fabricar idempotencia. Ingeniería conserva el mecanismo; interacción realiza cómo se comprende y continúa.

No convertir el fallo de red en error de un campo. Mantener inputs, adjuntos recuperables y selección tal como el sistema realmente pueda conservarlos. Un archivo escogido puede permanecer en memoria y perderse al recargar; explicar ese alcance cuando una acción propuesta pueda provocar la pérdida.

## Recuperación sin destruir trabajo posterior

Definir la unidad de acción desde lo que la persona reconoce. Un movimiento continuo puede agruparse entre comienzo y adopción; una serie de cambios deliberados quizá requiera varias unidades. Guardar el inicio y resultado de la operación evita acumular cientos de eventos motores y permite nombrar la recuperación: «Deshacer movimiento de tres piezas».

Elegir la estrategia por sus dependencias:

| Estrategia | Sirve cuando | Riesgo que exige comprobar |
|---|---|---|
| Inversa sobre identidades | La operación tiene inversa delimitada y los referentes siguen válidos | Deshacer sobre una versión posterior puede borrar una decisión nueva. |
| Restauración de ámbito | El ámbito es exclusivamente local y se conocen todos sus cambios | Restaurar una instantánea del documento entero elimina trabajo ajeno o posterior. |
| Compensación explícita | El efecto original ya ocurrió y sólo puede repararse con otro acto | Llamar «deshacer» a una cancelación, devolución o nuevo mensaje que no borra el original. |
| Borrador o ensayo previo | El producto permite examinar antes del efecto externo | Confundir salir del ensayo con revocar una publicación ya realizada. |

Para retirar el vínculo del ejemplo, eliminar sólo su identidad si sigue siendo aquel vínculo y su retirada no requiere resolver dependencias nuevas. No reconstruir todo el atlas desde una instantánea anterior. Si el vínculo tiene anotaciones o respuestas posteriores, esas relaciones cambian la política de retirada: conservarlas, archivarlas, mostrar incompatibilidad o solicitar una decisión según la concepción. El algoritmo no decide por defecto.

Tras recuperar, localizar el resultado sin llevar siempre a la persona a otra pantalla. Una señal en la lista, una referencia del objeto o una acción «Ver cambio» puede bastar. Si la acción ocurrió fuera de vista y no se percibe, sucesivas pulsaciones de deshacer pueden destruir más trabajo; corregir localización y unidad antes de prolongar la animación.

Un plazo de recuperación puede ser una propiedad del efecto, una política del servicio o sólo un toast que desaparece. No confundirlos. Si la recuperación sigue disponible, mantener acceso después de la notificación. Si deja de estar disponible, la duración y las condiciones deben ser reales y pertinentes. No añadir recuperación que el sistema no puede garantizar.

## Ámbitos, vistas y transferencias

Mantener separadas entidad, perspectiva, selección y contexto de comandos. Compartir identidad no obliga a sincronizar toda selección; una comparación puede fijar A mientras un buscador explora B. Compartir la misma variable `selectedId` por comodidad puede destruir esa capacidad. A la inversa, dos selecciones aparentemente independientes pueden producir comandos sobre el objeto equivocado si el ámbito no se hace visible.

Al abrir un inspector, determinar si se refiere a la selección actual o a una referencia fijada. Si queda fijado, comunicarlo. Al cerrar, decidir si conserva cambios. El inspector no crea necesariamente otro lugar navegable; puede pertenecer a la misma actividad. Una URL debe codificar únicamente el estado compartible y estable que el producto promete: no asumir que filtros, borrador privado, permisos y posición exacta del medio sobreviven por existir un enlace.

Para transferir, decidir por cada representación qué sobrevive:

| Ofrecer | Conserva | Pierde o condiciona |
|---|---|---|
| Imagen fija | Manifestación en una revisión | Editabilidad y actualización de los datos. |
| Datos y estructura | Capacidad de reinterpretar o editar según destino | Apariencia exacta si el destino no comparte render. |
| Copia autónoma | Estado entregado sin dependencia del origen | Cambios futuros; retirar acceso al original no la recupera. |
| Referencia viva | Vínculo a estado/versión accesible | Dependencia de origen, permisos y política de actualización. |

Presentar la transferencia según el resultado real. «Copiar gráfico editable» exige que el destino pueda usar esa estructura; si sólo admite imagen, señalar la degradación. Conservar procedencia cuando sea material documental. No presentar una versión reconstruida tras perder acceso como la misma evidencia.

En móvil, conservar relaciones antes que parecido. Un inspector lateral puede pasar a una hoja que guarda referente y retorno. Si una comparación requiere ver dos extremos a la vez, una vista apilada puede introducir memoria innecesaria: fijar los atributos comparados, hacer alternancia sin perder posición o mantener una región comparativa desplazable cuando la relación lo requiera. Examinar reflujo y excepciones pertinentes; no reducir toda la interfaz hasta que «quepa».

## Reglas mantenidas y exploración continua

Para una preparación de entrevistas, distinguir fuente, operación general, conjunto admitido, excepciones locales, resultado y publicación. Una excepción «conservar este silencio» debe referirse al intervalo de una fuente y revisión, no únicamente a un número de segundos que un corte puede desplazar. Al cambiar origen, remapear si existe una correspondencia fundada; de lo contrario, declarar la excepción pendiente de revisión.

Mantener deliberación local al ajustar el criterio general. Si al acortar pausas se borran decisiones de conservación, la herramienta obliga a rehacer oficio. Si cualquier nuevo archivo se procesa automáticamente por pertenecer a la colección, se amplió la autoridad sin fundamento. Si un resultado confirmado sigue cambiando al variar un ensayo, se mezclaron regímenes.

En una relación acoplada, nombrar la fijación. «La lectura empieza después de la escucha» mantiene orden; «dejar dos minutos» mantiene intervalo absoluto; «dejar el 10%» mantiene proporción. Al alargar la escucha, una hora final fija puede volver incompatible el conjunto. Mostrar la incompatibilidad en los objetos afectados; no mover silenciosamente la hora ni comprimir una actividad por ser menos visible.

Al mapear un gesto, elegir dominio, unidad, precisión y límites. Una posición puede editar un valor o velocidad; el retorno al centro significará cosas distintas. Si la exploración interesa por su trayectoria, conservarla de forma pertinente en vez de guardar cada ruido motor. Suavizar una previsualización puede ayudar; filtrar el valor adoptado sin explicarlo puede alterar la operación. Compartir la semántica con movimiento y el cálculo con ingeniería.

## Oportunidades, memoria y recomposición

Una oportunidad puede estar disponible sin estar sugerida ni elegida. Separar esas condiciones en datos y señales. Dos oportunidades válidas aisladamente pueden consumir el mismo recurso; verificar en el compromiso que las condiciones siguen vigentes. No deducir comprensión o consentimiento de tiempo de permanencia, apertura o clic.

Cuando una memoria explica un regreso, conservar el antecedente que la hace pertinente y permitir rectificación cuando corresponda. Si una autorización se retira, revisar qué comparación sigue disponible. Si una rama opcional contenía una evidencia, no suponer que quien llega al encuentro común la recibió. Una ausencia de oportunidad puede ser un estado completo; no generar actividad de relleno para mantener atención.

Al separar ensayo y publicación, diseñar la recomposición: qué cambios pasan, qué versión ve cada participante, qué queda vinculado y cómo se comparan. Una receta conserva decisiones y ahorra copias, pero quizá no reconstruya el resultado si depende de aleatoriedad sin semilla, un servicio mutable, una fuente retirada o una decisión humana no registrada. Si la entrega necesita una obra autónoma, conservar sólo la receta incumple esa capacidad.

No confundir aproximación con resultado exacto, convergencia eventual con simultaneidad compartida o una muestra con cobertura completa. Realizar la promesa que permanece y nombrar la pérdida que introduce la solución. Esta es una decisión de oficio integrada, no un permiso para ocultarla en documentación técnica.

## Agencia compartida con referencias vigentes

La interfaz debe conservar a qué respondió cada persona. Una respuesta puede mostrar interpretación, apoyo o compromiso: esos actos no son equivalentes. En comentarios sobre medios, vincular versión y fragmento; si un corte invalida la referencia, conservar el original o marcar la necesidad de reconstrucción. No mover retrospectivamente una objeción al objeto modificado.

En paquetes de propuesta, guardar alcance de respuesta con el conjunto que la funda. Una aceptación de «actuar tarde si otro colectivo prepara sonido» no sigue siendo válida cuando se retira el sonido. Una corrección ortográfica quizá no requiera renovar nada. Identificar cambios materiales, condiciones y autorizaciones previas del producto; no invalidar toda respuesta por cualquier byte ni extenderla a toda recombinación.

Una representación operativa puede conservar:

```text
respuesta = actor + propuesta/revisión + alcance + tipo de respuesta
          + condiciones asumidas + condiciones pendientes + vigencia
```

Este registro conserva referencia; no decide legitimidad ni crea consentimiento. Los permisos del software limitan quién puede pulsar una acción, pero no prueban quién representa a un colectivo. Mostrar conflicto aunque todas las réplicas hayan convergido al mismo estado. No interpretar silencio como aprobación salvo regla realmente establecida para esa actividad y dentro de su autoridad.

En compromisos contingentes, separar expectativa, observación y consecuencia. Definir qué recuento, fuente y momento activan una condición y qué actor asumió qué rama. Cambiar umbral, fuente o consecuencia puede cambiar el paquete aceptado. La interfaz debe permitir reconocer ese cambio; el cálculo correcto no basta.

Una mediación puede enlazar perspectivas parciales. «Disponible» puede significar acceso en un plano y ausencia de trabajo pendiente en mantenimiento; conservar diferencia y traducción pertinente. Transformar el plano en asignador de turnos cambia su función. No atribuir compromisos a quien sólo aportó información.

Al incorporar una práctica nueva, conservar obras anteriores, alcance de contribución y modo de salida. Hacer que un archivo siga abriéndose no garantiza que una invitación a transformar conserve su sentido. Quien mantiene extensiones necesita explicaciones y compatibilidad proporcionadas; no llamar empoderamiento a una carga obligatoria de programar lo básico. Aplicar esta profundidad cuando el producto organiza relaciones entre personas; un control local no requiere este sistema.

## Investigar una deficiencia concreta

| Síntoma | Causas rivales | Prueba discriminante | Intervención fundada |
|---|---|---|---|
| «Se conectó el fragmento incorrecto» | Índice como identidad; selección modificada; respuesta tardía | Registrar IDs al preparar, adoptar y resolver | Conservar referente y revisión; no retocar la línea para disimularlo. |
| «Deshacer borra demasiado» | Unidad excesiva; instantánea global; dependencia posterior | Comparar conjunto afectado con intención y cambios intermedios | Acotar inversa, agrupar semánticamente o presentar conflicto. |
| «No sé si se guardó» | Señal ausente; estado falso; pérdida de contexto | Relacionar revisión visible con persistencia real | Nombrar versión/destino y conservar pendiente, sin celebrar antes. |
| «Volver empieza de cero» | Estado desmontado; URL parcial; selección ligada a vista | Repetir retorno con el mismo objeto y estado | Persistir el ámbito concebido o ajustar promesa; no conservar todo sin razón. |
| «Aceptar cambió lo que había aceptado» | Respuesta ligada sólo a actor; paquete recombinado | Abrir versión y condiciones de la respuesta | Conservar alcance, vigencia y cambios materiales. |

Comparar después sobre la misma situación y conservar virtudes. Si la recuperación se vuelve pesada por confirmar cada paso, corregir la protección sin perder claridad sobre efectos externos. Si la alternativa accesible borra la exploración continua, desarrollar el acceso al recorrido. Cerrar cuando la relación afectada está materializada y sus condiciones decisivas comprobadas; dejar explícito lo que depende de sistemas o participantes aún no observados.

## Procedencia y ampliación

El [índice común](../../../shared/heritage-index.md) conduce a las 42 unidades originales. Este recurso transforma RE-O01 en estados causales; O02 en identidad y ámbitos; O03 en unidades/inversas; O04 en negociación de transferencia; O05/O06 en operaciones y fijaciones; O07/O08 en oportunidad, memoria y recomposición. RE-A01–A05 dan profundidad a versión de respuestas, paquetes, contingencias, mediaciones y prácticas. M1 conocimiento 02 aporta relación con descubribilidad, feedback, microcopy y recuperación. Los ejemplos y el núcleo `connect` son elaboración original de aplicación; no añaden una teoría universal ni una infraestructura de agentes.

---
name: valiris-interaccion-acceso
description: "Realizar y perfeccionar interacciones, recorridos, estados, foco, formularios y acceso de aplicaciones VALIRIS o existentes. Usar al convertir una concepción en operaciones efectivas, construir gestos no convencionales, adaptar modalidades o superficies, resolver continuidad o recuperación y corregir barreras de uso."
---

# Interacción y acceso

Hacer que la persona pueda reconocer una posibilidad, actuar sobre el objeto correcto, percibir lo ocurrido y continuar. Construir esa relación en controles, representación, datos y eventos reales. Conservar el carácter del producto: una herramienta densa puede requerir simultaneidad; una obra puede cultivar ambigüedad interpretativa; ninguna de las dos debe confundir qué se guardó, a qué se aplicó una acción o cómo salir.

Trabajar desde una concepción, una aplicación existente o un problema local. Resolver los detalles de realización comprendidos en el encargo sin exigir a Creative cada control. Mantener el agente activo y el mismo objeto; no imponer un recorrido por cinco especializaciones. Leer la [orientación común](../../shared/orientation.md) si aún no forma parte del contexto vigente. Usar el [puente con Creative](../../shared/creative-bridge.md) cuando importe distinguir una libertad de oficio de un cambio de concepción.

## Construir la relación operativa

### Conservar referente, alcance y momento del efecto

Identificar qué entidad recibe la acción y qué versión/contexto la hace válida. Una fila, un punto del mapa y un inspector pueden representar el mismo objeto; su índice de render no es su identidad. Hacer que las vías de entrada invoquen una misma operación del dominio. Mantener la selección por identidad cuando cambian orden o filtros; decidir por la actividad qué sucede si el objeto desaparece. No seleccionar silenciosamente el vecino si una orden posterior podría actuar sobre otra obra.

Separar cuando sus consecuencias diverjan:

- **Foco:** destino de la siguiente entrada de teclado.
- **Selección:** objeto o conjunto al que se refiere una orden.
- **Previsualización:** hipótesis perceptible que todavía puede descartarse.
- **Compromiso:** cambio efectivamente adoptado y su alcance.

Una muestra sonora puede recibir foco y escucharse mientras otra pista conserva la selección de destino. Insertar la muestra cambia el montaje; detener la preescucha no deshace esa inserción. En un instrumento inmediato, el contacto puede producir directamente el trazo o sonido: no insertar fases que destruyan ese mecanismo. Elegir la separación por las consecuencias, no por una plantilla.

Para cada cambio significativo, concretar una transición: `evento + referente + condición → nuevo estado + efecto permitido + señal`. Mantener la verdad de la operación fuera de la animación. Una transición visual terminada no confirma una publicación. Una etiqueta «guardado» requiere persistencia lograda en el destino que promete, no sólo que el input conserve su valor.

### Realizar estados desde sus causas

No construir ocho pantallas nominales sin transiciones alcanzables. Distinguir las causas que cambian la siguiente decisión:

| Causa real | Realización útil | Corrección de oficio |
|---|---|---|
| Colección aún sin objetos | Explicar ausencia y entrada disponible | No proponer quitar un filtro inexistente. |
| Filtro válido sin coincidencias | Conservar el filtro, mostrar su alcance y cómo ajustarlo | No borrar la consulta al enseñar el vacío. |
| Carga parcial o resultado desconocido | Mantener lo conocido y su condición | No convertir desconocido en cero. |
| Solicitud enviada, efecto sin confirmar | Reconocer recepción y distinguir pendiente | No fabricar éxito por un temporizador. |
| Fallo con trabajo local conservado | Localizar el fallo y ofrecer recuperación real | No prometer conservar un borrador que se perderá al recargar. |
| Respuesta antigua o permiso cambiado | Conservar referencia y explicar vigencia cuando proceda | No aplicar una respuesta al objeto que ahora ocupa el mismo lugar. |

Elegir feedback proporcional. Un desplazamiento local puede explicarse por su propio resultado; una operación fuera de vista necesita nombre y referencia. Mantener una incidencia que requiere decisión donde pueda recuperarse; un toast fugaz no basta. Usar mensajes de estado programáticos para resultados pertinentes sin desplazar foco; evitar anunciar cada fotograma o cada actualización redundante.

### Dar acceso a la operación completa

Empezar por la capacidad, no por la forma de entrada. Si unir fragmentos significa elegir origen y destino, permitir arrastre, dos activaciones y teclado sobre la misma orden `conectar(origenId, destinoId)`. Compartir validación, restricciones y resultados. Una alternativa que sólo dibuja la línea produce una segunda implementación incompleta.

Mantener el gesto cuando aporta exploración o carácter; ofrecer otra vía que conserve las relaciones necesarias. Para una curva, un campo con el valor final puede perder el recorrido: considerar puntos editables, pasos con previsualización, pausa y comparación. Explicar la pérdida sensible que no pueda conservarse; no llamar equivalentes a experiencias que sólo terminan en la misma cifra.

Al implementar arrastre: conservar un único propietario `pointerId` desde el inicio hasta adopción o cancelación; ignorar durante ese gesto entradas, movimientos y cierres de otro puntero. `isPrimary` se define por tipo: ratón y toque pueden ser primarios simultáneamente. Capturar el puntero pertinente, distinguir movimiento provisional y adopción, atender cancelación y pérdida de captura, y restituir un estado comprensible. Reservar `touch-action` al área y eje que lo necesitan; permitir desplazamiento y ampliación del navegador donde sigan siendo parte del acceso. No usar `pointerdown` como confirmación de toda acción: un contacto iniciado puede cancelarse o convertirse en desplazamiento.

La alternativa de teclado no sustituye la alternativa de un solo puntero sin arrastrar exigida en el alcance de WCAG 2.5.7. Examinar también precisión, orden y coste de la vía alternativa. Poder mover un objeto entre cien destinos pulsando noventa y nueve veces puede exigir búsqueda o agrupación para realizar bien la actividad. Consultar [acceso y entrada](references/access-and-input.md) para reglas, excepciones y construcción concreta.

### Hacer descubrible sin domesticar la interacción

Localizar dónde se rompe el intento: no reconoce que puede actuar; no anticipa el efecto; no logra ejecutar; no reconoce el resultado; no sabe continuar. Corregir ese eslabón. Poner más instrucciones en todas partes no discrimina la causa.

En una superficie nueva, construir un primer éxito: hacer visibles los objetos accionables, señalar un destino pertinente, mostrar una previsualización reversible y mantener la salida. Situar la ayuda cerca del momento de necesidad sin tapar la acción. Permitir profundidad aprendida cuando la actividad la merece. No imponer onboarding a una corrección local ni reducir una representación espacial a un formulario porque el gesto sea nuevo.

**Aplicación material.** Para un atlas de fragmentos enlazables, colocar un punto accionable junto al nombre de cada fragmento; ampliar su caja operable sin hacer que invada la del vecino. Al elegir origen, conservar nombre y señal de origen, resaltar sólo destinos válidos y mostrar «Conectar con…» en el contexto de la acción. Al confirmar, conservar ambas identidades y hacer accesible la relación en una lista de vínculos; al cancelar, quitar la previsualización y devolver continuidad al origen. No pintar de verde todo el atlas: se perdería qué está preparado y qué se confirmó. La estética de los puntos y líneas pertenece a la dirección recibida.

### Construir foco y semántica con intención

Preferir controles nativos cuando representan la acción. Usar enlace para destino navegable, botón para operación, radio para elección exclusiva y checkbox para valores independientes cuando esas semánticas correspondan. Una superficie singular puede usar otros mecanismos; nombrarla con ARIA no implementa teclado, foco o estado. No meter botones dentro de botones ni hacer toda una tarjeta interactiva si contiene acciones con destinos distintos.

Conservar un orden de DOM que sostenga lectura y teclado. Al entrar en un compuesto, decidir si Tab recorre cada control o si un único punto de entrada y flechas sirven a su patrón. Aplicar `roving tabindex` o `aria-activedescendant` sólo cuando su semántica, foco visible y comportamiento completos estén implementados; no añadir flechas universales a toda lista.

Resolver apertura, cierre, cancelación, retirada del elemento activo y retorno. Un diálogo modal necesita contenido exterior inactivo y foco dentro del ámbito; un inspector no modal puede necesitar mantener operable el lienzo. Elegir por la actividad, no por tamaño o duración. «Cerrar» no significa «cancelar» si los cambios ya se aplicaron. Restaurar el foco al activador si sigue siendo un destino pertinente; si desapareció, elegir una continuación fundada y visible. Comprobar cabeceras adheridas, scroll, recortes y capas: un anillo bien dibujado puede estar oculto.

### Prevenir y recuperar con precisión

Conservar entradas válidas y el contexto del error. Separar dato inválido, condición de negocio, fallo de transporte y conflicto de versión. Validar cuando el dato se compromete o cuando una restricción temprana realmente ayuda; una expresión a medio escribir no es necesariamente un error. Mantener etiquetas y requisitos después de escribir, asociar explicación y campo y llevar a los errores pertinentes sin producir saltos repetidos mientras se teclea.

Escribir desde la operación: «Guardar copia», «Publicar cambios» y «Reintentar» necesitan efectos distintos. Un nombre accesible debe sostener la intención del visible; no ocultar una contradicción tras `aria-label`. El tono puede conservar humor o poesía, pero debe explicar con precisión pérdida, destinatario y recuperación cuando importen.

Agrupar recuperación por acciones comprensibles. Un arrastre suele ser una operación, no cada evento de movimiento; una revisión completa puede ser una unidad demasiado grande. Para deshacer, conservar el referente y una inversa válida o detectar que el contexto cambió. Restaurar una instantánea completa puede borrar cambios posteriores. La reversión local no retira mensajes ya leídos ni efectos externos. Aplicar protección proporcional a la consecuencia y recuperabilidad; no pedir confirmaciones rutinarias para gestos reversibles.

### Adaptar actividad y representación entre superficies

Al reducir anchura, mantener objeto, alcance, siguiente acción y trabajo pendiente. Apilar columnas puede impedir la comparación que justificaba su simultaneidad; considerar referencias fijadas, atributos alineados, alternancia con estado conservado o una vista comparativa específica. Si la pérdida afecta una relación constitutiva fuera de la libertad concedida, concretar alternativa y consecuencias; no sustituir silenciosamente la concepción.

Separar orden visual de orden de operación. Un panel que pasa a una hoja inferior necesita revisar foco, ocultación y retorno; no basta con un media query. Con ampliación, teclado virtual, títulos largos y contenido extremo pertinente, comprobar que el control sigue alcanzable y que la región desplazable corresponde a la actividad. Elegir el caso que podría invalidar la promesa, sin crear una cuota de pruebas.

### Reconocer operaciones y compromisos avanzados

Si una regla general conserva excepciones locales, mantener identidad de la operación, conjunto afectado, versión de origen y decisiones por elemento. No vincular automáticamente nuevo contenido por pertenecer a la misma colección. Si un control acopla valores, distinguir qué queda fijo —valor, proporción, intervalo o relación— y mostrar incompatibilidades sin resolverlas modificando la restricción menos visible.

En colaboración, una respuesta pertenece a una propuesta y alcance; actualizar el paquete puede invalidar su aplicación. Convergencia de réplicas no produce acuerdo. Permiso técnico no crea autoridad social; abrir una propuesta no equivale a comprenderla o aceptarla. Conservar versión y consecuencias asumidas, condiciones pendientes y capacidad real de retirar o revisar. Una mediación puede enlazar perspectivas sin reducirlas a los mismos campos ni convertir una aportación de datos en una asignación de trabajo. Recuperar [operaciones y continuidad](references/operations-and-continuity.md) y RE-A cuando esas relaciones sean parte del producto; no construir gobernanza para un formulario sencillo.

## Profundizar donde cambia una decisión

| Objeto que necesita oficio | Recurso próximo | Profundidad histórica |
|---|---|---|
| Acción, estados, asincronía, recuperación, variantes o transferencia | [Operaciones y continuidad](references/operations-and-continuity.md) | RE-O01–O08; RE-A01–A05 |
| Gesto, teclado, foco, modalidad, formulario, geometría o alternativa de acceso | [Acceso y entrada](references/access-and-input.md) | RE-O02/O03/O06; RE-T06; M1 conocimiento 02 |
| API, comportamiento del navegador o primitiva | [Web nativa](../../adapters/native-web.md) | Ver versión y capacidad reales |
| Referencia temporal, gesto continuo o reducción de movimiento | [Movimiento y medios](../valiris-movimiento-medios/SKILL.md) | RE-T01/T06 |
| Identidad, persistencia, conflicto o confirmación técnica | [Ingeniería de realización](../valiris-ingenieria-realizacion/SKILL.md) | RE-O y RE-C pertinentes |

Usar el [índice de patrimonio](../../shared/heritage-index.md) para abrir las unidades completas y sus condiciones. Los capítulos históricos son fundamento; sus antiguas secuencias no gobiernan el encargo. No cargar todos los recursos por rutina ni declarar aprovechamiento por mencionar identificadores.

## Observar, intervenir y cerrar

Ejecutar el recorrido que sostiene la afirmación con datos, entrada y estado identificados. Para una pérdida de foco, registrar elemento antes y después; para una operación pendiente, relacionar solicitud, respuesta y señal; para una alternativa, comparar alcance y resultado. Conservar una cualidad valiosa que la corrección podría dañar: la inmediatez del instrumento, la simultaneidad del taller o el misterio de la obra.

Si el control no responde, distinguir hit testing, evento, condición del modelo y feedback; si salta el foco, distinguir identidad del nodo, montaje, ocultación y elección de destino; si se repite una acción, distinguir ausencia de señal, referencia perdida y latencia real. Corregir la causa localizada y volver a ejecutar tanto el caso fallido como la relación vecina afectada. Usar [observación](../../adapters/observation.md) para adquirir la evidencia disponible; acudir a diagnóstico cuando las causas rivales exijan investigación, sin convertirlo en un cierre obligatorio.

Detener cuando la operación pertinente está realizada, las modalidades examinadas conservan su capacidad, los defectos relevantes están corregidos y la dirección sigue presente. Distinguir ejecución propia, inspección programática, lector de pantalla real y prueba con participantes. La ausencia de avisos automáticos no certifica accesibilidad; operar una interfaz recién construida no demuestra descubribilidad para personas nuevas. Registrar en [continuidad](../../shared/continuity.md) lo necesario para retomar la revisión, el estado observado y los límites pendientes.

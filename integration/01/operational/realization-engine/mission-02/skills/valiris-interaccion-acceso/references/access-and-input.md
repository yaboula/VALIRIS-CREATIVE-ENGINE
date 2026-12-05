# Acceso y entrada: construir mecanismos operables

Recurso próximo para materializar acceso en la actividad real. Separar requisitos normativos, convenciones de interoperabilidad y decisiones de oficio. Las referencias normativas proceden del capítulo aplicado 02 de Misión 1; la consulta puntual de Pointer Events y arrastre se renovó para la construcción de Misión 2. Un componente con buena semántica todavía necesita comprobarse integrado.

## Contenido

- [Elegir semántica por la operación](#elegir-semántica-por-la-operación)
- [Construir una trayectoria de foco](#construir-una-trayectoria-de-foco)
- [Modalidad y continuidad](#modalidad-y-continuidad)
- [Resolver un gesto con cancelación](#resolver-un-gesto-con-cancelación)
- [Geometría, densidad y control táctil](#geometría-densidad-y-control-táctil)
- [Formularios y escritura operativa](#formularios-y-escritura-operativa)
- [Control continuo y representaciones singulares](#control-continuo-y-representaciones-singulares)
- [Adaptación, zoom y cambio de modalidad](#adaptación-zoom-y-cambio-de-modalidad)
- [Observar acceso con afirmaciones delimitadas](#observar-acceso-con-afirmaciones-delimitadas)

## Elegir semántica por la operación

Preguntar qué reconoce y hace el control. Navegar a una pieza tiene un destino y admite comportamiento de enlace; ejecutar «Añadir al montaje» es una acción. Abrir un panel no transforma por sí mismo el control en una pestaña. Una pestaña representa una elección entre paneles relacionados y promete su interacción particular; usar ese rol sólo para obtener estilos crea una expectativa que el código no cumple.

Preferir el elemento nativo cuando su comportamiento y significado sirvan. Un `button` aporta activación por teclado y semántica; un `div role="button"` exige construirlas. En un formulario, fijar `type="button"` para acciones que no envían. Mantener el destino real en `href` para una navegación; no sustituirlo por un botón que pierde apertura en otra pestaña sin una razón del producto. No anidar controles accionables: dividir la región navegable y las acciones secundarias.

Elegir cardinalidad y momento del efecto antes de escoger control. Un conjunto de estilos compatibles puede requerir casillas; una opción exclusiva puede servir con radios si interesa compararla; un selector compacto puede ahorrar espacio cuando la comparación simultánea no sea decisiva. Marcar una opción puede adoptar el cambio o preparar una acción posterior: el código y la señal deben coincidir. No elegir por el número de alternativas únicamente.

Un nombre accesible debe identificar propósito y, si importa, referente. «Eliminar» repetido puede resultar insuficiente al recorrer controles fuera de contexto; incluir el nombre de la pieza mediante texto visible o una asociación pertinente. Mantener el texto visible dentro del nombre accesible para apoyar voz y comprensión. Usar `aria-describedby` para ayuda adicional, sin convertir una explicación larga en nombre de cada control.

Un estado deshabilitado necesita causa comprensible cuando la persona requiera resolverlo. El atributo `disabled` evita activación y normalmente retira el control del orden de foco; `aria-disabled` comunica indisponibilidad pero no bloquea la acción por sí solo. Elegir según la actividad y bloquear realmente las entradas pertinentes. Una acción visualmente atenuada pero todavía ejecutable es una contradicción. La validación del dominio debe sostener también la restricción.

Referencias: [APG, comenzar por HTML y comprender sus ejemplos](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/) y [APG, interfaz de teclado](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/). Los patrones guían interoperabilidad; no fijan la dirección artística ni garantizan soporte en todas las combinaciones.

## Construir una trayectoria de foco

Definir dónde llega la siguiente entrada y comprobarlo en el DOM real. Una lista reordenada debe conservar el nodo o restituir un destino fundado por identidad. Un render por índices puede mantener el mismo nodo enfocado mientras ahora representa otro objeto: conservar `activeElement` no bastaría para probar continuidad.

La secuencia normal entre controles usa Tab y Shift+Tab. Dentro de un compuesto con un patrón reconocido, las flechas pueden mover el foco o la referencia activa. Dos técnicas frecuentes tienen consecuencias diferentes:

| Técnica | Mecánica | Condiciones que sostener |
|---|---|---|
| `roving tabindex` | Un elemento con `tabindex="0"`; los demás `-1`; mover foco al nuevo activo | Actualizar índices, estado, entrada y retorno; mantener visible el destino; preservar orden y semántica. |
| `aria-activedescendant` | El foco DOM permanece en el contenedor; un ID identifica el elemento activo | Rol que lo admita, referencia existente, señal visible y scroll explícito; no desmontar el descendiente activo. |

No añadir un compuesto para ahorrar tabulaciones sin comprender su patrón. Una lista de enlaces puede seguir siendo una lista de enlaces. En una tabla con acciones por fila, convertir cada fila en `option` puede hacer incompatible su contenido interactivo. Elegir semántica y recorrido juntos.

Separar foco de selección cuando sus efectos diverjan. En un selector de muestras, flechas pueden recorrer candidatos y Enter insertar en la pista seleccionada. Cambiar automáticamente el destino de inserción al mover foco haría actuar sobre otra pista. En pestañas con paneles disponibles sin latencia relevante, selección al foco puede ser adecuada; si cada foco inicia una operación costosa o disruptiva, considerar activación explícita coherente con el patrón.

El foco debe verse en contexto. Diseñar un indicador cuyo borde, contraste y posición no se confundan con selección. Un contorno exterior puede quedar cortado por `overflow`; un inset puede tapar el contenido de un control pequeño. Ajustar región o estilo en el caso concreto. No retirar `outline` sin sustitución ni fiar todo a un color que otro estado ya usa.

Para un encabezado adherido, `scroll-margin-top` puede dar margen al destino, pero el valor debe corresponder al encabezado real y sus variantes. Un `scrollIntoView()` incondicional en cada render puede provocar saltos mientras se escribe. Desplazar sólo cuando la acción lo requiere y conservar la posición útil del ámbito.

WCAG 2.4.11, AA, trata que el componente enfocado no quede completamente oculto por contenido creado por el autor; no equivale a visibilidad del indicador ni a ausencia total de ocultación del nivel AAA. [Condiciones y notas de alcance](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html). Comprobar la composición real con cabecera, modal, aviso y teclado virtual pertinente.

## Modalidad y continuidad

Usar modalidad cuando suspender las operaciones externas tenga sentido. Si el trabajo necesita comparar con el lienzo, una capa que vuelve el lienzo inoperable puede contradecir la actividad. Un inspector no modal puede mantener ambos accesos; un editor modal complejo puede ser válido si conserva las referencias y operaciones necesarias. Tamaño y duración no deciden por sí solos.

En web nativa, evaluar `<dialog>` y `showModal()` para una modalidad real, verificando el entorno concreto. Proporcionar nombre, salida visible y destino inicial apropiado. En una pregunta breve puede servir el primer control pertinente; en contenido extenso, enfocar un encabezado con `tabindex="-1"` puede permitir comprender el contexto antes de actuar. No enfocar una acción destructiva por ser la primera en DOM.

Al cerrar, devolver continuidad al activador si todavía existe y corresponde a la actividad. Si el diálogo elimina ese objeto, no intentar enfocar un nodo retirado. Elegir una referencia del resultado, una región de la colección o una acción siguiente fundada. Cerrar mediante Escape, botón o acción completada debe producir estados congruentes. Interceptar Escape sólo en el ámbito que lo necesita; no secuestrarlo globalmente de otro componente.

No dejar controles ocultos en el orden de tabulación durante una salida. Si una animación mantiene una copia visual, separar esa copia de la superficie semántica y bloquear su hit testing. Conservar foco hasta que exista un destino operable. La salida visual no debe ser la única condición que libere modalidad: la versión reducida o una cancelación pueden no emitir aquel final.

Precisar cierre, cancelación, guardado y deshacer. Si un editor aplica cambios al operar, «Cerrar» puede conservarlos; llamarlo «Cancelar» promete otra cosa. Si guarda borrador al salir, debe ocurrir realmente. Si el usuario interrumpe un envío, cerrar el diálogo no cancela necesariamente la solicitud remota. Mantener esa diferencia visible cuando afecte una decisión.

## Resolver un gesto con cancelación

Mantener un estado transitorio explícito: puntero activo, referente, coordenada inicial, valor anterior, valor provisional y fase. Admitir sólo los punteros que la interacción soporte. Un segundo contacto puede pertenecer a zoom del navegador o a otra operación; no mezclar sus coordenadas con el primer gesto.

Para una palanca horizontal que debe convivir con desplazamiento vertical de la página, considerar `touch-action: pan-y` en su área y conservar el gesto vertical nativo. Una superficie de dibujo bidimensional puede requerir otra política y una alternativa para desplazar/ampliar; no aplicar `touch-action: none` a toda la aplicación por conveniencia. El navegador puede cancelar una secuencia y liberar captura: implementar limpieza idempotente para no confirmar dos veces ni dejar previsualizaciones huérfanas. [Pointer Events, captura, cancelación y acciones táctiles](https://www.w3.org/TR/pointerevents3/).

Construir las salidas como parte del gesto:

```text
begin(pointer, object, version) → fijar referencia y estado de partida
move(pointer, coordinates)    → actualizar sólo la previsualización
commit(pointer)               → validar referencia actual y adoptar una operación
cancel(pointer)               → restaurar lo no comprometido, retirar captura/señales
lostCapture(pointer)          → limpiar si aún hay gesto; no volver a adoptar
```

Si el trazo es la obra, cada segmento puede ser material adoptado y la cancelación no debe fingir que no existió. Si el arrastre sólo prepara destino, la cancelación debe retirar toda propuesta. La política depende del mecanismo; el mismo listener puede necesitar semánticas distintas.

Durante captura, `event.target` sigue al capturador; encontrar destino con coordenadas o hit testing explícito. Recalcular geometría si cambia scroll, zoom, escala o tamaño del contenedor. No alternar `pageX` con `getBoundingClientRect()` sin convertir sus orígenes. Para un lienzo transformado, invertir la transformación o mantener una correspondencia única entre píxeles de pantalla y coordenadas del dominio.

Determinar qué distingue clic de arrastre si ambos comparten superficie. El umbral inicial evita convertir temblor involuntario en movimiento, pero su valor depende del dispositivo y la precisión necesaria. No usarlo para ignorar cambios finos deliberados. Al terminar un arrastre, impedir que un clic sintético dispare una segunda acción sólo donde ese riesgo exista; no bloquear todos los clics del documento.

Ofrecer alternativa de un solo puntero sin arrastrar: botones de desplazamiento, elección de destino, dos activaciones o entrada exacta según la capacidad. Probarla separadamente del teclado. El criterio WCAG 2.5.7 incluye excepciones para arrastre esencial o comportamiento del agente de usuario no modificado; novedad estética no demuestra esencialidad. [Explicación oficial y relación con teclado](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html).

## Geometría, densidad y control táctil

Medir por separado marca visible, área operable y separación de otras áreas. Un punto de 4 píxeles puede tener un botón de 32 píxeles que conserve su delicadeza; 32 es una decisión de ese diseño, no un mínimo universal. Si los botones se superponen, el orden de apilamiento puede volver inaccesible el inferior. Aumentar todas las áreas sin comprobar colisiones no resuelve la precisión.

En un editor denso, mantener marcas pequeñas y ofrecer ampliación local, separación al seleccionar o entrada exacta. La vía alternativa debe conservar el rango y precisión pertinentes. Una lupa que tapa la marca de referencia puede complicar más que ayudar; examinar dónde se coloca, cómo mantiene el anclaje y cómo sale. La densidad útil no se juzga por cantidad de espacio vacío sino por acciones y comparaciones posibles.

WCAG 2.5.8, AA, establece 24 × 24 píxeles CSS o condiciones de excepción como separación, control equivalente, contexto en línea, control del agente de usuario o presentación esencial. WCAG 2.5.5, AAA, utiliza 44 × 44 con su alcance; no confundirlos. Las condiciones de separación se aplican sobre geometría concreta, no sobre una intención de diseño. [2.5.8 y ejemplos geométricos](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum). Cumplir una excepción no demuestra comodidad.

Mantener acciones críticas fuera de zonas ambiguas cuando sea posible. Para dos controles próximos con consecuencias distintas, reforzar separación espacial o semántica antes de ampliar hitboxes invisibles. En puntero grueso, un estado hover no está garantizado: revelar acción y explicación también mediante foco o activación pertinente. No hacer depender la única salida de una señal que desaparece al tocarla.

## Formularios y escritura operativa

Preguntar sólo lo necesario para la operación. Separar dato requerido de preferencia y permitir formatos legítimos. Una expresión regular cómoda no representa todos los nombres, direcciones o idiomas. No convertir silenciosamente un valor cuando cambie significado; una normalización inocua del formato puede ser razonable si conserva el dato y se aplica consistentemente.

Mantener etiquetas visibles; el placeholder puede ejemplificar, pero desaparece cuando más interesa saber qué se está editando. Vincular ayuda y error sin sobrescribir una de las relaciones. Ejemplo estructural, con IDs únicos en la página:

```html
<label for="piece-title">Título de la pieza</label>
<p id="piece-title-help">Se mostrará junto a la pieza publicada.</p>
<input id="piece-title" name="title"
       aria-describedby="piece-title-help piece-title-error">
<p id="piece-title-error" hidden></p>
```

Al aparecer error, escribir la explicación, mostrar el nodo y establecer `aria-invalid="true"`; al resolverlo, retirar esa condición. Mantener el ID si se conserva el nodo. Si se usan ayudas y errores dinámicos, actualizar la lista completa de referencias, no reemplazarla accidentalmente. Elegir una política de anuncio coherente; no combinar foco, alerta global y varios live regions para repetir tres veces el mismo error.

Para un envío fallido con varios campos, un resumen con enlaces puede orientar; asociar cada error también a su campo. Mantener las respuestas y llevar foco al resumen o al primer error según el recorrido elegido. No saltar automáticamente en cada pulsación. Tras corregir, conservar contexto y permitir reenviar sin repetir trabajo válido.

Escribir problema y reparación con el dato realmente conocido. «La selección sigue aquí» exige que siga. «Archivo demasiado grande» necesita límite real y, cuando ayude, su medida. «Reintentar» exige una operación segura y disponible; un estado incierto puede requerir comprobar resultado antes. El tono elegido puede mantenerse en ayudas y éxitos; en pérdida de trabajo, hacer explícita la consecuencia antes del juego verbal. [Guías de errores](https://design-system.service.gov.uk/components/error-message/) y [recuperación](https://design-system.service.gov.uk/patterns/validation/) de GOV.UK aportan mecanismos, no una voz universal para VALIRIS.

Permitir pegar y usar gestores en autenticación cuando el mecanismo lo admita. Un código dividido en casillas puede dificultar pegado completo y navegación; comprobar la operación completa o preferir un campo único con presentación adecuada. WCAG 3.3.8 tiene condiciones y alternativas concretas; no inferir conformidad de un atributo `autocomplete`. [Autenticación accesible](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html).

## Control continuo y representaciones singulares

Un gesto de un solo puntero necesita propiedad explícita durante toda su vida. Al comenzar, rechazar otra entrada si ya existe un propietario; en `pointermove`, `pointerup`, `pointercancel` y `lostpointercapture`, cotejar el ID antes de modificar el trabajo. Una cancelación ajena no debe abortar el arrastre vigente. `isPrimary` filtra un tipo de entrada, pero no garantiza exclusión entre tipos: así lo delimita [Pointer Events, puntero primario](https://www.w3.org/TR/pointerevents3/#the-primary-pointer). Para gestos de varios punteros, sustituir esta regla por un registro y una política de combinación deliberados. El [adaptador nativo](../../../adapters/native-web.md) muestra la receta concreta.

Usar un range nativo cuando representa una magnitud y su comportamiento sirve; conservar etiqueta, extremos y unidad comprensible. Un valor accesible «0.37» puede necesitar expresarse como «37%, mezcla hacia B» cuando eso describe mejor la operación. No introducir redondeo que oculte precisión importante. Una magnitud logarítmica requiere correspondencia de dominio clara; la posición a mitad del recorrido no tiene por qué representar la media aritmética.

Si el control es propio, definir teclado, límites, paso, foco y anuncio según el patrón aplicable. Decidir qué significa vertical u horizontal para esa actividad y dirección de lectura. Mantener el punto y el texto sincronizados con el valor que realmente se edita. Evitar anunciar cada muestra del puntero; dar una vía para consultar el valor actual y comunicar el compromiso pertinente sin saturación.

Para una transición de A a B, la operación puede consistir en explorar estados intermedios. Ofrecer controles «Anterior», «Siguiente», reproducción/pausa, posición exacta y comparación de puntos cuando aporten acceso a esa exploración. No añadirlos todos por inventario. Si la trayectoria es libre, una secuencia de puntos editables puede conservar construcción y revisión mejor que un único valor final. Documentar diferencias perceptivas y de precisión cuando sean decisivas.

En una superficie gráfica, construir un acceso estructurado a los mismos objetos y operaciones. Un índice de fragmentos puede acompañar el atlas; una tabla puede acompañar valores; un listado de relaciones puede permitir visitar extremos. Mantener selección y comandos compartidos con la superficie. No duplicar miles de nodos invisibles sin organización, ni reducir una actividad rica a «gráfico interactivo» como alternativa textual.

Si una edición del resultado tiene varias causas posibles —mover una marca puede cambiar entrada, regla o escala—, la interfaz necesita fijaciones o elección de interpretación. No adoptar la primera solución numérica silenciosamente. Abrir el patrimonio RE-C mediante el [índice común](../../../shared/heritage-index.md) cuando el problema sea de representación y computación, y trabajar la solución con ingeniería.

## Adaptación, zoom y cambio de modalidad

Conservar la actividad al cambiar de superficie. Un toolbar que se convierte en menú puede ocultar un estado persistente; una columna que baja puede separar control y objeto; una hoja inferior puede tapar el resultado del ajuste. Hacer visible lo necesario para la siguiente acción y conservar referencia al volver. Reordenar visualmente mediante CSS no cambia el orden de teclado: revisar ambas relaciones.

Examinar anchura estrecha y ampliación con contenido real, títulos largos y estados pertinentes. Evitar alturas rígidas que corten ayuda o error. Si hay regiones desplazables anidadas, hacer claro qué se mueve y mantener acceso a salida y controles. No bloquear zoom del navegador para proteger una composición. Un teclado virtual puede reducir altura disponible: conservar el campo y la acción pertinente sin fijar toda la pantalla a una medida que ya no existe.

Mantener foco y estado al cambiar breakpoint sin duplicar dos versiones activas del mismo control. Si existen variantes DOM, ocultar de manera coherente la que no está en uso y transferir continuidad sólo si hace falta; dos IDs iguales o dos live regions pueden producir ambigüedad. A menudo una sola estructura flexible conserva mejor identidad que desmontar y recrear el editor en cada ancho.

Revisar movimiento reducido con la especialización temporal. Una señal estática persistente puede conservar dónde quedó un objeto; una animación de interfaz puede retirarse sin retirar el movimiento que se edita como material. No permitir que `animationend` sea requisito para revelar contenido o habilitar una acción.

## Observar acceso con afirmaciones delimitadas

Registrar qué combinación se ejecutó: revisión, navegador, viewport, modalidad de entrada, estado y resultado. Distinguir emulación móvil de dispositivo físico y recorrido de teclado de lectura asistida. Una consulta DOM puede detectar nombres y relaciones; no reproduce lo que anuncia un lector de pantalla en su combinación real.

| Afirmación | Comprobación pertinente | Límite que conservar |
|---|---|---|
| La acción funciona sin arrastre | Ejecutar alternativa de puntero desde el estado inicial y comparar resultado | Teclado por sí solo no prueba esta vía. |
| El teclado mantiene referente | Tab/flechas/activación/retorno; comparar identidad y foco | No demuestra recepción por tecnologías asistidas. |
| La interfaz explica el fallo | Alcanzar el fallo real, inspeccionar copy/estado y reparación | La comprensión por personas nuevas necesita observación con participantes. |
| La densidad permite actuar | Examinar hitboxes y ejecutar controles próximos a escala real | Medida normativa no demuestra comodidad. |
| La representación alternativa conserva capacidad | Ejecutar misma operación, restricciones y resultados en ambas | No implica vivencia artística idéntica. |

Para perfeccionar, conservar un recorrido fallido y una virtud próxima. Si se arregla foco haciendo todo lineal, volver a examinar la comparación simultánea; si se amplían targets, comprobar que no se roban acciones; si se añade anuncio, comprobar que no interrumpe cada gesto. Detener cuando la relación relevante funciona con evidencia suficiente para el alcance. Una prueba automática favorable puede apoyar el informe; no autoriza declarar conformidad global ni excelencia experiencial.

Fuentes y patrimonio: M1 conocimiento 02, RE-O02/O03/O06 y RE-T06 recuperables mediante el [índice común](../../../shared/heritage-index.md). Los requisitos citados mantienen el alcance de sus fuentes; los mecanismos y ejemplos de realización son síntesis aplicada. Para APIs y ejecución, usar [web nativa](../../../adapters/native-web.md) y [observación](../../../adapters/observation.md).

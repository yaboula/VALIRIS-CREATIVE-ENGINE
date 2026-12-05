# Mecánica temporal aplicada

Recurso para elegir y construir el mecanismo que conserva una relación temporal. Desarrolla RE-T01/T06 y continuidad de RE-O02/O03/O06 con M1 conocimiento 05. Los modelos y ejemplos son instrumentos de realización; los parámetros se juzgan sobre el material, no se heredan como estilo VALIRIS.

## Contenido

- [Descomponer el tiempo que se observa](#descomponer-el-tiempo-que-se-observa)
- [Interpolación interrumpible sin saltos de posición](#interpolación-interrumpible-sin-saltos-de-posición)
- [Conservar velocidad y decidir límites](#conservar-velocidad-y-decidir-límites)
- [Gesto y correspondencia directa](#gesto-y-correspondencia-directa)
- [Layout, anclajes y FLIP](#layout-anclajes-y-flip)
- [Scroll, geometría y retorno](#scroll-geometría-y-retorno)
- [Coste, tirones y latencia](#coste-tirones-y-latencia)
- [Comprobar el pasaje que sostiene la afirmación](#comprobar-el-pasaje-que-sostiene-la-afirmación)

## Descomponer el tiempo que se observa

Una acción puede contener latencia de entrada, cálculo, espera externa, actualización del estado y presentación. Un efecto de 160 ms que empieza 400 ms tarde no equivale a una respuesta de 560 ms iniciada inmediatamente. Registrar qué evento empieza cada tramo. No restar o acelerar al azar hasta obtener una cifra agradable.

En una operación remota, reconocer la intención localmente y mantener pendiente veraz hasta el hecho que la confirma. Si el resultado llega durante una salida, aplicar el estado correcto aunque la escena cambie. La propiedad que guarda el modelo no debe depender del callback temporal; el callback puede retirar una copia visual o liberar un recurso propio, con protección frente a revisión obsoleta.

Para un instrumento, distinguir latencia del control, latencia de la previsualización y latencia de la versión final. Mostrar qué versión se oye o ve. Un valor visual inmediato con resultado anterior puede servir si conserva esa condición; presentarlos como simultáneos engaña sobre la relación que se está explorando.

Determinar qué reloj gobierna cada relación. `performance.now()` sirve a intervalos de animación del documento; el tiempo del audio o vídeo gobierna su posición material. Un contador de frames presupone frecuencia estable y cambia duración bajo carga. No usar `frames += 1` como único reloj de una secuencia que deba durar un intervalo definido.

## Interpolación interrumpible sin saltos de posición

Una animación tiene valor actual, objetivo y modelo. Al cambiar objetivo, conservar el valor presentado antes de retirar la animación anterior. Fijar siempre un estado final correcto en el estilo o modelo de la aplicación para que ausencia de animación no deje un estado intermedio.

El siguiente ejemplo realiza **sólo una traslación horizontal de un wrapper dedicado**. No usarlo sobre un nodo cuyas otras transformaciones pertenezcan a otro mecanismo. Conserva posición al retargeting; no conserva por sí mismo velocidad. `durationMs` y `easing` son decisiones del caso y deben pasarse explícitamente.

```js
function makeHorizontalRetargeter(element) {
  let running = null;
  return function moveTo(targetPx, { durationMs, easing, reduced = false }) {
    if (!Number.isFinite(targetPx) || !Number.isFinite(durationMs) || durationMs < 0) {
      throw new TypeError("Objetivo y duración deben ser valores finitos válidos");
    }
    const from = getComputedStyle(element).transform;
    const to = `translateX(${targetPx}px)`;
    element.style.transform = to;
    const previous = running;
    running = null;
    if (previous) previous.cancel();
    if (reduced || durationMs === 0 || !element.animate) {
      return Promise.resolve({ kind: "settled", targetPx });
    }
    const animation = element.animate(
      [{ transform: from === "none" ? "translateX(0px)" : from }, { transform: to }],
      { duration: durationMs, easing, fill: "none" }
    );
    running = animation;
    return animation.finished.then(
      () => {
        if (running === animation) running = null;
        return { kind: "settled", targetPx };
      },
      error => {
        if (error.name === "AbortError") return { kind: "cancelled", targetPx };
        throw error;
      }
    );
  };
}
```

El objeto semántico debe cambiar por su operación, antes o independientemente de este efecto. Un resultado `settled` sólo describe esta presentación. `cancelled` no dice si una operación de negocio fue anulada. En un componente con ciclo de vida, conservar un método de limpieza o cancelar el efecto al desmontar; si necesita notificar limpieza, distinguirla de finalización normal.

Leer el valor antes de `cancel()` es decisivo: cancelar retira el efecto y puede revelar el estilo final. La promesa `finished` puede rechazarse con `AbortError`; capturar la cancelación esperada sin ocultar otros errores. Si se usa `commitStyles()` en otro mecanismo, recordar que escribe valores computados inline: puede fijar una geometría que después debía responder a CSS. No conservar indefinidamente efectos con `fill` sólo para sostener el estado final. Fuentes puntualmente contrastadas: [cancel](https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel) y [commitStyles](https://developer.mozilla.org/en-US/docs/Web/API/Animation/commitStyles).

**Duración al retargeting.** Reutilizar la duración completa para una distancia residual minúscula puede hacer que el objeto se arrastre al final. Escalar duración por distancia puede conservar una velocidad media aproximada, pero una fórmula lineal puede producir cambios bruscos en casos cortos. Elegir límites y curva según la relación observada; no confundir esa corrección con continuidad física. Para responder a una mano o a impulsos, conservar velocidad suele ser mejor fundamento.

**Inversión del mismo efecto.** Revertir una animación existente puede conservar su progreso temporal, pero sólo sirve si sus extremos y su función siguen siendo los correctos. Si cambió contenido, tamaño o destino, el efecto antiguo puede representar otra geometría. No sustituir todo retargeting por `reverse()` sin comprobar esas condiciones.

## Conservar velocidad y decidir límites

En el muelle lineal ideal:

```text
aceleración = (−k · (posición − objetivo) − c · velocidad) / m
razón de amortiguamiento = c / (2 · sqrt(k · m))
```

`k`, `c` y `m` forman un sistema; variar sólo rigidez puede cambiar también oscilación y tiempo de asentamiento. Al cambiar objetivo, conservar posición y velocidad del instante actual si la continuidad física pertenece al gesto. Inicializar otra vez `velocity = 0` introduce una frenada aunque el objeto no salte. Un muelle gobernado por duración puede responder de forma distinta del físico: verificar el tipo que ofrece la versión concreta del adaptador.

Si se integra numéricamente, usar tiempo transcurrido, unidades consistentes y pasos suficientemente pequeños para el modelo. Un `dt` muy grande al volver de una pestaña suspendida puede explotar una integración explícita. Elegir una política: pausar el instrumento, reconciliar con el reloj pertinente o avanzar con una solución estable. Recortar `dt` evita ciertos saltos numéricos pero hace que el modelo deje de seguir tiempo real; esa pérdida debe corresponder al propósito. No presentar esa defensa como precisión física garantizada.

Determinar cuándo asentarse por tolerancias de posición **y** velocidad relacionadas con la escala visible y el dominio. Forzar reposo sólo porque pasó un tiempo puede cortar un movimiento válido. Dejar una vibración subpíxel perpetua mantiene trabajo y puede producir ruido visual. Al asentar, fijar el valor final y liberar el ciclo de actualización cuando no haya actividad.

Para inercia, separar tramo libre, encuentro con límite y adopción. Un rebote hacia un destino inválido puede parecer aceptación si la señal final no distingue la restricción. Mantener el valor adoptado en el modelo; la excursión elástica de presentación puede excederlo si está concebida y no falsifica la medida. En un control científico, deformar la posición representada podría ser inaceptable; en un cajón expresivo puede ser pertinente.

Si hay snap, elegir entre destinos admitidos y comunicarlo. Una frontera visual debe corresponder a la frontera operable; cambiar de destino al final sin indicio puede volver impredecible el gesto. Conservar magnitud y dirección de liberación cuando importe, y admitir alternativa exacta para quienes no utilizan impulso. El movimiento no debe aumentar autoridad: una tarjeta que aterriza en «publicado» no publica por física.

## Gesto y correspondencia directa

Definir función y dominio antes de suavizar. Para una magnitud acotada, una correspondencia simple puede ser:

```text
u = clamp((posiciónLocal − inicio) / longitud, 0, 1)
valor = mínimo + u · (máximo − mínimo)
```

La fórmula requiere longitud no nula y el mismo sistema de coordenadas. Para parámetros perceptivos o escalas logarítmicas, elegir otra función fundada y mantener etiqueta/unidad comprensible. No asumir que una posición intermedia representa una mezcla percibida intermedia ni que interpolar valores produce una transición artísticamente continua.

Conservar qué queda fijo: fuentes y mezcla; trayectoria y fuentes; posición o velocidad; proporción o distancia absoluta. Al cambiar una fijación, puede cambiar la operación. Separar parámetros provisionales del valor comprometido cuando esa distinción exista. Si la previsualización asíncrona tarda, mantener identidad de solicitud y versión de salida para que una respuesta antigua no siga al gesto nuevo.

Usar captura para continuidad del puntero, contemplando `pointercancel`, pérdida de captura y referentes retirados. No confundir captura con destino bajo el puntero. Mantener la política de desplazamiento y zoom que necesita el resto de la página. Los detalles de semántica y alternativa de puntero/teclado pertenecen a [interacción y acceso](../../valiris-interaccion-acceso/references/access-and-input.md), que debe operar sobre los mismos datos.

El suavizado visual puede filtrar ruido de entrada y también introducir retraso. Si el usuario está editando un valor exacto, mostrar de forma coherente el valor editado y no otro suavizado que llega después. Si el material deliberadamente tiene inercia, esa resistencia puede constituir la operación; la salida debe seguir siendo controlable. No guardar cada oscilación motora como una decisión artística sin una política de registro pertinente.

## Layout, anclajes y FLIP

Antes de transformar, elegir el referente que la persona debe seguir. Al abrir una pieza, puede importar su imagen; al reordenar una lista, la identidad de la fila; al desplegar detalle, el encabezado. La similitud geométrica de dos rectángulos no demuestra continuidad si cambiaron sus contenidos o datos.

Una implementación FLIP puede:

1. Medir el rectángulo inicial del objeto identificado.
2. Aplicar el layout final y medir su rectángulo final.
3. Calcular traslación y, si conviene, escala inversas.
4. Presentar el objeto final transformado al lugar inicial.
5. Animar la transformación a identidad, con limpieza e interrupción previstas.

Mantener medidas en la misma referencia de scroll y sin mezclar viewport/documento. Si el objeto o su ancestro ya tiene transformaciones, componerlas explícitamente o usar un wrapper dedicado. Agrupar lecturas y escrituras evita forzar layout en cada elemento. Una lista grande puede requerir animar sólo lo visible y relevante; no generar cientos de capas por reflejo.

Escalar el contenedor escala también texto, borde y sombra. Si ese estiramiento destruye la cualidad, mantener el contenido interior a escala, animar sólo la envolvente, recortar o hacer un relevo de contenidos que conserve el anclaje. Un crossfade puede evitar deformación, pero superponer dos bloques de texto causa un instante ilegible; ajustar coexistencia y fondo. No aplicar el mismo recurso automáticamente a toda expansión.

Probar títulos cortos/largos, cambio de fuente, imágenes con proporciones distintas y contenido que llegue durante el efecto cuando sean condiciones reales. Si las líneas saltan en el momento equivocado, decidir cuándo el texto adopta el layout final y cómo se hace comprensible el cambio. Congelar geometría puede ayudar al pasaje y fallar después ante reflujo; liberar la fijación al terminar o cancelar.

En transiciones basadas en snapshots, comprobar qué sigue vivo e interactuable. Una copia visual puede parecer un control pero no serlo. En transiciones de elementos vivos, comprobar hitboxes durante transformaciones y el momento de retirar nodos. Elegir API nativa, biblioteca o CSS por esas consecuencias, soporte real y coste, no por una comparación comercial heredada. [Adaptador temporal](../../../adapters/motion.md).

## Scroll, geometría y retorno

Una entrada en viewport puede disparar un efecto independiente; un vínculo continuo asigna estado a la posición. En el segundo, retroceder debe recorrer la relación prevista. No añadir suavizado que continúe mostrando estados futuros después de detenerse si eso contradice la lectura.

Definir inicio y fin mediante relaciones del contenido: por ejemplo, desde que el encabezado alcanza una referencia hasta que termina la región explicativa. Medir después de disponer de dimensiones relevantes y actualizar cuando cambien. Fuentes, imágenes, contenido expandido y rotación pueden mover el dominio. Si el rango queda en cero, elegir un estado estable; no propagar `NaN` a las transformaciones.

Evitar realimentación accidental: si el progreso altera la misma altura con la que se calcula, el dominio puede moverse al moverse la escena. Separar región que determina avance y elemento presentado, o modelar la dependencia deliberadamente. Un contenedor sticky necesita espacio y ancestros compatibles; si no se pega, inspeccionar su scroll real antes de incrementar z-index.

Entrar mediante ancla, recargar a mitad y volver con historial son situaciones diferentes del recorrido desde arriba. Reconstruir el estado desde posición real, no desde eventos que quizá ya no ocurran. Mantener lectura útil sin la animación si el mecanismo funciona como mejora. Si la transformación es la capacidad, ofrecer pasos o posición que permitan explorarla en otra modalidad.

## Coste, tirones y latencia

Relacionar el defecto observado con fases de trabajo: JavaScript, estilo, layout, paint, composición, decodificación o carga de recursos. Una animación entre dos valores numéricos simples puede retrasarse por trabajo ajeno en el hilo. Un test que termina rápido no mide fluidez.

Favorecer transformaciones y opacidad cuando conservan la materia deseada. No asumir que una capa compuesta es gratis: tamaño, filtros, sombras, rasterización y presión de memoria importan. `will-change` es una indicación, no una garantía; usarlo sólo donde tenga efecto útil y retirar preparaciones permanentes innecesarias. [Guía de rendimiento de animaciones](https://web.dev/articles/animations-guide).

Intervenciones que pueden conservar carácter:

| Causa localizada | Intervención | Relación que volver a examinar |
|---|---|---|
| Textura repintada con cada puntero | Separar textura estática del objeto móvil | Grano, profundidad y anclaje sensibles. |
| Lectura/escritura alternadas por elemento | Medir en lote y aplicar en lote | Geometría correcta bajo scroll y contenido variable. |
| Render de toda una escena por cada muestra | Actualizar el valor localizado o el mecanismo temporal apropiado | Sincronía entre presentación y estado adoptado. |
| Muchos bucles fuera de vista | Pausar trabajo que no sostiene una relación activa | Continuidad al volver; no perder posición del medio. |
| Decodificación en primer contacto | Preparar el recurso pertinente antes de la acción si el coste lo justifica | Uso de memoria, red y demora real del primer contacto. |

Observar condiciones equivalentes antes/después. Emulación de CPU ayuda a repetir una carga, pero no reproduce pantalla, GPU, térmica, red y entrada de un dispositivo físico. Un promedio puede ocultar un bloqueo breve durante la acción decisiva. Conservar el pasaje y la traza que permitan relacionar causa e intervención, sin convertir métricas en juicio artístico.

## Comprobar el pasaje que sostiene la afirmación

Elegir situaciones que discriminen la promesa del mecanismo: inversión antes de llegada; varios objetivos seguidos; cancelación; contenido que cambia; preferencia reducida; retorno tras suspensión cuando sea relevante. No ejecutar toda esa lista para un cambio de color aislado.

Para retargeting, medir valor presentado antes/después de cambiar objetivo en la misma fase y comprobar llegada al último objetivo. Eso puede acreditar ausencia de un salto numérico y control de callbacks; no acredita ritmo logrado. Para continuidad de velocidad, muestrear posición/tiempo con precisión adecuada y examinar su derivada junto al material. Muestreos ruidosos o poco frecuentes pueden crear discontinuidades aparentes.

Conservar reproducción temporal o registro útil y declarar cómo se examinó. Una captura estable puede desactivar animaciones; una película de snapshots no garantiza continuidad observada. `page.screenshot()` y las aserciones visuales de Playwright tienen políticas temporales distintas, recogidas en M1 y en [observación](../../../adapters/observation.md). No usar una herramienta de regresión estática para afirmar calidad del recorrido.

El cierre debe distinguir: estado semántico correcto; respuesta a interrupción ejecutada; continuidad numérica medida; pasaje visual observado; ritmo juzgado; dispositivo físico probado. Una evidencia no sustituye otra. Las limitaciones pendientes tienen objeto concreto, no un descargo genérico.

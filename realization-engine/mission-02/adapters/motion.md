# Movimiento: autoridad de estado y presentación temporal

Partir del oficio de Movimiento y medios temporales: propósito, modelo de tiempo, relación con gesto, interrupción y modalidad alternativa. Este adaptador traduce esas decisiones a Web Animations y Motion. No prescribe animar ni convierte una duración en estándar de calidad.

## Elegir una primitiva por la relación

| Relación | Primitiva candidata | Condición que cambia la elección |
|---|---|---|
| Cambio simple de presentación | Transición CSS | La inversión y composición de propiedades deben conservar continuidad suficiente. |
| Trayecto con control explícito | Web Animations | Necesita play/pause/cancel o manipular una animación concreta. |
| Respuesta con dinámica de muelle | Motion u otro integrador adecuado | Parámetros, retarget y velocidad deben corresponder al gesto; observar, no inferir por nombre. |
| Valor continuo durante arrastre | MotionValue o estado transitorio nativo | La posición visual no es por sí sola el valor autoritativo del documento. |
| Medio audiovisual | Reloj del medio y APIs de reproducción | Una transición CSS no sincroniza por sí sola audio y vídeo. |

El mismo valor no debe tener autores simultáneos sin acuerdo. Usar un elemento dedicado a la traslación si otro necesita escala/rotación. Si layout y gesto requieren distintas coordenadas, conservar esa separación; añadir wrappers sólo donde expresa esa realidad.

## Web Animations: retarget sin volver al origen

El ejemplo [motion-position.mjs](examples/motion-position.mjs) implementa presentación horizontal sobre un elemento dedicado. Captura la posición actualmente renderizada, cancela la animación anterior, coloca el destino en el estilo base y anima desde la posición capturada. La finalización no modifica datos del dominio. **Conserva posición al cambiar objetivo, no continuidad de velocidad.** Esa limitación puede ser aceptable para una ficha que cambia de lugar y no para un instrumento físico que exige inercia.

```js
import { createPositionAnimator } from './motion-position.mjs';
const presentation = createPositionAnimator(document.querySelector('.moving-layer'), {
  duration: 260, easing: 'cubic-bezier(.2,.7,.2,1)',
});
presentation.present(180);
// Si cambia la intención durante el trayecto:
presentation.present(40);
// En desmontaje:
presentation.dispose();
```

`260` ms es una decisión ilustrativa del ejemplo. Ajustar distancia, jerarquía, ritmo y contexto. La capa debe contener sólo la transformación horizontal que controla el helper: éste no conserva rotación, escala ni perspectiva preexistentes. Si esas relaciones importan, componer espacios o ampliar el modelo explícitamente. No insertar la rutina en un elemento cuyo transform ya tiene otro dueño.

El helper atiende cambios en `prefers-reduced-motion` y presenta inmediatamente el objetivo cuando se activa reducción. No suprime estados ni la operación; la adecuación de esa alternativa depende del encargo. Una preferencia de reducción no tiene por qué exigir quietud absoluta en cualquier medio. La API nativa `animate` crea y reproduce una animación; capacidades y soporte concretos permanecen sujetos al navegador. [Referencia consultada](https://developer.mozilla.org/en-US/docs/Web/API/Element/animate).

**Observar.** Interrumpir al principio y a mitad, cambiar de dirección, alternar preferencia durante actividad, desmontar y repetir. Verificar posición antes/después del retarget, estado final y ausencia de callbacks que confirmen una operación inexistente. Para cualidad temporal, examinar reproducción o secuencia con tiempos; una captura del final sólo acredita ese estado.

## Motion: dinámica sin una segunda verdad del documento

Comprobar paquete y versión antes de importar. La documentación actual utiliza `motion/react`; un proyecto con `framer-motion` conserva su contrato hasta una migración deliberada. No asumir compatibilidad de rutas por similitud de nombres. El fragmento siguiente está documentado, no ejecutado como stack React/Motion en los casos nativos:

```tsx
import { motion, useReducedMotion } from 'motion/react';

export function MovingReference({ targetX, children }) {
  const reduced = useReducedMotion();
  return <motion.div initial={false} animate={{ x: targetX }}
    transition={reduced
      ? { duration: 0 }
      : { type: 'spring', stiffness: 260, damping: 30, mass: .9 }}>
    {children}
  </motion.div>;
}
```

`targetX` debe venir de una decisión coherente del producto. No guardar en el documento cada paso del muelle ni usar `onAnimationComplete` como confirmación de servidor. Los parámetros ilustran una familia dinámica; observar respuesta a la distancia y cambios de objetivo antes de adoptarlos. Una duración aparente semejante puede producir otra aceleración y sensación.

Los MotionValues pueden actualizar propiedades visuales sin provocar un render de React en cada cambio; mantienen valor y velocidad. Utilizarlos en gesto o relaciones continuas cuando ese mecanismo sirve, conservando el compromiso del documento por separado. Suscribirse y limpiar según lifecycle; no crear un ciclo entre un MotionValue y el estado que lo alimenta. Fuente primaria puntual: [Motion values](https://motion.dev/docs/react-motion-value).

`useReducedMotion` permite adaptar lógica según preferencia y responde a cambios. Mantener significado de estado, referente y acceso al cambiar presentación. No resolver todos los casos reduciendo duración a un número minúsculo: una gran traslación rápida puede seguir siendo problemática. [Hook consultado](https://motion.dev/docs/react-use-reduced-motion).

## Presencia, salida y operaciones

Un elemento retirado del conjunto de trabajo puede permanecer visible durante su salida. Decidir qué pasa con foco y operación al retirarlo; no permitir actuar sobre una pieza eliminada porque sigue pintándose. Si se usa AnimatePresence, claves y política de desmontaje deben corresponder a entidad y alcance. Revisar la API de la versión efectiva cuando se necesite controlar presencia; no inferirla de un ejemplo ajeno.

Para movimiento de layout, medir/identificar origen y destino cuando ambos existan. Un nodo reemplazado por otro de identidad diferente no gana continuidad semántica porque se anime entre rectángulos. La geometría FLIP puede conservar una apariencia de movimiento mientras estira tipografía; comprobar esa distorsión y separar superficie/texto si el lenguaje requiere otra materialidad.

Si una interrupción cambia objetivo, preservar posición y, cuando la cualidad lo requiera, velocidad. Un reinicio desde cero produce salto; concatenar animaciones puede crear retraso respecto de intención. Un sistema de muelle puede conservar mejor cierta continuidad, pero tampoco decide cuándo debe cortar en seco una acción de seguridad o un cambio de ámbito. La condición de aplicación procede del oficio temporal.

## Medios y relojes

Separar tiempo de operación, animación y medio. Para una secuencia sincronizada con vídeo, usar el reloj del medio y manejar pausa, seek, velocidad y buffering; `setTimeout` de inicio no garantiza sincronía futura. Para audio, registrar qué se generó, qué pudo reproducirse y si hubo escucha efectiva. Un archivo WAV válido no acredita mezcla ni cualidad sonora. Conservar controles, niveles, subtítulos o alternativas pertinentes al contenido.

No reproducir automáticamente medios por tener una API disponible. Las restricciones del navegador y la actividad determinan cómo iniciar y recuperar. Un rechazo de reproducción requiere un estado comprensible; un medio no decodificable no debe dejar al usuario en «cargando» indefinidamente. El capítulo temporal profundo conserva técnicas y límites del patrimonio; este adaptador no convierte capacidad documentada en escucha observada.

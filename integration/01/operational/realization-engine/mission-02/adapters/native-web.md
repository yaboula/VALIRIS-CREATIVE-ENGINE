# HTML, CSS y JavaScript: relaciones nativas

Usar este adaptador cuando la plataforma pueda realizar directamente la composición o la operación. Evitar un framework adicional si no resuelve una necesidad; conservar el framework existente cuando cambiarlo no aporte al encargo. Base intelectual: capítulos aplicados 01/02/03/04 y RE-M, RE-O. La capacidad de cada API se comprueba por función y navegador efectivo.

## Composición que responde al espacio local

Una composición de texto y material puede mantener relación asimétrica sin anchos fijos. El siguiente ejemplo propone una relación concreta, no una estética de VALIRIS:

```css
.study { container-type: inline-size; }
.study__layout {
  display: grid;
  grid-template-columns: minmax(0, 1.4fr) minmax(14rem, .8fr);
  gap: clamp(1.25rem, 3cqi, 3rem);
  align-items: start;
}
.study__layout > * { min-inline-size: 0; }
.study__title {
  font-size: clamp(2.4rem, 1.5rem + 4cqi, 6rem);
  line-height: .96;
  max-inline-size: 11ch;
  overflow-wrap: break-word;
}
.study__image { display: block; inline-size: 100%; block-size: auto; }
@container (inline-size < 42rem) {
  .study__layout { grid-template-columns: minmax(0, 1fr); }
  .study__title { max-inline-size: 16ch; }
}
```

Los valores necesitan juicio visual y contenido real. Si la simultaneidad es constitutiva, apilar puede ser una pérdida y debe elegirse otra adaptación. `cqi` depende del contenedor: verificar soporte y contención; ofrecer una regla base en `rem`/viewport si el objetivo incluye un navegador que carece de ella. No añadir `container-type` al mismo elemento cuya anchura intrínseca se pretendía usar sin examinar la consecuencia.

Para un overflow, inspeccionar rectángulos y estilo calculado del contenido que lo causa. `minmax(0,1fr)` resuelve un mínimo de pista, no una imagen rígida ni una palabra mal tratada. `overflow:hidden` puede cortar foco y contenido; no usarlo como arreglo global. Mantener el DOM en orden coherente con lectura/teclado cuando la disposición cambie.

**Observar.** Anchura mínima pertinente, zoom, texto largo, fuentes reales y medio cargado/tardío. Examinar agrupación y carácter además de `scrollWidth <= clientWidth`. Un fondo decorativo puede desbordar legítimamente; distinguir ese caso del contenido inaccesible.

## Un gesto pertenece a un dominio y un espacio de coordenadas

Para un instrumento horizontal, convertir posición local a valor normalizado; usar el valor del documento como destino confirmado y otro valor durante el gesto si la actividad distingue preview/compromiso. Este fragmento supone `surface`, `preview`, `commit` y `restore` propios del producto, no funciones de la plataforma:

```js
let gesture = null;
surface.style.touchAction = 'pan-y'; // conserva scroll vertical si ese contrato sirve
const toUnit = event => {
  const rect = surface.getBoundingClientRect();
  if (rect.width <= 0) return null;
  return Math.max(0, Math.min(1, (event.clientX - rect.left) / rect.width));
};
surface.addEventListener('pointerdown', event => {
  if (gesture || !event.isPrimary || (event.pointerType === 'mouse' && event.button !== 0)) return;
  const value = toUnit(event);
  if (value === null) return;
  gesture = { pointerId: event.pointerId };
  surface.setPointerCapture(event.pointerId);
  preview(value);
});
surface.addEventListener('pointermove', event => {
  if (event.pointerId !== gesture?.pointerId) return;
  const value = toUnit(event); if (value !== null) preview(value);
});
surface.addEventListener('pointerup', event => {
  if (event.pointerId !== gesture?.pointerId) return;
  const value = toUnit(event);
  gesture = null; // antes de liberar: lostpointercapture ya no debe cancelar
  if (surface.hasPointerCapture(event.pointerId)) surface.releasePointerCapture(event.pointerId);
  if (value !== null) commit(value); else restore();
});
const cancel = event => {
  if (event.pointerId !== gesture?.pointerId) return;
  gesture = null; restore();
};
surface.addEventListener('pointercancel', cancel);
surface.addEventListener('lostpointercapture', cancel);
```

La guardia `gesture` conserva un único propietario durante la operación: `isPrimary` se define por tipo de puntero, de modo que un toque y un ratón pueden ser primarios simultáneamente. Esta receta no admite gestos de varios punteros; para ellos se necesita un registro y una política de combinación explícitos. No usar esa política en un instrumento cuyo trazo o sonido ocurre durante contacto y constituye ya la acción. No convertir una cancelación de preview en reversión de efectos externos. Un contenedor transformado con rotación requiere otra transformación de coordenadas; restar el bounding box no recupera todos los espacios posibles. Resolver esa geometría antes de prometer precisión.

Proveer teclado o control nativo ligado al mismo valor y transformación. Si se usa un slider propio, implementar su semántica, valor, rango, nombre y teclas; preferir `<input type="range">` cuando conserva la operación. Si la capacidad necesita una trayectoria, el número final puede ser una alternativa incompleta. Probar cancelación, salida del elemento, segunda entrada y scroll real.

## Datos, asincronía y persistencia

Usar el módulo [continuity.mjs](examples/continuity.mjs) como ejemplo de lecturas reemplazables, no como una capa obligatoria. Importación:

```js
import { makeLatestQuery, readDraft, writeDraft } from './continuity.mjs';
const latest = makeLatestQuery(async (query, { signal }) => {
  const response = await fetch('/api/search?q=' + encodeURIComponent(query), { signal });
  if (!response.ok) throw new Error('HTTP ' + response.status);
  return validateResponse(await response.json());
});
const result = await latest.run(searchText);
if (result.kind === 'value' && latest.isCurrent(result)) renderResult(result.value);
if (result.kind === 'error' && latest.isCurrent(result)) renderError(result.error);
// Los demás resultados tienen políticas visibles propias: superseded, cancelled.
```

`validateResponse`, `renderResult` y `renderError` son responsabilidades del proyecto. Comprobar vigencia inmediatamente antes de aplicar tanto un valor como un error: otro trabajo pudo comenzar desde su resolución, incluso con el mismo texto de entrada. La generación identifica la ejecución, no sólo su criterio. Mantener disponible un resultado anterior si sigue siendo útil, indicando cuándo pertenece a otro criterio. No usar la query de lectura para descartar escrituras acumulables.

En almacenamiento, mantener versión de esquema y validar IDs/referencias. El ejemplo devuelve `unsupported` sin sobrescribir datos; el UI puede ofrecer recuperación. `saved-local` significa sólo almacenamiento local completado. No simular sincronización de cuenta. Para varias pestañas o personas, definir autoridad y reconciliación; un `storage` event no aporta transacción ni acuerdo.

## URL y formularios

Codificar el contexto compartible con `URL`/`URLSearchParams`, validar al leer y preservar IDs. `pushState` crea un paso de historial; `replaceState` modifica el actual. Elegir por la unidad de regreso, no por el número de componentes. Al `popstate`, reconstruir datos pertinentes y devolver foco/scroll según actividad. Comprobar enlace directo, regreso y recarga cuando estén comprometidos.

Conservar etiquetas asociadas, tipos de input y errores situados. La validación HTML ayuda en formato local; repetir validación y autorización donde se ejecuta una escritura real. Para activar envío equivalente al botón, `requestSubmit()` conserva validación y evento de submit; `submit()` no sigue todas esas condiciones. Evitar convertir cada estado intermedio de escritura en un número final. Conservar borrador cuando falle red o almacenamiento.

## Recursos y límites

Las recetas son originales y adaptables. Fuentes primarias conservadas en Misión 1: [Pointer Events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events), [consultas de contenedor](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries), [History](https://developer.mozilla.org/en-US/docs/Web/API/History_API/Working_with_the_History_API), [requestSubmit](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit), [Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch). Consultar la función exacta y compatibilidad cuando el objetivo la requiera. Las realizaciones del expediente muestran qué partes nativas fueron ejecutadas; este recurso no promete acceso a una API ausente.

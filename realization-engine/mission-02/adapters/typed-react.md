# TypeScript y React: representar diferencias, conservar identidad

Aplicar cuando el proyecto usa estos sistemas o la capacidad necesita un modelo que haga visibles estados incompatibles. No añadirlos a una página simple sólo para cumplir inventario. El núcleo intelectual está en Ingeniería; aquí se traduce a tipos y árbol de render. Base: capítulos aplicados 03/04, RE-O01/O02/O03 y RE-C08.

## Versión y estado

Leer `package.json`, lockfile, `tsconfig`, compilador y renderer reales. La documentación consultada el 3 de diciembre de 2026 muestra React 19.3; eso no instala React ni valida compatibilidad de una aplicación. Los fragmentos siguientes son integración documentada sin ejecución de ese stack en los ejemplos nativos. No mezclar un ejemplo de React con runtime ausente ni presentar tipado como validación de datos externos.

## Tipar la continuidad que importa

Una unión discriminada obliga a tratar distinciones útiles. Mantener datos anteriores durante actualización si el producto lo permite:

```ts
type Snapshot<T> = { revision: string; value: T };
type RemoteRead<T> =
  | { kind: 'idle' }
  | { kind: 'pending'; queryId: number; previous?: Snapshot<T> }
  | { kind: 'ready'; queryId: number; snapshot: Snapshot<T> }
  | { kind: 'failed'; queryId: number; previous?: Snapshot<T>; reason: string };

function impossible(value: never): never {
  throw new Error('Estado no tratado: ' + JSON.stringify(value));
}

function label<T>(state: RemoteRead<T>): string {
  switch (state.kind) {
    case 'idle': return 'Sin consulta';
    case 'pending': return state.previous ? 'Actualizando la copia visible' : 'Buscando';
    case 'ready': return 'Consulta completa';
    case 'failed': return state.previous ? 'La copia sigue disponible; no pudo actualizarse' : state.reason;
    default: return impossible(state);
  }
}
```

Este modelo no sirve tal cual para escrituras cuyo resultado puede ser desconocido: añadir ese estado y su `operationId`, no ocultarlo como error. Los tipos se eliminan al generar JavaScript; validar un `unknown` en la frontera antes de usarlo. Un `as ResponseType` no es validación. El [Handbook de narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html), consultado puntualmente, fundamenta discriminantes y exhaustividad; el modelo y los mensajes aquí son originales.

## Preservar selección y borrador al cambiar presentación

Separar dato canónico, criterio de vista y decisión local. Derivar la lista filtrada; no mantener otra copia sincronizada con un efecto. Mantener borradores por ID si deben sobrevivir a filtros o paneles desmontados:

```tsx
import { useState } from 'react';
type Work = { id: string; title: string };

export function Workbench({ works }: { works: Work[] }) {
  const [query, setQuery] = useState('');
  const [selectedId, select] = useState<string | null>(null);
  const [drafts, setDrafts] = useState<Record<string, string>>({});
  const visible = works.filter(w => w.title.toLocaleLowerCase().includes(query.toLocaleLowerCase()));
  const selected = works.find(w => w.id === selectedId);
  return <section aria-label="Mesa de edición">
    <label>Buscar <input value={query} onChange={e => setQuery(e.target.value)} /></label>
    <ul>{visible.map(work => <li key={work.id}>
      <button type="button" aria-pressed={selectedId === work.id} onClick={() => select(work.id)}>
        {work.title}
      </button>
    </li>)}</ul>
    {selected && <label>Nota sobre {selected.title}
      <textarea value={drafts[selected.id] ?? ''}
        onChange={e => {
          const text = e.target.value;
          setDrafts(previous => ({ ...previous, [selected.id]: text }));
        }} />
    </label>}
  </section>;
}
```

El ejemplo conserva borradores sólo en memoria de `Workbench`. No conserva trabajo después de desmontar ese propietario ni de recargar. Si el ámbito exige eso, elevar propietario o persistir según contrato. Si una obra se elimina, decidir cómo preservar/retirar su borrador y dónde continuar foco; no tomar el siguiente índice como identidad. El filtrado no elimina selección en este ejemplo; hacer visible ese alcance si importa a la actividad.

React liga estado a posición, tipo y claves del árbol. Una clave por entidad ayuda al reordenar hermanos; no conserva por sí sola un componente movido a otro padre. Si una actividad cambia de entidad y debe reiniciarse, una clave diferente puede ser deliberada. [Documentación de identidad](https://react.dev/learn/preserving-and-resetting-state), consulta puntual del 3 de diciembre de 2026.

## Efectos y prioridades

Colocar consecuencias de una acción en el manejador que conoce su causa cuando corresponde. Usar efectos para sincronizar un sistema externo, con limpieza de suscripción, timer o recurso. No derivar `filteredItems` desde `items` y `query` en otro estado por efecto: añade una actualización y permite una combinación intermedia. Una librería externa o reproducción multimedia sí puede necesitar sincronización explícita.

Para input controlado, mantener la escritura inmediata; retrasar una representación derivada puede ser pertinente si se expresa su estado. `startTransition` prioriza render, no da idempotencia ni orden de negocio. Proteger respuestas con identidad/generación y comprobar condición de versión para escrituras. No inferir que el compilador o la concurrencia elimina trabajo de red, cálculo, layout o pintura. Fuente heredada: [efectos](https://react.dev/learn/you-might-not-need-an-effect) y [transiciones](https://react.dev/reference/react/useTransition).

## Verificación y perfeccionamiento

Ejecutar editar A → ordenar → filtrar → abrir B → volver a A. Examinar texto, selección, cursor y foco. Si el estado correcto existe pero la superficie se reinicia, revisar lifecycle; si la edición se aplica a otro objeto, revisar identidad de acción. Simular respuestas en orden contrario y rechazo tras una segunda edición. La prueba del reducer no reemplaza el recorrido de input.

Optimizar después de localizar el coste. Una derivación pesada puede memoizarse por entradas estables; una API mal modelada puede generar cambios de identidad que anulan el beneficio. Corregir origen y relaciones antes de añadir `useMemo`/`useCallback` indiscriminados. Conservar el carácter y la respuesta del instrumento al reducir coste.

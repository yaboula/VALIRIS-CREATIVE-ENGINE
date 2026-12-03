# Estado, transiciones y recuperación material

## Contenido

- [Propietario y continuidad](#propietario-y-continuidad)
- [Lecturas que se reemplazan](#lecturas-que-se-reemplazan)
- [Escrituras y desenlace desconocido](#escrituras-y-desenlace-desconocido)
- [Persistencia que admite fallos](#persistencia-que-admite-fallos)
- [Deshacer con alcance](#deshacer-con-alcance)
- [Navegación y regreso](#navegación-y-regreso)
- [Pruebas que distinguen causas](#pruebas-que-distinguen-causas)

El núcleo de ingeniería contiene las discriminaciones que deben intervenir desde el principio. Este recurso desarrolla cómo materializarlas cuando una aplicación necesita continuidad real. Base: capítulos aplicados 03/04 y RE-O01–O08, con RE-A01–A03 para respuestas compartidas. Acceso a originales y condiciones en el [índice de patrimonio](../../../shared/heritage-index.md).

## Propietario y continuidad

Elegir propietario por el ciclo de vida de la actividad. Un valor que debe sobrevivir a cambiar de panel no puede depender del panel desmontado. Un valor que debe olvidarse al cambiar de obra no debe heredarse por la posición de una fila. Separar cuatro decisiones que suelen mezclarse:

| Pregunta | Ejemplo | Decisión material |
|---|---|---|
| ¿Qué entidad es? | Pieza `p17`, aunque cambie su título | ID de dominio conservado en selección y operaciones. |
| ¿De qué versión se parte? | Borrador basado en revisión 8 | `baseRevision` separado de la revisión del borrador. |
| ¿A qué ámbito pertenece? | Selección de una comparación | Almacén de esa actividad; no global por defecto. |
| ¿Qué debe sobrevivir? | Volver durante esta sesión, recargar, otro dispositivo | Memoria, URL, almacenamiento local o servicio según el alcance. |

Un dato derivado no necesita almacenamiento independiente si puede reconstruirse de sus fuentes y no guarda una decisión propia. La lista visible se deriva de elementos y criterio; la selección se mantiene por ID incluso si queda fuera del filtro, sólo si esa continuidad está concebida. En ese caso mostrar su alcance sin hacer creer que las acciones actúan únicamente sobre las filas visibles. Si la actividad demanda selección sólo visible, reducirla deliberadamente y comunicar qué cambió.

Una implementación de DOM puede preservar identidad con un mapa `id → nodo`. Actualizar texto, atributos y posición del nodo conserva el control y sus eventos. Sustituir su `outerHTML` pierde la identidad aunque repita el `id`. En React, separar un borrador por entidad del componente que lo presenta evita que una transición entre padres dependa de la clave local. Ninguna técnica obliga a conservar todos los borradores indefinidamente.

**Reparación concreta.** Una cuadrícula ordenada por fecha muestra el texto escrito en otra tarjeta. Si `drafts[index]` contiene la edición, cambiar a `drafts[entityId]` repara identidad del modelo. Si el dato correcto está en el modelo pero el input lo pierde al alternar vista, investigar desmontaje y propiedad del borrador. Si llega una carga posterior que sobrescribe texto, la causa es política de reconciliación; conservar ID no basta.

**Fuentes que cambian mientras se escribe.** Separar la condición actual de la fuente, la revisión que la persona consultó y su escritura propia. Derivar paisaje, ficha, comparación y referencia guardada de una misma condición de fuente; corregir sólo el aviso del ensayo deja otras vistas afirmando información retirada. Permitir consultar una copia anterior cuando el contrato lo admite, pero distinguirla de vigencia actual. Una retirada que exige eliminar un extracto debe depurarlo también del historial de deshacer; la inversa no puede resucitarlo. Conservar, en cambio, las notas propias posteriores a la referencia. Hacer esa reconciliación al cambiar la condición o cargar el documento, no como un efecto secundario del render. [Claros](../../../cases/claros/CASE.md) desarrolla esta separación material.

## Lecturas que se reemplazan

Una consulta nueva puede invalidar la anterior. Dar a cada lectura una generación y conservar copia válida mientras se actualiza cuando tenga sentido. La cancelación reduce trabajo; el chequeo de generación protege contra dependencias que ignoran la señal o ya acabaron. Conservar generación también en el error: un fallo resuelto que se presenta tarde puede desplazar indebidamente el éxito de un reintento con la misma entrada. Comprobar vigencia inmediatamente antes de aplicar cualquiera de los dos desenlaces. El módulo [continuity.mjs](../../../adapters/examples/continuity.mjs) contiene una implementación pequeña de esa política y sus pruebas.

```js
let generation = 0;
let controller;

async function showSearch(query) {
  const myGeneration = ++generation;
  controller?.abort();
  controller = new AbortController();
  showPending(query); // no borrar necesariamente la copia útil anterior
  try {
    const response = await fetch('/api/search?q=' + encodeURIComponent(query), {
      signal: controller.signal,
    });
    if (!response.ok) throw new Error('HTTP ' + response.status);
    const raw = await response.json();
    const data = validateSearchResult(raw); // validación real de frontera
    if (myGeneration !== generation) return;
    showResult({ query, data });
  } catch (error) {
    if (myGeneration !== generation || error.name === 'AbortError') return;
    showRefreshFailure({ query, cause: error });
  }
}
```

`showPending`, validación y render pertenecen al producto; no son APIs provistas por la colección. Al desmontar, incrementar generación y abortar. Si hay debounce, cancelar el temporizador también: abortar una petición no cancela una futura petición programada. Distinguir resultados de la consulta confirmada y texto que sigue cambiando si su desajuste puede inducir error.

No aplicar este esquema a toda escritura. Añadir dos piezas son dos actos acumulables; la segunda no invalida automáticamente la primera. Actualizar una misma preferencia puede admitir reemplazo si el servicio y el dominio lo garantizan. Una transacción con varios objetos necesita una unidad de confirmación distinta.

## Escrituras y desenlace desconocido

Un ciclo robusto conserva la operación que la persona solicitó. Usar un ID estable para un mismo intento semántico si el servicio admite idempotencia. Un reintento de esa misma intención conserva ID; un nuevo acto deliberado recibe otro. Comprobar permisos e input en servidor y, cuando importe, comparar `baseRevision` con la versión vigente. Un error 409 puede permitir conservar borrador, mostrar diferencia y decidir reconciliación; no debe convertirse en «campo inválido».

| Resultado material | Estado honesto | Continuación |
|---|---|---|
| Rechazo explícito antes de efecto | Rechazado, con causa | Reparar o abandonar conservando trabajo útil. |
| Confirmación con versión | Confirmado en esa revisión | Incorporar respuesta canónica; revisar proyecciones dependientes. |
| Timeout tras enviar | Desenlace desconocido | Consultar operación por ID o explicar incertidumbre antes de repetir. |
| Cancelación de espera local | Espera detenida | No afirmar reversión remota; consultar si existe efecto posible. |
| Éxito parcial permitido | Partes confirmadas y pendientes | Conservar alcance por parte; no declarar éxito de todo el conjunto. |

Para optimismo, elegir una transformación reversible y una política de rechazo que no destruya acciones posteriores. Conservar `operationId`, base y delta; marcar anticipación si su interpretación importa. Una rollback de snapshot global suele ser incorrecta si otra operación ya modificó el documento. Una cola de operaciones pendientes puede recomponer proyección desde la última versión confirmada, siempre que las operaciones tengan una semántica definida. No construir esa infraestructura para un control puramente local.

**Caso de riesgo.** Guardar A, editar otra vez A y recibir tarde el rechazo del primer guardado. Restaurar la instantánea inicial borra la segunda edición. La respuesta debe localizar la primera operación y conservar la segunda. Si depende de una base invalidada, marcar esa dependencia y ofrecer continuar desde el borrador; no declararla confirmada.

Una interfaz local de demostración puede modelar latencias y fallos para verificar políticas, pero debe nombrar la simulación. Ni un mock ni una prueba del reducer acreditan autorización, idempotencia o persistencia del servidor real.

## Persistencia que admite fallos

Guardar el mínimo documento que conserva la continuación comprometida. Ejemplo: esquema, ID, revisión, elementos y decisiones locales. Excluir estados de puntero, temporizadores, referencias DOM y errores transitorios salvo que el caso exija conservar una incidencia. Usar `schemaVersion` para formato y `revision` para cambios del documento; no sustituir una por otra.

En lectura:

1. Distinguir ausencia de datos de error al acceder al almacenamiento.
2. Parsear sin ejecutar. Verificar estructura, dominios y relaciones.
3. Migrar sólo versiones comprendidas, con una transformación explícita y comprobada.
4. Conservar una versión desconocida sin sobrescribirla. Hacer accesible exportación o recuperación cuando ese soporte exista.
5. Si faltan entidades referidas, resolver esa pérdida según el significado. No reasignar una selección a un vecino por coincidencia de posición.

En escritura, capturar fallo de cuota o permisos, conservar estado en memoria y mostrar alcance. Informar «Guardado en este navegador» sólo si se completó el `setItem` pertinente. Una pestaña nueva del mismo origen puede escribir simultáneamente: localStorage no ofrece compare-and-swap; el evento `storage` notifica cambios pero no resuelve conflictos. Para un editor multiusuario o varias pestañas con garantías, elegir una autoridad transaccional o restringir honestamente el modo. Una base IndexedDB puede ofrecer transacciones locales; no produce coordinación humana ni sincronización remota.

**Recuperación ante formato desconocido.** Mostrar que existe un borrador de otra versión, conservar sus bytes y permitir continuar una sesión temporal sin llamarla restauración. Si el producto permite descartar, esa acción debe ser deliberada y tener el alcance explícito. No guardar defaults durante el bootstrap antes de saber si había datos válidos.

Las pruebas del módulo de ejemplo comprueban ausencia, JSON inválido, referencias duplicadas, versión desconocida, dominio fuera de rango y escritura fallida. Eso verifica un formato reducido; cada producto añade sus propios invariantes y política de privacidad.

## Deshacer con alcance

Definir la unidad según la intención y consecuencias. Mover un grupo puede ser una operación; redactar durante minutos puede necesitar puntos de recuperación; cambiar cada carácter puede conservar historia útil en otro contexto. La unidad no se decide por evento `pointermove` o render.

Una operación local de movimiento puede guardar ID del objeto, valor anterior, valor comprometido y revisión posterior. Antes de deshacer, verificar que ese objeto permanece en la versión esperada. Si otra acción cambió el mismo campo, devolver conflicto; no escribir silenciosamente la posición antigua. Si otra entidad cambió, la inversión localizada puede seguir siendo válida. El ejemplo distribuido usa revisión por elemento para distinguir esas dos situaciones.

La política más general requiere examinar dependencias: si un cambio posterior depende del movimiento, deshacer sólo la coordenada puede romper la relación. El producto puede revertir el conjunto, recalcular derivados, pedir una decisión o impedir la inversión explicando el alcance. No inventar un algoritmo universal de undo colaborativo.

Nombrar lo recuperado y hacer localizable su resultado. No forzar navegación si distrae de un trabajo actual; una señal contextual puede bastar. El foco debe seguir disponible y no regresar a un nodo retirado. Si el resultado está en otra vista, dar una vía reconocible para examinarlo. Recuperar un efecto local no borra lo que otra persona ya vio, descargó o utilizó.

## Navegación y regreso

Elegir qué merece dirección: objeto, actividad, filtro o composición. Validar parámetros y conservar valores desconocidos sólo si el formato prevé extensibilidad. Para criterios que cambian durante escritura puede convenir `replaceState`; para una elección de ámbito puede convenir `pushState`. La semántica de volver gobierna la elección.

Mantener el contexto que el enlace puede transportar y declarar lo que queda local. Un enlace con dos IDs no comparte automáticamente notas privadas ni garantiza que su receptor tenga acceso. Separar navegación (`popstate`, ruta elegida), actualización de datos y apertura de panel. Al volver, restituir referente, scroll y foco según la actividad, comprobando que aún existan.

Tres caminos suelen discriminar un defecto real: iniciar desde la portada, abrir el enlace directamente y volver desde otra vista. Añadir recarga sólo cuando la continuidad prometida la incluya. Un éxito en la navegación ideal por botones no acredita los otros recorridos.

## Pruebas que distinguen causas

| Duda | Preparación mínima | Resultado que cambia la intervención |
|---|---|---|
| Identidad o layout | Editar A, reordenar sin guardar | Si el texto sigue la posición, corregir referencia; si el dato está bien y el input desaparece, corregir lifecycle. |
| Race o muelle | A tarda más que B, registrar generación y objetivo | Si A se aplica después, corregir política; si objetivos son correctos pero trayecto salta, investigar presentación. |
| Pérdida al guardar | Fallar almacenamiento después de editar | Si el borrador sigue visible pero se declara guardado, corregir estado/copy; si se pierde, corregir propietario. |
| Undo demasiado amplio | Mover A, modificar B, deshacer A | B debe permanecer; si A recibió otra modificación, detectar dependencia o conflicto. |
| Recuperación falsa | Abrir datos con esquema posterior | No tratarlos como vacíos ni sobrescribirlos. |
| Continuidad parcial | Abrir enlace en contexto sin borrador | Conservar lo compartible; no afirmar restauración completa. |

Repetir tras la intervención los recorridos afectados y uno cercano con riesgo de regresión. Ampliar pruebas sólo cuando aparezca una razón material. Guardar evidencia de la revisión ejecutada, no resultados de una versión anterior con un nombre nuevo.

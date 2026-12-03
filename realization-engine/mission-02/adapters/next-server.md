# Next.js: ejecución, frescura y recuperación

Usar cuando el proyecto tiene Next.js y su experiencia depende de datos de servidor, rutas o límites de carga. No migrar una aplicación nativa para utilizar este adaptador. Partir del modelo y versión instalados; el nombre del framework no decide qué trabajo se conserva al navegar.

## Condición de versión

La consulta puntual del 3 de diciembre de 2026 mostró documentación App Router v16.5.0. Las páginas de [caching](https://nextjs.org/docs/app/getting-started/caching) y [revalidating](https://nextjs.org/docs/app/getting-started/revalidating) distinguen el modo Cache Components de su modelo anterior. Comprobar `next.config` y el lockfile antes de aplicar directivas o invalidación. No activar un nuevo modelo de caché como efecto secundario de un ajuste visual. Este adaptador contiene integración documentada; no afirma ejecución de un servidor Next.js en la verificación nativa.

## Realizar una frontera útil

Conservar en servidor el acceso a secretos y operaciones autorizadas; pasar al cliente datos mínimos y serializables que necesite el instrumento. Un Client Component puede participar en render inicial: su nombre no significa «sólo navegador». Elegir una isla de interacción cuando mantenga composición y carga; una herramienta completa puede necesitar una superficie cliente mayor sin que eso sea un error por principio. Fundamento heredado: [frontera servidor/cliente](https://nextjs.org/docs/app/getting-started/server-and-client-components).

El límite de espera debe coincidir con una unidad de lectura. Mantener título y navegación durante una carga secundaria cuando aporten contexto. Reservar geometría de material pendiente y hacer operable lo que ya está listo. No fragmentar una misma afirmación entre resultados de revisiones distintas. Si la primera imagen constituye el encuentro artístico, evaluar su prioridad con el juicio visual.

## Ejemplo de guardado que conserva la versión

Esta plantilla presupone que `requireUser`, `parseEdit`, `authorizeEdit`, `repository.updateIfRevision` y `publicWork` **existen en el proyecto y tienen pruebas propias**. Son responsabilidades de autenticación, validación, autorización, transacción y proyección; no APIs de Next ni servicios provistos por la colección.

```ts
'use server';
import { updateTag } from 'next/cache';
import { requireUser, parseEdit, authorizeEdit, repository, publicWork } from './domain';

export async function saveWork(raw: unknown) {
  const user = await requireUser();
  const edit = parseEdit(raw); // id, baseRevision, operationId y campos admitidos
  await authorizeEdit(user, edit.id);
  const result = await repository.updateIfRevision({
    ...edit, userId: user.id,
  });
  if (result.kind === 'conflict') {
    return { kind: 'conflict', current: publicWork(result.current) };
  }
  updateTag('work:' + edit.id);
  return { kind: 'confirmed', operationId: edit.operationId, work: publicWork(result.work) };
}
```

La receta presupone un modo compatible y etiquetas aplicadas a las lecturas relevantes. `updateTag` se documenta para Server Actions y expiración inmediata; `revalidateTag(tag, 'max')` utiliza otra política que puede servir una copia mientras actualiza. Elegir según la experiencia de frescura: quien acaba de guardar puede necesitar ver su cambio, mientras un catálogo público puede admitir demora. Estas APIs no realizan la transacción, idempotencia ni autorización del repositorio.

La plantilla no trata «conflict» como fallo de validación del formulario. Conservar borrador y base para comparación. Definir qué hacer si el almacenamiento confirmó pero la invalidación falló: el efecto puede existir aunque la proyección quede vieja. Dar identidad a la operación permite reconciliar; no repetir una escritura porque no apareció un toast.

## No confundir las copias

Para cada proyección visible, identificar su origen y revisión: respuesta de acción, dato cacheado de servidor, copia cliente, estado derivado y borrador. Una recarga global puede borrar la edición y ocultar la discrepancia. Reparar la invalidación o reconciliación de la copia concreta. Si lista e inspector comparten entidad, conservar ID y decidir qué cambios afectan cada uno.

Una política de frescura no es una política de privacidad. No cachear una respuesta específica de usuario bajo una clave compartida insuficiente. No enviar el registro completo al cliente para facilitar una etiqueta. Comprobar autoridad dentro de cada entrada remota, aunque el botón no sea visible. Base de Misión 1: [data security](https://nextjs.org/docs/app/guides/data-security).

## Errores, navegación y prueba

Tratar errores esperados como resultados operables cuando corresponda; conservar trabajo del formulario. Reservar los límites de error para las excepciones que realmente capturan en la versión efectiva. Un boundary no es garantía de captura de todos los eventos o promesas. Comprobar el alcance de `error`/recuperación del proyecto antes de añadir un reset que destruya contexto. Fuente heredada: [error handling](https://nextjs.org/docs/app/getting-started/error-handling).

Probar guardado con revisión vigente, revisión obsoleta, respuesta tardía después de cambiar de entidad, retorno del historial y enlace directo. Examinar qué revisión muestra cada superficie, qué borrador permanece y cuál es el destino de foco. Cuando exista autenticación real, verificar denegación en servidor además de apariencia del control. Un mock comprueba la política local; no acredita el backend ni un despliegue no ejecutado.

Si una caché no tiene significado claro para el objeto, comenzar por una lectura correcta y medible. Si la incertidumbre es documentación de versión, resolver esa API concreta. Evitar convertir una duda de invalidación en una migración general del stack.

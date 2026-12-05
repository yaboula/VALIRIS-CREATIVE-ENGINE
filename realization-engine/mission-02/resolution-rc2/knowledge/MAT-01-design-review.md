# MAT-01 · Contraste del diseño antes de ejecutar

**Estado de este documento:** revisión interna de la propuesta de reparación. Los escenarios siguientes son contracasos que deben comprobarse en la aplicación; su presencia en esta matriz no significa que hayan pasado. Los resultados ejecutados de MAT-01 son la autoridad para esa afirmación.

La propuesta de IndexedDB con transacciones locales, operaciones por alcance, revisión por campo, ramas de escritura conservadas, recibos idempotentes y recuperación visible responde a la causa del defecto. Un journal de operaciones de texto en claves independientes puede proteger el intervalo anterior a la confirmación de IndexedDB, siempre que no se presente como transacción entre claves de `localStorage`.

## Invariantes de integración

La confirmación pertenece a `transaction.oncomplete`. El éxito de una petición dentro de una transacción todavía puede terminar en abort. Documento, revisión, conflicto y recibo deben comprometerse juntos para que una repetición no duplique o contradiga el efecto.

Una edición posterior del mismo campo necesita conservar su base aunque la operación anterior siga pendiente. La finalización de una operación vieja o una lectura tardía no puede sustituir texto nuevo del input ni marcarlo guardado. La revisión de la señal corresponde a la escritura visible, y el refresco entre pestañas es una ayuda de presentación, no el mecanismo de exclusión.

Resolver dos ramas no permite descartar una tercera que apareció mientras la persona examinaba el conflicto. La operación de resolución necesita comprobar transaccionalmente la base y el conjunto de ramas que resuelve; una rama adicional debe quedar recuperable y reconocida. El texto vacío también es una revisión legítima.

Eliminar una entrada del journal sólo después del commit deja dos ventanas seguras: antes del commit la operación se puede repetir; después del commit el recibo evita aplicarla otra vez. Si una interrupción coincide con la limpieza, el journal puede quedar redundante, pero no debe perderse una operación no confirmada. La enumeración de claves tampoco se convierte en una transacción: una entrada que aparezca o cambie durante recuperación debe seguir localizable por repetición idempotente o una revisión posterior.

Las versiones de recuperación conservan escritura propia. Una retirada de fuente debe gobernar visualización, exportación, restauración y deshacer antiguos, incluso después de volver a abrir la fuente. Las copias históricas y las revisiones de texto no pueden servir para restituir un extracto cuya retirada ya ocurrió. Reconsultar tras una reapertura es un acto nuevo y distinguible.

## Matriz de contracasos

| Caso | Preparación y acontecimiento | Resultado exigido |
|---|---|---|
| Huella desde pestaña obsoleta | Abrir A y B en el mismo contexto/origen; guardar notas nuevas en A; seguir T-04 en B. | Las notas guardadas sobreviven a la acción y a recargar. La huella puede cambiar sin escribir el campo de notas. |
| Referencia desde pestaña obsoleta | Guardar escritura en A; incorporar otra referencia desde B que todavía tenía el texto anterior. | La referencia nueva y la escritura guardada coexisten. |
| Incorporaciones simultáneas | Dos páginas incorporan referencias distintas contra una base común. | Se conserva la unión válida sin duplicar la misma incorporación. |
| Campos compatibles | A cambia intención; B cambia notas sobre la misma base inicial. | Ambos campos quedan persistidos sin conflicto artificial de documento entero. |
| Mismo campo, dos contenidos | A y B redactan notas distintas antes de conocer la edición ajena. | Ambas escrituras son accesibles tras recarga; la interfaz reconoce la necesidad de elección o recomposición. |
| Mismo campo, texto vacío | A vacía notas; B conserva o escribe una rama distinta. | La edición vacía no se descarta; recuperar la otra rama sigue siendo posible. |
| Escritura durante commit pendiente | Retrasar una escritura de A, escribir de nuevo en A y dejar terminar la primera. | Se conserva el último input y su estado pendiente/confirmado correcto. |
| Refresco fuera de orden | Retrasar una lectura iniciada antes de un input nuevo; aplicarla después. | No sustituye el borrador ni su selección; la señal no se adelanta a su revisión. |
| Tercera rama durante resolución | Abrir recuperación con ramas A/B; producir C desde otra página antes de adoptar A o recomponer. | C sigue disponible y no se marca resuelta por una decisión que no la incluía. |
| Commit antes de limpiar journal | Confirmar la transacción y provocar interrupción antes de borrar su entrada local. | Al recuperar se reconoce el recibo; no se duplica la revisión ni reaparece como conflicto nuevo. |
| Abort después de éxito de petición | Provocar abort de la transacción después de una petición aceptada. | No se declara guardado confirmado; permanece recuperación del journal y del texto visible. |
| Cierre antes de commit | Redactar y cerrar la página mientras IndexedDB aún no confirma. | El journal permitido recupera la escritura; se distingue su alcance de la revisión canónica. |
| Cuota o permisos de IndexedDB | Conservar el journal e impedir la escritura transaccional. | Hay recuperación real y señal delimitada; no se activa un snapshot global como sustituto silencioso. |
| Ambos soportes fallan | Bloquear IndexedDB y `localStorage`, después escribir. | La interfaz conserva la escritura en la página, ofrece exportación y no promete recarga o guardado logrado. |
| Migración concurrente | Abrir dos páginas sin documento IDB y con el mismo formato anterior conocido. | Se adopta una única identidad de documento, sin sobrescribir una edición que ya se comprometió. |
| Versión desconocida o datos dañados | Presentar un formato futuro, JSON inválido o journal no comprendido. | No se reemplaza por defaults; se conserva un acceso honesto a los originales o su recuperación. |
| Undo tras cambio ajeno compatible | Retirar una referencia en A, modificar notas o una referencia distinta en B, deshacer en A. | La inversa afecta sólo a su ámbito y conserva lo ajeno. |
| Undo tras cambio del mismo referente | Guardar el undo de una referencia; modificar esa referencia desde otra página; deshacer el anterior. | Se detecta la revisión distinta; no se repone un snapshot antiguo por encima del cambio nuevo. |
| Retirada, reapertura y undo antiguo | Conservar un undo previo, retirar el banco, reabrirlo y activar ese undo. | No reaparece el extracto previo a la retirada. Una nueva consulta explícita puede aportar contenido permitido. |
| Exportación y recuperación tras retirada | Exportar y restaurar escritura propia después de la retirada desde otra pestaña. | Las notas se mantienen; ningún historial de recuperación vuelve a presentar el extracto retirado. |
| Pestaña con RC1 todavía abierta | Migrar a RC2 y después escribir en la clave heredada desde una página RC1. | La autoridad IDB de RC2 no queda reemplazada. Cualquier soporte adicional de importación se declara y comprueba, sin prometer continuidad de código antiguo no controlado. |

## Límite del contrato local

La conservación se refiere a mecanismos disponibles del navegador y al mismo origen. Una cuota agotada en ambos soportes, la eliminación deliberada de los datos del sitio o un contexto cuyo almacenamiento no está disponible no pueden convertirse en éxito de guardado mediante copy. La exportación es una continuación material, pero su existencia no convierte un borrador no persistido en recuperable tras cierre.

Este contraste aplica conocimiento ya presente en RC1. No añade instrucciones a las especializaciones ni convierte la lista entera en una condición universal para otras aplicaciones. Cada resultado de RC2 debe identificar cuáles de estos riesgos se ejecutaron y con qué instrumento.

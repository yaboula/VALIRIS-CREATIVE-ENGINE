---
name: valiris-ingenieria-realizacion
description: Construir y perfeccionar la ingeniería de una aplicación o capacidad de VALIRIS Realization Engine. Usar al realizar identidad, estado, render, datos, asincronía, navegación, persistencia, recuperación, representaciones computacionales, rendimiento o integración frontend; también ante pérdida de trabajo, respuestas obsoletas, composición inestable o límites técnicos que afectan una concepción. Desarrollar detalles autónomamente dentro del encargo, con herramientas y versiones reales.
---

# Ingeniería de realización

Hacer verdaderas las relaciones de la experiencia en datos, operaciones y superficies ejecutables. Un objeto que parece conservarse puede haber cambiado de identidad; un éxito visible puede corresponder a otra petición; un archivo guardado puede no permitir continuar. Resolver esas diferencias materialmente y producir una aplicación que se pueda ejecutar, comprender y perfeccionar.

Leer la [orientación común](../../shared/orientation.md) cuando no esté presente. Recuperar la [continuidad](../../shared/continuity.md) necesaria para esta intervención, sin imponer otro registro si el proyecto ya la conserva. Interpretar intención, relaciones confirmadas y libertades mediante el [puente con Creative](../../shared/creative-bridge.md). Una especialización es conocimiento que ejerce el agente activo: no crea un proceso, una herramienta ni una etapa obligatoria.

## Construir desde las relaciones que deben sobrevivir

Localizar el objeto material de trabajo: por ejemplo, comparar dos obras sin perder sus referentes, editar una propuesta conservando excepciones o desarrollar una composición cuya primera aparición importe. Leer código, manifiesto, dependencias resueltas y configuración antes de elegir una técnica. La existencia de una dependencia no acredita que el entorno pueda ejecutarla. Usar el [índice de adaptadores](../../adapters/README.md) según la decisión, sin cargar todas las tecnologías.

Resolver primero las incógnitas que podrían invalidar una construcción costosa. Si la duda es geométrica, realizar la relación con contenido real; si es causal, aislar la transición o el cálculo; si es de acceso, ejecutar la entrada pertinente. No convertir esto en una secuencia universal: una corrección local puede necesitar una sola lectura y una intervención.

Una concepción puede dejar libres estructura de componentes, fuentes concretas, tamaños, mecanismos de estado y tiempos. Ejercer ese oficio. Cuando una solución cambia una relación confirmada —una comparación simultánea deja de serlo, una regla persistente se vuelve copia plana— concretar la alternativa y su consecuencia. La comodidad técnica no amplía el alcance autorizado.

## E1 · Distinguir autoridad, duración y proyección del estado

Para cada valor cuya pérdida o contradicción importe, determinar quién lo puede cambiar, dónde es verdadero, cuánto debe durar y qué lo invalida. Mantener el estado más próximo que conserve ese alcance; no elegir local o global por ideología.

| Relación | Realización apropiada | Fallo que permite reconocer |
|---|---|---|
| Obra identificada | ID estable de dominio; selección por ID; proyecciones derivadas | Ordenar cambia la obra seleccionada si se conserva un índice. |
| Borrador de una edición | Propietario que sobreviva a las vistas requeridas; versión del origen separada | Desmontar un panel destruye texto aunque la entidad siga existiendo. |
| Estado publicado | Versión confirmada por su autoridad; borrador y optimismo distinguibles | Un toast de éxito sustituye la confirmación que aún falta. |
| Filtro compartible | URL validada, con política de historial | Recargar reconstruye otra actividad o «volver» recorre cada tecla. |
| Arrastre provisional | Coordenada de gesto, selección e ID de objeto; compromiso según la actividad | Cientos de movimientos físicos se convierten en cientos de deshacer. |
| Total derivado | Cálculo desde entradas identificadas | Dos valores editables dicen cosas distintas sobre el mismo conjunto. |

Un indicador vacío debe conservar su causa: conjunto conocido sin elementos, filtro sin coincidencias, acceso insuficiente, carga pendiente o resultado desconocido. Una copia válida y un fallo de actualización pueden coexistir. No impedir estados legítimos mediante una unión demasiado simple. RE-O01/O02/O07.

**Regla de identidad.** Usar claves de entidad para listas reordenables; definir cuándo una nueva entidad debe reiniciar un editor. En React la clave participa en la identidad dentro del árbol, no mantiene estado a través de cualquier desmontaje o cambio de padre. En DOM nativo, no reconstruir el control activo con `innerHTML` si se pretende conservar foco, composición de texto o selección. Actualizar los nodos y propiedades pertinentes. [Adaptador de tipos y React](../../adapters/typed-react.md).

## E2 · Modelar transiciones con causa, no coleccionar booleanos

Separar acción solicitada, transformación local y efecto externo cuando tengan autoridad o duración distintas. Conservar en el evento la entidad, versión de base y alcance que la persona utilizó; consultar la selección actual dentro de un callback tardío puede aplicar la respuesta a otro objeto.

Una operación remota puede necesitar `{operationId, entityId, baseRevision, payload}` y estados `pending`, `confirmed`, `rejected`, `unknown`. Una operación puramente local puede necesitar sólo una función. Elegir la mínima representación que haga imposibles las contradicciones relevantes, sin inventar una máquina de estados para un separador.

Mantener el texto de un campo separado de su valor interpretado cuando la escritura admite pasos incompletos. `"-"`, `"1:"` o una composición IME no son necesariamente errores finales. Validar al compromiso pertinente, conservar el borrador y localizar la causa del rechazo. Un resultado desconocido después de perder conexión requiere reconciliar la operación; repetirla a ciegas puede duplicar un efecto.

**Ejemplo de decisión.** El usuario seleccionó la pieza A y pidió guardar; antes de la respuesta abrió B. Aplicar la respuesta al ID A y revisar si su versión todavía corresponde. La interfaz puede informar el resultado sin desplazar a B. No hacer depender el destino de `currentSelection` ni de la posición de una fila. RE-O01/O02/O03.

## E3 · Elegir una política de concurrencia por significado

| Significado de las acciones | Política posible | Comprobación discriminante |
|---|---|---|
| La nueva consulta reemplaza la anterior | Token creciente y cancelación de lectura; aplicar sólo la consulta vigente | A lenta, B rápida: terminar mostrando B aunque A llegue después. |
| Cada incorporación cuenta | Identidad por operación, acumulación e idempotencia | Dos incorporaciones distintas sobreviven; un reintento no duplica una. |
| Una escritura depende de la anterior | Serialización o precondición de versión | No aplicar una edición contra una base que ya cambió. |
| Cambios compatibles coexisten | Reconciliación según el dominio | Conservar ambos alcances sin inventar aceptación. |
| Dos cambios disputan el mismo referente | Conflicto explícito y resolución pertinente | Todas las réplicas pueden converger sobre un conflicto pendiente. |

`AbortController` cancela espera y consumo compatibles; no deshace una escritura ya ejecutada. Una promesa resuelta puede contener un HTTP de error. Una transición de render no ordena operaciones de negocio. Intervenir sobre esas causas antes de ajustar animación o poner un spinner. RE-O01/O03 y RE-A02.

Para una lectura reemplazable, usar token **además** de cancelación cuando la dependencia pueda ignorar la señal. Para escritura, conservar el ID al reintentar si el servicio ofrece idempotencia y consultar el estado antes de declarar fracaso tras una desconexión. No fingir esos contratos cuando el servicio no existe. [Estado y recuperación](references/state-and-recovery.md).

## E4 · Hacer que guardar y deshacer permitan continuar

Persistir hechos útiles, no toda la interfaz. Separar versión de esquema de revisión del documento. Validar la frontera de lectura: tipo, IDs, límites, referencias, versión y condiciones del dominio. Un JSON parseable puede ser semánticamente inválido. Migrar sólo versiones conocidas; conservar los datos no comprendidos y permitir recuperación, sin sobrescribirlos con defaults silenciosos.

Una escritura local puede fallar por cuota o permisos. Mostrar «guardado» sólo después de completarla. Si el ámbito es local a este navegador, nombrarlo así; no prometer cuenta, nube o colaboración. El almacenamiento de una sesión y un respaldo duradero no son equivalentes.

Deshacer por unidad semántica. Un arrastre puede comprometer una sola transformación con posiciones inicial y final. Antes de revertir, comprobar que el material afectado sigue correspondiendo a la operación. Restaurar una instantánea completa puede borrar trabajo posterior válido. En colaboración, comprobar revisiones, dependencias y autoridad sobre los cambios. Una invitación ya recibida no se recupera eliminando una fila local. RE-O03/O04/O08.

**Operación persistente.** Guardar definición, conjunto afectado, versión de origen y excepciones identificadas. Cambiar una pauta general recalcula sólo miembros que siguen vinculados y conserva decisiones locales vigentes. Si el origen cambia, validar la referencia de la excepción: el mismo número de segundos puede señalar otro fragmento. No convertir añadir una obra a una colección en autorización para procesarla. RE-O05/O06.

## E5 · Integrar diseño, geometría, render y entrada

Expresar relaciones geométricas en flujo, Grid o Flex cuando corresponda. Para una pista flexible que debe admitir encogimiento, considerar `minmax(0, 1fr)` y `min-inline-size: 0` en el contenido; no recortar todo el documento para ocultar el síntoma. Separar tamaño intrínseco, límite del contenedor y tamaño de la imagen antes de cambiar márgenes. [Nativo web](../../adapters/native-web.md).

Reservar la geometría del medio con dimensiones o proporción cuando evite desplazamientos. Verificar la fuente realmente usada, texto largo y wrapping; la fuente de fallback puede cambiar la composición aunque el CSS sea idéntico. Mantener orden DOM coherente con lectura y foco cuando la retícula cambie; una reordenación visual no mueve automáticamente el recorrido de teclado.

Adaptar una relación, no sólo un ancho. Si comparar simultáneamente es constitutivo, probar dos referentes legibles en la superficie estrecha, una referencia fija o una alternancia estable que conserve la operación cuando esté autorizada. Mantener unidades, alcance y selección al cambiar de representación. No llamar «responsive» a ocultar la mitad necesaria de la actividad. RE-O02 y RE-C01/C02.

Durante un gesto, usar el espacio de coordenadas correcto. Convertir `clientX/clientY` al rectángulo actual del instrumento, compensar su escala cuando proceda y limitar al dominio. Resolver captura, `pointercancel`, pérdida de captura y desaparición del objeto. Conservar scroll y zoom fuera de la zona que necesita otra política. Una alternativa de teclado debe ejecutar la misma transformación; una tabla estática no reemplaza una operación. Interacción decide su contrato; ingeniería lo sostiene.

Separar autoridades sobre transformaciones: un contenedor puede mantener posición de layout, otro la transición y otro el gesto sólo si esas capas corresponden a espacios distintos. Evitar que CSS, Motion y un loop escriban la misma propiedad sin acuerdo. El valor de documento no debe oscilar porque la presentación tenga un muelle. [Movimiento](../../adapters/motion.md).

## E6 · Sostener representaciones y cálculo sin fabricar significado

Mantener distinguibles modelo, transformación, presentación y operación cuando la capacidad lo necesite. Un nodo dibujado, su coordenada y la evidencia que representa no son la misma entidad. Una escala alineada debe conservar unidades y denominador; una vecindad calculada no declara afinidad humana. DOM, SVG, Canvas y WebGL son elecciones por complejidad, actualización, interacción y acceso medidos; no por umbrales universales de número de marcas. RE-C01/C02.

Conservar hechos observados, hipótesis y posiciones como registros con relaciones propias cuando puedan divergir. Abrir una escena no demuestra comprensión, y sincronizar una interpretación no la convierte en verdad. Derivar texto explicativo y cifras desde la misma revisión de supuestos. Si un modelo no sostiene la inferencia, mantener ese límite en la superficie. RE-C03/C04.

El resultado incompleto debe conservar su expresión, términos resueltos, huecos e instancias. `12 + transiciónPendiente` no es cero ni sólo el hueco; una condición desconocida conserva sus ramas. Reanudar cálculo puro no autoriza ejecutar efectos externos con condiciones ausentes. Para incertidumbre conjunta, preservar parejas/dependencias; muestrear marginales independientemente puede invertir una conclusión. No asignar probabilidades a escenas cualitativas sin fundamento. RE-C05/C06/C08.

Convertir una construcción en operación exige entradas, fijaciones, referencias y ámbito de aplicación, no sólo guardar un preset. Editar un resultado puede admitir varias causas: mostrar candidatos con alcance y efectos posteriores, mantener fijaciones y admitir incompatibilidad. Un solver no conoce automáticamente intención. [Representaciones operables](references/computational-representations.md), RE-C07/C09.

Una respuesta colaborativa pertenece a versión, fragmento, paquete y condiciones. Conservar esa referencia al modificar el material; evaluar el cambio semántico antes de trasladar una aceptación. Permiso técnico, aceptación de propuesta y compromiso de otra persona son autoridades diferentes. No añadir negociación donde la regla ya acordada basta. RE-A01–A05.

## E7 · Localizar coste y exposición relevantes

Para una interacción lenta, separar espera antes del evento, ejecución, render/layout, pintura y presentación. Una función `async` que calcula sin ceder sigue bloqueando. Una cadena de microtareas no garantiza un frame. Medir antes de repartir en workers: serialización, transferencia y coordinación también cuestan. Agrupar lecturas de geometría y escrituras para evitar invalidación repetida. Virtualizar sólo si conserva foco, referencia, búsqueda y actividad. [Render y rendimiento](references/rendering-and-performance.md).

Proteger datos y efectos en su frontera efectiva. Validar y autorizar cada operación remota; esconder un botón no protege el endpoint. Introducir texto no confiable como texto, no HTML ejecutable. Distinguir URL, HTML, CSS y código; validar esquemas y sanear contenido rico con mecanismos apropiados si el producto lo admite. No exponer registros completos o secretos al cliente por comodidad. Ajustar profundidad al riesgo real del encargo, sin añadir una auditoría de seguridad a una corrección tipográfica aislada.

## Perfeccionar y cerrar desde el resultado ejecutado

Elegir una afirmación que pueda fallar y una observación que la discrimine. Ejecutar mediante la interfaz cuando se afirma operabilidad; inspeccionar estado interno como evidencia adicional, no como sustitución de la acción. Probar deliberadamente el orden inverso de respuestas, una referencia eliminada o una restauración inválida si ese riesgo existe. Conservar logs, datos y versión suficientes para repetir el hallazgo. [Observación](../../adapters/observation.md).

Corregir la causa y volver al recorrido: identidad antes de animar una selección que salta; validación y política de guardado antes de cambiar el toast; geometría antes de sumar breakpoints; propiedad del estado antes de globalizarlo. Desarrollar también virtudes: preservar una actualización local que mantiene el referente al reducir el trabajo de render, o ampliar un instrumento sin romper su respuesta directa.

Cerrar cuando la capacidad cumple sus invariantes materiales, las interacciones pertinentes son alcanzables, la revisión renderizada conserva lo valioso y las limitaciones están declaradas. Código válido, tests aprobados, buen juicio visual y recepción con personas acreditan cosas distintas. No usar una de ellas como sustitución de las demás.

## Recursos de profundidad

| Necesidad que cambia una decisión | Leer |
|---|---|
| Borradores, carreras, estados desconocidos, guardado y deshacer | [Estado y recuperación](references/state-and-recovery.md) |
| Reglas persistentes, cálculo residual, inversión, modelo y agencia | [Representaciones operables](references/computational-representations.md) |
| Primera aparición, layout, costo, fronteras y degradación | [Render y rendimiento](references/rendering-and-performance.md) |
| Sintaxis, versión y herramientas efectivas | [Adaptadores](../../adapters/README.md) |
| Mecanismo original y sus límites, contradicción o caso avanzado | [Patrimonio compartido](../../shared/heritage-index.md): RE-O01–O08, RE-C01–C09, RE-A01–A05; capítulos aplicados 03/04 y relaciones con 01/02/05/06 |

Estas rutas hacen recuperable conocimiento; abrirlas, aplicarlo y observar sus consecuencias son actos distintos. Declarar el límite concreto si un recurso, herramienta, servicio o dispositivo necesario no está accesible.

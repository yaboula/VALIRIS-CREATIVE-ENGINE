# Render, coste y condiciones materiales de ejecución

## Contenido

- [Primera aparición y continuidad](#primera-aparición-y-continuidad)
- [Geometría y contenido](#geometría-y-contenido)
- [Localizar la demora](#localizar-la-demora)
- [Dibujo, contención y memoria](#dibujo-contención-y-memoria)
- [Fronteras de datos y seguridad](#fronteras-de-datos-y-seguridad)
- [Degradación y suficiencia](#degradación-y-suficiencia)

Fundamento: capítulos aplicados 01/03/04/05/06, RE-M01–M06, RE-O01/O02/O08 y RE-C01/C02. Acceder a sus límites mediante el [índice](../../../shared/heritage-index.md). Las medidas concretas pertenecen al entorno de cada realización; no importar resultados de laboratorio como rendimiento de campo.

## Primera aparición y continuidad

Separar qué puede aparecer con significado antes de recibir todo el contenido. Un marco estable, navegación y título pueden conservar contexto mientras llega una representación costosa. El límite de espera sigue una unidad de comprensión: suspender toda la aplicación por un dato secundario destruye material ya utilizable; mostrar cada cifra de una misma afirmación en revisiones distintas produce otra incoherencia.

Reservar geometría de medios que llegarán después. Una imagen con dimensiones conocidas puede mantener su proporción antes de decodificarse. Si es constitutiva del primer encuentro, no sustituirla por otra para mejorar sólo una métrica. Comprimir con resolución pertinente, eliminar descarga duplicada o priorizar el activo decisivo pueden conservar mejor la dirección. Probar la imagen efectivamente seleccionada en cada superficie; `srcset` controla resolución y `picture` puede controlar encuadre, relaciones distintas.

El texto merece la misma precisión. Medir fuente aplicada y líneas efectivas, no sólo el nombre CSS. Una fallback puede tener otra anchura y ascenso, desplazando título y navegación. Elegir una estrategia de carga que haga explícito el compromiso entre aparición temprana y cambio de composición. Un ajuste de métricas de fallback requiere fuentes y valores comprobados; no inventar porcentajes. Esperar `document.fonts.ready` puede servir a una captura estabilizada, pero esa captura no describe el cambio que la persona vio durante carga.

HTML visible e interacción preparada son hechos diferentes. Si un control aparece antes de estar operable, comprobar el primer gesto y la comunicación pertinente. No llamar rapidez a mostrar un control que ignora la acción. En aplicaciones hidratadas, separar código interactivo necesario de contenido estático cuando la arquitectura lo permita. Una frontera de servidor debe evitar enviar datos que no necesita el cliente; el nombre del componente no garantiza esa propiedad.

En un instrumento cuya geometría depende de estado recuperado, inspeccionar también la primera presentación antes del controlador completo. Una captura tomada después de cargar el módulo oculta una composición provisional distinta. Compartir validación y proyección entre arranque y operación puede conservar la primera forma y sus cifras; reservar proporciones evita que ese cambio desplace las regiones vecinas. Mantener los controles pendientes explícitamente inoperables hasta que puedan responder. No convertir esa solución en una regla de ejecutar siempre JavaScript síncrono: medir el coste añadido, el contenido que retrasa y la alternativa de HTML calculado o reserva estable. En [PULSO](../../../cases/pulso/CASE.md), la proyección inicial recuperada se conserva como decisión situada; las comprobaciones pertenecen a la revisión efectivamente ejecutada.

## Geometría y contenido

Diagnosticar tamaño intrínseco, pista, límite y estilo aplicado antes de añadir otro breakpoint. Una pista `1fr` tiene un mínimo implícito que puede conservar ancho de contenido; `minmax(0,1fr)` puede permitir encoger cuando esa es la relación deseada. Un hijo flexible puede necesitar `min-inline-size:0`. Si la causa es una imagen con ancho fijo excesivo, cambiar la pista sólo desplaza el problema. No usar `overflow:hidden` global para disimular pérdida de foco o información.

Una retícula responde al objeto. Usar `auto-fit/minmax()` cuando elementos equivalentes deben distribuirse según espacio; usar pistas explícitas cuando una relación editorial depende de proporciones y jerarquía. Subgrid puede alinear estructuras anidadas que comparten referencia; también puede uniformar bloques que necesitan independencia. Consultas de contenedor resuelven variación por espacio local; una consulta de viewport no sabe que el componente está en un inspector estrecho. Verificar soporte y efecto de contención antes de adoptar.

Usar propiedades lógicas si se pretende conservar inicio/final bajo otras direcciones. `lang`, `dir`, locale, zona horaria y `writing-mode` resuelven aspectos distintos. Probar texto expandido y unidades reales; truncar una etiqueta de acción puede cambiar su significado. Un instante, fecha civil y duración requieren modelos separados: convertir una fecha sin hora a UTC por inercia puede desplazar el día mostrado.

Una composición no está resuelta porque no desborde. Examinar relación de masas, tamaño legible, agrupación y ritmo con los estados que producen distinta densidad. Conservar con la especialización visual qué relación da carácter antes de optimizar; regularizar cada bloque puede borrar una asimetría deliberada. Conservar con interacción orden operable y punto de retorno antes de reordenar visualmente.

## Localizar la demora

Elegir una entrada que importe —primera selección, arrastre, búsqueda, retorno— y medir sus fases. Un umbral publicado de métricas web orienta un tipo de evaluación; no demuestra la cualidad temporal de un instrumento ni sustituye observación del trayecto. Registrar navegador, dispositivo o emulación, datos, revisión y calentamiento. No presentar una muestra headless local como percentil de población.

| Señal | Hipótesis causal | Intervención proporcionada |
|---|---|---|
| El manejador empieza tarde | Hilo principal ocupado por trabajo anterior | Reducir o dividir ese trabajo; evitar precálculos al primer gesto. |
| El manejador dura mucho | Cálculo síncrono, copias, validación repetida | Algoritmo o datos más localizados; worker si transferencia compensa. |
| Hay muchas actualizaciones del mismo resultado | Estado duplicado, efectos que vuelven a derivar | Fuente común y derivación; perfilar antes de memoizar. |
| Lectura geométrica después de cada escritura | Layout síncrono repetido | Agrupar mediciones y después escrituras; expresar relación en CSS. |
| Evento rápido, frame tardío | Layout/pintura/efectos costosos | Medir área y propiedades animadas; reducir trabajo sin vaciar carácter. |
| Saltos al revelar material | Reserva de espacio incorrecta | Ajustar tamaño intrínseco o estrategia de carga; observar scroll. |
| Empeora tras varias aperturas | Suscripción, timer, observer o medio sin limpiar | Identificar propietario y limpieza; repetir montar/desmontar. |

**Lecturas y escrituras.** Si cien elementos necesitan el mismo ancho, medir el contenedor una vez y después actualizar el conjunto. Si cada escritura cambia la medida siguiente, preguntar si la dependencia es real; un algoritmo por lotes puede cambiar el resultado y no ser equivalente. `requestAnimationFrame` coordina con frames, no acelera un cálculo de 300 ms. `await Promise.resolve()` crea una microtarea, no garantiza que el navegador pinte entre partes. Una función marcada `async` sigue haciendo trabajo síncrono hasta un punto de cesión efectivo.

**Trabajo en worker.** Transferir datos serializables o buffers cuando exista trabajo independiente significativo. Conservar ID/revisión de la solicitud para descartar resultados obsoletos. Medir coste de copia y arranque; para un cálculo pequeño puede ser peor. Un worker no puede operar directamente sobre DOM y no decide el significado de un resultado. No introducirlo como garantía abstracta de fluidez.

**Medidas de gesto.** Muestrear timestamps de frames y duración de tareas puede localizar pausas; revisar vídeo o reproducción para la cualidad percibida. Un número de FPS no muestra si el objeto sigue correctamente el gesto o si una inversión salta. Separar carga inicial de ejecución caliente y declarar si la grabación añade coste.

## Dibujo, contención y memoria

Separar material invariable y capas con ritmo diferente cuando evita redibujar trabajo costoso. Un fondo puede conservarse mientras se mueve una selección. Evaluar coste de memoria de cachear bitmaps y resolución; no guardar una capa gigante si sólo una parte es visible. Evitar poner `will-change` en todos los elementos: crear capas también consume recursos y puede no ayudar.

La contención puede reducir trabajo, pero cambia el modelo geométrico. `content-visibility` puede aplazar render de contenido fuera de pantalla; una reserva incorrecta cambia scroll al revelarlo. La virtualización elimina nodos y afecta búsqueda, acceso y foco. Para una lista operable, mantener identidad lógica, forma de alcanzar los elementos no montados y política al retirar el activo. No convertir una optimización en pérdida silenciosa de actividad.

Liberar recursos en el mismo ámbito que los crea: listeners, `ResizeObserver`, `IntersectionObserver`, timers, animaciones, `ObjectURL`, conexiones y audio. Para un medio, cerrar o pausar según la continuidad requerida; desmontar un reproductor y reconstruirlo puede perder punto de escucha. Una operación que sigue en servicio necesita reconciliación aparte de detener la animación.

En una transición de salida, retirar operación y presentación en momentos distintos sólo si el contrato lo permite. Si un elemento ya no es seleccionable, su presencia animada no debe conservar un destino de teclado engañoso. Decidir el retorno antes de quitar el objeto activo. Un callback final que se ejecuta tras desmontaje no debe escribir en otra entidad reutilizada.

## Fronteras de datos y seguridad

La validación de formato no verifica autoridad. Un servidor debe comprobar quién puede afectar qué entidad y en qué revisión. Una interfaz local sin servidor puede verificar su modelo y declarar ese alcance; no debe fingir seguridad multiusuario. Enviar al navegador sólo campos requeridos; ocultarlos por CSS no retira su exposición.

Los datos externos entran por fronteras concretas. Para texto simple, usar `textContent` o interpolación de texto segura del framework. Para HTML rico, limitar elementos/atributos y aplicar saneamiento apropiado al contexto; una lista casera de palabras prohibidas no modela un parser. Para URLs, validar esquema y destino pertinente; no tratar `javascript:` o una descarga como una navegación de contenido ordinario. La política de seguridad de contenido aporta otra capa y no sustituye esas decisiones. Consultar documentación primaria de seguridad cuando la aplicación realmente procesa esa superficie.

Una componente copiada o un paquete necesita procedencia, versión y código efectivamente usado. Mantener un lockfile para reproducir dependencias; no actualizar todo el proyecto para una corrección local sin razón. Si una dependencia falta, decidir entre instalarla dentro del alcance autorizado, usar una alternativa equivalente o limitar la observación. Tener la documentación no proporciona la herramienta.

## Degradación y suficiencia

Diseñar alternativas desde la operación. Si falta una API de animación, una transición simple o estado inmediato puede conservar selección; si el valor depende de explorar una trayectoria, eliminarla requiere una alternativa más sustantiva. Si no existe persistencia remota, guardar localmente puede ser útil, pero cambia el alcance. Una limitación del entorno de auditoría no demuestra una limitación del producto objetivo.

Después de optimizar, revisar la virtud protegida: lectura, encuadre, precisión, gesto, continuidad o expresión. Comparar bajo las mismas condiciones y examinar diferencias relevantes. No ampliar tolerancias de screenshot para silenciar un cambio no explicado. No convertir ahorro de código en prueba de mejor experiencia.

Terminar al resolver el coste que deterioraba el encargo y comprobar que la intervención conserva relaciones cercanas. Si sólo queda una preferencia estética equivalente, una diferencia de hardware no observable o un benchmark sin consecuencia, registrar el límite y cerrar. La ingeniería permite perfeccionar; no impone una búsqueda interminable de puntuación.

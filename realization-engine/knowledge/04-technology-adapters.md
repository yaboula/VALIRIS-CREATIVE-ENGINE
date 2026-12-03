# Adaptadores tecnológicos para una realización exigente

**VALIRIS Realization Engine · Misión 1 · Estado: conocimiento y diseño de capacidades.** Consulta: 3 de diciembre de 2026. Estos adaptadores no constituyen una colección de skills instalada ni un conjunto de recetas ejecutadas. Traducen principios de realización a posibilidades y límites de herramientas concretas.

El [capítulo de ingeniería](03-frontend-systems.md) conserva identidad, autoridad, tiempo, continuidad y evidencia. Este documento responde a otra pregunta: qué debe examinar y saber aplicar el agente cuando el proyecto utiliza una tecnología determinada. Una misma aplicación puede necesitar varios adaptadores sin activar varios agentes o producir varios informes.

## 1. Contrato de un adaptador recuperable

Cada adaptador futuro debería permitir recuperar seis cosas: el comportamiento que una tecnología puede sostener, el mecanismo que lo hace posible, las condiciones que lo limitan, los fallos característicos, la evidencia necesaria para verificarlos y las referencias de la versión efectiva. Una lista de APIs sin esas relaciones no especializa el juicio.

La recuperación empieza por el proyecto: manifiesto y archivo de dependencias resueltas, configuración, código existente, plataforma de despliegue y herramientas disponibles. Si todavía no hay aplicación, la recomendación tecnológica permanece condicional. No convertir la versión de una web de documentación en la versión instalada de un proyecto.

### Registro de vigencia

| Tecnología | Estado documentado en esta investigación | Consecuencia |
|---|---|---|
| CSS, JavaScript y APIs web | Documentación viva; compatibilidad cambia por función y navegador | Consultar la función concreta y los navegadores objetivo; no hablar de “CSS moderno” como garantía única. |
| TypeScript | Handbook vigente, sin fijar versión de compilador para un proyecto inexistente | Comprobar configuración de strictness y límites de los tipos en ejecución. |
| React | Documentación vigente de estado, efectos y transiciones | Verificar runtime y herramientas; no asumir que memoización, concurrencia o Actions resuelven orden y semántica. |
| Next.js | Documentación actual distingue Cache Components y modelo anterior | Elegir documentación compatible con la configuración real; no mezclar modelos de caché. |
| Tailwind CSS | Las páginas recuperadas muestran v4.3 | El adaptador desarrollado corresponde al sistema documentado de theme variables y detección de fuentes; un proyecto v3 necesita otro recorrido. |
| shadcn/ui | Plataforma actual de distribución de código, con familias de componentes visibles | Inspeccionar código y primitivas efectivas del componente elegido. |
| Radix UI | Guía de composición de Primitives | Conservar contratos de props, referencias, elementos y comportamiento. |
| Motion | Documentación y mecanismos desarrollados en el capítulo temporal | Elegir por la relación de movimiento, no por una obligación de animar. |
| Storybook | Página recuperada muestra CSF 4 y CSF 3, con recursos de documentación 11.0 | No trasladar sin revisar sintaxis y addons a una instalación anterior. |
| Playwright | Documentación estable de tests, snapshots y aserciones | Fijar versión, navegador y entorno de evidencia antes de comparar resultados. |

El registro no afirma que todas las funcionalidades documentadas estén disponibles en cualquier navegador ni recomienda actualizar dependencias durante una intervención local. Tampoco determina versiones patch sin una necesidad concreta. [FE06][FE32][FE33][FE37][FE40]

## 2. CSS: expresar relaciones materiales con el mecanismo correcto

### Capacidad que aporta

CSS permite que una composición se adapte a contenido y espacio sin reconstruir todas sus medidas desde JavaScript. El conocimiento importante consiste en relacionar flujo, tamaño intrínseco, retícula, alineación, contención, capas y variación tipográfica con el efecto buscado.

Un diseño no se vuelve superior por usar la propiedad más reciente. Una herramienta expresiva debe conservar la operación y la calidad en los soportes acordados; cuando una capacidad falta, puede existir una alternativa material suficiente.

### Técnica aplicada

**Composición anidada.** Si títulos, cuerpos y pies de varias tarjetas deben compartir líneas de referencia, subgrid puede mantener pistas comunes sin medir cada tarjeta. Es pertinente cuando la relación pertenece a la composición global; imponerla a bloques artísticamente independientes puede eliminar su ritmo. [FE14]

**Contexto local.** Una cartela que aparece tanto en un inspector estrecho como en una lámina amplia puede responder a su contenedor. Esto evita suponer que un viewport ancho significa espacio ancho para todo componente. La elección de container-type tiene efectos de contención y no debe añadirse sin comprender su alcance. [FE13]

**Dirección y escritura.** Propiedades lógicas y writing-mode pueden conservar relaciones de inicio, final y ejes en idiomas y composiciones diferentes. No sustituyen la semántica de dir o lang. [FE15][FE24]

**Trabajo diferido.** Content-visibility y una referencia de tamaño intrínseco pueden reducir trabajo fuera de pantalla. Una reserva de tamaño irreal puede generar cambios de scroll al revelar contenido. No sustituir por esta técnica una estrategia que necesita mantener visibles relaciones entre elementos. [FE29]

### Diagnóstico

Antes de añadir una excepción, comprobar el estilo realmente aplicado, su procedencia y la geometría relevante. Un desbordamiento puede venir del mínimo intrínseco de un contenido, de una pista, de una restricción de tamaño o de un recurso con dimensiones inesperadas. Corregir todo con recorte puede ocultar información y desplazar el problema a otra superficie.

Una modificación con JavaScript puede ser pertinente si expresa una operación dinámica que CSS no cubre; también puede ser una compensación innecesaria por un modelo de layout incorrecto. Distinguir ambos casos exige inspeccionar el DOM renderizado y las medidas, no únicamente leer clases.

**Ejemplo de perfeccionamiento.** Un encabezado editorial pierde tensión cuando sus dos columnas se separan demasiado. El agente puede revisar el tamaño intrínseco del bloque titular, las pistas que distribuyen el espacio y el límite de anchura. Reducir indiscriminadamente todos los márgenes podría mejorar una captura y romper la estructura en otra anchura.

## 3. JavaScript: tiempo, eventos y operaciones interrumpibles

JavaScript realiza la relación entre una entrada, una transformación y una continuación. Su modelo de ejecución hace que trabajo prolongado pueda impedir procesar interacción; dividirlo o mover cálculo puede importar más que una animación de respuesta añadida. Las microtareas no deben confundirse con una oportunidad garantizada de pintar: el navegador procesa su cola antes de la siguiente fase pertinente del bucle. [FE17][FE18]

### Qué debe saber aplicar el agente

- Separar entrada, transformación y efecto externo cuando tengan tiempos y autoridad distintos.
- Conservar la identidad de la operación durante callbacks y respuestas asíncronas.
- Tratar cancelación como una salida explícita, con limpieza de recursos y estado.
- Reconocer que una promesa resuelta puede contener una respuesta HTTP de error.
- Elegir APIs nativas para historial, formularios, punteros y formatos cuando preservan la operación.
- Medir el coste de copiar datos hacia un worker y de devolver resultados; el trabajo fuera del hilo principal también tiene costes.

Estas capacidades no implican escribir un framework propio. Pueden utilizar los mecanismos ya presentes en el proyecto si su contrato es adecuado. [FE09][FE10][FE12][FE19][FE31]

### Diagnóstico y ejemplo

Si un usuario pulsa “cancelar” y la vista sigue esperando, comprobar si la petición acepta una señal, si el consumo de respuesta también está pendiente y qué transición cierra el estado local. Si el servidor pudo confirmar una escritura, la recuperación necesita consultar o reconciliar su efecto; abandonar la espera no prueba que la operación desapareció. [FE19][FE20]

En un instrumento gráfico, un gesto puede actualizar una posición local con alta frecuencia y comprometer una transformación al terminar. Elegir qué parte pertenece al gesto y cuál al historial permite sostener fluidez sin llenar el undo de eventos físicos. Un instrumento de dibujo continuo puede necesitar otro tratamiento: no se impone el compromiso al soltar como ley.

**Contraejemplo.** Envolver un cálculo síncrono costoso en una función async y considerar resuelta la latencia. El trabajo sigue ocupando el mismo hilo hasta que realmente cede o se ejecuta en otro contexto.

## 4. TypeScript: representar diferencias que importan

TypeScript es especialmente valioso cuando obliga a conservar distinciones del producto. Una unión discriminada puede hacer explícito qué datos acompañan a cada estado, y el análisis de control permite comprobar ramas. Las anotaciones se eliminan al generar JavaScript; declarar un tipo no valida una respuesta externa. [FE21][FE47]

### Aplicación conceptual

Una operación de cálculo puede distinguir:

- Resultado completo, con valor y versión de sus entradas.
- Resultado parcial, con términos conocidos y dependencias pendientes.
- Rechazo, con causa recuperable o no recuperable.
- Cancelación local, cuyo efecto remoto puede requerir resolución aparte.

El objetivo no es cubrir la pantalla de tipos, sino impedir que “vacío”, “pendiente” y “cero” se intercambien por accidente. El modelo puede excluir una propiedad imposible y exigir la información necesaria para continuar.

**Ejemplo.** Si una duración puede estar pendiente, un tipo que obliga a comprobar esa condición evita sumar automáticamente cero. Si la representación visual necesita mostrar parte del total, el tipo debe conservar esa parte. Un booleano “isValid” no contiene suficiente significado para realizar esa experiencia.

### Diagnóstico

Cuando aparecen muchas aserciones de tipo o valores no nulos forzados, preguntar si existe un conocimiento real que el compilador no conoce o una diferencia del dominio mal representada. A veces hace falta una validación de frontera; otras, cambiar la estructura del dato. No se resuelve toda fricción del compilador creando tipos más complejos.

Un switch sobre el discriminante, con una rama final que exige el tipo never, puede hacer visible al compilador una variante o evento añadido sin tratamiento. Esa comprobación de exhaustividad no demuestra que la transición correcta sea accesible, que sus textos se entiendan ni que una operación remota tenga autorización. [FE21]

### Qué permanece recuperable

Sintaxis avanzada de genéricos, configuración de compilación y APIs específicas pueden consultarse. La distinción entre estado representable, dato validado y efecto efectivo debe permanecer próxima al agente.

## 5. React: identidad y flujo de datos al servicio del comportamiento

React permite describir una interfaz a partir de estado y propiedades; la calidad de realización depende de modelar bien esa relación. Elegir un estado mínimo coherente, preservar identidad y dirigir la información de forma comprensible tiene más valor que añadir Hooks por reflejo. [FE01][FE02]

Los efectos sirven para sincronizar con sistemas externos. Derivar otro valor desde datos ya disponibles mediante un efecto puede añadir una actualización y un estado intermedio innecesarios. Un evento de usuario también contiene información causal que puede perderse si su consecuencia se reconstruye después en un efecto. [FE03]

### Aplicación

En un navegador de material:

- La selección se refiere a identificadores de objetos.
- El contenido filtrado se deriva desde datos y criterio.
- Una posición transitoria pertenece al gesto cuando no cambia el documento.
- Una suscripción externa se trata como tal, con su ciclo de vida.
- Cambiar la presentación conserva o reinicia estado deliberadamente.

Una transición de React permite priorizar trabajo sin convertirlo en garantía de orden de negocio. La documentación limita su uso para el estado de entradas controladas y advierte sobre resultados asíncronos fuera de orden. El texto que una persona escribe debe responder adecuadamente; una representación derivada puede permitirse retraso si lo hace comprensible. [FE04]

### Diagnóstico

Un panel que pierde estado obliga a revisar el árbol efectivo y las claves. Una cadena de renders puede proceder de estado redundante y sincronizaciones innecesarias. Un callback obsoleto puede usar otro contexto del que indica la interfaz. Cada causa necesita evidencia distinta; añadir memoización a todo no aborda esas diferencias.

**Contraejemplo.** Declarar que una librería garantiza una experiencia fluida porque soporta concurrencia. El cálculo síncrono, el layout, la red y la semántica de los datos siguen imponiendo trabajo y condiciones.

Los mecanismos de compilación o memoización del proyecto se deben comprobar antes de introducir optimizaciones manuales. La documentación leída menciona capacidades del compilador, pero esta investigación no ha medido su efecto en una aplicación VALIRIS. [FE03]

## 6. Next.js: fronteras de ejecución, frescura y recuperación

### Frontera útil

Un Server Component puede conservar código y acceso a recursos en servidor; un Client Component añade ejecución en navegador y puede participar también en el renderizado inicial. La frontera de módulos y la serialización de propiedades afectan al coste y a lo que se expone. [FE05]

La pregunta de realización es qué debe existir pronto, qué espera datos, qué necesita interacción y qué no debe llegar al cliente. Marcar una página completa como cliente puede ser una decisión válida en ciertos instrumentos; hacerlo por inercia puede arrastrar trabajo innecesario. La elección debe seguir la aplicación.

### Caché con significado

La documentación actual separa Cache Components del modelo anterior. El adaptador debe detectar cuál utiliza el proyecto antes de recomendar cachés, revalidación o estrategia de renderizado. En el modelo documentado de Cache Components, el alcance puede ser una función de datos o una parte de UI; sus entradas, vida útil y dependencias de request afectan al resultado. [FE06]

La frescura es una propiedad de la experiencia. Un catálogo editorial puede aceptar una copia temporal; un estado recién modificado puede necesitar observar su propia actualización. El agente debe saber cuál afirmación muestra la interfaz y qué invalidación la sostiene. Refrescar una ruta, caducar una entrada y volver a consultar el origen no son sinónimos universales.

### Errores y seguridad

Los errores esperados pueden formar parte del resultado operable; las excepciones de renderizado pueden contenerse en límites de recuperación. Los errores en eventos y trabajo asíncrono necesitan tratamiento pertinente y no deben suponerse capturados por todo boundary. La guía consultada distingue los errores no tratados dentro de startTransition, que se propagan al límite más cercano; esa condición no convierte el límite en un capturador universal. La API exacta del mecanismo de recuperación se consulta en la versión instalada. [FE08]

Cada entrada remota que modifica datos debe comprobar autoridad e inputs. Una página que protege visualmente una acción no sustituye la comprobación dentro de esa acción. Pasar al cliente solo la información requerida también forma parte de la frontera. [FE07]

**Caso diagnóstico.** Después de guardar, el inspector muestra la versión nueva, la lista vuelve a una antigua y el total queda pendiente. Investigar qué fuente y política actualiza cada proyección, qué versiones se serializaron y si la respuesta de otra operación llegó tarde. Una recarga global puede ocultar el defecto, perder trabajo local y no resolver su causa.

## 7. Tailwind CSS: un vocabulario de realización, con decisiones propias

Tailwind permite expresar estilos mediante utilidades y convertir tokens en un vocabulario disponible. Las páginas actuales recuperadas muestran v4.3 y describen theme variables mediante @theme. Esa sintaxis pertenece a una generación concreta del sistema; no se transfiere automáticamente a una instalación anterior. [FE33]

### Oficio que debe aportar el adaptador

Definir una relación entre valores de diseño y funciones del producto: texto principal, detalle editorial, superficie, contraste, profundidad, separación y estado. Un número repetido no necesita ser siempre un token; una relación que debe variar de forma coherente sí puede merecerlo.

Los valores arbitrarios permiten ajustes de composición pertinentes, pero muchos ajustes aislados pueden indicar que falta una relación común. No se trata de prohibirlos: una dirección artística puede requerir una proporción singular o una corrección óptica local.

Tailwind detecta clases como texto. Construir nombres mediante fragmentos dinámicos puede impedir generar las utilidades esperadas. Mapear variantes a nombres completos o utilizar una variable CSS para valores continuos conserva una relación verificable entre datos y estilos. [FE32]

**Diagnóstico.** Una variante aparece en desarrollo y desaparece al construir. Revisar detección de fuentes, clases completas y rutas reales antes de corregir colores. Si el problema solo ocurre dentro de un paquete compartido, comprobar qué archivos se están examinando.

**Contraejemplo.** Adoptar la escala, las sombras y los radios predeterminados como dirección artística del producto. Son un punto de partida técnico, no una justificación estética. El motor debe poder realizar austeridad, exuberancia o irregularidad deliberada con la misma claridad de relaciones.

## 8. shadcn/ui: propiedad del código y responsabilidad de adaptación

shadcn/ui ofrece código editable y un mecanismo de distribución. Su documentación presenta defaults visuales coherentes, pero esas preferencias de partida no acreditan que correspondan a una concepción particular. [FE35]

### Aplicación pertinente

Leer el componente real, sus dependencias, su estructura y su semántica antes de modificarlo. Identificar qué aporta la primitiva subyacente y qué añade la capa visual. Cambiar textura, tipografía o composición sin romper la relación de foco y operación puede ser un uso excelente; conservarlo tal cual también puede ser pertinente si encaja.

Las familias visibles en la documentación actual hacen importante comprobar la base efectiva del componente. No asumir que una firma conocida de una variante Radix se aplica a otra implementación.

**Ejemplo.** Un selector editorial necesita un tratamiento tipográfico singular, pero mantiene una elección exclusiva y navegación de teclado convencional. Puede adaptar la superficie manteniendo una base operativa. Un instrumento de manipulación espacial con selección múltiple no se vuelve equivalente a un menú por compartir una lista visual.

### Diagnóstico y mantenimiento

Si una personalización rompe teclado, revisar la sustitución del elemento, el paso de eventos y el control del estado. Si rompe composición, comprobar que el componente conserva una restricción de anchura o espaciado propia de su contexto original.

El código incorporado debe tener una procedencia reconocible y una estrategia proporcionada para cambios posteriores. Un generador o registro no implica que actualizaciones futuras se incorporen automáticamente ni que la modificación local permanezca compatible. La decisión de copiar código no elimina mantenimiento; cambia dónde se ejerce.

## 9. Radix UI: preservar la semántica durante la composición

Radix Primitives ofrece partes componibles para comportamientos de interfaz. La adaptación artística debe respetar el contrato del elemento efectivo: foco, eventos, nombre, relaciones y referencias necesarias. La guía de composición establece que asChild transfiere propiedades y comportamiento a su hijo; un componente propio que los descarta rompe esa relación. [FE36]

### Aplicación

Un botón de una identidad visual singular puede servir de disparador de diálogo si continúa siendo un elemento operable y permite la composición requerida. El diseño no necesita parecer el ejemplo de documentación. Al mismo tiempo, convertirlo en una ilustración sin superficie operable o sin foco no conserva el contrato.

Los portales y capas pueden cambiar el lugar material del contenido respecto de su origen en el árbol. El resultado debe inspeccionarse: recorte, contexto de apilamiento, relación espacial, retorno de foco y funcionamiento en superficies estrechas. No basta con comprobar que el componente abre.

### Diagnóstico

Un diálogo que se abre pero no permite volver a la actividad anterior puede tener un disparador desmontado o un referente retirado. El retorno necesita una política de continuación, además de la capacidad de la primitiva. Un control que responde con puntero y falla con teclado puede haber perdido props, referencia o tipo de elemento durante la adaptación.

**Límite.** Una primitiva accesible reduce trabajo repetido, pero no decide el contenido, la estructura del producto, la calidad de las etiquetas ni la equivalencia de una interacción creativa. La responsabilidad de la realización se mantiene sobre el conjunto.

## 10. Motion: vincular estado y trayectoria sin duplicar autoridades

El [capítulo de movimiento y medios temporales](05-motion-and-temporal-media.md) desarrolla elección de modelo, interrupción, coreografía, gesto, scroll, sonido, rendimiento y evidencia. El adaptador tecnológico debe partir de esas decisiones.

Desde ingeniería importa conservar una distinción: un objeto puede estar retirado del estado de trabajo y continuar presente durante su salida visual. La presencia temporal no debería mantener accidentalmente una operación disponible ni robar el foco. Del mismo modo, una posición animada puede aproximarse a un objetivo sin convertirse en el valor autoritativo del documento.

La integración necesita aclarar qué sistema controla cada valor y quién puede interrumpirlo. Un gesto, una transición de layout y una actualización remota que escriben simultáneamente la misma transformación pueden competir. El remedio puede ser separar espacios de coordenadas o autoridades, no ajustar repetidamente la duración.

**Evidencia.** Observar el trayecto y su interrupción en la aplicación, con la entrada y el dispositivo pertinentes. Una regresión de la posición final aporta otra clase de garantía. El adaptador de Motion debe incluir ese límite junto a sus posibilidades de implementación.

## 11. Storybook: reproducir situaciones que merecen inspección

Storybook puede convertir un componente complejo en un entorno donde sus estados se recuperan y comparan de manera explícita. Una story conserva propiedades y contexto inicial; play puede realizar acciones y comprobar resultados. La documentación recuperada muestra formatos CSF 4 y CSF 3 y vías de ejecución con addons cuya compatibilidad debe verificarse. [FE37]

### Selección inteligente

Elegir situaciones que puedan cambiar una decisión: texto largo, diferentes densidades, error recuperable, interacción con teclado, superposición o contexto estrecho. No fabricar decenas de variantes que reproducen la misma implementación.

Una story puede servir al juicio visual y a un test, pero esos usos tienen autoridad distinta. Renderizar con éxito demuestra una condición técnica; observar proporción, ritmo o comprensión exige examen del resultado.

**Ejemplo.** Un inspector contiene campos opcionales, contenido variable y acciones condicionales. Sus casos más informativos pueden ser una obra mínima, una ficha extensa y un fallo de guardado que conserva la edición. Esas situaciones permiten descubrir relaciones que el caso ideal oculta.

### Límites

Un mock reproducible debe conservar la semántica de la dependencia que importa a la pregunta. Una respuesta que siempre llega instantáneamente no permite juzgar espera o recuperación. Una story aislada tampoco demuestra que la integración entre rutas preserve trabajo.

La accesibilidad automatizada puede incorporarse al entorno, pero su alcance sigue siendo parcial. No se adopta una cifra comercial de detección como garantía para el producto. [FE38][FE42]

## 12. Playwright: hacer observables operaciones y regresiones

Playwright permite recorrer una aplicación real, localizar elementos por contratos visibles, verificar resultados y conservar rastros de acciones. El agente debe diseñar escenarios por comportamiento, no por detalles accidentales del DOM. Las esperas automáticas y aserciones reintentables ayudan a evitar sincronización frágil, pero no hacen correcta una expectativa mal elegida. [FE39][FE43]

### Evidencia funcional y visual

Una operación crítica puede necesitar probar entrada, efecto y continuación. Si un test solo comprueba que un toast aparece, puede omitir que el objeto no cambió. Si fuerza directamente el estado, puede omitir que la persona no puede alcanzarlo.

Para regresión visual, fijar datos, fuentes, navegador, plataforma y estado evita atribuir diferencias de entorno al producto. Una referencia tiene que merecer conservación; el test no decide eso. No elevar tolerancias o enmascarar regiones para silenciar un cambio no explicado. [FE40]

La aserción toHaveScreenshot espera dos capturas consecutivas iguales y, por defecto, desactiva animaciones: adelanta las finitas hasta su final y devuelve temporalmente las infinitas al estado inicial, reanudándolas después de la captura. Por ello, su éxito no acredita la cualidad temporal del movimiento. Esta condición se comprobó directamente en la documentación de PageAssertions. [FE46]

### Diagnóstico

Una traza puede relacionar acción, DOM antes y después, consola y solicitudes disponibles. Eso permite distinguir un click sobre otra superficie, una respuesta inválida, una transición no alcanzada o una pérdida de referencia. Los archivos de evidencia deben limitarse al contenido necesario y no incorporar datos privados o credenciales por inercia. [FE41]

**Contraejemplo.** Un test hace click con fuerza para saltarse una superposición que impide actuar y después concluye que la operación funciona. La automatización ha evitado precisamente el defecto. El uso excepcional de mecanismos que eluden comprobaciones necesita corresponder a la pregunta que se investiga.

Las pruebas de teclado y análisis automatizado de accesibilidad son complementarias. Localizar un botón por su rol no certifica que todo el producto sea accesible. [FE42][FE43]

## 13. Integración y actualización sin sobrecarga

Los adaptadores deben activarse a partir de una necesidad de realización: sostener una composición, preservar una edición, corregir una latencia, realizar un gesto o hacer verificable un resultado. No hay razón para cargar los once antes de una modificación sencilla.

Una recuperación útil conserva la pregunta, el proyecto, la versión y la parte consultada. Si una documentación nueva contradice la instalada, el motor debe reconocer la diferencia y elegir la que corresponde. Una actualización de dependencias es una decisión con alcance propio; no es una consecuencia automática de investigar.

La futura colección puede mantener un índice breve por problemas y recursos más profundos por tecnologías. El núcleo próximo al agente debería recordarle qué relaciones no debe perder y qué evidencia necesita; el recurso recuperable debe darle detalle suficiente para actuar. Esta distribución aprovecha el conocimiento sin convertir el contexto en una copia de manuales.

La [observación y el perfeccionamiento](06-observation-and-refinement.md) atraviesan cada adaptador. La comprobación final debe volver al objeto del encargo: la composición efectiva, el comportamiento alcanzable, la continuidad real y la cualidad expresiva conseguida. Una compilación correcta confirma solo una parte de ese resultado.

## Referencias

Registro de recuperación y alcance: [engineering-sources.json](../evidence/engineering-sources.json). Los ejemplos, decisiones y procedimientos son síntesis original. No se copió ni ejecutó una skill externa.

[FE01]: https://react.dev/learn/choosing-the-state-structure
[FE02]: https://react.dev/learn/preserving-and-resetting-state
[FE03]: https://react.dev/learn/you-might-not-need-an-effect
[FE04]: https://react.dev/reference/react/useTransition
[FE05]: https://nextjs.org/docs/app/guides/server-and-client-boundary
[FE06]: https://nextjs.org/docs/app/getting-started/caching
[FE07]: https://nextjs.org/docs/app/guides/data-security
[FE08]: https://nextjs.org/docs/app/getting-started/error-handling
[FE09]: https://developer.mozilla.org/en-US/docs/Web/API/History_API/Working_with_the_History_API
[FE10]: https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation
[FE12]: https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events
[FE13]: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries
[FE14]: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Subgrid
[FE15]: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Logical_values_and_writing_modes
[FE17]: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model
[FE18]: https://developer.mozilla.org/en-US/docs/Web/API/HTML_DOM_API/Microtask_guide/In_depth
[FE19]: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
[FE20]: https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort
[FE21]: https://www.typescriptlang.org/docs/handbook/2/narrowing.html
[FE24]: https://www.w3.org/International/questions/qa-html-dir.en.html
[FE29]: https://web.dev/articles/content-visibility
[FE31]: https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas
[FE32]: https://tailwindcss.com/docs/detecting-classes-in-source-files
[FE33]: https://tailwindcss.com/docs/theme
[FE35]: https://ui.shadcn.com/docs
[FE36]: https://www.radix-ui.com/primitives/docs/guides/composition
[FE37]: https://storybook.js.org/docs/writing-tests/interaction-testing
[FE38]: https://storybook.js.org/docs/writing-tests/accessibility-testing
[FE39]: https://playwright.dev/docs/best-practices
[FE40]: https://playwright.dev/docs/test-snapshots
[FE41]: https://playwright.dev/docs/trace-viewer
[FE42]: https://playwright.dev/docs/accessibility-testing
[FE43]: https://playwright.dev/docs/locators
[FE46]: https://playwright.dev/docs/api/class-pageassertions
[FE47]: https://www.typescriptlang.org/docs/handbook/2/basic-types.html


# S014 — Leonxlnx / taste-skill

Fecha de estudio: 2026-12-02. Registro histórico 0004. **Estudio parcial avanzado: núcleo obligatorio leído, unidad material todavía incompleta.** Investigación documental y lectura estática; sin instalación, ejecución, generación de páginas, inspección de capturas ni resultados de eficacia. No se convierte la entrada en una skill pequeña ignorando su kit.

## 1. Identidad, versión y perímetro

[Entrada fijada](https://github.com/Leonxlnx/taste-skill/blob/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill/SKILL.md), blob **7dc7a9fed097364515581a28ec45ef955620eede**, idéntico al registro 0004. Nombre de instalación design-taste-frontend; frontmatter y README declaran tasteskill 2.5.1, mientras el encabezado principal de la entrada usa 2.5. El commit consultado es **952435f63acece7d2fcb4b4d3c1786c1c43603e0**, fechado 2026-11-26T23:58:09Z; su mensaje corresponde a un merge de patrocinio. Es la fecha de ese commit, no una fecha de publicación de la skill. Árbol **3dcd3ba8e7a8f0e6722257c7fdfc2df08afaac2d**, recuperado completo sin truncamiento.

No hay cambio de blob de la instrucción respecto al registro anterior. Tampoco se deduce identidad histórica del kit completo: la fila previa no fijaba todos sus blobs. README documenta que otras antiguas skills se trasladaron a taste-skill-classics e imagegen-skills y que otras se integraron o retiraron. Esas rutas no son aliases intercambiables de esta unidad sin comprobar versión y contenido. No se estudiaron esos repositorios aquí ni se cuentan como corroboración.

La unidad está bajo skills/taste-skill y comprende instrucción, referencias, bibliotecas y un kit obligatorio de componentes, visuales, scripts y comprobaciones. Su finalidad explícita es realizar sitios comerciales y páginas de empresa con un lenguaje visual dirigido por el autor. No es una metodología general de invención funcional ni arquitectura de productos.

## 2. Cobertura real y denominador

El [inventario de cobertura](S014-taste-skill-file-coverage.csv) contiene una fila por blob de todo el repositorio: ruta, commit, SHA, bytes, grupo y estado de lectura. Son **1665 archivos**. Dentro de la unidad hay **1631 archivos y 36.601.022 bytes**. El inventario es metadato de cobertura, no una copia del corpus ni evidencia de lectura de su contenido.

| Parte de la unidad | Archivos | Leídos íntegros | Pendientes materiales |
|---|---:|---:|---:|
| SKILL.md | 1 | 1 | 0 |
| references | 22 | 12 | 10 |
| scripts | 12 | 2 | 10 |
| library | 2 | 0 | 2 |
| assets | 1594 | 0 | 1594 |
| **Unidad** | **1631** | **15** | **1616** |

Se leyeron además README y LICENSE: **17 archivos completos en total**. De los otros 32 archivos externos a la unidad, diez siguen pendientes por pertinencia: CHANGELOG, tres tests, el workflow de validación y cinco archivos de ejemplos/atribución de v2. Los otros 22 quedan fuera de este alcance temático por su ruta de distribución, instalación o promoción; no se presume leído su contenido. No se excluyeron los assets de la unidad para reducir artificialmente el denominador.

Los 1594 assets se distribuyen en icons 932, objects 122, ui 117, moments 90, components 87, photos 67, scenes 61, effects 56, layout 41, backgrounds 7, diagrams 6, motion 5 y tres archivos base. Se conocen funciones generales por referencias y rutas; no se han demostrado equivalencias funcionales entre sus archivos ni revisado cada SVG, imagen, poster, ejemplo, JSON o módulo. Una familia de iconos no son cientos de skills, pero tampoco cientos de lecturas realizadas.

### Lecturas completas fijadas

Rutas relativas a skills/taste-skill salvo README y LICENSE. Cada fuente se recuperó del commit indicado; el [árbol fijado](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0) y el CSV permiten resolver los enlaces sin una rama mutable.

| Archivo | Blob | Cobertura |
|---|---|---|
| SKILL.md | 7dc7a9fed097364515581a28ec45ef955620eede | Instrucción completa, incluidos hook, flujo, reglas y cierre. |
| references/copy.md | e6321d861559951f5cf95218de38b1f8c48da7c8 | Completa. |
| references/copy-voice.md | 5c55910f305611c3c639528d5b85a4f6cdb6e18a | Completa. |
| references/copy-registers.md | 88c5bc0794557b555253aa7c8846b41d04614bf2 | Completa. |
| references/copy-moves.md | 1394ff936afda8d08fa7071c7b66b7351c390c6f | Completa. |
| references/copy-tells.md | 64ec4e4a5d587246316ded08d23158f1b9fb1c2e | Completa. |
| references/system.md | f9b5c3ce4da9a32aab40c80e9313b5fbd14f81ba | Completa; recetas y ejemplos de estructura/formularios. |
| references/layout-v4.md | a25f13b6fd5ce2ebe1ddc4d8d9b8b2a932adf257 | Completa; pantallas, héroes, medidas y comprobaciones. |
| references/sections.md | 7f0d11c1ff2df0d86ea1bdc6682ba98a92b0779c | Completa; planes por tipo y rutas con/sin fotografías. |
| references/gate.md | ed904187f752f76040e778100ac7da50fbd90bb9 | Completa. |
| references/photos.md | 5e8e3bedce8b2afddea88a637847b79260f47150 | Completa; no equivale a mirar su biblioteca. |
| references/motion.md | 91ba26931f8c382f2c01504e1276f89d209c94ee | Completa; no equivale a observar movimiento. |
| references/perf.md | 675fede76b0990363293fc2aa3f1c9b63fa3214d | Completa; no equivale a ejecutar mediciones. |
| scripts/start.mjs | 8ad292b7a6641ee8548a767b8583296750e8f428 | 471 líneas completas, lectura estática. |
| scripts/gate.mjs | c5b13d0cd7fbd7c616aeaa0325656a524d0b93cd | 892 líneas completas, lectura estática. |
| README.md, raíz | 0e5fc527f760df0657f352f1a50d826f67b723a0 | Texto completo; imágenes enlazadas no inspeccionadas. |
| LICENSE, raíz | 48a2f6640b81ff8eca9ce7f6a96337692713ef5b | MIT, copyright 2026 Leonxlnx. |

El núcleo que la entrada obliga a leer antes de construir —copy, copy-voice, system, layout-v4 y sections— quedó completo. Las referencias complementarias leídas permiten contrastar sus consecuencias, pero no completan todas las dependencias de realización.

### Licencia, ejemplos y evidencia

La licencia raíz es MIT. Las referencias describen fotografías de Commons/Unsplash, fuentes de Google Fonts e iconos de terceros; **MIT del repositorio no acredita por sí sola derechos de cada recurso externo, marca o adaptación**. El árbol contiene archivos específicos de créditos, y photos.md prescribe lista con autor, licencia, página y adaptación. No se verificaron aún esos registros ni términos de cada activo; no se recomienda reutilización literal de la biblioteca a partir de este expediente.

README presenta cuatro imágenes como ejemplos de ejecuciones v2 anteriores y un CREDITS.md. Están inventariados, no inspeccionados visualmente: ni sus imágenes ni una captura actual prueban funcionamiento, originalidad o efecto de v2.5.1. El árbol también contiene tests/frontmatter.mjs, tests/kit-clean.mjs y tests/text-encoding.mjs; siguen pendientes de lectura. No confundir existencia de tests o scripts con resultados obtenidos.

Las referencias mencionan un estudio de 327 sitios y puntuaciones de pruebas de páginas. En los archivos leídos no se acompaña el corpus, los jueces, el instrumento completo, los prompts, las condiciones comparables o los resultados necesarios para reconstruirlos. Son **afirmaciones experimentales del autor pendientes de contraste**, no experimentos de VALIRIS ni evidencia independiente de mejora creativa. No se afirma que no existan datos en otro lugar del repositorio aún pendiente.

## 3. Reconstrucción del mecanismo real

### 3.1 La clasificación decide qué se permite construir

El primer paso identifica lo vendido, público, acción principal y hechos. La tipología de negocio conduce a software, gaming, tech, product, service o place, con equivalencias entre categoría de página y tipo del sitio. Esa clasificación cambia las paletas, pesos tipográficos, cantidad y clase de imágenes, componentes y efectos permitidos, planos de secciones, movimiento y comprobaciones.

Por ejemplo, un lugar físico se apoya en fotografías, visita, oferta, horarios y reserva; software debe mostrar su asunto en una ventana y fragmentos de UI; juegos deben nombrar el juego y mostrar su mundo; productos deben mostrar objeto, uso y partes. Hay diferenciación relevante respecto a una única landing de SaaS. Pero la categoría actúa también como legislación estética: ciertas formas y medios quedan prohibidos por sector, aun sin examinar propósito particular.

### 3.2 Copy primero, con una biblioteca de voz y restricciones fuertes

Copy-voice parte de una ficha de hechos: categoría, comprador, sustituto actual, diferencia demostrable, palabras del cliente, cifras con procedencia, personas, detalles reales, límites, oferta y acción. Cuando falta material propone reducir o eliminar una sección en vez de inventar prueba. Los registros cambian selección de hechos, sintaxis, sujeto, humor y atención, no solo adjetivos. Se reconocen tono variable por situación y rasgos de voz estables.

La edición revisa intercambio con nombre de competidor, similitud entre páginas, lectura en voz alta y hábitos producidos por correcciones anteriores. Esta última capa es especialmente pertinente: eliminar vocabulario de entusiasmo puede fabricar otra voz uniforme de modestia y ironía. El propio texto desaconseja optimizar para un detector de IA.

Al mismo tiempo, copy.md domina las otras referencias: limita h1 a categoría/comprador/lugar, fuerza sustantivos en encabezados, veta preguntas fuera de FAQ, restringe metáfora, elimina ciertas frases, fija cuotas de dispositivos y reduce cantidades de palabras por tipo de pantalla. Por ello, voz propia opera dentro de un espacio editorial estrecho. Una taxonomía de registros ayuda a pensar; asignar una por oficio o por diferencia con la página anterior no acredita voz apropiada.

### 3.3 Variación mediante reparto de opciones dentro del kit

La fuente pide repartir opciones y conservar la primera, con excepciones concretas de material, marca y ajuste. No ofrece aquí una comparación entre hipótesis conceptuales. scripts/start.mjs permite verificar el mecanismo: filtra las paletas, favorece las asociadas al oficio, prioriza las no usadas recientemente y sortea entre opciones. Para tipografía fuera de place, la afinidad declarada en type.json se eleva al cubo y se multiplica por factores de recencia y diversidad de clase; por tanto una puntuación 3 aporta un peso base 27 veces el de 1 antes de esos factores. Las opciones recientes se atenúan, no se excluyen absolutamente. Place prioriza una familia de grupo por oficio. El generador usa Math.random; aquí no se ejecutó ni se observó una distribución.

El script admite colores de marca y pares forzados, aunque el flujo recomendado restringe la elección. La historia se guarda localmente; el historial entre carpetas es optativo, mediante TASTE_SKILL_RECENT. La ausencia de repetición global no está garantizada por instalar la skill. Los valores de afinidad, la gama de paletas y las familias de fuentes de las dos bibliotecas siguen pendientes de lectura.

Otras partes se reparten desde listas de navegación, cierre, footer, ritmo, botones y marca. Héroes, imágenes, efectos y momentos tienen sus propios recursos, no inspeccionados aquí. Hay un procedimiento real para variar combinaciones, pero cantidad de combinaciones y novedad conceptual son afirmaciones distintas.

### 3.4 La composición se ajusta a pantallas de juicio

Layout-v4 define el encuadre que llama judge tile: scroll en múltiplos de la altura de viewport. Las secciones deben ocupar una o dos pantallas exactas; cada tile debe mostrar una sola sección. Del contenido disponible se deriva cortar, dividir, agrupar o añadir imagen para cumplir ventanas de ocupación. Los bordes y columnas se mantienen iguales y las variantes de hero tienen medidas prescritas.

La fuente declara que sus referencias Figma/x.ai todavía dejan ver una sección vecina, mientras que la regla propia pretende ir más allá. Por tanto, ni siquiera presenta la pantalla completa aislada como mera transcripción de esas referencias: es una elección explícita del autor. La justificación de algunos umbrales se vincula a puntuaciones y capturas en tamaños de juez; no se ha demostrado que esas condiciones representen navegación, comprensión o decisiones de visitantes reales.

### 3.5 Fotografía y movimiento se convierten en material obligatorio

Las imágenes deben mostrar el asunto y no ocupar un hueco con decoración ajena. La fuente distingue imágenes del cliente, detalles de biblioteca, búsquedas vivas y sustitutos de borrador, con créditos y planes de reemplazo. Exige mirar candidatos a tamaño real y controlar recorte, legibilidad de marcas, sujeto, luz y resolución. Son operaciones concretas; aquí se han leído, no realizado.

En place, cantidad de fotografías disponibles determina longitud de página. Para productos y juegos sin assets, se diseñan slots terminados con sustitutos: fotografías del mismo tipo de objeto o entorno. La metadata y el informe registran que son provisionales, pero se prohíbe avisarlo en la propia página. Este punto es material para la crítica de autenticidad.

Movimiento incluye en todas las páginas una entrada del hero, uno o dos momentos y respuestas de hover/press. El texto exige propósito, estado legible sin movimiento, alternativas para ausencia de script y preferencias reducidas. Sin embargo, también hace obligatorias las tres capas y sus pautas numéricas, y penaliza la ausencia del momento incluso cuando no se ha demostrado su necesidad.

### 3.6 Realización, controles y cierre

El flujo copia un kit y utiliza clases y scripts prescritos; en un proyecto existente conserva su stack con las adaptaciones descritas. Se prohíbe modificar el kit para resolver checks. El flujo completo solicita checks de consistencia, layout, copy, rendimiento y capturas, además de revisión. Después un gate mantiene la construcción abierta durante rondas y distingue PASS, FAIL, OPEN, QUICK, SETUP, ERROR, OFF y DONE solicitado por usuario.

La lectura íntegra de gate.mjs confirma una distinción esencial: **su ejecución de consistency usa --quick a 1440/390**, más layout en 1440/390, comprobaciones estáticas y copy-lint. No invoca por sí mismo el conjunto completo de rendimiento, interacciones y movimiento que el flujo exige antes. gate.md enumera formas, reducción de movimiento, hover y recorridos de scroll entre lo que la vía quick omite. Por ello un PASS del gate no acredita retrospectivamente esas pruebas completas.

El código distingue comprobación fallida de comprobación no realizada, conserva errores, reduce reejecuciones sin cambios, registra excepciones particulares y permite cerrar como OPEN con fallos. También eleva hero-enter y moment-none a bloqueos de estilo. Esto prueba que existe lógica de orquestación, no que todos sus detectores sean correctos ni que completar tres rondas mejore una página. consistency.mjs, copy-lint.mjs, layout/check.mjs y los demás módulos materiales siguen pendientes.

## 4. Crítica situada para VALIRIS

### A. Evitar una plantilla no equivale a entregar capacidad creativa general

La fuente redistribuye una gran cantidad de decisiones dentro de una gramática relativamente fija. Esto puede ser útil como sistema de producción de una colección comercial coherente. Su resultado no demuestra cómo descubrir una oportunidad, inventar un mecanismo de interacción, seleccionar entidades o producir una representación necesaria al problema. El repertorio pertenece sobre todo a Realization y a una dirección visual concreta.

**Ejemplo propio:** dos páginas de talleres de reparación pueden variar familia tipográfica, acento, cierre y composición de fotografías y seguir planteando la misma oferta de manera intercambiable. Una diferencia más sustancial podría surgir de mostrar diagnóstico, seguimiento o documentación de una reparación, si la realidad del servicio lo permite. Ese nuevo mecanismo no se obtiene del sorteo de paletas.

**Contraejemplo:** una página sencilla de un taller puede necesitar exactamente horarios, ubicación, servicios y contacto. Forzar una invención funcional o una firma visual extraordinaria también puede desviarla. La crítica es sobre la afirmación de especialización creativa universal, no contra producir una buena página convencional.

### B. La variedad debe responder a material y propósito, no a antigüedad de uso

El historial combate repetición superficial, pero la primera opción sorteada puede venir acompañada de una justificación posterior. Explicar que un tono representa un material no prueba que ese material pertenezca a la marca. Exigir variación entre negocios tampoco autoriza romper continuidad dentro de uno. Los pesos por oficio son un prior editorial; no evidencian que toda clínica deba ser sobria o todo juego tecnológico.

El contraejemplo que la fuente reconoce —el cliente tiene identidad propia— es importante: sus colores y voz prevalecen en varias rutas. VALIRIS debe conservar esa distinción sin importar el reparto como autoridad creativa. S001-K02, S005 y S007-K04/K05 ya cubren pertinencia, alternativas sustanciales y continuidad.

### C. La ficha de hechos es más fuerte que su catálogo de señales prohibidas

La práctica más útil de copy es sustituir adjetivos y detalles ficticios por material real, reconocer falta de evidencia y revisar si la misma voz invade clientes distintos. Sus cuotas de frases, nombres o figuras no son una medida de autenticidad ni de calidad. La afirmación causal de copy-tells sobre cómo el entrenamiento produce un estilo se mantiene como explicación del autor, no resultado verificado.

**Ejemplo propio:** un archivo de memoria oral puede usar una frase extensa de una entrevistada porque su vacilación cambia el sentido; fragmentarla para cumplir un presupuesto de palabras puede borrar la voz. Un museo puede necesitar una pregunta como título de una controversia. **Contraejemplo:** usar una cita ficticia y un nombre particular para parecer humano añade especificidad engañosa. La solución no es buscar un nombre menos frecuente, sino mantener la procedencia y la condición de la muestra.

S007-K01–K03/K08, S001-K05 y S002-K03 ya contienen mecanismos suficientes para retener esta distinción sin crear otros K equivalentes.

### D. Un sustituto de borrador puede comunicar un hecho aunque el HTML lo marque

La fuente prohíbe pruebas y testimonios inventados, pero permite horas y precios plausibles en place y sustitutos de objetos, entornos, habitaciones o key art. data-assumed/data-source y el informe al cliente permiten trazabilidad interna; no corrigen lo que un visitante interpreta si esa página sale del contexto de revisión. Quitar el logo de otro fabricante no transforma su producto en el del cliente. Que una fotografía tenga licencia y crédito no acredita la relación semántica que la página insinúa.

**Ejemplo propio:** una página de una posada muestra como habitación una estancia de referencia y un precio supuesto. El propietario que recibe el informe entiende el borrador; una persona que abre un enlace aislado puede inferir oferta y espacio reales. La distinción relevante es qué sabe cada destinatario en el momento de decidir, no si existe una propiedad HTML.

**Contraejemplo:** un tablero privado de dirección visual rotulado como exploración puede usar referencias para comparar encuadre y luz, con atribución y sin prometer que retratan el inmueble. No corresponde eliminar toda referencia visual ni todo dato sintético; sí preservar su condición para la audiencia pertinente. S007-K08 ya lo expresa. No retener la prohibición general de rótulos ni trasladar datos plausibles a un producto real.

### E. El encuadre de evaluación puede gobernar el contenido

La regla de una sección por pantalla permite obtener capturas ordenadas. También puede incentivar añadir fotografías, omitir una fila o alargar el scroll por ocupar una caja. Las recetas de place exigen grupos con igual número de filas para que midan lo mismo, mientras copy-voice exige que cuenten los hechos reales y que la forma pueda ser desigual. Ambas reglas pueden entrar en conflicto.

**Ejemplo propio:** una escuela tiene dos formatos de curso y siete condiciones necesarias para inscribirse. Reducir las condiciones o inventar un tercer formato para llenar una fila deteriora el significado aunque el screenshot sea equilibrado. **Contraejemplo:** una presentación guiada de dos escenas deliberadas puede beneficiarse de un ritmo de pantalla completa. El encuadre es una decisión expresiva válida cuando sirve al contenido; no una norma transversal.

Los tamaños prescritos y stress tests no resuelven por sí solos aumento de texto, localización, contenido real largo, alturas imprevistas o comparación entre secciones. No se declara que la implementación falle en esas condiciones: se declara que no fue probada y que los criterios de la fuente no bastan para inferirlo. S008-K02/K03 y S010 mantienen esa separación.

### F. Un gate de conformidad necesita saber qué clase de afirmación juzga

El gate mezcla fallos funcionales, posibles errores de infraestructura, evidencia ausente, preferencias artísticas y exclusiones justificadas. Su tratamiento explícito de ERROR/OPEN y excepciones identificadas evita equiparar todo cierre con éxito, pero la severidad de una preferencia no la convierte en defecto universal. Un límite de cinco excepciones es una decisión operativa del autor, no prueba de que una sexta sea injustificada.

El control kit-edited usa una normalización textual que elimina espacios, signos y diferencias entre comillas incluso dentro de literales. Por inspección estática, un hash tras esa normalización **no demuestra equivalencia semántica** de dos archivos. No se ejecutó ni se intentó evadir el control. Asimismo, la regla contra detección de headless convive con una excepción declarada para el propio motion.js del kit, que muestra el hero en reposo a una captura headless. Esto puede ser una convención de captura útil; no acredita el comportamiento de entrada que realmente ve un visitante.

Perf.md delimita mejor su evidencia: describe mediana y dispersión, host cargado y cargas sin WebGL como proxy que no mide compilación de shaders en GPU real. Es una declaración metodológica valiosa; sigue sin ser un resultado ejecutado. S008-K02/K03/K05 y S007-K06 ya dan el marco para conservarla.

### G. Movimiento obligatorio y movimiento con propósito no son equivalentes

El plan pide cortar movimiento sin finalidad, pero el gate bloquea si falta una entrada y un momento. El documento llega a añadir una pantalla de statement a un lugar sin fotografías para alojar el momento obligatorio. Esa reparación aumenta contenido y recorrido por satisfacer una categoría de evaluación.

Motion.md describe ocultación transitoria de palabras durante la entrada y a la vez promete no añadir demora antes de leer. Es una tensión documental que una captura en reposo no puede resolver; sin inspección/ejecución de motion.js no se cuantifica un retraso real. Una respuesta de hover ayuda a expresar acción; una entrada de hero o un momento pueden aportar carácter, o competir con la tarea. S002-K04 y P05–P07 ya permiten situar esta decisión sin prescribir movimiento universal ni prohibirlo universalmente.

## 5. Conocimiento conservado y delta respecto al patrimonio

| Mecanismo localizado | Patrimonio previo | Decisión en esta tanda |
|---|---|---|
| Ficha de hechos, exclusión de falsa prueba, relación entre claim y visual | S007-K08; S008-K02 | Incorporar el caso de sustitutos y metadata invisible como contraste; no duplicar K. |
| Revisión de hábitos nacidos de corregir clichés | S007-K01/K03 | Convergencia documental; eficacia no demostrada ni independencia de linaje presumida. |
| Contenido y cantidad de unidades siguen la realidad | S003-K04; S007-K02 | Conservar razonamiento; rechazar cuotas opuestas y simetría obligatoria. |
| Voz continua, tono adaptado a estados de compromiso | S002-K03; S001-K05 | Concreciones de copy, no capacidad nueva de experiencia. |
| Variación con invariantes y memoria entre sesiones | S005; S007-K04/K05 | Distinguir reparto formal y alternativas sustanciales; no adoptar el algoritmo. |
| Prueba renderizada, condiciones comparables y límites del proxy | S007-K06; S008-K02/K03 | Material de Realization; no equivalencia entre score y excelencia. |
| Cierre con fallos/ausencias/excepciones declarados | S008-K05 | Corroboración documental; no importar rondas fijas ni hook. |

**Nuevas unidades K: cero en este avance.** Se ha reconstruido suficiente mecanismo para detectar aportaciones útiles y límites específicos, pero lo intelectualmente retenible de este núcleo ya tiene formulaciones más generales y condicionadas en el patrimonio. No se crea un identificador por cada lista de recetas o cada script. Las referencias y módulos aún pendientes podrían aportar conocimiento distinto; no se adelanta su juicio.

**Destino provisional:** Realization para repertorio de oficio, manejo de activos y contrastes entre implementación/evidencia; Creative como evidencia negativa contra confundir variedad formal, sorteo, voz menos frecuente o paso de un checker con una decisión creativa valiosa. No trasladar el estilo comercial, sus vetos, su clasificación de negocios ni sus estados de gate a la futura arquitectura de Creative Engine.

## 6. Cursor de continuidad y estado registral

Este expediente no se cierra como estudio documental completo. Queda cobertura material pendiente; no hay un bloqueo de autenticación ni imposibilidad demostrada de recuperar las fuentes. La entrada y el árbol están disponibles y fijados. La continuidad debe usar el mismo commit o registrar explícitamente un delta de versión.

Pendiente preciso, con blobs en el CSV:

1. **Diez referencias:** backgrounds.md, cards.md, diagrams.md, effects-creative.md, effects-objects.md, effects-usage.md, icons.md, moments.md, scenes.md y sections-library.md.
2. **Código central no leído:** consistency.mjs (1.015.117 bytes), copy-lint.mjs, perf.mjs, photos.mjs, icons.mjs, effects.mjs, moments.mjs, shoot.mjs y las dos plantillas HTML de scripts. Start y gate no necesitan releerse salvo contraste de dependencia.
3. **Kit de base y verificadores:** system.css/system.js/starter.html, layout/check y layout-check, motion y sus dependencias; las dos bibliotecas JSON. Después delimitar familias de activos por función y equivalencia efectivamente examinada, conservando cada archivo pendiente que sea material.
4. **Ejemplos/evaluaciones/atribuciones:** cuatro imágenes v2 y CREDITS, tests/workflow, CHANGELOG y créditos particulares del kit. Las pruebas mencionadas por las referencias requieren buscar los materiales que permitan reconstruirlas; no asumir que las imágenes promocionales los sustituyen.

La fila 0004 debe conservar estado de **lectura parcial / en estudio**, con S014 y el CSV como avance concreto. No aumentar el contador de estudios completos por esta unidad. No sumar 1631 archivos al número de skills independientes. P01–P07 permanecen cerradas, no se implementa ni se diseña P08 y no se atribuye mejora experimental.

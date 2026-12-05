# C006 — Posibilidades computacionales: actuar sobre lo que genera un resultado y construir nuevas operaciones

Fecha: 2026-12-02. Etapa 04; base de comparación `9c60790fcb12bcd0c567f8e449e9f5eba9b92491`. **Fuente complementaria separada de las skills. Dos formulaciones propias, C006-K01 y C006-K02; Apparatus aporta especialización y contraste, sin K adicional.** No se propone arquitectura de la colección ni se implementan sistemas. Los ejemplos propios son hipótesis de producto, no resultados experimentales.

## 1. Pregunta y relación con el patrimonio

La pregunta es qué puede concebirse cuando el medio permite transformar operaciones, relaciones y contextos de cómputo, además de producir una representación final. El patrimonio ya contiene operaciones persistentes, reglas con excepciones y grados de libertad elegidos (C001); representaciones que cambian el razonamiento disponible (C002); y variantes conservadas mediante decisiones de reconstrucción (S027). Repetir esas ideas con un editor visual nuevo no ampliaría por sí solo P08.

Este estudio delimita dos diferencias. La primera convierte una modificación deseada del resultado en una pregunta sobre **qué debe cambiar en su procedimiento generador**. La segunda permite que **una construcción realizada por la persona pase a ser una operación que pueda aplicar después**, con dependencias y libertades seleccionadas. Son capacidades de producto relacionadas, pero no equivalentes: puede haber edición inversa de una función preexistente sin construir nuevas funciones, y puede haber autoría de operaciones reutilizables mediante lenguaje sin edición directa del resultado.

Un frente vecino, [S030](../analyses/S030-live-programming-holes.md), estudia cómo conservar resultados parciales y cálculos pendientes cuando una regla todavía falta. La fuente primaria de Hazelnut Live se registra allí y en el manifiesto común; **no se duplica como una tercera K de C006**. La investigación de modelos discrepantes e incertidumbre corresponde a otro frente: una decisión no especificada no se convierte aquí en una variable aleatoria.

## 2. Fuentes delimitadas, versiones y alcance efectivo

### A. Sketch-n-Sketch, UIST 2019

[Brian Hempel, Justin Lubin y Ravi Chugh, *Sketch-n-Sketch: Output-Directed Programming for SVG*](https://jlubin.net/assets/uist19.pdf), UIST 2019, pp. 281–292, DOI [10.1145/3332165.3347925](https://doi.org/10.1145/3332165.3347925). Copia PDF de doce páginas alojada por uno de sus autores, recuperada el 2026-12-02. SHA-256 `f5f62582caf10ab232c90e65e81b811650ae8e8d91051316418ad80e14544ba6`.

**Lectura textual completa**, incluidas limitaciones, trabajo relacionado, conclusión y referencias. Se contrastó la extracción inicial con texto nativo del PDF y se inspeccionaron visualmente las páginas 1, 4 y 6: resultado recursivo y herramientas, selección entre cambios, listas seleccionables, abstracción y herramienta nueva, flujo de transformación y valores intermedios. Las demás figuras no se inspeccionaron separadamente como imágenes; de las galerías se leyeron los rótulos y fragmentos de código recuperados por la extracción textual, sin inspección visual de cada diseño ni auditoría de todos los programas. No se vieron los vídeos suplementarios, no se leyó el apéndice suplementario sobre inferencia de tipos para herramientas, no se ejecutó el editor ni se auditaron repositorio, solver o artefactos.

La copia declara copyright de autores/titulares y derechos de publicación licenciados a ACM, con condiciones para copias personales o de aula. No se atribuye una licencia abierta general ni se incorpora el PDF al patrimonio persistido. La fecha interna de modificación del archivo no cambia el año de publicación.

### B. Apparatus y un proceso de diseño documentado

Se leyeron íntegramente estas cinco páginas profesionales, diferenciando propuesta, estado descrito y crítica:

| Fuente | Fecha y cobertura |
|---|---|
| [Apparatus](https://aprt.us/) | Página de presentación recuperada 2026-12-02, incluidos propósito, ejemplos y guía. No se ejecutó el editor ni se siguieron todos los enlaces. |
| [Apparatus prototypal inheritance](https://dynamicland.org/archive/2015/Apparatus_prototypal_inheritance) | Índice archivado de una conversación de enero de 2015, con el primer mensaje de Bret Victor incluido. Se leyó la página; no equivale a leer todos los mensajes del hilo. |
| [Toby Schachman, notas sobre prototipos](https://dynamicland.org/archived-emails/2015/01/email-DL2015-01-59d331.html) | 2015-01-06. Instancias, modificaciones locales, propagación y referencias; mezcla observaciones y decisiones todavía propuestas. |
| [Toby Schachman, fundamentos y representación de propiedades](https://dynamicland.org/archived-emails/2015/01/email-DL2015-01-a8e50e.html) | 2015-01-17. Estructura heredada, propiedades propias/heredadas y vídeo enlazado no visto. |
| [Respuesta de Bret Victor](https://dynamicland.org/archived-emails/2015/01/email-DL2015-01-e16c7d.html) | Discusión de presentación horizontal y visibilidad de relaciones; incluye texto citado del mensaje anterior, que no es evidencia independiente. |

Se descargaron e inspeccionaron tres imágenes originales de ese hilo: [estructura de herencia](https://dynamicland.org/archived-media/2015/01/attachment-DL2015-01-0b619f.png), [propiedades de una instancia y su origen](https://dynamicland.org/archived-media/2015/01/attachment-DL2015-01-07ffe8.png), y [alternativa de presentación horizontal](https://dynamicland.org/archived-media/2015/01/attachment-DL2015-01-ed2dc0.png). No se infiere comportamiento ejecutado de esas capturas. La página de Apparatus declara licencia MIT para su código; no se verificó aquí el repositorio ni se extiende esa declaración a los correos o imágenes archivados.

No se buscó acumular sistemas afines. Los antecedentes mencionados por Sketch-n-Sketch —CAD, programación por demostración, constraints, versiones previas del propio proyecto— proporcionan contexto bibliográfico; sus nombres no se cuentan como unidades estudiadas. Consultas, resultados descartados, versiones, hashes y cursores están en el [registro de evidencia](../evidence/stage04-S030-C006-read-register.json).

## 3. Qué hace el sistema y qué no demuestra

Sketch-n-Sketch conserva un programa textual como artefacto principal y ofrece manipulaciones sobre sus resultados gráficos. Una selección o gesto puede producir cambios al programa, que vuelve a evaluarse. Las modificaciones textuales siguen siendo posibles. Esa convivencia evita identificar programación visual con ocultar el procedimiento o reemplazarlo necesariamente por bloques.

La contribución estudiada va más allá de arrastrar una figura para cambiar una coordenada. Hace seleccionables ciertos valores intermedios; permite focalizar la expresión cuyo contexto debe recibir una modificación; aplica refactorizaciones desde selecciones en el resultado; y conserva procedencia de ejecución para relacionar lo seleccionado con expresiones del programa. La procedencia tiene límites: el artículo reconoce información de control descartada y problemas de coste/legibilidad en casos mayores.

Un ejemplo muestra por qué la interpretación no es automática. Al igualar el color de dos líneas, puede conservarse uno u otro origen, o introducirse una relación compartida. El sistema ofrece candidatos y previsualiza cambios de código y resultado. Que dos alternativas terminen con colores iguales no significa que se comportarán igual al seguir editando. También hay constantes congeladas y una elección de contexto para que una acción modifique una definición o una aplicación pertinente.

En la abstracción del logotipo, las figuras se agrupan como una lista, se selecciona esa construcción y se extrae una función. Parte de las definiciones usadas sólo por la construcción entra en su cuerpo; las variables libres restantes pasan a parámetros. La función aparece como herramienta de dibujo cuando su tipo permite una interacción compatible. **No se ha aprendido una intención general a partir de una imagen**: se aplican transformaciones concretas sobre una construcción con estructura disponible, con heurísticas y decisiones de la persona.

Los autores presentan dieciséis diseños paramétricos construidos sin editar texto, incluidos repetición y un caso recursivo. Documentan estas posibilidades mediante sus propios ejemplos; no demuestran facilidad para personas novatas, productividad general o superioridad creativa, ni se ha comprobado aquí el prototipo por ejecución independiente. El artículo asume usuarios cómodos con el código. De quince tareas del benchmark de dibujos paramétricos considerado, completa cuatro y realiza parcialmente otras dos. El caso parcialmente abstraído que no incorpora todos los usos de una anchura resulta especialmente pertinente: una abstracción aparentemente correcta puede fallar al variar aquello que debía admitir.

El sistema sólo ofrecía una condición de terminación recursiva —profundidad fija— y sus transformaciones estaban programadas individualmente. No se transfiere de ahí la promesa de inferir cualquier procedimiento, invertir cualquier función o resolver toda intención mediante manipulación del resultado. El apéndice técnico, vídeos y código pendientes limitan afirmaciones de realización, pero no ocultan un requisito conceptual imprescindible para comprender los dos mecanismos delimitados.

## 4. C006-K01 — Usar un cambio deseado en el resultado para explorar qué debe cambiar en su procedimiento generador

**Formulación propia.** Cuando un resultado depende de una construcción que conserva relaciones comprensibles, la persona puede expresar parte de su intención modificando ese resultado. El producto puede convertir esa acción en alternativas de cambio sobre la construcción, haciendo reconocible qué conserva, altera y generaliza cada alternativa. La intención expresada por el resultado restringe posibilidades; rara vez determina por sí sola una única modificación correcta.

**Operación generadora.** El punto de partida deja de ser exclusivamente «elige una operación y ajusta sus entradas». También puede ser «esta consecuencia debería ser distinta; examinemos qué decisión produciría esa diferencia». Para que la inversión sea significativa hace falta conocer alguna relación entre fuente, proceso y resultado, y delimitar qué se puede modificar. No basta con regenerar una imagen semejante: se necesita conservar la diferencia entre tocar un dato, cambiar una regla y alterar el alcance de una definición.

### Ejemplo hipotético desarrollado: componer una coincidencia en una secuencia audiovisual

Una autora organiza varios fragmentos grabados y quiere que una imagen llegue cuando termina una frase. En una interfaz convencional tendría que decidir de antemano qué control modificar. En otra propuesta podría marcar en el resultado la coincidencia que busca y examinar formas distintas de producirla.

Si la imagen aparece demasiado pronto, podría retrasarse su inicio, prolongarse un fragmento visual anterior del que depende ese inicio o modificarse la regla que distribuye las duraciones visuales, manteniendo anclada la voz. Si el montaje contiene una repetición gobernada por esa regla, cambiarla podría desplazar varios encuentros posteriores. Las alternativas comparten una coincidencia visible y expresan decisiones diferentes sobre ritmo, duración y estructura. Cambiar sólo la duración de la propia imagen no bastaría para desplazar su inicio en este modelo.

La autora puede declarar que la grabación vocal conserva su velocidad original y que cierto punto de entrada ya está fijado. Eso reduce libertades admisibles. No determina automáticamente cuál de las alternativas restantes es mejor. Un resultado previsto debería mostrar qué otros encuentros cambian, y la selección tendría que permitir distinguir una modificación de esta aparición de una modificación de la regla que produce todas las apariciones.

La procedencia resulta relevante cuando varias construcciones dan el mismo aspecto. Un fragmento visible puede pertenecer simultáneamente a una secuencia, a una repetición y a una selección temporal. Arrastrarlo sin reconocer el nivel de intervención podría alterar una relación distinta de la que la autora quería explorar. El concepto necesita una forma pertinente de identificar ese alcance; no obliga a dibujar toda la estructura ni a imponer un editor de nodos.

La posibilidad nueva es deliberar sobre **causas editables de una consecuencia deseada**, no simplemente mover bloques. El caso es una transferencia hipotética desde la estructura explícita de los dibujos a un modelo temporal también explícito; la fuente no implementa ni evalúa este producto audiovisual.

### Condiciones, contraejemplos y valor

Una imagen final sin información de construcción puede admitir muchas explicaciones incompatibles. Prometer recuperar su procedimiento verdadero excedería lo disponible. Un cambio deseado también puede resultar imposible bajo las libertades fijadas; la herramienta debe poder conservar esa incompatibilidad en lugar de relajar una condición silenciosamente.

Cuando sólo hay una entrada directa y la persona conoce su valor, un control convencional puede bastar. Presentar diez programas candidatos casi indistinguibles puede aumentar la carga: el propio artículo reconoce esa dificultad. La edición del resultado tampoco sustituye elegir qué vale la pena producir ni puede demostrar que una transformación preserva una intención artística.

**Delta.** C001-K02 trata relaciones que actúan durante la manipulación; C001-K03, fijaciones y acoplamientos conocidos. Aquí el cambio observado abre una **elección entre modificaciones de la construcción que lo harían posible**, incluida su generalidad. C002-K02 modifica supuestos para ver consecuencias; C006-K01 permite partir de una consecuencia deseada para interrogar cambios posibles en los supuestos o en la construcción. No afirma que ambos sentidos sean simétricos ni que la inversión sea única. R04 ya distingue fin y forma, pero no especifica esta relación operable entre resultado, procedencia y alternativas de transformación.

**Destino y evidencia.** Creative P02/P05/P06 y P03 cuando el alcance modifica identidad o relaciones. Realization tendría que preservar procedencia suficiente, transformaciones admisibles, libertades fijadas, selección de contexto y comparación de consecuencias. No se elige algoritmo de síntesis, solver ni lenguaje. Fundamento: A, recorrido del logotipo, diseño/implementación, procedencia y limitaciones sobre intención humana. La secuencia audiovisual y sus decisiones son elaboración propia.

## 5. C006-K02 — Convertir una construcción situada en una nueva operación generadora, haciendo explícito qué conserva y qué puede variar

**Formulación propia.** Un producto puede permitir que la persona produzca una construcción, identifique relaciones que desea conservar y la convierta en una operación aplicable a otros casos. Lo reutilizado es un modo de producir resultados con dependencias seleccionadas. La persona amplía su repertorio de acción mediante el trabajo mismo, sin que cada nueva acción deba estar previamente enumerada como una herramienta de fábrica.

**Operación generadora.** Delimitar la construcción que se promueve a operación; distinguir decisiones internas de entradas variables; conservar relaciones pertinentes y resolver qué referencias siguen ligadas al contexto original. Un resultado concreto no contiene por sí solo esa distinción. Una constante accidental puede necesitar convertirse en parámetro; una proporción deliberada puede necesitar permanecer como relación. El criterio de abstracción es parte de la autoría.

Esta operación no consiste sólo en guardar la configuración de una herramienta ya existente. Puede definir una composición nueva de acciones y relaciones. Tampoco equivale a grabar una lista de gestos sobre coordenadas absolutas: la operación debería expresar qué hace a la construcción trasladable a otro caso. La fuente permite estudiar esa diferencia porque la extracción usa variables y dependencias del programa, y porque documenta un fallo cuando la abstracción no conserva la parametrización necesaria.

### Ejemplo hipotético desarrollado: un editor donde la autora construye su propio tipo de anotación

Una investigadora prepara láminas para comparar documentos. En un caso concreto compone dos fragmentos enfrentados, un intervalo de separación y marcas que señalan un detalle correspondiente en cada uno. La relación importante no es la posición absoluta de todos los elementos: es que las marcas sigan ligadas al detalle de cada fragmento y que el espacio entre las dos partes sostenga una comparación legible.

Una alternativa de producto permitiría convertir esa construcción en una nueva herramienta de anotación comparativa. Al usarla con otros fragmentos, la persona vuelve a decidir cuáles son los detalles que quiere relacionar; el sistema no inventa la correspondencia semántica. Puede conservar una separación elegida o permitir ajustarla, y distinguir tamaño propio del fragmento de escala visual. El instrumento nuevo produce una configuración de relaciones, no una copia plana de la primera lámina.

El repertorio crece con una capacidad que no necesitaba existir como opción específica antes del trabajo. La autora puede después modificar la definición de su anotación, crear otra o conservar una aplicación independiente. Esas alternativas implican decisiones de vínculo: modificar la herramienta no debe cambiar sin explicación todas las láminas ya preparadas. C001 y S016 aportan conocimiento sobre persistencia, excepciones, copia y vínculo; aquí ese patrimonio se aplica a una operación que la persona ha creado a partir de una construcción propia.

La diferencia aparece al cambiar de contexto. Si la herramienta conserva referencias absolutas al documento original, una nueva lámina puede señalar detalles equivocados. Si abstrae todos los rasgos, puede perder el tipo de relación que hacía valiosa la anotación. Si convierte toda medida observada en regla, puede fijar una coincidencia accidental. La construcción debe poder examinarse en casos que hagan visibles esas diferencias; este expediente no los ejecuta ni convierte esa necesidad en un protocolo de validación de la colección.

### Contraejemplos, delta y frontera

Una construcción irrepetible cuyo valor depende de aquel encuentro puede merecer conservarse como obra, sin convertirse en herramienta. Pedir a cada persona que diseñe instrumentos añade una segunda actividad y puede ser una carga. Un duplicado plano, una plantilla con campos predefinidos y una operación generadora pueden ser soluciones legítimas diferentes; no se impone la más general.

**Delta sobre C001.** C001-K01 da duración y editabilidad a una operación; C001-K03 permite fijar y variar dimensiones para obtener instrumentos situados. La diferencia aquí es **producir la definición de una operación nueva a partir de una construcción con dependencias**, seleccionando su frontera y sus entradas, de modo que pasa a ampliar las acciones disponibles. Guardar un preset o congelar parámetros de una operación conocida queda cubierto por C001 y no se cuenta otra vez. Si una futura formulación eliminara esa promoción de construcción a operación, el delta desaparecería y debería integrarse como especialización de C001.

**Delta sobre S027.** S027-K02 cambia qué entidad soporta un coste y puede conservar una receta para reconstruir una variante. C006-K02 no depende de ahorrar recursos ni de reconstruir una variante concreta: convierte una construcción en una operación aplicable a casos nuevos. Una receta sin entradas y relaciones adecuadas puede reconstruir el primer caso y fallar como instrumento generalizable.

**Relación con C005-K03.** [La transformación comunitaria de las formas de crear](C005-shared-agency.md) plantea quién puede proponer, adoptar y sostener una nueva práctica durante el uso. Puede ocurrir sin extraer una operación computacional; C006-K02 puede ocurrir para una sola persona sin cambiar una práctica colectiva. Si ambas posibilidades coinciden, construir la operación y decidir su incorporación compartida siguen siendo problemas diferentes. La capacidad técnica de extender un repertorio no otorga autoridad para modificar las formas de participación de otras personas.

**Destino y evidencia.** Creative P02/P05, P03 por definición/instancia/referencia, y P06 para hacer comprensible qué se está convirtiendo en herramienta. Realization tendría que resolver alcance de referencias, captura de dependencias, parámetros, versiones y relación entre definición y aplicaciones. No se prescribe lenguaje, metaprogramación, inferencia automática o distribución de herramientas. Fundamento: A, abstracción del logotipo, herramienta derivada del tipo, refactorización, repetición y fallo parcial del benchmark. La anotación comparativa es elaboración hipotética propia.

## 6. Apparatus: especializaciones que precisan el patrimonio sin inflar el recuento

Las notas de enero de 2015 plantean una manera de componer diagramas: instanciar una construcción y modificarla en su contexto de uso, conservando la posibilidad de heredar otras propiedades del origen. Proponen que una modificación local no tenga que afectar al prototipo, mientras otros cambios del prototipo sí alcanzan a sus instancias. También discuten heredar estructura, no sólo valores.

Una captura permite observar una diferencia precisa. Una figura muestra una expresión que duplica su coordenada horizontal; su instancia conserva esa misma expresión, pero al tener otra coordenada obtiene otro valor. Se hereda una **relación que se evalúa en el contexto de la instancia**, no sólo el número obtenido en el origen. La captura de estructura muestra combinaciones heredadas y añadidos propios; la crítica visual debate cómo conservar simultáneamente una presentación compacta y relaciones perceptibles.

Esto profundiza C001-K02 y K03: lo que queda vinculado puede ser un valor, una expresión o una estructura, con consecuencias distintas. También especializa S019 sobre identidad/proyección y S016 sobre copia/vínculo. No se registra como nueva K. Que una expresión se reevalúe en otro contexto no decide por sí solo qué interpretación semántica debe conservarse; las referencias robustas a reagrupaciones aparecen como problema de diseño, no como una propiedad universal probada.

El material es valioso porque expone alternativas y tensiones durante la concepción, no porque certifique una solución final. Algunas frases de los mensajes son propuestas de comportamiento futuro. La página de presentación y los diagramas no prueban que toda esa propuesta se implementara. Se conserva esa diferencia y no se sustituye la observación por ejecutar el software.

## 7. Distinciones que atraviesan el frente computacional

| Distinción | Consecuencia creativa |
|---|---|
| Valor final / construcción que lo produce | Dos resultados iguales pueden responder de forma diferente a una edición posterior. |
| Cambio de entrada / cambio de regla / cambio de alcance | Una intención expresada sobre el resultado no determina por sí sola dónde intervenir. |
| Configuración conservada / operación nueva | Guardar un ajuste permite repetirlo; construir una operación puede ampliar qué casos pueden producirse. |
| Copia de valor / relación heredada / estructura heredada | Reutilizar puede conservar cosas diferentes y redistribuir control futuro. |
| Decisión ausente / variabilidad / inconsistencia | Un hueco de autoría no tiene automáticamente una distribución ni se resuelve tratándolo como dato erróneo. |
| Consecuencia computada / intención / compromiso externo | El cálculo puede explorar una propuesta; no conoce por sí solo su valor ni obtiene autoridad sobre personas o recursos. |

Estas distinciones no forman una secuencia ni un inventario obligatorio para cada encargo. Sirven para generar y discutir alternativas cuando la realidad del producto las hace pertinentes. Un resultado estático, una operación breve o un texto explícito pueden ser la solución adecuada.

## 8. Juicio de suficiencia del frente para la etapa 05

**Dentro del perímetro investigado, no se identifica una decisión creativa esencial que siga sin patrimonio para abordarla.** El juicio no afirma agotamiento de medios computacionales ni eficacia del agente. Se apoya en respuestas diferenciadas a las preguntas que motivaban este frente:

- Qué conservar para revisar y recomponer un trabajo: C001 y S027 ya aportaban operaciones, decisiones y condiciones de reconstrucción.
- Cómo partir de una consecuencia deseada sin ocultar la ambigüedad de su causa editable: C006-K01 añade procedencia, candidatos y alcance.
- Cómo permitir que el trabajo produzca nuevas posibilidades de acción: C006-K02 añade promoción de construcción a operación, con frontera y relaciones deliberadas.
- Cómo trabajar antes de decidir todas las reglas: S030-K01 conserva cálculo parcial, dependencias e instancias con contexto, sin fingir completitud.
- Qué relación mantiene lo reutilizado con su origen: el patrimonio de identidad/vínculo se profundiza con los valores, expresiones y estructuras de Apparatus.

La revisión de búsquedas distingue evidencia de convergencia y límites de descubrimiento. Varias consultas de skills recuperaron evaluación de agentes, optimización de prompts, automatización de diseño o uso de CAD: esos resultados no respondían al mecanismo buscado y no se elevaron a estudios por su popularidad. Una unidad pertinente se delimitó y estudió. Apparatus añadió precisión sin nueva formulación. Esto justifica selección y delimita lo observado; **unas pocas consultas no prueban ausencia de otras fuentes ni saturación del territorio**.

Leer los vídeos y artefactos de Sketch-n-Sketch, las demás guías PLT o el hilo completo de Apparatus podría enriquecer ejemplos y precisión. No se ha identificado en ellos una decisión conceptual imprescindible que la evidencia actual deje incomprensible. La corrección formal de implementaciones, el rendimiento y la representación accesible de una herramienta concreta requieren realización y evaluación situadas. Si una futura capacidad necesitara actuar en el mundo mientras faltan reglas, habría que reexaminar también su alcance conceptual y su promesa en P02: la semántica pura estudiada no convierte esa extensión en una dificultad exclusivamente de implementación. El juicio actual se limita a las capacidades exploratorias descritas; no justifica extenderlas sin conocimiento adicional ni prolongar esta investigación sin una carencia concreta.

Permanece una frontera coordinada con el resto de la etapa 04: explorar resultados de modelos inciertos o discrepantes requiere patrimonio específico sobre sus supuestos, dependencias y límites. C006 no declara ese frente cubierto en nombre de otra rama. Del mismo modo, editar un objeto compartido no resuelve negociación ni consentimiento; el conocimiento de colaboración debe conservar su propia evidencia.

La recomendación de esta rama es **llevar este frente a consolidación de patrimonio en la etapa 05**, junto con la evaluación de los demás frentes. No es autorización de arquitectura, creación de skills, implementación, piloto ni cierre final. Los parciales y sus cursores siguen siendo verdaderos; el juicio de suficiencia no los rebautiza como completos.

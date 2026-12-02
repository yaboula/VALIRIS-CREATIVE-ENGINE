# S030 — live-programming-holes: trabajar con decisiones incompletas sin borrar el cálculo que depende de ellas

Fecha: 2026-12-02. Etapa 04. Candidata **D059**, nueva respecto del registro histórico de 790 rutas. **Lectura completa de la unidad textual delimitada y de su fundamento local seleccionado; contraste primario parcial y declarado. Una formulación propia, S030-K01.** No instalación, ejecución de los ejemplos, adopción del código ni evaluación de eficacia.

## 1. Identidad, perímetro, procedencia y licencia

Repositorio [rand/cc-polymath](https://github.com/rand/cc-polymath), commit `baa2df114416570f5e0e2961143d20e3716a2fc8`, fechado 2026-02-28; tree `f04fb61713bae8f66b53d98b9be8e146031e70b9`. Se verificó el árbol recursivo no truncado, de 3129 entradas. El README identifica una colección de guías atómicas y un sistema de descubrimiento progresivo; esta unidad usa un archivo Markdown con frontmatter, no una carpeta llamada `SKILL.md`.

| Archivo en el commit | Blob | Cobertura y papel |
|---|---|---|
| [skills/plt/live-programming-holes.md](https://github.com/rand/cc-polymath/blob/baa2df114416570f5e0e2961143d20e3716a2fc8/skills/plt/live-programming-holes.md) | `a86ea78d3ae80c5ad6d4516416f64bddefeb55e3` | 17326 bytes; leído completo, incluidos pseudocódigo, patrones, afirmaciones, antipatrones y cinco enlaces a unidades relacionadas. |
| `skills/plt/typed-holes-foundations.md` | `5f43b5b386c0f5fdcda39c7f4d8d59ec38962707` | 14331 bytes; leído completo para resolver qué entiende la colección por hueco, contexto y resultado indeterminado. |
| `skills/plt/INDEX.md` | `4fd549ca468066060e63badfe9a39483c402c03b` | Leído completo; sitúa las trece guías PLT. No convierte esas trece guías en trece estudios. |
| `README.md` raíz | `a7967f547601bc798f882e850fc77ac930203674` | Leído completo; organización, distribución y afirmaciones generales del repositorio. |
| `LICENSE` raíz | `4105118154c16bec900153ddbc5e5e74a4ed271b` | Leída completa; MIT, copyright 2025 rand. |

La entrada declara actualización 2025-10-25 y formato atómico 1.0; la identidad se fija al commit y al blob, no a esa fecha editorial. El árbol no contiene una carpeta de recursos específica de esta unidad. Los scripts y referencias de otras partes de la colección no se atribuyen a este archivo.

`hazelnut-calculus.md` y `typed-holes-interaction.md` se recuperaron durante la delimitación, pero no se leyeron; `structure-editors.md` y `operational-semantics.md` sólo se identificaron en los enlaces. Son unidades relacionadas, no dependencias de ejecución ni inclusiones obligatorias de la entrada. La cuestión material —qué conserva el cálculo incompleto— se resolvió con `typed-holes-foundations` y las fuentes primarias. No se afirma cobertura de toda la categoría PLT.

La colección es una fuente secundaria que atribuye conceptos a Hazel, Hazelnut, Grove y trabajos de tipado incremental. No se ha verificado una genealogía textual con otros repositorios ni una autoría compartida con los investigadores. La licencia MIT del repositorio no se extiende a los artículos, imágenes o sistemas citados.

## 2. Qué contiene realmente la unidad

La entrada describe un entorno que intercala edición, comprobación de tipos, evaluación y presentación. Propone representar huecos con nombre, tipo esperado y contexto; conservar feedback aunque una parte esté incompleta; inspeccionar resultados; y usar ejemplos concretos durante la construcción de una función. Acompaña estas ideas con clases y métodos esquemáticos en Python.

Su mecanismo potencialmente generador consiste en dejar que una persona examine consecuencias parciales mientras todavía decide una regla. Eso modifica qué se puede hacer con un producto: una herramienta podría seguir ayudando a desarrollar una propuesta incompleta, sin exigir que se inventen datos provisionales para satisfacer un formulario o que se termine todo antes de observar algo.

Sin embargo, la descripción mezcla ese principio con detalles de realización y afirmaciones que no se sostienen en el código mostrado. Hay métodos vacíos, tipos y funciones no definidos, capturas genéricas de excepciones y pseudocódigo de evaluación. No constituye una implementación íntegra de Hazel ni una demostración de las propiedades de los artículos. La afirmación general de pruebas o preparación para producción en el README tampoco valida esta unidad.

## 3. Contraste primario que cambia la extracción

### A. Hazelnut Live: conservar una expresión pendiente es distinto de propagar una etiqueta

[Omar, Voysey, Chugh y Hammer, *Live Functional Programming with Typed Holes*](https://arxiv.org/html/1805.00155v4), versión extendida arXiv `1805.00155v4`, 2018-11-20; publicación PACMPL 3, POPL 2019, DOI [10.1145/3290327](https://doi.org/10.1145/3290327). Se leyeron abstract, introducción, §2 completa, §§3.3–3.5, §4, §5 y conclusión; se inspeccionaron las imágenes originales del ejemplo de notas y dos imágenes del ejemplo de quicksort. No se auditaron §3.1–3.2, bibliografía completa, apéndices formales, mecanización Agda ni código del sistema. El acceso arXiv declara licencia perpetua no exclusiva, que no se convierte aquí en permiso general de redistribución.

La diferencia decisiva está en el resultado que se conserva. El pseudocódigo de la skill evalúa los dos sumandos, pero si uno es indeterminado devuelve ese hueco sin la suma. En un condicional con condición indeterminada, devuelve la condición sin conservar el condicional y sus ramas. Una suma de dos huecos también pierde uno de ellos. El nombre del hueco y un diccionario de contexto no reparan por sí solos esa pérdida.

En la fuente primaria, los términos que no pueden reducirse permanecen como expresiones indeterminadas. El ejemplo de las notas conserva tres sumas parcialmente calculadas y tres instancias del mismo hueco. Cada instancia tiene un entorno con los valores correspondientes a una persona distinta. El usuario puede inspeccionar esos entornos y reconocer un error de escala en lo ya calculado antes de terminar la fórmula. El resultado incompleto contiene información que desaparecería si sólo se mostrara una etiqueta de bloqueo.

El detalle de las instancias es sustancial: una sola decisión de programación puede aplicarse muchas veces. El tipo y las variables disponibles en su ubicación son información estática; los valores que esas variables tuvieron en cada uso son información dinámica. Confundir ambos contextos impediría interpretar por qué una misma decisión pendiente tiene consecuencias diferentes en varias partes del resultado. `typed-holes-foundations` aclara el contexto estático, pero tampoco implementa por sí sola el registro dinámico completo.

El artículo define además el rellenado y la reanudación a partir de las sustituciones conservadas. No promete que cualquier edición pueda reanudarse ni que cualquier programa de propósito general pueda seguir ejecutándose sin consecuencias. La propiedad de conmutación expuesta en §4 depende de que el orden de evaluación no importe, como en el cálculo funcional puro estudiado. §5 deja pendientes extensiones a efectos no conmutativos y señala el problema de continuar hasta efectos externos. La formulación conservada se refiere al trabajo con una representación calculable; no autoriza a enviar, reservar o actuar en el mundo a partir de decisiones incompletas.

La fuente tampoco presenta un ensayo de usabilidad. Declara una prueba de concepto, tareas ilustrativas y propiedades formales del cálculo. Las capturas de §2 se posprocesaron para introducir comodidades sintácticas de Elm; los autores explican esa intervención. Aquí se observaron imágenes publicadas, no se reprodujeron las interacciones.

### B. Tipado incremental: una edición pequeña puede afectar a muchos lugares

[Porter y colaboradores, *Incremental Bidirectional Typing via Order Maintenance*](https://arxiv.org/abs/2504.08946), arXiv `2504.08946v1`, 2025-04-11. Se leyeron las primeras tres páginas del PDF y los metadatos de la ficha; resto del artículo y artefacto sin estudiar. La página oficial de Hazel relaciona el trabajo con OOPSLA 2025.

La skill generaliza un coste proporcional al tamaño de la edición. El artículo plantea coste proporcional a los lugares potencialmente afectados y reconoce que ese coste puede ser elevado incluso para algunas modificaciones pequeñas. Su mecanismo permite intercalar edición y propagación; la corrección se establece cuando la propagación se estabiliza. El resultado de rendimiento de su prueba sintética no se convierte en garantía de latencia de un producto futuro. Este contraste corrige una promesa de realización; **no añade otra K**.

### C. Grove: convergencia no significa ausencia de conflicto

[Adams y colaboradores, *Grove: A Bidirectionally Typed Collaborative Structure Editor Calculus*](https://hazel.org/papers/grove-popl25.pdf), PACMPL 9, POPL 2025, artículo 73, DOI [10.1145/3704909](https://doi.org/10.1145/3704909). Se leyeron las primeras cinco páginas de 29 mediante extracción PDF. La descarga directa devolvió 403; la recuperación por Firecrawl permitió leer ese perímetro. No se estudiaron las demás páginas, artefactos, pruebas ni imágenes.

La skill presenta transformación operacional, rutas de árbol y colaboración sin conflictos. El artículo elimina las transformaciones operacionales de su mecanismo: deriva parches de acciones registradas y usa ediciones conmutativas sobre un grafo. Representa de forma explícita conflictos locales, de reubicación y de ciclos al descomponer ese grafo. Que los participantes converjan al mismo estado puede significar que convergen a un conflicto que todavía exige resolución. Este contraste se conserva para impedir una falsa transferencia; **no convierte S030 en un estudio de colaboración humana ni añade una K colaborativa**.

## 4. S030-K01 — Mantener un resultado parcialmente calculable junto con lo que todavía necesita una decisión

**Formulación propia corregida por la fuente primaria.** Cuando una actividad depende de reglas, valores o elecciones aún no definidos, puede concebirse una herramienta que conserve las partes resueltas y la estructura pendiente, en lugar de exigir una falsa completitud o bloquear todo el trabajo. Cada decisión ausente necesita un lugar y un contexto reconocibles; si participa en varios casos, las consecuencias de esos casos deben seguir distinguiéndose.

**Mecanismo generador.** Separar al menos cuatro situaciones: dato conocido; decisión no especificada; expresión que depende de esa decisión; e inconsistencia localizada. Un hueco puede tener condiciones sobre lo que admitiría, sin que eso determine su contenido. El producto puede mostrar qué se ha podido obtener y qué operación sigue pendiente. Completar la decisión debe conservar su relación con cada uso, no reemplazar indiscriminadamente todas las ausencias por un mismo valor.

El mecanismo no consiste sólo en tolerar formularios a medio rellenar. Una ficha incompleta puede guardarse sin que sus relaciones tengan significado calculable. Aquí la propuesta sigue participando en operaciones que conservan las dependencias aún irresueltas. Tampoco consiste en representar incertidumbre estadística: no haber elegido una regla no implica disponer de una distribución sobre sus resultados.

### Ejemplo hipotético desarrollado: un cuaderno para componer recorridos de escucha

Una autora prepara recorridos que combinan piezas sonoras y transiciones entre lugares. Ya ha decidido qué fragmentos forman cada recorrido, pero todavía trabaja en la regla que determinará la duración de cada transición. Una solución inicial obliga a poner un número en cada casilla o muestra únicamente «recorrido incompleto». En el primer caso, los ceros o duraciones inventadas contaminan la comparación; en el segundo, desaparece información que la autora sí puede examinar.

Otra posibilidad es trabajar con una propuesta que conserve lo decidido y lo pendiente. Un recorrido puede contener doce minutos de escucha más una transición por definir; otro, veinte minutos de escucha más otra instancia de esa misma regla. La autora puede comprobar selección y duración de los fragmentos ya elegidos, descubrir que ha incluido una pieza demasiado larga o inspeccionar qué contexto acompañaría a la transición en cada caso. Todavía no dispone de una duración total ni de una comparación concluyente entre recorridos.

Si la regla pendiente va a depender de una distancia registrada y de un modo de desplazamiento declarado, esos datos pertenecen al contexto de cada uso. Decidir posteriormente una regla común no significa asignar el mismo número a las dos transiciones. La relación puede producir resultados diferentes porque los contextos son diferentes. Y si falta también una distancia, la decisión sobre la regla no completa mágicamente aquel dato.

La autora podría decidir que una transición concreta exige una duración fijada artísticamente y que las demás siguen una regla. Esa excepción es una decisión adicional que debe conservar su alcance. C001 aporta el conocimiento sobre regla y excepción; S030 añade que la propuesta puede seguir siendo significativa mientras parte de esa regla aún no existe. No se genera el sonido ausente, no se supone que una pausa desconocida dure cero y no se presenta una versión parcial como montaje acabado.

La capacidad concebida es **desarrollar y examinar una propuesta calculable antes de haber resuelto todas sus elecciones**. La fuente de posibilidad es computacional: coexistencia de cálculo ya realizado, dependencias pendientes e inspección de contextos. La interfaz concreta, los formatos y los algoritmos quedan sin diseñar.

### Contraejemplos y condiciones

Si una aplicación sólo necesita guardar una nota sin relaciones posteriores, introducir huecos tipados y resultados residuales añade administración innecesaria. Si la duración desconocida corresponde a variación real de un trayecto ya definido, podría necesitarse un modelo de incertidumbre; el hueco de autoría no sustituye esa investigación. Si una condición pendiente decide entre dos ramas, presentar una rama como elegida falsea lo que se sabe. Y si una operación desencadena un envío o compromiso externo, conservar una expresión incompleta no hace reversible el efecto.

También puede haber demasiados resultados pendientes para que su presentación ayude. El artículo reconoce problemas de escala del resultado y del inspector. Mostrar sólo una marca borra contexto; mostrar todas las dependencias sin selección puede impedir trabajar. La granularidad pertinente debe mantener lo necesario para la decisión, sin prometer que todo detalle tendrá siempre una representación útil.

### Delta respecto del patrimonio

| Patrimonio anterior | Qué conserva | Diferencia de S030-K01 |
|---|---|---|
| C001-K01 | Operación persistente con alcance y decisiones locales. | La operación o una parte de su definición puede estar todavía ausente; se conserva un resultado residual con contexto, no sólo una operación ya definible que sigue viva. |
| C001-K02/K03 | Relaciones mantenidas, excepciones, fijaciones y variaciones. | Una variable disponible para explorar tiene un papel definido; un hueco puede indicar que aún falta decidir la propia regla que relacionaría variables. |
| C002-K02 | Explorar argumentos mediante supuestos y consecuencias. | No obliga a fijar provisionalmente todos los supuestos para obtener consecuencias parciales y delimitar cuáles no pueden obtenerse. |
| S027-K02 | Conservar decisiones que permitan reconstruir una realización. | Aquí parte de las decisiones todavía no existe; no hay una receta completa que permita reconstruir el resultado final. |
| S018/S020 | Causalidad, continuidad y granularidad pertinente. | Proporcionan condiciones de comprensión; no formulan por sí solas esta capacidad de seguir calculando alrededor de decisiones incompletas. |

**Destino.** Creative P02/P05, con consecuencias para P03 y P06: nueva capacidad, estructura del trabajo y representación de completitud. Realization tendría que resolver identidad de huecos e instancias, conservación de dependencias y contextos, reglas de evaluación y alcance de reanudación, además de distinguir cálculo pendiente, aproximado y terminado. No se elige una arquitectura ni se adoptan las estructuras del artículo como contrato de VALIRIS.

**Fuerza de la evidencia.** La skill orienta el descubrimiento; la fuente primaria corrige el mecanismo. El cuaderno de recorridos es elaboración conceptual propia, no un caso evaluado. No se demuestra mejora de creatividad, comprensión, velocidad o calidad del resultado.

## 5. Conocimiento sin recuento adicional, estado y suficiencia del estudio

El feedback continuo, las pruebas con ejemplos, la inspección de tipos y la continuidad de tarea convergen con el patrimonio previo. La optimización incremental y el sistema de colaboración aportan preguntas para Realization y correcciones de fiabilidad; no se cuentan como invenciones de producto nuevas. No se conserva la consigna de que toda interfaz deba actualizarse de manera instantánea ni la supuesta equivalencia entre ausencia de errores sintácticos y corrección de intención.

D059 puede registrarse como **unidad textual estudiada por completo, con un fundamento local leído y contraste primario selectivo**. Los dos textos vecinos recuperados pero no leídos siguen fuera del estudio, igual que los otros enlaces PLT, los artefactos y los sistemas en ejecución. No hay un recurso local requerido sin resolver para comprender el mecanismo delimitado.

La pregunta sustancial de este estudio queda atendida para el trabajo exploratorio delimitado: existe patrimonio para concebir una propuesta significativa con decisiones incompletas sin inventarlas ni borrar sus dependencias. Lenguajes más ricos y rendimiento exigirían conocimiento de realización situado. Si se pretendiera actuar en el mundo mientras faltan reglas, habría que revisar también el alcance conceptual y la promesa funcional en P02; el cálculo puro estudiado no justifica esa extensión. Esa frontera no bloquea la consolidación de la capacidad exploratoria descrita. El juicio global del frente computacional se desarrolla en [C006](../complementary/C006-computational-possibilities.md); no constituye cierre de P08 ni adelanta las etapas 05–06.

Trazabilidad, consultas reales, descargas, límites y cursores: [registro de evidencia de esta rama](../evidence/stage04-S030-C006-read-register.json).

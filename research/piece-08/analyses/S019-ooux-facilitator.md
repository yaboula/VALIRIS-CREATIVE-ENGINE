# S019 — OOUX Facilitator: objetos, relaciones y decisiones de concepción

Fecha: 2026-12-02. Estado: **estudio documental completo de la implementación independiente delimitada**, incluida comprobación estática de su paquete de distribución. No se ejecutó el facilitador, no se instaló el paquete ni se crearon prototipos. No se ha evaluado con usuarios ni demostrado ventaja creativa.

## 1. Identidad, linaje y cobertura

Unidad nueva respecto del inventario histórico: repositorio canónico `s1dd4rth/ooux`, `SKILL.md`. La búsqueda devolvió `s1dd4rth/ooux-skill`; la API respondió con redirección y se verificó el nombre canónico. No son dos candidatos independientes.

Snapshot: commit `317b318df270397cb00bdd506cc130d2029e067f`, fecha del commit 2026-06-20; árbol `bcd05db31a60fd8521560001a5597d66a52db5d3`, recuperado sin truncamiento. [SKILL fijado](https://github.com/s1dd4rth/ooux/blob/317b318df270397cb00bdd506cc130d2029e067f/SKILL.md).

La implementación atribuye OOUX y ORCA a Sophia V. Prater y se declara expresamente independiente, no un producto oficial. El [LICENSE](https://github.com/s1dd4rth/ooux/blob/317b318df270397cb00bdd506cc130d2029e067f/LICENSE) identifica MIT y copyright 2026 de Siddarth Kengadaran. Esta licencia del repositorio no implica permiso sobre cualquier material externo de OOUX ni certifica exactitud de la adaptación.

| Archivo | Blob | Cobertura |
| --- | --- | --- |
| `SKILL.md` | `9525b398854081387105b508fd7e469ca1e1d289` | Íntegro: activación, facilitación, modos, 15 pasos, casos especiales, referencias y atribución. |
| `references/object-discovery.md` | `0049abb1304d8498dd4fc07992d09a2114b00e51` | Íntegro: extracción de nombres, tests, inconsistencias, objeto/atributo/metadata y sinónimos. |
| `references/artifact-templates.md` | `0026e60a000df0b13aec02d6ecfcc2f805764f15` | Íntegro: matrices de relación y acción, mapa, guía y priorización. |
| `README.md` | `6675c64f6ee6c05150edbd48b94229106cea0abb` | Íntegro: propósito, alcance, distribución y atribución. Comandos de instalación leídos como datos y no ejecutados. |
| `LICENSE` | `efdaa32dc3b7d376b1694f12b9550d247f0e84a3` | Íntegro: MIT con aviso y condiciones. |
| `ooux.skill` | `6bf9d94d308e084b7fee0f75923c336bba3990a3` | Archivo recuperado como base64; contenedor ZIP inspeccionado estáticamente, sin instalación ni ejecución. Contiene los tres textos de la unidad. |

El paquete de 11.305 bytes contiene `SKILL.md` y las dos referencias. La comparación de contenido demuestra que las referencias coinciden, y que el principal del paquete solo carece de la línea `license: MIT` del frontmatter actual. No contiene README ni LICENSE. No hay un mecanismo alternativo oculto en la distribución, y no se cuentan las copias como tres fuentes adicionales. La comprobación usó código propio para leer y comparar bytes; no ejecutó código del repositorio.

**Contraste de fuente primaria:** se consultó la página oficial [X-ray UX: The ORCA Handbook](https://ooux.com/offerings/xrayux), que presenta un proceso de 16 pasos y cuatro rondas; la adaptación estudiada presenta 15. Esto impide describirla como reproducción íntegra de la versión oficial actual. No se ha adquirido o leído el libro ni el curso, y no se infiere qué omisión concreta explica toda la diferencia. La web y sus afirmaciones comerciales no son una evaluación independiente de eficacia. La portada `ooux.com` se inspeccionó selectivamente para atribución y enlaces, no como una biblioteca íntegramente leída.

Cinco archivos textuales leídos íntegramente y un contenedor contrastado. No hay scripts, imágenes de ejemplo ni evaluaciones locales adicionales en el árbol de esta unidad. Los dibujos de los templates son representaciones textuales y se leyeron; no constituyen interfaces probadas.

## 2. Funcionamiento efectivo

La skill actúa como facilitador conversacional: extrae candidatos a entidades, distingue relaciones, cruza acciones con roles y enumera atributos. Construye artefactos sucesivos, pregunta por ambigüedades y prioriza alcance. Los modos reducen o amplían las rondas; los tiempos orientativos no vienen acompañados de mediciones. La variante extensa incorpora requisitos, representaciones y preguntas de validación. También permite saltar pasos y volver a huecos.

Sus datos de entrada pueden ser investigación, requisitos, pantallas, esquemas o conversación. Sus salidas reales son un modelo y decisiones propuestas por el agente y la persona, no hechos empíricos obtenidos automáticamente. La nomenclatura, cardinalidad, ciclo de vida y permisos son puntos de decisión. Las pruebas sugeridas al final son futuras. La oferta de generar HTML o un prototipo amplía la tarea hacia realización; no es necesaria para extraer el conocimiento conceptual.

Esta reconstrucción procede de `Session Flow`, `Handling Special Situations` y las dos referencias del snapshot. La selección de la unidad responde a su potencial en arquitectura y concepción relacional, no a que su descripción contenga “UX”.

## 3. Evaluación crítica

### Una ontología de trabajo puede descubrir mecanismos, pero también congelarlos

P03 ya contempla objetos, actividades, situaciones, momentos y relaciones como posibles organizadores. El aporte especializado es examinar una identidad que persiste entre apariciones y las relaciones que habilita. Una pantalla deja de ser la unidad implícita de razonamiento. Esto puede revelar que una relación posee información, historia o acciones propias y merece considerarse una entidad significativa.

El riesgo opuesto es tomar cada nombre del PRD como una cosa real del mundo. Los requisitos pueden reflejar una solución heredada, categorías del equipo o restricciones circunstanciales. Los nombres extraídos son candidatos, no ontología validada. Una tabla de base de datos o un endpoint aportan evidencia sobre implementación, no prueba de cómo una persona concibe la actividad. La afirmación de la referencia de que las entidades reguladas siempre son objetos es demasiado general y no se conserva.

### Las relaciones no son solo enlaces de navegación

La cardinalidad, dependencia y orden revelan consecuencias diferentes. Que una evidencia se relacione con varias interpretaciones no significa que se copie ni que deba abrirse una página por cada relación. Que exista una relación de dominio no obliga a exponerla siempre como enlace. El template que asocia many-to-many con objeto de asociación puede señalar una pregunta útil, pero no resuelve el modelo conceptual ni exige una tabla técnica.

En sentido inverso, una relación con grado de confianza, autor, fecha o autorización puede contener el verdadero mecanismo del producto. Reducirla a una línea entre tarjetas borraría esa posibilidad. Esta es una oportunidad de invención funcional situada, no una prueba de que el método produzca ideas nuevas.

### El test de objeto contiene criterios circulares

Preguntar si algo tiene página de detalle, se busca o se guarda puede ayudar a auditar un producto existente. En concepción, usar esas respuestas como condición de existencia resulta circular: aún no se ha decidido qué representaciones y acciones convienen. Un episodio efímero, un vínculo o una medición pueden ser significativos aunque no tengan página propia. Una entidad puramente técnica puede tener tabla sin merecer presencia conceptual.

La distinción objeto/atributo/metadata también depende del trabajo. Fecha de creación y procedencia pueden ser centrales en investigación histórica, y un identificador puede ser indispensable en trazabilidad. No deben rebajarse porque la referencia los llame metadata. Por otra parte, hacer de cada propiedad una entidad navegable puede fabricar complejidad.

### Priorizar entidades cambia valor, no solo tamaño del menú

La guía admite conservar, combinar, rebajar o eliminar objetos. Esa es una decisión material: puede eliminar historia, responsabilidad, reutilización o capacidad de actuar. El mandato de empezar por tres o cuatro objetos, elegir una sola acción principal o mostrar tres atributos es una pauta de taller, no una propiedad de todos los productos. Los casos con comparación, acción colectiva o autoría distribuida pueden necesitar varias operaciones relevantes.

También debe limitarse la advertencia de que al eliminar un objeto desaparece todo lo anidado. En una relación compartida, retirar una pertenencia no equivale a borrar la entidad. La propia matriz admite many-to-many. Conservar esa distinción exige examinar identidad y propiedad, no aplicar cascadas de forma automática.

### Consistencia semántica y lenguaje situado

Detectar el mismo nombre usado para cosas distintas o cosas iguales tratadas como diferentes puede mejorar el modelo. Sin embargo, imponer una única palabra en toda interfaz, código y conversación puede borrar diferencias legítimas de profesión, idioma o perspectiva. La estabilidad necesaria suele ser la correspondencia de significados y referentes, no la identidad literal de todas las etiquetas. Tampoco todos los términos heredados son errores: pueden conservar una distinción material que el agente todavía no entiende.

### Campo de aplicación y evidencia

La fuente resulta especialmente pertinente para productos con entidades persistentes, relaciones compartidas y diferencias de rol. No basta para interacción corporal, instrumentos creativos en tiempo real, experiencias ambientales o actividades cuyo valor no se organiza principalmente por objetos. El recorrido “objeto → lista/tarjeta/detalle” puede derivar en un CRUD genérico y limitar justamente la representación que P06 deja abierta.

No hay resultados de uso, comparación causal ni validación de modelos mentales en el repositorio. Sus matrices son ejemplos ilustrativos. Las promesas de claridad, rapidez o preparación para producción son declaraciones de propósito, no resultados del estudio. Frente a S003/S004, el delta está en la identidad y estructura relacional; preguntar objetivos, priorizar y colaborar críticamente ya tiene cobertura patrimonial.

## 4. Conocimiento candidato

### S019-K01 — Estabilizar identidad sin confundirla con el nombre o la vista

**Problema y mecanismo.** Cuando una misma realidad aparece en varios contextos, definir qué la mantiene siendo la misma, qué cambia y qué evidencia permite reconocerla. Usar conflictos de nombres o apariencias para abrir preguntas del dominio, no resolverlos automáticamente mediante renombrado.

**Ejemplo original.** En una app de historia de objetos, una fotografía digital, el objeto fotografiado y una interpretación de su procedencia pueden compartir un título familiar. Aclarar sus identidades permite que la fotografía participe en varias interpretaciones sin duplicar el objeto y que rectificar una fecha no reescriba el archivo original. La incertidumbre de identificación puede mantenerse explícita.

**Contraejemplo y límite.** Fusionar “visita”, “sesión de trabajo” y “observación” porque los participantes usan esas palabras de forma informal; o crear tres entidades solo porque aparecen tres términos. La definición propuesta necesita contraste con necesidades y evidencia del dominio.

**Destino y delta.** Creative P02/P03/P06: entidades y continuidad conceptual. Realization: identificadores, migración y correspondencia entre vistas cuando se materialicen. Especializa la continuidad de P03/P06 y la coherencia léxica de S001-K05; no prescribe un lenguaje único ni un esquema de datos. Fuentes: `Object Discovery`, `Object Requirements`, `Identifying Broken Objects`, `Handling Synonyms`.

### S019-K02 — Investigar la relación como posible portadora de valor

**Problema y mecanismo.** Examinar cardinalidad, dependencia, dirección, orden y condiciones de una relación, y preguntar si la propia relación contiene información o acciones esenciales. La relación puede ser el mecanismo significativo aunque los objetos conectados sean convencionales.

**Ejemplo original.** Dos talleres comparten una herramienta mediante cesiones. “Taller tiene herramienta” no expresa plazo, estado de entrega, responsabilidad ni devolución. Tratar la cesión como vínculo con vida propia podría permitir continuidad entre préstamo, inspección y retorno, conservando la identidad de la herramienta. La idea debe compararse con una solución más simple si esos matices no aportan valor.

**Contraejemplo y límite.** Convertir toda asociación en una entidad editable y una pantalla, o asumir que la cardinalidad técnica determina navegación. En un catálogo personal simple puede bastar una relación directa. Ninguna matriz demuestra que la cesión sea necesaria para el usuario.

**Destino y delta.** Creative P02/P03/P05: concepción de mecanismos y accesos condicionados por relaciones. Realization: modelo y consistencia si la decisión se confirma. Añade un punto de palanca concreto a R04 y a P02, sin sustituir sus contratos ni afirmar nueva técnica validada. Fuentes: `Relationship Discovery`, `Relationship Requirements`, template `Nested Object Matrix`, especialmente relaciones forzadas y objetos mediadores.

### S019-K03 — Situar una acción en objeto, participante y momento de su ciclo de vida

**Problema y mecanismo.** Evaluar qué puede hacer alguien sobre una realidad concreta y bajo qué estado o condición. Los verbos generales de una interfaz no bastan para entender agencia, alcance y responsabilidad. Roles y estados son dimensiones a consultar cuando cambian consecuencias, no un producto cartesiano que haya que documentar siempre.

**Ejemplo original.** En una revisión compartida de relatos, el autor puede proponer una modificación, el responsable de una interpretación puede aceptarla y un lector puede señalar una duda. “Editar” no debería significar lo mismo en borrador, propuesta pendiente y versión publicada. La concepción puede mantener accesible la duda sin conceder al lector capacidad de reescribir la evidencia.

**Contraejemplo y límite.** Añadir administradores, aprobaciones y estados de publicación a una libreta personal solo para llenar una matriz. Tampoco basta una matriz estática de permisos cuando una acción afecta a varias personas o tiene consecuencias externas.

**Destino y delta.** Creative P02/P03/P05: control situado y reglas relevantes. Realization: permisos y transiciones comprobables. Especializa S003-K01/K02 y complementa las distinciones de transferencia y colaboración de S016. Fuentes: `CTA Discovery`, `CTA Requirements`, `Object Requirements`, templates `CTA Matrix` y `Object Guide`. No introduce una política universal de roles.

### S019-K04 — Tratar la promoción o reducción de una entidad como decisión funcional

**Problema y mecanismo.** Ante la duda objeto/propiedad, preguntar qué independencia, historia, relaciones o acciones se ganan o pierden con cada opción. Decidir desde la lógica de valor; la existencia de una página, una tabla o una cuota de objetos no resuelve la cuestión.

**Ejemplo original.** En una aplicación de restauración, “estado: revisado” puede bastar para una colección doméstica. Si varias personas necesitan consultar quién revisó, con qué hallazgos, en qué fecha y qué quedó sin inspeccionar, una revisión con identidad propia puede aportar una relación temporal y responsable que el atributo no conserva. Esa elección cambia la función, no solo la organización del menú.

**Contraejemplo y límite.** Modelar cada ajuste de color de una herramienta de dibujo como entidad con historial y página cuando solo representa una preferencia momentánea; o reducir una autorización compartida a una etiqueta y perder quién la concedió. No se obliga a sofisticar el modelo ni a preservar toda historia posible.

**Destino y delta.** Creative P02/P03: frontera conceptual y consecuencia de simplificar. Realization: solo después, persistencia y operaciones. P03 ya permite distintos organizadores; esta K formula un contraste más específico que la priorización general de S004. Fuentes: `Object Litmus Test`, `Object vs. Attribute vs. Metadata`, `Object Prioritization`; la corrección del criterio circular es inferencia propia.

### S019-K05 — Diseñar distintas proyecciones de una entidad conservando su significado

**Problema y mecanismo.** Elegir qué parte de una entidad y sus relaciones necesita percibirse en cada situación, manteniendo referentes y límites comprensibles. La jerarquía se deriva de la pregunta local, no de una plantilla universal de tarjeta y detalle. Una vista parcial debe reconocerse como parcial cuando ello afecte interpretación.

**Ejemplo original.** Una grabación aparece en búsqueda con lugar y duración, en una comparación con intervalo escuchado y condiciones de captura, y en una consulta de archivo con procedencia y permisos. Todas deben permitir reconocer la misma grabación sin mostrar idénticos campos. Si un dato no es visible por permiso, su ausencia no debería sugerir que no existe cuando esa diferencia sea relevante y pueda explicarse legítimamente.

**Contraejemplo y límite.** Dar a cada aparición una identidad visual o etiqueta incompatible, o forzar lista/tarjeta/detalle cuando un espacio de comparación simultánea expresa mejor el trabajo. No se presupone que cualquier atributo sea público ni que toda ocultación deba revelar información protegida.

**Destino y delta.** Creative P03/P06: perspectivas y representación contextual. Realization: consistencia y adaptación concreta. Se solapa con P06, S010-K05/K08 y S018-K02/K03; conservar como especialización centrada en identidad, no contar como una capacidad independiente de esos principios. Fuentes: `Attribute Discovery`, `Attribute Prioritization`, `Sketch`, template `Object Map` y comprobación de objeto consistente.

## 5. Conclusión

Se conservan cinco formulaciones candidatas, con sus solapamientos declarados. La unidad añade contenido material a una zona hasta ahora menos especializada: qué cosas y relaciones constituyen el producto y qué consecuencias trae tratarlas de una forma u otra. Ese conocimiento puede apoyar invención funcional y arquitectura sin convertir OOUX en metodología obligatoria.

No se transfieren sus tiempos, cuotas, ronda conversacional fija, test circular de página propia, equivalencia con tablas, cascada automática de eliminación, única CTA, plantilla de tres vistas ni promesas de facilidad natural. El esquema OOUX de la fuente es una implementación independiente y su descripción de 15 pasos no equivale al proceso oficial actual de 16.

La continuidad requiere cruzar identidad, relación y ciclo de vida con los contratos existentes, no incorporar la skill como bloque. Los dos nombres del repositorio y el paquete son un linaje de distribución, no hallazgos independientes. Estudio documental cerrado en el alcance señalado; adopción, integración, eficacia y validación de los ejemplos propios permanecen no realizadas.

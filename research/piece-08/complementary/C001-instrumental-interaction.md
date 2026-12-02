# C001 — Interacción instrumental: operaciones, relaciones y decisiones provisionales como material de trabajo

Fecha de estudio: 2026-12-02. **Expediente de fuentes complementarias; no es una skill ni incrementa el recuento S.** Se estudian dos artículos primarios de 2000 y un borrador de capítulo de 2024, con sus diferencias de versión y evidencia. El propósito es ampliar conocimiento generador para P02–P06. No se propone arquitectura de Creative Engine, ni se implementan o prueban los conceptos elaborados.

## 1. Fuentes, versiones y perímetro leído

| Fuente | Identidad y acceso | Lectura efectiva |
|---|---|---|
| **A. Michel Beaudouin-Lafon, Instrumental Interaction: An Interaction Model for Designing Post-WIMP User Interfaces** | CHI 2000, pp.446–453. DOI [10.1145/332040.332473](https://doi.org/10.1145/332040.332473). [Página del autor](https://perso.lisn.upsaclay.fr/mbl/papers/CHI2000/), [PDF](https://perso.lisn.upsaclay.fr/mbl/papers/CHI2000/paper.pdf). | Texto íntegro del PDF de autor de 9 páginas, incluida bibliografía; figuras 1–3 y tabla 1 inspeccionadas visualmente en pp.4, 5, 7. No se leyeron todos los trabajos de su bibliografía. |
| **B. Michel Beaudouin-Lafon y Wendy E. Mackay, Reification, Polymorphism and Reuse: Three Principles for Designing Visual Interfaces** | AVI 2000, pp.102–109. DOI [10.1145/345513.345267](https://doi.org/10.1145/345513.345267). [Página del autor](https://perso.lisn.upsaclay.fr/mbl/papers/AVI2000/), [PDF](https://perso.lisn.upsaclay.fr/mbl/papers/AVI2000/paper.pdf). | Texto íntegro de 8 páginas, incluida bibliografía; las cuatro figuras, en pp.3, 5, inspeccionadas visualmente. El código de CPN2000 y los artículos de evaluación relacionados no se estudiaron. |
| **C. Michel Beaudouin-Lafon y Wendy E. Mackay, Instrumental Interaction: A Step Beyond Direct Manipulation — borrador** | [PDF alojado por Ex Situ](https://ex-situ.lisn.upsaclay.fr/content/7-workshops/2-ensemble-trans-numerique-design-class/2024_hci_handbook_instrumental_interaction_chapter.pdf), enlazado desde la [página del taller](https://ex-situ.lisn.upsaclay.fr/workshops/ensemble-trans-numerique-design-class). Metadatos de creación del archivo: 2024-10-20. | Texto íntegro de 40 páginas, incluidas las notas editoriales y bibliografía; las 13 figuras inspeccionadas visualmente en pp.2, 6, 7, 11, 23, 24, 25, 27, 28, 29. No se han leído por esa vía los artículos originales de cada sistema que el borrador resume, ni visto sus vídeos. |

Los PDF se recuperaron en solo lectura y se extrajo su texto; las páginas con figuras se renderizaron para inspección. No se instalaron bibliotecas o sistemas de los autores. Identificadores de las copias examinadas, para distinguir versiones sin redistribuirlas:

| Fuente | Bytes | SHA-256 |
|---|---:|---|
| A | 449.581 | `a922c3693f1e43b497b9e1d3554feb0b112b106eb3ea7aba525f053e90810d8c` |
| B | 295.542 | `b45f92ecf823f99a5327d2735f209359188c7cdb3cbb629fc8737362c1719783` |
| C | 3.202.507 | `3460cc1e03222f802452474ce420deedf821f84fa8cf8379efb3cfd1cf7433dc` |

**Versión C y bloqueo resuelto.** La ruta descubierta inicialmente tenía `/1-ensemble-trans-numerique-design-class/` y devolvió 404 al recuperarla; una apertura web también falló. La página actual del taller permitió localizar `/2-ensemble-trans-numerique-design-class/` y leer el archivo. La [bibliografía del autor](https://perso.lisn.upsaclay.fr/mbl/publications.html) registra un capítulo publicado en 2025, de 36 páginas. El archivo de 40 páginas conserva comentarios internos, permisos de figuras pendientes y una conclusión sin desarrollar. Por tanto, **se identifica como borrador de 2024 y no se presenta como el capítulo final de 2025**. No se ha comparado con ese texto final.

Las páginas de los autores correspondientes a A/B incluyen aviso de copyright de ACM. La copia C no concede una licencia general de reutilización y contiene imágenes de terceros con observaciones sobre permisos. El presente expediente conserva referencias, análisis propio y ejemplos originales; no incorpora PDF, figuras o código al repositorio de VALIRIS. La relación intelectual es explícita: C desarrolla y cita A/B. Tres textos no equivalen a tres corroboraciones independientes.

## 2. Qué permite concebir este enfoque

### El hallazgo en las fuentes

**A** distingue el objeto sobre el que se trabaja del instrumento que media la acción. Examina distancia, tiempo y correspondencia entre acción y efecto. Su ejemplo de búsqueda permite mantener la consulta activa, decidir sobre ocurrencias particulares y modificar la sustitución mientras se sigue editando el documento. La figura 3 muestra esa coexistencia; no es una sucesión de confirmaciones modales. Localización: `Reification and Meta-Instruments`, `Properties of Instruments` y el caso de búsqueda de pp.6–7 del PDF.

**B** combina conversión de conceptos en objetos manipulables, operaciones aplicables a varios tipos y reutilización. En CPN2000, una alineación se conserva mediante una guía que puede moverse con sus miembros; la figura 4 también distingue vistas y capas de trabajo. El estudio resulta útil para pensar relaciones que siguen actuando después de una orden. Localización: sección 2, `Creating and Laying Out Objects`, `Applying Attributes`, `Simulating Nets` y `Discussion`.

**C** amplía el espacio de posibilidades con instrumentos vinculados a objetivos o parámetros, y con ejemplos de propiedades e historias tratadas como objetos. La sección 4.2 llama *currying* a fijar parámetros para especializar una operación. Aquí se conserva la idea de fijación parcial, sin adoptar una equivalencia terminológica estricta con toda la teoría de currificación. La sección 3.2.3 reconoce que las propiedades de control no tienen un valor óptimo universal; pp.34–35 delimitan dificultades de gesto, diálogo e infraestructura.

### La elaboración para VALIRIS

La pregunta fértil es qué ocurre si la operación deja de desaparecer al terminar un comando. Puede convertirse en algo que se conserva, compara, ajusta, limita o combina. Eso permite imaginar productos cuyo material de trabajo incluye **las transformaciones y sus relaciones**, además de sus resultados.

Esta posibilidad no requiere que toda acción tenga una herramienta visible. Tampoco basta con dibujar un icono de martillo o un panel sofisticado. Debe cambiar lo que la persona puede hacer: mantener una selección significativa, volver sobre una decisión local, regular una relación entre piezas o preparar una operación que pueda aplicarse de otra manera. Si solo cambia la apariencia del control, no se ha realizado la transferencia.

El foco es especialmente relevante para trabajo abierto. Una persona puede descubrir qué quiere mientras escucha, compara, organiza o compone. Un diseño que exige fijar todos los parámetros antes de percibir un resultado puede cerrar esa exploración demasiado pronto. A la vez, un sistema que mantiene todo vivo y vinculable puede volverse incomprensible. La investigación interesa porque permite formular esa disyuntiva con mecanismos concretos.

## 3. Qué evidencia existe y hasta dónde llega

A presenta un modelo y un prototipo ilustrativo, no una comparación que demuestre que usarlo hace más creativos a agentes. B describe diseño participativo y comprobaciones preliminares con usuarios, pero el artículo no aporta información suficiente para atribuir una mejora general a cada principio aislado. C reúne trabajos de distintas épocas y resume resultados de algunos; **no se adoptan sus cifras de rapidez ni afirmaciones de aprendizaje como hallazgos verificados aquí**. Su bibliografía no se convierte en un corpus leído.

Las figuras confirman qué relaciones y controles se representan en esas publicaciones. No prueban por sí solas su descubribilidad, coste cognitivo, accesibilidad, rendimiento o calidad de uso. La historia de estos sistemas justifica estudiar mecanismos reales, sin convertir sus propósitos declarados en resultados de VALIRIS.

Las tres formulaciones siguientes son **elaboraciones conceptuales propias, aún no comprobadas**. Sus IDs `C001-Kxx` pertenecen al registro complementario; no se suman a las K extraídas de skills. Se relacionan con el patrimonio previo para hacer visible el incremento, no para declarar independencia absoluta.

## 4. Conocimiento candidato complementario

### C001-K01 — Conservar una operación editable y sus decisiones locales para explorar sin rehacer todo el trabajo

**Escenario y dificultad.** Una transformación afecta a varias partes de un material, pero la persona todavía está decidiendo dónde conviene aplicarla y con qué parámetros. En una interfaz de «configurar → aplicar → cerrar», cambiar de criterio puede exigir volver a seleccionar piezas, reconstruir excepciones o deshacer acciones que sí se desean conservar.

**Mecanismo generador.** Dar continuidad a la operación como unidad de trabajo. Separar su definición, el conjunto sobre el que actúa, las decisiones por elemento y el resultado que se quiere conservar. Permitir que una modificación pertinente regenere una propuesta sin borrar qué partes se habían incluido o exceptuado. La posibilidad de revisar debe corresponder al alcance real de esa operación; no se supone que cualquier efecto posterior pueda deshacerse de manera independiente.

El salto creativo es pasar de «el usuario aplica un efecto» a «el usuario desarrolla una transformación y revisa su alcance según el material». Esa transformación puede ser reutilizable, pero conservarla no obliga a convertirla en automatización permanente.

**Elaboración hipotética: preparar una escucha de un archivo oral.** Una persona reúne entrevistas para una exposición. La solución inicial ofrece controles de nivel y recorte para cada fragmento, más un botón de procesado por lote. Para un trabajo estable y repetitivo podría bastar. El problema cambia cuando hay que preservar silencios expresivos y comparar versiones de escucha.

Una alternativa sería conservar una propuesta de preparación con sus ajustes de nivel, los intervalos considerados y las excepciones de cada fragmento. La persona escucha un intervalo, decide que ese silencio debe permanecer y continúa con otro. Si modifica la pauta general, las excepciones siguen siendo decisiones visibles y revisables. Puede comparar el resultado propuesto con la grabación de origen y guardar una variante de la pauta para otra situación de escucha.

La decisión de qué permanece vinculado es parte del concepto: añadir un archivo a la colección no debe procesarlo silenciosamente; un fragmento confirmado no tiene por qué seguir cambiando con la propuesta; alterar el material original puede invalidar una excepción basada en posiciones antiguas. La herramienta tendría que hacer comprensible cada uno de esos casos. No se resuelven aquí con una promesa técnica de «undo total».

**Qué cambia respecto de un buen formulario.** El usuario puede explorar el criterio global y la pertinencia local en una misma actividad, conservar decisiones y volver sobre ellas sin recomenzar la preparación. El valor hipotético reside en esa continuidad de deliberación. No se ha demostrado una mejora de sonido, velocidad o calidad editorial.

**Contraejemplo y límites.** Convertir el envío de invitaciones en una propuesta aparentemente reversible después de que otras personas las hayan recibido sería engañoso. Tampoco conviene mantener una red de transformaciones vivas para renombrar un único archivo. En operaciones con dependencias, retirar una decisión puede cambiar otras: una reversión local requiere explicar qué se conserva y qué debe recalcularse. El estado provisional tiene que distinguirse de una versión publicada o compartida.

**Delta.** S003-K02 trata coste de compromiso y reversibilidad semántica; S016-K02, unidad y lugar de la reversión; S018-K03, portador y ámbito del estado. Aquí se propone **usar una operación persistente, con decisiones locales conservadas, como medio de exploración**, no solo reparar errores o documentar historia. S005 ya permite alternativas comparables, pero no determina este modo de producir y mantener alternativas relacionadas. R04 ayuda a reconstruir la función; no especifica la vida de la operación.

**Destino.** Creative P02/P05: nueva capacidad y dinámica de trabajo; P03 cuando operaciones y materiales necesitan ámbitos reconocibles; P06 para hacer perceptibles alcance, vínculo y estado. Realization tendría que resolver identidad de rangos, dependencias, recalculado, versiones y recuperación. Fundamento: A, caso de búsqueda y reemplazo; B, reificación y reutilización; C, ejemplos de propiedades e historias. La pauta de escucha y sus condiciones son inferencias propias.

### C001-K02 — Hacer manipulable una relación que debe mantenerse, conservando las desviaciones que tienen intención

**Escenario y dificultad.** Varias piezas deben guardar una relación mientras el conjunto sigue cambiando. Repetir una orden puntual cada vez puede perder ajustes ya decididos; imponer una regla rígida puede borrar diferencias valiosas. El problema consiste en conservar tanto una relación compartida como las excepciones con sentido.

**Mecanismo generador.** Dar a la relación una presencia manipulable y una duración explícita. Distinguir pertenencia, regla general y desviación local. Al transformar la relación, especificar qué acompaña el cambio, qué permanece fijo y qué entra en conflicto. La relación se vuelve una posibilidad de acción: puede ajustarse, suspenderse o abandonarse, sin confundir esas operaciones con borrar sus participantes.

**Elaboración hipotética: preparar una sesión colectiva de escucha y lectura.** Una coordinadora organiza varios momentos: presentación, escucha, lectura y conversación. La solución inicial es una lista de horas. Cada vez que aumenta la duración de la escucha hay que corregir manualmente todo lo que viene después.

Una alternativa sería trabajar sobre relaciones temporales de la propuesta. La conversación comienza tras terminar la lectura; un descanso conserva una separación deseada; una persona invitada mantiene una hora de salida que no puede desplazarse. Al alargar una actividad, la coordinadora percibe qué momentos acompañan el cambio y dónde aparecen incompatibilidades. Puede separar un momento de la relación general o crear una variante para discutirla con el grupo.

Una desviación no tiene por qué ser un error: alguien puede necesitar llegar más tarde, o una pausa puede conservar una duración fija. El concepto necesita distinguir el intervalo absoluto de una proporción relativa. «Mantener dos minutos» y «mantener el mismo porcentaje de la sesión» producirían resultados diferentes al cambiar el total. La decisión debe poder examinarse antes de atribuirla al sistema.

Esta propuesta no reprograma compromisos ajenos. El material manipulado es una versión de trabajo cuya modificación puede dar lugar a una propuesta de acuerdo. Si se comparte, hacen falta significado de autoría y consentimiento; este expediente no contiene una teoría completa de negociación ni resuelve conflictos por movimiento geométrico.

**Qué cambia respecto de una representación conectada.** Un diagrama que muestra flechas solo informa de relaciones. Aquí actuar sobre la relación transforma una configuración de trabajo preservando condiciones elegidas. Una regla puede funcionar como instrumento y seguir siendo una hipótesis revisable. No se exige que todas las dependencias se representen como líneas o que el producto adopte un editor de nodos.

**Contraejemplo y límites.** Una relación persistente ocultaría control si, después de ajustar una pieza, cambios posteriores en otra la movieran sin indicación. Una desviación guardada carece de valor si nadie puede saber respecto de qué referencia se mide. Si dos relaciones exigen resultados incompatibles, una resolución automática que no se explica puede destruir la intención. En una agenda ya acordada, tratar compromisos humanos como objetos que siguen a una guía sería una transferencia incorrecta.

**Delta.** S019-K02 permite investigar la relación como entidad con valor y S019-K04 preguntar qué se gana al darle independencia. Esta formulación especializa otra consecuencia: **la relación actúa sobre sus participantes durante la manipulación y conserva ajustes deliberados**. S018-K01/K03 explica causalidad y continuidad; no determina cómo convertir esa continuidad en una capacidad generadora. R02 posibilita transferir la estructura desde otro ámbito, pero no aporta esta familia de operaciones por sí solo.

**Destino.** Creative P02/P05 y, según el caso, P03: composición dinámica y control. P06 debe hacer perceptibles relación, pertenencia, excepción y conflicto; P07 podría aportar expresión cuando el ritmo o la forma sean parte del propósito, sin fijarla aquí. Realization: resolución de restricciones, actualización, concurrencia, representación de conflictos y operaciones alternativas accesibles. Fundamento: B, guías persistentes; C, sección 5.5. La sesión colectiva y la separación entre plan y compromiso son elaboraciones propias.

### C001-K03 — Diseñar qué permanece fijo y qué puede variar conjuntamente para abrir una forma de acción

**Escenario y dificultad.** Una actividad exige explorar varias dimensiones relacionadas. Separarlas en controles sucesivos puede dificultar percibir su combinación; reunirlas en un gesto puede reducir precisión, añadir carga o volver inaccesible el trabajo. La decisión no se resuelve con «más directo», «más natural» o «más grados de libertad».

**Mecanismo generador.** Preguntar qué objetivo, parámetro o relación se mantiene fijo y cuáles quedan disponibles para variar. Concebir alternativas de control según esa elección: actuar repetidamente con la misma operación sobre varios materiales, mantener un material y comparar operaciones, o combinar dimensiones mientras se percibe un efecto continuo. Diseñar también el vínculo entre movimiento y cambio: posición, velocidad, proporción y valor absoluto no son equivalentes.

La fijación parcial puede convertir una operación general en un instrumento situado. No necesita automatizar una tarea entera. Puede ser una manera de conservar el contexto de la exploración, de preparar un repertorio propio o de cambiar el modo de trabajar sin reconstruir el resultado.

**Elaboración hipotética: componer una transición entre dos ambientes sonoros.** Una autora quiere decidir cómo se pasa de un interior tranquilo a una plaza animada. Una solución convencional ofrece un valor de mezcla, una duración y una curva predefinida; puede ser la mejor cuando ya sabe el resultado deseado.

Si busca descubrir la transición escuchándola, podría trabajar con un instrumento que mantenga fijos los dos fragmentos y deje explorar cómo cambia su proporción a lo largo del tiempo. Una modalidad permite recorrer la mezcla mientras suena; otra mantiene una duración elegida y compara trayectorias; otra conserva una trayectoria y cambia los materiales sobre los que se prueba. La elección que se obtiene no es solo un valor final: puede ser una manera de atravesar estados intermedios que luego se conserva y revisa.

El instrumento no debería equiparar mover más lejos con reproducir más rápido sin explicar esa relación. Tampoco un gesto continuo obliga a registrar ruido motor como intención. La persona podría detenerse, editar un punto concreto, usar valores numéricos o realizar la misma exploración por una secuencia operable de pasos. Esas alternativas deben preservar el problema creativo —cómo se atraviesa la transición—, no limitarse a alcanzar los mismos extremos.

**Qué cambia respecto de animar controles.** Un deslizador con un muelle visual puede ser agradable sin abrir ninguna posibilidad expresiva. La propuesta anterior modifica qué aspectos del cambio pueden explorarse y conservarse. La suavidad de la respuesta es una condición de realización, no el mecanismo generador. Tampoco se presupone que una combinación de dos dimensiones sea perceptivamente integral: eso dependería de la actividad y requiere contraste real.

**Contraejemplo y límites.** En una operación que exige un valor exacto, una entrada numérica puede ofrecer mejor control. Una persona puede no poder realizar un gesto bimanual o una trayectoria continua; no debe quedar excluida del contenido de la decisión. Si el cálculo real es lento, una reacción inmediata del control no demuestra que el resultado ya esté calculado. Una previsualización aproximada debe reconocerse como tal y preservar un modo de inspección fiable.

**Delta.** S002-K01 vincula cualidad y comportamiento; S002-K04 distingue dinámica expresiva y temporalidad semántica; S003-K06 protege continuidad de la tarea; P05 ya exige precisión, control y modalidades pertinentes. Esta formulación añade un lugar concreto desde el que generar: **variar las fijaciones y los acoplamientos de una operación para cambiar su espacio de acción**. Se complementa con la exploración de representaciones de C002, pero aquí la unidad de decisión es el control y la relación acción–efecto. R01–R04 no se convierten en un método obligatorio.

**Destino.** Creative P05 principalmente; P02 si aparece una capacidad nueva, P04 para la manera de explorar y P06 para una representación mínima que permita comprenderla. Realization: mapeo de entrada, límites de precisión, captura, latencia, actualización, cancelación y equivalencia operativa de modalidades. Fundamento: A, propiedades de instrumentos; B, combinaciones y sintaxis de interacción; C, secciones 3.2 y 4.2. El caso sonoro y las alternativas de control son hipótesis propias.

## 5. Crítica transversal: condiciones para no convertir el enfoque en otra receta

### Dar entidad a todo puede destruir la legibilidad

Un producto con herramientas para configurar herramientas, relaciones entre parámetros y variantes de cada operación puede exigir más administración que la actividad original. Conservar una operación necesita una razón: uso repetido, exploración, revisión o coordinación. Un comando breve que resuelve una necesidad puntual no es inferior por desaparecer.

### Compartir un verbo no basta para compartir una operación

La aplicación de una misma acción a tipos distintos requiere consistencia semántica. «Reducir» un audio, una imagen y un texto puede significar cosas incompatibles. Una operación común puede ser potente cuando conserva una relación inteligible; puede ser peligrosa si solo unifica etiquetas. El tratamiento de un conjunto también puede diferir del tratamiento independiente de cada miembro. No se transfiere un «aplicar a todos» universal.

### Los vínculos vivos introducen obligaciones

Reutilizar puede significar copiar, heredar o seguir conectado. Esas alternativas cambian quién controla cambios futuros. Un instrumento compartido puede ayudar a coordinar, pero también propagar decisiones que otras personas no aceptaron. S016-K03/K04 sigue siendo pertinente: transferir una configuración no equivale a abrir una relación de colaboración. C001 no resuelve esa dimensión por introducir objetos persistentes.

### Provisional no significa sin consecuencias

Una versión de trabajo puede influir en una decisión humana, ser vista por terceros o consumir recursos. Incluso sin escribir el resultado final, una propuesta puede tener efectos. La interacción debe evitar presentar como inocuo lo que ya ha alterado expectativas o compromisos. Tampoco conviene confundir la reversión del modelo con la reversión de la experiencia humana.

### El instrumento no elimina la necesidad de lenguaje

Una relación difícil de percibir puede requerir una explicación, una expresión simbólica o un control convencional. La apariencia física no garantiza comprensión. Las herramientas visuales tampoco cubren por sí mismas diálogo, negociación, trabajo corporal o experiencias ambientales. El borrador reconoce límites del enfoque; no se usa como teoría total de la interacción.

## 6. Relación con las skills y estado de continuidad

La pista histórica 0031, `jakubkrehel/skills/skills/state-machine/SKILL.md`, resultó ser un banco de realización para presentar estados ya alcanzables en código. La 0328, `Owl-Listener/designer-skills/interaction-design/skills/state-machine/SKILL.md`, ofrece una especificación básica de estados y transiciones. Se leyeron sus entradas completas, pero no todas sus referencias en esta ronda. No se han contado como nuevos estudios completos ni como origen de las formulaciones de C001.

La entrada `gestures/SKILL.md` de `boraoztunc/skills`, leída íntegra y fijada al commit `a362f46176d906cce82f9ddaa94a8535a9104379`, contiene principalmente pautas de implementación de gestos, continuidad y animación. Sus dependencias no se estudiaron y la unidad queda parcialmente cualificada. No se importan sus generalizaciones de mapeo, muelles o tamaños como principios universales. Esa lectura ayuda a distinguir una mejora de respuesta de una transformación del espacio de acción.

S022 explora cómo cambian las situaciones disponibles a lo largo de una experiencia. C001 explora cómo se conserva y transforma una operación dentro del trabajo. Son niveles que pueden coexistir, pero no forman un pipeline ni justifican integrar una biblioteca narrativa o instrumental en la colección.

**Resultado documental:** tres formulaciones complementarias diferenciadas, fundadas en el perímetro descrito y desarrolladas con hipótesis propias. Lectura textual y visual completa de las tres copias delimitadas; el capítulo final 2025 y los estudios originales de sistemas resumidos por C permanecen sin leer. No hay eficacia creativa demostrada, prototipos, ensayos de usuario ni implementación. La investigación de colaboración, multimodalidad y espacialidad conserva lagunas más amplias que este expediente.

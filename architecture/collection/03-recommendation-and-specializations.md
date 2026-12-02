# Recomendación arquitectónica y especializaciones

**Estado: propuesta para deliberación; no aprobada ni implementada.** Base intelectual: P01–P07 y P08 en [71834e4](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/commit/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c). Fecha: 2026-12-02. Las ventajas que se argumentan aquí son hipótesis arquitectónicas; no resultados de una colección en funcionamiento.

## 1. La recomendación

Recomiendo una colección de **siete especializaciones operativas, enriquecidas desde su concepción por un patrimonio intelectual común, y capaces de trabajar sobre relaciones concretas del mismo producto**. Las siete conservan las responsabilidades P01–P07. El conocimiento mantiene su profundidad disciplinar y su procedencia sin repartirse en siete propiedades exclusivas.

La arquitectura distingue tres objetos que tienen razones diferentes para existir:

- **La especialización** responde por un tipo de decisión creativa: concepto, mecanismo funcional, organización de experiencia, vivencia situada, interacción, representación o dirección artística.
- **El recurso intelectual** conserva un mecanismo, una distinción, una relación sensible, un caso, un contraejemplo y sus condiciones. Puede enriquecer varias decisiones de maneras distintas.
- **La cuestión compartida de producto** reúne provisionalmente las responsabilidades y conocimientos que necesita una posibilidad concreta: por ejemplo, transformar una propuesta negociada sin alterar el compromiso que alguien asumió.

No propongo convertir el tercer objeto en una skill, comité o agente permanente. Es una forma de concentrar el trabajo creativo cuando las decisiones se afectan. Tampoco añado una skill de P08, una de coordinación, una de memoria o una de crítica. Sus funciones pueden cumplirse sin introducir otra autoridad creativa: el agente que lleva el encargo conserva la visión vigente, consulta los recursos y reúne las perspectivas pertinentes.

Esta recomendación se puede ejercer con un único agente. La distribución entre agentes sería una decisión posterior del entorno y de la tarea, con sus costes y requisitos de contexto. La [viabilidad técnica](09-technical-feasibility-and-validation.md) separa esas cuestiones.

## 2. Por qué la unidad fundamental es un juicio creativo

Una especialización merece existir cuando conserva un **objeto de concepción discernible, un resultado que puede juzgarse de forma diferenciada dentro de la visión del producto y una forma de juicio cuya desaparición empobrecería el conjunto**. No basta que tenga mucho conocimiento, un nombre de disciplina o un capítulo largo.

Los contratos preservan siete diferencias de ese tipo. Una promesa puede ser valiosa y tener mecanismos incompletos; una estructura puede ser inteligible y ofrecer una vivencia pobre; una interacción puede funcionar y una representación impedir comparar; una interfaz puede ser clara y carecer de carácter artístico. Esas separaciones permiten cuestionar una dimensión sin fingir que la excelencia de su vecina la demuestra. El [estudio de alternativas](02-alternatives.md) explica también cuándo convendría reunir esos juicios en cuatro campos.

P08 transforma el contenido de cada juicio. La función deja de pensarse únicamente como prestación y puede concebir operaciones persistentes, reglas editables o una capacidad creada por el usuario. La interfaz puede distribuir trabajo de razonamiento entre persona y medio. El arte puede concebir relaciones temporales, parentescos y campos de realizaciones abiertas. La colaboración puede cambiar qué constituye una propuesta, una referencia común o un compromiso. Estas posibilidades aparecen desarrolladas, con límites propios, en [operaciones y construcciones](../../research/piece-08/consolidated/creative/operaciones-construcciones.md), [representación y razonamiento](../../research/piece-08/consolidated/creative/representaciones-razonamiento.md), [composición](../../research/piece-08/consolidated/creative/lenguaje-composicion.md) y [creación compartida](../../research/piece-08/consolidated/creative/creacion-compartida.md).

Por eso el número siete es una recomendación posterior al contraste de ambas fuentes. No demuestra que siete archivos sean mejores que cuatro, ni obliga a activar siete skills en cada encargo. Conserva siete puntos de responsabilidad que siguen siendo distinguibles después de incorporar P08.

## 3. Mapa de especializaciones

Los nombres siguientes identifican especializaciones propuestas; no son nombres de paquetes definitivos. Sus salidas son concepciones comunicables, no formatos obligatorios.

| Especialización | Resultado creativo del que responde | Profundización distintiva desde P08 | Frontera que preserva |
|---|---|---|---|
| Concepto creativo — P01 | Qué producto merece concebirse, qué cambio valioso lo genera y por qué tiene sentido. | Cambiar relaciones que producen una pérdida; encontrar una posibilidad computacional, social o artística que transforme la propia promesa. | No sustituir concepto por catálogo de capacidades ni emitir anticipadamente las direcciones posteriores. |
| Soluciones funcionales — P02 | Mecanismos complementarios que hacen posible el valor, desde su activación hasta el resultado. | Operaciones y construcciones como material; relaciones con vida propia; agencia y compromisos; tratamiento productivo de información parcial. | No prometer control, conocimiento, autoridad o prestaciones que el mecanismo no puede sostener. |
| Arquitectura de la experiencia — P03 | Organización global de ámbitos, relaciones, accesos, perspectivas y continuidad. | Identidad a través de vistas; oportunidades en el tiempo; realidades comunes y espacios personales; organización alrededor de construcciones y relaciones. | No deducir la organización de una lista de funciones ni confundirla con pantallas o esquema de datos. |
| Experiencia del usuario — P04 | Cómo merece vivirse la actividad en sus situaciones significativas. | Esfuerzo con valor, participación situada, referencia común, retorno, incertidumbre y diferencia entre control real y sensación de control. | No dar por demostrada una vivencia porque el flujo sea completo ni imponer una emoción. |
| Conceptos de interacción — P05 | Relaciones concretas entre intención, acción, respuesta, efecto y continuación. | Alcance de acción, operaciones persistentes, fijaciones y libertades, causas editables, modalidades y recuperación verdadera. | No confundir selección, previsualización, foco o respuesta local con un efecto comprometido. |
| Conceptos de interfaz — P06 | Un medio perceptible que permita orientarse, comparar, inferir y actuar sobre la realidad del producto. | Externalización del razonamiento, topologías, granularidad, procedencia, supuestos, estados y representaciones que abren nuevas operaciones. | No sugerir relaciones, certezas o posibilidades que no existen; no fijar la identidad artística definitiva. |
| Dirección artística — P07 | Visión expresiva generadora y manifestaciones sensibles con carácter propio. | Observación de relaciones, reciprocidad materia-intención, composición, desarrollo temporal, contrapunto, apertura, parentesco y juicio situado. | No reducir arte a decoración, fórmula estética o utilidad; no confundir concepción con producción definitiva. |

### 3.1 Concepto creativo: descubrir qué cambio merece organizar un producto

**Núcleo heredado.** P01 tiene que producir una idea generadora con lógica de producto, valor plausible, diferencia sustancial y límites, en colaboración con el usuario. Conserva contexto, decisiones y autonomía de investigación. [Contrato P01](../../research/piece-01/11-p01-operational-closure.md).

**Transformación intelectual propuesta.** Su especialización debe aprender a reconocer varios lugares donde puede nacer una idea: una relación causal modificable (CE-F12), una propiedad disponible que admite otra función (F14), una entidad distinta sobre la que recae una restricción (F16), una construcción que puede convertirse en instrumento (F27) o una forma de encuentro que cambia por memoria y recontextualización (F18, A06, EN01). Son posibilidades a comprender, no una lista por la que deba pasar cada idea.

Ejemplo: un producto para reutilizar materiales de escenografía podría empezar como inventario y compraventa. La relación fecunda puede estar en conocer una futura liberación de material y permitir explorar usos antes de que exista disponibilidad efectiva. P01 tiene que decidir si esa anticipación constituye una promesa mejor; F29 y F36 impiden confundir una intención de cesión con un recurso ya disponible o comprometido. La diferencia intelectual está en concebir otra relación entre necesidad, tiempo y acuerdo, no en añadir una opción llamada «reservar».

**Autonomía y frontera.** Puede investigar, reinterpretar la necesidad, defender una convención o recomendar una idea singular. Puede consultar conocimiento artístico y computacional desde el inicio. La dirección funcional detallada, la representación concreta y la dirección artística definitiva conservan su propio lugar de decisión. Una referencia artística puede abrir una hipótesis de producto sin que P01 se apropie del juicio artístico completo.

**Por qué mantenerla diferenciada.** Evita que la colección convierta todo lo que sabe hacer en razones para construirlo. Su pregunta puede descartar una capacidad brillante que no sostiene una promesa pertinente. Tampoco le concede autoridad para resolver por sí sola todas las demás dimensiones.

### 3.2 Soluciones funcionales: inventar capacidades y explicar su prestación

**Núcleo heredado.** P02 desarrolla mecanismos fundamentales y su complemento, incluida la cadena de valor, el descubrimiento y las condiciones necesarias para activar el beneficio. Parte del concepto confirmado. [Contrato P02](../../research/piece-02/06-p02-operational-closure.md).

**Transformación intelectual propuesta.** La función puede consistir en conservar y transformar una operación (F23), hacer actuar una relación conservando pertenencia y desviaciones (F24), permitir elegir causas de un resultado deseado (F26), crear otra operación desde una construcción (F27) o seguir trabajando alrededor de decisiones ausentes (F28). F34–F38 añaden que ciertas prestaciones dependen de comprensión compartida, autoridad y compromisos que un cálculo no genera. F12–F16 permiten cuestionar el mecanismo convencional.

En un editor de ensayo visual, «ajustar la escena» podría significar modificar un resultado visible y comparar varias causas editables. P02 tiene que concebir qué causas son admisibles, qué se conserva y cuándo el problema no tiene solución bajo las condiciones fijadas. P05 desarrollará cómo se expresa esa intención; P06, cómo se perciben las diferencias entre alternativas. Esta capacidad no es un botón de inteligencia artificial que promete inferir cualquier intención.

**Autonomía y frontera.** Puede escoger mecanismos, completar apoyos y protecciones y proponer una organización funcional distinta dentro de la promesa confirmada. Si la nueva capacidad cambia el concepto, presenta la reconsideración. No elige silenciosamente la representación ni presupone implementación viable.

**Por qué mantenerla diferenciada.** Conserva la pregunta «¿qué hace posible obtener el resultado?» incluso cuando el concepto, la experiencia o la muestra visual son convincentes. También puede concluir que un mecanismo convencional es suficiente.

### 3.3 Arquitectura de la experiencia: organizar realidades, perspectivas y oportunidades

**Núcleo heredado.** P03 concibe la organización global que integra las soluciones y hace accesible su valor. Puede organizar alrededor de actividades, situaciones, objetos, relaciones o momentos, sin forzar un único principio. [Contrato P03](../../research/piece-03/06-p03-operational-closure.md).

**Transformación intelectual propuesta.** F01–F04 ayudan a distinguir identidad, relaciones con vida propia y entradas convergentes. F08 precisa qué sostiene continuidad. F17–F18 introducen oportunidades que cambian lo posible y retornos que transforman significado. F23 y F36 permiten que una construcción o propuesta tenga lugar propio en la experiencia, en vez de dispersarse entre pantallas de sus partes.

En una cooperativa de fabricación, una propuesta común puede reunir máquina, horario, preparación y aportaciones. Organizarla sólo por recursos separaría relaciones que explican el acuerdo. P03 puede situar la propuesta como ámbito de trabajo, conservando acceso desde cada persona o recurso. F35 impide deducir que ese ámbito tiene autoridad institucional por aparecer como centro de la aplicación.

**Autonomía y frontera.** Decide qué permanece unido, qué puede observarse desde otra perspectiva y cómo se retoma. Puede revelar una contradicción en los mecanismos confirmados. No convierte esas relaciones en un modelo de datos definitivo ni fija cada transición interactiva.

**Por qué mantenerla diferenciada.** Una colección de funciones útiles no determina cómo forman un producto. Su juicio puede cambiar el centro de organización sin cambiar la promesa ni las prestaciones fundamentales.

### 3.4 Experiencia del usuario: concebir una actividad que merece vivirse

**Núcleo heredado.** P04 trabaja sobre comprensión, expectativas, progresión, significado, agencia, esfuerzo y relación con la vida real. La calidad experiencial excede completar recorridos. [Contrato P04](../../research/piece-04/06-p04-operational-closure.md).

**Transformación intelectual propuesta.** F34 diferencia tener una señal de haber construido comprensión suficiente; F35 relaciona un artefacto con prácticas distintas; F37 permite consecuencias acordadas sin exigir una previsión única. F18, A08 y EN01 abren retornos y significados que no se reducen a recuperar progreso. EN03 conserva distintas maneras de permanecer abierto; EN08 distingue continuidad práctica, intelectual y expresiva.

En un archivo de cartas, consultar más información sobre una voz puede enriquecer un encuentro o interrumpirlo. P04 decide qué relación con el documento merece cultivarse: leer detenidamente, contrastar perspectivas o contribuir una interpretación situada. P07 no tiene que fabricar una emoción predeterminada para demostrar esa decisión. Una ausencia de contribución puede ser un uso pleno, y una conversación puede terminar con desacuerdo legítimo.

**Autonomía y frontera.** Puede proponer qué esfuerzos se eliminan y cuáles tienen valor, sin automatizar toda actividad. Desarrolla situaciones, progresión y expectativas, preservando los mecanismos y organización confirmados. No especifica anticipadamente todos los controles ni atribuye recepción a usuarios.

**Por qué mantenerla diferenciada.** Evita que la estructura inteligible y la eficacia operativa ocupen por completo la definición de experiencia. Su juicio puede conservar tiempo de contemplación, aprendizaje, esfuerzo significativo o participación menor cuando formen parte del valor.

### 3.5 Conceptos de interacción: concebir relaciones dinámicas con consecuencias

**Núcleo heredado.** P05 relaciona intención, objeto de acción, respuesta, efecto, continuación y corrección en situaciones concretas. [Contrato P05](../../research/piece-05/06-p05-operational-closure.md).

**Transformación intelectual propuesta.** F06–F11 conservan distinciones desarrolladas en P08, con precisiones concretas incorporadas durante la resolución de hallazgos: foco, selección y compromiso; contexto de acción; portadores de continuidad; reversibilidad efectiva; estados verdaderos; diferencias entre dispositivos y modalidades. F23–F26 amplían lo que se puede manipular: operación, relación, libertad y causa. El ejemplo de un instrumento inmediato permanece como contraejemplo a una cadena universal de confirmar antes de actuar.

En el editor visual, arrastrar una aparición para que coincida con otra puede abrir propuestas sobre su inicio, su precedente o una regla compartida. P05 debe hacer comprensible qué intención se expresa y qué efecto sigue provisional. Una trayectoria continua y una entrada numérica pueden ofrecer capacidades complementarias. La elección no depende de que una modalidad parezca más natural.

**Autonomía y frontera.** Concibe modalidades, temporalidad y representación mínima para entender la acción. Puede solicitar cambiar una solución si la relación intención-efecto resulta incoherente. No decide por ello la composición de interfaz completa ni la visión artística definitiva.

**Por qué mantenerla diferenciada.** Una función disponible y una representación clara no bastan para concebir cómo se actúa con ellas. La frontera también protege la interacción no visual y el sentido de una acción frente a su apariencia.

### 3.6 Conceptos de interfaz: construir un medio para pensar y actuar

**Núcleo heredado.** P06 decide qué realidad se hace perceptible, mediante qué representaciones, composición y relaciones, y cómo la persona se orienta y actúa. [Contrato P06](../../research/piece-06/06-p06-operational-closure.md).

**Transformación intelectual propuesta.** F19 distingue recordar elementos ausentes, reconocer lo presente, comparar e inferir; no permite convertir una estimación de memoria en una cuota universal de opciones visibles. F20–F22 relacionan topología, perspectiva y canal con la pregunta concreta. F29–F33 hacen perceptibles diferencias entre evidencia, posición, supuesto, escenario y explicación. EN06 convierte la representación en posibilidad de discutir qué decisión y autoridad organiza.

En un explorador de escenarios de abastecimiento, varias curvas sobre el mismo eje pueden mostrar variación dentro de un modelo y ocultar que los modelos explican el problema de formas diferentes. P06 puede hacer visible dónde cambia la preferencia por una decisión y qué supuesto produce ese cambio. No inventa probabilidades ni legitimidad para asignar recursos. Una tabla estática bien concebida puede exteriorizar la comparación mejor que una simulación interactiva.

**Autonomía y frontera.** Decide disposición, granularidad, coexistencia y acceso bajo demanda, incluyendo variantes no visuales. Si una representación abre una operación nueva, propone revisar la decisión funcional o interactiva correspondiente. Puede cultivar relaciones expresivas, pero la identidad artística definitiva permanece en P07.

**Por qué mantenerla diferenciada.** Protege el trabajo intelectual que ofrece un medio, incluso cuando no hay interacción novedosa. Evita reducir interfaz a una realización visual de controles.

### 3.7 Dirección artística: concebir una visión que pueda generar manifestaciones valiosas

**Núcleo heredado.** P07 concibe visión expresiva, cualidades sensibles, relaciones formales y manifestaciones pertinentes en situaciones distintas. Belleza, carácter y riqueza expresiva poseen valor propio. [Contrato P07](../../research/piece-07/06-p07-operational-closure.md).

**Transformación intelectual propuesta.** A01–A10 conservan observación, materia, referencias, gramática, composición, desarrollo temporal, campos abiertos, significado entre medios y juicio situado. El atlas aporta relaciones materiales que los nombres de estilos no conservan. EN04 distingue elegibilidad funcional y calidad compositiva; EN05 protege la obra singular frente a una generalización automática; EN07 permite aprender de una alternativa sin acumular sus rasgos; EN08 reconoce lo que una traducción de medio conserva y pierde.

En el archivo de cartas, una dirección puede cultivar proximidad de la escritura y otra la distancia entre voces. Su elección exige manifestaciones suficientes para juzgar relaciones, silencios y presencia. La figura de Matisse recuperada en un conjunto transformado ayuda a preguntar qué cambia al reintroducir una voz; no prescribe un estilo. Los casos de LeWitt permiten distinguir campo por instrucciones y carácter de realizaciones, sin demostrar equivalencia entre versiones de la misma obra.

**Autonomía y frontera.** Puede crear estudios y muestras necesarios para concebir y elegir. Puede descubrir una posibilidad que justifique reabrir organización o interacción. Conserva legibilidad, significado y control confirmados y propone explícitamente cualquier cambio. La producción de todos los activos, su implementación y verificación de producción corresponden a Realization.

**Por qué mantenerla diferenciada.** Hace responsable al conjunto de una excelencia sensible que no se deduce de su funcionamiento. Su independencia también evita que toda decisión artística necesite convertirse en argumento de eficiencia.

## 4. Qué conocimientos conservan especialización sin convertirse en nuevas skills

Las operaciones computacionales, el razonamiento mediante representaciones, la agencia compartida, la incertidumbre y los modelos, la composición temporal y el juicio material necesitan desarrollo propio. Sería una pérdida comprimir F23–F28 en «interactividad» o F34–F38 en «colaboración». Mantendría esas diferencias recuperables en el patrimonio canónico y en sus rutas de acceso.

Su autonomía intelectual no establece una responsabilidad operativa adicional: el resultado de concebir una operación afecta mecanismos, interacción y representación; el resultado de comprender un compromiso afecta función, experiencia y acción. Una skill de «computación creativa» añadida a las siete duplicaría decisiones si su misión fuera producir esas mismas direcciones. Una futura especialización consultiva podría justificarse si el ejercicio disciplinar requiere una contribución delimitada que los recursos y las responsabilidades existentes no sostienen. Hoy no se ha identificado un resultado operativo adicional suficientemente distinto para compensar la duplicación; tanto esta elección como la de siete especializaciones necesitan comprobación posterior.

Lo mismo ocurre con CE-J01–J05: decidir qué se juzga, comparar alternativas y corresponder afirmaciones con evidencia tiene que acompañar la concepción. Una skill crítica independiente puede ser útil para una revisión solicitada, pero convertirla en control permanente pospondría el conocimiento que podría haber generado otra idea.

## 5. La frontera contractual que la arquitectura debe reconocer

Los contratos actuales requieren entradas confirmadas y contienen límites de «no diseñes todavía». Su acceso libre al conocimiento no autoriza a eliminar esas dependencias. La arquitectura propuesta preserva dos posibilidades ya fundadas: consultar temprano conocimientos de cualquier disciplina y proponer explícitamente reconsideraciones cuando una nueva dirección afecta decisiones confirmadas. [Contratos íntegros](../../research/29-creative-engine-master-transfer.md).

**Límite real:** disponer de conocimiento artístico antes de P07 no garantiza que se ejerza temprano el mismo juicio que produciría un estudio material especializado. De forma semejante, una representación concreta puede revelar una capacidad que no aparecía como pregunta funcional. Una arquitectura que prohíba reconocer esa oportunidad sería creativamente débil.

La propuesta distingue por ello:

1. **Funcionamiento compatible desde el diseño inicial:** el agente responsable de una concepción consulta cualquier recurso pertinente, formula hipótesis y conserva las confirmaciones vigentes. No activa anticipadamente un contrato completo para emitir una dirección cuya entrada falta.
2. **Posibilidad que recomiendo deliberar expresamente:** permitir consultas exploratorias de especializaciones posteriores, acotadas a una pregunta o muestra, sin autoridad para cerrar su dirección ni reemplazar decisiones confirmadas. Este régimen debe aclararse en el futuro convenio de colaboración y contrastarse con el alcance literal de cada contrato.
3. **Cambio que no doy por autorizado:** sustituir el régimen de confirmación por aprobación global simultánea o permitir que todas las especializaciones decidan todo desde el inicio.

Los contratos originales permanecen intactos. La arquitectura puede operar con la primera posibilidad; el potencial adicional de la segunda es una hipótesis y una decisión pendiente concreta. No afirmo haber resuelto la tensión cambiando el nombre de una intervención.

## 6. Por qué no recomiendo las otras configuraciones como punto de partida

**Cuatro campos integrados** constituyen la alternativa más cercana y fuerte. P01/P02, P03/P04 y P05/P06 tienen relaciones profundas. Si esas parejas necesitan reconstruir repetidamente el mismo problema o se activan siempre juntas, la separación puede costar atención sin conservar un juicio distinto. En ese caso recomendaría integrarlas. Para una colección de uso amplio y parcial, siete entradas ofrecen hoy mayor claridad de responsabilidad; el patrimonio común y el contexto compartido deben evitar que esa claridad se convierta en aislamiento.

**Dominios intelectuales** pueden descubrir antes posibilidades que un catálogo de responsabilidades no reconoce. Su riesgo está en dejar al agente principal la transformación de aportaciones brillantes en siete concepciones completas. Es una alternativa especialmente seria para productos cuyo valor nace de un medio computacional, una práctica colectiva o una exploración artística singular. No la descarto por menos familiar; la mantengo como contraste capaz de refutar mi preferencia.

**Dos grandes especializaciones, producto y arte**, merecen una comparación de simplicidad si la carga de activación domina el trabajo. Concentrar P01–P06 en una especialización amplia conservaría seis juicios internos y requeriría recuperar selectivamente su profundidad. No equivale a reactivar la antigua v0.1. No la recomiendo como diseño principal porque desplaza casi toda la diferenciación al mismo foco, pero no atribuyo inferioridad a su menor número.

## 7. Qué haría cambiar esta recomendación

Cambiaría hacia cuatro campos si la diferenciación no produce decisiones distinguibles y sí pérdidas repetidas en P03/P04 o P05/P06. Cambiaría hacia dominios si la arquitectura por responsabilidades omite mecanismos fértiles que la consulta disciplinar descubre de forma consistente, sin introducir capacidades innecesarias. Reduciría coordinación si aumenta la explicación administrativa y no mejora relaciones del producto. Replantearía las entradas al conocimiento si la matriz está completa pero las unidades sólo aparecen citadas al final.

La recomendación tiene, por tanto, un compromiso concreto —siete especializaciones y patrimonio transversal desde el origen— y condiciones explícitas bajo las cuales dejaría de ser preferible. Su aprobación pertenece al propietario.

## 8. Forma de utilización de la colección

El usuario debería poder pedir trabajo en lenguaje corriente: concebir una aplicación, reconsiderar su interacción, desarrollar otra representación o profundizar su dirección artística. No necesita aprender los IDs del patrimonio ni repartir tareas entre siete especialistas.

En un encargo amplio, el agente identifica qué concepción necesita trabajo y qué decisiones constituyen entradas válidas. Cuando todavía no existe un concepto confirmado, P01 es una entrada natural. En un producto ya concebido, un encargo parcial puede activar P05, P06 o P07 con el contexto pertinente. La continuación respeta las confirmaciones efectivas; no se presupone que todo lo existente está aprobado ni se vuelve a tramitar todo por rutina.

Una guía breve de la colección puede explicar responsabilidades, estado de decisiones y acceso al patrimonio. Sería un recurso de orientación, no otra skill que monopoliza la concepción. Las descripciones de las especializaciones y el mecanismo de descubrimiento del entorno deberán hacerlas encontrables; un archivo de orientación aislado no garantiza activación.

El agente puede conservar el mismo contexto al cambiar de foco y consultar los recursos que necesita. La colección no requiere que una skill invoque técnicamente a otra por sí misma. Un host que permita delegación podrá utilizarla cuando aporte valor; el funcionamiento básico se mantiene comprensible sin esa extensión.

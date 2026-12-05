# S029 — Negotiation Skill: propuestas interdependientes y compromisos contingentes

**Etapa 04 de P08. Candidata D057.** Estudio completo de la unidad fijada: 7/7 archivos del repositorio, incluidas sus tres referencias y plantilla. Se conservan **dos formulaciones generadoras**. No se adopta la conducta de un entrenador de negociación como responsabilidad de Creative Engine. Base de contraste: 28 expedientes S, 111 K de skills y 8 K complementarias anteriores a esta etapa. No se ha ejecutado la skill ni validado una experiencia concebida a partir de ella.

## 1. Fuente, versión y cobertura efectiva

Fuente: [`clubdenegociacion/negotiation-skill`](https://github.com/clubdenegociacion/negotiation-skill/tree/fc3f40a7882ea5306fd81cc48f4f7f97fb6831b6), commit `fc3f40a7882ea5306fd81cc48f4f7f97fb6831b6`, fechado `2026-04-05T01:14:50Z`; árbol `8bd6831ac836f969f93a0f8154106372ce3621c9`, recuperado sin truncamiento. Paquete `1.0.0`. El commit observado es una publicación inicial; no se presupone una historia anterior ni se comparan versiones no leídas.

La unidad ocupa el repositorio completo en esa versión. No contiene otros recursos locales ocultos detrás de la entrada, código de ejecución, pruebas, evaluaciones empíricas ni ejemplos ejecutables. Los comandos de instalación del README son documentación; no se instalaron ni comprobaron. El manifiesto de paquete tampoco demuestra que su invocación propuesta funcione.

| Archivo en el commit | Bytes | Lectura y función |
| --- | ---: | --- |
| `SKILL.md` | 16.859 | Completa. Seis modos, instrucciones de conducta, dependencias y formatos de salida. |
| `references/seven-elements.md` | 23.074 | Completa. Intereses, alternativas externas, opciones, criterios, compromisos, comunicación y relación. |
| `references/collaborative-framework.md` | 30.893 | Completa. Creación y distribución de valor, diferencias aprovechables, procesos y afirmaciones de eficacia. |
| `references/maan-guide.md` | 9.881 | Completa. Alternativas fuera del acuerdo, valoración y umbral de aceptación. |
| `assets/preparation-template.md` | 4.618 | Completa. Documento rellenable, supuestos, intereses, opciones y preparación. |
| `README.md` | 5.098 | Completa. Presentación, uso, instalación, atribución y texto íntegro de licencia. |
| `package.json` | 852 | Completa, lectura estática. Metadatos de distribución. |

La licencia MIT está reproducida en el README, con atribución a Club de Negociación — Consultoría Francisco Gutiérrez; no existe un `LICENSE` separado. Los enlaces comerciales no se investigaron porque no explican el mecanismo. No se presume que esta licencia alcance las fuentes profesionales externas. Los blobs exactos, hashes, consultas y límites de acceso están en el [registro de lectura](../evidence/stage04-C005-S029-read-register.json). Las quince copias textuales de repositorios utilizadas en este frente se cotejaron con sus blobs después de retirar un salto de línea añadido por la serialización local. El corpus ajeno permanece fuera de VALIRIS.

## 2. Qué hace realmente la skill

La entrada propone preparar una negociación, analizarla, inventar opciones, calcular una alternativa fuera del acuerdo, practicar una conversación y evaluar su resultado. La operación habitual consiste en solicitar contexto, aplicar siete categorías, redactar un documento y proponer otra ronda. La persona y su contraparte son los sujetos de la negociación; el agente aconseja a una de ellas. **No es una skill de diseño de productos colaborativos**, y sus salidas principales son documentos y entrenamiento.

Sin embargo, dos pasajes desplazan el objeto de invención. En `Options`, de `seven-elements.md`, los asuntos pueden agruparse de modo que una concesión tenga sentido por su relación con otra. En `Value Creation vs. Value Claiming`, de `collaborative-framework.md`, las diferencias de valoración, tiempo, riesgo y previsión permiten imaginar acuerdos distintos de repartir un único recurso. El desacuerdo sobre un futuro posible puede conservarse mientras se acuerdan consecuencias para cada situación. Estos pasajes contienen mecanismos que pueden trasladarse a la **concepción de una experiencia donde varias personas producen y transforman propuestas**.

Las referencias añaden una diferencia útil pero convergente: una posibilidad negociada entre las partes no es una alternativa disponible fuera de ese acuerdo. Confundirlas haría aparecer como capacidad del producto algo que depende de un tercero o de una acción ajena. También separan explorar de comprometerse y piden precisar quién hará qué y bajo qué condiciones. No se cuentan esas distinciones como K independientes: el patrimonio previo ya exige alcance, autoridad, estados provisionales y consecuencias reales.

La plantilla pide distinguir evidencia y supuesto sobre los intereses. Esa cautela es pertinente. En cambio, que el agente elabore una tabla de necesidades de la contraparte no las convierte en preferencias declaradas por ella. Una plataforma concebida a partir de esta fuente debe poder mantener una hipótesis sobre una preferencia sin presentarla como una disposición a intercambiarla.

## 3. Crítica de la fuente y control de procedencia

### Atribución y dependencia intelectual

La entrada exige acreditar una metodología al Club y, en otra instrucción, omitir expresamente el nombre de Harvard. Se registra este hecho como una decisión editorial del autor, sin seguirla. El [glosario oficial de PON](https://www.pon.harvard.edu/category/glossary/) documenta los mismos siete elementos en una entrada del 13 de abril de 2009, que remite a un manual de 2005. Esa entrada breve se leyó completa en el archivo oficial; su URL individual produjo errores de acceso. El manual citado no se leyó.

Esta evidencia permite reconocer documentación anterior del marco y evita atribuir al paquete la invención exclusiva de sus categorías. **No demuestra copia textual, colaboración con Harvard ni una genealogía completa de cada consejo.** La licencia del paquete y la procedencia intelectual son cuestiones diferentes. Los tres recursos locales comparten el mismo paquete y no constituyen tres corroboraciones independientes.

### Entrenamiento y eficacia

En `/practice`, el agente debe responder favorablemente a técnicas colaborativas y oponer resistencia a tácticas competitivas. Por construcción, el ejercicio ilustra la conducta que la propia skill recomienda. Una reacción favorable dentro de esa simulación no demuestra cómo responderán personas reales ni permite estimar creatividad, equidad, confianza o calidad del acuerdo.

La referencia colaborativa presenta ganancias conjuntas del 15–30 %, menor incumplimiento y ventajas generales de ciertos comportamientos sin identificar estudios que permitan verificar esas magnitudes y condiciones. Tampoco ofrece resultados de uso del paquete. Se excluyen esas afirmaciones de eficacia; no se convierten en objetivos, métricas ni respaldo experimental de las K.

El recurso relaciona negociación repetida y dilema del prisionero de manera demasiado amplia: no especifica pagos, alternativas, información ni condiciones que autoricen trasladar ese modelo a cualquier relación. Sus recomendaciones sobre mirada, escucha o intensidad emocional no se importan como mecanismos universales. Cooperar puede ser valioso; mantener una relación no tiene prioridad automática sobre rechazar condiciones, limitar participación o retirarse.

### Falsa precisión y normatividad

La exigencia de producir diez opciones y tres paquetes predeterminados es un formato del entrenador. No prueba que exista esa cantidad de alternativas pertinentes. Etiquetar uno de los paquetes como equilibrado tampoco establece su justicia. Las puntuaciones de 1 a 10 para alternativas o desempeño carecen de anclajes suficientes para considerarlas medidas.

La fórmula de precio de reserva de `maan-guide.md` no proporciona una regla universal: alterna signos de costes entre fórmula y ejemplo, y el sentido de un umbral depende de qué se entrega, qué se recibe y de cómo se valoran factores no monetarios. No se traslada a un cálculo automático. Una alternativa externa débil tampoco significa que una persona esté obligada a aceptar cualquier acuerdo.

La apelación a referencias externas puede ayudar a discutir una propuesta, pero un precio de mercado o una práctica habitual no resuelven por sí solos su legitimidad. Las partes pueden discrepar sobre los criterios y pueden existir personas afectadas que no estén representadas. La capacidad de combinar términos negociables no autoriza a intercambiar derechos o trabajo ajenos.

### Contraste profesional acotado

Se leyó el cuerpo completo de Katie Shonk, [*A Contingent Agreement Can Allow Negotiators to Agree to Disagree*](https://www.pon.harvard.edu/daily/negotiation-skills-daily/a-contingent-agreement-can-allow-negotiators-to-agree-to-disagree/), PON, 3 de septiembre de 2018. El contraste aporta condiciones omitidas o debilitadas en la skill: información desigual, incentivos que deforman la actividad, necesidad de relación posterior y definición observable de la contingencia. Es una explicación profesional, no una evaluación de esta skill. Sus relatos empresariales no se verificaron como casos históricos ni se emplean para demostrar eficacia. Su afirmación general sobre menor litigio tampoco se adopta.

## 4. S029-K01 — Transformar paquetes de cambios cuyo valor depende de su relación

**Escenario al que responde.** Una experiencia colectiva se concibe como una lista de preferencias o como votaciones independientes sobre cada asunto. Se pierde la posibilidad de que una persona acepte una combinación que no aceptaría por partes: el valor de un horario puede depender del trabajo que asumirá otra persona, de un recurso disponible o de una secuencia posterior.

**Formulación propia.** Cuando existen varios asuntos legítimamente negociables, concebir la propuesta como una relación entre cambios interdependientes. Permitir que las partes expresen qué combinación están dispuestas a considerar, transformen esa relación y reconozcan qué condiciones quedan afectadas. Una aceptación de un término aislado no se extiende automáticamente al paquete, y aceptar un paquete no equivale a aceptar cualquier recombinación de sus términos.

La operación generadora es buscar **diferencias de valoración y dependencias entre asuntos** para producir otra posibilidad de trabajo común. No requiere que todas las preferencias sean públicas, numéricas o comparables. Tampoco supone que exista una combinación aceptable para todos. Puede concluir legítimamente en dos proyectos separados o en ausencia de acuerdo.

**Ejemplo hipotético desarrollado.** Se concibe una mesa para organizar una muestra audiovisual entre dos colectivos. En este ejemplo, quienes negocian tienen un mandato explícito sobre sus horarios y tareas, y el recinto ya ha autorizado los intervalos disponibles. A declara que necesita terminar temprano, pero puede preparar la microfonía de ambas sesiones. B declara que puede actuar más tarde y transportar la proyección, pero no dispone de tiempo para la prueba de sonido.

Una concepción basada en dos votaciones —horario preferido y reparto de tareas— puede separar aquello que hace aceptable una propuesta. Otra convierte en materia de trabajo un paquete: A ocupa la primera sesión y prepara las pruebas; B ocupa la segunda y traslada la proyección. B puede proponer que el transporte ocurra el día anterior; A puede responder que entonces necesita acceso al almacén, cuya autorización corresponde al recinto. Esa condición aparece como pendiente de una parte concreta, no como una promesa que los dos colectivos pueden efectuar por ella.

La experiencia cambia de forma: deja de consistir solamente en elegir entre opciones ya redactadas y permite **componer, comentar y contraproponer relaciones entre contribuciones**. Las partes pueden mantener una alternativa de comparación mientras revisan otra. Una persona que entra después ve cuál era el paquete considerado y qué transformación se solicita; no encuentra sus apoyos previos aplicados silenciosamente a una combinación nueva.

**Contraste.** Un planificador puede calcular un horario que satisfaga restricciones explícitas. Eso es suficiente cuando el problema consiste en encontrar una combinación factible y existe una regla autorizada para decidir. La K cobra sentido cuando la propia relación entre contribuciones está abierta a negociación y la disposición de cada parte depende de ella. No se añade negociación donde una coordinación simple resuelve la actividad.

**Contraejemplo específico.** El sistema toma el horario temprano que A aceptó, elimina la preparación de microfonía a petición de A y conserva la aceptación anterior de B. El resultado combina preferencias sueltas y destruye el intercambio que B había considerado. Otro fracaso sería inferir que B acepta actuar más tarde porque antes tuvo disponibilidad a esa hora. Disponibilidad y disposición a asumir esa propuesta son diferentes.

**Condiciones y límites.** Debe poder reconocerse el conjunto sobre el que se responde, quién está facultado para asumir cada consecuencia y qué sigue siendo hipotético. Las restricciones pueden ser incompatibles. Añadir asuntos no convierte cualquier conflicto en una oportunidad de intercambio: un límite de consentimiento, una obligación frente a terceros o un valor que alguien no desea negociar pueden cerrar esa vía. La acumulación de paquetes también puede volver incomprensible una decisión; la granularidad debe responder a las dependencias relevantes, no al máximo detalle posible.

**Delta frente a 119 K.** [S026-K01](S026-thinking-triz.md) inventa coexistencia mediante separación y recomposición de condiciones; aquí las condiciones son intercambios entre valoraciones y disposiciones de sujetos distintos. [S028-K01](S028-information-state.md) conserva evidencia, interpretación y posición declarada; aquí se transforma el contenido que esas posiciones pueden apoyar. [C001-K01/K02](../complementary/C001-instrumental-interaction.md) permiten operaciones y relaciones manipulables, pero no establecen que las partes estén dispuestas a asumir sus resultados. No se vuelve a contar la mera comparación de alternativas ni el estado provisional.

**Anclaje y estatuto.** `seven-elements.md`, `Options`, especialmente paquetes y diferencias de valoración; `collaborative-framework.md`, `Value Creation vs. Value Claiming`; `/options` de la entrada. La concepción de la mesa audiovisual, sus estados y la crítica de autorización son elaboración propia. No es un caso observado ni una garantía de mejor negociación.

**Destino.** Creative P02/P03/P04/P05/P06: qué se propone, cómo se transforma, quién participa y qué significa responder. Realization: conservar identidad y alcance de las propuestas, respuestas y versiones; comprobar cambios concurrentes y efectos externos. La K no prescribe una estructura de datos ni un protocolo técnico.

## 5. S029-K02 — Acordar consecuencias condicionales sin exigir una previsión compartida

**Escenario al que responde.** Dos partes desean colaborar, pero discrepan sobre un resultado futuro. Una experiencia puede obligarlas a adoptar una previsión común o a escoger una única actuación irreversible. Otra posibilidad es que acuerden qué harán bajo condiciones distinguibles, aunque conserven expectativas distintas sobre cuál ocurrirá.

**Formulación propia.** Convertir una discrepancia sobre el futuro en una propuesta de consecuencias condicionales que las partes puedan examinar y asumir. Separar la expectativa de cada participante de la condición observable y de la acción comprometida. El acuerdo se refiere a esa relación, no a que una previsión sea verdadera ni a que quien tenga más confianza obtenga autoridad sobre los demás.

**Ejemplo hipotético desarrollado.** Dos asociaciones organizan un taller de creación de carteles. Una espera suficiente demanda para dos mesas; la otra prefiere concentrar el trabajo porque duda de que haya participantes para ambas. Las personas que intervienen pueden comprometer únicamente los materiales y horas de sus asociaciones, dentro de un mandato ya acordado. Ninguna representa a las futuras asistentes.

Pueden formular una propuesta: si el registro contiene, a una hora definida del jueves, más de veinte inscripciones confirmadas según el criterio que ambas revisen, A preparará una segunda mesa y B aportará una segunda persona facilitadora; en el otro caso prepararán una sola. El producto permite examinar ambos escenarios, precisar qué registro se observará y conservar una vía para resolver una discrepancia de recuento. Las asociaciones pueden aceptar la relación condicional manteniendo sus previsiones diferentes. La inscripción de una participante no implica consentimiento a otras actividades o a publicar su trabajo.

El registro no predice la asistencia real. El acuerdo puede limitarse al punto de preparación del jueves y reconocer cómo se revisará ante una cancelación posterior. Si alguien no puede asumir una rama, la propuesta todavía no está lista para su aceptación. El sistema no convierte un valor calculado en un mandato nuevo: hace legible qué consecuencias fueron previamente asumidas y qué decisión sigue abierta.

**Cambio creativo.** Aparece una experiencia donde el objeto compartido es un conjunto de posibilidades con compromisos distintos, no una única estimación aprobada. Las personas pueden explorar consecuencias, cuestionar la condición de activación o proponer otro reparto. El desacuerdo acerca de la probabilidad deja de ser un requisito que siempre haya que eliminar antes de colaborar.

**Contraejemplos.** «Si el taller tiene éxito, duplicamos las sesiones» no define qué observación activa la consecuencia. «Si el sistema decide que hay interés, B aportará otra persona» atribuye autoridad y capacidad que pueden no existir. Un umbral de inscripciones también puede incentivar registros ficticios o divulgación excesiva de datos; medir con facilidad no basta para justificar el criterio.

**Condiciones.** La contingencia debe poder determinarse con suficiente claridad para el propósito; las partes deben reconocer quién la constata y qué sucede si discrepan. Importan la asimetría de información, la capacidad de manipular la señal, las consecuencias de equivocarse y el trabajo necesario para comprobarla. Que una rama se active no exime de compromisos previos incompatibles ni autoriza a afectar a personas ausentes. Si seguir vinculadas para observar el resultado es una carga inaceptable, un acuerdo inmediato más limitado o ninguna colaboración pueden ser opciones preferibles.

**Delta frente a 119 K.** [S022-K01](S022-storylet-system.md) concibe oportunidades cuya elegibilidad cambia con condiciones; aquí unas personas asumen o rechazan consecuencias vinculadas a condiciones futuras. [S027-K01](S027-generative-thinking.md) concibe familias y cambios de régimen; no distingue por sí sola la regla explorada de la obligación asumida por cada sujeto. [C002-K02](../complementary/C002-cognition-and-dynamic-representations.md) permite discutir un argumento y sus supuestos; esta K conserva precisamente la posibilidad de actuar juntos sin resolver una discrepancia de previsión. No es otra K sobre mostrar escenarios o representar incertidumbre.

La aportación paralela [C008-K02](../complementary/C008-uncertainty-and-model-exploration.md) permite examinar si una decisión resiste frente a varias explicaciones. Aquí el resultado buscado es diferente: unas partes pueden asumir una relación condicional que distribuya acciones distintas según lo que se observe. Una decisión robusta no implica que alguien la haya aceptado; un compromiso contingente no prueba robustez frente a todos los modelos pertinentes. Ambos conocimientos pueden intervenir en la misma concepción sin sustituirse.

**Anclaje y estatuto.** Diferencias de previsión y acuerdos contingentes en las dos referencias de S029; contraste profesional PON acotado en §3. La aplicación al taller es elaboración conceptual propia. No se afirma que un umbral concreto sea adecuado, que el acuerdo sea jurídicamente exigible o que disminuya el conflicto.

**Destino.** Creative P02/P03/P04/P05/P06: concebir qué se puede proponer y asumir bajo incertidumbre, y cómo se conserva el desacuerdo. Realization: observación y procedencia de la condición, vigencia de la propuesta, notificación, revisión y efectos. La ejecución automática, si alguna experiencia la considerase, requeriría su propia justificación y comprobación.

## 6. Qué permanece convergente y qué exige realización

No se añaden K por preparar conversaciones, separar posición e interés, pedir razones, producir documentos, utilizar criterios externos o evaluar una negociación. Tampoco se importa la cuota de opciones, el estilo lingüístico ni la preferencia conductual del entrenador. Las diferencias entre explorar, responder y comprometerse continúan el patrimonio de estados y autoridad, y se precisan mediante [C005](../complementary/C005-shared-agency.md).

La asincronía no es una capa de presencia añadida después. Cambia la concepción de la respuesta: una contestación puede llegar cuando las condiciones, participantes o recursos ya han cambiado. Conservar su objeto y permitir renovarla, limitarla o retirarla son decisiones de experiencia; verificar propagación, pérdidas de conexión y concurrencia corresponde a Realization. Una respuesta fuera de plazo no se interpreta universalmente como rechazo, y el silencio no se convierte en aceptación por conveniencia técnica.

No se diseñó ni probó una interfaz de negociación, no se observaron participantes y no se ejecutó el entrenamiento. Queda establecido qué diferencias intelectuales puede explorar Creative Engine. Su suficiencia para cada caso depende de que pueda especificarse quién propone, qué se transforma, quién puede asumir las consecuencias y qué hechos permiten actuar. La negociación multilateral institucional o una controversia jurídica exigirían conocimiento situado adicional si fueran el encargo concreto; su falta no invalida estas operaciones para la etapa de concepción general.

**Resultado del expediente:** 2 K nuevas; lectura completa del paquete fijado; contraste profesional delimitado; ninguna pretensión de validación conductual o de adopción de la metodología completa.

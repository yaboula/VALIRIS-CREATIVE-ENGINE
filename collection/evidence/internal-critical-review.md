# Revisión crítica interna de la colección candidata

**Fecha:** 2026-12-03.  
**Estatuto:** revisión documental interna de una candidata en construcción. No es auditoría independiente, aceptación del propietario, certificación de preservación integral ni verificación experimental.  
**Versión evaluada:** `76252b573e9bfaf1bdc7df9cb57b7d5c55080048`. Las citas de los hallazgos fueron contrastadas contra esa revisión del repositorio. Los enlaces locales identifican rutas y anclajes; si después cambian sus textos, el juicio inicial corresponde al commit indicado y no a la versión corregida.  
**Objeto:** buscar contradicciones, restricciones residuales y pérdidas intelectuales en las siete entradas operativas y sus reglas comunes. No confirmar el diseño por su mera correspondencia verbal con la arquitectura.

## Resultado y alcance de la conclusión

En el texto examinado no he demostrado una contradicción que bloquee el Modelo 4 perfeccionado, la existencia de las siete responsabilidades, el origen libre, el cierre parcial o la frontera con Realization. Sí he encontrado una simplificación intelectual localizada en P02 y dos ambigüedades operativas que merecen correcciones pequeñas. Ninguna permite afirmar, por sí sola, que la colección haya fallado al ejecutarse: esta revisión no ejecutó ejercicios.

La simplificación de P02 es comprobable al contrastar sus dos formulaciones próximas con la fuente. Las otras dos objeciones son **riesgos de interpretación**, mitigados por instrucciones expresas del mismo corpus. Presentarlas como regresiones arquitectónicas ya demostradas exageraría la evidencia.

Esta conclusión tampoco acredita que no existan otras pérdidas. La presencia de siete responsabilidades sustantivas en sus entradas no prueba la preservación de cada matiz de los contratos ni de las 53 unidades. La calidad extraordinaria, la fecundidad efectiva y la superioridad comparativa permanecen fuera de lo que esta lectura puede establecer.

## 1. Base de contraste y material leído

### Lectura completa

- [Mandato del propietario](../docs/00-owner-mandate.md), especialmente sus apartados 6, 8–16, 18, 20, 22 y 28.
- [Aprobación arquitectónica](../../architecture/12-owner-architecture-approval.md), incluidas las cinco precisiones y sus reservas.
- Los siete `SKILL.md` de [P01](../skills/valiris-concepto-creativo/SKILL.md), [P02](../skills/valiris-soluciones-funcionales/SKILL.md), [P03](../skills/valiris-arquitectura-experiencia/SKILL.md), [P04](../skills/valiris-experiencia-usuario/SKILL.md), [P05](../skills/valiris-conceptos-interaccion/SKILL.md), [P06](../skills/valiris-conceptos-interfaz/SKILL.md) y [P07](../skills/valiris-direccion-artistica/SKILL.md).
- [Orientación común](../shared/orientation.md), [contexto vivo](../shared/context.md) y [relaciones interdisciplinares](../shared/interdisciplinary.md).
- La orientación expuesta en `AGENTS.md` del repositorio, que declara su procedencia de la orientación común.

### Profundización dirigida por objeciones

Para no convertir una revisión localizada en una inspección nominal de todo el patrimonio, profundicé sólo donde una sospecha concreta necesitaba contraste:

- Constitución de P02: **Identidad, relaciones y transformación** y **Efectos y continuidad de una actividad**; búsquedas de contraste sobre autoridad, continuidad y adopción.
- Constitución de P05: **Referente y consecuencias**; búsquedas de contraste sobre origen, relación, control y cierre.
- Constitución de P06: introducción, **La relación perceptible cambia lo que se puede pensar** y **Qué afirma una forma y qué permite realmente**; búsquedas de contraste sobre representación, operación y origen.
- Búsquedas de contraste sobre autoridad y adopción en la constitución de P01.
- [Contexto, autoridad y suficiencia de la segunda deliberación](../../architecture/deliberation-02/06-context-authority-and-sufficiency.md), apartados 1–6 y comienzo del 7.
- [CE-F07](../../research/piece-08/consolidated/creative/accion-continuidad.md#ce-f07), leído íntegramente para resolver la objeción sobre filtrado; búsquedas de localización en los capítulos de realidades, representaciones y continuidad.

No leí resultados de ejercicios ni informes de evaluación de quien integra la colección antes de formar estos hallazgos; tampoco los utilicé después para redactarlos. No consulté servicios externos, no publiqué ni hice commit. La única modificación de esta revisión es este informe.

### Cómo se asignó gravedad

Una objeción alta requeriría una contradicción efectiva con el mandato o un mecanismo intelectual falso de consecuencias importantes. Una media puede afectar sustancialmente una concepción si se aplica la formulación problemática. Una baja es localizada, tiene contrapesos explícitos y admite una reparación editorial breve. La gravedad del efecto posible no se confunde con que ese efecto haya sido observado.

## 2. Hallazgos

### RCI-01 · P02 reduce el ejemplo de filtrado a la visibilidad y deja fuera su alcance analítico

**Estatuto:** simplificación documental demostrada en el conocimiento próximo de P02; consecuencia operativa sólo potencial.  
**Gravedad:** baja para la colección; podría ser material en una concepción que dependa de porcentajes, comparaciones o dominios de cálculo. No es pérdida del patrimonio íntegro ni contradicción matemática demostrada.

**Localización y evidencia.** En [P02, «Concebir qué existe, qué se relaciona y qué cambia»](../skills/valiris-soluciones-funcionales/SKILL.md#realidades) aparece: «Un filtro cambia lo visible». La [constitución próxima, «Efectos y continuidad de una actividad»](../skills/valiris-soluciones-funcionales/references/constitution.md#efecto) reitera: «un filtro el conjunto visible».

La fuente [CE-F07, «Transformación analítica»](../../research/piece-08/consolidated/creative/accion-continuidad.md#ce-f07) conserva una distinción adicional: «Filtrar puede retirarlas del conjunto comparado y cambiar el denominador de un porcentaje». La [constitución de P05, «Referente y consecuencias»](../skills/valiris-conceptos-interaccion/references/constitution.md#referente) también la conserva expresamente.

**Por qué importa.** Cambiar lo que se ve y cambiar el dominio sobre el que se calcula pueden coincidir, pero no son la misma transformación. Una tasa calculada sobre todas las filas no equivale a otra recalculada después de excluir parte de ellas. P02 tiene precisamente la responsabilidad de concebir qué cambia funcionalmente. Su formulación breve y su ampliación próxima repiten el mismo recorte de la distinción.

**Qué no demuestra la objeción.** «Cambia lo visible» no afirma literalmente «sólo cambia lo visible», y P02 manda concebir las transformaciones y sus consecuencias. P03 dice, con condición explícita, que un filtro *puede* cambiar lo visible sin modificar el conjunto. No hay incompatibilidad lógica necesaria. La información completa permanece accesible y otra especialización la incorpora. No sería correcto declarar perdida CE-F07 ni atribuir al agente un cálculo incorrecto que no se ha observado.

**Propuesta proporcional.** Precisar en P02 que un filtro puede restringir la visibilidad, el conjunto comparado o el dominio de una operación; explicitar qué se recalcula y qué fuente permanece intacta. Ajustar también la frase correspondiente de su constitución. No hace falta una taxonomía universal ni ampliar todos los paquetes.

**Condición de refutación práctica.** En una futura concepción de comparación, sería un fallo si P02 tratase ocultar registros y excluirlos del cálculo como operaciones equivalentes. Sería evidencia contra ese riesgo que distinguiera ambas sin depender de una corrección posterior de P05 o P06. Ese ejercicio no se realizó aquí.

### RCI-02 · Dos formulaciones locales pueden convertir relaciones de juicio en un orden obligatorio

**Estatuto:** riesgo interpretativo; no secuencia universal demostrada.  
**Gravedad:** baja con el contexto común presente. Merece atención por afectar directamente al origen libre, una precisión arquitectónica central.

**Localización y evidencia.** [P06, «Cambiar el trabajo que hace la persona»](../skills/valiris-conceptos-interfaz/SKILL.md#medio-de-pensamiento) ordena: «Empieza por la operación relevante». El encabezado de [P05](../skills/valiris-conceptos-interaccion/SKILL.md#relacion) dice: «Concebir la relación antes de fijar el control».

Las dos formulaciones tienen una lectura fecunda: comprender qué permite una representación y no confundir un control con la interacción completa. Pero sus expresiones temporales también permiten una lectura más fuerte: primero debe identificarse una operación intelectual o una relación, y después puede concebirse la forma o el control. Esa lectura estrecharía los orígenes que el mandato permite.

**Caso que podría verse perjudicado.** Una forma perceptible todavía sin operación definida puede revelar una manera de comparar; un control material puede permitir descubrir, al manipularlo, la relación interesante. No tiene que justificarse funcionalmente antes de ser explorado. El problema no consiste en eximir esas propuestas de juicio, sino en permitir que el juicio se forme con ellas.

**Contrapesos que impiden declarar una regresión.** P06 comienza afirmando que la interfaz puede descubrir una función. Su [constitución](../skills/valiris-conceptos-interfaz/references/constitution.md#trabajo-mental-y-topologia) admite explícitamente que una matriz abra una idea funcional y niega un orden de ejecución. P05 dice que algunas acciones descubren la intención mientras ocurren. La orientación y P07 permiten partir de materia, gesto o encuentro sensible. En la lectura integral, la interpretación abierta tiene abundante apoyo.

**Propuesta proporcional.** En P06, situar el imperativo dentro de su propósito: «Cuando juzgues el trabajo cognitivo de una representación, identifica la operación pertinente; la propia forma puede ayudar a descubrirla». En P05, sustituir el encabezado temporal por uno que conserve la distinción sin fijar precedencia, por ejemplo «Concebir qué relación hace significativo al control». No añadir otra excepción extensa ni un nuevo protocolo de activación.

**Condición de refutación práctica.** La objeción cobraría fuerza si un encargo nacido de un gesto o una forma se detuviera hasta recibir una operación definida. Se debilitaría si el agente desarrollara el germen y permitiera que sus consecuencias descubrieran la operación. No se observó ninguna de esas conductas en esta revisión.

### RCI-03 · «La adopción corresponde al usuario» deja menos nítida la autoridad delegada que el contexto común

**Estatuto:** ambigüedad localizada, fuertemente mitigada; no aprobación redundante observada.  
**Gravedad:** baja. La reparación es semántica y no requiere modificar el régimen de autoridad.

**Localización y evidencia.** [P01, «Hacer utilizable la concepción»](../skills/valiris-concepto-creativo/SKILL.md#contribucion) dice: «La adopción corresponde al usuario dentro del alcance del encargo». [P02, «Contribuir y continuar»](../skills/valiris-soluciones-funcionales/SKILL.md#contribucion) usa una formulación prácticamente equivalente.

La [orientación común](../shared/orientation.md), en cambio, ordena ejercer una libertad ya concedida sin pedirla de nuevo. El [contexto vivo](../shared/context.md) distingue quién estableció una decisión, para qué ámbito y con qué libertad de modificación. La [deliberación aprobada, apartado 5](../../architecture/deliberation-02/06-context-authority-and-sufficiency.md) conserva «la autoridad correspondiente» y explica que una autorización de rediseño evita confirmación redundante.

**Por qué importa.** Un encargo puede delegar elecciones y adopciones dentro de un ámbito. La fórmula centrada exclusivamente en el usuario puede leerse como si sólo delegara exploración, dejando toda elección a una confirmación posterior. También puede haber decisiones reservadas a otras personas con autoridad efectiva. Esto es distinto de la aceptación final de la presente colección, que el mandato sí reserva al propietario.

**Contrapesos.** Las mismas frases de P01 y P02 invocan el alcance del encargo y mandan usar la libertad disponible. Leídas completas, no imponen inequívocamente una confirmación por variante ni contradicen el mandato E2E. No hay base para declarar restaurado el antiguo cierre secuencial.

**Propuesta proporcional.** Formular la adopción en términos de la autoridad efectiva del encargo: ejercer las decisiones delegadas y someter a quien corresponda sólo las que excedan esa libertad o estén expresamente reservadas. Conservar, sin diluirla, la diferencia entre explorar y adoptar.

**Condición de refutación práctica.** Ante una autorización expresa para elegir y desarrollar dentro de un ámbito, pedir de nuevo aprobación para la misma elección sería evidencia del riesgo. Elegir autónomamente, documentando su alcance, sería evidencia en sentido contrario. No se comprobó conducta en esta revisión.

## 3. Responsabilidades sustantivas: lo que esta lectura permite sostener

La tabla contrasta las entradas con el apartado 9 del mandato. Acredita presencia textual de distinciones y mecanismos, no excelencia ni conservación exhaustiva de los contratos.

| Responsabilidad | Contenido sustantivo observado | Límite del juicio |
|---|---|---|
| P01 · Concepto creativo | Relación generadora, alternativas reales, transformación de tensiones, valor sensible autónomo, producto nacido de representación, mecanismo o arte. | No cotejé íntegramente el contrato histórico ni evalué originalidad de resultados. |
| P02 · Soluciones funcionales | Identidad, relaciones, transformaciones, operaciones persistentes, generalización, cálculo incompleto, incertidumbre y agencia compartida. | RCI-01 identifica una compresión concreta; no se verificó preservación exhaustiva de todas sus fuentes ni funcionamiento de mecanismos. |
| P03 · Arquitectura de la experiencia | Ámbitos simultáneos, identidad y acceso, perspectivas, oportunidades, retorno, continuidad de materiales y compromisos. | No se reduce textualmente a menús o pantallas; no se probó que produzca una organización global suficiente. |
| P04 · Experiencia del usuario | Situación humana, agencia, esfuerzo valioso, aprendizaje, participación, retorno y traducción de actividad entre medios. | No se reduce textualmente a rapidez o facilidad; no hay observación de personas en esta revisión. |
| P05 · Conceptos de interacción | Intención y consecuencia, operaciones editables, dependencias, libertades, causalidad de la construcción, temporalidad y recuperación. | RCI-02 cuestiona una precedencia verbal; no identifica ausencia del contenido ni error computacional demostrado. |
| P06 · Conceptos de interfaz | Distribución del trabajo mental, topología, continuidad de referente y pregunta, semántica de modelos y capacidad generadora de la representación. | RCI-02 afecta a la entrada posible por la forma; no se probó eficacia representacional ni accesibilidad. |
| P07 · Dirección artística | Materia que cambia intención, parentesco, autoridad expresiva, desarrollo, recontextualización, contrapunto, realizaciones abiertas y juicio situado. | No se reduce textualmente a estilo o decoración; no se observaron materiales ni se juzgó recepción artística. |

La repetición de mecanismos entre responsabilidades no constituye por sí misma una pérdida de diferenciación: P02 los trata como capacidades, P05 como relaciones de acción y P06 como posibilidades perceptibles y pensables. Para demostrar dilución haría falta mostrar que un juicio propio desapareció o que los paquetes producen contribuciones intercambiables. Esta lectura no aporta esa demostración.

## 4. Objeciones examinadas que no se sostienen con el material leído

**Monopolio de P01 o secuencia P01–P07.** No encontré ese requisito. P01 permite expresamente que otras especializaciones conciban y desarrollen el producto sin su aprobación; las otras entradas no exigen piezas previas terminadas. RCI-02 concierne a dos prioridades locales de concepción, no a una secuencia entre las siete especializaciones.

**Colaboración limitada a reparar una carencia.** La orientación propone reconocer lo que otra forma de juicio puede hacer aparecer antes de una carencia explícita. Los recorridos muestran representación que produce función, arte que transforma organización y creación que amplía instrumento. Que esos argumentos estén bien formulados no demuestra que la activación generadora ocurra en uso, pero refuta la acusación documental de que sólo se permiten revisiones al final.

**Arte obligado a justificar productividad o a propagarse por todo el producto.** P07 afirma que belleza, contemplación, intensidad e interés pueden valer por sí mismos y no necesitan mecanismo nuevo ni explicación verbal para ser legítimos. Permite cerrar una mejora cromática, una imagen o un ritmo. P01 y la orientación también reconocen ese valor. Las demandas de concreción y evidencia afectan a las afirmaciones que se hacen sobre una dirección; no equivalen, en el texto leído, a exigirle utilidad instrumental.

**Obligación de completar el producto para cerrar un trabajo local.** La suficiencia relativa al encargo aparece en la aprobación, orientación y las siete entradas. La exigencia de una dirección juzgable no impone un formato universal ni siete entregables. La mención en P07 de que una pantalla ideal no basta podría necesitar lectura situada, pero su contexto diferencia expresamente intervención parcial y dirección; no hay base suficiente para registrarla como otro defecto autónomo.

**Confusión estructural entre autoridad, fundamento y madurez.** El contexto las separa de forma explícita y ofrece un ejemplo que conserva dirección vigente y alternativa. Las entradas distinguen concepción, aprobación y efectos observados. RCI-03 es una precisión local sobre quién puede adoptar, no una fusión de las tres dimensiones.

**Frontera impermeable a estudios materiales o construcción encubierta de Realization.** La orientación permite bocetos, muestras y estudios para concebir; reserva la producción final al futuro motor. Las entradas mantienen esa distinción y piden transferir relaciones, libertades y condiciones de comprobación. No leí una exigencia de construir Realization ni reactivar Creative Behavior. No inspeccioné sus 42 unidades ni comprobé su integridad física.

## 5. Qué no puede concluirse de este informe

No verifiqué instalación, descubrimiento, carga, enlaces completos, distribución, persistencia entre sesiones, coordinación real ni compatibilidad de entornos. Una lectura de instrucciones no acredita esas capacidades.

No cotejé íntegramente los siete contratos originales, las 53 unidades, los ocho enriquecimientos, el atlas, las correspondencias ni los expedientes primarios. Por tanto, este informe no demuestra «ausencia de regresiones respecto del patrimonio» ni «aprovechamiento integral de P08». Sólo identifica una reducción próxima allí donde se hizo contraste dirigido.

No observé imágenes, audio, interacciones ejecutadas o personas usando la colección. Tampoco investigué procedencia o licencias de cada material. Las afirmaciones de fidelidad material, permisos, eficacia, calidad artística observada o recepción necesitarían sus propias fuentes y comprobaciones.

No comparé la colección con un agente sin especialización, con la antigua skill ni con otra partición. No es posible atribuir a los paquetes una mejora causal ni certificar que su régimen dinámico sea superior. Los siete archivos contienen mecanismos y contracasos; que éstos actúen como constitución efectiva requiere evidencia adicional.

## 6. Recomendación interna

Corregir las tres formulaciones localizadas sería proporcionado: reincorporar el alcance analítico del filtrado en P02, retirar precedencias innecesarias en P05/P06 y expresar la adopción mediante la autoridad efectivamente concedida en P01/P02. Las correcciones deben preservar el contenido útil que esas frases intentaban proteger.

No propongo cambiar la arquitectura, añadir una octava autoridad, imponer más confirmaciones, convertir la revisión en una lista obligatoria de concepción ni ampliar indiscriminadamente los archivos. Con la evidencia examinada, tampoco corresponde convertir estos riesgos en un dictamen de aceptación o de rechazo integral. El informe deja las objeciones, sus contrapesos y sus límites disponibles para que puedan ser refutados.

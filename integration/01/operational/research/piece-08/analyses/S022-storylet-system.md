# S022 — Storylets: concebir una experiencia por oportunidades que transforman lo posible

Fecha de estudio: 2026-12-02. Descubrimiento nuevo **D046**, fuera del inventario histórico de 790 rutas. Estado: **estudio documental completo de la unidad delimitada**, con cuatro textos propios, README contextual y equivalencia estática de su paquete. La colección contiene otras 27 skills que no quedan cubiertas por este cierre. No se instaló ni ejecutó la skill, su distribución o un sistema narrativo; los casos de transferencia son elaboraciones conceptuales hipotéticas.

## 1. Identidad, versión y cobertura

Repositorio canónico: `Stanestane/narrative-design-skills`. Unidad: [skills/design-storylet-system](https://github.com/Stanestane/narrative-design-skills/tree/ca3c0f7f2854b59e9ffac6dc5674ca15f166aa57/skills/design-storylet-system). Commit `ca3c0f7f2854b59e9ffac6dc5674ca15f166aa57`, fecha 2026-09-01; árbol recursivo `78b4189063aab04bc4a1f90d787feb20c54dc3aa`, 203 entradas y 28 rutas `SKILL.md`, sin truncamiento. No hay antecedente de esta unidad en las 20 S / 96 K de la base anterior.

La identidad de publicación verificable es la cuenta del repositorio. Los archivos estudiados no atribuyen el método a una fuente histórica concreta. **No se encontró LICENSE, NOTICE ni COPYING en el árbol**; la consulta de `LICENSE` devolvió 404. El README tampoco concede una licencia. Esto permite el análisis documental, pero no fundamenta reutilizar literalmente instrucciones o distribuir el paquete dentro de VALIRIS. Solo se conserva síntesis crítica propia y enlaces fijados.

| Archivo, relativo a la raíz | Blob | Cobertura y función |
|---|---|---|
| `skills/design-storylet-system/SKILL.md` | `323bf254fb5b199a3001ed118f19228a5399126e` | Íntegro, 4.099 bytes: activación, lógica, procedimiento, salida y límites declarados. |
| `skills/design-storylet-system/agents/openai.yaml` | `2828d1d8c669bd143b564d0672cf83e1f5eeee50` | Íntegro, 311 bytes: presentación y prompt de activación; no incorpora otra técnica. |
| `skills/design-storylet-system/references/storylet-template.md` | `f168b63f61b743ca6214299e67a67ece628f8bbd` | Íntegro, 333 bytes: plantilla de una situación, resolución, memoria y recursos. |
| `skills/design-storylet-system/references/pool-health-tests.md` | `12f0d1d52d279849db52565194bf3ab4fb0a5e95` | Íntegro, 635 bytes: preguntas para examinar cobertura, repetición y consecuencias. Son propuestas de comprobación, no resultados. |
| `README.md` | `bcba0848241562ae09162ab3edb10ef1e88bda02` | Íntegro, 5.638 bytes: contexto de la colección, convenciones y recorridos sugeridos; no vuelve obligatorias las demás unidades. |
| `packages/design-storylet-system.skill` | `ec105a92179211518d0230ca57b5b4f8531cbf91` | 3.324 bytes. ZIP recuperado como base64 e inspeccionado estáticamente; sus cuatro entradas coinciden byte a byte con los cuatro archivos de la unidad. |

El intento inicial de obtener el paquete con lectura de blob textual falló por decodificación UTF-8. La lectura del archivo en base64 permitió comprobarlo sin instalación: código propio abrió el contenedor en memoria y calculó los blobs Git de cada entrada. No se ejecutó código ajeno. Las cuatro copias equivalentes no aumentan el número de fuentes ni demuestran consistencia en ejecución.

No hay scripts, imágenes, casos narrativos completos, simulaciones ejecutables o resultados de evaluaciones dentro de esta unidad. Los pequeños ejemplos de variables del principal ilustran notación, no una experiencia evaluada. Los textos externos y hermanos citados más adelante son contexto separado, no dependencias omitidas.

## 2. Reconstrucción del mecanismo y naturaleza de la aportación

La fuente diseña un conjunto de situaciones escritas cuya disponibilidad depende de estados y cuya resolución modifica las condiciones de encuentros posteriores. Distingue condiciones de entrada, exclusiones, preferencia de selección, repetición y memoria. Produce un modelo, una tabla de situaciones y preguntas de cobertura; no genera por sí misma evidencia sobre la experiencia. Recomienda examinar estados representativos y reservar el orden deliberado cuando el propósito lo requiera. La reconstrucción procede de `Storylet Anatomy`, `Eligibility Design`, `Selection Strategies`, `Interactive Procedure` y los dos recursos.

El potencial generador para VALIRIS es una **operación sobre la arquitectura**: concebir qué encuentros o actividades pueden aparecer juntos, hacerse posibles o dejar de tener sentido según lo ocurrido. No basta con vestir un recorrido predeterminado de escenas. Tampoco es necesario convertir el producto en juego. Una situación puede ser una oportunidad de comparar, negociar, escuchar de nuevo, construir algo conjuntamente o revisar una interpretación.

La diferencia se vuelve concreta al preguntar por el efecto de resolver una situación. ¿Solo cambia una etiqueta de completado? ¿O cambia qué relaciones pueden explorarse, quién puede participar y qué trabajo tiene sentido después? Esta última pregunta abre una familia de organizaciones posibles. No demuestra que esa familia resulte mejor para un caso determinado.

### Tres decisiones que conviene separar

En una transferencia a herramientas reales, hay que distinguir **lo que resulta posible**, **lo que se ofrece en un momento** y **lo que la persona elige hacer**. Son decisiones distintas, aunque una implementación pueda condensarlas. Una oportunidad puede estar disponible y no ser destacada; una sugerencia destacada no tiene por qué ejecutarse; un requisito incumplido no equivale a una preferencia editorial.

Esta distinción es elaboración crítica propia a partir de la separación entre condiciones y selección. Evita trasladar sin examen la lógica de un director narrativo a un producto de trabajo. Si una persona necesita buscar, inspeccionar alternativas o cuestionar una condición, una selección opaca puede reducir su control. La coherencia narrativa no justifica ocultar una causa funcional relevante.

### La temporalidad se puede construir mediante retornos

Otra transformación posible consiste en hacer que un retorno tenga un contenido distinto porque existe memoria pertinente. No exige más páginas, una racha ni un nivel superior. Puede conservar el mismo lugar, objeto o relación y cambiar lo que allí se pregunta o se puede hacer. La condición importante es que algo material haya cambiado: una observación, un compromiso, una interpretación o una capacidad disponible. El simple paso del tiempo no obliga a fabricar una novedad.

Estas dos operaciones —recombinación de oportunidades y retorno que recuerda— son el núcleo retenido. El repertorio de selección, las cantidades de repeticiones sugeridas y las tablas pertenecen a la implementación estudiada; no se convierten en procedimiento de VALIRIS.

## 3. Contraste de contexto y crítica

### Qué aporta el antecedente profesional y qué no prueba

Se leyó el cuerpo del ensayo de Emily Short [Storylets: You Want Them](https://emshort.blog/2019/11/29/storylets-you-want-them/), fechado 2019-11-29. No se estudiaron íntegramente sus comentarios, todos sus enlaces ni sus diagramas. Short presenta las unidades con condiciones y efectos como un sustrato capaz de sostener organizaciones diferentes, incluidas estructuras bastante convencionales; la selección no queda determinada por la definición mínima. Este contraste impide identificar automáticamente «usar storylets» con «crear una arquitectura novedosa». No se ha demostrado una relación de copia o atribución entre el ensayo y el repositorio. Tampoco constituyen dos pruebas independientes de eficacia creativa.

### No confundir estados disponibles con un mundo observado por completo

En ficción, un autor puede decidir qué es verdad en el mundo. En una aplicación real, una fotografía añadida no prueba una observación correcta, una lectura registrada no prueba comprensión y una falta de respuesta no prueba desacuerdo. Concebir situaciones exige conservar estas diferencias. La incertidumbre puede abrir una ocasión para preguntar o contrastar, sin transformarse en un dato cierto que cierre otras opciones.

Este límite conecta con S003-K05 y con el estudio separado de estados de información de la misma colección. No añade una nueva K sobre honestidad de estados: ya existe patrimonio para ello. Sí cambia cómo debe interpretarse la elegibilidad en los ejemplos propios.

### La selección puede convertirse en una política de poder

Priorizar una oportunidad determina qué recibe atención. En colaboración, puede favorecer a quien aporta más datos, participa antes o dispone de más tiempo. Una selección aparentemente neutral podría relegar indefinidamente una aportación minoritaria. El examen de cobertura es útil para descubrir esa posibilidad, pero contar opciones no demuestra una distribución justa ni una experiencia valiosa.

La crítica no prescribe mostrar todo simultáneamente. Puede haber un foco legítimo, una secuencia por seguridad o permisos reales. Lo que exige es explicar por qué una restricción existe y qué agencia preserva. Tampoco una vía alternativa puede eludir consentimiento o autorización de otro participante.

### Un vacío puede ser correcto

Que no exista una actividad pertinente ahora no siempre es un fallo. Un archivo puede esperar una aportación; una reflexión puede estar terminada; una colaboración puede requerir respuesta humana. Inventar una actividad de relleno para mantener un flujo constante convierte la disponibilidad en una obligación de consumo. El criterio transferible es que la ausencia sea comprensible y fiel al propósito, no que siempre aparezca otra cosa.

### El coste no desaparece: cambia de forma

Una colección de situaciones reutilizables puede evitar duplicar recorridos completos, pero introduce combinaciones de condiciones, memoria, prioridad y participantes. Dos unidades plausibles por separado pueden contradecirse juntas. El contenido puede seguir siendo válido y, aun así, llegar en un momento impropio. Por ello, se conserva la pregunta por situaciones simultáneas y consecuencias cruzadas; no se presume una reducción neta del coste de autoría o verificación.

La fuente hermana `design-foldback-branching` sirve de contraste: permite mantener un recorrido común y reservar divergencias donde importan, conservando consecuencias al reunirse. Es otra posibilidad arquitectónica, no una etapa obligatoria del sistema de storylets. Sus cuatro textos se leyeron; el paquete no se examinó y no se declara un estudio completo separado. Su relación con continuidad y estados de S018 resulta amplia; por ahora queda como **D052, contexto estudiado, sin nueva S ni K propia**.

## 4. Conocimiento candidato

Las dos formulaciones siguientes son síntesis críticas originales. Los ejemplos no se han implementado ni probado. Su función es hacer examinable una decisión creativa, no simular evidencia de aceptación, facilidad o eficacia.

### S022-K01 — Componer la arquitectura con oportunidades cuya resolución cambia lo que se puede hacer después

**Escenario y problema.** Una actividad admite distintos puntos de entrada y depende de aportaciones, materiales o relaciones que no llegan en un orden fijo. Diseñarla como una escalera de páginas obliga a decidir prematuramente cuál es el siguiente paso de todas las personas. Mostrar una lista inmóvil de funciones tampoco expresa cómo cada aportación transforma el trabajo posible.

**Mecanismo.** Concebir situaciones con propósito propio, condiciones comprensibles y efectos sobre otras oportunidades. Mantener separadas disponibilidad, sugerencia y elección. Las unidades se recombinan desde el estado del trabajo, sin exigir que cada una dependa de la visita a una pantalla anterior. La decisión creativa no es qué regla programar, sino qué relación entre actividades podría producir valor y qué autonomía debe conservarse.

**Elaboración hipotética: archivo vecinal de sonidos.** Una asociación reúne testimonios sobre lugares que han cambiado. La propuesta inicial consiste en «subir audio → describir → clasificar → publicar». Esta secuencia permite archivar, pero trata cada contribución como una pieza aislada.

Una alternativa sería organizar oportunidades de trabajo. Si existen dos grabaciones del mismo lugar en momentos distintos y autorización de escucha, aparece la posibilidad de establecer una comparación. Si sus descripciones discrepan, se hace posible una sesión de contraste sin declarar cuál es verdadera. Si varias personas aceptan colaborar, pueden preparar una escucha conjunta; si una autorización se retira, cambia lo que puede compartirse. Resolver una comparación podría dejar una relación temporal y una pregunta pendiente que habiliten otra contribución.

Aquí la función nueva es **trabajar sobre relaciones emergentes entre contribuciones**. El archivo, la comparación y la conversación pueden iniciarse en órdenes distintos; siguen siendo reconocibles y accesibles. No se exige que el sistema escoja por la persona ni que oculte el catálogo. Las condiciones también podrían comunicarse en lenguaje ordinario, sin interfaz de juego.

**Contraste exigente.** Una galería que ordena tarjetas por una etiqueta y muestra «completado» no realiza esta transformación: el trabajo posible permanece igual. Tampoco basta una recomendación automática de «otro audio parecido» si escuchar no modifica ninguna relación útil. En sentido opuesto, bloquear el archivo hasta que alguien complete una comparación introduciría una obligación ajena a la promesa.

**Condiciones y límites.** Tiene sentido cuando existe valor en combinar situaciones y conservar sus efectos. Puede ser excesivo para una consulta puntual o un trámite cuyo orden viene impuesto por dependencias reales. Requiere causas legibles, tratamiento de incertidumbre y consentimiento, vías de recuperación y una decisión sobre qué oportunidades pueden coexistir. No presupone inferir sentimientos, intereses privados o conocimientos mentales a partir del comportamiento.

**Delta frente a 96 K y R01–R04.** S018-K01/K03 explica causalidad y continuidad; S019-K02/K03 sitúa relaciones y acciones; S003-K01 vincula decisión y consecuencia. Esta formulación los usa para **generar una organización por oportunidades recombinables**, no solo para comprobar un flujo ya propuesto. R04 aporta reconstrucción funcional y R02 transferencia de estructura, pero no suministran por sí mismos esta forma concreta de composición. La novedad queda en esa especialización; estados, agencia y causalidad no se vuelven a contar como descubrimientos.

**Destino.** Creative P02 cuando cambia el mecanismo de valor; P03 para organización y accesibilidad conceptual de oportunidades; P04 para continuidad y comprensión; P05 solo al desarrollar posteriormente cómo actuar y percibir sus efectos. Realization tendría que resolver reglas, concurrencia, memoria y comprobaciones si la dirección se adoptara. Fuentes: principal, anatomía y procedimiento; plantilla de efectos y seguimientos; recurso de cobertura y consecuencia. La transferencia al archivo es propia.

### S022-K02 — Hacer del retorno una transformación de significado o de capacidad mediante memoria pertinente

**Escenario y problema.** Una experiencia se utiliza a lo largo del tiempo y obtiene valor de volver a lo conocido. Un modelo de progreso basado únicamente en consumir contenidos nuevos puede perder esa cualidad; repetir exactamente la misma situación tampoco aprovecha lo aprendido o cambiado.

**Mecanismo.** Mantener reconocible una situación y permitir que una memoria relevante cambie la relación con ella: qué se compara, qué pregunta puede formularse, qué compromiso se revisa o qué acción ahora tiene sentido. La memoria conserva antecedentes sin convertirlos en una interpretación única. El retorno no equivale a un nivel superior ni tiene por qué ocurrir por calendario.

**Elaboración hipotética: cuaderno de observación de un jardín compartido.** La primera visita a un lugar permite dejar una descripción y una duda: «parece que aquí el suelo tarda más en secarse». Una segunda visita, después de una lluvia y con otra observación disponible, podría invitar a contrastar ambas situaciones desde ese mismo lugar. No se afirma que la primera hipótesis fuese correcta. Si la persona la rectifica, el retorno posterior puede mostrar la historia de la interpretación y permitir diseñar una observación que distinga explicaciones alternativas.

El cambio creativo consiste en concebir el jardín como **lugares a los que se vuelve con preguntas transformadas**, en lugar de una colección de fichas terminadas o una secuencia de lecciones. Podría conservarse una etapa contemplativa sin registrar nada; la memoria no obliga a medir o producir siempre. La nueva posibilidad deriva de una relación temporal entre experiencias, no de añadir una notificación.

**Contraste exigente.** Repetir «vuelve mañana» con un contador de días no cambia el significado de la visita. Sustituir cada retorno por un dato curioso aleatorio tampoco utiliza la memoria pertinente. Por otro lado, un relato cerrado que necesita una revelación irreversible puede perder fuerza si se fuerza una repetición adaptativa. Y conservar una interpretación errónea como identidad definitiva del usuario convertiría la memoria en fijación.

**Condiciones y límites.** La persona debe poder reconocer qué antecedente explica el retorno, corregirlo y decidir cuándo revisitar. El sistema no sabe que ha aprendido, cambiado de opinión o sentido algo salvo evidencia apropiada o declaración de la persona. Puede ser necesario olvidar, dejar descansar o cerrar una relación; recordar más no siempre genera más valor. Una actividad que ya cumplió su propósito no necesita recurrencia.

**Delta frente a 96 K y R01–R04.** S018-K03 y S019-K01 conservan estado e identidad; S003-K02 y S016-K02 preservan recuperación. Esta K usa esa continuidad para concebir **una experiencia cuyo valor nace de reencontrar algo bajo condiciones transformadas**, incluso sin deshacer nada. No es otra definición de historial ni una invitación genérica a considerar el tiempo. Puede existir una arquitectura de oportunidades de una sola ocasión —K01— sin este retorno; y puede haber retornos significativos dentro de una arquitectura estable sin un gran conjunto de situaciones.

**Destino.** Creative P03/P04: organización temporal y significado del regreso; P02 si de ello nace un mecanismo funcional; P05 para decidir más adelante cómo se hace perceptible y operable. Realization: persistencia, versiones, modificación o retirada de memoria y estados de ausencia, una vez acordado el concepto. Fuentes: recurrencia y memoria del principal, plantilla y preguntas de repetición, obsolescencia y consecuencia. La interpretación del jardín es propia.

## 5. Conclusión y límites de continuidad

Se retienen **dos K candidatas** para ampliar la concepción de arquitecturas y temporalidades no lineales. No se conserva una receta de selección automática, una exigencia de entretenimiento continuo, una lógica de recompensa ni una plantilla universal de narrativa. Tampoco se importa la colección como método coordinado del motor.

La unidad ha quedado cubierta en su perímetro real; no hay archivos pertinentes pendientes en S022. El paquete es una distribución equivalente y los otros métodos del repositorio siguen teniendo sus propios estados de estudio. El contraste profesional de Short es parcial en medios y enlaces; D052 no tiene aún su distribución examinada. No se atribuye a esas lecturas el cierre de un corpus mayor.

P01–P07 permanecen intactas. Las dos elaboraciones sirven para deliberar sobre conocimiento especializado; no son contratos, implementaciones ni resultados experimentales. El estudio complementario [C001 — Interacción instrumental](../complementary/C001-instrumental-interaction.md) explora otra vía generadora —operaciones, instrumentos y estados provisionales— sin confundirla con evidencia de esta skill.

# Ejercicios conceptuales de funcionamiento

**Simulaciones argumentadas; no experimentos ni productos validados.** Los ejemplos son concepciones hipotéticas propias. Sirven para revelar qué hace cada arquitectura, qué puede perder y qué exigiría revisar. No se han ejecutado agentes con estas configuraciones ni se han producido aplicaciones.

## Condiciones de comparación

Se comparan A — siete responsabilidades, B — cuatro campos integrados y C — cuatro dominios intelectuales con responsabilidad global explícita. Todas disponen del mismo patrimonio y respetan las mismas decisiones confirmadas. Cuando se plantea una capacidad que cambia esas decisiones, se describe como hipótesis de reconsideración. La simulación no permite saltarse las entradas de los contratos.

No se evalúa el número de intervenciones como indicador de calidad. Importa qué relación descubre cada configuración, cómo la desarrolla y qué pérdida podría introducir.

## 1. Reutilización de materiales de escenografía

### Situación

Talleres y pequeñas compañías quieren encontrar un uso para materiales que quedarán libres al desmontar una obra. Una lista de objetos disponibles llega tarde para quien necesita planificar otra construcción. También puede contener materiales cuya condición o disponibilidad final no se conocen todavía.

### Qué relación podría transformar el producto

El concepto puede pasar de publicar existencias a **hacer encontrables posibilidades futuras de reutilización**, distinguiendo previsión, propuesta de cesión y disponibilidad efectiva. F14 ayuda a preguntar qué hechos ya ocurren —plan de desmontaje, relación de custodia, mediciones— y qué nueva función pueden sostener. F29 impide que una previsión se vuelva hecho. F36 permite una propuesta donde transporte, fecha y preparación tienen valor conjunto.

La capacidad nueva no nace de agregar «reservas». Depende de concebir qué información permite explorar un uso, quién puede comprometer qué y cómo un cambio de previsión afecta a quienes planifican. P02 tiene que cubrir descubrimiento, puesta en relación, acuerdo y entrega, incluida la posibilidad de que una cesión no llegue a realizarse. P03 puede organizar alrededor de proyectos futuros y materiales; P04 debe evitar que explorar equivalga a asumir trabajo. Fuentes: [F12–F16](../../research/piece-08/consolidated/creative/transformacion-funcional.md), [F29](../../research/piece-08/consolidated/creative/incertidumbre-decisiones.md#ce-f29), [F36](../../research/piece-08/consolidated/creative/creacion-compartida.md#ce-f36).

| Arquitectura | Funcionamiento plausible | Pérdida que esta situación puede revelar |
|---|---|---|
| A | P01 juzga si la anticipación mejora la promesa; P02 desarrolla qué hechos y compromisos la sostienen. P03/P04 profundizan la experiencia cuando corresponde. El conocimiento de acuerdos e incertidumbre está disponible desde la primera hipótesis. | Si P01 formula «mercado de materiales» y sólo P02 descubre la oportunidad, puede anclar demasiado pronto el concepto. Tiene que poder presentar su reconsideración. |
| B | Concepción de producto reúne promesa y mecanismo; organización/experiencia desarrolla cómo se explora antes de comprometerse. | La proximidad al mecanismo puede hacer descartar una promesa mejor por falta de un dato convencional, o aceptar una promesa basada en información inexistente. |
| C | Actividad compartida y representación/conocimiento distinguen previsión y compromiso; el agente principal compone una promesa de producto. | Los dominios pueden elaborar estados complejos sin hacerse responsables de que alguien encuentre realmente un material adecuado. |

### Lo que obliga a reconsiderar la recomendación

Si A necesita reabrir continuamente P01 porque sólo al entrar P02 aparecen las capacidades interesantes, B tendría una ventaja concreta. Si los materiales son pocos y ya existe una relación directa entre talleres, una lista con contacto y fecha puede ser mejor. La arquitectura debe reconocer esa suficiencia sin imponer negociación estructurada.

## 2. Un instrumento para componer ensayos visuales

### Situación

Una autora combina imágenes, texto y voz. Quiere cambiar la aparición de una imagen para que responda a una frase, conservando algunas decisiones locales que tienen valor expresivo. No pretende programar todo el montaje.

### Qué relación podría transformar el producto

F26 permite partir del resultado deseado y examinar causas editables. La coincidencia puede obtenerse cambiando el inicio, la duración del fragmento precedente del que dependa ese inicio o una regla de distribución, con consecuencias distintas. F23 conserva operaciones y excepciones. F28 permite seguir examinando lo calculable cuando falta decidir una transición; no autoriza a inventar su duración ni a ejecutar efectos externos.

P02 concibe la capacidad y sus límites. P05 establece cómo la intención se expresa y cómo se comparan transformaciones. P06 hace reconocibles alcance y consecuencias. P07 juzga que dos alineaciones iguales en un fotograma pueden producir ritmos y relaciones diferentes. EN05 protege una decisión singular frente a su generalización automática como plantilla. Fuentes: [F23–F28](../../research/piece-08/consolidated/creative/operaciones-construcciones.md), [A06](../../research/piece-08/consolidated/creative/lenguaje-composicion.md#ce-a06), [EN03/EN05](../../research/piece-08/35-intellectual-enrichments.md).

| Arquitectura | Funcionamiento plausible | Pérdida que esta situación puede revelar |
|---|---|---|
| A | La relación «resultado deseado / causas posibles / excepción expresiva» se conserva en el contexto. Cada especialización desarrolla su juicio cuando dispone de entradas; una dificultad representacional o material puede justificar reconsideración. | Una frontera rígida P02→P05→P06 puede hacer que se prometa una capacidad antes de concebir cómo se entiende. El acceso temprano al conocimiento ayuda, pero puede no sustituir un estudio exploratorio. |
| B | El campo representación/interacción concibe conjuntamente cómo se expresa y compara el cambio; el campo de producto mantiene la prestación; arte juzga el desarrollo sensible. | Puede privilegiar la manipulación visible y perder alternativas simbólicas, numéricas o temporales que conservan mejor precisión y expresión. |
| C | El dominio computacional puede revelar la posibilidad de editar desde el resultado; representación y arte la transforman en medio de creación. | Puede prometer una inversión general desde cualquier imagen o convertir la autora en programadora de herramientas porque el dominio dispone de esa capacidad. |

### Lo que obliga a reconsiderar la recomendación

Éste es un caso favorable a B y C. Si la representación hace nacer el mecanismo, una colección que sólo la consulte al final perdería invención. A necesita mostrar que sus accesos y la reconsideración preservan esa posibilidad. Para un recorte único con inicio conocido, un control directo convencional puede ser excelente: no se necesita persistir una red de operaciones.

## 3. Examinar explicaciones antes de decidir sobre recursos

### Situación

Un grupo estudia escenarios hipotéticos de abastecimiento de agua. Tiene observaciones parciales, varias explicaciones y valores distintos sobre qué proteger. La aplicación todavía no tiene autoridad para asignar recursos ni dispone de datos suficientes para atribuir probabilidades a todos los escenarios.

### Qué relación podría transformar el producto

F19 permite que el medio asuma trabajo de comparación; F31 hace examinables supuestos; F32 conserva situaciones conjuntas y diferencia condicionar de intervenir; F33 permite observar dónde una decisión resiste o cambia frente a familias de explicaciones. EN06 añade qué papel se concede al instrumento en la práctica común.

P06 podría concebir una representación que muestre qué preferencia cambia al variar la explicación, sin colapsarlo todo en una media. P02 necesita definir si la capacidad sirve para explorar, recomendar o asignar. P04 conserva la posibilidad de desacuerdo razonado. La dirección artística puede desarrollar claridad y carácter sin ofrecer señales de certeza no sustentada. No se proporciona aquí asesoramiento real sobre agua ni cálculos del mundo.

Fuentes: [F19–F22](../../research/piece-08/consolidated/creative/representaciones-razonamiento.md), [F29–F33](../../research/piece-08/consolidated/creative/incertidumbre-decisiones.md), [F35](../../research/piece-08/consolidated/creative/creacion-compartida.md#ce-f35), [EN06](../../research/piece-08/35-intellectual-enrichments.md).

| Arquitectura | Funcionamiento plausible | Pérdida que esta situación puede revelar |
|---|---|---|
| A | P02/P04 conservan propósito y autoridad; P06 distingue operaciones de razonamiento y estatutos; P05 concibe acciones sólo cuando aportan capacidad real. | Si interfaz se interpreta como apariencia, la naturaleza de los modelos queda fijada sin preguntar qué comparación necesita el grupo. |
| B | Representación/interacción desarrolla el instrumento y organización/experiencia su papel en la deliberación. | Puede añadir controles para demostrar interactividad cuando una tabla que exterioriza diferencias resulta más comprensible. |
| C | Representación/conocimiento lleva el descubrimiento; actividad compartida cuestiona la autoridad de la recomendación. | Puede quedarse en un laboratorio epistemológico que exige al grupo conocimientos o trabajo incompatibles con su situación. |

### Lo que obliga a reconsiderar la recomendación

La representación puede ser la capacidad central, no el último modo de mostrar resultados. Una comparación estática que mantenga los supuestos y diferencias puede ser una solución más fuerte que un simulador. Si la arquitectura premia complejidad porque P08 dispone de modelos y escenarios, falla en autonomía y pertinencia.

## 4. Propuestas de uso de un taller cooperativo

### Situación

Varias personas comparten máquinas, preparación y horarios. Un cambio de horario puede liberar una máquina y exigir a otra persona llegar antes. Una propuesta puede ser compatible en el calendario y aun así no haber sido asumida.

### Qué relación podría transformar el producto

F24 permite que ciertas relaciones actúen durante la manipulación. F34 diferencia referencia común de mera visualización compartida. F36 conserva propuestas cuyo valor depende de un conjunto; F37 permite consecuencias acordadas sin unanimidad de previsiones. EN02 une exploración computacional y compromiso situado.

P02 concibe propuesta y aceptación con alcance. P03 mantiene un objeto común accesible desde recursos y personas. P04 desarrolla cómo comprender, responder, disentir o salir sin que cada actividad se vuelva negociación formal. P05 hace que mover un bloque explore una versión y que la acción de asumir una consecuencia se refiera a su objeto correcto. P06 muestra dependencias pertinentes.

Fuentes: [F24](../../research/piece-08/consolidated/creative/operaciones-construcciones.md#ce-f24), [F34–F38](../../research/piece-08/consolidated/creative/creacion-compartida.md), [EN02](../../research/piece-08/35-intellectual-enrichments.md).

| Arquitectura | Funcionamiento plausible | Pérdida que esta situación puede revelar |
|---|---|---|
| A | Las especializaciones comparten la misma propuesta y sus consecuencias. Un cambio se revisa desde los juicios afectados, conservando el resto del producto. | Cada entregable puede usar «aceptado» con un significado distinto si sólo se intercambian resúmenes. |
| B | Organización/experiencia puede mantener próxima la práctica humana; representación/interacción expresa las diferencias del compromiso. | La interfaz puede convertir una relación social en estado administrativo por la comodidad del campo integrado. |
| C | Actividad compartida puede cambiar el centro del producto: de ocupación de recursos a propuestas de cooperación. | La especialización social puede formalizar excesivamente acuerdos cotidianos o trasladar mantenimiento a una comunidad que no lo desea. |

### Lo que obliga a reconsiderar la recomendación

Una actualización técnica no acredita comprensión; comprender no equivale a apoyar; apoyar no equivale a comprometerse. Si el lenguaje común del contexto pierde esas diferencias, aumentar el número de agentes no repara el fallo. Si una pareja usa una sola máquina y acuerda por conversación, un calendario sencillo puede bastar.

## 5. Un archivo artístico de cartas y voces

### Situación

Un archivo permite encontrarse con cartas, fotografías y voces. Interesa que una visita breve tenga valor propio y que regresar pueda revelar otra relación sin exigir nuevo contenido ni completar un itinerario.

### Qué relación podría transformar el producto

F18 y EN01 permiten continuidad que transforma lectura. A06 conserva desarrollo, recontextualización y contrapunto. A07 y EN04 distinguen autoría de un campo abierto, elegibilidad de encuentros y calidad compositiva. A08/EN08 separan información, interpretación y lo que cambia al pasar entre texto, imagen y sonido.

Una posibilidad es que una frase permanezca mientras su relación con una fotografía cambia. Otra es una secuencia fija cuidadosamente compuesta. P03 y P04 tienen que preservar visita breve, retorno y orientación. P07 necesita juzgar manifestaciones suficientes para elegir entre apertura y forma fija. La independencia artística permite concluir que añadir voces debilita una presencia.

Los casos de Kentridge, Matisse y LeWitt ofrecen preguntas sobre operaciones, recuperación de elementos y reglas; no proporcionan un estilo a copiar. La lectura documental del atlas no acredita nueva experiencia auditiva o temporal. Fuentes: [tiempo y memoria](../../research/piece-08/consolidated/creative/tiempo-memoria.md), [composición](../../research/piece-08/consolidated/creative/lenguaje-composicion.md), [expresión](../../research/piece-08/consolidated/creative/expresion-significado.md), [atlas](../../research/piece-08/consolidated/creative/atlas-materiales.md), [EN01/04/07/08](../../research/piece-08/35-intellectual-enrichments.md).

| Arquitectura | Funcionamiento plausible | Pérdida que esta situación puede revelar |
|---|---|---|
| A | Conocimiento artístico enriquece P01/P03 desde el inicio. P07 desarrolla y juzga la visión, y puede justificar revisar organización confirmada si una manifestación abre otra posibilidad. | Si el ejercicio material especializado llega siempre tarde, el arte puede quedar encerrado en una organización ya empobrecedora. La consulta temprana propuesta requiere deliberación explícita de alcance. |
| B | Organización/experiencia concibe juntos visita y retorno; arte conserva su juicio propio. | Puede reducir la apertura a un recorrido eficiente o tratar toda espera y silencio como fricción. |
| C | El dominio artístico puede originar el producto y relacionarse con memoria y representación. | Puede construir una obra expresiva que no permite recuperar procedencia o reconocer qué pertenece al documento y qué es interpretación. |

### Lo que obliga a reconsiderar la recomendación

Éste es un caso donde C puede ser superior. A debe demostrar que la dirección artística no se añade como capa final y que el contexto no congela una organización contra descubrimientos sensibles. El campo generativo no es obligatorio: una única secuencia o una carta aislada pueden tener más fuerza.

## 6. Una consulta sencilla de horarios y procedencia

### Situación

Un pequeño espacio cultural ya tiene confirmadas su función y su dirección. Necesita mostrar horarios de salas y la fecha de su última actualización. No requiere negociación, simulación ni inventar un lenguaje artístico nuevo.

### Funcionamiento proporcional

En A puede bastar P06 con el contexto vigente y F19/F21 si la disposición requiere comparar salas; P05 interviene sólo si hay una acción relevante. En B actúa representación/interacción manteniendo la parte de interacción inactiva si no hace falta. En C el agente puede resolverlo sin convocar una investigación de dominios; el recurso representacional basta si añade claridad.

Una tabla o lista clara puede satisfacer el encargo. Añadir operaciones persistentes, un sistema de propuestas, topologías intercambiables o una obra temporal sería complejidad injustificada. La elección simple no es una excepción que la arquitectura deba disculpar.

Este caso examina también uso parcial y continuidad: ninguna alternativa debería reconstruir P01–P07 ni solicitar otra aprobación global por un cambio local compatible. Si falta un hecho importante —por ejemplo, qué significa «actualizado»— se aclara esa cuestión, sin fabricar toda una metodología.

## 7. Lo aprendido en estas simulaciones

Las simulaciones no eligen una ganadora mediante puntuación. Hacen visibles condiciones que una futura prueba debe poder encontrar:

1. A conserva responsabilidad clara, pero puede descubrir tarde una oportunidad que nace en otra disciplina.
2. B puede reducir pérdidas en relaciones estrechas, pero debe mantener el juicio menos visible dentro de cada campo.
3. C puede originar productos desde conocimiento profundo, pero exige una fuerte responsabilidad de concepción global y capacidad de renunciar a lo que sabe hacer.
4. El mismo patrimonio puede justificar una construcción compleja o una solución sencilla. Su riqueza no predetermina la del producto.
5. Las tres fracasan si confunden contenido disponible con pertinencia, una representación con verdad o una regla cumplida con calidad artística.

La recomendación de A permanece razonada, con B como comparación prioritaria y C como alternativa especialmente importante para descubrimiento temprano. Ninguna simulación demuestra que sus ventajas se produzcan en una ejecución real.

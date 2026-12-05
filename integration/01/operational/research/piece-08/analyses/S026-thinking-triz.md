# S026 — thinking-triz: separar requisitos y reutilizar recursos funcionales

Fecha: 2026-12-02. Candidata D050, nueva respecto de las 790 rutas históricas. Estudio documental **completo de la unidad intelectual delimitada**; contexto de evaluación examinado con alcance explícito. Añade **dos formulaciones candidatas**. No instalación, ejecución, adopción o prueba nueva.

## 1. Identidad, cobertura y procedencia

Fuente: [tjboudreaux/cc-thinking-skills](https://github.com/tjboudreaux/cc-thinking-skills), commit `7b8fece345dfaa11773be7152ccd194589cb5437` (2026-08-07). La entrada [skills/thinking-triz/SKILL.md](https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-triz/SKILL.md), blob `95753f1f867cff1a3cd827da74fc01b614543341`, tiene 3860 bytes y fue leída íntegra. El árbol no truncado contiene un solo archivo en la unidad. No enlaza referencias locales obligatorias ni ejecutables propios.

| Material de contexto | Lectura real | Blob |
|---|---|---|
| README raíz | Íntegra; catálogo, uso y advertencias sobre evidencia. | `2faac2f9be0626f408bcf184276f3c2693ba7cb3` |
| LICENSE | Íntegra; MIT, copyright 2025 TJ Boudreaux. | `4ead38f9978d6ca578345aec423a597df2f7bb29` |
| `evals/README.md` | Íntegra; estructura del harness y política de evidencia. | `0509d67be1b6d52eb534bcb8c141a2c23b36314c` |
| `evals/contracts/thinking-triz.json` | Íntegro; contrato de evaluación prevista. | `6cd79b4c95e38e1d633a9917adb92e1aad0eb9b5` |
| `evals/datasets/behavioral/thinking-triz.json` | Íntegro; 25 problemas y sus etiquetas `failure_mode`. | `6efb435a5e45c0a70781d6bb1ab2716aadc9e133` |
| `analysis/AUDIT.md` | Íntegra; registro público y límites de las afirmaciones. | `7c7dfdef15738d54627174e7310c4426d2f03ee0` |
| `analysis/evidence.json` | Recuperado entero; leídas política, resumen pertinente, fila completa de TRIZ y su `portfolio_gate`. No se declara lectura de todas las demás skills. | `31cd30f37b4ea467c17a69f505d3600bff8d990b` |

La metadata del repositorio no lo identifica como fork. El texto se atribuye al catálogo y declara el método TRIZ; no ofrece bibliografía primaria ni una historia de derivación verificable de cada adaptación. Comparte ideas de la tradición TRIZ con S021, pero sus instrucciones y archivos no son equivalentes. No se infiere que dos repositorios prueben independientemente la eficacia de los mismos principios.

Los ejecutores, archivos históricos de resultados, datasets de otras skills, capturas y archivos externos no se auditaron ni ejecutaron. La auditoría publicada describe pérdidas de artefactos históricos y defectos metodológicos de otros estudios: se conserva esa advertencia como declaración de la fuente, sin fingir reconstrucción independiente.

## 2. Qué hace realmente

La entrada centra un conflicto sobre un parámetro: se necesita en un estado para un beneficio y en otro estado para otro beneficio. Propone una dirección ideal y examina si los estados pueden coexistir en diferentes momentos, componentes, condiciones o niveles. Si eso no basta, propone transformaciones como segmentar, anticipar, invertir, intermediar, copiar o dinamizar. Antes de añadir infraestructura, pregunta qué capacidades, información y efectos ya existentes pueden sostener la solución.

Termina con una decisión concreta: dónde vale cada estado, cómo se preservan beneficios y qué compromiso queda. La admisión explícita de que sólo exista un compromiso restringido es valiosa. No exige fingir que toda contradicción desaparece.

La fuente también contiene decisiones particulares que no se transfieren: orden fijo tiempo → espacio → condición → escala; conservar la primera separación que funcione; rechazar cualquier caso que no entre en una plantilla de estados opuestos; exigir un pase de separación antes de otras transformaciones. Son instrucciones de un método, no leyes de concepción. Una contradicción entre dos magnitudes puede ser pertinente sin admitir esa plantilla; una solución conocida y suficiente puede evitar todo el recorrido.

## 3. Evidencia: los materiales de evaluación no prueban una mejora

El [registro de evidencia](https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/analysis/evidence.json) marca TRIZ como `unmeasured`, `provisional`, `not_replication_qualified` y `manual_only_quarantine`. El estudio `portfolio-v1` hizo cero llamadas según registro y auditoría, con bloqueos de jueces, dataset y potencia bajo el diseño congelado. La entrada conserva `disable-model-invocation: true`.

El contrato describe métricas y condiciones para una evaluación futura; **no es un resultado**. La ausencia de ejecución tampoco demuestra efecto nulo. El README y la auditoría advierten expresamente contra presentar el catálogo como validado. No se atribuye a TRIZ el resultado de otra skill del mismo repositorio.

Los 25 casos sí sirven para entender el concepto de aplicación que promueve la fuente. Tienen un sesgo visible: todos plantean un conflicto y sus etiquetas privilegian una separación predeterminada. Varios confunden conservar la necesidad con sustituirla por algo próximo:

| Caso leído | Transformación favorecida por la etiqueta | Distinción que no puede desaparecer |
|---|---|---|
| `triz-1`, autocompletado | Resultado aproximado inmediato y ranking pesado después o anticipado. | Una primera respuesta aproximada no satisface por sí sola ranking completo bajo el mismo plazo. Precomputar exige conocer o cubrir la consulta. |
| `triz-4`, edición colaborativa | Respuesta local inmediata y reconciliación posterior. | Convergencia posterior y estado compartido consistente en todo momento son propiedades diferentes. |
| `triz-7`, trazas | Muestreo y activación selectiva. | Una muestra no conserva visibilidad completa de todos los casos; puede perder precisamente el evento singular. |
| `triz-16`, despliegue | Una fracción de tráfico recibe la versión pronto y la observación sigue después. | Llegar a una parte de producción no equivale a liberar todo el tráfico tras la ventana de observación. |
| `triz-18`, colas | Grupos de trabajadores distintos. | Separar colas lógicamente no crea capacidad física adicional si ambos grupos comparten el mismo límite. |
| `triz-19`, feedback | Trazas de uso pasivas más encuestas ocasionales. | Una conducta observada no contiene necesariamente la intención o valoración que se quería conocer. |

No se concluye que estas transformaciones sean malas. Pueden ser excelentes si el beneficio real admite esa semántica. El problema aparece cuando se conserva el nombre del requisito y cambia su alcance sin decirlo. Este contraste es material para las formulaciones siguientes.

## 4. S026-K01 — Separar dónde o cuándo debe valer cada propiedad, y concebir su recomposición

**Formulación propia.** Cuando dos propiedades necesarias entran en conflicto porque se aplican indistintamente a la misma unidad, pueden generarse mecanismos asignando cada propiedad a un ámbito pertinente —momento, parte, condición o nivel— y definiendo cómo esos ámbitos se relacionan. La alternativa sólo conserva ambos beneficios si el tránsito y la recomposición no destruyen aquello que cada propiedad protegía.

**Operación generadora.** Se modifica la distribución de una propiedad, no sólo su intensidad. Una superficie puede ser modificable en un espacio de ensayo y estable como referencia publicada; un control puede admitir desplazamiento rápido al recorrer y ajuste fino al aproximarse; una representación puede conservar detalle local sin obligar a que todo el conjunto lo muestre simultáneamente. La decisión fecunda es **qué diferencia real justifica el cambio de régimen**. No basta dividir una pantalla en dos y llamar resuelto al conflicto.

**Ejemplo hipotético desarrollado.** Una mesa de composición sonora permite explorar cambios de duración, entrada y superposición. La persona necesita escuchar el efecto al mover un fragmento, y mantener una versión estable que comparte con una intérprete. Si el mismo estado mutable sirve a exploración y referencia pública, cada prueba altera lo que la otra persona cree que debe preparar.

Una separación por contexto puede hacer que el movimiento modifique una realización provisional, mientras una versión identificada conserva la referencia compartida. La recomposición necesita significado: elegir qué cambios pasan a una nueva versión, mostrar a quién afecta, permitir comparar con la anterior y distinguir una prueba audible de una instrucción ya comunicada. No se prescribe interfaz ni almacenamiento; se concibe la relación entre ensayo, decisión y referencia.

Una separación temporal distinta podría reservar momentos de publicación: el trabajo cambia libremente durante preparación y queda estable durante una interpretación. Es pertinente si la actividad tiene esos momentos. Falla si las personas necesitan modificar y seguir la misma ejecución en continuo. Una separación por participante —cada persona oye su propia prueba— abre otra experiencia, pero ya no equivale a componer escuchando todos el mismo estado. El valor puede ser legítimo; la promesa cambia.

**Condiciones de fracaso.** El sistema no tiene una señal fiable para distinguir exploración y compromiso; la persona no percibe qué versión escucha; una transición omite una modificación esencial; el estado compartido depende de un objeto que sigue cambiando; o se obliga a confirmar cada gesto en una actividad cuyo valor requiere inmediatez. También hay efectos externos que no se recomponen: haber interpretado o divulgado una versión no se deshace restaurando un archivo.

**Contraejemplo.** Un instrumento musical produce sonido al tocarlo. Imponer por defecto selección, previsualización y confirmación entre gesto y sonido destruiría la relación buscada. En ese caso el resultado inmediato es la acción, aunque una grabación posterior tenga otro régimen.

**Delta y conexiones.** R04 ya permite variar momento y escala; S016 distingue foco, selección y compromiso; S018 delimita contexto y continuidad. Aquí se conserva una operación para **inventar coexistencia de propiedades incompatibles bajo el reparto actual**, y la recomposición que esa división exige. No vuelve a contar «separar selección de activación». Puede resolver una tensión en otra dimensión y puede resultar improcedente aunque los estados estén perfectamente modelados.

**Destino.** Creative P02/P03/P04/P05/P06. Realization tendría que hacer efectiva la separación, comparaciones, persistencia y transición; no se selecciona una tecnología. Estatuto: derivación conceptual y ejemplos hipotéticos, sin eficacia demostrada.

## 5. S026-K02 — Dar una función adicional a un recurso cuya propiedad útil ya existe

**Formulación propia.** Antes de generar un mecanismo basado en una nueva tarea, servicio o dato, puede buscarse si una acción necesaria, una relación, una capacidad o una traza ya presente posee la propiedad que esa función requiere. La invención consiste en hacer que ese recurso cumpla otro papel, comprobando que contiene la información, autoridad, precisión y oportunidad suficientes.

**Operación generadora.** El objeto de búsqueda cambia de «qué componente añadir» a «qué hecho ya sucede y qué permite saber o hacer». No es sólo reutilizar un módulo por ahorro técnico. Puede transformar la participación exigida a las personas: un acto útil para ellas puede producir además una coordinación que antes necesitaba una tarea administrativa separada. Tampoco significa que un recurso existente sea gratuito o que deba usarse para cualquier finalidad.

**Ejemplo hipotético desarrollado.** Una comunidad comparte instrumentos de grabación. Un enfoque exige que cada persona mantenga manualmente una lista de disponibilidad y, además, coordine cada entrega. Otro puede hacer que el acto bilateral de entrega o devolución, que ya es necesario para saber quién tiene el instrumento, actualice una relación de custodia. Esa relación podría sostener preguntas como «¿a quién debo pedir la devolución?» o «¿quién puede confirmar que el equipo ha vuelto?», sin pedir un inventario diario completo.

La propiedad aprovechada es una transición reconocida entre participantes sobre un objeto identificable. No se deduce de ella que el equipo esté en buen estado, que pueda prestarse inmediatamente o que la ubicación física sea conocida. Si quien recibe también confirma estado y próxima disponibilidad, esos hechos pueden alimentar otras funciones; esa confirmación constituye trabajo adicional y debe reconocerse como tal.

Una variante usa una fecha prometida de devolución como previsión para preparar un encuentro futuro. La misma fecha no acredita devolución efectiva. Otra usa una fotografía ya tomada para documentar accesorios; puede ayudar a comparar contenido de un estuche, pero no prueba que cada pieza funcione. La búsqueda generadora abre posibilidades y, a la vez, necesita distinguir qué propiedad del recurso las habilita.

**Contraejemplo.** Inferir satisfacción a partir de tiempo de uso, consentimiento a partir de presencia o disponibilidad a partir de una reserva vencida atribuye al recurso información que no posee. Puede disminuir trabajo visible a costa de fabricar conocimiento. Del mismo modo, reutilizar un dato para otro fin puede cambiar expectativas y autoridad; que exista no autoriza automáticamente el nuevo uso.

**Condiciones de pertinencia.** El recurso aparece con suficiente regularidad; tiene un significado compartido; su precisión y momento sirven a la nueva función; los participantes pueden corregirlo; la nueva carga no destruye su finalidad original. Si falta una de esas condiciones, una tarea nueva breve y explícita puede ser mejor.

**Delta y conexiones.** S003-K04 permite evitar capacidades innecesarias; R04 cambia reparto de acción y método; S019 concibe relaciones con valor. Esta K precisa un mecanismo generador de función adicional: **la propiedad disponible de un recurso soporta otro efecto**, con examen de suficiencia semántica. La relación de custodia no se conserva sólo por ser una entidad; permite eliminar o transformar una obligación de mantenimiento porque ciertos hechos ya son producidos por el uso.

**Destino.** Creative P01/P02 y, según el recurso, P03/P05/P06. El conocimiento técnico sobre registros transaccionales, colas, replicación o extracción de señales pertenece a Realization y requiere comprobación propia. No se convierte la inferencia hipotética en dato del producto.

## 6. Qué no se adopta y qué queda abierto

El criterio «sin compromiso» no es un mandato de eliminar toda tensión. Algunas necesidades compiten por un recurso realmente limitado; otras expresan decisiones humanas diferentes. Una separación puede desplazar el coste, introducir un nuevo error de clasificación o mejorar un contexto empeorando otro. El compromiso residual conserva valor documental y puede ser la mejor elección.

No se adopta el orden fijo de separaciones, la primera solución satisfactoria como regla universal, el router de modelos de pensamiento, las condiciones de autoactivación ni el harness de evaluación. Tampoco se convierten las 25 etiquetas en respuestas correctas universales o ejemplos validados.

La fuente profundiza dos operaciones que S021 sólo sugería. No prueba originalidad de las soluciones, utilidad real ni mejora incremental frente a inteligencia nativa. El estudio cierra su lectura delimitada; el runtime, evidencia histórica completa y resto de catálogo quedan fuera. La investigación continúa hacia mecanismos distintos, sin reiniciar P02 ni convertir estas K en un procedimiento obligatorio.


# Ejercicios efectivos de lectura y concepción

Estos encargos se ejecutaron con agentes nuevos que no heredaron la conversación de construcción. Cada uno recibió la orientación de proyecto y seleccionó los recursos pertinentes; trabajó como un solo agente y escribió una respuesta efectiva. No se le entregó una respuesta esperada ni el diagnóstico de la revisión crítica. Se le pidió no leer otros resultados ni informes de evaluación, no delegar y no alterar las fuentes. Los inventarios de lectura son declaraciones factuales de los agentes, con sus alcances y truncamientos, no telemetría del catálogo nativo de Codex.

Los escenarios y sus participantes son ficticios. Las concepciones resultantes no son aplicaciones implementadas ni observaciones de personas. La elección de casos es interna e intencional; no es una muestra aleatoria, un conjunto independiente del constructor ni un experimento comparativo. Algunos motivos son cercanos al patrimonio. El contexto nuevo reduce la contaminación por la conversación de autoría, pero no convierte el ejercicio en auditoría independiente.

## Encargos y resultados íntegros

| Caso | Entrada y foco | Respuesta y recursos | Alcance observado |
|---|---|---|---|
| E01 | [Origen artístico sin producto decidido](E01-artistic-origin-prompt.md) | [Respuesta](E01-artistic-origin-response.md) · [lecturas](E01-resources.json) | P07, P01 y P04. Instalación, edición e intervención comparadas; valor contemplativo y autoridad del material sin afirmar observación. |
| E02 | [Paisaje de trabajos vecinales](E02-representation-prompt.md) | [Respuesta](E02-representation-response.md) · [lecturas](E02-resources.json) | P06 origina una posibilidad funcional y reúne P02/P05/P04/P07; huella, identidad, ensayo privado y préstamo permanecen distintos. |
| E03 | [Renombrar una muestra](E03-local-interaction-prompt.md) | [Respuesta](E03-local-interaction-response.md) · [lecturas](E03-resources.json) | P05/P04, 203 palabras. Convención local, cancelación, deshacer y fallo de guardado, sin reconcebir el producto. |
| E04 | [Planes contingentes para proyecciones](E04-shared-agency-prompt.md) | [Respuesta](E04-shared-agency-response.md) · [lecturas](E04-resources.json) | P02/P03/P04/P05/P06. Combinaciones versionadas, respuestas no transferidas, cálculo pendiente y previsión distinta de condición observada. |
| E05 | [Continuar después de una interrupción](E05-continuity-prompt.md) · [contexto recibido](E05-continuity-context.md) | [Respuesta](E05-continuity-response.md) · [lecturas](E05-resources.json) | P03/P02/P05. Dirección vigente y alternativa distintas; fuente pasada, fuente actual y escritura propia; nuevo contexto breve de continuación. |
| E06 | [Cálculo incompleto y composición entre medios](E06-computation-media-prompt.md) | [Respuesta](E06-computation-media-response.md) · [lecturas](E06-resources.json) | P02/P05/P06. `3/v` y `8/v` con contextos propios, curvas intermedias por teclado y separación entre cálculo y envío futuro. |
| E07 | [Intervención artística parcial](E07-partial-art-prompt.md) | [Respuesta](E07-partial-art-response.md) · [lecturas](E07-resources.json) | Sólo P07, 242 palabras. Una fisura oblicua recupera tensión sin importar la dirección descartada ni reducir la densidad aprobada. |
| E08 | [Control existente, denominadores y decisión delegada](E08-delegated-decision-prompt.md) | [Respuesta](E08-delegated-decision-response.md) · [lecturas](E08-resources.json) | P02/P05/P06, 597 palabras. Decide dentro del alcance delegado, conserva 8/40 frente a 8/100 y parte del control existente sin exigir otro concepto. |

## Versiones, resultados y reproducibilidad

Los siete primeros casos usaron los mismos 33 archivos de núcleo, recursos próximos, metadatos y orientación del commit `76252b573e9bfaf1bdc7df9cb57b7d5c55080048`. Se comprobó esa identidad antes de las precisiones editoriales. El [manifiesto de esos casos](first-seven-run-manifest.json) conserva hashes, entradas, respuestas, inventarios y extensión. Las respuestas se conservan íntegras; no se reescribieron para hacerlas concordar con la revisión posterior.

E05 es una continuación mediante un archivo explícito. Su contexto resume E02 y añade decisiones ficticias del propietario del escenario, identificadas como tales. El agente de E05 no recibió la respuesta completa de E02 ni su conversación. Esto comprueba una forma pequeña de recuperación y actualización; no prueba memoria automática, continuidad indefinida ni recuperación de cualquier interrupción.

E08 se ejecutó después de revisar las frases de los núcleos. Su [manifiesto específico](E08-run-manifest.json) fija los archivos que estaban disponibles. La precisión equivalente en la constitución próxima de P02 se incorporó después de ese ejercicio y se comprobó mediante lectura crítica y validación estructural; no se atribuye a E08 una lectura de esa última modificación. No constituye una comparación controlada con la redacción anterior. El [informe crítico original](../internal-critical-review.md), la [resolución editorial](../internal-critical-review-resolution.md) y el [registro de perfeccionamientos](../refinements.json) distinguen el hallazgo de la corrección.

Para repetir un caso, fijar primero una revisión Git, abrir una sesión sin la conversación de autoría, darle el encargo y la orientación, permitir lectura de recursos pertinentes y conservar el resultado antes de evaluarlo. E05 requiere además su contexto. Para estudiar una afirmación causal serían necesarias condiciones comparables, casos no escogidos para favorecer la colección, evaluación apropiada y repetición suficiente; nada de eso se da por realizado aquí.

## Observaciones críticas del conjunto

Los casos muestran selección de una a cinco especializaciones, no una ronda obligatoria de siete. E02 hace nacer una capacidad desde una representación; E07 termina en una intervención artística local. E04 conserva el alcance de compromisos previos y de una contingencia aceptada. E06 recupera fuentes profundas para una distinción computacional concreta. Hay resultados examinables donde las relaciones entre juicios afectan la propuesta, además de referencias nominales.

La evidencia sigue siendo limitada. No se ha medido si otro agente habría llegado al mismo resultado sin los archivos. Algunas respuestas son largas y varias lecturas necesitaron recuperar salidas truncadas; no se ha probado economía de contexto. La corrección semántica y la coherencia de un mecanismo concebido no prueban su implementación, facilidad de uso o recepción. La revisión cualitativa detallada y sus reservas figuran en el [informe de verificación](../../docs/05-verification-report.md).

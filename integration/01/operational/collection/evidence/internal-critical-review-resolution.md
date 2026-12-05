# Comprobación de resolución editorial de la revisión crítica interna

**Fecha:** 2026-12-03.  
**Estatuto:** comprobación documental localizada. No es auditoría independiente ni prueba experimental.  
**Antecedente:** [revisión crítica interna inicial](internal-critical-review.md), realizada sobre `76252b573e9bfaf1bdc7df9cb57b7d5c55080048`. Ese informe permanece intacto y conserva su juicio sobre el texto anterior.  
**Versión comprobada aquí:** árbol de trabajo sobre ese mismo HEAD, con las precisiones posteriores en P01, P02, P05 y P06. Los textos y hashes de la inspección se identifican al final.

## Resultado

Las cinco precisiones aplicadas a los cuatro `SKILL.md` resuelven editorialmente las frases que motivaron los tres hallazgos. **RCI-02 y RCI-03 quedan resueltos en el alcance documental señalado. RCI-01 queda parcialmente resuelto**, porque la constitución próxima de P02 todavía conserva la formulación reducida del filtro.

No identifico un riesgo material bloqueante en los pasajes corregidos. El pendiente de P02 es de coherencia y precisión local: la entrada principal ya contiene la distinción que faltaba, pero su ampliación próxima debería conservarla también. Esta comprobación no acredita una mejora de resultados ni modifica el estatuto original de los hallazgos: dos eran riesgos interpretativos y el tercero una simplificación documental con consecuencias posibles, no fallos de ejecución observados.

## RCI-01 · Filtrado en P02

**Estado: resuelto en la entrada principal; pendiente en la constitución próxima.**

En [P02, «Concebir qué existe, qué se relaciona y qué cambia»](../skills/valiris-soluciones-funcionales/SKILL.md#realidades), el texto actual distingue que un filtro puede «cambiar sólo lo visible o definir el conjunto sobre el que se calcula» y pide reconocer lo que cambia, «incluido un denominador». La corrección responde al problema señalado: deja de deducir la semántica de la operación por su etiqueta y recupera su posible alcance analítico.

La [constitución próxima, «Efectos y continuidad de una actividad»](../skills/valiris-soluciones-funcionales/references/constitution.md#efecto), mantiene, en cambio: «Un zoom puede cambiar la vista, un filtro el conjunto visible y un recorte la realización». Sigue siendo un ejemplo posible, no una afirmación lógicamente incompatible con la entrada corregida. Sin embargo, ésta era la segunda localización que RCI-01 pedía precisar. Una profundización debería ampliar la distinción en vez de volver a ofrecer únicamente su caso visual.

**Corrección restante recomendada:** reconocer en esa frase que filtrar puede cambiar el conjunto visible o el dominio de comparación/cálculo, con sus consecuencias sobre denominadores; distinguir ese cambio de modificar la fuente. Basta una formulación breve. No hace falta introducir una clasificación universal ni alterar CE-F07.

La gravedad restante es baja y está mitigada por la entrada principal corregida y por la disponibilidad de la formulación completa en P05 y CE-F07. No hay evidencia aquí de un porcentaje mal calculado, una capacidad mal concebida o una pérdida global de conocimiento.

## RCI-02 · Origen libre en P05 y P06

**Estado: resuelto editorialmente en las dos localizaciones.**

En [P05](../skills/valiris-conceptos-interaccion/SKILL.md#relacion), el encabezado es ahora «Concebir relación, gesto y control». La frase añadida permite comenzar por «un gesto o un control concreto» y descubrir al desarrollarlo qué relación abre, sin definir primero toda la actividad. Desaparece la precedencia verbal que motivó la objeción, mientras se conserva la responsabilidad de comprender transformación, referente y alcance.

En [P06](../skills/valiris-conceptos-interfaz/SKILL.md#medio-de-pensamiento), «Empieza por la operación relevante» se sustituye por una indicación situada: «Cuando la propuesta sostenga una actividad, reconoce la operación relevante». La frase siguiente permite expresamente que «Una forma todavía sin uso definido también puede abrir la pregunta».

La obligación de juzgar las operaciones pertinentes no se convierte así en una condición universal de entrada. El cambio conserva tanto el origen representacional como la exigencia de precisión cuando se sostiene una actividad. No encuentro una precedencia equivalente reintroducida dentro de los pasajes revisados.

Esta resolución significa que el texto ya no ofrece las dos prioridades implícitas que señalé. No significa que se haya demostrado cómo actuará un agente ante cualquier germen material ni que la edición produzca concepciones mejores.

## RCI-03 · Autoridad delegada en P01 y P02

**Estado: resuelto editorialmente en ambas entradas.**

[P01](../skills/valiris-concepto-creativo/SKILL.md#contribucion) establece ahora que la adopción sigue «la autoridad efectiva del encargo» y puede estar delegada al agente dentro de un alcance. Mantiene el uso de la libertad ya concedida y la necesidad de concretar consecuencias cuando un cambio la exceda.

[P02](../skills/valiris-soluciones-funcionales/SKILL.md#contribucion) incluye explícitamente «la decisión delegada al agente dentro de su alcance». Conserva la distinción entre dirección vigente, alternativa e hipótesis, y no convierte el paso a otra especialización en una autorización adicional.

Las dos precisiones resuelven la ambigüedad entre libertad de explorar y autoridad para decidir. No convierten una autonomía parcial en autorización ilimitada ni alteran la reserva de aceptación final de esta colección por su propietario. No identifico un riesgo material restante en las dos formulaciones revisadas.

## Alcance de la comprobación

Leí los cinco pasajes modificados y su contexto inmediato, y volví a comprobar el pasaje de la constitución próxima de P02 señalado en RCI-01. No repetí la revisión integral, no consulté resultados de E08 ni de otros ejercicios y no evalué conducta de agentes.

El hallazgo original no se borra retrospectivamente por corregirlo. Esta nota registra qué quedó cambiado y qué sigue pendiente; no convierte riesgos iniciales en fallos observados ni una mejora de redacción en eficacia experimental.

## Identificación de los textos inspeccionados

SHA-256 de los archivos en la inspección de esta nota:

| Archivo | SHA-256 |
|---|---|
| `collection/skills/valiris-concepto-creativo/SKILL.md` | `ae280a68e763100a384ca14073ca42175a7882e9136d303d497c15add1ca6624` |
| `collection/skills/valiris-soluciones-funcionales/SKILL.md` | `8b28d35d345816341e71b79fc93d8a77e4e38d99de5de705edcc07f0a3e0f661` |
| `collection/skills/valiris-soluciones-funcionales/references/constitution.md` | `058322d74118540b4a5bed3506192b42b417b7ac12f1a7775bb4828f9673d1a4` |
| `collection/skills/valiris-conceptos-interaccion/SKILL.md` | `054536257be411845cf0905f4f2bb33363f7178566145d475e619df067412b6f` |
| `collection/skills/valiris-conceptos-interfaz/SKILL.md` | `bd0db33a86a545efaf3c3047bcf27ecc98724bb06bea471b807ce6b431bb716b` |

El informe inicial conservado tiene SHA-256 `037b8d74d1714d60e81ecd7f160fc76cd680869405b7bdb8dfcbc99bce050fc3`. Esta revisión sólo escribe la presente nota; no modifica los núcleos, constituciones, fuentes ni el informe inicial.

## Comprobación final posterior · RCI-01 resuelto editorialmente

**Fecha:** 2026-12-03, posterior a la inspección registrada arriba. Esta adición conserva aquella inspección y sus hashes como registro del estado anterior.

Volví a leer [P02, constitución próxima, «Efectos y continuidad de una actividad»](../skills/valiris-soluciones-funcionales/references/constitution.md#efecto). La frase corregida distingue ahora que un filtro puede «restringir sólo la visibilidad o cambiar el conjunto comparado y el dominio de cálculo». Añade que «excluir registros puede cambiar el denominador de un porcentaje aunque la fuente original permanezca intacta».

La precisión resuelve el pendiente localizado: distingue la apariencia, el conjunto sobre el que se razona o calcula y la permanencia de la fuente. Es coherente con la entrada principal de P02 ya comprobada y recupera el matiz de CE-F07 sin imponer una transformación única a todo filtro. No detecto una contradicción nueva ni un riesgo material restante en este pasaje.

**Estado vigente de los tres hallazgos:** RCI-01, RCI-02 y RCI-03 quedan resueltos editorialmente en las localizaciones que señalaron. La clasificación inicial permanece intacta: la simplificación y los riesgos existían en los textos evaluados entonces; no se convierten retrospectivamente en fallos observados ni desaparece su registro por corregirlos.

El SHA-256 de la constitución de P02 en esta comprobación final es `d0919fce9b37722737fa90e905d5945ff80f1b69ac00f8de9b3986dfd44c7a48`. Sustituye, sólo como versión actual de ese archivo, al hash `058322d74118540b4a5bed3506192b42b417b7ac12f1a7775bb4828f9673d1a4` conservado en la primera inspección. El informe crítico inicial sigue teniendo SHA-256 `037b8d74d1714d60e81ecd7f160fc76cd680869405b7bdb8dfcbc99bce050fc3`.

Esta última comprobación es una lectura documental dirigida. No consulté ejercicios, no atribuyo esta verificación a E08 ni extiendo la cobertura de ningún ejercicio al texto final. Tampoco afirmo mejora experimental, suficiencia global, aceptación o superioridad creativa a partir de la edición.

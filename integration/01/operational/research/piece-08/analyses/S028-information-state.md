# S028 — Design Information State: concebir diferencias de información y cambios de interpretación

Fecha: 2026-12-02. Descubrimiento nuevo **D053**, relacionado por repositorio con D046/S022 y D052. Estado: **lectura documental completa de la unidad local delimitada**: cuatro textos, README contextual y paquete distribuido contrastado. **Dos formulaciones candidatas nuevas**, con antecedentes explícitos. No instalación, ejecución, adopción del procedimiento ni validación de eficacia.

## 1. Identidad, versión, dependencias y linaje

Fuente: [Stanestane/narrative-design-skills, design-information-state](https://github.com/Stanestane/narrative-design-skills/tree/ca3c0f7f2854b59e9ffac6dc5674ca15f166aa57/skills/design-information-state). Commit `ca3c0f7f2854b59e9ffac6dc5674ca15f166aa57`, árbol `78b4189063aab04bc4a1f90d787feb20c54dc3aa`, inventariado sin truncamiento. No aparece versión semántica en la entrada; se fija la lectura por commit. Su finalidad explícita es modelar información en narraciones interactivas: misterios, intriga, investigaciones y situaciones con conocimiento desigual.

| Ruta | Blob SHA | Lectura efectiva |
|---|---|---|
| `skills/design-information-state/SKILL.md` | `1b5b5e5a9a8ad3e0c531392fed9c806da3824622` | Texto íntegro, incluidos procedimiento, salidas y modos de fallo. |
| `skills/design-information-state/references/information-asymmetry-patterns.md` | `f391985a87ad1abe1e18304a9c48d78d28fbd5bc` | Texto íntegro. |
| `skills/design-information-state/references/information-state-template.md` | `ce8224c18358887c528b8861172d8ad188de2977` | Plantilla íntegra. |
| `skills/design-information-state/agents/openai.yaml` | `6843480b8371a40cbdf28585a295339323767a07` | Configuración íntegra. |
| `README.md` | `bcba0848241562ae09162ab3edb10ef1e88bda02` | Contexto completo de la colección. |
| `packages/design-information-state.skill` | `0c370311ae5dcc64547f8a48b2469b0a44b18429` | ZIP inspeccionado estáticamente; sus cuatro miembros coinciden por blob con los cuatro textos de la unidad. |

El paquete no contiene conocimiento adicional y no se cuenta como segunda skill. No hay scripts en esta unidad. El README recomienda combinaciones con otras skills, pero no son dependencias obligatorias de estos cuatro textos. S022 estudia por separado otra unidad del mismo repositorio; ambas comparten convenciones y autoría, por lo que su acuerdo no cuenta como corroboración independiente.

No se localizó LICENSE, NOTICE o COPYING en el árbol, ni licencia explícita en la cabecera estudiada. La licencia queda **sin resolver**. Este expediente conserva análisis y formulaciones propias con atribución; no incorpora el texto de la skill a VALIRIS. No hay bibliografía, ejemplos ejecutables ni resultados experimentales asociados a la unidad. Su genealogía intelectual no queda documentada más allá de las convenciones del diseño narrativo presentes en el texto.

## 2. Qué conocimiento contiene realmente

La contribución principal es tratar la relación de un actor con la información como una realidad que cambia. No basta con que una escena contenga un hecho: hace falta distinguir exposición, evidencia, interpretación, aceptación, comunicación y consecuencias. Dos participantes pueden disponer de la misma evidencia y sostener explicaciones distintas. Una afirmación pública tampoco equivale necesariamente a una posición privada.

En ficción, esas diferencias permiten imaginar ironía dramática, investigación, revelaciones graduales y caminos alternativos. El autor puede decidir qué es verdad en el mundo narrativo y qué ignora cada personaje. Esa autoridad no se traslada automáticamente a una aplicación real: el producto puede tener observaciones incompletas, hipótesis contradictorias y posiciones declaradas, sin conocer la verdad última ni los estados mentales de sus participantes.

La unidad propone además descomponer una revelación extensa en hechos que puedan adquirirse por separado. Esto permite que una persona cambie parcialmente su interpretación, llegue por un camino distinto o actúe con una evidencia todavía incompleta. El núcleo generador está en imaginar **qué diferencia de información hace posible qué acción o comprensión**, no en rellenar una matriz.

| Componente | Tipo de conocimiento | Uso propuesto en P08 |
|---|---|---|
| Distinguir evidencia, interpretación y posición | Generador y descriptivo | Concebir realidades y relaciones que una aplicación suele colapsar en un único estado. |
| Adquisición parcial y caminos de descubrimiento | Generador | Imaginar arquitecturas de investigación, aprendizaje y colaboración con continuidad. |
| Una actualización que transforma consecuencias posteriores | Generador y crítico | Definir qué cambia realmente al aprender o reinterpretar algo. |
| Matrices, listas de estados y ledgers | Instrumento de descripción | Formatos opcionales de estudio; no contrato impuesto a la futura colección. |
| Auditoría de conocimientos imposibles o prematuros | Crítico | Complementa la generación; no se confunde con invención por sí sola. |
| Variables, flags y callbacks | Realización | Obligaciones de continuidad de la experiencia o producto estudiado, no arquitectura de Creative Engine. |

## 3. El límite de transferencia más importante: la ficción dispone de una autoridad que un producto real puede no tener

Una narración puede fijar que una persona conoce una verdad y la oculta. Un producto colaborativo normalmente sólo observa acciones y declaraciones. Haber abierto un documento no demuestra comprensión; haber recibido una notificación no demuestra aceptación; no haber respondido no demuestra desconocimiento. El problema no se resuelve añadiendo más etiquetas psicológicas.

La adaptación fértil consiste en dar un lugar a aquello que sí puede sostenerse: evidencias disponibles, procedencia, hipótesis formuladas, posiciones que alguien decide declarar, información compartida y decisiones tomadas. El estado de una afirmación puede seguir siendo provisional. La plantilla de la fuente admite que la verdad misma sea incierta; eso ayuda a reconocer el límite, pero no proporciona una teoría de inferencia, consenso o negociación.

En ámbitos narrativos, ocultar datos puede enriquecer una experiencia elegida por la persona. En una aplicación operativa, retener información necesaria sólo para fabricar suspense cambia el propósito de la interacción. Una presentación gradual puede responder a comprensión y contexto, pero no debe confundirse con construir una trama sobre participantes reales.

La separación entre exposición y creencia ofrece preguntas generadoras sin pretender resolver la mente humana: ¿qué puede compartir alguien sin afirmar que está de acuerdo?, ¿cómo puede una evidencia apoyar varias interpretaciones?, ¿qué cambia si un equipo declara una decisión provisional?, ¿qué necesita revisarse cuando aparece una observación incompatible?

## 4. Delta frente al patrimonio anterior

S019-K01/K02 ya distingue identidad, vista y relaciones portadoras de valor. S018-K02/K03 separa flujos y portadores de continuidad. S003-K03 diferencia causas que comparten apariencia, y S016-K04 distingue copia y colaboración. R04 permite variar mecanismos, actores y momentos. Por eso no se formula una nueva K sobre «usar estados» o «tener en cuenta al usuario».

El incremento es una especialización con consecuencias generadoras: **el vínculo entre una persona y una afirmación no se reduce a acceso o permiso**. Puede abrir acciones diferentes de aceptar/rechazar una única verdad compartida. También permite concebir adquisiciones parciales por caminos y actores distintos, y distinguir qué inferencias o decisiones dependen de cada parte.

S022 aporta oportunidades condicionadas por el estado y retornos con memoria. Aquí el foco es el estado de la información y su interpretación. Las formulaciones deben conservar esa diferencia, sin contar dos veces una misma idea general de reactividad.

## 5. Formulaciones candidatas

### S028-K01 — Concebir evidencia, afirmación y posición como realidades relacionadas que pueden divergir

**Problema que abre.** Un producto representa una investigación o decisión colectiva como documentos, comentarios y una etiqueta de acuerdo. Eso puede ocultar que los participantes conocen los mismos datos, interpretan cosas distintas y necesitan acciones diferentes para avanzar.

**Mecanismo generador.** Separar conceptualmente la observación disponible, la afirmación que alguien deriva y la relación que cada participante declara mantener con ella. Después imaginar las acciones y representaciones que surgen entre esas realidades: aportar apoyo, proponer una explicación alternativa, pedir una comprobación, modificar una interpretación, compartir evidencia sin respaldar su conclusión o retirar una posición conservando su historia. La distinción no prescribe una ontología universal ni obliga a convertir todo comentario en un objeto formal.

**Delta.** S019-K02 permite que una relación tenga valor propio. Esta especialización muestra una relación concreta y productiva: la vinculación entre evidencia, interpretación y participante. Amplía el espacio de acciones más allá de adjuntar, comentar y aprobar. No constituye una teoría general de la verdad ni garantiza mejores decisiones.

**Ejemplo hipotético desarrollado.** Un archivo vecinal intenta identificar la fecha de una fotografía. Una inscripción sugiere un año; una persona reconoce un edificio que se inauguró después; otra propone que la inscripción corresponde a una copia. En una solución centrada en un único campo «fecha», cada edición puede borrar el desacuerdo. En otra concepción, la fotografía conserva evidencias vinculadas, hipótesis que comparten algunas de ellas y posiciones expresamente declaradas. Aparece una acción distinta: solicitar una observación que permita discriminar entre hipótesis. También puede mostrarse qué interpretación quedaría afectada por esa observación.

La representación podría disponer la evidencia junto a las afirmaciones que apoya o cuestiona, y permitir ver por qué dos interpretaciones siguen siendo compatibles con lo observado. Esa composición no convierte proximidad gráfica en fuerza de prueba. Su diseño tendría que distinguir relación documental, apoyo declarado y conclusión confirmada. Las personas podrían compartir una nueva imagen sin que el sistema las marque automáticamente como partidarias de una hipótesis.

**Alternativa y sacrificio.** Un campo único con una nota puede ser suficiente cuando la fecha no importa o no existe desacuerdo real. Separar todo añade carga y puede institucionalizar debates irrelevantes. La riqueza de la concepción sólo tiene sentido si preserva una diferencia que importa al propósito del archivo.

**Contraejemplo.** Inferir la creencia de cada participante por el tiempo de lectura y presentarla como conocimiento sería una atribución no fundada. Otro error sería transformar una mayoría de adhesiones en verdad del objeto. La estructura informativa puede hacer visibles posiciones, pero no resuelve por sí misma la validez de una evidencia.

**Condiciones y límites.** Se necesita procedencia suficiente, estados expresados con honestidad y una distinción entre lo observado y lo interpretado. La participación debe permitir matices adecuados al dominio. No siempre existe una verdad única disponible; algunas diferencias son valorativas y no se resuelven con más datos. No se afirma que la formulación reduzca conflicto o mejore creatividad.

**Destino.** Creative: P02/P03/P05/P06 y la experiencia situada de P04. Realization: identidad de evidencias, relaciones, historial, permisos y propagación verificable. El diseño de implementación queda pendiente.

**Anclaje documental.** Secciones `Information States`, `Evidence and Inference` y `Public vs Private State` de la entrada; patrones `Competing interpretations` y `Unequal proof threshold` del recurso de asimetrías. La transferencia al archivo y sus acciones son elaboración propia, no un caso demostrado por la fuente.

### S028-K02 — Descomponer una revelación en unidades adquiribles y recomponer sus consecuencias

**Problema que abre.** Una experiencia trata «entender el tema», «descubrir un secreto» o «estar informado» como estados binarios. Así pierde caminos alternativos, conocimiento parcial y la posibilidad de que un dato nuevo cambie el sentido de lo anterior.

**Mecanismo generador.** Separar las partes de una comprensión que pueden adquirirse legítimamente por caminos o participantes diferentes, y definir qué inferencia necesita qué combinación. Imaginar oportunidades de actuación compatibles con conocimiento parcial y distinguirlas de las que requieren reunir varias evidencias. La recomposición puede confirmar, contradecir o reinterpretar una relación, pero una evidencia opcional no se convierte en conocimiento universal al converger dos recorridos. La unidad de cambio se elige por su consecuencia, no por una cuota de pasos.

**Delta.** S018 aporta continuidad de estado; S022, oportunidades y retornos condicionados. Aquí el mecanismo específico es **la descomposición y recomposición informativa**: adquirir una parte no habilita automáticamente todas las conclusiones de una revelación extensa; distintos caminos pueden reunir conjuntos diferentes, con consecuencias rastreables. Puede ocurrir en una sola sesión y sin volver a un objeto anterior. No se vuelve a contar el retorno con memoria de S022-K02 ni la reactividad general de S022-K01.

**Ejemplo hipotético desarrollado.** En una experiencia sobre objetos reparados, una marca de unión permite observar una intervención; una nota atribuye participación a una persona; una fotografía muestra un uso distinto. Son tres piezas de información. Con la marca se puede explorar cómo se unieron materiales; con la fotografía, comparar usos; la atribución de quién hizo posible ese cambio requiere una relación documental adicional y no se deduce sólo de que los tres elementos estén juntos. Una visitante puede llegar desde los materiales y otra desde los usos. Al encontrarse, ambas tienen aportaciones diferentes y pueden formular una comprobación conjunta. El producto no necesita obligarlas a repetir una misma secuencia para reunir lo que hace falta.

En una variante orientada a trabajo real, una observación nueva podría poner en revisión una conclusión antes aceptada, conservando qué decisiones dependieron de ella y permitiendo a las personas decidir cuáles necesitan revisitar. La nueva evidencia no tendría por qué revocar todas las decisiones automáticamente. La concepción distingue el cambio informativo, su posible relevancia y la acción posterior.

**Contraejemplo.** Requerir que toda persona recorra todas las escenas antes de reconocer una conclusión que ya puede sostener produce un recorrido burocrático. Mostrar una evidencia opcional y después suponer que todo participante la conoce rompe la continuidad. También falla presentar como revelación una animación que no cambia ninguna interpretación ni posibilidad.

**Condiciones y límites.** Hace falta una relación comprensible entre adquisición, interpretación y consecuencia. No toda actualización merece interrumpir. Una experiencia puede legítimamente permanecer abierta o no resolver una hipótesis. En un dominio operativo, la información necesaria no se oculta para imitar suspense narrativo. Los ejemplos son posibilidades de concepción, no pruebas de recepción o aprendizaje.

**Destino.** Creative: P03/P04/P05/P06, con P02 cuando aparecen acciones o mecanismos nuevos y P07 cuando el cambio de interpretación tiene dimensión artística. Realization: trazabilidad de dependencias, actualización de estados, recorridos alternativos y revisión de inferencias indebidas.

**Anclaje documental.** Secciones `Define Facts Atomically`, `Reveal Design` y `Player Information` de la entrada, y `Update event` de la plantilla. Los ejemplos de producto y el criterio de dependencia entre conclusiones son elaboración crítica propia; no constituyen una implementación de lógica epistémica ni una prueba de aprendizaje.

## 6. Qué se conserva sin convertirlo en conocimiento nuevo

La plantilla, los nombres de estados y la secuencia de trabajo son recursos descriptivos de la fuente. Pueden ayudar a explicar un caso, pero no se adoptan como procedimiento obligatorio ni como taxonomía de personas. El vocabulario de incertidumbre es útil; su precisión aparente no debe exceder la evidencia disponible. Las convenciones del repositorio sobre auditoría y generación siguen siendo contenido estudiado, no normas de comportamiento del agente.

El paquete confirma equivalencia de distribución, no calidad de los resultados. No se encontraron experimentos, recepción de jugadores ni ejemplos completos de aplicación. La lectura completa sólo cubre esta unidad y los materiales especificados, no toda la colección narrativa ni una teoría de colaboración.

## 7. Continuidad

La unidad está documentalmente completa. La laguna que deja es precisa: cómo diseñar negociación, compromisos conjuntos y desacuerdo legítimo entre personas reales, especialmente cuando una acción modifica el trabajo de otras y puede tener efectos irreversibles. También sigue abierta la representación de evidencia incierta sin imponer una escala de confianza ficticia. Estas preguntas requieren fuentes y casos adicionales; no se resuelven automáticamente importando una matriz narrativa.

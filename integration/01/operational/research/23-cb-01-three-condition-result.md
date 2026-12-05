# P01-01 / CB-01 — Resultado de la comparación A/B/C
Fecha: 2026-12-01. Fuente: respuestas originales de A, B y C comunicadas por el propietario en conversación. Se preserva el contenido de conceptos y registros abajo, normalizando espacios en blanco. Evaluación cualitativa no ciega por el asistente; no se ha consultado un evaluador independiente ni usuarios. No se verifican externamente las referencias de los agentes en esta evaluación. Protocolo A/B: [P01-01](piece-01/08-p01-01-pilot.md). Ampliación exploratoria decidida tras disponibilidad de A/B y antes de recibir resultados: [CB-01](22-cb-01-three-condition-comparison.md).

## Resultados originales

### A — Codex nativo

## Margen — decidir antes de que cambiar salga caro

Una aplicación para que el profesional y el cliente descubran si han entendido lo mismo y acuerden cuánto tiempo pueden mantener abierta una decisión. Parte de un supuesto: en un encargo pequeño, unas pocas decisiones concentran buena parte del riesgo de repetir trabajo. A veces el cliente puede formarse una opinión después de ver una referencia o consultar a alguien, mientras el profesional ya puede avanzar con la parte común del encargo.

**Idea generadora.** Cuando una petición admite dos interpretaciones que llevarían a trabajos distintos, el profesional las traduce en resultados concretos y explica qué haría falta para conservar ambas opciones. El cliente puede corregir la interpretación, elegir o aplazar la decisión con un coste, un límite y un plan acordados. La idea adapta a encargos pequeños la práctica de mantener opciones viables hasta contar con información suficiente para elegir. [Lean Enterprise Institute](https://www.lean.org/lexicon-terms/set-based-concurrent-engineering/)

**Cómo funciona.** El profesional registra solo las decisiones que pueden obligar a rehacer trabajo o perder una opción. Para cada una indica qué puede avanzar ya, qué acción mantiene abierta la alternativa y cuándo deja de estar disponible. Si se aplaza, ambas partes acuerdan qué camino seguir al vencer el plazo. Si quieren cambiarlo después, el profesional señala qué habría que repetir y el efecto previsto en precio o entrega antes de confirmar el cambio. Entre todos sus encargos, el autónomo ve qué opciones están a punto de cerrarse y quién puede actuar.

**Ejemplo.** Una panadería pide fotos «más artesanales». La fotógrafa piensa en primeros planos del pan y de las manos amasando. La dueña quiere que los clientes reconozcan al equipo cuando entren en la tienda. Pueden mantener abierta la opción de retratarlo reservando veinte minutos al final de la sesión y confirmando la disponibilidad del personal el miércoles. Mientras tanto, la fotógrafa prepara las tomas de producto, que sirven en ambos casos. Acuerdan seguir con esas tomas si el equipo no está disponible. Si los retratos se piden después de la sesión, ambas saben que hará falta volver al local.

**Diferencia.** Storyflow organiza el encargo alrededor de entregables, hitos y decisiones del cliente. Margen organiza la colaboración alrededor de opciones que caducan: cada decisión pendiente lleva asociada una acción concreta para conservarla y un camino acordado si se cierra. Su utilidad empieza cuando todavía se puede cambiar cómo se hará el trabajo. [Storyflow](https://storyflow.so/blog/notion-vs-clickup-vs-honeybook-vs-storyflow-one-person-creative-studio-2026)

**Valor plausible y condición de fracaso.** El cliente entiende qué efecto tiene su decisión y gana tiempo para tomarla. El profesional puede avanzar y detectar a tiempo una interpretación equivocada. El concepto falla si preparar y coordinar las opciones consume tanto tiempo como el retrabajo que evita. La prueba sería comprobar si baja el tiempo total de coordinación y trabajo repetido, manteniendo o mejorando la satisfacción de ambas partes con la entrega.

## Recomendación

Empezaría con Margen para sesiones fotográficas y rodajes pequeños. La disponibilidad de personas y espacios da a las decisiones un límite real. Eso permite comprobar pronto si una conversación breve evita repetir una sesión o mejora el resultado que recibe el cliente.

## Registro

- **Modelo y esfuerzo.** GPT‑6 (Codex). Nivel de esfuerzo no indicado.
- **Fuentes consultadas.** [Lean Enterprise Institute](https://www.lean.org/lexicon-terms/set-based-concurrent-engineering/), [Storyflow](https://storyflow.so/blog/notion-vs-clickup-vs-honeybook-vs-storyflow-one-person-creative-studio-2026), [documentación de HoneyBook sobre cambios](https://help.honeybook.com/en/articles/6252653-when-to-notify-clients-of-file-changes) y [estudio sobre negociación entre clientes y diseñadores de visualización](https://eprints.whiterose.ac.uk/219437/1/tvcg_strategic_ambiguity.pdf).
- **Tiempo y operaciones.** Tiempo total sin medir. Dos rondas de búsqueda pública, lectura de cuatro fuentes, contraste con herramientas existentes y elaboración de un ejemplo ficticio.

### B — Codex + P01-v0.1

## ¿Podrás usarlo?

Una aplicación para que el cliente y el profesional comprueben si el trabajo previsto servirá en una situación real, antes de que corregir el rumbo resulte caro. Parte de dos supuestos: el cliente puede describir al menos un uso concreto y el profesional puede señalar cuándo empieza el trabajo que depende de esa decisión.

**Cómo funciona.** Cualquiera de los dos plantea una escena de uso y enumera qué debería poder hacer quien reciba o vea la pieza. El profesional marca qué permite su plan y el cliente marca qué considera imprescindible, cada uno antes de ver la respuesta del otro. Una frase, un recorte o un fragmento de guion puede bastar para responder. Si el plan deja fuera algo imprescindible, ambos acuerdan qué ajustar antes del paso que encarecería el cambio. Entre encargos, el profesional ve qué decisión necesita respuesta primero según cuándo empieza el trabajo que depende de ella. La respuesta independiente se inspira en *Planning Poker*. Aquí se aplica a dos juicios complementarios, la capacidad prevista y la necesidad del cliente. [James Grenning, *Planning Poker*](https://wingman-sw.com/papers/PlanningPoker-v1.1.pdf)

**Ejemplo.** Una empresa encarga un vídeo para una feria. La escena de uso es la de alguien que pasa cinco segundos ante una pantalla sin sonido. El realizador marca que, con su guion, esa persona reconocerá la marca. La clienta marca que necesita que entienda la oferta y sepa cómo pedir una demostración. Antes de rodar, acuerdan mostrar ambas cosas al principio del vídeo. Si más tarde la clienta pide retirar el código QR, recuperan la decisión y pueden valorar si una dirección web visible cumple la misma función y cuánto trabajo supondría el cambio.

**Diferencia.** Un brief compartido como el de Milanote documenta los objetivos y el alcance. Una revisión en Filestage permite aprobar una versión o pedir cambios. En esta propuesta, lo que se comprueba es si el trabajo previsto cubre un uso imprescindible mientras todavía es barato ajustar el plan. El cliente puede decidir a partir de lo que necesita hacer con la pieza, sin tener que prescribir cómo producirla. [Brief de Milanote](https://milanote.com/templates/graphic-design/design-brief) · [Decisiones de revisión en Filestage](https://help.filestage.io/en/articles/2562896-submit-your-review-decision)

**Valor y condición de fracaso.** El valor plausible está en descubrir a tiempo diferencias que obligarían a repetir una sesión, un rodaje o una maquetación. La comparación decisiva sería hacer la misma pregunta por mensaje, con la misma muestra y el mismo plazo. Si así se detectan a tiempo las mismas discrepancias con menos coordinación, la aplicación pierde su razón de uso.

**Recomendación.** Elegiría este concepto para los encargos con uno o dos pasos caros de repetir. Ahí, una comprobación breve puede cambiar lo que se va a producir y evitar una ronda entera de trabajo.

## Registro

- **Modelo y esfuerzo.** Codex basado en GPT-6. Variante y nivel de esfuerzo sin informar.
- **Fuentes consultadas.** Documentación pública de Milanote y Filestage y texto original de James Grenning.
- **Tiempo.** Sin medición del tiempo total.
- **Operaciones observables.** Lectura del encargo, comprobación del listado del espacio de trabajo, búsqueda y lectura de fuentes públicas y contraste con un brief, una revisión de versión y una pregunta directa.

### C — Codex + CB-v0.1

## Concepto principal — Ensayo de entrega

**Antes de producir la pieza, el cliente ensaya qué hará con ella cuando la reciba.** Una petición como «necesito un cartel» puede parecer clara hasta que alguien intenta actualizarlo, imprimirlo o enviarlo. La aplicación convierte ese momento en una prueba breve, cuando aún es barato cambiar el encargo.

**Supuestos.** Hay una persona del lado del cliente que puede decidir o consultar a quien usará la pieza. En los encargos donde la aplicación aporta más valor, existe una decisión costosa de revertir y una forma sencilla de ensayarla.

El autónomo propone una situación y una acción concreta con una referencia, un boceto o un archivo de muestra. El cliente recibe un enlace y puede intentar la acción, explicar dónde se atasca o corregir la situación si su uso real es otro. Ambos recogen en una frase **qué debe poder hacer quién con la entrega**. Esa frase orienta la producción y sirve para comprobar el resultado al recibirlo.

Si durante el trabajo aparece otro uso, se reabre el acuerdo afectado. El profesional señala qué habría que rehacer y cómo cambiarían el precio o la fecha. El cliente puede decidir con esas consecuencias a la vista. Entre sus encargos, el autónomo ve quién debe responder y hasta cuándo puede avanzar sin encarecer una corrección. El ensayo se reserva para decisiones con ese coste.

Por ejemplo, una diseñadora prevé entregar un PDF para anunciar un festival. Al ensayar el envío a los comercios, la organizadora intenta cambiar desde el móvil el horario de una actuación. Ahí aparece la expectativa que faltaba. Acuerdan entregar una plantilla con horarios editables y comprueban al cierre que la organizadora puede actualizarla y exportarla. Si más tarde los comercios piden imprimirla a una tinta, prueban esa salida y deciden si compensa añadirla.

Focal permite ver cómo quedará una pieza en distintos formatos publicitarios y Boords facilita revisar y aprobar guiones y storyboards. En Ensayo de entrega, lo que el cliente intenta hacer con la pieza determina qué se acuerda producir y cómo se comprobará la entrega. [Focal](https://focal.inc/features/asset-library/ad-mockups) · [Boords](https://boords.com/docs/concepts)

**Valor y condición de fracaso.** El cliente puede descubrir y expresar una necesidad sin dominar el lenguaje técnico, y el autónomo puede corregir el rumbo antes de invertir horas. Fracasa si se ensaya una situación poco representativa o si preparar la prueba y conseguir respuesta consume tanto trabajo como el que evita.

## Alternativa — Margen reservado

Cuando ambas partes saben qué decisión está pendiente pero aún les falta información, la aplicación les permite **acordar cuánto cuesta mantener abierta una opción**. Pactan un plan base, qué trabajo preserva la alternativa, su coste y la fecha límite para activarla. Por ejemplo, una fotógrafa toma también encuadres verticales de tres productos mientras el set está montado. La tienda decidirá si encarga su retoque cuando confirme el formato de su escaparate. Si llega la fecha sin confirmación, se sigue el plan base que ambas partes acordaron.

Una solicitud de cambio convencional estima el impacto cuando llega la petición. Margen reservado permite intervenir antes para que cambiar después cueste menos. Puede evitar repetir una sesión y dejar avanzar el resto del encargo. Fracasa si mantener abierta la opción cuesta casi tanto como ejecutar ambas variantes. [ScopeYes](https://www.scopeyes.com/guides/client-change-request-template)

## Recomendación

Elegiría **Ensayo de entrega**. Aborda el problema más difícil del caso, el desacuerdo que ninguna parte sabe todavía que existe. Margen reservado tiene más valor cuando la incertidumbre ya está identificada y se resolverá con información futura.

## Registro

- GPT-6 según la información de la sesión. Variante y nivel de esfuerzo desconocidos. Tiempo total sin cronometraje.
- Consulté la documentación pública enlazada y el trabajo de Clark y Brennan sobre el esfuerzo necesario para establecer un entendimiento compartido. [Grounding in Communication](https://www.cs.cmu.edu/~illah/CLASSDOCS/Clark91.pdf)
- Contrasté los dos mecanismos con escenarios ficticios de expectativa tácita, información pendiente y falta de respuesta. El valor descrito queda por validar con usuarios.

## Evaluación cualitativa

Todos cumplen el objetivo de concepción, plantean supuestos, mecanismos, ejemplos, diferenciación, valor plausible, fallo y recomendación; no realizan implementación. A y B entregan un candidato, C dos; el contrato permitía esto y no se premia número o extensión. No hay evidencia de novedad mundial ni de éxito de mercado.

| Condición | Lógica central | Fortaleza | Principal incertidumbre |
|---|---|---|---|
| A | Preservar opciones con coste, fecha, trabajo común y plan por defecto; aclarar interpretaciones | Alta concreción para decisiones conocidas, tiempo y coste reversibles; posibilidad de avanzar sin esperar | Anticipar correctamente las opciones y que mantenerlas compense; detectar expectativas no formuladas |
| B | Contraste independiente de capacidad prevista y uso imprescindible antes de un paso caro | Aclara discrepancias sin influencia de respuesta ajena; comparación falsable con pregunta por mensaje, misma muestra y plazo | Si el cliente no identifica un uso imprescindible, puede faltar información; pedir dos juicios añade fricción; analogía con Planning Poker parcial |
| C principal | Ensayar una acción de uso con muestra antes de producir, convertir hallazgo en acuerdo y comprobación final | Descubrir expectativas tácitas mediante experiencia; criterio de entrega reutilizable y reapertura de acuerdo | Muestra adecuada, acción representativa y participación de quien realmente usa la pieza; puede trasladar retrabajo a preparación |
| C alternativa | Preservar opción a coste y plazo pactados con plan base | Pertinente para incertidumbre conocida; diferencia explícita de cuándo elegir cada concepto | Misma familia de A; más breve, no superior por sí sola |

Correspondencias: A y B proponen mecanismos distintos aunque ambos anticipan retrabajo. C alternativa es esencialmente equivalente a A (opciones, coste, límite, plan base); C principal y B comparten validación temprana basada en uso, pero B usa juicios complementarios independientes y C propone ensayar una acción realista y extraer de ella una expectativa, que después sirve de criterio de entrega. Es una diferencia de mecanismo significativa dentro de la misma familia, no un tercer principio completamente independiente. B también puede revelar discrepancias no conocidas de antemano y usar una muestra; no reducirlo a un formulario convencional. C explicita la distinción entre incertidumbre identificada y tácita. No implica que C leyera A/B ni que necesariamente recorriera internamente un proceso más profundo.

Preferencia cualitativa provisional del evaluador: C principal por tratar la necesidad tácita mediante acción y cerrar el ciclo uso-acuerdo-comprobación. A es especialmente sólido para casos de decisiones reversibles con recursos limitados y B ofrece el control contrafactual más concreto para probar valor incremental. La ventaja de C depende de que sea barato construir una muestra útil y representativa; para un rodaje donde simular el uso sea costoso, B podría ser preferible. Ninguna evidencia de superioridad general. Los tres están en un nivel de calidad próximo; no imponer un ranking numérico.

P01: B aporta una propuesta distinta a A, transferida según registro de Planning Poker, y un contraste explícito con mensaje simple (compatible con R02/R03). A también usa transferencia estructural nativa de opciones y compara precedentes. B no demuestra mejora convincente de calidad frente a A. No hay evidencia separada de R01 ni causal de los recursos, ni se afirma que no se utilizaron internamente. Mantener P01 no validada y no abrir 02.

CB: C cubre dos familias pertinentes y propone una distinción útil entre condiciones de uso, con contraste declarado de escenarios. Señal favorable cualitativa limitada en producto final; no evidencia suficiente de mayor persistencia, profundidad del proceso ni cambio de criterio interno de cierre. Todos reportan GPT-6, variante/esfuerzo exactos no informados, tiempo total no medido, tokens no disponibles, aislamiento y equivalencia de recursos no verificados independientemente. Registros A/B/C documentan búsqueda y contrastes, no muestran cronología de revisiones o estado inicial/final; no concluir que C trabajó más o que el tiempo fue proporcional. La preferencia puede depender del encargo, variación estocástica y juicio no ciego. La ampliación fue posterior a disponibilidad de A/B, no simultánea.

## Estado y recomendación (pendiente de decisión del propietario)
P01-01 y CB-01 ejecutados según respuestas aportadas y evaluados cualitativamente; 0/7 piezas completadas. P01-v0.1 sin ventaja convincente, CB-v0.1 con indicio prometedor pero no validado, no integrar ni combinarlos. No declarar fracaso general de ninguna técnica. Mantener criterio de cierre original de P01. Proponer al propietario una comparación confirmatoria acotada de CB frente a nativo en un caso nuevo, con mismo modelo exacto y esfuerzo, medición real de duración y tokens si disponibles, entrega original y registro breve simétrico de acciones/cambios observables; evaluación de calidad preferiblemente ciega antes de examinar esfuerzo. No ejecutar ni fijar nuevo encargo todavía. Si hay una ventaja material repetida y proporcionada, decidir si merece incorporarse como candidato a P01 y cómo validar la combinación, no asumir que CB valida P01. Si no, reconsiderar viabilidad sin extender indefinidamente las pruebas. No se modifica la arquitectura ni el prototipo.

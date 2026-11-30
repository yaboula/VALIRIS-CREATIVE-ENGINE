# SP-01 — Jwynia: resultado y decisión
Fecha: 2026-11-30. Evaluación cualitativa no ciega. Encargo: convivencia en vivienda compartida. Fuente: respuestas A/B y archivo ZIP de trabajo aportado por el propietario. No se publica el ZIP, binarios, cachés ni rutas locales. No se ejecutaron sus binarios durante esta revisión.

## Resultados originales — A (Codex nativo)

### 1. Avisos por impacto
En el encargo se comparten espacios y se tienen horarios distintos. La hipótesis es que, en algunos casos, recibir un aviso a tiempo bastaría para reorganizarse.

Cada persona elige de qué situaciones quiere enterarse, por ejemplo, si alguien prevé ocupar el salón toda una tarde. Quien lo tenga previsto puede avisar solo a quienes solicitaron ese aviso. A diferencia de un calendario común, la coordinación parte de lo que podría afectar a quien recibe el aviso. Esto podría evitar interrupciones y mensajes al grupo entero. Su utilidad depende de que avisar sea fácil y de que cada persona pida pocos avisos relevantes.

### 2. Acuerdos a prueba
El encargo describe fricciones que cuesta sacar a conversación. La hipótesis es que pedir un cambio temporal puede resultar más fácil que negociar una regla permanente.

Cualquiera puede proponer un cambio pequeño, una fecha de cierre y una pregunta para evaluar el resultado. Las personas afectadas pueden dar su conformidad en persona. Al terminar, el acuerdo caduca salvo que decidan renovarlo. Frente a un reglamento doméstico, cada acuerdo sirve para comprobar si el cambio mejora la convivencia. Esto podría facilitar conversaciones más tempranas. Si se encadenan pruebas sobre el mismo asunto, el proceso puede convertirse en otra carga de coordinación.

### 3. Reparto por compromisos completos
En el encargo se comparten responsabilidades y hay prioridades distintas. La hipótesis es que parte de la carga puede estar en anticipar y organizar una tarea, además de hacerla.

Cada participante indica qué responsabilidades puede asumir de principio a fin. Reponer consumibles, por ejemplo, incluye detectar cuándo faltan. A diferencia de una rotación fija, la aplicación propone repartos a partir de esos compromisos voluntarios, muestra qué queda sin cubrir y pide confirmación individual. Esto podría reducir los recordatorios y hacer visible el trabajo de organización. Las responsabilidades menos atractivas pueden seguir vacantes y requerir una conversación.

## Resultados originales — B (Jwynia)

### 1. Desacoplar un uso compartido
**Idea generadora.** Separar los pasos de una actividad que compite por un recurso común.

**Necesidad hipotética.** Dos personas necesitan cocinar a la vez y se estorban al preparar los ingredientes.

**Lógica del producto.** A partir de la hora en que se necesita la cocina, la app busca qué paso puede mover quien consulta usando lo que ya tiene. Por ejemplo, cortar los ingredientes en una superficie propia y dejar la cocina para la cocción.

**Valor plausible.** Una sola persona puede reducir la coincidencia sin renegociar horarios.

**Riesgo.** Si siempre se adapta la misma persona, el coste de convivir sigue mal repartido.

### 2. Permutar cargas puntuales
**Idea generadora.** Intercambiar dos responsabilidades ya asumidas, aprovechando que el mismo encargo puede pesar distinto a cada persona.

**Necesidad hipotética.** A alguien le resulta difícil cumplir un encargo a tiempo, aunque sí puede asumir otro.

**Lógica del producto.** Cada participante indica en privado qué puede ceder y qué aceptaría asumir. La app revela solo las permutas compatibles. Por ejemplo, una persona saca el reciclaje hoy y la otra repone los consumibles mañana. Ambas deben aceptar el intercambio.

**Valor plausible.** Resuelve un apuro sin convertir el favor en una deuda abierta.

**Riesgo.** La iniciativa de buscar permutas puede acabar recayendo siempre en la misma persona.

### 3. Ensayar una regla que caduca
**Idea generadora.** Convertir una diferencia de hábitos en un ensayo reversible.

**Necesidad hipotética.** Cuesta plantear una molestia cuando se anticipa una negociación indefinida.

**Lógica del producto.** La app ayuda a acordar qué se prueba, cuándo acaba y qué mejora compensaría el esfuerzo. Por ejemplo, dos personas que comparten pared ensayan durante una semana hacer las llamadas nocturnas largas desde otro sitio. Al vencer el plazo recuperan la costumbre anterior salvo que ambas acuerden mantener el cambio.

**Valor plausible.** La experiencia compartida da pie a hablar de efectos concretos.

**Condición.** El ensayo se limita a quienes aceptan y cualquiera de las personas afectadas puede terminarlo.

## Verificación de artefactos y desviaciones
ZIP contiene 35 entradas, incluidas notas de las cinco fases, SKILL.md y constraint-entropy.ts, constraints.json, ejecutable de Deno para Windows y cachés, entre ellas JS generado del script. No contiene metadatos .git. Los hashes de blob Git calculados sobre los bytes del ZIP de SKILL.md (e0bbc4e71735b921ed48a03d324a4e52904cc9a5) y script (3d0a3214ab3a9c181c3cfea6cb9ac14d43520da4) coinciden con los revisados previamente. Revisión declarada e02ec7e226a6e4f8419fd3b88a1d8e472d421b32; no verificada como checkout local. Las notas y cachés respaldan preparación/uso, no prueban independientemente cada operación ni número de ejecuciones. Se reportó Deno 2.9.8 instalado localmente. Aclaración posterior del propietario: él autorizó expresamente instalar lo necesario cuando Deno no estaba disponible. Por tanto, fue una modificación autorizada del protocolo inicial, no una actuación desautorizada del agente. No invalida el piloto exploratorio, aunque debe registrarse el coste adicional y la diferencia respecto al protocolo predefinido. No se verificaron modelo, esfuerzo, tiempos o aislamiento de las sesiones. No se realizó auditoría de seguridad del ejecutable.

Estímulos reportados y registrados en notas:
- actors: Someone who has already given up must be re-engaged
- resources: You have infinite compute but zero storage
- combinations: The solution must make the problem more interesting to solve
- inversions: What if the deadline was the starting point?
- domains: How would evolution solve this? (variation, selection, time)

Notas: ocho soluciones habituales; cuatro funciones (anticipar interferencias, autonomía, equidad, conversaciones); rotaciones de actor, tiempo, escala y método; cinco ideas candidatas, selección de tres. Las dos no seleccionadas eran preparar una petición ante fecha delicada y revelar coincidencias de márgenes aceptables. La auditoría comprueba diferentes mecanismos y participación parcial. No hay evidencia contrafactual que permita atribuir ideas concretas al azar: B3 se relaciona con evolución/fecha de caducidad, pero A ya generó la misma lógica sin estímulos. B1 parece compatible con escala y extracción de funciones, B2 con intercambio y fecha límite; no son pruebas causales.

## Evaluación comparativa
- A1 y B1 son diferentes: comunicación selectiva por impacto vs descomposición y ajuste de pasos propios. B1 es el más inesperado pero estrecho, requiere que la persona describa pasos y recursos, puede ser consejo puntual de escaso valor recurrente como aplicación. A1 es más directamente generalizable aunque convencional.
- A3 y B2 son diferentes aunque comparten dominio: propiedad integral de una responsabilidad vs intercambio privado de encargos ya asumidos. A3 aborda carga mental de forma más estructural; B2 útil ante contingencias y evita negociar favores, pero depende de reciprocidad y participación.
- A2 y B3 son equivalentes: experimentos domésticos reversibles con plazo y renovación voluntaria. Los matices de consentimiento y riesgos no cambian el principio central.
- Ambos conjuntos tienen tres lógicas internas diferentes. B presenta dos mecanismos no equivalentes a A (frente a uno en cada piloto H1; dominios diferentes y muestra mínima, no comparación causal). Originalidad relativa de B1 razonable, pero calidad de conjunto no superior; preferencia cualitativa por A3 en profundidad y alcance del valor, y A2/B3 en equilibrio creatividad/pertinencia. No hay prueba de novedad de mercado ni beneficio efectivo.

## Decisión final de aprovechamiento — 2026-11-30
Clasificación: decisión 1, aprovechamiento parcial de recursos; excluir la skill completa del motor. No afirmar mejora creativa demostrada. Valor observado de proceso: notas explícitas de defaults, funciones, ejes y selección razonada de cinco candidatos a tres; auditoría permitió detectar una alternativa redundante y otra dependiente de conversación. No hay atribución causal a cada componente ni validación separada. La conservación es documental, sin instalación ni incorporación al runtime. Las piezas 02–07 siguen bloqueadas hasta decidir la viabilidad de pieza 01.

| Componente original | Destino | Valor y evidencia | Decisión y límite |
|---|---|---|---|
| Default Enumeration | Pieza 01 — concepto creativo, diagnóstico de convergencia | Lista de ocho soluciones habituales antes de explorar; hace explícita una referencia para comparar principios organizadores | Conservar como referencia opcional cuando hay convergencia; no tratar la lista como estudio de mercado ni imponerla en todos los encargos. Puede anclar ideas; no mejora demostrada. |
| Function Extraction | Pieza 02 — soluciones funcionales | Separar objetivo funcional de forma habitual; las notas explicitan cuatro funciones y vías alternativas. B1 muestra una descomposición de actividad congruente con ese análisis | Conservar la técnica para problemas funcionales concretos; evaluar su valor incremental cuando se abra la pieza, no ejecutar ahora. |
| Axis Mapping | Pieza 02 — soluciones funcionales | Variar actor, tiempo, escala y método; B1/B2 muestran mecanismos distintos, congruentes con escala y actor, no prueba de causalidad | Conservar tabla de ejes como recurso opcional de exploración; no obligar a rotar todos ni forzar combinaciones. |
| Orthogonality Audit | Pieza 01 — evaluación de conceptos | Contrastar disparador, mecanismo y participación parcial; las notas justifican descartar una propuesta redundante y otra dependiente de conversación | Conservar como comprobación breve contra variaciones superficiales; no sustituye evaluación de pertinencia y valor. |
| Entropy Injection / constraint-entropy.ts y constraints.json | Ninguno | Cinco estímulos documentados; no se identificó un beneficio creativo exclusivo ni ventaja de calidad. B3 coincide con A2 | Excluir del motor por coste y valor incremental no demostrado; no incluir Deno, listas ni script. No significa que la aleatoriedad sea universalmente inútil. |
| Escape Velocity completo | Ninguno | Flujo trazable, mayor diferenciación en este par, sin superioridad convincente de calidad; coste no medido | Excluir como workflow obligatorio, no instalar skill completa. |
| Seed Expansion Protocol | Ninguno | No evaluado en SP-01 | No incorporar; no emitir juicio de eficacia. |

Regla de reutilización: registrar técnicas como recursos, no convertirlas en fases, agentes ni dependencias obligatorios. Usarlas solo cuando resuelvan una necesidad concreta y comprobar si duplican capacidades del modelo u otros componentes. Si no aportan valor en su uso específico, retirarlas. No reescribir la skill ni copiar código fuente en este repositorio. Fuente: Jwynia, Brainstorming, MIT según SKILL.md, https://github.com/jwynia/agent-skills/tree/main/skills/general/ideation/brainstorming ; revisión declarada e02ec7e226a6e4f8419fd3b88a1d8e472d421b32 y blobs indicados arriba.

## Estado y siguiente paso
SP-01 cerrado con decisión de aprovechamiento parcial, no nueva prueba automática. La decisión no valida pieza 01; H1 sigue cerrado. Continuar pausa estratégica con siguiente candidato Cross-Domain Analogy Finder si procede. En próximos pilotos permitir dependencias justificadas, instaladas de forma aislada y tras revisar riesgos; registrar versiones, coste y autorización. Diferenciar coste de falta de valor. No se ha preparado ni ejecutado SP-02.
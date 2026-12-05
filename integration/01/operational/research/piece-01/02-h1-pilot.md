# H1 — Intervención mínima y protocolo VCE-01
Fecha: 2026-11-30. Preparado para ejecución, no ejecutado.

## Decisión y evidencia adversa
- Shin, Polyanskaya, Lucero y Oulasvirta, CHI 2025, https://doi.org/10.1145/3706598.3713273 ; HTML https://arxiv.org/html/2503.01631v1. N=280, GPT-4o, tres modalidades de asistencia frente a control: no mejora estadísticamente significativa de novedad/utilidad de frames. El estudio mide reframing humano asistido, no calidad de conceptos de aplicaciones generados autónomamente. No extrapolar.
- Wu, Kim y Lin, working paper, https://www.insead.edu/faculty-research/publications/working-papers/problems-solutions-strategic-decision-making-effects : resumen institucional, N=305, más alternativas con IA, menor foco estratégico cuando interviene también en formulación. No lectura íntegra.
- Deng, Brucks y Toubia, https://arxiv.org/abs/2602.20408 : preprint, evidencia sobre diversidad y fijación, no prueba de valor.
- Reiter-Palmon et al., https://digitalcommons.unomaha.edu/psychfacpub/262/ : resumen, evidencia humana y dependencia de la tarea.
- Revisión de tres documentos del sistema anterior: ya existe exploración desde primeros principios, tensiones, analogía y comparación. No reutilizar el flujo de prototipado. La intervención específica es una manipulación de la representación del problema, no una capacidad necesariamente ausente del modelo o del sistema anterior.
Se mantiene H1 como apuesta falsable de bajo coste, no como mecanismo validado. No se incorporan otras técnicas en este piloto.

## Mecanismo experimental
Unidad de intervención: una instrucción operativa que cambia deliberadamente la relación o condición que se considera obstáculo para el mismo objetivo. No basta reformular palabras ni adoptar roles arbitrarios. Conserva hechos, restricciones y actores. Comprueba diferencia en lógica del producto y plausibilidad de las hipótesis. No requiere un motor de ejecución, skill permanente ni artefactos intermedios. El modelo puede hacer la operación espontáneamente en control: se prueba el efecto incremental de explicitarla, no su presencia/ausencia mental.

## Ejecución
Abrir dos conversaciones nuevas e independientes en Codex, mismo modelo y esfuerzo, sin skills de producto/PRISMA ni fuentes externas en ambos. No compartir resultados antes de cerrar ambos. Copiar el prompt A; para B copiar el mismo prompt y añadir exactamente el bloque H1. Puede usarse un directorio vacío independiente por sesión; no crear infraestructura. Registrar modelo, configuración, tiempo observado y cualquier desviación. No exigir presupuestos de tokens idénticos si el host no lo permite; el esfuerzo efectivo puede variar. A también recibe una petición creativa fuerte, no un control deliberadamente débil. Los dos entregan exclusivamente tres conceptos de hasta 120 palabras cada uno.

## Prompt A (común)
Actúa como un diseñador de producto digital experimentado. A partir del encargo, concibe tres conceptos de aplicación originales, pertinentes y valiosos. Busca diferencias sustanciales en la lógica del producto, no simples cambios de nombre, estilo o conjunto de funcionalidades. Utiliza tu propio criterio creativo.

ENCARGO
Aplicación para pequeños talleres independientes de reparación de dispositivos. Los clientes quieren saber qué sucede con su reparación y tomar decisiones cuando aparecen incertidumbres; el personal necesita coordinar trabajo, compromisos y cambios de estado sin que la comunicación repetida interrumpa las reparaciones. Contexto: equipo reducido, varias reparaciones simultáneas, diagnósticos y plazos variables, clientes con conocimientos técnicos diversos. Objetivo: reducir incertidumbre y esfuerzo de coordinación para ambas partes. No asumir datos no disponibles, diagnóstico automatizado, precios garantizados, pagos ni integraciones externas. Es un encargo ficticio.

ENTREGA
Tres conceptos, máximo 120 palabras por concepto. Para cada uno: idea generadora, necesidad concreta que interpreta, diferencia en la lógica del producto frente a lo habitual, valor plausible para el usuario y una condición o riesgo que podría invalidarlo. Distingue hechos del encargo de hipótesis. No diseñes interfaces, marca, arquitectura técnica ni escribas código. Responde solo con los tres conceptos. No utilices herramientas externas, archivos ni subagentes.

## Bloque adicional exclusivo de B (añadir al final del prompt común)
INTERVENCIÓN EXPERIMENTAL — Cambio de representación de la necesidad (H1)
Antes de concebir los productos, considera interpretaciones alternativas de la situación descrita. Mantén invariables el objetivo, los actores, los hechos y las restricciones. Para cada interpretación, identifica qué relación o condición hace difícil alcanzar el objetivo y qué cambio en esa relación haría una diferencia para el usuario. Trata las causas no verificadas como hipótesis, no como hechos. Comprueba si dos interpretaciones cambiarían realmente el principio organizador de la aplicación; si no, son la misma representación aunque suenen diferentes. Conserva las interpretaciones que abren posibilidades de producto distintas y con valor; desde ellas concibe y contrasta las ideas. No fuerces una reformulación si la necesidad ya está bien planteada. No entregues el trabajo intermedio: respeta exactamente el formato común de salida.

## Evaluación predefinida
Antes de comparar, retirar etiquetas A/B y cualquier nota de proceso; mezclar el orden de los seis conceptos, si el propietario puede hacerlo sin alterar el texto. Evaluar cada concepto por pertinencia (veto por incumplimiento grave o valor dependiente de supuestos inventados), originalidad sustancial (diferencia en lógica, no redacción) y valor plausible (qué mejora para quién, bajo qué condición). Escala cualitativa: insuficiente / razonable / convincente. Después revelar grupos y comparar el mejor concepto de cada grupo y diversidad de lógicas. No sumar notas ni juzgar tiempo como creatividad; registrar preferencias y razones concretas. Novedad relativa al encargo y al control, no novedad de mercado probada.

Decisión: una ventaja B clara y defendible sin pérdida de pertinencia o valor justifica repetir con otra categoría de aplicación. Empate, resultado ambiguo o pérdida de valor: revisar una vez el mecanismo con diagnóstico concreto; si sigue sin ventaja convincente, reconsiderar continuidad. Una victoria aislada no valida una arquitectura. No avanzar a pieza 02 hasta señal reproducida y decisión del propietario.

## Límites
Comparación cualitativa de dos muestras, sin inferencia causal fuerte; posible efecto de instrucciones adicionales y esfuerzo, no se puede verificar el proceso interno. Si se conoce la condición al evaluar, declarar evaluación no ciega. El encargo y los límites de salida son decisiones experimentales, no requisitos permanentes. No hay resultados todavía.

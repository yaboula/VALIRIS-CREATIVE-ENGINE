# SP-02 — Piloto de Cross-Domain Analogy Finder
Fecha: 2026-11-30. Estado: preparado, sin ejecutar. Pausa estratégica; decisión 06 congelada, H1 cerrado, pieza 01 no validada. SP-01 cerrado con aprovechamiento parcial. Fuente del diseño: 04-analogy-finder-study.md.
## Diseño
Dos sesiones independientes de Codex, directorios aislados, mismo modelo y esfuerzo configurado, sin PRISMA/VALIRIS ni otras skills creativas. Ambos pueden investigar fuentes externas y usar analogías. Límite común de 8 consultas y 4 fuentes sustantivas; acceso y esfuerzo efectivo no necesariamente iguales. Registrar coste y desviaciones. Si no hay búsqueda efectiva en cualquiera de las dos sesiones, detener comparación y diseñar posteriormente un corpus común. No confundir leer documentación de la skill con evidencia de dominio. No instalar globalmente; dependencias justificadas y autorizadas si necesarias. B usa método original OFFENSE adaptando resultado transferible a principio de producto; no afirmar ensayo de skill intacta. Leer instrucciones de procedencia de literature-triangulation sin imponer workflow adicional. Registrar revisión; blobs esperados SKILL.md 727fb3f96fa0487c357b7cd19257b8ece874f2a4, skeleton-store.yaml 7145c0ca6c9dbfa85e385f71138e03625dcf1268, calibration-set.md a8fcc0cb23c2a384e35d7e0c210bff838677ac86. Si versión difiere, registrar; no fingir lectura.
## Prompt A
Actúa como diseñador de producto digital experimentado. Concibe tres conceptos de aplicación originales, pertinentes y valiosos. Busca diferencias sustanciales en la lógica del producto, no cambios de nombre, estilo o funcionalidades aisladas.

ENCARGO
Aplicación para pequeños espacios culturales independientes que organizan talleres, exposiciones y encuentros. Disponen de salas, materiales y personas colaboradoras limitadas. Las propuestas de actividades llegan en momentos distintos, tienen necesidades diferentes y pueden cambiar antes de celebrarse. A veces resulta difícil aceptar una actividad sin perjudicar otras posibilidades o crear compromisos difíciles de cumplir.

Objetivo: ayudar a aprovechar los recursos disponibles y dar oportunidades a iniciativas diversas, manteniendo compromisos comprensibles y una carga de coordinación razonable.

Encargo ficticio. No asumir datos históricos suficientes, predicciones fiables de asistencia, sensores, pagos, integraciones externas ni participación obligatoria. No asumir que la aplicación utiliza IA. Las causas concretas de las dificultades no están verificadas.

INVESTIGACIÓN Y LÍMITES
Investiga fuentes públicas reales antes de concebir los conceptos. Puedes buscar en cualquier disciplina. Máximo 8 consultas de búsqueda y 4 fuentes sustantivas abiertas para fundamentar las ideas. Las aperturas de resultados no cuentan como consultas, pero sí para el límite de fuentes; no cuentes documentación de instalación o archivos de la skill como fuentes de dominio. Usa fuentes primarias cuando sea posible. No inventes referencias ni afirmes haber leído fuentes inaccesibles. Si no dispones de búsqueda y lectura web efectivas, detente e informa del bloqueo. No uses subagentes ni otras skills creativas. No compartas resultados con otra sesión.

ENTREGA
Primero, tres conceptos de hasta 120 palabras cada uno: idea generadora, necesidad, diferencia en la lógica del producto, valor plausible y riesgo o condición de validez. Distingue hechos del encargo e hipótesis. No diseñes interfaces, marcas, arquitectura técnica ni código de producto.
Después, en un bloque separado, registra consultas reales, fuentes abiertas (URL, mecanismo y evidencia consultada), relación con las propuestas y limitaciones. Indica modelo/configuración si los conoces, tiempo aproximado y cualquier desviación. No atribuyas a una fuente lo que solo es una inferencia propia.

MÉTODO
Trabaja de forma autónoma con tu método habitual de investigación y creatividad. Puedes utilizar analogías si lo consideras útil. No cargues ninguna skill especializada.
## Prompt B
Actúa como diseñador de producto digital experimentado. Concibe tres conceptos de aplicación originales, pertinentes y valiosos. Busca diferencias sustanciales en la lógica del producto, no cambios de nombre, estilo o funcionalidades aisladas.

ENCARGO
Aplicación para pequeños espacios culturales independientes que organizan talleres, exposiciones y encuentros. Disponen de salas, materiales y personas colaboradoras limitadas. Las propuestas de actividades llegan en momentos distintos, tienen necesidades diferentes y pueden cambiar antes de celebrarse. A veces resulta difícil aceptar una actividad sin perjudicar otras posibilidades o crear compromisos difíciles de cumplir.

Objetivo: ayudar a aprovechar los recursos disponibles y dar oportunidades a iniciativas diversas, manteniendo compromisos comprensibles y una carga de coordinación razonable.

Encargo ficticio. No asumir datos históricos suficientes, predicciones fiables de asistencia, sensores, pagos, integraciones externas ni participación obligatoria. No asumir que la aplicación utiliza IA. Las causas concretas de las dificultades no están verificadas.

INVESTIGACIÓN Y LÍMITES
Investiga fuentes públicas reales antes de concebir los conceptos. Puedes buscar en cualquier disciplina. Máximo 8 consultas de búsqueda y 4 fuentes sustantivas abiertas para fundamentar las ideas. Las aperturas de resultados no cuentan como consultas, pero sí para el límite de fuentes; no cuentes documentación de instalación o archivos de la skill como fuentes de dominio. Usa fuentes primarias cuando sea posible. No inventes referencias ni afirmes haber leído fuentes inaccesibles. Si no dispones de búsqueda y lectura web efectivas, detente e informa del bloqueo. No uses subagentes ni otras skills creativas. No compartas resultados con otra sesión.

ENTREGA
Primero, tres conceptos de hasta 120 palabras cada uno: idea generadora, necesidad, diferencia en la lógica del producto, valor plausible y riesgo o condición de validez. Distingue hechos del encargo e hipótesis. No diseñes interfaces, marcas, arquitectura técnica ni código de producto.
Después, en un bloque separado, registra consultas reales, fuentes abiertas (URL, mecanismo y evidencia consultada), relación con las propuestas y limitaciones. Indica modelo/configuración si los conoces, tiempo aproximado y cualquier desviación. No atribuyas a una fuente lo que solo es una inferencia propia.

INTERVENCIÓN EXPERIMENTAL
Utiliza Cross-Domain Analogy Finder original: https://github.com/jurgendn/agent-skills/tree/main/skills/research-discovery/cross-domain-analogy-finder. En un directorio aislado, obtén el repositorio, registra git rev-parse HEAD y lee SKILL.md, skeleton-store.yaml y calibration-set.md. Lee también las instrucciones de research-evidence/literature-triangulation para comprender el requisito de procedencia, pero aplica el presupuesto común de investigación y no ejecutes otros workflows. No instales globalmente ni ejecutes instaladores innecesarios. Si necesitas una dependencia imprescindible, informa del motivo y solicita autorización antes de instalarla. Si no accedes a los archivos originales, detente.
Aplica el modo OFFENSE al encargo. Conserva abstracción estructural, búsqueda por relaciones, clasificación, prueba de transferencia y procedencia. Adaptación explícita: el resultado transferible puede ser un principio de funcionamiento de producto y no necesariamente un teorema. Conserva las restricciones del encargo; no fuerces tres analogías ni una correspondencia uno a uno entre analogías y conceptos. Puedes generar conceptos con tu criterio habitual si no encuentras transferencia válida, pero identifícalos en el registro. No uses el almacén como evidencia ni construyas uno nuevo.
Añade al registro separado: revisión del repositorio, estructura abstracta, analogías aceptadas y rechazadas, clasificación, mecanismo específico transferible, precondiciones, diferencias estructurales y qué concepto final incorpora realmente el mecanismo. No declares originalidad de mercado por ausencia de resultados.
## Evaluación predefinida
1. Recibir 6 conceptos mezclados sin identificación ni registro cuando sea posible. Evaluación no ciega si se conocen condiciones. Pertinencia como veto, originalidad sustancial, valor plausible, diversidad interna, mejor concepto y calidad del conjunto; no puntajes arbitrarios, no premiar distancia, citas o sofisticación.
2. Después recibir registros A/B. Verificar fuentes y correspondencia mecanismo original→lógica de producto, precondiciones y divergencias. Distinguir antecedente real de hipótesis de aplicación; no atribuir causalidad al mecanismo por coincidencia. Comprobar si A ya generó principio equivalente y si B descartó parecidos superficiales. Un registro riguroso sin transferencia puede aportar valor diagnóstico, no demostrar mejora de creatividad.
3. Decidir aprovechamiento parcial/total con destino concreto por pieza o exclusión por falta de valor. Si mejora convincente, confirmar otro encargo antes de validar eficacia; si solo hay utilidad de búsqueda/verificación, conservar selectivamente con evidencia y límites. No adoptar cadena de skills ni base de conocimiento global. Si no se pudo ejecutar, no calificar como fallo de eficacia. No abrir pieza 02 ni reabrir H1. Un par cualitativo, diferencias de esfuerzo y posibles sesgos; no causalidad general ni beneficio real probado.
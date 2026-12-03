# VALIRIS — Creative Engine

## Una colección de siete responsabilidades creativas

Versión candidata **0.1.0-rc.1**, construida según el Modelo 4 perfeccionado y las cinco precisiones aprobadas. Puede utilizarse con un solo agente que lea archivos y ejerza los juicios pertinentes. Las especializaciones pueden originar y transformar conjuntamente una posibilidad antes de que exista un producto definido. No forman una secuencia ni requieren activarse todas.

| Especialización | Responsabilidad y acceso operativo | Desarrollo del diseño |
|---|---|---|
| P01 · Concepto creativo | [Idea generadora y lógica de valor](skills/valiris-concepto-creativo/SKILL.md) | [Decisiones P01](docs/design-p01.md) |
| P02 · Soluciones funcionales | [Realidades, mecanismos y capacidades](skills/valiris-soluciones-funcionales/SKILL.md) | [Decisiones P02](docs/design-p02.md) |
| P03 · Arquitectura de la experiencia | [Organización de actividades, relaciones y momentos](skills/valiris-arquitectura-experiencia/SKILL.md) | [Decisiones P03](docs/design-p03.md) |
| P04 · Experiencia del usuario | [Cualidades vividas, agencia y sentido](skills/valiris-experiencia-usuario/SKILL.md) | [Decisiones P04](docs/design-p04.md) |
| P05 · Conceptos de interacción | [Cómo se actúa, se percibe y se asumen consecuencias](skills/valiris-conceptos-interaccion/SKILL.md) | [Decisiones P05](docs/design-p05.md) |
| P06 · Conceptos de interfaz | [Representación, trabajo mental y posibilidades perceptibles](skills/valiris-conceptos-interfaz/SKILL.md) | [Decisiones P06](docs/design-p06.md) |
| P07 · Dirección artística | [Concepción sensible y composición con valor propio](skills/valiris-direccion-artistica/SKILL.md) | [Decisiones P07](docs/design-p07.md) |

Cada paquete contiene un `SKILL.md` sustantivo, `references/constitution.md`, `references/questions.md` y metadatos de interfaz. Los siete comparten la [orientación](shared/orientation.md), el [contexto de continuidad](shared/context.md), [accesos interdisciplinarios](shared/interdisciplinary.md) y el [índice del patrimonio completo](shared/knowledge-index.md).

## Empezar y continuar

Utilizar el repositorio completo o la distribución materializada que genera `scripts/build.py`. Las carpetas individuales dependen de recursos compartidos y del patrimonio del repositorio; copiarlas solas rompe esa relación. El [manual de uso y distribución](docs/04-runtime-and-distribution.md) explica el acceso por archivos, la exposición prevista para Codex y la comprobación técnica real, incluido el bloqueo de inicio del anfitrión observado durante esta construcción.

El agente debe recibir la orientación común y recuperar la especialización pertinente. Tener un archivo disponible, cargarlo, ejercer su juicio y adoptar una propuesta son hechos distintos. La colección no implementa invocación mutua, memoria autónoma ni orquestación automática. La persistencia se realiza mediante contexto explícito y archivos cuando la tarea lo necesita.

## Fundamento y examen

- [Mandato íntegro del propietario](docs/00-owner-mandate.md) y [aprobación arquitectónica](../architecture/12-owner-architecture-approval.md).
- [Decisiones de integración](docs/02-integration-decisions.md) y [procedencia y reutilización](docs/03-provenance-and-reuse.md).
- [Inventario canónico](evidence/knowledge-inventory.json), [correspondencia operativa](evidence/operative-correspondence.json) y [base histórica inmutable](evidence/source-baseline.json).
- [Verificación interna](docs/05-verification-report.md), [revisión transversal](docs/06-transversal-review.md) y [ejercicios conservados](evidence/exercises/README.md).
- [Representación de la colección construida](evidence/lucid/README.md), separada del mapa de arquitectura previamente aprobado.
- [Informe al propietario](docs/07-owner-report.md), [expediente de auditoría](audit/README.md) y [continuidad](docs/01-construction-state.md).

Las pruebas documentales no demuestran superioridad creativa, usabilidad, recepción artística ni eficacia causal. Las comprobaciones y los ejercicios de esta construcción son internos. La aceptación definitiva y la auditoría independiente siguen siendo posteriores.

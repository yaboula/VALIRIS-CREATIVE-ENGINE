# Expediente para auditoría crítica independiente

## Recuperar una revisión y fijar el objeto

El objeto es la colección candidata `0.1.0-rc.1` bajo `collection/`, junto con su exposición de proyecto y sus relaciones con el patrimonio histórico. Fijar primero el commit de la entrega recibido del propietario, en lugar de auditar una rama que puede cambiar. La revisión de arquitectura aprobada es `70fe95900ea593422c5dcc67c5260bb52b0a1c91`; la primera publicación sustantiva de los siete paquetes es `76252b573e9bfaf1bdc7df9cb57b7d5c55080048`. Las revisiones siguientes contienen comprobaciones y precisiones declaradas, no cambios retrospectivos de las fuentes.

```bash
git clone https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE.git
cd VALIRIS-CREATIVE-ENGINE
git log --oneline -8
git status --short
git rev-parse HEAD
```

Registrar el commit efectivamente auditado y cualquier modificación local antes de interpretar una evidencia. Las rutas de trabajo absolutas que aparecen en algunos inventarios de agentes describen dónde ocurrió esa ejecución; no son dependencias de la colección. Los accesos operativos son relativos al repositorio.

Esta guía organiza la recuperación. No prescribe un método de auditoría ni solicita confirmar las conclusiones de quien construyó la candidata. El auditor puede cambiar el foco, buscar contraejemplos, cuestionar la partición o rechazar las interpretaciones de nuestros informes.

## Autoridad, antecedentes y fuentes

| Objeto | Acceso |
|---|---|
| Mandato de construcción íntegro | [00-owner-mandate.md](../docs/00-owner-mandate.md) |
| Aprobación y cinco precisiones | [12-owner-architecture-approval.md](../../architecture/12-owner-architecture-approval.md) |
| Arquitectura perfeccionada | [Deliberación 02](../../architecture/deliberation-02/README.md) |
| Patrimonio original transferido | [Master transfer](../../research/29-creative-engine-master-transfer.md) |
| Anexo de conocimiento | [Transfer knowledge annex](../../research/piece-08/12-transfer-knowledge-annex.md) |
| Adaptación contractual aprobada | [contracts-adaptation.json](../../architecture/deliberation-02/evidence/contracts-adaptation.json) |
| Base física inmutable | [source-baseline.json](../evidence/source-baseline.json) |
| Inventario de 53 unidades, ocho enriquecimientos y atlas | [knowledge-inventory.json](../evidence/knowledge-inventory.json) |
| Patrimonio Creative y acceso profundo | [knowledge-index.md](../shared/knowledge-index.md) |

Los documentos históricos conservan su fecha y formulación. Leer una propuesta previa con la aprobación posterior no exige reescribirla. H05 no está resuelto por esta entrega. Tampoco se presupone que archivos finales de auditorías anteriores estén disponibles si su existencia no fue comprobada.

## La colección que debe examinarse

La [entrada general](../README.md) lleva a los siete núcleos y diseños. Cada paquete tiene tres niveles próximos: `SKILL.md`, `references/constitution.md` y `references/questions.md`. El [manifiesto](../manifest.json) identifica versión, rutas, alcance y límites de ejecución. [Orientación](../shared/orientation.md), [contexto](../shared/context.md) y [relaciones interdisciplinarias](../shared/interdisciplinary.md) son parte operativa del objeto, no documentación opcional de autoría.

La [correspondencia completa](../evidence/operative-correspondence.json) deriva de `coverage-p01.json` a `coverage-p07.json`. Cada relación declara fuente, contribución, ubicación y límites. Comprobar que un ancla existe sólo verifica su localización: es legítimo concluir que el contenido al que apunta no incorpora suficientemente el conocimiento, aun si el programa devuelve cero errores.

Los [diseños](../README.md#una-colección-de-siete-responsabilidades-creativas) explican selecciones y alternativas; las [decisiones de integración](../docs/02-integration-decisions.md) y la [revisión transversal](../docs/06-transversal-review.md) explican costes y encuentros. El [informe al propietario](../docs/07-owner-report.md) es una interpretación de la entrega, no evidencia independiente.

## Qué afirmaciones pueden refutarse y cómo localizar su apoyo

| Afirmación de la entrega | Evidencia para examinar | Qué la pondría en cuestión |
|---|---|---|
| Los 417 archivos históricos permanecen idénticos | Base con SHA-256, árbol Git, verificador | Una diferencia de contenido o ausencia, o una base que omita un archivo de la revisión aprobada |
| Existen siete responsabilidades intelectuales sustantivas | Núcleos, constituciones y contratos | Pérdida de una responsabilidad, distinciones falsas, mecanismos nominales o contribuciones intercambiables |
| Las 53 unidades, ocho enriquecimientos y atlas tienen acceso y correspondencia | Inventario, 62 entradas agregadas y evidencias por paquete | Acceso roto, mapeo vacío o ubicación que no sostenga lo que declara |
| El origen y el cierre pueden ser parciales | Instrucciones y E01/E02/E03/E07 | Una puerta secuencial, una propagación obligatoria o una dificultad sistemática de cerrar localmente |
| La colaboración puede generar una posibilidad | Relaciones comunes y E02/E04/E06 | Las otras responsabilidades sólo glosan una decisión ya fijada o nunca cambian el objeto concebido |
| La autoridad no se deduce de madurez o fundamento | Contexto, revisión RCI-03 y E05/E08 | Sustitución silenciosa de dirección o aprobación redundante dentro de una delegación clara |
| Hay continuidad por archivos | Contexto explícito de E05 y respuesta posterior | La información decisiva no sobrevive o su ausencia se convierte en una decisión inventada |
| La distribución conserva fuentes y acceso | Generador, `DISTRIBUTION.json` de una exportación y comprobación portable | Copias divergentes, enlaces a scratch, recursos ausentes o sobrescritura indebida |
| Hubo ejercicios efectivos con contexto nuevo | Consignas, manifiestos, respuestas e inventarios | Inconsistencias de versiones, afirmaciones de lectura no sostenibles o conclusiones no presentes en las respuestas |
| No está certificado el uso nativo | Registro de cuatro intentos y resultado no satisfactorio | Una presentación de esa limitación como descubrimiento o turno exitoso |
| Existe representación global local | Especificación, SVG/PNG, readback y revisión visual | Texto que atribuya llamadas, automatización, aceptación o creación remota inexistentes |

Estas preguntas no cubren todos los defectos posibles. La auditoría puede proponer casos y criterios que la construcción no anticipó. No se proporcionan puntuaciones de creatividad ni un umbral de aceptación artificial.

## Reproducir comprobaciones documentales y técnicas

Desde la revisión fijada, con Python 3.10+ y PyYAML 6:

```bash
python3 collection/scripts/validate.py --report /ruta/de/evidencias/structural.json
python3 collection/scripts/build.py --out /ruta/nueva/valiris-portable
python3 /ruta/nueva/valiris-portable/collection/scripts/validate.py \
  --root /ruta/nueva/valiris-portable \
  --report /ruta/de/evidencias/portable.json
```

El destino de la exportación debe estar vacío o no existir y quedar fuera de la fuente. La salida completa incluye los históricos, la colección y exposición materializada, con hashes en `DISTRIBUTION.json`. El verificador no comprueba disponibilidad actual de todas las URLs externas ni la calidad intelectual de un pasaje. Los problemas heredados de enlaces se informan aparte para no alterar una fuente histórica por conveniencia.

En una instalación Codex que pueda iniciar normalmente:

```bash
python3 collection/scripts/check_discovery.py --report /ruta/de/evidencias/native.json
```

Sólo una respuesta nativa satisfactoria permite certificar el catálogo en ese entorno. Después sigue siendo distinta la comprobación de carga y de ejecución de un turno. El [manual técnico](../docs/04-runtime-and-distribution.md) explica el protocolo, las ubicaciones de estado documentadas y la razón por la que aquí no se completó. No copiar autenticación ni cambiar permisos para convertir ese bloqueo en un éxito aparente.

## Examinar los ejercicios sin confundir sus versiones

El [registro de casos](../evidence/exercises/README.md) lleva a ocho consignas y respuestas. Los siete primeros usaron el núcleo del checkpoint sustantivo; su [manifiesto](../evidence/exercises/first-seven-run-manifest.json) fija 33 archivos. [E08](../evidence/exercises/E08-run-manifest.json) fija la versión con cuatro núcleos precisados. La ampliación equivalente de la constitución P02 es posterior a E08 y fue comprobada por lectura y estructura; no se atribuye una ejecución que no ocurrió.

Las respuestas originales permanecen íntegras. Los inventarios de recursos los declararon los agentes que ejecutaron cada caso; incluyen lecturas parciales y recuperaciones de salidas truncadas. No sustituyen una traza nativa del anfitrión. La consigna sustantiva se conserva, y los manifiestos explican la instrucción común de trabajo; no se pretende reproducir byte a byte la envoltura interna de la plataforma.

Para un examen diferente pueden repetirse casos con una sesión nueva, inventarse situaciones adversas o contrastarse con otros modos de trabajo. Nuestra selección fue intencional e interna. La ausencia de una conducta problemática en ocho respuestas no acredita una tasa general de éxito. Si se busca superioridad causal, será necesario diseñar evidencia comparativa apropiada; este expediente no la contiene.

## Revisiones, correcciones y límites pendientes

El [informe crítico original](../evidence/internal-critical-review.md) fue escrito sin leer ejercicios ni evaluaciones de integración. La [nota de resolución](../evidence/internal-critical-review-resolution.md) conserva inspección inicial, actualización posterior y hashes. El [registro de cambios](../evidence/refinements.json) permite verificar las precisiones sin sustituir el juicio original por una narración de éxito.

Permanecen pendientes el catálogo y el turno nativos en un anfitrión funcional, las afirmaciones sobre uso sostenido y eficiencia, la evaluación ante materiales y personas reales, y cualquier comparación causal. La creación remota de Lucid no ocurrió: el [recibo](../evidence/lucid/creation-receipt.json) conserva el rechazo automático y la [representación local](../evidence/lucid/README.md) entrega lo revisable. No se ha modificado la reserva H05, las auditorías históricas, las 42 unidades de Realization ni la suspensión de Creative Behavior.

La aceptación final corresponde al propietario después de su proceso de auditoría. La evidencia de esta carpeta autoriza a examinar y refutar las afirmaciones de la construcción; no constituye esa aceptación.

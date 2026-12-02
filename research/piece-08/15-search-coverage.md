# P08 — Cobertura efectiva de búsqueda y límites, continuidad 03

Fecha de las consultas y lecturas: 2026-12-02. Este documento registra trabajo realizado. El [log estructurado de trece consultas](evidence/15-search-log.json) conserva términos exactos, vías, resultados recuperados y valoración. Recuperar un resultado de buscador no equivale a leer su fuente ni demostrar pertinencia.

## 1. Base y selección

Se utilizó el inventario histórico completo de **790 rutas en 36 repositorios**, junto con maestro, anexo, estudios anteriores, contratos y R01–R04. Un filtro reproducible del campo `ruta` produjo 151 coincidencias léxicas; el [registro del filtro](evidence/15-inventory-screen.json) conserva expresión y filas. No son 151 unidades leídas o pertinentes. La búsqueda por nombres se complementó con lectura de dependencias, referencias cruzadas y variantes para no confundir colecciones, distribuciones y conocimientos independientes.

La expresión usada fue `(invent|ideat|brainstorm|concept|product|architect|interaction|state-machine|visuali[sz]|information|sensemaking|art-direction|aesthetic|composition|typograph|motion|creative)`. Puede perder títulos metafóricos y mecanismos formulados de otra manera; no se usa como exclusión definitiva. Entre las rutas localizadas pero no leídas en esta continuación quedan 0031, 0035, 0110–0111, 0128, 0328/0344/0366, 0631, 0696 y 0755/0766/0767. Conservan su estado histórico.

Las seis lecturas pendientes destacadas en continuidad 02 recibieron trabajo: Shreyas critique, MengTo brand worlds y Owl illustration se cerraron documentalmente; Taste, Impeccable y Apple avanzaron con delimitación y pendientes explícitos. Se amplió a design-ui y breadboarding por dependencias y oportunidades concretas. OOUX y NTCoding son incorporaciones de contenido descubierto, no selecciones por popularidad.

## 2. Consultas efectivas y qué permitieron afirmar

Se usaron búsquedas Firecrawl developer/web, recuperación GitHub primaria y motores web para resolver lagunas o contrastar afirmaciones. Consultas públicas genéricas; no se enviaron documentos privados del propietario. El log conserva las URLs de resultados y su condición de pista; el [registro reconciliado](14-candidate-reconciliation.md) identifica las fuentes que sí se leyeron.

| Consulta | Términos o foco exacto | Resultado efectivo y límite |
|---|---|---|
| Q01 | `agent skill product invention functional decomposition constraints analogy causal mechanism design` | Seis pistas heterogéneas; se leyó oma-brainstorm/TRIZ-lite. No se excluyeron las demás por snippet. |
| Q02 | `agent skill information architecture conceptual model direct manipulation state machine creative tools` | Derivó hacia diagramas técnicos y generación. Cobertura insuficiente, no ausencia demostrada de mecanismos de experiencia. |
| Q03 | `agent skill uncertainty visualization external cognition visual encoding sensemaking` | 0631, directorios y referencia cruzada a NTCoding; se verificó y estudió NTCoding, no toda la familia encontrada. |
| Q04 | `"SKILL.md" "object-oriented UX"` | OOUX, alias resuelto y unidad estudiada; directorios usados como pistas. |
| Q05 | `"SKILL.md" "direct manipulation" "undo"` | Paper de posición y directorio de una skill basada en Norman. El paper se leyó como fuente complementaria, sin confirmar biblioteca publicada ni eficacia. |
| Q06 | `"SKILL.md" "juicio estético" OR "创意" "交互"` | Principal chino de qiaomu-design leído. Es una incursión multilingüe, no cobertura de todos los idiomas. |
| Q07 | `"SKILL.md" "art direction" "visual grammar"` | Cuatro pistas de dirección visual/motion; principales no leídos. No se contabilizan como fuentes cualificadas. |
| Q08 | `"breadboarding" "blocking test" "SKILL.md"` | Recuperación no pertinente en developer search. Se cambió de vía, sin simular resultado. |
| Q09a | `"breadboarding" "SKILL.md" "Blocking Test"`, GitHub | Localizó rjs; los archivos y un diff completo demostraron equivalencia de cuerpo con Shreyas. |
| Q09b | `site.ooux.com "16" "ORCA"` | Atribución oficial, sin resolver número actual de pasos; motivó Q10a. |
| Q09c | `"Cleveland" "McGill" "Graphical perception" 1984 paper` | Resumen e introducción primaria. Alcance de precisión cuantitativa acotado; no lectura íntegra del artículo ni generalización a toda representación. |
| Q10a | `site.ooux.com "16-step" OR "16 steps" OR "16 steps of ORCA"` | Página oficial X-ray UX abierta: 16 pasos; la adaptación tiene 15. No libro/curso leído ni identificación inventada del paso diferente. |
| Q10b | `site.d3js.org/d3-force "velocity Verlet"` | Documentación oficial del módulo consultada para corregir simplificación técnica; sin benchmark ni evaluación visual del ejemplo. |

Los IDs completos del log llevan prefijo `P08D-`. Los términos `site.ooux.com` y `site.d3js.org` se conservan como fueron consultados, sin corregir retrospectivamente el registro. Las URLs primarias efectivamente abiertas aparecen en el log y expedientes.

Directorios y referencias cruzadas consultados o recuperados como vías: skills.sh, SkillsLLM, uichemy, mcpmarket y recomendación de `aboul3ata/lazyweb-skill`. Su descripción, ranking o licencia indexada no sustituyeron el contenido ni LICENSE de la fuente primaria. Se recuperaron repositorios pequeños y una fuente original china; no se dependió solo de grandes colecciones.

## 3. Lecturas directas y contrastes adicionales

Las tres ramas de investigación leyeron fuentes GitHub fijadas, archivos de contexto, licencias, referencias y código estático según cada expediente. No todas proceden de una nueva consulta de buscador: varias completan unidades preseleccionadas. Se examinaron visualmente cinco JPG de S011 y dos imágenes de S015. El texto de una descripción o la existencia de un archivo no se contó como examen visual.

Se contrastaron afirmaciones normativas seleccionadas de S016/S017 con documentación primaria W3C y Apple: [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Understanding Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) y [HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility.md). No se declara lectura íntegra de toda WCAG ni toda HIG por abrir una página. El contraste puntual y la discrepancia observada quedan en los expedientes, con separación de guía de plataforma y definición normativa.

Las dos referencias de shreyas/rjs se compararon como textos completos; los scripts rjs se leyeron estáticamente. El paquete OOUX se inspeccionó como contenedor y se compararon sus tres entradas. El análisis del script extractor Apple describe filtros y pérdida de material visual; no se ejecutó el script ni se afirmó equivalencia total del corpus con la guía original.

### Fuentes complementarias, fuera del cómputo de skills

| Fuente | Tipo y cobertura | Uso legítimo en este avance |
|---|---|---|
| [Automating the Application of HCI Principles, versión 1](https://arxiv.org/html/2610.02369v1) | Texto HTML completo recuperado, referencias y apéndices; figuras no examinadas visualmente por separado. Propuesta de marco y agenda. | Pista para manipulación, modelos de tarea y principios HCI. No confirma biblioteca de skills disponible ni experimento de eficacia. |
| [OOUX oficial](https://ooux.com/offerings/xrayux) | Texto de página oficial; no curso o libro. | Contraste de atribución y número de pasos; no revisión íntegra de ORCA. |
| [Cleveland/McGill 1984](https://doi.org/10.1080/01621459.1984.10478080) | Resumen e introducción; artículo completo no estudiado. | Acotar la afirmación sobre extracción cuantitativa. No usarlo para declarar superioridad universal de un canal. |
| [D3 Force](https://d3js.org/d3-force) | Explicación oficial del módulo; ejemplo visual no evaluado. | Exactitud de la descripción técnica. No prueba de adecuación de un layout a una pregunta de producto. |
| W3C y Apple, enlaces anteriores | Consulta selectiva de criterios y páginas. | Contraste normativo y de plataforma, sin convertir todas las recomendaciones en universales. |

## 4. Pistas abiertas y sesgos de la búsqueda

El log conserva ecnu-icalk/autoskill, xfstudio/skills, cerredz/vidbyte-skills/analogy, wanshuiyin/auto-claude-code-research-in-sleep/invention-structuring, rysweet/amplihack/engineer-analyst, k-dense-ai/scientific-agent-skills, kmalakoff/sensemaking, wondelai/skills a través de directorio, ur-grue/autopunk-media-skills, art-direction de skillsdirectory, visual-style-direction de typingmind y geekjourneyx/hyperframes-motion-director. **Son pistas, no exclusiones ni fuentes completas.** Si una promete otro enfoque, la continuidad debe leer su mecanismo antes de decidir valor o redundancia con R02/R04.

La búsqueda sigue sesgada hacia ecosistemas de agentes de programación, documentos en inglés y superficies web. El chino aporta un caso material; no resuelve diversidad cultural, tipográfica o de tradiciones artísticas. Tampoco se agotaron marketplaces, comunidades de apps nativas, herramientas creativas, prácticas editoriales, aprendizaje, colaboración o interacción espacial. Las lecturas de Apple y fuentes relacionales amplían escenarios, pero no equivalen a cubrir esos ámbitos.

No se declara saturación de mecanismos dentro de las seis direcciones. Hay **redundancia localizada** en crítica genérica y prevención de clichés: S013 y el subconjunto leído de S014 remiten a patrimonio ya presente. Eso justifica no añadir K redundantes, no terminar búsqueda artística o crítica en general. La invención funcional, la interacción compleja y el juicio sensible conservan preguntas no resueltas en el [mapa 13](13-research-coverage-and-questions.md).

## 5. Bloqueos y trabajo pendiente son estados diferentes

| Caso | Estado observado | Consecuencia |
|---|---|---|
| D034 `vasilyu1983/AI-Agents-public` | API GitHub volvió a responder 404 el 2026-12-02; recuperación web alternativa no produjo contenido utilizable. | No afirmar si fue borrado, privado, renombrado o denegado. No se estudió. Mantener pista y pedir copia solo si se vuelve material para la investigación. |
| Referencia original y V1 de S011 | No distribuidas en el material consultado. | No se demuestra proximidad bilateral, transformación respecto de original ni mejora V1→V2. |
| S007, ejemplos HTML y capturas | Parcialidad heredada; no se completó el examen visual en esta continuación. | Conservar estado limitado y reanudar desde el expediente fijado, sin contar capturas como vistas. |
| Taste, Impeccable, Apple | Archivos disponibles e inventariados, con lectura material pendiente. | No llamarlos bloqueados ni completos. Manifiestos y cursor identifican qué falta. |
| OpenAI, SvaraNova, oma y qiaomu | Contenido preliminar leído, dependencias pendientes. | No asignar cierre por haber abierto el principal o el árbol. |
| Licencia o atribución sin resolver | Situación específica por fuente, no bloqueo de toda lectura. | Conservar análisis propio y no asumir derecho de copia literal o independencia intelectual. |

La sesión entrega resultados documentales sólidos y un [punto exacto de reanudación](17-study-checkpoint.md). No promete continuación fuera de sesión, no propone todavía cierre de P08 y no traslada las rutinas de las fuentes al funcionamiento de Creative Engine.

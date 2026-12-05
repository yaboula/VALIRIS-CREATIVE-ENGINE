# Estudio de Realization RC2 para la integración interna de VALIRIS

## Resultado y alcance

La conexión intelectual entre concepción y realización ya está constituida con bastante precisión. Conviene conservarla y darle una entrada conjunta: la integración adicional necesaria es principalmente descubrimiento de las doce responsabilidades, orientación vigente, continuidad compartida sin duplicación y distribución autónoma verificable. No hace falta otro motor, supervisor, formato obligatorio de proyecto ni pipeline.

Fuente examinada directamente: repositorio local `github-independent-readback`, revisión canónica `558b1c7ec45a7c4ed9dc1b2c8a5f61851ed58e38`. La revisión existe y el árbol de trabajo permaneció limpio al terminar este estudio. Se leyeron íntegramente 45 archivos: cinco núcleos, sus doce referencias próximas, siete documentos de adaptadores, orientación/puente/continuidad/índice, instrucciones aplicables, dos documentos arquitectónicos de Misión 1, ambos casos y los instrumentos de catálogo, selección, construcción, integridad y reconstrucción pertinentes. El registro `realization_reading_register.json` conserva rutas y hashes; no acredita eficacia experimental de las especializaciones.

El inventario y los mecanismos de acceso al corpus profundo se comprobaron. No se afirma una nueva lectura exhaustiva de los 279 originales históricos, ni una nueva auditoría de RC2. Los dictámenes y reservas vigentes deben conservarse tal como los identifica el propietario.

## 1. Mecanismos existentes que deben reutilizarse

| Necesidad de la misión | Fuente ya constituida | Qué resuelve | Integración adicional suficiente |
|---|---|---|---|
| Una inteligencia con varias responsabilidades | `realization-engine/mission-02/shared/orientation.md` | Un agente activo conserva objeto, intención y evidencia; las cinco entradas no son procesos ni etapas. | Un punto de entrada que haga descubribles las siete Creative y las cinco Realization. |
| Autonomía de oficio y respeto de decisiones | `shared/creative-bridge.md`; `realization-engine/05-creative-realization-boundary.md` | Distingue referencia, boceto, muestra adoptada, activo y exploración; reconoce libertades ya concedidas. | Enlazarlo desde la orientación conjunta y hacer recuperables las especializaciones Creative pertinentes al cambio. |
| Retroalimentación material | `creative-bridge.md`, apartado «Cuando el material obliga a reconsiderar»; `05-creative-realization-boundary.md`, apartados 5 y 6 | Conservar el estado que revela el límite, desarrollar una alternativa y distinguir exploración de adopción según autoridad vigente. | Ejercicio nuevo que registre realmente descubrimiento, alternativa y consecuencia; no otro contrato abstracto. |
| Continuidad | `shared/continuity.md` y contexto vivo de Creative | Objeto/revisión; intención/autoridad; estado reproducible; intervención/evidencia; pendiente concreto. | Explicar que ambos son vistas compatibles del mismo contexto de proyecto. Un único soporte existente puede bastar. |
| Lectura progresiva | Cinco `SKILL.md` + tablas de recursos próximos + `shared/heritage-index.md` | Núcleo constitutivo → referencia pertinente → capítulo aplicado/unidad histórica → procedencia. | Conservar rutas locales completas y un catálogo unido. |
| Disponibilidad frente a uso | Orientación, continuidad y `adapters/observation.md` | Disponibilidad, descubrimiento, carga, ejecución, observación y persistencia son hechos distintos. | Añadir en evidencias de la integración la contribución concreta de una lectura a una decisión y artefacto. No convertirlo en diario obligatorio. |
| Utilización fuera de Creative | Puente y apartado 7 de la frontera M1 | Empezar desde una aplicación existente; distinguir intención inferida de decisión aprobada; conservar virtudes. | Documentar esta entrada en las instrucciones conjuntas. |
| Recuperar originales divididos | `scripts/materialize_archive.py` | Verifica parte, tamaño, SHA-256 completo y confinamiento; reconstruye sin red ni sobrescribir un archivo distinto. | Reutilizar su contrato y conservar los índices/partes originales. |

El catálogo existente (`scripts/catalog.py`) lista metadatos y lee un núcleo por nombre. Su opción `--find` hace coincidencia textual sobre nombre/descripción. Es una búsqueda explícita, no un selector semántico de especializaciones y no debe presentarse como activación automática. Para el catálogo conjunto basta recuperar nombres, descripciones, responsabilidades y rutas; la pertinencia la juzga el agente a partir del problema y decisiones existentes.

## 2. Identidad propia de las cinco especializaciones

Las cinco entradas tienen sustancia que se perdería al reducirlas a buenas prácticas generales. Deben conservarse completas.

| Especialización | Discriminaciones que constituyen su juicio | Recursos próximos completos |
|---|---|---|
| `valiris-realizacion-visual` | Atención, pertenencia y lectura son relaciones distintas; caja, contorno, masa óptica y área operable no se intercambian; la adaptación conserva relaciones, no píxeles. | `composition-and-type.md`, `color-image-and-matter.md`, `responsive-craft.md` |
| `valiris-interaccion-acceso` | Referente y versión de una acción; foco, selección, previsualización y compromiso; alternativas sobre la misma operación; recuperación con alcance. | `operations-and-continuity.md`, `access-and-input.md` |
| `valiris-movimiento-medios` | Tiempo operativo separado de presentación; continuidad de posición distinta de velocidad; interrupción y control; significado material de pausas, motivos y encuentros. | `temporal-mechanics.md`, `composition-and-media.md` |
| `valiris-ingenieria-realizacion` | Identidad, autoridad, duración y proyección del estado; respuestas obsoletas; persistencia ante formatos desconocidos; cálculo residual y causas editables; ingeniería al servicio de la relación. | `state-and-recovery.md`, `computational-representations.md`, `rendering-and-performance.md` |
| `valiris-diagnostico-perfeccionamiento` | Objeto, condición, acontecimiento y consecuencia; causas rivales y prueba discriminante; intervención suficiente con virtud protegida; evidencia ajustada a la afirmación. | `causal-investigation.md`, `material-judgment.md` |

Estas referencias viven bajo `realization-engine/mission-02/skills/<nombre>/references/`. Las relaciones transversales son explícitas: visual integra geometría, foco y tiempo; interacción comparte operaciones con ingeniería; movimiento separa semántica y presentación; diagnóstico recupera oficio según la causa, sin convertirse en tribunal ni paso de cierre universal.

No existe una frontera válida «Creative hace arte; Realization hace código». La frontera canónica es responsabilidad y autoridad. Realization desarrolla composición, imagen, ritmo y posibilidades materiales; Creative puede utilizar bocetos materiales para concebir. La integración debe mantener esa productividad sin borrar la diferencia entre refinamiento y cambio de una relación adoptada.

## 3. Patrimonio, contratos y adaptadores

`shared/heritage-index.md` conserva las 42 identidades históricas de `71834e4b155cb9f1bed11a95738e2a6b25c3ee2c`: RE-M01–M07, RE-T01–T06, RE-O01–O08, RE-C01–C09, RE-A01–A05 y RE-E01–E07. Las unidades completas viven en los seis capítulos de `research/piece-08/consolidated/realization/`. El índice los enlaza por ancla y conecta cada problema con recursos de aplicación.

Los seis capítulos aplicados de Misión 1 permanecen en `realization-engine/knowledge/`: oficio visual, experiencia/accesibilidad, sistemas frontend, adaptadores, movimiento/medios y observación/perfeccionamiento. El conjunto protegido completo son 279 archivos: 250 de P08 y 29 de Realization previo a Misión 2. El cierre operativo añade otros fundamentos locales alcanzados por sus enlaces. No deben confundirse esos 279 archivos protegidos con todo el contenido operativo: son una base incluida íntegramente, no la selección completa.

Los contratos operativos no requieren un nuevo directorio de contratos. Están desarrollados en la frontera entre motores, el puente, continuidad, núcleos y recursos. Por ejemplo, la correspondencia intención→acción→efecto se implementa en interacción; origen/revisión/efectos en ingeniería; significado temporal en movimiento. Inventar otro contrato que repita esas relaciones añadiría divergencias sin resolver una carencia observada.

Los seis adaptadores más su índice son `native-web.md`, `typed-react.md`, `next-server.md`, `styling-primitives.md`, `motion.md`, `observation.md` y `README.md`. Cubren HTML y los once nombres tecnológicos previstos, con profundidad desigual declarada. Las recetas React, Next, Tailwind, shadcn, Radix, Motion y Storybook son integración documentada; no deben convertirse por empaquetado en stacks ejecutados o certificados. Los ejemplos pequeños JavaScript y las realizaciones nativas tienen comprobaciones delimitadas propias. Conservar también `agents/openai.yaml` como metadato de un adaptador; no atribuirle independencia tecnológica de todo anfitrión ni funcionamiento nativo ya observado.

## 4. Incompatibilidades concretas de entrada y empaquetado

### Orientación histórica que debe quedar contextualizada

La raíz del repositorio describe Creative y llama futuro a Realization. `realization-engine/README.md` describe Misión 1 y su colección todavía futura. El `AGENTS.md` de Misión 2 limita escritura a una rama histórica de RC2, y su README todavía menciona publicación pendiente. Son originales históricos preservados; la misión actual del propietario autoriza otra rama y confirma una situación posterior.

La solución mínima es una orientación integrada vigente que declare el alcance de esta colección y trate esos textos como contexto de sus revisiones, sin reactivar sus misiones. No es necesario alterar la constitución de las skills. La distribución debe tener una raíz propia, una entrada clara y ningún requisito de heredar el AGENTS de Creative de un directorio superior. Si genera una navegación administrativa nueva, su manifiesto debe identificarla como proyección nueva, conservar el hash del documento fuente y evitar presentarla como original aprobado.

### Colisión entre dos raíces generadas

El constructor Realization genera `AGENTS.md`, `START.md`, `DISTRIBUTION.json` y cinco copias en `.agents/skills/`. Rechaza expresamente fuentes históricas que colisionen con esos destinos. No conviene descomprimir dos paquetes en el mismo directorio y aceptar la última copia de esos archivos. Debe haber una sola entrada integrada y una unión deliberada del contenido, con procedencia por archivo.

Las copias de descubrimiento Realization rebasan enlaces hacia el soporte incluido. Una carpeta aislada de skill no conserva el paquete. Mantener la estructura canónica `realization-engine/mission-02/` simplifica las rutas hacia `realization-engine/knowledge/`, `research/piece-08/` y las concepciones Creative.

### Instrumentos con alcance propio

`scripts/verify_distribution.py` fija cinco entradas nativas y comprueba todos los archivos del manifiesto. Por tanto no es un verificador de una raíz integrada de doce entradas. Se conserva sin modificar como instrumento histórico; el verificador nuevo debe comprobar explícitamente la unión de doce, además de hashes, modos, rutas, anclas y procedencias. No reportar un pase de RE como pase conjunto.

`scripts/validate.py --no-preservation` sí puede comprobar el subárbol canónico de cinco entradas en una distribución integrada. La omisión de preservación evita exigir el baseline completo de 582 archivos de otro alcance; la preservación global de la integración debe comprobarse por su propio manifiesto. El validador analiza Markdown, no dependencias arbitrarias de código: incluir por inventario los assets de las aplicaciones es necesario.

## 5. Selección operativa comprobada

Se ejecutó, sin escribir un paquete ni cambiar las fuentes:

```bash
python3 realization-engine/mission-02/resolution-rc2/distribution/build_operational.py --plan
```

Resultado: 570 archivos y 66.382.025 bytes antes de generar la navegación/copias del paquete. Cobertura exacta: 5 núcleos, 12 recursos próximos, 6 capítulos aplicados, 42 unidades históricas y 279 originales protegidos, más Claros y PULSO. El único archivo dividido alcanzado es `evidence/claros/main-journey-trace.parts.json`; el expediente M3 no se incorpora al perfil operativo porque pertenece al desarrollo.

| Grupo de selección | Archivos | Bytes |
|---|---:|---:|
| Operación Misión 2 | 80 | 876.230 |
| Evidencia Misión 2 alcanzada por enlaces | 50 | 34.314.064 |
| Otros fundamentos locales | 190 | 3.935.050 |
| Patrimonio P08 protegido | 250 | 27.256.681 |
| Total | 570 | 66.382.025 |

`build_operational.py::select_sources()` es una pieza especialmente reutilizable: lee semillas operativas, todos los protegidos, archivos implícitos de `cases/`, instrumentos activos y cierre local recursivo; verifica blobs y modos y registra razón de inclusión. No hay que reescribir esa selección por intuición. La nueva integración puede reutilizarla sin mutar el módulo, uniendo después las fuentes Creative necesarias y su cierre. No externalizar enlaces intelectuales a GitHub para ahorrar tamaño.

El constructor RC2 proyecta administrativamente `manifest.json` y README para su perfil. Si se usa directamente el ZIP original, esas diferencias ya están declaradas; si se construye desde Git, registrarlas de nuevo con precisión. Los paquetes de desarrollo conservan evidencia no seleccionada, informes, auditorías y originales. El paquete operativo no debe prometer reconstruir aquello que deliberadamente no contiene.

## 6. Economía de contexto

Medición de los textos actuales: orientación Realization, 5.091 caracteres y 648 palabras separadas por espacios; puente, 5.182 caracteres y 744 palabras; continuidad, 3.201 caracteres y 481 palabras. Los cinco núcleos suman 74.023 caracteres y los doce recursos próximos, 195.830 caracteres. Son medidas textuales, no tokens de un modelo ni costes de ejecución.

Cargar automáticamente todo ese contenido en cada tarea pequeña sería desproporcionado. La orientación integrada debe permitir reconocer una necesidad y abrir el núcleo pertinente. La referencia próxima aparece cuando cambia una decisión; la unidad histórica cuando importa su mecanismo, condición o procedencia. Este acceso no limita la profundidad: una capacidad compleja puede justificar varios núcleos y corpus profundo.

El puente y continuidad no deben copiarse enteros en otra enciclopedia. Basta explicar su compatibilidad con el contexto Creative y enlazar su contenido original. Un registro práctico de una decisión sustantiva puede guardar: objeto/revisión, relación protegida, libertad, lectura que influyó, decisión material, resultado y límite. Un arreglo pequeño puede conservar eso en un párrafo; no exigir un JSON por activación.

## 7. Ejercicios recomendados, todavía no ejecutados en este estudio

### A y D: Mesa de montaje

En coordinación con el estudio Creative, se propone una aplicación local de ensayo de secuencias para una microexposición. Debe mantener una referencia congelada y permitir variar orden/duraciones conservando identidad, notas propias y cambios reversibles. Una transición todavía desconocida se conserva como expresión residual: «12 minutos + traslado por decidir»; no cuenta como cero ni se oculta dentro de un total aparentemente completo. La referencia y el ensayo tienen autoridades distintas. Exportación/importación deben reconstruir lo que prometen y detectar formato no comprendido sin borrarlo.

Lecturas Realization que cambian decisiones concretas: ingeniería E4/E6 y `computational-representations.md` para residual, referencia y argumento en la misma revisión; interacción `operations-and-continuity.md` para ámbitos, transferencia y recuperación; visual `responsive-craft.md` para comparación en ancho estrecho. Movimiento sólo se incorpora si hay una trayectoria o temporalidad que de verdad necesita esa inteligencia.

Pruebas discriminantes: modificar una secuencia y comprobar que la referencia permanece; resolver un hueco y verificar cifras/texto consistentes; dejarlo pendiente y comprobar que el total sigue parcial; deshacer una edición sin borrar una nota posterior; reordenar manteniendo el referente; exportar, recargar e importar; probar una copia de esquema desconocido sin sobrescritura silenciosa. Recorridos por controles reales y examen visual del resultado acompañan a los tests del modelo.

La retroalimentación D sólo debe declararse si ocurre. Por ejemplo, si el primer render estrecho hace casi invisibles fragmentos breves o obliga a recordar las dos variantes, conservar esa manifestación antes de desarrollar una vista por correspondencias. El hallazgo puede abrir una forma de comparar diferencias, además de resolver anchura. Registrar qué cambia de la concepción y por qué cabe en la libertad concedida. Si no surge una oportunidad material sustantiva, no inventarla retrospectivamente para cubrir D.

### B y C: realización de una concepción existente y perfeccionamiento

Claros ya procede explícitamente de `collection/evidence/exercises/E02-representation-response.md` y `E05-continuity-context.md`. Su `cases/claros/CASE.md` conserva intención, relaciones materializadas, procedencia y límites. Es un caso auténtico de puente y permite observar ahora la conservación de fuente, consulta y escritura propia en una distribución independiente.

Una intervención nueva debe hacerse en copia delimitada del ejemplo, manteniendo el canon intacto. Observar una dificultad material real y una virtud —por ejemplo comparación por atributos y carácter de papel—, discriminar su causa y conservar el antes. Corregir sólo esa relación y ejecutar su recorrido cercano. No presentar de nuevo como hallazgo los cinco asuntos cerrados de RC2 ni atribuir al ejercicio actual las pruebas históricas de Claros.

### E: intervención localizada

Elegir una necesidad pequeña realmente observada en el nuevo artefacto: etiqueta cuyo anclaje es ambiguo, cuerpo que corta bajo expansión o foco que pierde presencia en un campo concreto. Registrar un núcleo pertinente y la mínima referencia necesaria, intervenir y comprobar ese estado. No invocar ambos motores por obligación ni producir un expediente paralelo. La evidencia de proporcionalidad puede ser un diff, una observación y la decisión conservada.

## 8. Condiciones de una comprobación honesta

Mantener por ejercicio fuentes exactas leídas, revisión ejecutada, decisiones relevantes, artefactos originales, entorno y resultado. Distinguir selección razonada de ejecución de un catálogo; carga de un núcleo de contribución observable; fuente histórica de evidencia nueva. Las comprobaciones de interacción deben usar los controles. Preparaciones sintéticas de errores de almacenamiento o datos límite deben estar declaradas.

Las reservas siguen independientes: activación nativa, superioridad comparativa, maestría extraordinaria general, profundidad tecnológica desigual, recepción humana, accesibilidad observada en alcance limitado, hardware físico y otros motores. Chromium headless, teclado automatizado, DOM, trazas y capturas no levantan todas esas reservas. Una nueva autoverificación de integración no es un dictamen independiente.

## Decisión recomendada al responsable de integración

Conservar los cinco núcleos, doce referencias y patrimonio sin cambios intelectuales; reutilizar el puente, continuidad, selección y recuperación ya existentes. Añadir una raíz conjunta breve con doce accesos, catálogo neutral, instrucciones de entrada y manifiesto de unión; medir y verificar el paquete fuera del repositorio. Concentrar el esfuerzo nuevo en realizaciones que hagan visible el juicio combinado y en persistencia recuperable. Esta intervención resuelve la integración sin reconstruir el motor.

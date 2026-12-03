# Informe de verificación interna

Fecha: 3 de diciembre de 2026. Candidata: **0.1.0-rc.1**. La verificación distingue hechos documentales, estructura, comportamiento de las herramientas de distribución, ejecución de razonamiento y juicio cualitativo. No es auditoría independiente ni prueba de superioridad creativa.

## Resultado y límites materiales

La colección está construida y expuesta por archivos; su corpus y correspondencias pasan las comprobaciones estructurales. Se generó una copia completa en otra ubicación y se verificaron integridad y referencias. Agentes con contexto nuevo recibieron efectivamente la orientación y recursos, desarrollaron encargos simples y complejos y conservaron sus respuestas. Una revisión crítica documental localizó tres precisiones, tratadas sin cambiar la arquitectura.

El catálogo y un turno de **Codex nativo no llegaron a iniciarse en este anfitrión**. El error ocurre antes de observar comportamiento de la colección. La creación del documento remoto de **Lucid fue rechazada por revisión automática**; se conservaron tres láminas locales, especificación y recibos. Ambos límites permanecen visibles y no impiden examinar la entrega por archivos. H05 continúa pendiente y no se confunde con estos bloqueos nuevos.

## Evidencia por clase

| Clase | Qué se hizo realmente | Qué puede sostener |
|---|---|---|
| Documental | Lectura, adaptación, correspondencia con contratos y patrimonio; revisión crítica dirigida | Localización de fundamentos, diferencias y riesgos; no preservación intelectual perfecta por recuento |
| Estructural | Verificación de paquetes, inventario, fuentes, enlaces, anclajes y exposición escrita | Identidad, presencia y acceso documental en la copia comprobada |
| Técnica de distribución | Ejecución del generador en otra ubicación, copia física, hashes y guardas de escritura | Portabilidad de archivos y comportamiento observado del generador |
| Técnica del anfitrión | Intentos de App Server, CLI y conexión al servidor existente | Bloqueos observados antes de catálogo o turno; no descubrimiento nativo exitoso |
| Ejercicio conceptual | Encargos ficticios desarrollados con mecanismos, escenas y alternativas | Concepciones que pueden juzgarse; no productos que hayan funcionado |
| Ejecución efectiva | Agentes nuevos leyeron recursos y produjeron respuestas conservadas | Uso por lectura explícita en esos casos; no instalación nativa ni memoria automática |
| Observación cualitativa | Examen de respuestas y revisión documental con contexto nuevo | Hallazgos internos situados, refutables y limitados |
| Hipótesis pendiente | Beneficio creativo, recepción, coste de contexto, generalización y desempeño del anfitrión | Preguntas para comprobaciones posteriores |
| Evidencia experimental | No hubo estudio comparativo o causal | No se afirma superioridad, eficacia general ni validación independiente |

## Integridad y correspondencia

El [verificador reproducible](../scripts/validate.py) y la [evidencia estructural](../evidence/structural-verification.json) comprueban:

| Elemento | Resultado conservado |
|---|---:|
| Archivos históricos idénticos a la base | 417 de 417 |
| Unidades Creative | 53 |
| Enriquecimientos | 8 |
| Atlas | 1 |
| Unidades Realization preservadas aparte | 42 |
| Dossiers de investigación | 31 |
| Dossiers complementarios | 8 |
| Formulaciones históricas | 129 |
| Controles adicionales históricos | 509 |
| Relaciones históricas de trazabilidad | 1.485 |
| Filas contractuales adaptadas | 54 |
| Citas contractuales exactas comprobadas | 66 |
| Elementos de conocimiento con correspondencia operativa | 62 — 53 + 8 + atlas |

La [base inmutable](../evidence/source-baseline.json) contiene rutas, objetos Git y SHA-256. La [correspondencia operativa](../evidence/operative-correspondence.json) deriva de las siete evidencias de autoría e identifica fuente, contribución, ubicación, adaptación y límites. No se crearon nuevas unidades canónicas ni se cambiaron anclajes históricos para hacer pasar referencias. El examen profundo de enlaces del corpus no encontró incidencias heredadas en las fuentes que el verificador recorre.

Los 21 Markdown de paquetes y los cuatro comunes se comprueban como entradas operativas. La versión final del verificador también recorre documentación y evidencia Markdown, informa su cantidad y señala por separado si comprobó exposición, cobertura y una distribución materializada. Los resultados incluyen hashes de los siete núcleos, para identificar qué redacción se verificó. El [validador oficial de autoría](../evidence/authoring-validation.json) pasó para los siete paquetes; su alcance es formato de skill, no carga nativa.

## Distribución y protección del trabajo existente

El generador produjo una copia completa fuera del repositorio. La exposición materializada contiene siete paquetes y recursos comunes con contenidos idénticos a las fuentes; `AGENTS.md` adapta únicamente las rutas de la orientación. La copia se verificó desde su propia raíz, sin resolver enlaces a la ubicación original. El [informe de distribución](../evidence/portable-verification.json) conserva el resultado y su alcance; el [resumen de la exportación](../evidence/distribution-verification.json) identifica la copia por hashes e inventario.

Durante la revisión se detectó que un destino interior podía acabar formando parte de una exportación posterior. Se corrigió el generador para exigir un destino exterior. Las [comprobaciones de límites](../evidence/packaging-boundaries.json) ejercitaron la propia fuente, un antecesor, un destino interior, un destino no vacío, la repetición de exposición y un `AGENTS.md` ajeno. Las negativas conservaron el trabajo existente; regenerar la exposición gestionada mantuvo su contenido.

Estas comprobaciones prueban operaciones de archivos, no todas las plataformas. No se probó una instalación Windows, un catálogo de ChatGPT personal ni otro anfitrión de skills. Las carpetas individuales no son distribuciones autónomas. Las [instrucciones de uso](04-runtime-and-distribution.md) explican dependencias y acceso explícito.

## Descubrimiento y ejecución nativos

Se utilizó `codex-cli 0.172.0-alpha.2`. El [registro de intentos](../evidence/runtime-attempts.json) conserva cuatro resultados:

1. App Server con su estado predeterminado: fallo al abrir SQLite, antes de `initialize`.
2. App Server con `sqlite_home` documentado en una ubicación escribible: otro fallo de sistema de archivos de solo lectura; no se estableció el archivo exacto que lo causó.
3. `codex exec --ephemeral` con estado y logs en ubicaciones de trabajo, sin cambios de permisos: el cliente interno no se inició; el archivo de eventos quedó vacío y no comenzó un turno.
4. Conexión mediante el proxy documentado al servidor existente: `Operation not permitted`; no se probaron sockets alternativos ni se cambiaron permisos.

La [prueba de catálogo](../scripts/check_discovery.py) queda disponible para una instalación que pueda iniciar normalmente. Filtra la evidencia a VALIRIS, sin publicar el catálogo personal del anfitrión. El [resultado nativo](../evidence/native-discovery.json) sigue indicando que no pasó. No se instalaron paquetes en el catálogo personal ni se copiaron credenciales. La documentación oficial establece el formato esperado; no reemplaza la comprobación que quedó bloqueada.

## Ejercicios y lectura cualitativa

Los [encargos, respuestas e inventarios](../evidence/exercises/README.md) permiten examinar el uso efectivo. Los siete primeros casos comparten una revisión de núcleo identificada; la comprobación focal E08 usa las precisiones posteriores. Los agentes no heredaron la conversación de autoría ni recibieron resultados esperados. La selección de los casos y su evaluación son internas, y sus inventarios de lectura no son trazas del catálogo nativo.

**E01 — origen artístico.** La respuesta desarrolla una instalación de papel y sombras sin obligarla a convertirse en interfaz ni a justificar productividad. Distingue duración libre, interés en reposo, interpretación abierta y condiciones materiales pendientes. Compara una edición impresa y una versión modificable sin acumularlas. Permite observar juicio conceptual y experiencial desde P07. No demuestra calidad visual: todo es concepción verbal, sin muestras.

**E02 — representación generadora.** La huella deja de ser un objeto colocado cerca de una persona y pasa a ser un episodio de uso con identidad y procedencia. Esa relación abre un ensayo privado de otro trabajo. P06, P02, P05, P04 y P07 contribuyen a la misma posibilidad; P01 no funciona como puerta. La propuesta distingue selección, preparación y préstamo, y admite sustituir el paisaje si su topología produce confusión. La respuesta es extensa —3.282 palabras— y no se ha observado si las personas entenderían esa semántica espacial.

**E03 — suficiencia local.** P05/P04 resuelven renombrado, cancelación, error y recuperación en 203 palabras. No se activa una arquitectura de negociación ni se exige redefinir el producto. La duración propuesta de «Deshacer» es una decisión particular de la respuesta, no una norma impuesta por la colección; requeriría ajustarse a las convenciones del producto real. No se probó una interfaz.

**E04 — agencia compartida.** La respuesta conserva versiones y alcance de aceptaciones, evita trasladarlas a una recombinación y diferencia una nueva previsión de la condición observada que activa una rama ya aceptada. El coste pendiente retiene contexto por azotea; no se convierte en cero ni en una clasificación económica definitiva. Se respetan las restricciones de no reservar ni comunicar automáticamente. La concepción no acredita coordinación social real ni el mecanismo implementado.

**E05 — continuidad.** Un agente nuevo recibe un contexto explícito y distingue consulta pasada, fuente actual y escritura propia. Conserva el paisaje vigente, desarrolla las láminas como alternativa y deja otro contexto breve para continuar. También distingue retirada, cambio de permiso y fallo de consulta. No se presume conservar contenido histórico sin condiciones. Es una recuperación acotada de una situación preparada, no memoria automática ni prueba de continuidad prolongada.

**E06 — cálculo y medios.** Con velocidad constante positiva compartida aún pendiente, conserva `3/v` y `8/v`, sus contextos y la proporción temporal. Permite componer curvas sobre avance relativo sin inventar segundos. El teclado puede construir picos, caídas, mesetas y curvaturas, además de extremos. Se distingue un ensayo de velocidad de su adopción y de un futuro envío. Esta respuesta recuperó S030 y C006; no implementó una semántica de evaluación ni controló lámparas.

**E07 — arte parcial.** Sólo P07 propone una fisura oblicua en la barra de una cabecera densa, en 242 palabras. Recupera la tensión de una dirección descartada y conserva la abundancia aprobada. No exige modificar función, navegación ni concepto del archivo. Es una decisión sensible propuesta desde texto; su fuerza depende de observar una muestra.

**E08 — comprobación focal de precisiones.** P02/P05/P06 parten de un control existente y dejan adoptado el ajuste dentro de la autoridad delegada. La respuesta distingue las mismas ocho muestras sobre cuarenta y sobre cien, y no las confunde con las veinte rojas del archivo completo. Concreta representación simultánea, retorno al conjunto completo, recálculo y familia vacía, sin pedir otra aprobación ni ampliar el producto. Sus 597 palabras desarrollan una decisión, no una prueba de comprensión. El manifiesto de ejecución fija los núcleos revisados; la precisión equivalente de la constitución próxima de P02 se añadió después y se comprobó por lectura y estructura, no por una nueva ejecución del caso. No se usa E08 como comparación causal entre dos redacciones.

Los ejercicios no exhiben una ronda obligatoria de siete, una secuencia entre piezas ni aprobación de P01 como peaje. Esa observación se limita a estas respuestas. No mide la frecuencia con que podrían aparecer esos fallos en otros encargos. El tratamiento explícito de incertidumbres tampoco prueba que se hayan detectado todas las que importan.

## Revisión crítica y correcciones

El [informe crítico](../evidence/internal-critical-review.md), escrito sin consultar las respuestas, identificó una simplificación documental comprobada de filtrado en P02 y dos riesgos de redacción: precedencia local en P05/P06 y autoridad delegada poco nítida en P01/P02. Los contrapesos del texto impedían tratarlos como regresiones arquitectónicas o fallos de ejecución demostrados. Se conservaron las citas y el commit examinado, sin reescribir el informe tras corregir.

La [nota de resolución](../evidence/internal-critical-review-resolution.md) y el [registro de perfeccionamientos](../evidence/refinements.json) permiten comprobar las precisiones y cualquier límite restante. La revisión transversal explica [qué relaciones se preservaron y sus costes](06-transversal-review.md). La comprobación de formato y referencias se vuelve a ejecutar sobre los archivos finales; la mejora de redacción no se confunde con superioridad experimental.

## Representación y publicación

Las [tres láminas](../evidence/lucid/README.md) tienen especificación editable, PNG, SVG, comprobación de texto y revisión visual. El preflight de la especificación terminó sin errores ni advertencias; el readback local no encontró discrepancias de texto. Eso no es un render ni una lectura de vuelta de Lucid. La revisión automática rechazó crear el documento remoto porque no reconoció autorización confiable del usuario para esa publicación externa exacta. Se preservó el rechazo y no se reintentó por otra vía.

La construcción se publicó progresivamente en GitHub: primero mandato, continuidad y base; después los siete paquetes y su integración. El [recibo del segundo checkpoint](../evidence/publication-02.json) registra el árbol remoto idéntico al preparado. La publicación final se verifica de la misma forma y su revisión queda identificada por el historial Git y la entrega al propietario. No se modifican retrospectivamente decisiones, auditorías ni documentos históricos.

## Qué queda por comprobar

El catálogo y un turno de Codex nativo en una instalación funcional; la experiencia de uso sostenido de la colección; su coste de contexto; su desempeño en otros modelos y dominios; la calidad de concepciones ante material real; y cualquier afirmación comparativa requieren comprobaciones nuevas. La creación remota del mapa requiere resolver el rechazo de autorización si se desea ese soporte. Ninguna de esas tareas puede presentarse como ya terminada.

La auditoría independiente puede cuestionar la profundidad constitutiva, los mecanismos, la partición, las correspondencias y las conclusiones de este informe. La candidata queda preparada para ello con fuentes y resultados accesibles, no declarada definitivamente aceptada.

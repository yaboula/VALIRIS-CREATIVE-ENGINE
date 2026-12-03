# Fundamento técnico, operativo y crítico

**Misión 1 · 3 de diciembre de 2026.** Este documento determina qué necesita la arquitectura para convertirse en una colección real y qué se ha comprobado en la investigación. No instala skills ni valida una realización de producto.

## 1. Viabilidad del formato y límites de la inferencia

La organización propuesta es compatible documentalmente con Agent Skills: cada especialización puede tener una entrada `SKILL.md` con metadatos e instrucciones, más recursos opcionales. La especificación distingue instrucciones, referencias, scripts y activos. La carga progresiva permite mantener cerca un núcleo y recuperar detalle pertinente. Esto fundamenta una posibilidad de construcción; no acredita que el anfitrión elija correctamente cada paquete o que el agente use bien su conocimiento. [RT01](https://agentskills.io/specification)

La documentación oficial de OpenAI describe selección explícita o implícita, metadatos de descripción, recursos y distribución por skills o plugins según la superficie. La exposición inicial puede abreviar descripciones cuando existe mucha carga de catálogo. Por eso se recomienda describir con precisión el objeto de cada especialización y comprobar la ruta de acceso efectiva, sin suponer que un nombre parecido al encargo garantiza activación. [RT02](https://learn.chatgpt.com/docs/build-skills)

**Disponible, descubierto, leído, ejercido y comprobado son hechos diferentes.** Un enlace puede existir y no haberse abierto. Una skill puede aparecer en el selector y no contribuir a una decisión. Una herramienta puede estar anunciada y carecer de dependencias o permiso para la operación. Un test puede pasar sobre un fixture que no representa la integración real. La arquitectura preserva esas distinciones en sus informes de alcance.

La construcción posterior debe elegir el empaquetado para el anfitrión real. No se presupone que los recursos hermanos, enlaces simbólicos, metadatos opcionales o dependencias declaradas funcionen igual en todas las superficies. La [distribución histórica de Creative](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/051a01726708b41572b0d70864e7a079ac48a73c/collection/docs/04-runtime-and-distribution.md) ya documenta esta separación y una alternativa de lectura explícita. Su bloqueo de descubrimiento nativo permanece histórico y no se da por resuelto por esta misión.

## 2. Capacidades materiales necesarias

| Capacidad | Para qué sirve | Condición efectiva de uso | Si falta |
|---|---|---|---|
| Lectura y edición de proyecto | Entender estructura, dependencias, instrucciones y realizar cambios | Acceso al proyecto y permiso de escritura en el alcance | Se puede investigar o proponer; no declarar cambio realizado |
| Ejecución de comandos | Construir, servir, comprobar tipos o pruebas pertinentes | Runtime y dependencias presentes, comandos autorizados | Registrar exactamente qué ejecución falta y qué afirmación limita |
| Navegador/render | Examinar resultado, layout, estilos y estados | Una aplicación accesible y un instrumento compatible | El análisis estático no acredita apariencia efectiva |
| Interacción y semántica | Ejecutar teclado, puntero, foco, navegación y recuperación | Vías de entrada y observación admitidas por el anfitrión | Delimitar la vía no comprobada; no inferirla de otra |
| Captura de imagen | Comparar manifestaciones y localizar defectos espaciales | Estado, contenido y superficie identificables | No sostener un juicio visual final sólo con CSS |
| Observación temporal | Juzgar ritmo, interrupción y continuidad | Reproducción o registro temporal que pueda ser observado en el medio adecuado | Fotogramas permiten juicios acotados, no fluidez continua |
| Reproducción y observación de audio | Juzgar timbre, envolvente, pausas, mezcla y sincronía | Medio audible accesible y capacidad de observarlo | Conservar pendiente el juicio sonoro; no inventar escucha |
| Instrumentación | Localizar coste, errores, red, eventos y estados | Acceso a datos pertinentes de la ejecución | Distinguir sospecha técnica de causa medida |
| Persistencia | Conservar cambios, evidencias y continuidad | Destino autorizado, revisión identificada y lectura de vuelta | No equiparar archivos temporales con entrega remota |

Estas capacidades no tienen que proceder de una herramienta concreta. Un navegador conectado, una API de automatización o un entorno local pueden cubrir partes distintas. La selección respeta herramientas, permisos y documentación efectivamente disponibles. La skill declara o reconoce necesidades; no crea acceso ni elude restricciones.

La documentación de OpenAI distingue políticas de entorno, aprobaciones y controles de red, y advierte diferencias entre ejecución local y cloud. La arquitectura no copia una configuración de un producto a otro ni propone ampliar permisos como requisito general. Debe descubrir qué operación puede ejecutar aquí y elegir una alternativa legítima cuando existe. [RT03](https://learn.chatgpt.com/docs/agent-approvals-security)

## 3. Cuatro alcances operativos posibles

| Entorno real | Trabajo que puede sostener | Promesa que debe evitar |
|---|---|---|
| Lectura documental y código | Comprender concepción, diseñar estructura, escribir o revisar material | Resultado visual, comportamiento o sonido comprobados sin ejecución |
| Código y render estático observable | Construir y juzgar superficies y estados estáticos pertinentes | Dar por observadas interrupciones o ritmo continuo |
| Aplicación interactiva e instrumentación | Recorridos, foco, estados, recuperación y diagnóstico técnico | Equiparar emulación con todos los dispositivos o juicio experto con recepción de usuarios |
| Medios y dispositivos observables | Profundización temporal, sonora y material según instrumentos | Atribuir cobertura universal a una muestra concreta |

Son alcances de evidencia, no cuatro productos ni una escala de calidad del agente. Una corrección tipográfica puede completarse en el segundo. Una experiencia sonora necesita el medio pertinente. Un entorno limitado puede avanzar en partes independientes y preparar el material para el siguiente examen sin modificar silenciosamente la intención.

## 4. Qué comprobó realmente esta sesión

Se verificaron lectura y escritura local de los documentos de investigación, recuperación del repositorio por el conector autorizado, creación de rama y carpeta, publicación de un primer avance y lectura remota exacta. La comparación del primer avance con la base confirmó identidad de los 553 archivos históricos. Los recibos y la comprobación final se conservan en `evidence/`.

Una inspección acotada del entorno identificó Python 3.12.16, Node v24.22.3, paquete Python Playwright 1.62.0, `codex-cli 0.172.0-alpha.2` y presencia de FFmpeg/FFprobe. Sólo se consultaron versiones y disponibilidad; **no se inició una aplicación, un navegador de pruebas ni un turno de Codex**. No se comprobó descubrimiento nativo de la futura colección, reproducción audiovisual, calidad de una realización o eficacia comparativa. [Registro local](evidence/runtime-environment.json)

El catálogo de herramientas de la sesión ofrece ejecución, lectura de imágenes y herramientas de navegador, entre otras capacidades. Su presencia no prueba que una cadena completa de servir→navegar→interactuar→observar funcione para un proyecto futuro. Esta misión no necesitó entrar en una cuenta o una aplicación del usuario para comprobar su arquitectura documental.

Las versiones anteriores describen únicamente este entorno. No constituyen requisitos de Realization ni la selección tecnológica de la próxima aplicación. En ausencia de un proyecto de producto y su lockfile, la investigación registra el estado de la documentación consultada y evita atribuirle una instalación inexistente.

## 5. Empaquetado recomendado para la construcción

Mantener una fuente editorial única de núcleos y patrimonio. A partir de ella, preparar la distribución que requiera el anfitrión: conjunto coordinado con recursos comunes resolubles o paquetes autosuficientes cuando la instalación independiente no permita referencias externas. Si hay copias necesarias para distribución, generarlas y verificar identidad; no mantener manualmente varias redacciones del mismo conocimiento.

La orientación debe quedar efectivamente visible en la entrada al proyecto o colección. La forma concreta —instrucción de proyecto, recurso de plugin o lectura explícita— depende del destino. No se modifica ahora el `AGENTS.md` de Creative para exponer un motor que todavía no se construye. Tampoco se añaden cinco archivos vacíos para simular una colección terminada.

Los nombres y descripciones futuros deben reconocer encargos reales: realizar una dirección visual; hacer operable una interacción; componer tiempo; sostener técnicamente una capacidad; perfeccionar un resultado. No enumerar todo el stack en cada descripción. Los recursos profundos se organizan por problemas y términos buscables, conservando enlaces claros y secciones con límites.

Scripts sólo donde aporten una operación determinista útil: validar distribución, capturar un estado de un proyecto cuando esté autorizado, comprobar un manifiesto o reunir evidencia repetible. No introducir automatización para reemplazar el juicio artístico ni una infraestructura de agentes para suplir un índice deficiente. El conocimiento aplicado debe seguir siendo comprensible sin ejecutar código ajeno.

## 6. Validación proporcionada de la misión de construcción

La segunda misión deberá producir núcleos, recursos y exposición reales. Sus pruebas deben resolver dudas concretas, no repetir una investigación extensa por etapas. Conviene distinguir las siguientes preguntas:

| Pregunta | Comprobación que aporta evidencia | Qué no demostraría |
|---|---|---|
| ¿La distribución puede leerse? | Rutas, enlaces, recursos, licencias pertinentes e identidad de copias | Selección o uso intelectual |
| ¿El anfitrión descubre y carga? | Catálogo y lectura efectiva de entradas en el destino real | Buen juicio o calidad material |
| ¿La especialización cambia decisiones? | Encargos donde se pueda localizar conocimiento aplicado y sus consecuencias | Superioridad general por una sola respuesta |
| ¿Conserva una concepción expresiva? | Realización observada con decisiones confirmadas y libertad definida | Recepción de toda audiencia |
| ¿Resuelve una relación entre disciplinas? | Caso con estado, gesto, material y evidencia que obligue a integrar | Que cualquier combinación futura esté resuelta |
| ¿Permite trabajar de forma pequeña? | Corrección concreta que concluya sin movilizar toda la colección | Que el corpus no tenga valor profundo |
| ¿Puede perfeccionar? | Defecto o oportunidad localizados, intervención y resultado observado | Mejora por número de iteraciones |

El caso elegido debe tener condiciones suficientes para discriminar la duda. Por ejemplo, una captura final no decide si una animación se interrumpe bien; un componente aislado no comprueba restauración de ruta. En la documentación de Playwright, la comparación de screenshots y las trazas tienen alcances específicos. [RT04](https://playwright.dev/docs/test-snapshots), [RT05](https://playwright.dev/docs/trace-viewer)

No se fijan aquí número obligatorio de ensayos, benchmark de belleza, tiempo de ejecución o puntuación global. Las pruebas deben ser suficientes para el alcance que se vaya a afirmar. Si el primer examen resuelve una duda, repetirlo no aumenta por sí solo evidencia; si revela un riesgo concreto, se amplía de forma dirigida.

## 7. Riesgos y respuestas arquitectónicas

| Riesgo material | Respuesta elegida | Evidencia futura que podría obligar a cambiarla |
|---|---|---|
| Mucha documentación y poco oficio próximo | Núcleos con mecanismos y ejemplos; recursos profundos por pregunta | El agente no reconoce el problema o decide sólo con generalidades |
| Diagnóstico convertido en tribunal | Entrada causal y transversal; observación presente en todos los oficios | Correcciones pequeñas activan todos los paquetes o duplican informes |
| Separación artificial entre UX y estado | Un objeto y decisiones compartidos; dos juicios sobre la misma capacidad | Especificaciones incompatibles o pérdida de semántica al integrar |
| Estética uniforme | Ejemplos heterogéneos y criterios relativos a dirección | Resultados convergen en minimalismo o una plantilla pese a concepciones distintas |
| Recursos RE-C/A invisibles | Señales próximas que abren conocimiento avanzado | Se implementa una versión simplificada que vacía el mecanismo |
| Recetas tecnológicas obsoletas | Adaptadores fuera del núcleo estable, versiones y fuente primaria | Confusión entre modelos, defaults o APIs de versiones distintas |
| Observación insuficiente | Evidencia por afirmación y condiciones de examen | Se declara movimiento, escucha o conformidad desde un instrumento inadecuado |
| Perfeccionamiento sin cierre | Prioridad por consecuencia y suficiencia respecto al encargo | Rondas que cambian gusto, añaden regresiones o no resuelven incertidumbre |
| Dependencia excesiva del anfitrión | Contratos de capacidad y modalidad documental explícita | Exposición portátil pero recursos o herramientas inaccesibles |

No todos los riesgos necesitan una infraestructura preventiva propia. Se resuelven primero mediante constitución intelectual, distribución simple y observación de casos pertinentes. El riesgo de un producto concreto —por ejemplo, pagos, datos sensibles o decisiones con consecuencias externas— debe determinar su nivel adicional de revisión técnica y de dominio.

## 8. Qué queda decidido y qué queda pendiente

**Decidido como recomendación de esta misión:** cinco especializaciones, coordinación del agente activo, biblioteca común con canon preservado y capa aplicada, adaptadores tecnológicos recuperables, observación y perfeccionamiento integrados, transferencia proporcional y modalidad independiente de Creative.

**Pendiente de construcción y comprobación:** textos operativos finales, metadatos, distribución e instalación en un anfitrión elegido, activación real, instrumentos de ejecución y observación por capacidad, ejercicios materiales y posible ajuste de la partición si los resultados lo justifican.

**Pendiente sólo cuando el producto lo requiera:** profundidad adicional de un dominio, motor gráfico o algoritmo particular; dispositivos, navegadores, asistencia técnica o medios que cambien una afirmación relevante. No es razonable desarrollar todos esos subsistemas antes de saber qué aplicación se realiza.

La viabilidad conceptual es favorable porque el formato y las herramientas conocidas permiten representar y ejercer la organización sin infraestructura nueva obligatoria. La viabilidad de ejecución de una colección concreta sigue siendo una pregunta que la construcción debe probar. Esa distinción conserva ambición sin presentar una propuesta documental como producto operativo.

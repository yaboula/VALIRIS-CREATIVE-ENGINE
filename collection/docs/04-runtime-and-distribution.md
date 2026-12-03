# Uso, exposición técnica y distribución

## Alcance efectivo

La colección es un conjunto de instrucciones y recursos para un agente con lectura de archivos. No necesita siete agentes ni un motor propio. El uso comprobable en esta construcción consiste en que agentes con contexto nuevo reciben la orientación, leen paquetes y recursos pertinentes y desarrollan encargos nuevos. Las respuestas y los recursos declarados se conservan en [ejercicios](../evidence/exercises/README.md). Su examen figura en el [informe de verificación](05-verification-report.md).

La distribución también prepara el formato de proyecto documentado por Codex: orientación en `AGENTS.md` y paquetes en `.agents/skills/`. Se ha comprobado la identidad y accesibilidad de esos archivos. **El descubrimiento nativo no ha podido observarse en este anfitrión**: App Server y `codex exec` fallan durante el inicio, antes de responder al catálogo o ejecutar un turno. El [registro técnico](../evidence/runtime-attempts.json) distingue esos intentos de una prueba de la colección. No se afirma instalación personal en ChatGPT, compatibilidad probada con otros anfitriones ni reconocimiento observado de metadatos opcionales.

## Usar el repositorio completo

```bash
git clone https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE.git
cd VALIRIS-CREATIVE-ENGINE
codex
```

El repositorio incluye la orientación de proyecto y los siete enlaces de exposición. En un anfitrión Codex que lea ese proyecto, la documentación oficial prevé descubrimiento de `.agents/skills` y recepción de `AGENTS.md`. La resolución de enlaces simbólicos requiere que la copia de Git los conserve; para sistemas donde esto no ocurra, usar la distribución materializada de la sección siguiente. El funcionamiento nativo de la instalación concreta debe comprobarse allí; el error de inicio observado aquí no acredita ni refuta que el catálogo de esa instalación descubrirá los paquetes.

Una invocación explícita de ejemplo en la conversación de Codex es:

```text
$valiris-conceptos-interaccion Ayúdame a concebir cómo se modifica
una relación sin perder las consecuencias de la decisión anterior.
```

El nombre de la especialización no sustituye al encargo. Puede pedirse directamente una concepción sin nombrarla; que el anfitrión seleccione implícitamente una skill es una capacidad de ese anfitrión, que esta ejecución no ha certificado.

### Acceso explícito por archivos

Cuando el anfitrión permita leer archivos pero no se haya verificado su catálogo, puede establecerse el contexto de forma explícita:

```text
Lee AGENTS.md en este repositorio. Usa las especializaciones VALIRIS
pertinentes al siguiente encargo y sus recursos cuando los necesites.
Trabaja como un solo agente y conserva las decisiones vigentes.
[Encargo concreto]
```

Ésta es una forma de carga documental explícita, comprobada en los ejercicios conservados. No debe presentarse como instalación nativa. El agente puede entrar desde cualquier responsabilidad, mantener varias activas o concluir una intervención local. No es necesario reconstruir siete documentos ni cargar todo el corpus en cada turno.

## Distribución completa sin enlaces simbólicos

Las herramientas de mantenimiento requieren Python 3.10 o posterior y PyYAML 6. El razonamiento con los archivos no depende de ejecutar Python. En el entorno de construcción ambas dependencias ya estaban disponibles.

```bash
python3 -m pip install -r collection/requirements-verification.txt
python3 collection/scripts/build.py --out /ruta/nueva/valiris-candidate
python3 /ruta/nueva/valiris-candidate/collection/scripts/validate.py \
  --root /ruta/nueva/valiris-candidate \
  --report /ruta/nueva/validacion-valiris.json
```

El destino debe estar ausente o vacío, fuera del repositorio fuente, y no puede ser uno de sus antecesores. Esta separación evita incorporar una exportación anterior al volver a distribuir. La herramienta conserva los 417 archivos históricos, copia la colección y crea `.agents/skills/` y `.agents/shared/` como archivos físicos. Los núcleos y constituciones son copias idénticas a sus fuentes editoriales. Sólo la orientación de raíz adapta enlaces relativos; su cuerpo se conserva. `DISTRIBUTION.json` enumera procedencia y SHA-256 de cada archivo, base histórica, revisión Git observada y si existían cambios sin publicar.

La exportación es un espacio de trabajo completo, no un clon con su historia Git. Para trabajar en un nuevo proyecto con control de versiones puede iniciarse allí un repositorio propio. No se copia configuración personal, autenticación ni herramientas externas investigadas. No se añade una licencia global que no haya sido concedida; [procedencia](03-provenance-and-reuse.md) delimita textos, citas y activos.

## Autoría y regeneración

La fuente de edición es `collection/skills/` y `collection/shared/`. En el repositorio, `.agents/skills/` apunta a los paquetes canónicos; en la distribución es una copia generada. No mantener dos versiones intelectuales a mano. Después de editar orientación o paquetes:

```bash
python3 collection/scripts/expose.py
python3 collection/scripts/validate.py \
  --report collection/evidence/structural-verification.json \
  --correspondence collection/evidence/operative-correspondence.json
```

`expose.py` se niega a sustituir un `AGENTS.md` no gestionado por la colección o una entrada de exposición que no sea su enlace esperado. Integrar en un proyecto existente requiere conservar sus instrucciones propias y decidir cómo incorporar orientación y recursos; este generador no modifica silenciosamente otro proyecto.

El verificador comprueba formato, nombres, enlaces y anclajes, integridad histórica, inventario, contratos y correspondencias. No puntúa creatividad. Una referencia existente no demuestra que su contenido se haya incorporado bien: esa cuestión necesita lectura crítica de los paquetes y sus respuestas.

## Comprobar el catálogo nativo en una instalación funcional

```bash
python3 collection/scripts/check_discovery.py \
  --report /ruta/de/evidencias/native-discovery.json
```

La prueba inicia App Server, envía `initialize`, `initialized` y `skills/list` con el directorio del proyecto. Conserva sólo entradas VALIRIS y errores de la colección; no publica el resto del catálogo personal. Comprueba siete nombres habilitados, sin ausencias ni duplicados. No inicia inferencia del modelo ni acredita carga efectiva del núcleo o juicio creativo.

Si una instalación necesita una ubicación escribible separada para SQLite, la opción `--sqlite-dir /ruta/de/estado` usa exclusivamente el ajuste documentado `sqlite_home`. No modifica el archivo de configuración personal. Durante esta misión ese ajuste resolvió el primer tipo de error, pero quedó un error adicional de sistema de archivos de solo lectura y no se completó el inicio. No se cambiaron permisos, autenticación ni políticas para eludirlo. La ejecución de un turno nativo queda pendiente en una instalación que pueda iniciar normalmente.

## Qué significa cada nivel

| Hecho | Qué permite afirmar | Qué no demuestra |
|---|---|---|
| Archivo disponible | Existe y puede abrirse en la distribución | Que el agente lo recibió |
| Exposición preparada | Las rutas y metadatos siguen el formato previsto | Que el catálogo nativo lo descubrió |
| Descubrimiento del anfitrión | El catálogo devuelve el paquete | Que el núcleo fue cargado |
| Lectura efectiva | El agente accedió a instrucciones y recursos | Que ejerció bien sus distinciones |
| Contribución observable | Una respuesta permite examinar un juicio | Eficacia causal o generalización |
| Decisión adoptada | Existe autoridad para esa dirección y alcance | Validez empírica o recepción |

## Fuentes técnicas

Consultadas el 3 de diciembre de 2026 y contrastadas con `codex-cli 0.172.0-alpha.2` disponible:

- [OpenAI · Build skills](https://learn.chatgpt.com/docs/build-skills): estructura y carga progresiva.
- [OpenAI · AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md): orientación de proyecto y alcance.
- [OpenAI · App Server](https://learn.chatgpt.com/docs/app-server): inicialización y catálogo `skills/list`.
- [OpenAI · Config and state locations](https://learn.chatgpt.com/docs/config-file/config-advanced#config-and-state-locations): ubicaciones de estado.
- [Agent Skills · Specification](https://agentskills.io/specification): núcleo y recursos del formato.

Estas fuentes describen capacidades del formato y del producto. Los resultados efectivos de esta misión se sostienen en sus evidencias locales y no se infieren del mero hecho de que una capacidad esté documentada.

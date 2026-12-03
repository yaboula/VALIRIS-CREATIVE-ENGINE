# VALIRIS Realization Engine

## Colección 0.1.0-rc.1 · candidata para auditoría

Cinco especializaciones para materializar y perfeccionar aplicaciones, interfaces y relaciones locales con oficio visual, interactivo, temporal y técnico. La colección se construye sobre Misión 1, preservada íntegramente. Un agente activo conserva el objeto, su intención, revisión y evidencia; no existe una secuencia universal ni infraestructura multiagente necesaria.

**Entrada recomendada:** leer [orientación común](shared/orientation.md) y la especialización que corresponda al trabajo. La integración con [Creative](shared/creative-bridge.md) conserva relaciones, decisiones y libertades sin exigir que Creative determine cada detalle. Puede utilizarse igualmente sobre una aplicación existente.

El [informe al propietario](REPORT.md) explica qué se construyó, qué se realizó y los límites de la candidata. El [expediente de auditoría](AUDIT.md) enlaza las afirmaciones con sus originales y comprobaciones. La [distribución publicada](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/tree/realization/mission-02/realization-engine/mission-02/releases) reúne el paquete portátil y su recibo de verificación.

| Especialización | Entrada | Recursos próximos |
|---|---|---|
| Realización visual y material | [SKILL.md](skills/valiris-realizacion-visual/SKILL.md) | Composición/tipografía; color/imagen/materia; adaptación e integración |
| Interacción y acceso | [SKILL.md](skills/valiris-interaccion-acceso/SKILL.md) | Operaciones/continuidad; acceso/entrada |
| Movimiento y medios temporales | [SKILL.md](skills/valiris-movimiento-medios/SKILL.md) | Mecánica temporal; composición/medios |
| Ingeniería de realización | [SKILL.md](skills/valiris-ingenieria-realizacion/SKILL.md) | Estado/recuperación; representaciones computacionales; render/rendimiento |
| Diagnóstico y perfeccionamiento | [SKILL.md](skills/valiris-diagnostico-perfeccionamiento/SKILL.md) | Investigación causal; juicio material e intervención |

Cada núcleo incorpora técnicas, mecanismos, condiciones y decisiones. Los recursos próximos amplían ese oficio; el [patrimonio compartido](shared/heritage-index.md) permite abrir los seis capítulos aplicados y las 42 unidades históricas con sus ejemplos y límites. Los [adaptadores](adapters/README.md) cubren HTML y los once nombres tecnológicos de Misión 1, distinguiendo conocimiento documental y ejecución comprobada.

## Utilización en el repositorio

Conservar la rama `realization/mission-02` y este subárbol. Leer orientación y núcleo directamente mediante las herramientas del agente. No es necesario instalar cinco procesos ni activar las cinco entradas.

El catálogo explícito permite localizar nombres, descripciones, rutas y hashes:

```bash
python3 realization-engine/mission-02/scripts/catalog.py
python3 realization-engine/mission-02/scripts/catalog.py --read valiris-realizacion-visual
```

El comando imprime recursos. No invoca un agente, instala una skill ni acredita uso intelectual. El agente debe leer el recurso, ejercerlo sobre la aplicación y observar su resultado. Para una intervención pequeña, una entrada y una comprobación localizada pueden bastar.

Ejemplos de encargos:

- «Usa la realización visual de VALIRIS para resolver esta portada; conserva la desproporción entre título e imagen y adapta su relación al ancho estrecho». 
- «Usa interacción y acceso para realizar este gesto, con cancelación y otra modalidad que conserve la operación». 
- «Usa diagnóstico para investigar esta pérdida de continuidad; conserva la densidad de comparación y comprueba la reparación». 

## Distribución completa

El constructor genera un espacio portátil con recursos profundos locales, orientación visible y copias de descubrimiento en `.agents/skills/`. Las rutas de esas copias se rebasan automáticamente hacia el soporte incluido. La fuente editorial sigue siendo única. **Una carpeta de skill aislada no es la distribución completa.**

```bash
python3 realization-engine/mission-02/scripts/build.py \
  --out realization-engine/mission-02/dist/valiris-realization \
  --zip realization-engine/mission-02/dist/valiris-realization.zip
```

Usar un destino nuevo o vacío. El constructor no sobreescribe trabajo existente ni instala nada en una cuenta personal. **Extraer y abrir el paquete fuera del repositorio original**, para no heredar el catálogo de Creative de un directorio superior. Leer `START.md` y conservar sus carpetas. En un anfitrión que soporte descubrimiento local, `.agents/skills/` expone las cinco entradas; la selección y carga reales se deben comprobar en ese anfitrión.

El paquete incluye los recursos históricos completos declarados y cierra sus enlaces locales. Las trazas o archivos que superan la capacidad del transporte se suministran por partes, con tamaños, SHA-256 y una utilidad que reconstruye exactamente el original sin red ni sobrescritura de otro archivo. Los índices `.parts.json` indican el destino y el comando pertinente; el [caso de la traza de Claros](evidence/claros/main-journey-trace.parts.json) conserva su identidad original.

La documentación oficial de [construcción de skills](https://learn.chatgpt.com/docs/build-skills) describe metadatos, carga progresiva y exposición local. La evidencia de esta misión distingue ese soporte documentado de lo observado en el entorno. No modifica la exposición de Creative en la raíz del repositorio.

## Ejecutar las realizaciones

Las aplicaciones son HTML/CSS/JavaScript nativos y no necesitan un build de frontend. Servir `cases/` con un servidor local y abrir las rutas correspondientes:

```bash
python3 -m http.server 8765 --directory realization-engine/mission-02/cases
```

Abrir `http://localhost:8765/` para elegir [Claros](cases/claros/CASE.md) o [PULSO](cases/pulso/CASE.md). Los datos son de muestra y la persistencia pertenece al navegador/origen local. No hay cuentas, backend productivo, préstamo ni comunicación externa. Cambiar puerto u origen cambia el ámbito de almacenamiento.

La observación automatizada necesita Node, Playwright y un navegador ejecutable. El [adaptador de observación](adapters/observation.md) explica requisitos y la alternativa de runtime empleada. `scripts/browser.cjs` sirve la aplicación y abre Chromium en el mismo proceso de pruebas, útil en ejecutores con aislamiento entre comandos. No usa sesiones personales del navegador ni amplía permisos.

Para reproducir el entorno de observación desde `realization-engine/mission-02/`:

```bash
npm ci --ignore-scripts --no-audit --no-fund
```

Usar un Chromium disponible mediante `BROWSER_EXECUTABLE=/ruta/al/chromium`. Si el entorno Linux admite el paquete opcional fijado, `node scripts/prepare-browser.cjs` extrae el ejecutable y devuelve su ruta. Su presencia no demuestra que arranque: ejecutar después la comprobación pertinente. El test aislado de movimiento utiliza `VALIRIS_BROWSER_PATH`; los runners de los casos usan `BROWSER_EXECUTABLE`. Las aplicaciones no necesitan estas dependencias para ser servidas y utilizadas.

## Comprobar y volver a juzgar

```bash
python3 realization-engine/mission-02/scripts/validate.py
node --test realization-engine/mission-02/adapters/examples/continuity.test.mjs
VALIRIS_BROWSER_PATH=/ruta/al/navegador node --test realization-engine/mission-02/adapters/examples/motion-position.test.cjs
```

En la distribución extraída, ejecutar el validador con `--no-preservation`: el baseline completo de 582 archivos pertenece al repositorio, mientras el paquete conserva los paquetes de recursos y las dependencias declaradas. La integridad del paquete se comprueba por separado:

```bash
python3 realization-engine/mission-02/scripts/verify_distribution.py .
```

Este comando coteja todos los hashes del manifiesto, los originales protegidos incluidos, las partes verificadas y los enlaces Markdown locales. No ejecuta un agente ni sustituye juicio de calidad. La materialización de una traza conserva su byte original:

```bash
cd realization-engine/mission-02
python3 scripts/materialize_archive.py evidence/claros/main-journey-trace.parts.json
```

Las pruebas concretas de cada realización viven junto a su evidencia. Leer condiciones, acciones y límites antes de ampliar una afirmación. Código correcto, aserciones técnicas, juicio visual y recepción con personas no son acreditaciones intercambiables.

## Continuar y auditar

[CONTINUITY.md](CONTINUITY.md) describe la revisión actual y la siguiente acción. [Correspondencia del patrimonio](evidence/heritage-correspondence.json) vincula las 42 unidades a recursos y decisiones; [baseline](evidence/source-baseline.json) permite comprobar los 582 archivos previos. Los registros de autoría conservan lectura y límites. El [expediente de auditoría](AUDIT.md) reúne realizaciones, originales antes/después, revisión crítica, resolución y recibos de publicación.

Esta entrega no modifica Creative Engine, sus auditorías ni los patrimonios históricos. Creative Behavior sigue suspendido. No se afirma superioridad artística, eficacia comparativa general, conformidad total ni instalación personal.

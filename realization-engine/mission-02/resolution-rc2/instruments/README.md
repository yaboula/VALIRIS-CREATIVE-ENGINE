# Reproducción de instrumentos · RC2

TI-01 y TI-02 se corrigen en los instrumentos activos de observación. Las cinco fuentes de la aplicación PULSO conservan sus bytes de RC1. Los registros individuales son [TI-01](TI-01.md) y [TI-02](TI-02.md); su forma estructurada está en [resolutions.json](resolutions.json).

## Elegir el ejecutable

Los siete runners de `cases/pulso/`, el helper de observación y el ejemplo activo de movimiento utilizan [la misma resolución](../../scripts/browser.cjs):

| Configuración disponible | Resolución |
|---|---|
| `BROWSER_EXECUTABLE` | Se utiliza esa ruta. Tiene precedencia sobre el alias antiguo. |
| Sólo `VALIRIS_BROWSER_PATH` | Se utiliza esa ruta por compatibilidad. |
| Ninguna de las dos | Se solicita `chromium.executablePath()` a la instalación local de Playwright. Respeta su configuración `PLAYWRIGHT_BROWSERS_PATH`. |

Una ruta explícita que no arranca produce fallo. No se busca otro navegador después de ese fallo ni se adopta `/tmp/chromium` por su mera existencia. Una ruta relativa se resuelve respecto del directorio de trabajo; una ruta absoluta evita esa dependencia. Se registran ruta solicitada, ruta efectiva, selector, versión del navegador y versión de Playwright. Un enlace simbólico puede conducir al mismo ejecutable; no implica una segunda versión del navegador.

Desde `realization-engine/mission-02/`, preparar las dependencias fijadas cuando el entorno lo autorice:

```bash
npm ci --ignore-scripts --no-audit --no-fund
```

La aplicación nativa no necesita estas dependencias para usarse. Los instrumentos Node necesitan las dependencias de observación y un Chromium ejecutable. El helper utiliza `server.closeAllConnections`, disponible desde Node 18.2; la ejecución documentada utilizó Node 24.22.3.

Alternativas de navegador:

- Usar un Chromium ya autorizado del entorno y declarar su ruta con `BROWSER_EXECUTABLE`.
- Instalar el Chromium correspondiente a Playwright mediante `npx playwright install chromium`, si ese procedimiento está permitido en el entorno. Sin las variables de ejecutable, el helper usa la ruta gestionada por esa instalación.
- En el entorno Linux compatible con el paquete opcional fijado, ejecutar `node scripts/prepare-browser.cjs`. El JSON devuelve la ruta que debe declararse explícitamente. Esta preparación no lanza el navegador, no instala una cuenta personal y no acredita otras plataformas.

En esta ejecución, `/usr/bin/chromium` era un wrapper sin su binario. El paquete opcional `@sparticuz/chromium@158.0.0` produjo `/tmp/chromium`, verificado como Chromium 158.0.8127.0. Esa ruta es un resultado local de preparación, no una dependencia fija de los runners. No se añadieron los flags serverless del paquete.

## Ejecutar y conservar resultados nuevos

Ejemplo de recorrido completo de PULSO:

```bash
BROWSER_EXECUTABLE=/ruta/autorizada/chromium \
  node cases/pulso/verify-reconstruction.cjs cierre-pulso-01
```

El nombre debe ser nuevo. Por defecto, la salida queda bajo `resolution-rc2/instruments/runs/`. Para mantenerla en otro directorio de pruebas:

```bash
VALIRIS_EVIDENCE_ROOT=/ruta/resultados-nuevos \
BROWSER_EXECUTABLE=/ruta/autorizada/chromium \
  node cases/pulso/capture-reconstruction.cjs captura-01

BROWSER_EXECUTABLE=/ruta/autorizada/chromium \
  node --test adapters/examples/motion-position.test.cjs
```

Los siete instrumentos activos son `verify-reconstruction.cjs`, `capture-reconstruction.cjs`, `verify-focus-reconstruction.cjs`, `probe-gesture-cancel.cjs`, `probe-motion-preference.cjs`, `probe-text-spacing.cjs` y `probe-spacing-paint.cjs`. Conservan sus escenarios originales; sus nuevas salidas no sustituyen los resultados históricos. Los probes de píxeles también requieren Python con Pillow.

Cada ejecución emite un `observation.json`, incluso si el lanzamiento falla antes de crear una página. El registro identifica `stage`, `status`, `observationStarted`, `scope`, ejecutable y limpieza. En consola se emite además el mismo resultado estructurado. `status: completed` sólo significa que terminó el callback; el resultado de las aserciones está en el informe propio del runner y en su código de salida. No se transforma una observación parcial en un pase de aplicación.

## Evidencia producida

La [matriz conservada](verification-2026-12-05T08-28-49-767Z/summary.json) contiene 23 escenarios y sus logs y artefactos originales. Los siete instrumentos terminaron normalmente con una ruta explícita alternativa que incluía espacios. Los siete rechazaron una ruta principal inexistente aun teniendo un alias válido; todos cerraron el servidor y terminaron sin watchdog. También se probaron alias, precedencia, caché gestionada controlada, ejemplo de movimiento y errores posteriores al lanzamiento. El runner principal completó sus 12 grupos de regresión sobre las cinco fuentes intactas de PULSO.

[verify-instruments.cjs](verify-instruments.cjs) conserva el arnés de esa matriz. Sus dos controles históricos finales describen aquel laboratorio Linux: el control positivo de RC1 presupone que existe el antiguo `/tmp/chromium`. No es un requisito de los siete runners corregidos ni del cotejo portable siguiente. Las rutas alternativas y la caché gestionada de la matriz eran enlaces al mismo binario; no se afirma una descarga de Playwright ni cobertura de otro navegador.

El [cotejo del episodio exacto del auditor](auditor-replay-01/comparison.json) es una ejecución adicional acotada. Ejecuta el script original de M3 intacto contra una copia exacta de RC1. Después aplica los mismos bytes del hook de rechazo al runner y helper RC2, también copiados sin alteración. El único ajuste de fixture incorpora el nuevo helper y la resolución del metadato de paquetes. El rechazo es sintético; no describe un crash real.

Para repetir ese cotejo desde un clon completo con las dependencias preparadas y el expediente M3 original extraído:

```bash
python3 resolution-rc2/instruments/replay-auditor-launch.py \
  --audit /ruta/VALIRIS_M3 \
  --out /ruta/resultados-ti-nuevos
```

Este cotejo no necesita un navegador real: rechaza el lanzamiento mediante la dependencia inyectada del auditor. Necesita los objetos Git de RC1 para recuperar el original y un destino nuevo. Las diez comprobaciones del cotejo conservado pasaron.

## Alcance conservado

Los originales M3 se identifican por SHA-256 en el cotejo y permanecen en el expediente independiente. Los archivos históricos de `evidence/` y los ejercicios LINTERNA y Claros refinado no se modificaron. Las nuevas capturas no levantan OBS-01, las anomalías históricas de pintado ni las reservas audiovisuales. La portabilidad comprobada corresponde a selección de ejecutable y gestión de recursos en este entorno Linux; no acredita todas las plataformas, activación nativa ni dominio experimental de los otros stacks.

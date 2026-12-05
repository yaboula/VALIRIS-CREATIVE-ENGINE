# Comprobación independiente de cierre — RC2 recuperada

## Objeto y estatuto

Este expediente selecciona evidencia nueva de recuperación sobre las fuentes originales completas de RC2. Solicita comprobar el cierre de **MAT-01, MAT-02, TI-01, TI-02 e IH-02** y las regresiones pertinentes. La investigación y la arquitectura de cinco especializaciones mantienen su alcance previo.

Fuente histórica: `1e4ca6a85953f81e9f392e3cadf8a293d7acfed7`, árbol `49ade3105e04833af7fa31660dd05f4e19faa45c`. Base RC1: `0d09e2304643aa68a915efd847db874b6105bddd`. Publicación del árbol fuente: `0ce24e52b3db0aeadeb46c0ad795f4a844b023dd`; la revisión final de recuperación es la revisión Git que contiene este expediente. Su SHA, el hash del ZIP y el resultado de lectura final se consultan en el [recibo externo de publicación](https://drive.google.com/file/d/1jwZ-biCwE0zwZ4aNw9h5vGDmr9mjZv92/view?usp=drivesdk).

Las ejecuciones aquí seleccionadas pertenecen a la misión de recuperación. Los informes antiguos siguen en `resolution-rc2/` y en los paquetes originales. Sus fechas y resultados no se han regenerado. Este expediente no contiene el dictamen independiente que solicita.

## Integridad antes del juicio

1. Leer [PROVENANCE.json](PROVENANCE.json): 1.501 entradas fuente, con blob Git, modo y SHA-256; 56 adiciones posteriores de entrega. Los siete enlaces simbólicos históricos se describen por sus bytes de destino Git, sin seguir sus directorios.
2. Leer la [conciliación exacta](integrity/reconciliation.json): 327/327 archivos del overlay concuerdan; las dos modificaciones y 222 adiciones antes ausentes están recuperadas exactamente, incluidas las diez partes M3. Cero reconstrucciones.
3. Comprobar la [restauración independiente](integrity/independent-drive-restoration.json): solo utilizó descargas autenticadas de Drive, restauró los commits y sus árboles, verificó la cadena de padres y ejecutó `git fsck` sin errores ni almacenes alternativos.
4. Comprobar las lecturas independientes de GitHub: [1.501/1.501 entradas de fuente](integrity/independent-github-source-readback.json) y [1.557/1.557 entradas de entrega](integrity/independent-github-delivery-readback.json), con árboles exactos y ausencia de almacenes alternativos. El clon procede exclusivamente de GitHub. La segunda lectura reensambla los tres ZIP originales desde sus partes Git y comprueba hashes y CRC. La comprobación final del presente expediente se localiza en el recibo externo enlazado arriba.
5. Leer la [restauración original desde GitHub](integrity/original-git-restoration-tool-receipt.json) y su [observación independiente](integrity/independent-github-transport-readback.json): los dos commits históricos, inicialmente ausentes del clon, se recuperaron del pack publicado con árboles y padres exactos, `fsck` satisfactorio y referencias, HEAD y archivos de trabajo intactos. La misma observación verifica hashes y CRC de los paquetes nuevos de evidencia, los dos ZIP de recuperación, los recibos originales y M3. No repite las baterías de aplicaciones.
6. Leer la [recuperación del bundle original](integrity/independent-github-bundle-readback.json): 13 partes y manifiesto publicados en `80c7e86f00b07ebd876583188c0c464f91d33b25`; concatenación exacta de 103.678.945 bytes, SHA-256 histórico y `git bundle verify` satisfactorio. La partición es nueva; el bundle completo conserva sus bytes originales.
7. Ejecutar `python3 tools/verify_evidence.py` desde este directorio para comprobar la selección. Los paquetes completos y sus hashes figuran en [ARTIFACTS.json](ARTIFACTS.json).

La [lectura nueva de las distribuciones](integrity/distribution-readback.json) reensambla los tres ZIP desde objetos Git restaurados exclusivamente de Drive: operativo, 597 entradas; desarrollo, 1.358; cierre histórico, 306. Los hashes originales y CRC coinciden. La [revalidación de perfiles](integrity/original-profiles-reverification.json) supera 597 comprobaciones operativas y 1.357 de desarrollo; la [del cierre histórico](integrity/original-closure-reverification.json), 2.445 sobre 305 miembros más su manifiesto. Estas son verificaciones de integridad, enlaces y atribución; no son nuevas ejecuciones de aplicación ni un dictamen intelectual. Los ZIP originales permanecen sin regeneración.

## Cinco hallazgos y evidencia decisiva

| Hallazgo | Solución original conservada | Evidencia nueva seleccionada |
|---|---|---|
| **MAT-01** | IndexedDB como autoridad transaccional; identidad de ensayo, escritor y operación; revisión de documento y tokens por campo; operaciones de alcance propio; confirmación en `transaction.oncomplete`; historial, ramas de conflicto, journal por operación y replay idempotente. | [18 escenarios RC2](evidence/claros/mat01/rc2-2026-12-05T11-48-47.966Z/results.json), [dos episodios RC1](evidence/claros/mat01/rc1-2026-12-05T11-48-44.878Z/results.json). |
| **MAT-02** | Reorganización localizada de la cabecera en pistas y filas; se conservan marca, nota, enlace, contador, orden y foco. | [53 aserciones / 14 condiciones](evidence/claros/mat02/run-after-2026-12-05T11-49-26.151Z/results.json), [control RC1 y perturbación](evidence/claros/mat02/run-before-2026-12-05T11-49-21.283Z/results.json). |
| **TI-01** | Resolver común: `BROWSER_EXECUTABLE`, alias `VALIRIS_BROWSER_PATH` y ejecutable gestionado por Playwright. Una ruta explícita inválida produce fallo, sin fallback silencioso. | [Matriz de 23 escenarios](evidence/ti-ih/matrix/summary.json), con siete ejecuciones configuradas y siete rechazos de ruta inválida, alias y precedencia. |
| **TI-02** | Propiedad y cierre del servidor/navegador en todos los desenlaces; recibos estructurados de fase, error y limpieza. | Recibos `observation.json` de los escenarios de la matriz; [comparación exacta con el auditor, 10/10](evidence/ti-ih/auditor-replay/comparison.json). |
| **IH-02** | Rutas de RE-O07 hacia oportunidades y continuidad; RE-M06 hacia escritura operativa y microcopy. Se preservan formulaciones originales, las otras 40 correspondencias y las cinco especializaciones. | [166 comprobaciones](evidence/ti-ih/ih02-verification.json) y [lectura semántica focal](evidence/ti-ih/ih02-focused-reading.json). La resolución de enlaces por sí sola no acredita pertinencia. |

En MAT-01, los dos episodios iniciales repiten acciones ordinarias del auditor sin inyección de almacenamiento. Los contracasos que abortan transacciones, impiden escrituras o suprimen notificaciones están identificados por escenario. El control RC1 reproduce la pérdida; sus comprobaciones satisfactorias significan que el defecto se reprodujo.

En MAT-02, el control conserva el espaciado exacto M3 y viewport 320 × 720: anchura de documento **340 → 320 → 340 px** al aplicar y retirar el wrap temporal. RC2 mide 320 px en los tres casos de 320 px, conserva la nota larga y los contornos de foco, y comprueba el panel vecino de conflictos. Véase [selección visual](summaries/visual-selection.json).

## Regresiones y reservas

| Verificación | Resultado | Evidencia |
|---|---|---|
| Claros: recorridos, referencias, exportación, recarga, historial y formatos | 32 grupos satisfactorios; sin errores JS, consola o red registrados. | [Resultado](evidence/claros/regression/run-2026-12-05T11-49-56-939Z/verification.json) |
| Recuperación UI | Cinco contracasos satisfactorios. | [Resultado](evidence/claros/recovery-ui/recovery-ui-2026-12-05T11-50-44-178Z/verification.json) |
| Envelopes de recuperación | Dos casos satisfactorios del método original con dependencias simuladas. | [Resultado](evidence/claros/recovery-ui/recovery-envelope.json) |
| PULSO | 12 grupos satisfactorios, incluidos gesto, undo, foco, persistencia, movimiento reducido y preferencias. | [Resultado](evidence/ti-ih/matrix/configured-verify-reconstruction/artifacts/run/results.json) |

Claros se examinó con axe 4.14.1 en cinco estados: cero violaciones automáticas y `color-contrast` incompleto en cuatro. PULSO conserva resultados incompletos de `color-contrast` y `label-content-name-mismatch`; los JSON axe de escritorio/móvil se incluyen junto a su resultado. Las cantidades de escenarios, aserciones y grupos mantienen sus unidades; no se suman como una puntuación global.

Las fuentes permanecieron idénticas. La batería focal y la cabecera registran los cinco archivos Claros; los runners generales/UI registran cuatro. La nueva envoltura de ejecución registra los cinco antes y después por separado; no se añade retrospectivamente un quinto hash a un informe de cuatro.

## Reproducir desde el clone final

Trabajar en un checkout aislado de `0ce24e52b3db0aeadeb46c0ad795f4a844b023dd`, cuyo árbol debe ser el árbol fuente original indicado arriba. Mantener el commit RC1 disponible para los controles. Usar los archivos bajo `realization-engine/mission-02/`, no ejecutar las copias de lectura `original-source/` fuera de su estructura original.

Desde la raíz del repositorio:

```bash
git worktree add --detach ../valiris-rc2-verification 0ce24e52b3db0aeadeb46c0ad795f4a844b023dd
cd ../valiris-rc2-verification/realization-engine/mission-02
```

Preparar las dependencias de observación según el README original y `package-lock.json`: se verificó con Node v24.22.3, Playwright 1.62.1, axe-core 4.14.1 y Chromium 158.0.8127.0. Si se usa la dependencia Linux opcional ya instalada, `node scripts/prepare-browser.cjs` materializa su ejecutable y devuelve la ruta. Configurar la ruta autorizada mediante `BROWSER_EXECUTABLE`; en esta ejecución fue `/tmp/chromium`.

```bash
export BROWSER_EXECUTABLE=/ruta/autorizada/chromium

node resolution-rc2/persistence/verify.cjs --baseline
node resolution-rc2/persistence/verify.cjs
node resolution-rc2/header/verify-header.cjs before
node resolution-rc2/header/verify-header.cjs after
node resolution-rc2/persistence-regression/verify.cjs
node resolution-rc2/persistence-regression/verify-recovery-ui.cjs
node resolution-rc2/persistence-regression/probe-recovery-envelope.cjs \
  cases/claros/persistence.js /ruta/nueva/recovery-envelope.json

node resolution-rc2/instruments/verify-instruments.cjs /ruta/nueva/matriz
python3 resolution-rc2/knowledge/verify_knowledge.py \
  --out /ruta/nueva/ih02-verification.json
```

Los runners Claros crean directorios nuevos con fecha junto a sus entradas. La matriz exige un directorio de salida nuevo. Los demás destinos deben ser nuevos o deliberadamente elegidos por el auditor. Conservar el código de salida, stdout, stderr, JSON, hashes de fuentes y recibos de cierre. En `before`, conservar los fallos esperados de RC1 sin adjudicarlos a RC2.

Para la reproducción exacta del episodio técnico del auditor, usar el expediente M3 original extraído. Sus partes originales también están en el árbol completo:

```bash
python3 scripts/materialize_archive.py resolution-rc2/audit-original/manifest.json
python3 -m zipfile -e resolution-rc2/audit-original/VALIRIS_M3_expediente.zip /ruta/nueva/audit-m3
python3 resolution-rc2/instruments/replay-auditor-launch.py \
  --audit /ruta/nueva/audit-m3/VALIRIS_M3 \
  --out /ruta/nueva/auditor-replay
```

Materializar las partes concatena bytes originales ya verificados; no regenera la auditoría. El replay inyecta rechazo de una dependencia de lanzamiento. No acredita un crash natural de navegador. El fallo de cierre de la matriz se provoca después del cierre real y comprueba que el servidor se intente cerrar de forma independiente.

## Límite del cierre solicitado

Esta evidencia permite juzgar las correcciones concretas, la preservación de fuentes y las regresiones ejecutadas. No acredita recepción humana, dispositivo físico, lector de pantalla real, otro motor, activación nativa del anfitrión, superioridad comparativa, persistencia remota ni supervivencia a pérdida física del almacenamiento. Las reservas históricas fuera de estos cinco hallazgos no se levantan automáticamente.

La selección omite trazas grandes, capturas no decisivas y copias históricas redundantes; permanecen en los paquetes completos de [ARTIFACTS.json](ARTIFACTS.json). No hay evidencia histórica inventada ni ausencias ocultadas como resultado satisfactorio. Si surge una deficiencia concreta, vincularla al archivo, revisión y episodio que la muestran antes de ampliar el alcance.

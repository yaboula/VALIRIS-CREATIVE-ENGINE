# TI-01 / TI-02 — pausa solicitada por el propietario

Estado guardado antes de recibir el expediente M3. No se afirma todavía reproducción exacta de los episodios del auditor.

## Cambios locales implementados

- `scripts/browser.cjs`: una resolución común `BROWSER_EXECUTABLE` → alias compatible `VALIRIS_BROWSER_PATH` → Chromium gestionado por Playwright. Una configuración explícita inválida produce fallo; no se sustituye silenciosamente por `/tmp/chromium`.
- Los siete instrumentos activos de PULSO utilizan el helper; registran el ejecutable seleccionado, versión y condiciones. Las salidas nuevas se guardan bajo `resolution-rc2/instruments/runs`, o bajo `VALIRIS_EVIDENCE_ROOT` si se declara para una ejecución aislada.
- El helper protege creación, lanzamiento, callback y limpieza. Intenta cerrar el servidor aunque el cierre del navegador falle. Cada ejecución emite JSON estructurado y, si se aporta `lifecyclePath`, un `observation.json` exclusivo con fase, alcance, apertura efectiva de la observación y resultado de limpieza. `completed` significa que terminó el callback; las aserciones de aplicación pertenecen al informe del runner.
- `motion-position.test.cjs` utiliza el mismo ciclo de vida y la misma resolución. `prepare-browser.cjs` explica la variable común y las alternativas.
- Las copias históricas en `evidence/` permanecen intactas. Los runners históricos de Claros e integración consumen el helper actual, pero conservan sus fuentes originales; no se ejecutaron contra Claros RC2 en esta batería.

## Verificación ya terminada

`verification-2026-12-05T08-28-49-767Z/summary.json`: **passed**, 23 escenarios, ninguna condición inesperada. Fuentes de los instrumentos y PULSO iguales al inicio y final.

Incluye siete recorridos normales de los instrumentos actuales, siete rechazos deliberados del ejecutable, alias histórico, precedencia, resolución gestionada con una caché controlada, ejemplo de movimiento normal y fallido, fallo durante preparación de la observación y rechazo del cierre del navegador después de cerrarlo efectivamente. En los resultados RC2 se comprobó también que el puerto rechazaba conexiones al terminar.

Dos controles de RC1 usan una copia exacta de las fuentes recuperada del commit base: ignorar `BROWSER_EXECUTABLE` mientras existe `/tmp/chromium`, y un rechazo de lanzamiento inyectado únicamente en el proceso aislado. En este último, el proceso original retuvo su servidor y tuvo que ser terminado por el límite del arnés. Es una reproducción discriminante de la causa desde el código original, no una atribución al expediente del auditor aún ausente.

## Runtime comprobado

`npm ci --ignore-scripts --no-audit --no-fund` instaló las versiones fijadas sin modificar el lockfile. `node scripts/prepare-browser.cjs` materializó `/tmp/chromium`; se verificó Chromium 158.0.8127.0 con Playwright 1.62.1 y Node 24.22.3. `/usr/bin/chromium` era un wrapper sin binario y falló. El runtime alternativo es el paquete opcional documentado; no se añadieron flags serverless.

Las rutas alternativas de la matriz eran enlaces simbólicos al mismo binario (incluida una ruta con espacios). La condición gestionada respetó `PLAYWRIGHT_BROWSERS_PATH` mediante una caché de prueba; no acredita una descarga realizada por Playwright ni otro navegador o plataforma.

## Pendiente al reanudar

Leer los originales TI-01/TI-02 del expediente, cotejar el alcance y añadir documentación final de reproducción y resolución. Revisar la entrega con root y actualizar hashes si se modifican fuentes después de esta batería. No hay commit ni publicación realizados por este agente.

# Revisión cruzada breve · Mesa de montaje

**Objeto:** `integration/01/examples/mesa-de-montaje/`, `app.js` SHA-256 `f9015d1f1208aa4d088dd34955f18522cb1dba42a8406f81023087ee108c5b08`. Revisión interna cruzada, no nueva auditoría independiente. No se editaron archivos de producto ni fuentes originales.

Se leyeron README y JavaScript, se contrastaron los resultados finales y los datos basales de D y se inspeccionaron las capturas finales de escritorio/320 px y la basal de 320 px. Una incompatibilidad concreta justificó una única reproducción focalizada; no se repitió la batería de 24 comprobaciones.

## Hallazgo M-01 · gravedad media: un guardado válido puede superar el tamaño que la propia aplicación admite recuperar

**Ubicación:** `app.js:65` inicia `persist()`, que serializa, escribe y anuncia guardado sin comprobar el límite de recuperación. `app.js:94` y `app.js:96` conservan instantáneas de la mesa y hasta treinta intenciones. En cambio, `app.js:84` rechaza al recargar un texto mayor que `MAX_BYTES = 500000`; `app.js:239` y `app.js:273` aplican ese límite al abrir archivos. La nota de cada fragmento admite 3000 caracteres (`index.html:103`).

**Reproducción ejecutada:** partiendo del ejemplo, se seleccionaron sus seis fragmentos por sus botones y se aplicaron cíclicamente notas distintas de 3000 caracteres. No se inyectó estado ni se utilizó un archivo inicial manipulado. Tras **29 ediciones**, todavía dentro de las treinta intenciones previstas:

| Observación | Resultado |
|---|---|
| Copia compacta persistida | 517.242 caracteres, 517.674 bytes UTF-8 |
| Estado comunicado antes de salir | «Guardado en este navegador» |
| Descarga real mediante «Guardar archivo» | 535.273 bytes |
| Abrir esa misma descarga | Rechazada por superar 500 KB |
| Recargar el origen | No abre la copia; presenta el ejemplo como sesión temporal y detiene el guardado |
| Bytes de la copia anterior | Permanecen exactamente conservados |

La gravedad se limita a **continuidad y portabilidad bloqueadas mediante operaciones admitidas**; no hubo borrado físico ni se afirma pérdida irrecuperable. El aviso posterior es veraz, pero el camino ordinario de edición había producido un guardado que ya no podía retomarse con los mecanismos ofrecidos. La reserva de cuota del navegador no explica este caso: la escritura había sido completada y leída correctamente.

**Recomendación mínima:** hacer coherente el dominio de estados que pueden escribirse/exportarse con el que puede abrirse/recuperarse, usando la misma medida de tamaño. La política debe conservar escritura actual y fichas pendientes y explicitar cualquier limitación del historial. Aumentar una cifra aislada sin comprobar los estados alcanzables no constituye por sí solo esa coherencia. Una prueba focalizada de edición larga → descarga → recarga → apertura debe cerrar el cambio; no hace falta reabrir todos los recorridos.

Evidencia nueva: [instrumento focalizado](mesa-size-probe.cjs), [resultado](mesa-size-probe/result.json), [descarga efectivamente producida](mesa-size-probe/ordinary-export.json), [captura tras recargar](mesa-size-probe/after-reload.png) y [entorno/cierre](mesa-size-probe/lifecycle.json). Runtime observado: Node 24.22.3, Playwright 1.62.1, Chromium 158.0.8127.0 headless. El instrumento completó y cerró navegador y servidor.

## Correspondencias que sí sostiene el material revisado

- **D es materialmente localizable.** La basal mide 8,015625 px para la marca de un minuto con contenido recortado y escalas distintas para un mismo tramo de cuatro minutos. La captura final de 320 px muestra identidad, duración y diferencia en una fila. El informe final mide 20,944442749023438 px para el tramo de cuatro minutos en ambas bandas. La nueva tabla conserva 1 min, 9 min y +8 min junto a un total residual de 36 min + ?. La conclusión está acotada al caso y no presume superioridad universal.
- **El total residual tiene semántica congruente.** `summarize()` conserva una lista de duraciones `null`; el render añade sus nombres y no afirma que el recorrido cabe mientras queden pendientes. Las bandas declaran que omiten esos intervalos. La tabla ofrece el referente que la banda estrecha perdió.
- **Referencia y ensayo mantienen distinta autoridad en las operaciones ordinarias.** La edición y el movimiento modifican `draft`; abrir otra mesa adopta explícitamente una referencia importada. La recuperación anterior se guarda antes de instalar el candidato. El historial conserva instantáneas de ensayo y presupuesto; las fichas sin aplicar bloquean deshacer, coherente con la explicación de la interfaz.

Estas observaciones provienen de lectura y contraste de la evidencia existente; no constituyen una nueva ejecución exhaustiva de importación, deshacer o todas sus combinaciones. La detección no atómica de otra pestaña ya está expresamente limitada en README y no se vuelve a presentar aquí como hallazgo nuevo. Tampoco se verificaron otros motores, dispositivo físico, tecnologías asistidas ni recepción humana.

**Estado al cerrar:** M-01 reproducido y comunicado a quien integra. No se realizó su reparación en esta revisión.

## Seguimiento de M-01 · cierre tras leer la corrección y su evidencia

El hallazgo y la reproducción anteriores permanecen intactos. Se revisó posteriormente el `app.js` corregido, SHA-256 `62093b0e69a3e3c02c45e5232a6eb9a4c27a5032e29d6cb5869f4011a1bf75da`, y el [resultado focalizado del constructor](../../examples/mesa-de-montaje/evidence/m01-run-2026-12-05T14-10-27-960Z/result.json). No se ejecutó otra batería desde esta revisión.

La corrección atiende la causa señalada: `portable()` prepara una única representación compacta, medida en bytes UTF-8, que reutilizan persistencia, respaldo, exportación y adopción. Al superar el presupuesto ordinario de 500.000 bytes retira únicamente puntos lejanos del historial, manteniendo secuencias contiguas; informa del horizonte disponible y retirado. Referencia, escritura actual, presupuesto, selección y fichas pendientes permanecen completos. `readPortable()` aplica el mismo dominio y acepta la descarga que originó M-01.

El límite de lectura de 3.103.264 bytes está derivado de los máximos del esquema y su expansión JSON; las propiedades no comprendidas se rechazan. Permite conservar un contenido esencial válido mayor que el presupuesto ordinario después de retirar su historial. Es una política explícita sobre el horizonte de recuperación, no una truncación de las notas ni sólo un aumento arbitrario del antiguo límite.

La evidencia focalizada contiene **10 comprobaciones favorables**: 29 ediciones ASCII y Unicode; igualdad entre exportación y guardado compacto; fichas pendientes tras recarga/importación; respaldo anterior; apertura de la descarga exacta del hallazgo; lectura de su representación antigua sin sobrescribirla durante el arranque; un núcleo sintético válido de 32 fragmentos y rechazo de una entrada que excede el dominio. El archivo antiguo utilizado tiene el mismo SHA-256 que la descarga producida por esta revisión. La corrida general de 24 comprobaciones declarada por el constructor y la focalizada corresponden al mismo hash de `app.js` que se acaba de leer.

**M-01 se considera cerrado en el alcance reproducido y en la política de portabilidad revisada.** Este cierre se basa en inspección de la reparación y contraste de la evidencia ejecutada por el constructor; no se presenta como una segunda ejecución independiente. La historia ya retirada no se promete recuperable, y permanecen las reservas de cuota real, concurrencia no atómica, otros motores, accesibilidad y recepción humana.

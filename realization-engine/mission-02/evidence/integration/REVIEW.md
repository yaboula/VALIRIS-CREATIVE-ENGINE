# Integración ejecutada · fuentes finales

La ejecución seleccionada es [run-2026-12-03T16-59-08-254Z](run-2026-12-03T16-59-08-254Z/results.json): **ocho grupos PASS**, once hashes de fuentes vigentes e invariables durante la prueba y ningún error de página, consola, petición o respuesta HTTP. La ejecución anterior de las 16:54 se conserva; precede a la corrección del foco de PULSO y no sustituye a la seleccionada. El [runner](verify.cjs) abre Chromium y sirve únicamente estas aplicaciones locales.

## Qué se hizo

Se entró por los enlaces visibles del índice en Claros, se incorporaron dos referencias y escritura propia, se volvió al índice y se abrió PULSO, donde se probó y adoptó T = 972. Al regresar a cada aplicación en el mismo origen, cada una recuperó su propio trabajo. Índice, Claros y PULSO se ejecutaron después a 320 px: su anchura desplazable fue 320 px en los tres casos. El [índice estrecho](run-2026-12-03T16-59-08-254Z/narrow-index.png) permite examinar títulos, entradas y diferencias de tratamiento.

La integración no convierte el almacenamiento local de los dos casos en un documento compartido ni prueba sincronización remota. Su objeto es comprobar acceso, continuidad y ausencia de interferencia entre trabajos independientes.

## Presentación inicial y coste observado

Las mediciones son una ejecución local por condición, en Chromium 158.0.8127.0 headless, servidor loopback sin caché, sin estrangulación de CPU o red. La última condición retrasa deliberadamente `app.js` 250 ms para hacer visible la separación entre proyección inicial y controlador; no representa una red de campo.

| Condición | Ancho | Bytes de cuerpos recibidos | Evento load | Ventana observada |
|---|---:|---:|---:|---:|
| Índice | 1440 | 3.069 | 9,3 ms | 713,1 ms |
| Claros | 1440 | 56.644 | 26,5 ms | 734,4 ms |
| PULSO limpio | 1440 | 57.968 | 32,9 ms | 752,1 ms |
| PULSO con T = 972 guardado | 1440 | 57.968 | 32,0 ms | 748,8 ms |
| PULSO estrecho | 320 | 57.968 | 29,2 ms | 747,2 ms |
| PULSO con controlador retrasado | 1440 | 57.968 | 265,0 ms | 983,0 ms |

No se recibieron entradas `longtask` ni `layout-shift` en esas ventanas. En las cuatro condiciones de PULSO se observó al menos un frame anterior a la activación del controlador. Su caja y etiqueta coincidieron exactamente con las de la presentación final; el estado guardado mostró T = 972 desde esa primera proyección. Los bytes son cuerpos de respuestas, no peso total de protocolo. No se afirman percentiles, Core Web Vitals de campo ni comportamiento bajo carga real.

## Tiempo ejecutado y límites de observación

La [grabación original](run-2026-12-03T16-59-08-254Z/pulso-playback.webm) tiene 793.143 bytes, duración 6,56 s, VP8 y 1280 × 900. Se generó con `recordVideo` de Playwright y FFmpeg disponible; no se transcodificó después. Los 25 fps del contenedor no miden los fps de la aplicación.

El recorrido reprodujo Encuentro, cambió a Relevo y después a Órbita, y pausó. La [trayectoria](run-2026-12-03T16-59-08-254Z/temporal-state.json) conserva 331 muestras y seis snapshots: la fase y las poses permanecieron idénticas durante 750 ms de pausa. Los aproximadamente 5,5 s de reproducción no constituyen una observación de todo el bucle de ocho segundos. Los casos temporales adicionales y el modo reducido se documentan en [PULSO](../../cases/pulso/CASE.md).

Se decodificaron y observaron cuatro frames del vídeo, solicitados en 1,4, 3,2, 5,1 y 6,2 s. Permiten reconocer los motivos, el cambio de objetivo y la estabilidad compositiva del marco; no permiten certificar continuidad perceptual. El [manifiesto de derivados](run-2026-12-03T16-59-08-254Z/decoded-frames.json) conserva origen y hashes. En el frame de 6,2 s la etiqueta del reproductor aún corresponde al estado anterior; ese frame no se usa como prueba visual de la pausa. Una [sonda acotada posterior](paused-surface/results.json), sin cambiar fuentes, verificó estado detenido, etiqueta «Reproducir» y texto «En pausa»; su [captura](paused-surface/paused.png) se observó. No se atribuye una causa probada a la retención de esa etiqueta en el vídeo.

La [inspección](inspection.json) distingue imágenes efectivamente vistas, mediciones y derivados. No hubo observación humana continua de la reproducción ni prueba con dispositivos físicos o lector de pantalla. La evidencia temporal combina ejecución, estados, grabación original y examen de frames, manteniendo separados sus alcances.

## Reproducir

Desde `realization-engine/mission-02/`, con las dependencias y Chromium indicados en [README](../../README.md):

```bash
VALIRIS_FFMPEG=/ruta/a/ffmpeg node evidence/integration/verify.cjs
```

El runner crea una carpeta nueva. `VALIRIS_FFMPEG` permite emplear un ejecutable existente con un registro temporal propio de este proceso; no cambia el home ni la configuración de una cuenta. Sin FFmpeg o navegador ejecutable, registrar el límite y no declarar grabación observada. La sonda de pausa conserva su directorio original y rechaza sobreescribirlo.

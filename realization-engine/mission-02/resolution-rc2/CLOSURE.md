# Comprobación independiente de cierre · RC2

## Pregunta y objetos

Comprobar específicamente las cinco resoluciones y las regresiones próximas. RC1 permanece fijada en `0d09e2304643aa68a915efd847db874b6105bddd`; RC2 identifica sus fuentes en [verification.json](verification.json), su [registro](resolutions.json) y el recibo de distribución externo a los ZIP. El paquete reducido contiene las fuentes y evidencias pertinentes; el desarrollo conserva el expediente íntegro y el ZIP M3 exacto. No se exige reauditar el patrimonio favorable.

## Recorrido discriminante

1. **MAT-01.** Abrir dos pestañas del mismo origen. En A escribir `Texto propio guardado desde pestaña A.` y esperar confirmación; en B seguir T-04; recargar A. Repetir con `SEGUNDO ENSAYO: texto guardado A.` y adopción de las jardineras en B. Contrastar ambas versiones con los originales M3. Después escribir notas desde bases simultáneas: ambas deben poder recuperarse, y resolver una no debe destruir una tercera edición concurrente. Revisar además fallo/aborto y recuperación, no sólo el mensaje de éxito.
2. **MAT-02.** A 320 × 720, aplicar interlineado 1,5, letras 0,12 em, palabras 0,16 em y margen inferior de párrafo 2 em. Observar marca, nota, «Mi ensayo», contador y anillo de foco. La página debe medir 320 px sin ocultación ni recorte. Comprobar navegación y contador mediante incorporaciones reales.
3. **TI-01.** Usar un Chromium válido situado en otra ruta, configurado por `BROWSER_EXECUTABLE`. Comprobar el ejecutable registrado por los siete runners. Contrastar alias, precedencia y la alternativa gestionada documentada.
4. **TI-02.** En una copia aislada, reproducir el rechazo de `chromium.launch` del auditor. Debe existir salida estructurada anterior a la observación, salida del proceso y puerto cerrado; no se cuentan escenarios de aplicación que no empezaron. Revisar que un fallo al cerrar navegador no impide intentar cerrar el servidor.
5. **IH-02.** Abrir los destinos desde el índice y el registro generado. RE-O07 debe desarrollar oportunidad, memoria y recomposición; RE-M06 debe acercar microcopy de acción/autoridad además de tipografía. Cotejar las formulaciones de origen byte a byte; resolver un enlace no basta para decidir pertinencia.

## Instrumentos suministrados

Desde `realization-engine/mission-02/`:

```bash
npm ci --ignore-scripts --no-audit --no-fund
BROWSER_EXECUTABLE=/ruta/chromium node resolution-rc2/persistence/verify.cjs --baseline
BROWSER_EXECUTABLE=/ruta/chromium node resolution-rc2/persistence/verify.cjs
BROWSER_EXECUTABLE=/ruta/chromium node resolution-rc2/persistence-regression/verify.cjs
BROWSER_EXECUTABLE=/ruta/chromium node resolution-rc2/persistence-regression/verify-recovery-ui.cjs
python3 resolution-rc2/knowledge/verify_knowledge.py
```

Los comandos exactos de cabecera e instrumentos, sus parámetros y sus salidas están en [cabecera](header/RESOLUTION.md) e [instrumentos](instruments/README.md). Usar siempre salidas nuevas. La configuración de navegador no autoriza cambiar permisos del anfitrión. La comprobación de hashes del paquete es independiente del juicio sobre la aplicación.

## Estatutos que no cambia este cierre

EX-01 pertenece a LINTERNA independiente. La variante perfeccionada de Claros sigue siendo evidencia de aquel ejercicio. OBS-01 y TI-04 mantienen causalidad pendiente; una corrida favorable de RC2 no elimina las capturas o intentos anteriores. Activación nativa, eficacia comparativa, recepción humana, otros motores y percepción audiovisual no observada quedan fuera de las afirmaciones de resolución.

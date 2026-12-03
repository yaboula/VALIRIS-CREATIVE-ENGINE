# Expediente para auditoría crítica independiente

**Objeto:** VALIRIS Realization Engine 0.1.0-rc.1. **Base preservada:** `ee9bc340178ae9a852a169ce0c82e066372ec939`. **Área de cambios:** `realization-engine/mission-02/`, rama `realization/mission-02`.

Este expediente organiza evidencia para una revisión externa. La autoría y las revisiones registradas pertenecen al equipo constructor; no constituyen aprobación independiente. El [informe al propietario](REPORT.md) explica decisiones y límites. El estado operativo se contrasta con [verificación final](evidence/verification-final.json) y con el [recibo de la distribución publicada](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/tree/realization/mission-02/realization-engine/mission-02/releases).

## Afirmaciones y material para examinarlas

| Afirmación acotada | Evidencia y pregunta crítica |
|---|---|
| Cinco especializaciones con oficio propio | Leer los [núcleos](README.md) y elegir una técnica: ¿contiene mecanismo, decisión, condiciones, excepción y forma de corregir, o depende de exhortaciones? |
| Transformación de 42 unidades y seis capítulos | Contrastar [correspondencia](evidence/heritage-correspondence.json), [índice](shared/heritage-index.md) y originales. ¿La correspondencia cambia una decisión material? Cobertura no equivale a ejecución de cada unidad. |
| Continuidad del agente y ausencia de pipeline obligatorio | Revisar [orientación](shared/orientation.md) y [continuidad](shared/continuity.md). Probar una intervención localizada leyendo sólo lo pertinente. |
| Fidelidad a una concepción de Creative | Abrir [Claros](cases/claros/CASE.md), E02 y E05. Examinar paisaje, huella, referencia y escritura; comprobar que no aparecen inferencias de propiedad, disponibilidad o geografía. |
| Dirección artística diferenciada | Comparar renders de Claros y [PULSO](cases/pulso/CASE.md) al tamaño de uso. Juzgar jerarquía, ritmo, tipografía, materia y adaptación por su intención; dos casos no prueban diversidad general. |
| Interacción no convencional realizada | En PULSO variar T con cada causa conservada, generar una propuesta incompatible, cancelar, adoptar y deshacer. Contrastar campo, regla, teclado y modelo. |
| Tiempo ejecutado | Leer [integración](evidence/integration/REVIEW.md), grabación original y trayectoria. Examinar cambios de objetivo, pausa y alternativa reducida; no usar una captura o FPS del contenedor como prueba de fluidez. |
| Diagnóstico causal e intervención | Revisar episodios de Escape, reflujo bajo espaciado, foco y los fallos de fixtures. ¿Se distingue fenómeno del producto, instrumento y condición no alcanzada? ¿La intervención conserva una virtud? |
| Estado y recuperación | En [Claros](evidence/claros/REVIEW.md), contrastar fuente vigente, consulta histórica, escritura y deshacer. En PULSO examinar formatos, fallo de guardado y conflicto entre pestañas, dentro de su alcance local. |
| Accesibilidad y coste delimitados | Leer resultados completos axe, incluidos incompletos; recorrer teclado y estados. Las mediciones son locales y no acreditan asistentes reales, población o rendimiento de campo. |
| Distribución íntegra y recursos accesibles | Ejecutar constructor, [verificador](scripts/verify_distribution.py) y [materializador](scripts/materialize_archive.py). Contrastar las [pruebas adversas](evidence/distribution-recovery/README.md) y el recibo final. |
| Patrimonio preservado | Cotejar [baseline](evidence/source-baseline.json) y recibos de publicación por SHA/modo y referencias. Los archivos históricos no se editan para facilitar la entrega. |

## Reproducir sin instalar en una cuenta personal

Desde la raíz del repositorio:

```bash
python3 realization-engine/mission-02/scripts/validate.py
python3 realization-engine/mission-02/scripts/catalog.py
python3 -m http.server 8765 --directory realization-engine/mission-02/cases
```

Abrir `http://localhost:8765/`. Para automatización, seguir los requisitos de [README](README.md) y usar las órdenes indicadas por cada CASE. Los runners crean carpetas nuevas: no reemplazar originales ni añadir resultados nuevos a una carpeta antigua. Una regresión se registra con revisión y condiciones propias.

Construir la distribución en un destino nuevo, extraerla fuera del repositorio original, ejecutar `verify_distribution.py` sobre su raíz y el validador con `--no-preservation`. Comprobar que contiene sólo cinco entradas locales generadas. Esto no sustituye un ensayo de selección nativa en un anfitrión real; el [intento disponible](evidence/native-discovery/status.json) quedó bloqueado antes de inicializar.

## Procedencia después del incidente de runtime

El [registro de recuperación](evidence/recovery-2026-12-03.json) pertenece al momento de restablecer el trabajo. Claros conserva fuentes exactas; su informe y su ejecución actual son nuevos. Sus dos trazas originales se recuperaron por hash y CRC. PULSO conserva exactamente el módulo inicial, y cuatro fuentes reconstruidas tienen pruebas nuevas. Parte de la evidencia anterior se perdió y no se presenta como recuperada. La [integración vigente](evidence/integration/REVIEW.md) reemplaza como soporte los antiguos informes y vídeo no disponibles.

La traza grande usa [partes](evidence/claros/main-journey-trace.parts.json) por el límite de transporte de una petición, con reconstrucción exacta verificada. Las partes no constituyen un cambio del original ni una excepción a autorización. El archivo materializado puede abrirse en el visor de trazas después de ejecutar la utilidad.

## Decisión de auditoría

La auditoría puede exigir ampliar un caso, corregir una técnica o reducir una afirmación. Conviene distinguir una falta intelectual, una mala aplicación, una limitación tecnológica y una ausencia de evidencia: no se reparan del mismo modo. Si una cualidad merece mayor desarrollo, formular qué relación se intensificaría y qué debe conservarse. La suficiencia de esta candidata se juzga sobre sus realizaciones y condiciones declaradas, con libertad para cuestionar el propio encuadre del constructor.

# Informe al propietario — RC2 recuperada

## Resultado

**Se recuperó la RC2 original completa y las nuevas verificaciones de los cinco hallazgos son satisfactorias.** El entorno histórico volvió a estar disponible: contenía los cinco entregables originales y los commits fuente `1e4ca6a85953f81e9f392e3cadf8a293d7acfed7` y de entrega `14495ea87bbc5a4b3f72fafc2b7c4f974b6ebeef`. Se verificaron sus identidades y se restauraron ambos desde Drive en un repositorio independiente. [Restauración](integrity/independent-drive-restoration.json).

No fue necesario reconstruir la aplicación ni sus documentos ausentes. La recuperación parcial era auténtica: sus 327 archivos correspondían a 19 modificados y 308 nuevos. El árbol fuente completo contiene 1.501 entradas: 950 preservadas desde RC1, 21 modificadas y 530 nuevas. La entrega posterior añade 56. Los dos informes autorreferenciales explican la diferencia entre las 528 adiciones del inventario histórico y las 530 adiciones Git. [Conciliación](integrity/reconciliation.json).

**Cero originales reconstruidos; cero ausencias pendientes dentro de los árboles e inventarios comprobados.** `AGENTS.md` y `README.md` de Misión 2 se recuperaron con sus bytes originales. Este informe, el índice de continuidad y los resultados de esta misión son documentación y evidencia nuevas, identificadas por separado. [Procedencia](PROVENANCE.json).

## Comprobaciones nuevas

| Hallazgo | Resultado observado |
|---|---|
| MAT-01 · escritura entre pestañas | Los dos defectos RC1 se reprodujeron; RC2 supera 18 escenarios de persistencia, conflicto y recuperación. |
| MAT-02 · cabecera a 320 px | RC1 reproduce 340 → 320 → 340 px con la perturbación causal; RC2 supera 53 aserciones en 14 condiciones. |
| TI-01 · navegador portable | Los siete runners aceptan la configuración; se verificaron alias, precedencia y resolución gestionada dentro de la matriz de 23 escenarios. |
| TI-02 · fallos y limpieza | Los siete fallos de lanzamiento producen recibos y liberan recursos; la reproducción exacta del episodio del auditor supera 10 comprobaciones. |
| IH-02 · RE-O07 y RE-M06 | 166 comprobaciones de identidad/rutas y lectura semántica focal satisfactoria de ambas correspondencias. |

Las regresiones incluyen 32 grupos Claros, cinco contracasos de recuperación desde la interfaz, dos casos de envelopes y 12 grupos PULSO. Las fuentes permanecieron intactas. [Resumen Claros](summaries/claros-summary.json) · [Resumen TI/IH y PULSO](summaries/ti-ih-summary.json).

## Entrega y persistencia

La [distribución operativa original](https://drive.google.com/file/d/1RtLbnx1H3cvKGuvOsstrA7NE2-eDElNW/view?usp=drivesdk) sigue completa e idéntica, con 46.128.147 bytes y SHA-256 `26b4ba98c58776c2a63e7f94cf70e47a07dc4ee6b36bd746ed54158932aca604`. Para empezar, extraerla en una carpeta nueva fuera del repositorio original y seguir `START.md`.

Se reensamblaron los ZIP originales desde el repositorio restaurado exclusivamente de Drive y se verificaron de nuevo: 597 comprobaciones operativas, 1.357 de desarrollo y 2.445 del cierre histórico, todas satisfactorias. Sus hashes originales y CRC coinciden. El ZIP operativo se conserva sin regeneración. [Evidencia](integrity/distribution-readback.json).

El [mapa de artefactos](ARTIFACTS.json) conserva los enlaces y hashes de cierre, recibos, desarrollo, bundle, tres entradas recibidas y respaldos de continuidad. Las tres partes grandes de desarrollo en Drive son nuevos fragmentos de transporte del ZIP original exacto; las 23 partes Git históricas conservan su clasificación de originales. La restauración independiente desde Drive recuperó los dos commits históricos, comprobó sus padres y árboles y terminó con `git fsck` satisfactorio. Los paquetes completos de evidencia nueva [Claros](integrity/claros-complete-readback.json) y [TI/IH](integrity/ti-ih-complete-readback.json) también se descargaron y verificaron íntegros.

Publicación de fuente: `0ce24e52b3db0aeadeb46c0ad795f4a844b023dd`; publicación de entrega: `b1701dcc9f62a1cca6eddfc4c40550711d9d9a91`. Las lecturas independientes de GitHub verificaron las [1.501 entradas de fuente](integrity/independent-github-source-readback.json) y las [1.557 de entrega y los tres ZIP originales](integrity/independent-github-delivery-readback.json), con árboles y hashes exactos. El commit final, el hash del expediente y su lectura remota se consultan en el [recibo externo de publicación](https://drive.google.com/file/d/1jwZ-biCwE0zwZ4aNw9h5vGDmr9mjZv92/view?usp=drivesdk). Las [cuatro referencias protegidas](integrity/protected-refs-readback.json), incluida `main`, se comprobaron intactas. Ambos destinos están identificados en [continuidad](README.md).

El clon GitHub recuperó también los commits históricos exactos, con `fsck` satisfactorio y referencias, HEAD y archivos de trabajo intactos. Las evidencias nuevas completas, los dos ZIP de recuperación, los recibos originales y M3 conservaron hashes y CRC al recuperarse de GitHub. [Restauración y transporte](integrity/independent-github-transport-readback.json).

El [bundle original](integrity/independent-github-bundle-readback.json) se recuperó de 13 nuevas partes GitHub: 103.678.945 bytes, SHA-256 histórico exacto y `git bundle verify` satisfactorio. Se conserva el quinto entregable original sin regenerarlo.

## Límites y siguiente acto

Esta misión aporta verificación interna de recuperación; el auditor debe emitir su comprobación independiente de cierre. No reabre la investigación ni cambia las cinco especializaciones.

Las observaciones usan Chromium headless local. No acreditan otros motores, dispositivo físico, lector de pantalla real, recepción humana, activación nativa automática ni supervivencia a fallos físicos del almacenamiento. Axe no detectó violaciones automáticas en los estados Claros comprobados, pero dejó `color-contrast` incompleto en cuatro; PULSO conserva reservas `color-contrast` y `label-content-name-mismatch`. No se convierte esa cobertura en conformidad integral de accesibilidad.

La candidata y el expediente reducido están preparados para que el auditor compruebe las correcciones y para comenzar el uso local de VALIRIS con sus límites documentados.

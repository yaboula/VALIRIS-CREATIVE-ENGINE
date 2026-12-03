# Representación global de la colección candidata

**VALIRIS — Colección operativa candidata 0.1.0-rc.1**

Estado: tres láminas locales completas, generadas e inspeccionadas. La creación del documento remoto en Lucid fue rechazada por revisión automática. **No existe un documento nuevo, identificador ni URL de Lucid para esta entrega.** Los PNG son representaciones locales, no exportaciones del servicio. Los mapas anteriores permanecieron intactos.

## Láminas disponibles

| Lámina | Contenido | Representación |
| --- | --- | --- |
| Responsabilidades y posibilidad compartida | Siete responsabilidades con origen libre, una posibilidad común y contribuciones recíprocas. El centro es el objeto del trabajo, no una octava autoridad. | [PNG 1](page-1-local.png) · [SVG 1](page-1-local.svg) |
| Patrimonio, exposición y distribución | A/B/C/D como proximidades de conocimiento, fuente editorial, exposición escrita y generador de una entrega completa. Las carpetas individuales dependen de recursos comunes y patrimonio. | [PNG 2](page-2-local.png) · [SVG 2](page-2-local.svg) |
| Continuidad, frontera y evidencia | Autoridad, fundamento y madurez diferenciados; contexto explícito; suficiencia situada; transferencia; clases de verificación con límites. | [PNG 3](page-3-local.png) · [SVG 3](page-3-local.svg) |

![Responsabilidades y posibilidad compartida](page-1-local.png)

![Patrimonio, exposición y distribución](page-2-local.png)

![Continuidad, frontera y evidencia](page-3-local.png)

Las líneas entre juicios y posibilidad compartida expresan relaciones intelectuales. Las flechas de la segunda lámina representan generación de archivos desde la fuente editorial. No se dibuja un flujo P01–P07, un router ni una capacidad de invocación mutua. La posición espacial separa campos de conocimiento, adaptación técnica y evidencia; por ello la especificación conserva su geometría explícita.

## Fuentes y estado representado

La representación se preparó a partir de los siete paquetes existentes, [manifest.json](../../manifest.json), la [orientación](../../shared/orientation.md), el [contexto](../../shared/context.md), el [índice de conocimiento](../../shared/knowledge-index.md), las [decisiones de integración](../../docs/02-integration-decisions.md) y la [aprobación arquitectónica](../../../architecture/12-owner-architecture-approval.md). La comprobación previa encontró los veintiún Markdown operativos de los paquetes sin marcadores pendientes en ellos.

Se observó `AGENTS.md` generado y siete enlaces existentes en `.agents/skills`. Esa exposición escrita no se presenta como descubrimiento nativo validado. La lámina técnica incorpora el estado de cierre comunicado por la integración el 2026-12-03: el inicio del runtime falla y el proxy existente devuelve `Operation not permitted`, sin cambios de permisos. La comprobación estructural y documental está realizada; los ejercicios de lectura y concepción y la revisión interna se conservan con sus alcances. El acceso a los recursos fue explícito; esos ejercicios no se presentan como ejecución de Codex nativo.

Los enlaces de estado permanecen actualizables:

- [Identidad y alcance de la candidata](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/main/collection/manifest.json).
- [Registro de descubrimiento nativo](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/main/collection/evidence/native-discovery.json).
- [Informe de verificación](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/main/collection/docs/05-verification-report.md).
- [Ejercicios conservados y sus condiciones](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/main/collection/evidence/exercises/README.md).
- [Expediente de evidencia](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/tree/main/collection/evidence).

La representación no acredita recepción, eficacia creativa, aceptación definitiva ni auditoría independiente. Realization conserva sus 42 unidades separadas; Creative Behavior y la antigua skill monolítica permanecen suspendidos. La reserva H05 no se considera resuelta.

## Actualización local para el cierre

La tercera lámina distingue ahora «Ejercicios de lectura y concepción conservados. Acceso explícito; no Codex nativo.» de «Revisión interna documentada. Alcance y límites en el informe.». Sus enlaces conducen al [registro de ejercicios](../exercises/README.md) y al [informe de verificación](../../docs/05-verification-report.md). La [revisión crítica interna](../internal-critical-review.md) y la [deliberación transversal](../../docs/06-transversal-review.md) conservan los razonamientos y límites de ese examen. El mapa no fija una cantidad de ejercicios.

La actualización incorpora los hashes actuales de los siete núcleos. P01, P02, P05 y P06 recibieron precisiones editoriales respecto del [manifiesto de las primeras ejecuciones](../exercises/first-seven-run-manifest.json); ese manifiesto conserva la versión efectivamente utilizada y no se reescribe. La versión continúa siendo `0.1.0-rc.1`. El manifiesto final declara `integral-candidate-for-independent-audit` y explicita ejecución por archivos, descubrimiento nativo no verificado y ausencia de documento remoto de Lucid; su hash se recapturó en la instantánea de fuentes. Los cambios de representación no convierten los resultados de una versión en resultados de otra.

Se regeneraron SVG y PNG, el readback y sus hashes. Las láminas primera y segunda conservan sus bytes; la tercera se volvió a inspeccionar. La especificación del intento remoto, su recibo y el preflight previo a ese intento permanecen intactos.

## Rechazo de la creación remota

Se realizó un único intento mediante `lucid_create_diagram_from_specification`, con el título solicitado y tres páginas. La herramienta devolvió el rechazo conservado en [creation-receipt.json](creation-receipt.json). Motivo exacto:

> This action creates a persistent Lucid document at an external destination and embeds detailed project architecture, repository paths, and GitHub links, but the transcript provides no trusted user-authored authorization for this exact external publication (the apparent approval comes from assistant messages, which are untrusted evidence).

La acción no se reintentó mediante otra herramienta o vía indirecta. La alternativa local deja la representación concreta y revisable dentro del repositorio autorizado. No se modificaron permisos ni se compartió ningún documento con terceros. La publicación remota sigue bloqueada; una eventual reanudación necesitaría resolver la autorización con la revisión automática, sin suponer que la especificación preparada constituya permiso.

## Especificación y verificaciones

La [especificación actual](collection-map-standard-import.json) conserva las tres páginas y el estado de la representación local. La [especificación del intento remoto](attempted-lucid-standard-import.json) preserva exactamente la versión enviada antes del rechazo, para no confundirla con las modificaciones posteriores de estado.

El [preflight inicial](preflight-initial.json) encontró quince advertencias de ajuste de texto y ningún error estructural. Se ajustaron textos y tamaños tipográficos; el [preflight previo al intento](preflight-final.json) terminó con **cero errores, cero advertencias y ninguna comprobación omitida**. La [versión local final](preflight-local-final.json), después de actualizar el estado técnico, también terminó con cero errores, cero advertencias y ninguna comprobación omitida. Estas validaciones leen la especificación y no crean ni publican documentos. El servicio no creó documento alguno, por lo que no existen lectura de vuelta ni exportaciones de Lucid.

El [readback local](local-readback.json) compara la especificación actual con los SVG generados: **37 cajas, 16 relaciones y cero discrepancias de texto**. Comprueba dimensiones, archivos, enlaces incorporados y hashes. El render local encontró cero problemas de cabida de texto. Las tres PNG se inspeccionaron visualmente: títulos y cuerpos legibles, cajas separadas y conectores que no atraviesan elementos ajenos. Esas comprobaciones describen los artefactos locales; no verifican el render del servicio, navegación autenticada, permisos, ejecución del agente ni eficacia creativa.

## Reproducción local

Desde la raíz del repositorio:

```bash
python collection/evidence/lucid/build-specification.py
python collection/evidence/lucid/render-local-preview.py
```

El primer script usa la biblioteca estándar y no realiza llamadas externas. El segundo usa Pillow y la fuente local DejaVu Sans para generar los PNG y SVG; tampoco llama a Lucid. Estas dependencias son auxiliares de reproducción de la evidencia visual, no requisitos de las siete skills. Los SVG conservan enlaces a fuentes y navegación local entre láminas; los PNG son representaciones estáticas.

La geometría y los textos permanecen editables en la especificación. Una modificación sustantiva requiere regenerar, comprobar la correspondencia local e inspeccionar de nuevo las imágenes pertinentes. La presencia de una especificación Standard Import no implica que haya sido publicada ni probada dentro de Lucid.

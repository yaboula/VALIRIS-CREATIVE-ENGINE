# Mapa arquitectónico VALIRIS — evidencia de creación y verificación

Fecha: 2 de diciembre de 2026. Estado del contenido: **propuesta no aprobada**. Estado del documento Lucid: **Borrador**.

## Documento entregado

- Título: **VALIRIS — Arquitectura de la colección · propuesta para deliberación**.
- Identificador: `1938d0af-3d3b-4fec-a331-9a5df4ecfdea`.
- [Abrir mapa editable en Lucid](https://lucid.app/lucidchart/1938d0af-3d3b-4fec-a331-9a5df4ecfdea/edit?referringApp=chatgpt).
- Revisión inicial observada tras la creación: **93**.
- Revisión final observada: **112**, con modificación registrada por Lucid el **2026-12-02 a las 20:12:49 UTC / 21:12:49 de Madrid**.
- Cuatro páginas: **53 figuras editoriales y 18 conexiones**. Las 53 figuras son una coincidencia del diseño del mapa; **no representan una figura por cada unidad CE**.

El documento es independiente de los dos mapas existentes. No se emitieron operaciones de edición, comentarios ni cambios de permisos sobre esos mapas. Las últimas revisiones observadas se mantuvieron en **2356** para el mapa general y **402** para el atlas.

## Contenido y decisiones de representación

| Página | Qué permite examinar | Evidencia visual |
| --- | --- | --- |
| 01 · Una visión, siete especializaciones | A recomendada: P01 concepto, P02 soluciones, P03 arquitectura de experiencia, P04 experiencia del usuario, P05 interacción, P06 interfaz y P07 dirección artística. Visión compartida, patrimonio común y continuidad del agente activo. | [PNG 1](page-1.png) |
| 02 · Conocimiento que abre posibilidades | Acceso desde especialización, recursos situados y profundización; entrada por problemas; relaciones creativas y juicio de transferencia; conocimiento disponible durante la concepción. | [PNG 2](page-2.png) |
| 03 · Descubrimiento, propuesta y decisión | Consecuencias sobre el producto y límite de autoridad: el cambio de una decisión confirmada requiere deliberación del propietario. Los cierres respetan contratos y decisiones vigentes; el contexto conserva alternativas y razones. | [PNG 3](page-3.png) |
| 04 · Alternativas que merecen comparación | A: siete responsabilidades. B: cuatro integradas. C: cuatro dominios con concepción global explícita. Valor esperado, riesgos e hipótesis aún por comprobar. | [PNG 4](page-4.png) |

La primera página representa relaciones conceptuales alrededor de una visión de producto. No fija un orden de intervención ni una jerarquía de agentes. La tercera presenta una bifurcación de autoridad para cambios, y declara expresamente que no prescribe un proceso creativo.

La continuidad pertenece al agente activo; el mapa no crea una octava skill coordinadora. La colaboración depende de las relaciones del producto. Los subagentes aparecen como opcionales. La comparación propuesta comienza con un solo agente y el mismo patrimonio de conocimiento. Ninguna alternativa tiene superioridad creativa demostrada.

El patrimonio común está explicitado como **13 capítulos, 53 unidades CE, 8 enriquecimientos y atlas de casos**, accesible desde toda especialización. El mapa no sustituye el atlas detallado.

## Enlaces preservados

Cada página tiene tres figuras con acción URL, para un total de **12 acciones**:

1. [Documentación arquitectónica en GitHub](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/tree/main/architecture/collection).
2. [Mapa general de Creative Engine](https://lucid.app/lucidchart/11d7af78-b7c7-47e3-8fd1-05bd0e5cd467/edit).
3. [Atlas intelectual P08](https://lucid.app/lucidchart/97430b24-8e7d-4e7e-aaa9-19e90c9e32b2/edit).

Las direcciones fueron recuperadas de las propiedades remotas de las figuras y comparadas con la especificación. Esta comprobación acredita la **persistencia de los destinos**, no el resultado de hacer clic en cada enlace.

## Qué se comprobó

**Especificación.** La especificación final pasó el validador con **0 errores, 0 advertencias, 0 comprobaciones omitidas y salida no truncada**. Se conservaron la especificación final y el resultado del validador.

**Persistencia.** Se recuperó el contenido completo de cada página. Cada página constó de una única región y se leyó esa región completa. La comparación contra la especificación verificó todos los identificadores, textos planos, cajas de posición y tamaño de las figuras, extremos lógicos de las conexiones y destinos URL. Resultado: **0 discrepancias**; 53 figuras, 18 conexiones y 12 enlaces.

**Validación del lienzo.** Se aplicaron los validadores `blockOverlap`, `disconnectedEndpoint`, `lineThroughBlock`, `textOverflow`, `textContrast` y `lineTextOverlapsBlock`. Las cuatro páginas devolvieron listas vacías de incidencias e identificadores ausentes. Después de la última precisión textual en la tercera página se repitió esta validación para dicha página, también sin incidencias. Tras la precisión de P06 se repitió la validación de la página 1, también sin incidencias. No se aplicó una regla que tratase las tarjetas editoriales sin líneas como elementos huérfanos.

**Inspección visual.** Se exportaron y observaron los cuatro PNG completos. Se revisaron la legibilidad, ausencia de cortes visibles, separación de tarjetas y conectores, distinción de propuestas y alternativas, y coherencia de los encabezados. La inspección detectó un margen inferior escaso en los rótulos superiores; se amplió su altura. También se separaron Interacción e Interfaz en la columna A para mostrar sus siete responsabilidades sin ambigüedad. La última versión de la página 3 fue reexportada y observada después de añadir la mención explícita a los contratos de cierre. P06 se precisó finalmente como «Cómo permite percibir, comparar y actuar. Relaciones, orientación e inferencia», y se observó su nueva exportación completa.

## Límites de esta verificación

- La revisión visual corresponde a los **PNG exportados completos**; no se inspeccionó el lienzo en un navegador mediante zoom y desplazamiento.
- No se hicieron clics de navegación en las 12 acciones ni se certificó la apertura de los destinos en una sesión del usuario.
- La comparación textual no acredita igualdad tipográfica exhaustiva, posiciones exactas de anclaje de conectores ni todos los metadatos de Lucid. La tipografía y los conectores se revisaron visualmente en los PNG.
- No se alteraron permisos. La lectura de metadatos no equivale a una auditoría de permisos.
- Esta verificación no certifica ni declara resuelta la reserva histórica **H05**. Corresponde a un documento nuevo y tiene el alcance descrito aquí.
- La arquitectura sigue siendo una **propuesta para deliberación**, no una colección instalada ni un resultado experimental. No se crearon skills ni se ejecutaron ensayos de comparación.

## Expediente conservado

| Archivo | Función |
| --- | --- |
| `architecture-map-specification.json` | Especificación final de las cuatro páginas. |
| `preflight-final.json` | Validación de la especificación final. |
| `creation-retry-result.json` | Respuesta de creación con identificador y URL. |
| `metadata-final.json` | Metadatos de la revisión 112. |
| `readback-page-1-final.json` a `readback-page-4-final.json` | Lecturas remotas completas de las páginas finales. |
| `persistence-comparison.json` | Comparación de contenido y estructura, con huellas de las instantáneas y 0 discrepancias. |
| `canvas-validation-final.json` | Validación de las cuatro páginas tras los ajustes de margen y listado. |
| `final-text-and-validation.json` | Última precisión sobre cierres y validación posterior de la página 3. |
| `final-p06-and-validation.json` | Última precisión del juicio representacional de P06 y validación posterior de la página 1. |
| `verify-readback.py` | Comparación reproducible de las lecturas finales y manifestación de los PNG. |
| `edits-layout-and-list.json` | Respuesta de los ajustes de margen y siete responsabilidades. |
| [page-1.png](page-1.png) · [page-2.png](page-2.png) · [page-3.png](page-3.png) · [page-4.png](page-4.png) | Exportaciones finales observadas. |
| `png-manifest.json` | Dimensiones y huellas SHA-256 de las cuatro exportaciones. |
| `original-general-metadata-final.json`, `original-atlas-metadata-final.json` | Revisiones observadas de los mapas originales, sin operaciones de edición sobre ellos. |



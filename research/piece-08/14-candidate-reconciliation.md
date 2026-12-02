# P08 — Reconciliación de candidatos y versiones, continuidad 03

Fecha: 2026-12-02. Registro vigente para este avance, complementario del [inventario histórico de 790 rutas](08-path-register.csv). No es un corpus definitivo ni un censo de skills independientes. El [checkpoint](17-study-checkpoint.md) indica dónde reanudar y el [registro de búsqueda](15-search-coverage.md) distingue pistas de contenido verificado.

## 1. Denominadores e identidad de los registros

Los 31 descubrimientos iniciales de [04](04-candidate-register.md) se ampliaron históricamente con D032–D041 en [verificación C](07-tree-verification-c.md). Se respeta esa numeración. Las **cuatro nuevas entradas de descubrimiento cualificadas por contenido** son D042–D045; dos alcanzan expediente completo y dos quedan preliminares. No se renumera lo anterior.

El registro 08 mantiene **790 filas**, procedentes de 36 repositorios recuperados en el rastreo histórico. No se añaden las nuevas rutas a ese denominador ni se reemplazan sus blobs originales por versiones posteriores. En esta sesión cambian únicamente `estudio` y `estado` de las filas que recibieron trabajo efectivo. Los campos `registro`, `repositorio`, `ruta`, `ref`, `blob_sha` y `bytes` mantienen la evidencia del descubrimiento original.

El [registro complementario por versión](evidence/14-candidate-version-register.csv) contiene **18 filas**: diez unidades con expediente, dos lecturas de dependencia/contexto, cuatro candidatas preliminares y dos variantes de linaje. Incluye identificador D, fila histórica cuando existe, S, clase de fila, repo/ruta, commit, blob actual, blob histórico, estado, situación de licencia y decisión. Esas 18 filas **no son 18 skills nuevas**. La identidad de contenido se distingue de la ruta de distribución, la colección y la independencia intelectual.

### Estado actual de las 790 rutas

| Estado registral | Filas | Interpretación |
|---|---:|---|
| `analisis_documental_completo` | 14 | Unidades históricas con estudio delimitado completo, sin eficacia presumida. |
| `analisis_documental_nucleo_completo_ejemplos_parciales` | 1 | S007 mantiene sus ejemplos parcialmente examinados. |
| `lectura_parcial` | 2 | Taste S014 e Impeccable S015, con unidad y pendientes explícitos. |
| `analisis_documental_parcial` | 1 | Apple S016, manifiesto por archivo. |
| `dependencia_textual_leida_sin_estudio_independiente` | 1 | 0074, compartida por S013/S017. |
| `lectura_contextual_integra_sin_estudio_independiente` | 1 | 0075, contraste de S018. |
| `inspeccion_preliminar_contenido_dependencias_pendientes` | 2 | OpenAI 0636 y SvaraNova 0734. |
| `ruta_verificada_pendiente_pertinencia_linaje` | 768 | Ruta localizada; no se atribuye lectura ni selección definitiva. |
| **Total histórico conservado** | **790** | No denominador de capacidades o cobertura disciplinar. |

Los 14 completos históricos más **S019 y S020**, incorporaciones externas al inventario, producen 16 estudios completos en el total de veinte expedientes. D044/D045 no reciben S por tener lectura preliminar. Las pistas localizadas solo por buscador permanecen en el log; tampoco reciben S ni aumentan el corpus seleccionado.

## 2. Unidades estudiadas en esta continuación

Los commits completos, rutas y blobs están en el CSV complementario y cada expediente. Los prefijos de esta tabla son ayudas de lectura, no sustitutos de esos identificadores.

| Unidad / origen | Versión fijada | Decisión fundada y alcance | K |
|---|---|---|---:|
| [S011 — MengTo brand worlds](analyses/S011-reference-inspired-brand-worlds.md), D029 / 0422 | `a207db3baf42` | Completo de lo distribuido: cuatro textos y cinco JPG. Pertinente para referencias, parentesco y significado expresivo. Referencia original y V1 ausentes; no prueba bilateral de originalidad/proximidad/mejora. | 5 |
| [S012 — Owl illustration-style](analyses/S012-illustration-style.md), D028 / 0345 | `42241ae6e1f7` | Completo; cinco textos y bloque equivalente en agregado. Vocabulario condicional de ilustración, aportación acotada; sin ejemplos visuales locales o evaluación. | 2 |
| [S013 — Shreyas design-critique](analyses/S013-shreyas-design-critique.md), D009 / 0053 | `3864a12cc72e` | Completo; once textos pertinentes. Se conserva crítica y linaje; conocimientos útiles ya cubiertos, sin forzar nuevas K. | 0 |
| [S014 — Taste](analyses/S014-taste-skill.md), D003 / 0004 | `952435f63ace` | Parcial avanzado: 17 textos completos, 15 dentro de una unidad de 1631 archivos. Mecanismo de variación y gate descritos estáticamente; kit, bibliotecas y otros materiales pendientes. | 0 |
| [S015 — Impeccable](analyses/S015-impeccable.md), D002 / 0003 | `b5394650b94d` | Parcial: entrada, 13 de 50 referencias, cuatro textos raíz y dos imágenes. Pertinente para comparación, composición y alcance expresivo; 37 referencias y 12 scripts/datos de unidad pendientes. | 4 |
| [S016 — Apple](analyses/S016-apple-design-skill.md), D033 / 0649 | `ab027f02f515` | Parcial: 29 contenidos íntegros cubren 30 rutas, 105 HIG pendientes. Especialización concreta de interacción; plataforma y extracción limitan transferencia. | 5 |
| [S017 — Shreyas design-ui](analyses/S017-shreyas-design-ui.md), D009 / 0068 | `3864a12cc72e` | Completo; diez textos, compartidos con S013. Retener dos precisiones de oficio, no recetas estéticas ni normas simplificadas. | 2 |
| [S018 — Product breadboarding](analyses/S018-product-breadboarding.md), D009 / 0076 | `3864a12cc72e` | Completo; ocho coberturas textuales incluidas variantes equivalentes. Explicación funcional, relaciones y estado; no método demostrado de invención. | 5 |
| [S019 — OOUX Facilitator](analyses/S019-ooux-facilitator.md), **D042** | `317b318df270` | Completo; cinco textos más paquete inspeccionado estáticamente. Identidad, relaciones y acciones situadas; adaptación independiente, no proceso oficial íntegro. | 5 |
| [S020 — NTCoding visualization](analyses/S020-data-visualization.md), **D043** | `21c61010e608` | Completo de unidad de un archivo más README. Representación ligada a razonamiento; bibliografía externa solo contrastada selectivamente. | 4 |
| **Incremento** | | **Siete completos y tres parciales; no diez validaciones.** | **32** |

S013 y S017 suman **once archivos únicos en el conjunto**, no 21 lecturas independientes. No se produce un total agregado de archivos mezclando lecturas, equivalencias, imágenes y contenedores: las coberturas por unidad y los manifiestos mantienen esas diferencias.

## 3. Linajes, versiones y licencias

**Impeccable.** El registro histórico 0003 conserva entrada `4fd3180d32ecab8d2e222e1a58177993143c8217`. La estudiada aquí es `543cbb9c684cbef62e54fa961391460362a5102c`: diff de entrada limitado a versión 4.12.1 → 4.13.0. No prueba equivalencia de auxiliares. README declara origen en Anthropic frontend-design; LICENSE Apache 2.0 y NOTICE incorporan atribuciones y licencias diferenciadas. La coincidencia con S001 no se cuenta como evidencia independiente. [S015](analyses/S015-impeccable.md).

**Shreyas crítica/UI.** La referencia a `.impeccable.md` y vocabulario coincidente sugieren relación, pero los blobs actuales comparados no son iguales y no se reconstruyó importación histórica. Design-ui declara Apache 2.0 y atribución Anthropic con un NOTICE que no se localizó; no se extiende esa declaración a todas las unidades del repositorio. La falta de licencia resuelta no borra el análisis propio, pero tampoco autoriza copia literal. [S013](analyses/S013-shreyas-design-critique.md), [S017](analyses/S017-shreyas-design-ui.md).

**Breadboarding.** Se contrastó íntegramente con `rjs/shaping-skills` en `23e32c1ee2293595906d0d55f44424427afa7bac`. El cuerpo de `breadboarding/skill.md` es idéntico a 0076; cambian nombre y descripción de frontmatter. `breadboard-reflection/skill.md` y 0075 son equivalentes salvo frontmatter y nombre de invocación. Es una familia intelectual, no cuatro unidades independientes. No se demuestra un commit concreto de importación ni un fork GitHub. El README rjs declara obsolescencia de las skills; ello limita una recomendación de uso, no invalida automáticamente el contenido intelectual. No hay licencia global aplicable localizada. [S018](analyses/S018-product-breadboarding.md).

**OOUX.** `s1dd4rth/ooux-skill` redirige a `s1dd4rth/ooux`: alias, no segunda fuente. El paquete `ooux.skill` contiene tres textos; las referencias coinciden y la entrada carece de la línea de licencia añadida al source. MIT raíz leída. La adaptación atribuye OOUX/ORCA a Sophia Prater, pero su descripción de 15 pasos no coincide con los 16 de la página oficial consultada. No se inventa qué paso falta ni se atribuye lectura del curso/libro. [S019](analyses/S019-ooux-facilitator.md).

**Visualización.** NTCoding y SvaraNova no se deduplican por nombre: sus principales leídos tienen distintos workflows, código, formateadores y dependencias. No se ha establecido genealogía textual. OpenAI 0636 pertenece a otra colección coordinada, con dependencias compartidas todavía pendientes. El cierre de S020 no se transfiere a ninguna de ellas. [S020](analyses/S020-data-visualization.md).

**MIT y materiales asociados.** S011/S012 tienen licencia raíz leída; no incluye por inferencia toda referencia futura externa. Taste MIT no acredita derechos de cada activo, fotografía o adaptación. Apple declara MIT para la skill y distingue copyright Apple del corpus HIG. En NTCoding no se localizó licencia aplicable. La [separación de patrimonio Realization](18-realization-knowledge-dossier.md) conserva estas condiciones para cualquier deliberación futura.

## 4. Candidatas preliminares con contenido leído

| Identificador | Fuente y motivo de seguimiento | Contenido leído / pendiente inmediato |
|---|---|---|
| D032 / 0636 | `openai/plugins`, `plugins/build-web-data-visualization/skills/visualization-strategy-and-critique/SKILL.md`, commit `981b02c0c44058b595f3b4180002c3ae3c806d40`. Pregunta, forma y espacio de trabajo analítico. | Seis archivos locales y README completos. Quince foundations, contrato avanzado y tres hermanas indicadas pendientes; delimitar dependencias transitivas. Siguiente: `references/foundations/task-abstraction-and-chart-selection.md` bajo el plugin. Sin licencia global localizada; alcance específico pendiente. |
| D038 / 0734 | `SvaraNova/skills`, `frontend/data-visualization/SKILL.md`, commit `11500cb05b44fc01eac8537ad656006727146abb`. Correspondencias y realización distintas a S020. | Principal completo. Cuatro referencias, LICENSE y README pendientes. Siguiente: `frontend/data-visualization/references/chart-selection.md`. MIT declarada/metadata, no LICENSE leído todavía. |
| **D044** | `first-fluke/oh-my-agent`, `.agents/skills/oma-brainstorm/SKILL.md`, commit `7911db81de9a69094effe36a53692d8f080d5735`. Contradicción funcional como pista a contrastar con R04/S004. | Principal y `resources/triz-lite.md` completos. Siguiente: `.agents/workflows/brainstorm.md`; cuatro referencias core, licencia, README y variantes pendientes. Recurso TRIZ con blob igual entre copias; principales distintos sin equivalencia demostrada. |
| **D045** | `joeseesun/qiaomu-design`, `SKILL.md`, commit `ccd9cecb5b1f1e994eebf7bd814f2f0c35fe3bea`. Fuente china con repertorio y donantes declarados; posible delta tipográfico/cultural a comprobar. | Principal chino completo, frontmatter 3.10.0 y encabezado 3.9. Siguiente: `references/user-preferences.md`; ramas, referencias, scripts y materiales donantes pendientes. MIT en metadata; LICENSE no leído. |

Los pendientes exactos con blobs están en [manifiesto de descubrimiento](evidence/14-discovery-source-manifest.json) y [continuidad estructurada](evidence/14-discovery-continuity.json). Son 92 archivos directos inventariados, no todos los archivos de los repositorios ni todas sus dependencias transitivas. La cualificación preliminar no equivale a estudio completo o adopción.

## 5. Corpus seleccionado y condiciones de continuidad

El conjunto efectivamente estudiado comprende S001–S020 con los límites ya indicados. Las unidades parciales permanecen seleccionadas para estudio; no se recortan sus dependencias para presentarlas como completas. Manifiestos: [Taste, 1665 rutas de repositorio](analyses/S014-taste-skill-file-coverage.csv), [Impeccable, 63 archivos de unidad y seis de contexto](evidence/S015-file-coverage.csv), [Apple, 137 rutas](evidence/S016-file-coverage.csv).

Los estudios completos se conservan incluso con cero K nueva o con permiso de reutilización literal sin resolver. Las cuatro candidatas preliminares requieren lectura y juicio antes de decidir expediente. El resto de rutas históricas y pistas buscadas siguen abiertas a cualificación según pregunta; no se excluyen por nombre, tamaño o popularidad. D034, `vasilyu1983/AI-Agents-public`, volvió a responder 404 el 2026-12-02: no se conoce la causa y no se considera analizado.

P08 sigue abierta. Número y arquitectura de skills, recursos compartidos, coordinación e incorporación del conocimiento quedan pendientes. Este registro organiza evidencia y estados de investigación, no prescribe cómo debe operar Creative Engine.

# P08 · Etapa 05 — Trazabilidad integral y control de preservación

Fecha: 2026-12-02. Este documento explica cómo volver desde el patrimonio consolidado hasta sus aportaciones y cómo examinar lo que una correspondencia de identificadores no demuestra. Es una comprobación propia de la consolidación, no la auditoría independiente de etapa 06 ni una declaración de cierre de P08.

## 1. Qué se puede comprobar

El registro original contiene **129 identidades distintas: 114 S-K y 15 C-K**, distribuidas en 31 expedientes de skills y ocho complementarios. Cada identidad conserva expediente, ruta, blob de origen, título y localizador de línea. Los K01–K06 locales de S006 se expresan como S006-K01–K06 para evitar colisiones, sin modificar el original. La base está fijada en el commit `2508e34f1c57832353228f1057a9908710d1698e` y árbol `c1a30d4f2213c9079078859673167024e7ac96dd`.

La concordancia asigna a cada origen uno o varios destinos con ancla verificable. Conserva el matiz que justifica retenerlo, la razón de integración, los límites y la aplicación propia de Realization. No se iguala una relación secundaria con un nuevo conocimiento de oficio. Cuando Realization usa una formulación como antecedente contextual, la matriz lo declara; cuando un origen tiene allí su destino principal, sigue recuperable desde su identificador original.

El resultado organiza **53 unidades documentales de Creative y 42 de Realization**. Son localizadores de desarrollos extensos. Una unidad puede contener varios mecanismos relacionados y una K puede contribuir a varias unidades. El atlas material tiene además veinte localizadores de grupos o casos. Ninguna de estas cifras equivale a una cuenta de capacidades, disciplinas cubiertas, obras examinadas o mejoras del agente.

## 2. Archivos de la matriz

| Recurso | Para qué sirve |
|---|---|
| [Concordancia de las 129 K — CSV](evidence/37-origin-traceability.csv) | Recorrer o filtrar cada origen, su tratamiento, destinos, matiz, razón, límites y aplicación diferenciada. |
| [Concordancia de las 129 K — JSON](evidence/37-origin-traceability.json) | Conservar la estructura completa y varios destinos sin reducir sus relaciones a una celda. |
| [Cobertura semántica sin K — CSV](evidence/37-non-k-coverage.csv) | Localizar observaciones, ejemplos, contraejemplos, condiciones, críticas, correcciones y límites no agotados por las formulaciones. |
| [Cobertura semántica sin K — JSON](evidence/37-non-k-coverage.json) | Conservar localizador, contenido concreto, matiz y destinos de cada control, incluidas perspectivas Creative y Realization. |
| [Manifiesto de unidades y materiales](evidence/37-unit-manifest.json) | Encontrar cada desarrollo y sus orígenes; comprobar anclas y blobs de los capítulos. |
| [Registro de lectura](evidence/37-reading-register.json) | Distinguir lectura íntegra de expedientes, lectura cruzada, antecedentes y cobertura externa no ampliada. |
| [Identidades originales](evidence/33-origin-register.json) y [árbol de origen](evidence/33-source-snapshot.json) | Reconstruir el punto de partida sin depender de la organización posterior. |

Las matrices CSV y JSON expresan la misma información de fondo. JSON conserva mejor la pluralidad de relaciones. Las rutas se refieren al repositorio, y los destinos a archivos persistentes; las notas de trabajo intermedias no son requisitos para recuperar el conocimiento.

## 3. Qué significa el tratamiento de una formulación

Una integración reconoce un núcleo compartido, pero conserva las diferencias de contexto que lo hacen útil. Por ejemplo, S001-K02, S007-K04 y S011-K04 alimentan el origen situado de una dirección en CE-A01. La transferencia dinámica de S002 y la transformación de una observación de S023 se desarrollan en esa misma unidad sin declararlas idénticas. Restauración de instrumentos, propuesta fotográfica provisional, archivo sonoro, memoria familiar y cuenco remendado mantienen posibilidades y contraejemplos propios.

Una especialización añade una distinción que no puede recuperarse sólo desde la formulación general. C008-K01 conserva dependencias conjuntas: dos conjuntos pueden compartir las mismas distribuciones individuales y responder de modo diferente a una pregunta sobre la relación entre variables. Esa diferencia se desarrolla en CE-F32 y RE-C05; no queda absorbida por una mención genérica a representar incertidumbre.

Una correspondencia múltiple puede ser necesaria para preservar riqueza. S025-K03 desarrolla composición de líneas en CE-A06, materialización temporal en Realization y conexiones con significado entre medios. No se cuenta tres veces un descubrimiento: se hacen recuperables tres aplicaciones de una relación con sus condiciones. Los ejemplos son hipotéticos cuando no existió ejecución o escucha.

Un destino principal en Realization preserva detalle que sería fácil expulsar por ser técnico. S006-K05 mantiene límites concretos del detector: límite de lectura textual y decodificación, normalización, fragmentos, identidad de entradas e historia Git. Estos detalles siguen en RE-E05 y no se reducen a la frase «un detector puede equivocarse». Creative conserva la consecuencia para el juicio sobre referencias; no necesita convertir ese script en una técnica generadora.

Un conocimiento contextual puede precisar cómo interpretar evidencia o responsabilidades sin convertirse en una operación de producto. S004-K06 conserva el valor y límites de la objeción material en colaboración creativa. No reactiva Creative Behavior, no impone un debate adversarial y no se confunde con C005/S029, cuyo objeto son las personas que participan dentro de un producto.

Una crítica de fundamento puede rechazar una prescripción concreta sin eliminar toda la aportación. S030 conserva la posibilidad de cálculo incompleto, corrigiendo el pseudocódigo que perdía la suma o las ramas al encontrar un hueco. S027 conserva cambios de régimen y de portador de una restricción sin adoptar una probabilidad contrafactual no calibrada. Los destinos no rehabilitan automáticamente las instrucciones, cifras o relatos criticados en origen.

La reducción del número no orientó estas decisiones. No se descartó una identidad por mera repetición de vocabulario. Los errores y exclusiones justificadas permanecen localizables en los desarrollos, la matriz sin K y el [registro de decisiones](36-consolidation-decisions.md).

## 4. Control del contenido que no cabe en 129 identificadores

La lectura íntegra y la preservación semántica son comprobaciones distintas. Para la segunda se registraron unidades concretas: una observación material, un contraejemplo, una diferencia normativa documentada, un límite de inferencia, una comparación de versiones, una crítica de benchmark o un cursor que condiciona el alcance. No se sustituyeron por una fila genérica que diga «expediente cubierto».

Los controles proceden de tres lecturas especializadas —concepción, arte y realización— y de la recuperación de descubrimientos y contexto histórico. Algunas filas se solapan deliberadamente: una observación puede exigir una decisión de concepción y otra de oficio. Ese solapamiento no se interpreta como conocimiento independiente. La cantidad de controles tampoco prueba por sí sola que nada se haya perdido; permite que otra revisión busque una pérdida concreta y discuta el destino registrado.

Seis expedientes con cero K propia reciben atención explícita:

| Expediente | Contenido que debe poder recuperarse |
|---|---|
| S013 | Límites de juzgar por apariencia de IA; jerarquía entre intención, evidencia y preferencias; cuotas de crítica; autoridad de hechos, inferencias y decisiones. |
| S014 | Catálogo y lotería de apariencia, ficha de hechos, voz, geometría que puede forzar contenido, gates y normalización técnica, parcialidad de su gran kit. |
| S024 | Relación entre texto e imagen; preservar incertidumbre y hechos; afirmaciones de difusión o porcentajes que no se convierten en evidencia por reformularse. |
| S031 | Perspectivas superpuestas, causas compartidas, costes de robustez y alcance cualitativo; adaptación con diferencias de licencia y sin nueva K. |
| C004 | Qué midieron los estudios de analogía, muestreo verbalizado y semillas; versiones, comparadores y límites; citas que no validan el procedimiento completo. |
| C007 | Observaciones de Kentridge, Matisse y LeWitt; estado, escala, contexto, pérdidas y recuperaciones; distinción entre observación, documentación, interpretación y recepción. |

Los [descubrimientos sin nuevo expediente](consolidated/research-context.md) también quedan representados: reconvergencia narrativa, gesto y liberación, lenguaje audiovisual parcial, analogía convergente, máquinas de estados, visualización por tarea, Svara, incursión multilingüe, HCI, hipótesis, common ground y negociación profesional. Se preservan equivalencias de distribuciones, linajes dudosos, licencias y sesgos de descubrimiento.

Los [antecedentes históricos](consolidated/historical-context.md) se identifican en una categoría propia. R01–R04 y P01–P07 no se cuentan como aportaciones nuevas de P08. Su presencia impide confundir una especialización con una obligación ya existente o reinterpretar un cierre operativo como validación experimental.

## 5. Integridad de fuentes y cobertura de lectura

Los 39 expedientes se releen íntegros en sus textos documentados; el frente independiente de Realization los recorre además junto a los dossiers 18/24/30. Esto no equivale a releer todos sus repositorios, medios y bibliografías externos. La recuperación de 171 blobs de base establece integridad de la copia, no lectura intelectual de cada archivo.

S007 mantiene núcleo completo y ejemplos parciales. S014, S015, S016 y S025 mantienen sus lecturas parciales. Los C preservan versiones, medios observados y contrastes selectivos. El siguiente paso externo, si más adelante resulta pertinente y se autoriza, sigue siendo el fijado en [31](31-study-checkpoint.md) y reproducido en [39](39-stage06-checkpoint.md). Consolidar no convierte esos pendientes en leídos ni en obligaciones de agotar una biblioteca.

Los originales no se reescriben para hacerlos coincidir con una síntesis. Los hashes permiten detectar esa alteración; las fuentes con licencia o atribución incierta mantienen esa condición. El corpus usa análisis y ejemplos propios, no importa instrucciones, código, imágenes, partituras o películas ajenas. La licencia de un repositorio no se extiende automáticamente a sus referencias.

## 6. Cómo puede revisar el conjunto la etapa 06

Desde un origen puede comprobarse si su destino conserva el problema, el mecanismo, una aplicación, el contraejemplo y la condición que limitaba su valor. Desde una unidad consolidada puede examinarse si la integración está fundada, si la relación propia se presenta como elaboración y si la formulación general ha borrado diferencias. Desde un caso material puede comprobarse que el juicio no excede el medio realmente observado.

Los casos delicados son especialmente informativos: los seis expedientes sin K, los orígenes con destino principal Realization, las fuentes parciales, los errores corregidos, las tensiones legítimas y los ocho enriquecimientos propios. La revisión puede encontrar una pérdida aunque todos los identificadores tengan destino, o una generalización excesiva aunque todos los enlaces funcionen.

La [comprobación documental de entrega](evidence/39-documentary-check.json) registra identidades, enlaces y preservación local; la evidencia de publicación distingue esos controles de la persistencia remota. Ninguna comprobación mecánica sustituye la evaluación de profundidad, fertilidad o suficiencia. Esa valoración pertenece a la etapa posterior, junto con la deliberación del propietario sobre el cierre de P08.

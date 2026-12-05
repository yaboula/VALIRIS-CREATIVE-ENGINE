# P08 · Etapa 06 — Recuperación y revisión focal de H03/H04

Fecha: 2026-12-02. Objeto: trabajo local anterior recuperado de `/workspace/scratch/07750c07de5e/valiris_stage06`, comparado con la versión publicada y auditada `2e79471417775433cb6a2e09d4653fe6c0dfa5e7`. Esta revisión no repite la auditoría integral ni atribuye a la conversación nueva la autoría de las correcciones anteriores.

## 1. Qué se recuperó y qué se hizo ahora

Se recuperaron los cinco archivos del documento 37 y sus matrices, el manifiesto de unidades actualizado y los registros anteriores `traceability-resolution.md`, `traceability-resolution.json`, `traceability-verification.json`, `update_traceability.py` y `check_traceability.py`. La corrección estaba realizada y disponía de comprobación local previa; no estaba publicada en la cabeza remota examinada al inicio de la recuperación.

No se sustituyó ese trabajo por la propuesta paralela de esta conversación. No se editaron matrices ni capítulos desde este frente. Se leyeron los hallazgos independientes H03/H04, las cabeceras, leyendas y políticas completas de las matrices recuperadas, el documento 37 corregido, el informe anterior y los dos scripts anteriores íntegros. Se contrastaron directamente los seis localizadores H03 y las cinco precisiones adicionales H04 con sus pasajes. Se inspeccionaron las distinciones de conservación y la discrepancia de localizador indicada abajo.

Se ejecutó una vez el comprobador anterior, tras leerlo, cambiando únicamente la ruta de salida para no sobrescribir su evidencia histórica. Resultado: `recovered-traceability-recheck.json`, PASS. Se añadió una comprobación focal de equivalencia de los 638 registros originales con `original_record` del archivo independiente y de los campos CSV que el comprobador previo no contrastaba expresamente: destinos, alcance, punteros de contrastes adicionales y roles semánticos. No hubo discrepancias.

La lectura semántica íntegra de las 638 valoraciones es una actuación declarada y documentada por la conversación anterior. La nueva revisión acredita la identidad de esas valoraciones y contrasta los cambios focales; no se atribuye una segunda lectura semántica integral ni una nueva auditoría independiente.

## 2. H03: seis correcciones recuperadas

| Control | Corrección observada | Comprobación semántica |
|---|---|---|
| RE-N-S019-02 | Añade RE-O02 y conserva RE-O03/O04. | O02 distingue retirar pertenencia de borrar el objeto; O03 aporta recuperación y O04 transferencia/copia. Los roles recuperados explican la diferencia. |
| RE-N-S009-02 | Añade RE-E03 y conserva RE-E01/E07. | E03 contiene la cautela sobre tickets, opiniones y representatividad poblacional. E01 y E07 conservan correspondencia de evidencia y alcance. |
| RE-N-C001-02 | Añade RE-O05 y CE-F25; conserva RE-O06. | O05 distingue igual verbo de igual semántica; O06 mantiene fijaciones y relaciones. CE-F25 conserva la precisión sobre el uso de *currying*, con detalle terminológico en C001. |
| ROOTNC-LIN02 | Añade `14-candidate-reconciliation.md` como fuente adicional, con blob y localizador. | El apartado OOUX contiene alias, diferencia de línea de licencia del paquete y atribución. No se elimina la fuente original 20. |
| ROOTNC-COV01 | Añade `26-stage04-discovery-register.md`, con blob y localizador. | El pasaje contiene las 764 rutas históricas pendientes y distingue ese denominador del número de expedientes. Se conserva la fuente 15. |
| ROOTNC-COV02 | Añade `20-generative-discovery-register.md`, con blob y localizador. | Hypernatural aparece como pista sin cobertura primaria, junto con otras pistas. Se conserva la fuente 15. |

Las seis correcciones son de recuperación precisa de contenido ya existente. Los campos originales de contenido y matiz permanecen iguales; no representan una ampliación de investigación.

## 3. H04: suficiencia y límites de la capa semántica recuperada

Las 129 formulaciones y los 509 controles tienen `semantic_conservation`. La leyenda distingue desarrollo explícito, mecanismo con detalle en origen, crítica abreviada, caso material, contexto/procedencia, remisión documental, exclusión razonada e incorporación parcial. Las formas pueden coexistir. No se presentan como una escala ni como porcentajes de calidad. `audit_basis` conserva literalmente el frente, categoría, razón y puntero al registro histórico independiente. `current_resolution` separa las 25 precisiones posteriores del diagnóstico de la versión auditada.

El texto no equipara una valoración favorable del conjunto de una K con desarrollo equivalente en todos sus destinos. Los roles específicos y las notas aclaran dónde existe desarrollo directo y dónde hay relación contextual. Las 168 declaraciones artísticas uniformes fueron sustituidas por alcance específico; los estados anteriores siguen en el commit auditado y en el archivo independiente. La declaración de las otras 34 filas contextuales se precisa y las 307 filas restantes reciben alcance explícito.

La forma descriptiva común se deriva de las categorías históricas y de excepciones localizadas, sin modificar las categorías ni las razones del auditor. Para leer una fila prevalecen conjuntamente la nota individual, su ámbito, los roles y la corrección posterior cuando existe. No debe usar `forms` como diagnóstico autosuficiente ni sumarlas como capacidades.

Los ejemplos sensibles de H04 están correctamente delimitados. ARTNC-C007-22 conserva crítica abreviada y mecanismo con detalle en origen: la persiana/sombra no reaparece desarrollada en los capítulos, aunque sí el mecanismo mediante otros casos. Los detalles de seis niveles, CP8/I3/F2, enlaces simbólicos y afinidad 27:1 no se presentan como reproducción íntegra de procedimientos en todos los destinos. Las siete remisiones parciales a contratos siguen siendo remisiones legítimas a originales completos, no siete pérdidas.

No se ha identificado una sobreafirmación nueva que exija rehacer esta capa en los hallazgos y casos focales examinados. Esta conclusión no convierte el control mecánico de 638 filas en una segunda verificación de toda su suficiencia intelectual.

### Cinco precisiones adicionales H04 recuperadas

| Fila | Destino añadido | Pasaje comprobado y alcance |
|---|---|---|
| ARTNC-S009-03 | RE-E03 | Tickets y opiniones no equivalen a frecuencia poblacional. CE-A09 y RE-E01 mantienen sus funciones propias. |
| RE-N-S004-02 | RE-E03 | Cautela específica sobre opiniones, tickets y población, distinguida de la inferencia de estados y de la clase de evidencia. |
| S003-N08 | CE-F09 | Caso de nueve tickets por desconocer dónde quedó un elemento; se conserva como fixture y conclusión situada, sin causalidad universal. |
| RE-N-S019-03 | RE-A04 | Vocabularios de prácticas distintas que pueden relacionarse sin declararlos sinónimos. Los pasos de OOUX y el libro no leído permanecen en origen/traza. |
| RE-N-C005-04 | RE-A04 | Caso etnográfico de Lee y sus límites; no política universal ni demostración de que toda ambigüedad mejore cooperación. |

Son ajustes pertinentes del mismo problema de recuperación; no introducen conocimiento nuevo ni una expansión del alcance estratégico.

### Discrepancia con un localizador histórico del auditor

En ARTNC-S017-11 y RE-N-S017-01, la nota artística sitúa la precisión de 18/14 puntos en RE-M02. El pasaje efectivo se encuentra en RE-E01, ya enlazado por esas filas. RE-M02 distingue unidades y entornos sin enunciar esa cifra. El trabajo recuperado conserva intacta la nota independiente y registra la corrección de localización en `current_resolution`; no añade un destino falso. Se confirmó el pasaje correspondiente en el corpus. No se realizó una nueva comprobación normativa externa ni se modifica el dictamen independiente.

## 4. Comprobaciones y alcance técnico

La reverificación del trabajo recuperado produjo:

- 129 orígenes, 509 controles, 95 unidades y 20 localizadores materiales conservados.
- 638 fuentes con blobs originales coincidentes.
- 1.464 relaciones previas conservadas y 21 añadidas: 1.485 destinos con ruta y ancla declarada comprobadas.
- 7.030 campos originales no autorizados para cambio conservados.
- 638 correspondencias CSV/JSON y categorías/notas/punteros independientes exactos.
- 95 hashes vigentes del manifiesto concordantes con los archivos recuperados.
- 638 filas originales idénticas a `original_record` del archivo independiente, y 638 comprobaciones adicionales de campos CSV, sin diferencias.

El comprobador verifica estructura, igualdad y localización. No demuestra suficiencia intelectual mediante conteos. Las anclas HTML explícitas se comprueban; no resuelve automáticamente cada expresión `data_locator` dentro de documentos JSON. La revisión de enlaces del documento 37 del comprobador anterior comprueba existencia de archivos; un enlace pendiente se registra aparte y no impide que su campo global diga PASS. Por eso el único enlace todavía pendiente al comprobar la copia anterior —`audit/stage06-independent/README.md`— debe quedar materializado y pasar como requisito de entrega final.

El comprobador anterior tampoco contrastaba todos los campos CSV de destino y roles; esta revisión focal los comprobó adicionalmente sin diferencias. Para la versión reproducible final conviene incorporar esas comprobaciones y no emitir como verdaderos incondicionales los campos de resultado si existen errores. La salida nueva conserva cero errores, por lo que este límite del formato no invalida el resultado observado.

## 5. Integración y siguiente comprobación

La recomendación es recuperar sin reescritura los cinco archivos 37, el manifiesto y las evidencias anteriores; crear el índice de los originales en la misma ruta ya utilizada; y realizar una sola comprobación final sobre la copia integrada. Los cambios de H01/H02/H06 citados por las matrices dependen de recuperar también sus capítulos, cuya suficiencia se contrasta en los frentes correspondientes. P08 permanece abierta a aprobación del propietario y el dictamen independiente conserva su carácter favorable condicionado sobre el commit auditado.


## 6. Comprobación final de la copia integrada

Después de recuperar los archivos anteriores sin reescribirlos y crear el índice de los originales, se ejecutó una vez el verificador portátil [verify_traceability.py](verify_traceability.py). Toma la base auditada con `git show`, lee el archivo independiente preservado y utiliza exclusivamente la biblioteca estándar de Python. El [resultado completo](traceability-check.json) identifica la cabeza de trabajo, el hash del script y los hashes de todos sus archivos de entrada.

Resultado: **PASS, cero errores**. Conserva 129 orígenes, 509 controles, 95 unidades, 20 localizadores materiales, 1.464 relaciones previas y 21 relaciones añadidas. Resuelve los 39 localizadores JSON encontrados con coincidencia única; las 25 relaciones locales del documento 37 y del índice independiente existen. El enlace pendiente del índice de auditoría ha quedado resuelto. Las 25 precisiones posteriores, las tres comprobaciones cruzadas del auditor y la igualdad de las categorías y notas se mantienen.

Esta ejecución incorpora los controles CSV adicionales, la equivalencia profunda de los registros originales del auditor, la resolución de `data_locator` y el fallo obligatorio ante enlaces locales pendientes. Todos los resultados booleanos y estados se calculan a partir de las comprobaciones; no hay indicadores favorables fijos. El número de comprobaciones cuenta comparaciones documentales y campos, no juicios intelectuales ni capacidades. Los enlaces web y Lucid requieren su evidencia específica. No se modificaron las matrices ni los capítulos durante esta verificación.

Para reproducir desde la raíz del repositorio:

```bash
python3 research/piece-08/evidence/stage06-verification/verify_traceability.py
```

El comando escribe únicamente su informe JSON y devuelve un código de salida distinto de cero si falla una condición. Requiere disponer del commit auditado en el historial Git.

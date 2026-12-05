# Dictámenes canónicos y reservas para la integración VALIRIS

Estudio de fuentes realizado el 5 de diciembre de 2026 como parte de la autoverificación de integración. No es una nueva auditoría independiente, no reabre los juicios emitidos y no incorpora correcciones intelectuales a los motores. Se han leído directamente los dictámenes completos, sus matrices de límites y los recibos de publicación; las conclusiones siguientes son consecuencias para esta misión.

## 1. Identidad, recuperación y alcance

Repositorio canónico: `yaboula/VALIRIS-CREATIVE-ENGINE`. Los metadatos de los tres commits y dos árboles recursivos completos se guardan en `audit-sources/metadata/`; ninguno de los árboles está truncado.

| Fuente | Revisión | Identidad y relación |
|---|---|---|
| Creative: auditoría independiente | `0b480053e4c03fd69d428c2c364fccea16ea0686` | Su padre es la candidata `051a01726708b41572b0d70864e7a079ac48a73c`. Árbol auditado por aquel dictamen: `a5e1c0ce9e44b4acbc76d29ad03bd22261343594`; árbol del commit que publica la auditoría: `d614803d7a6652c4f5852520eed8bf309c396712`. |
| Realization: dictamen de cierre RC2 | `3585a1666675eb5e8d54a20715b83b2d0479606c` | Dictamen sobre candidata `558b1c7ec45a7c4ed9dc1b2c8a5f61851ed58e38`; árbol del commit de auditoría `1bfa24eaa601b11af44c0fdab82383d6ff3324ef`. |
| Realization: auditoría definitiva con recibo | `a18748b226b825f27d772da2dd4ebf7ccb8829a9` | Padre `3585a166…`; árbol `bac9f9b0bd653635085183900c68943b27cd332e`. Conserva el mismo dictamen y añade recibo de doble publicación. |

La candidata de integración continúa siendo `558b1c7…`. Los commits de auditoría son procedencia documental adicional; no justifican cambiar su base ni fusionar ramas históricas.

Se recuperaron por el conector GitHub 27 archivos originales, 1.047.460 bytes en total. Para cada uno se cotejaron tamaño del árbol, SHA Git del blob retornado y SHA Git calculado sobre `blob <longitud>\0<bytes>`. Se calculó además SHA-256. El registro íntegro está en `audit-sources/retrieval-manifest.json`; los documentos se guardaron en sus rutas originales bajo `audit-sources/`.

Los documentos centrales son:

| Documento | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| Creative `audit/independent-0.1.0-rc.1-2026-12-03/evidence/narrative.md` | 39.660 | `7b7412276e072b4ef9b6cb1a768bdd06c50c382e` | `de829eca93c86efdcf2554cfc77f70e3b52ea67782cb6d7f12113f4c720d865d` |
| Realization `realization-engine/audit/rc2-closure-2026-12-05/DICTAMEN_RC2.md` | 19.572 | `4e6a05420d47720faac008c9ebe8f60d44ad3277` | `10a146d288171421b7ecd1c3781807423c99f4d96980d857b706fe479ed90a85` |
| Realization `VALIRIS_RC2_auditoria_independiente_evidencias.zip` | 433.436 | `3f7b0d7fd1d28402ee80037607536d24b0f508a2` | `a75f231a0b09c9a62d1810247dc3bb346f59c1aaabc7dfcccc6fb421853f09c4` |

El dictamen Realization se pidió también a la revisión explícita `3585a166…`: mismo SHA y contenido base64 exacto que en `a18748…`. El ZIP independiente Realization contiene 144 miembros; CRC correcto y 143 entradas del `SHA256SUMS.txt` comprobadas, sin discrepancias. Esta verificación es de recuperación del expediente, no repetición de sus ensayos. Resultado completo en `metadata/realization-audit-archive-verification.json`.

La recuperación completa quedó resuelta posteriormente por el coordinador mediante transporte público Git: `integration/01/development/canonical-audits/SOURCE-MANIFEST.json` registra 144 archivos y 36.866.807 bytes. Este agente volvió a calcular sus tamaños, SHA-256 y blobs Git, sin discrepancias. El ZIP original Creative tiene 10.674.490 bytes, blob `93869478a4d7405bc938c9170710d85e705dbc8a` y SHA-256 `d9cd8605b82af87b43f3d8cc2a5d316c4a3c6e615313a6d49b165a0f90081305`, coincidente con `PUBLICATION.json`. Sus 135 miembros pasan CRC y se verificaron las 134 entradas del manifiesto interno. El intento anterior por `fetch_file` terminó con `Transport closed`, no produjo bytes y se conserva como antecedente de transporte; ya no representa material pendiente. La comprobación posterior está en `metadata/creative-archive-recovery-verified.json`. Los 27 documentos recuperados inicialmente son una lectura focal adicional del mismo patrimonio, no una sustitución del expediente completo.

Fuentes remotas principales: [Creative, dictamen completo](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/0b480053e4c03fd69d428c2c364fccea16ea0686/audit/independent-0.1.0-rc.1-2026-12-03/evidence/narrative.md); [Creative, hallazgos y límites](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/0b480053e4c03fd69d428c2c364fccea16ea0686/audit/independent-0.1.0-rc.1-2026-12-03/evidence/findings-synthesis.json); [Realization, dictamen explícito](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/3585a1666675eb5e8d54a20715b83b2d0479606c/realization-engine/audit/rc2-closure-2026-12-05/DICTAMEN_RC2.md); [Realization, recibo definitivo](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/a18748b226b825f27d772da2dd4ebf7ccb8829a9/realization-engine/audit/rc2-closure-2026-12-05/RECIBO_PUBLICACION.json).

## 2. Qué permite afirmar Creative

El dictamen es **FAVORABLE CON RESERVAS NO BLOQUEANTES** para suficiencia intelectual, integridad documental y preparación/uso mediante lectura explícita de archivos. Reconoce siete responsabilidades realmente diferenciadas, mecanismos generadores próximos y una distribución íntegra y reproducible. No encontró corrección intelectual indispensable ni motivo para reconstruir, fusionar P03/P04 o P05/P06 o imponer una secuencia. La recomendación del auditor y la aceptación del propietario son hechos distintos; la misión actual del propietario autoriza la integración.

Las reservas Creative no son encargos nuevos de reparación:

| Registro | Reserva preservada | Consecuencia proporcionada en integración |
|---|---|---|
| AUD-R01 | Destinatarios/situación menos próximos en P01; mitigados por contexto, valor y agencia. No se demostró perjuicio causal general. | Mantener acceso a contrato y constitución; seleccionar profundidad cuando la situación cambie el juicio. No reescribir P01 ni exigir audiencia completa para comenzar una exploración. |
| AUD-R02 | Descubribilidad y aprendizaje de acciones menos próximos en P05. El corpus ofrece mitigantes, sin observación de acción inaprendible. | Conservar recursos y distinguir construcción de una interacción de aprendizaje observado. No instaurar tutorial universal o ronda obligatoria. |
| AUD-R03 | Repertorio próximo concentrado en archivo, edición, huellas, cooperación y retorno; efecto conductual no probado. | Los ejercicios pueden usar problemas distintos por pertinencia; no declarar cobertura universal ni imponer cuotas estéticas. |
| AUD-R04 | Repetición entre capas y carga potencial de atención. Los 21 documentos reunidos suman unas 38.544 palabras, sin medición causal de tokens o latencia. | Entrada ligera, selección argumentada y acceso progresivo. Medir bytes/palabras por superficies reales; no recortar fundamentos ni confundir cantidad leída con profundidad. |
| AUD-E01 | Capacidad generadora de CE-F32 menos próxima en P02/P06, conservada en fuente; precisión matemática no cuestionada. | Preservar ruta a situaciones conjuntas y preguntas condicionadas. No convertir oportunidad de enriquecimiento en corrección obligatoria. |
| AUD-L01 | Fallo del anfitrión anterior a inicialización; catálogo/carga/turno nativos no observados. | La integración puede acreditarse por lectura explícita; instalación nativa queda pendiente de integración externa. |
| AUD-L02 | Ensayos históricos corresponden a revisiones diferentes; lectura declarada no es telemetría completa. Un contraste no acredita superioridad. | Identificar revisión, archivos realmente leídos y decisiones observables de ejercicios nuevos. Separar evidencias heredadas de nuevas. |
| AUD-L03 | Procedencia, licencias y soporte remoto acotados; H05/P08 permanece separado. | Conservar atribuciones y condiciones; no introducir licencia general sobre todo el patrimonio ni afirmar Lucid creado o material externo reobservado. |

La procedencia Creative conserva particularidades S023 y S028: la auditoría describe restricción personal/no comercial en una fuente y licencia no resuelta en otra. No declara que se hayan incorporado aquellas skills externas como código operativo o sus imágenes a los paquetes. La integración debe preservar esta descripción histórica, sin extender derechos ni abrir una investigación general de licencias bajo este encargo.

## 3. Qué cierra Realization RC2

El dictamen es **FAVORABLE CON RESERVAS NO BLOQUEANTES**. Levanta cuatro condiciones de aceptación del M3 original y considera IH-02 corregido. Admite uso operativo por archivos del motor en su alcance constituido y demostrado; Claros como muestra local de persistencia/recuperación. No exige nueva arquitectura ni investigación.

| Hallazgo cerrado | Juicio exacto en alcance | Consecuencia para preservar |
|---|---|---|
| MAT-01 | Corregido; favorable con reserva de observación nativa independiente. Se levanta impedimento de pérdida silenciosa. | Conservar lógica RC2, muestras y límites de persistencia. No reintroducir la reserva como condición de aceptación ni prometer conservación remota/física. |
| MAT-02 | Corregido; favorable sobre cabecera estrecha y regresión vecina. | No extrapolar a conformidad WCAG integral; conservar solución y evidencia original. |
| TI-01 | Corregido; favorable sobre contrato de resolución del ejecutable. | Reutilizar `BROWSER_EXECUTABLE > VALIRIS_BROWSER_PATH > Playwright gestionado`; ruta explícita inválida no hace fallback. No afirmar soporte de todo anfitrión. |
| TI-02 | Corregido; favorable sobre cierre y recibo de fallos. | Conservar helper y runners; un fallo de lanzamiento no debe dejar servidor vivo ni transformarse en éxito. |
| IH-02 | Corregido; favorable sobre recuperación semántica RE-O07 y RE-M06. | Preservar destinos complementarios exactos. El índice no debe reducir O07 a persistencia genérica ni M06 a tipografía. |

El dictamen distingue tres niveles de evidencia, que deben sobrevivir en su archivo: A, observación independiente nativa del aspecto (geometría, teclado, procesos, puertos, generador); B, JS/DOM original con almacenamiento modelado y controles RC1; C, observaciones nativas conservadas del constructor, contrastadas con identidades. Su juicio MAT-01 combina B, análisis causal y C. No significa nueva validación independiente de IndexedDB nativo. Una futura reproducción nativa autorizada es enriquecimiento recomendable y no condición reintroducida.

Las ocho ejecuciones de runners con ruta válida que entraron en callback no completaron observación de aplicación por navegación bloqueada o axe no disponible. El auditor lo explicita; no pueden contabilizarse como PULSO aprobado. Las métricas se preservan por tipo (episodios, condiciones, grupos, aserciones), sin sumarlas en puntuación agregada.

## 4. Reservas Realization que siguen vigentes

| Grupo | Alcance que debe conservarse |
|---|---|
| MAT-03 | Relaciones auxiliares limitadas. No autoriza rediseño global. |
| EX-01 | Colisión LINTERNA en ejercicio histórico; corregir ese ejercicio antes de presentarlo como adaptación resuelta. No afectar un caso nuevo ajeno a la colisión. |
| EX-02 | Mejora B situada; ejercicio histórico no revalidado ni modificado por cierre. |
| OBS-01 | Discrepancia de movimiento reducido sin causa aislada; no clasificar como defecto actual. |
| NAT-01 | Codex bloqueado antes de inicialización. No certificación nativa. |
| EXP-01 | Primer bruto E2E B ausente. No inventar esa evidencia ni atribuir su recuperación. |
| IH-01/03/04/05/06 | Oficio constitutivo real, dominio desigual, perfeccionamiento positivo menos demostrado, puente focal de Claros y valor comparativo de cinco oficios no acreditado. |
| TI-03 | Once tecnologías documentadas no equivalen a once acreditaciones aplicadas. |
| TI-04 | Pintado de texto en captura con causa no aislada. |
| TI-05 | Separación distribución/archivo documentada RC2; sin revalidación exhaustiva de perfiles en el cierre. La integración sí debe verificar su nuevo paquete en el alcance que modifique. |

Persisten ausencia de participantes humanos, lectores de pantalla reales, teléfono físico, Safari/Firefox, audio escuchado y vídeo continuo; no atribución incremental a VALIRIS, sin nueva comprobación exhaustiva de fuentes externas. Los resultados automáticos axe heredados tienen comprobaciones incompletas: Claros `color-contrast`; PULSO `color-contrast` y `label-content-name-mismatch`. Cero violaciones automáticas observadas no certifica accesibilidad integral. No extender observación local a nube, otra cuenta, sincronización entre equipos o pérdida física de almacenamiento.

La nota de limitaciones integrada puede agrupar estas reservas para el uso, con enlace a sus identificadores originales. El archivo completo conserva los matices; la orientación inicial no necesita repetir todo este expediente.

## 5. Condiciones concretas para la integración y su autoverificación

1. **Fuentes aprobadas inalteradas.** Conservar los dos juegos de skills, constituciones, recursos, índices, contratos, ejemplos y reservas. Añadir conexiones en zona delimitada. Cuando orientación antigua diga «futuro Realization», explicar su estatuto histórico desde la orientación integrada; no hacer pasar esa frase por estado operativo actual ni modificar silenciosamente el original.
2. **Entrada unitaria y autonomía de carpeta.** El usuario puede leer un punto común y el agente descubrir pertinencia sin supervisor o secuencia adicional. Comprobar enlaces operativos dentro de extracción aislada y resolver colisiones de orientación mediante alcance explícito. La existencia de `.agents` o SKILL no acredita activación del anfitrión.
3. **Contribución verificable.** Registrar en los ejercicios nuevos la intención, los archivos realmente leídos y la decisión material que informaron. Disponibilidad, descubrimiento, lectura, uso y contribución son hechos distintos. Si la realización mantiene una decisión, explicar la razón concreta; no forzar un cambio para acreditar actividad.
4. **Continuidad proporcionada.** Preservar decisiones vigentes y autoridad delegada. Un refinamiento local no es reconsideración conceptual; si una oportunidad material altera identidad o compromiso importante, conservar la propuesta y su estatuto antes de adoptarla fuera del alcance autorizado. No registrar todos los pensamientos.
5. **Evidencia nueva separada de heredada.** Cada ejecución conserva versión, entorno, entrada, artefacto, instrumento, resultado bruto y límite pertinente. Fallo de entorno es fallo de ejecución, no éxito ni defecto probado de la aplicación. La autoverificación integrada no se denomina dictamen independiente.
6. **Pruebas proporcionadas al cambio.** La misión exige observar trabajo conjunto y paquete autónomo, sin repetir M3 completo ni demostrar todas las tecnologías. No usar la integración para levantar reservas de superioridad, maestría extraordinaria o recepción humana.
7. **Doble persistencia y recuperación.** GitHub y Drive deben devolver bytes que coincidan con manifiestos. El manifiesto de distribución debe tener un cierre no circular; recibo externo o commit posterior registra identidad final. Publicación de archivo no se deduce sólo del éxito de upload. Mantener ramas y permisos históricos.

## 6. Recomendación de implementación

Reutilizar orientación, contexto y puentes existentes como sustancia; añadir una entrada general breve y un catálogo con responsabilidades y rutas que permitan seleccionar lectura. La integración necesaria es la conexión operativa entre esos mecanismos, su alcance bajo una raíz independiente y evidencia de utilización conjunta. Los dictámenes no imponen una arquitectura nueva, restricciones de token artificiales, reorganización de oficios ni reparación general de los contenidos.

El resultado puede declararse integrado y operativo internamente mediante lectura explícita una vez que su propia verificación lo sostenga. La instalación externa, la activación automática nativa, la excelencia general y la ventaja causal siguen pendientes en sus ámbitos originales. Esta conclusión no degrada la aprobación de ambos motores: conserva exactamente lo que sus auditores afirmaron y permite utilizarlos ahora.

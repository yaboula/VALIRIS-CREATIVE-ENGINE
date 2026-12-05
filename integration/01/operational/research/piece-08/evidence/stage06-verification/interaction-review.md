# P08 etapa 06 — Revisión focal de H01a, H01b, H01c y H02 recuperados

Fecha: 2026-12-02. Base de auditoría: `2e79471417775433cb6a2e09d4653fe6c0dfa5e7`.

## Resultado y estatuto

Las correcciones de contenido de H01a, H01b, H01c y H02 ya existían en el espacio de trabajo anterior recuperado, aunque no estaban en el `main` examinado al comenzar esta sesión. El archivo anterior `stage06_work/interaction-resolution.json` conserva su explicación, cambios, hashes y verificación declarada. La presente revisión comprobó esos cambios frente a los hallazgos independientes y a los pasajes pertinentes de sus fuentes canónicas. **El contenido recuperado es suficiente para resolver documentalmente estas cuatro precisiones; no hace falta una variante nueva ni repetir la consolidación.** La comprobación de las matrices integradas y la publicación remota corresponden al cierre de integración, no se infieren de esta revisión local.

Esta es una revisión focal del trabajo de corrección recuperado, no una repetición de la auditoría integral ni un nuevo dictamen independiente. No acredita usabilidad, accesibilidad operativa, eficacia cognitiva ni realización de los ejemplos. P08 continúa abierta a aprobación del propietario y el dictamen independiente original permanece intacto.

## Evidencia recuperada y control de identidad

Trabajo anterior: `/workspace/scratch/07750c07de5e/valiris_stage06`. Informe anterior: `/workspace/scratch/07750c07de5e/stage06_work/interaction-resolution.json`, conservado íntegro en [interaction-resolution.json](../stage06-recovery/prior-local-work/interaction-resolution.json). Las rutas del espacio anterior son procedencia histórica; no son dependencias de ejecución.

Los cinco archivos modificados por aquel frente coinciden exactamente con los hashes SHA-256 posteriores registrados en su informe. Sus versiones previas registradas coinciden con el commit auditado. Se volvieron a comprobar los encabezados y anclas originales: sin cambios en los cinco archivos. Los 132 enlaces locales contenidos en esos capítulos resuelven a archivos y, cuando corresponde, anclas existentes; no se encontraron enlaces rotos.

| Capítulo recuperado | SHA-256 verificado |
| --- | --- |
| `consolidated/creative/accion-continuidad.md` | `392f0f51875561790839d8b1a19716fdbce24a11718b6e19f3791d3b90f5b686` |
| `consolidated/creative/representaciones-razonamiento.md` | `80656b16355636caf4dde48f473d163ba029f6b48de39fb4ddeedf44a52519cf` |
| `consolidated/realization/01-material-form-and-identity.md` | `af4ee59e36512b33fa24cf507cc72893805775f499ceebe39492331fdd683d81` |
| `consolidated/realization/03-operations-state-and-continuity.md` | `fab90a63697cb0165f636e395f1c372a11e86500baeab054ff26d2b21cba1ccc` |
| `consolidated/realization/04-representations-and-computation.md` | `db8dac2442ffabee3919ea478d2d7194701823f91fb7c6a400f53567266962f2` |

Los prefijos de la tabla son relativos a `research/piece-08/`. Los expedientes S003, S010, S015, S016 y S017 y el dossier 18 recuperados permanecen idénticos al commit auditado y a los hashes del informe anterior. Esta comprobación de integridad no se presenta como relectura completa nueva de esos seis documentos: la revisión actual leyó los pasajes relevantes para los hallazgos; la declaración histórica de lectura completa pertenece al informe anterior.

Evidencia mecánica de esta sesión: [interaction-check.json](interaction-check.json). La integración en el repositorio se comprueba de nuevo mediante [verify_preservation.py](verify_preservation.py), que contrasta los cinco archivos vigentes con los hashes del registro recuperado. La aceptación semántica que sigue procede de la lectura comparada, no del número de enlaces ni de la coincidencia de hashes.

## H01a — Foco, selección, efecto y compromiso

**Hallazgo original:** la preservación dual era incompleta. CE-F06 conservaba la distinción; los destinos RE se concentraban en geometría, causalidad y continuidad general, sin desarrollar suficientemente las consecuencias divergentes de recorrer muestras, escucharlas y modificar una pista. Filas afectadas: `S016-K01`, `S016-N01`, `S003-K01`.

**Corrección recuperada:** RE-O02 desarrolla expresamente qué recibe la siguiente entrada, qué permanece seleccionado y qué se activa. Relaciona el orden de recorrido, el conjunto seleccionado, el destino operativo y el momento del cambio. El caso conserva una pista seleccionada mientras el teclado recorre muestras; una escucha provisional tiene efecto audible, pero no inserta ni reemplaza material. Insertar constituye otro compromiso y puede efectuarse mediante una acción directa comprensible, sin imponer diálogo adicional. El retorno y la desaparición del referente se resuelven por la actividad, no por el salto automático al vecino.

La cardinalidad se desarrolla como semántica: ninguna selección, una opción, un conjunto o un valor continuo implican facultades diferentes. Exclusión, combinación, comparación, frecuencia y momento del efecto preceden a la selección del componente. Una opción marcada como estado existente se distingue de un valor predeterminado inventado en primer uso. CE-F06 añade una remisión precisa a RE-O02.

**Aceptación semántica:** suficiente. El texto permite reconstruir la diferencia entre efecto de escucha y compromiso de inserción; no confunde visibilidad del anillo con recepción efectiva de la entrada. Preserva el contraejemplo del instrumento inmediato: contacto, sonido o trazo pueden constituir una sola acción valiosa. No convierte las distinciones en una secuencia universal de previsualizaciones y confirmaciones.

**Destino directo:** `consolidated/realization/03-operations-state-and-continuity.md#re-o02`. RE-M02 y RE-O01 mantienen contribuciones relacionadas, pero no deben presentarse individualmente como sustitutos de este desarrollo.

## H01b — Actividades modales complejas

**Hallazgo original:** la crítica al resumen restrictivo de S016 sobrevivía en CE-F07 y en origen; los destinos RE no conservaban explícitamente que una experiencia modal puede sostener edición compleja. Fila afectada: `RE-N-S016-04`.

**Corrección recuperada:** RE-O02 expone el contraste entre el resumen de tarea breve y única y la guía detallada de experiencias complejas a pantalla completa. El caso de editor modal permite recorrer fragmentos, escucharlos, ajustar límites y comparar cambios antes de volver al montaje. Delimita contexto interrumpido, objeto editado, selección, operaciones disponibles, salida y continuidad. Cerrar, cancelar, guardar y deshacer no son equivalentes: si el mecanismo aplica cambios durante la actividad, cerrar no promete revertirlos.

El texto examina cuándo el material necesario queda inaccesible por la modalidad y exige reconsiderar esa disponibilidad o la presentación. La recuperación depende de facultades ya concebidas y no añade borrador persistente por suposición. CE-F07 remite a RE-O02 y éste devuelve el vínculo conceptual.

**Aceptación semántica:** suficiente. Conserva la precisión exacta y sus consecuencias, sin prohibir ni privilegiar universalmente superficies modales o no modales. La complejidad legítima no se confunde con duración, tamaño o nombre del componente.

**Destino directo:** RE-O02; CE-F07 ya conservaba la corrección conceptual. RE-M05 aporta continuidad de identidad, no el contraste modal específico.

## H01c — Geometría, dispositivo y entrada efectiva

**Hallazgo original:** la independencia entre anchura y modalidad, con tableta con teclado, portátil táctil y sesión mixta, permanecía en origen y matriz sin un desarrollo equivalente en destinos. Filas afectadas: `ARTNC-S017-04`, `RE-N-S010-08`, `RE-N-S017-05`.

**Corrección recuperada:** RE-M02 distingue cinco variables: dimensiones, familia de dispositivo, entradas disponibles, entrada usada en un momento y combinación de entradas durante una actividad. Conserva los dos dispositivos concretos y desarrolla la sesión mixta: localizar un corte por contacto, afinarlo con teclado y continuar con puntero. La continuidad exige referente, selección, precisión y consecuencias comunes; tres controles aislados que responden no demuestran esa continuidad.

Un cambio de anchura puede requerir redistribución sin justificar cambiar la selección; un cambio de entrada puede requerir otra indicación sin reconstruir el trabajo. Las consultas CSS aportan señales situadas, sin demostrar todo lo disponible, lo usado ni acceso completo. El caso de operación dependiente de hover deja explícita la necesidad de una solución efectiva en la vía táctil pertinente. CE-F11 conserva la distinción conceptual y los ejemplos; RE-M02 enlaza CE-F11 y RE-T06.

**Aceptación semántica:** suficiente. El conocimiento vuelve a ser recuperable directamente tanto en la concepción de continuidad como en su oficio material. No se convierte responsive en una receta ni se afirma acceso demostrado por una etiqueta de dispositivo.

**Destinos directos:** RE-M02 y CE-F11. Las filas RE compuestas conservan otros contenidos en sus destinos específicos. En particular, el avance previo añadió en RE-O01 la condición de bajo riesgo para respuesta optimista documentada por S017: restaurabilidad técnica no elimina efectos externos ni garantiza bajo riesgo; reconocer una intención no confirma el resultado remoto. Se conserva esa adición pertinente sin presentarla como un hallazgo independiente nuevo.

## H02 — Memoria de trabajo y opciones visibles

**Hallazgo original:** una cautela general contra cuotas no recuperaba por qué extrapolar una estimación de memoria a cuatro opciones visibles cambia la tarea. Filas afectadas: `ARTNC-S015-12`, `RE-N-S015-04`.

**Corrección recuperada:** CE-F19 distingue recordar elementos ausentes, reconocer entre elementos presentes, comparar relaciones y actuar. Una representación puede exteriorizar condiciones o dificultar encontrarlas; presencia y conteo no miden por sí solos el trabajo cognitivo. El caso compara seis horarios en una escala común con una organización por pasos, sin afirmar que seis sea un número mejor ni universal.

RE-C01 conserva el desarrollo de realización: referencias estables, rótulos distinguibles y relaciones perceptibles sostienen la comparación. Ocultar dos de seis alternativas para cumplir una cuota de cuatro puede exigir reconstruir correspondencias; mostrar seis tampoco basta con rótulos solapados, escalas incongruentes o pérdida de selección. La precisión se relaciona con tarea, familiaridad, diferenciación, organización y vías de acceso. Ambos destinos enlazan entre sí.

**Aceptación semántica:** suficiente. El texto recupera la objeción específica y evita reemplazarla por otra ley cognitiva o por una preferencia universal por densidad. El caso numérico es hipotético y tiene límites expresos. No se deduce carga cognitiva medida de una captura ni se afirma que cualquier número concreto de opciones resulte incorrecto.

**Destinos directos:** CE-F19 y RE-C01. CE-A05/A10 y RE-E03/E07 pueden conservarse como relaciones contextuales o límites de juicio; la precisión concreta debe localizarse en los dos destinos directos.

## Eliminación de duplicación en la sesión de recuperación

Antes de descubrir el espacio anterior, se habían preparado adiciones provisionales a seis capítulos del checkout nuevo. Se conservaron completas en `recovery/new-session-h01-h02-superseded.patch` (19.290 bytes) y se retiraron mediante inversión exacta del parche. Se comprobó a continuación que el checkout estaba limpio. No se concatenaron con los cambios anteriores ni se sustituyó el avance recuperado por una nueva variante. Ese parche registra una alternativa descartada de esta sesión; no es contenido canónico ni una corrección pendiente.

## Continuidad

Los cinco capítulos recuperados se integran sin nuevas variantes y el informe anterior permanece como evidencia histórica. Las filas afectadas y sus tipos de relación se comprueban en la verificación de trazabilidad de H03/H04. La revisión local de contenido no confirma por sí sola el estado remoto final de GitHub o Lucid. La publicación y su lectura posterior deben registrarse separadamente. No se ha modificado la auditoría original, construido ningún motor, creado skills ni reabierto P01–P07.

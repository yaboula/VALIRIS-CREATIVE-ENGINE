# Revisión focal de garantías documentales

Fecha: 2026-12-02. Esta revisión lee los verificadores de preservación y trazabilidad y el documento 42 para detectar un riesgo concreto de falsas garantías. No repite la auditoría intelectual, no vuelve a clasificar las matrices y no reejecuta los dos verificadores por rutina.

## Resultado de la lectura de los verificadores

Los resultados favorables se derivan de las condiciones comprobadas. En `verify_preservation.py`, cada condición fallida entra en `errors`; el resultado global depende de esa lista y los errores de lectura o estructura producen salida fallida. En `verify_traceability.py`, cada comparación registra comprobados/aprobados/fallidos, cualquier error de ejecución se registra y PASS exige comprobaciones realizadas, cero fallos y cero errores. No se encontró un indicador favorable fijo que pudiera convertir un error observado en un resultado global favorable.

Los scripts comparan la copia de trabajo con el commit auditado fijo. No equiparan el HEAD local a publicación remota. Preservación limita las modificaciones de los 220 archivos de base a rutas autorizadas e identifica las adiciones por separado. Trazabilidad verifica identidad de filas, correspondencia, conservación de relaciones, localizadores y hashes. Ninguno pretende probar mediante código la suficiencia intelectual de una formulación ni el estado de Lucid.

La identidad inmutable del archivo independiente debe leerse con las dos comprobaciones: trazabilidad contrasta su SHA-256 con la leyenda de las matrices y comprueba `original_record` contra Git; preservación lo contrasta además con los SHA-256 fijos recuperados de los originales. Modificar simultáneamente archivo y leyenda no satisfaría ese segundo control. El documento 42 cita ambos resultados y no atribuye al primero, aislado, toda la garantía de preservación.

Los archivos nuevos aparecen inventariados; una lista de rutas nuevas no constituye por sí sola una prueba de que ninguno implemente un motor o altere una frontera estratégica. Esa afirmación depende del alcance de los cambios revisados. La documentación no usa el PASS como sustituto de esa revisión. Los cinco archivos del registro recuperado de H01/H02 son cinco rutas distintas, y sus comparaciones no consisten en cinco repeticiones del mismo archivo.

No se identificó un error material en los resultados actuales o una contradicción semántica entre el alcance declarado y los controles revisados. Esta conclusión se refiere a esta revisión focal; no certifica el verificador frente a cualquier modificación futura imaginable.

## Equivalencia actual del archivo independiente

Se creó y ejecutó una vez [verify_audit_equivalence.py](verify_audit_equivalence.py), separado de los otros scripts para evitar modificaciones o ejecuciones concurrentes. El [resultado actual](audit-equivalence-check.json) registra seis comprobaciones aprobadas y cero errores.

El método verifica los SHA-256 fijos de los originales HTML y JSON, extrae el único elemento `script` con identificador `archive-data`, interpreta ambos valores JSON y compara tanto sus objetos como sus serializaciones canónicas. También comprueba el commit auditado dentro de ambos. No ejecuta JavaScript, no modifica los originales y no reevalúa las conclusiones de la auditoría. Los hashes de la serialización canónica permiten reproducir la equivalencia sin depender de la distinta presentación o espacios de los dos archivos.

Reproducción desde la raíz del repositorio:

```bash
python3 research/piece-08/evidence/stage06-verification/verify_audit_equivalence.py
```

## Documento 42 y cierre pendiente de H05

La versión leída de `42-stage06-findings-resolution.md` distingue correctamente corrección recuperada, revisión focal nueva y dictamen independiente histórico. La atribución de la lectura completa de las valoraciones a la conversación anterior es explícita. Los seis localizadores, las cinco precisiones adicionales, el ejemplo de persiana/sombra y la discrepancia RE-E01/RE-M02 conservan su alcance. La remisión recíproca CE-F06/RE-O02 está presente en ambos capítulos.

Al integrar el resultado efectivo de H05 deben actualizarse de manera concordante la fila de la tabla inicial, su sección específica y el párrafo final de continuidad. La cabecera sobre publicación en curso deberá reemplazarse sólo cuando exista confirmación remota. El apartado de evidencias debe enlazar la nueva exportación y comprobación de Lucid, la equivalencia de auditoría aquí registrada y la continuidad 43. Si Lucid no ofrece un identificador de revisión recuperable, deben declararse fecha de captura y hashes del contenido exportado como identidad del estado observado, sin inventar una versión remota.

La comprobación final de enlaces de 42 y 43 se realizará después de esa integración. Este documento no presupone que H05 haya quedado resuelto ni que sus mapas se hayan modificado.

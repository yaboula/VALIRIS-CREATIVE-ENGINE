# Distribución · ejecución nueva tras recuperación

Este trabajo reconstruye y prueba una revisión nueva del cierre de distribución después de perderse el volumen temporal anterior. Los resultados de esta carpeta no se presentan como resultados originales recuperados. No se modificaron aplicaciones ni núcleos de las especializaciones.

## Cierre P08 y Realization previo

El constructor selecciona explícitamente los **279 archivos** del baseline protegido bajo `research/piece-08/` y `realization-engine/` anterior a Misión 2: 250 y 29, respectivamente. Comprueba los blobs Git y modos antes de copiarlos. Añade el cierre de los enlaces Markdown y sus directorios de recursos, conserva los `.log` de evidencia y excluye `npm-debug.log*`, `dist`, `releases`, `node_modules` y cachés de ejecución.

El verificador comprueba hashes, el inventario histórico completo y todos los enlaces y anclas de los Markdown distribuidos. Las cinco copias de descubrimiento no sustituyen esa verificación profunda. La validación estructural de `validate.py --no-preservation` se ejecuta por separado. El `START.md` generado indica extraer y abrir el paquete fuera del repositorio original para no heredar su orientación Creative.

La [primera ejecución nueva](run-01/results.json), mediante [test_package.py](test_package.py), construyó y extrajo un paquete de prueba fuera del repositorio. Pasaron 534 archivos con hash, los 279 blobs/modos protegidos, 257 Markdown y 2.119 enlaces, más la validación estructural separada. Se rechazaron tres alteraciones deliberadas: quitar un JSON histórico y su entrada de manifiesto, introducir un enlace Markdown profundo roto aun actualizando su hash, y cambiar contenido de un `.log`. Después se restauraron los archivos de prueba y volvió a pasar la verificación. Este paquete de prueba es anterior a la incorporación del transporte multipart descrito abajo; no constituye el gate final de la entrega.

## Transporte sin pérdida de la traza principal

El ZIP principal de Claros conserva **13.935.194 bytes**, SHA-256 `ca7c3187485fc0f2b89532b25797e1ff05e734bd1a95cc9d5f2f80418b8ac01e` y blob Git `d633a8deba4b1a982e450c274ae29ef074b14588`. Su base64 ocupa 18.580.260 bytes, por encima del límite de transporte de **16 MiB** observado en el conector GitHub. Este límite no es una denegación de permisos.

El [índice de partes](../claros/main-journey-trace.parts.json) declara dos segmentos del original, de 8.388.608 y 5.546.586 bytes. El mayor requiere 11.184.812 bytes en base64. El ZIP fuente no se alteró ni se recomprimió. La división transporta sus bytes; no crea otra traza ni sustituye un original por una nueva ejecución.

Desde la raíz de la misión:

```bash
python3 scripts/materialize_archive.py evidence/claros/main-journey-trace.parts.json
```

[La utilidad](../../scripts/materialize_archive.py) sólo usa archivos locales. Verifica tamaño y SHA-256 por parte, el tamaño total y el SHA-256 concatenado; escribe un archivo temporal y publica el resultado atómicamente sin sobrescribir un destino distinto. Comprueba de nuevo el resultado. Rechaza rutas absolutas, ascensos de directorio y symlinks. Puede utilizarse igualmente con un índice de partes de un futuro ZIP de distribución situado dentro de la misión.

La [prueba localizada](materialization-01/results.json), mediante [test_materialize.py](test_materialize.py), pasó en otra raíz temporal fuera del repositorio: reconstrucción exacta, repetición sin modificar un destino idéntico, protección de otro destino, rechazo de corrupción, rechazo del orden incorrecto y rechazo de escapes. La inspección por streaming verifica también un archivo aún no materializado. El original y todas las fuentes permanecieron iguales después de la prueba.

`manifest.materialized_archives` declara el índice. El constructor conserva índice, partes y script, y excluye únicamente el ZIP materializado para evitar duplicarlo. El verificador comprueba toda la concatenación y, si el ZIP ya existe, verifica también ese archivo. Los enlaces Markdown siguen siendo estrictos: el documento de Claros enlaza al índice presente y explica el comando; no se aceptan destinos inexistentes mediante excepciones virtuales.

El nuevo gate completo de distribución se ejecutará cuando el responsable de integración confirme los casos completos. Estas comprobaciones no acreditan instalación personal, selección automática de skills, ejecución de las aplicaciones ni recepción con personas.

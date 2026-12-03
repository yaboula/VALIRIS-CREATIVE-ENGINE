# VALIRIS Realization Engine · 0.1.0-rc.1

Distribución candidata para auditoría. Este directorio conserva las partes durables del paquete y sus recibos. Este README y los recibos posteriores están fuera del ZIP ya verificado; no modifican sus bytes.

## Identidad del paquete

| Propiedad | Valor |
|---|---|
| Archivo reconstruido | `VALIRIS_Realization_Engine_0.1.0_rc1.zip` |
| Tamaño exacto | **72.955.869 bytes** |
| SHA-256 | `681c361590591d786b89bc17b73041e7206bc5b0dac7cada3452b6fe219e7217` |
| Índice de transporte | [VALIRIS_Realization_Engine_0.1.0_rc1.parts.json](VALIRIS_Realization_Engine_0.1.0_rc1.parts.json) |
| Resultado de verificación | [verification.json](verification.json) |
| Publicación y cotejo de bytes recuperados de Git | [publication.json](publication.json) |
| Manifiesto de contenido del ZIP | [distribution-manifest.json](distribution-manifest.json) |

El índice contiene el orden, tamaño y SHA-256 de las nueve partes. Ocho tienen 8 MiB y la última tiene 5.847.005 bytes. Cada carga base64 queda por debajo del límite de transporte de 16 MiB observado en el conector GitHub. La división conserva exactamente el ZIP; no vuelve a comprimirlo.

| Parte | Bytes |
|---|---:|
| [01](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-01) | 8.388.608 |
| [02](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-02) | 8.388.608 |
| [03](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-03) | 8.388.608 |
| [04](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-04) | 8.388.608 |
| [05](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-05) | 8.388.608 |
| [06](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-06) | 8.388.608 |
| [07](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-07) | 8.388.608 |
| [08](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-08) | 8.388.608 |
| [09](VALIRIS_Realization_Engine_0.1.0_rc1.zip.part-09) | 5.847.005 |

## Reconstruir y verificar

Conservar los nombres de las partes y del índice dentro de `realization-engine/mission-02/releases/`. Desde la raíz del repositorio:

```bash
cd realization-engine/mission-02
python3 scripts/materialize_archive.py releases/VALIRIS_Realization_Engine_0.1.0_rc1.parts.json
```

La utilidad lee por streaming, verifica cada parte y el SHA-256 total, y publica el archivo de forma atómica. Un archivo idéntico ya presente se conserva; un archivo diferente se rechaza. No usa red ni instala dependencias. El resultado debe indicar 72.955.869 bytes y el SHA-256 de la tabla anterior.

Para verificar de nuevo el tamaño y el hash del ZIP con Python:

```bash
python3 -c "from scripts.materialize_archive import digest; assert digest('releases/VALIRIS_Realization_Engine_0.1.0_rc1.zip') == (72955869, '681c361590591d786b89bc17b73041e7206bc5b0dac7cada3452b6fe219e7217'); print('Tamaño y SHA-256 correctos')"
```

El ZIP completo queda disponible localmente para abrirlo o descargarlo y está excluido de Git mediante `/releases/*.zip`. Git conserva las partes, el índice, el materializador y los recibos. Las partes no están ignoradas.

## Extraer fuera del repositorio

Extraer en una carpeta nueva **fuera del repositorio VALIRIS original** y abrir esa carpeta como raíz de trabajo. Esto evita heredar la orientación Creative del repositorio padre. Si el anfitrión lee instrucciones en carpetas antecesoras, escoger también una ubicación sin instrucciones ajenas en esos antecesores.

Desde la carpeta de la misión, sustituir el destino de ejemplo por una ubicación externa:

```bash
python3 -m zipfile -e releases/VALIRIS_Realization_Engine_0.1.0_rc1.zip /ruta/fuera-de-VALIRIS/valiris-realization
```

Leer `START.md` en la raíz extraída y conservar todas las carpetas. Desde esa raíz, ejecutar por separado:

```bash
python3 realization-engine/mission-02/scripts/verify_distribution.py .
python3 realization-engine/mission-02/scripts/validate.py --no-preservation
```

La extracción comprobada pasó **827 archivos indexados con hash**, **279 archivos históricos obligatorios** —250 de P08 y 29 de Realization previo—, **cinco entradas de especialización** y **3.348 enlaces Markdown**. Se verificaron los CRC de todos los miembros del ZIP. La traza principal de Claros se materializó desde sus partes dentro de la extracción y conservó su tamaño y SHA-256 originales; la integridad volvió a pasar después.

La verificación de paquete y la validación estructural son comprobaciones distintas. Las cinco entradas y sus recursos están presentes; el descubrimiento y la selección automáticos de un anfitrión no quedan acreditados por estos resultados. `START.md` explica también cómo materializar la traza principal de Claros cuando se quiera abrirla.

El ZIP conserva los recibos de publicación disponibles al construirlo, hasta `publication-05.json`, además del recibo de transporte. Los recibos posteriores pueden continuar en Git sin reescribir esta distribución congelada.

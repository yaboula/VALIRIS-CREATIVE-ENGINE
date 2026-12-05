# Constructor del expediente reducido de cierre

[build_closure.py](build_closure.py) prepara un **dossier de lectura y comprobación focal**, distinto del [perfil operativo y del expediente completo](README.md). La reproducción se realiza desde un checkout del commit fuente congelado. El dossier conserva fuentes y pruebas pertinentes para inspección, pero no se presenta como una raíz autónoma de ejecución ni como la colección intelectual completa.

## Selección y procedencia

[closure-selection.json](closure-selection.json) fija las corridas canónicas: 18 escenarios de persistencia, 32 grupos de regresión, cinco contracasos de recuperación, 53 aserciones de cabecera, 23 escenarios de instrumentos y diez comprobaciones del fallo de lanzamiento. También incluye las 166 comprobaciones documentales de IH-02, su lectura semántica y las fuentes originales pertinentes. Estas últimas no se denominan pruebas de ejecución del producto.

El constructor rechaza cifras, resultados o hashes que no correspondan a esa selección. Comprueba los instrumentos ejecutados y las fuentes observadas contra los bytes del commit solicitado. Los resultados históricos de RC1 se guardan por separado y no se atribuyen a RC2. Los informes, el registro, la verificación, la preservación y el recorrido de cierre de la raíz RC2 son miembros obligatorios.

Las copias de Markdown original mantienen sus bytes y adquieren el sufijo `.md.txt`; el manifiesto declara su ruta original. Así se puede leer un documento íntegro sin convertir sus enlaces a recursos omitidos en una navegación local falsa. El dossier tiene tres entradas Markdown generadas con enlaces a miembros realmente incluidos. No se modifican las formulaciones de conocimiento ni los documentos de auditoría.

M3 se reconstruye temporalmente desde las partes conservadas en el commit fuente. Se verifican el SHA-256 del ZIP original, cada parte y los 443 miembros del registro de integridad. Después se extraen sólo los originales declarados en la selección, incluidos informes principales, registro, scripts de los episodios, resultados y cuatro capturas. El ZIP y sus partes no se transportan en el reducido. El manifiesto declara esa omisión y la identidad completa del archivo de origen. LINTERNA y la variante independiente de Claros permanecen fuera de las aplicaciones candidatas.

## Plan previo sin construir paquete

Desde la raíz del repositorio:

```bash
python3 realization-engine/mission-02/resolution-rc2/distribution/build_closure.py --plan
```

Sin `--source-commit`, el plan está marcado explícitamente como working tree sin congelar. Enumera archivos pendientes y cualquier discrepancia con los resultados canónicos; no produce dossier ni ZIP. Para cotejar también el archivo M3 y su selección, sin construir el paquete:

```bash
python3 realization-engine/mission-02/resolution-rc2/distribution/build_closure.py --plan --check-audit
```

## Construcción después de congelar C1

El commit debe contener fuentes finales, informes, selección y este constructor. Se verifica que descienda exactamente de la base RC1 y que los bytes del constructor ejecutado pertenezcan a C1. El contenido se lee de objetos Git de ese commit, no de modificaciones posteriores del working tree.

```bash
python3 realization-engine/mission-02/resolution-rc2/distribution/build_closure.py \
  --source-commit COMMIT_C1_COMPLETO \
  --out /ruta/nueva/valiris-rc2-cierre \
  --zip /ruta/nueva/valiris-rc2-cierre.zip \
  --receipt /ruta/nueva/valiris-rc2-cierre-receipt.json
```

Todos los destinos deben ser nuevos y externos al repositorio. El ZIP y el recibo deben quedar fuera de la carpeta del dossier. No se sustituyen archivos existentes. Un fallo deja cualquier salida nueva parcial para inspección y no declara construcción lograda.

El constructor usa fechas del commit y un orden estable de miembros en el ZIP. El recibo externo registra el instante efectivo de construcción, la identidad de C1, hashes, tamaños y resultado de verificación. El recibo queda fuera del ZIP para evitar identidades circulares. No se afirma que la compresión sea idéntica entre versiones distintas de las bibliotecas de Python.

## Verificación y repetición focal

[verify_closure.py](verify_closure.py) es autónomo y se copia a la raíz del dossier. Comprueba inventario, SHA-256, blobs Git, modos ejecutables, CRC y correspondencia del ZIP, además de todos los enlaces Markdown activos. Un checkout opcional permite comparar las fuentes seleccionadas con el árbol real de C1:

```bash
python3 /ruta/valiris-rc2-cierre/verify_closure.py \
  --root /ruta/valiris-rc2-cierre \
  --zip /ruta/valiris-rc2-cierre.zip \
  --checkout /ruta/checkout-c1
```

El verificador también puede restaurar los nombres originales del subconjunto M3 en una carpeta nueva mediante `--materialize-audit`. Esa salida es una fixture exacta para el replay TI-02, no una copia completa ni navegable de M3. La navegación del dossier da los comandos desde un checkout nuevo, las dependencias fijadas y las limitaciones específicas de los controles históricos de instrumentos.

La reproducción no presupone que RC2 esté publicada. Las instrucciones generadas parten de un clon completo que contiene RC1, verifican el bundle Git entregado, importan su referencia de resolución y abren C1 mediante su hash exacto. Si el bundle incluye también el commit posterior de recibos, ese hecho no cambia el commit que se debe comprobar como fuente. No se intenta clonar un bundle incremental sin sus objetos de base.

Las pruebas acotadas del constructor se ejecutan con [test_closure_builder.py](test_closure_builder.py). Utilizan sólo fixtures sintéticas temporales y no construyen la entrega final. La integridad del paquete y la comprobación de correspondencia de fuentes no equivalen a repetir la auditoría ni a acreditar eficacia comparativa, activación nativa o recepción humana.

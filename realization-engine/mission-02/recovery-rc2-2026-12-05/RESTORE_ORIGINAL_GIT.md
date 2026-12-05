# Restaurar las identidades Git originales

El [commit de publicación de fuente](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/commit/0ce24e52b3db0aeadeb46c0ad795f4a844b023dd) contiene exactamente el árbol fuente original `49ade3105e04833af7fa31660dd05f4e19faa45c`. Su identidad de commit corresponde a esta publicación nueva. Los objetos históricos permiten recuperar también los commits originales `1e4ca6a85953f81e9f392e3cadf8a293d7acfed7` y `14495ea87bbc5a4b3f72fafc2b7c4f974b6ebeef`, sin regenerar sus contenidos. [Recibo de publicación de fuente](integrity/exact-source-publication.json).

## Desde un clon completo de GitHub

Esta ruta exige el clon completo de la rama `realization/rc2-audit-resolution`, incluyendo todos los blobs de la fuente y las 56 incorporaciones de la entrega histórica. La [lectura independiente de la entrega publicada](integrity/independent-github-delivery-readback.json) comprobó sus 1.557 entradas en `b1701dcc9f62a1cca6eddfc4c40550711d9d9a91`, con el árbol original exacto. El pequeño pack aporta los 271 objetos originales de commit y árboles que completan esas identidades; no contiene los blobs de aplicaciones, evidencias o distribuciones. Un clon de solo la revisión de fuente, superficial o filtrado no satisface este requisito.

La ruta de transporte que utiliza la herramienta es `realization-engine/mission-02/recovery-rc2-transport/original-git/`. La [copia exacta de metadata.json](integrity/original-git/metadata.json) identifica:

| Archivo | Bytes | SHA-256 |
|---|---:|---|
| `original-commits-and-trees.pack` | 63.428 | `1641623da0cb18aeb77050bfdd5db3ae6d8e3b3124c8c725f2e66b3f1cd08ea6` |

Desde la raíz del clon final, ejecutar:

```bash
python3 realization-engine/mission-02/recovery-rc2-2026-12-05/tools/restore_original_git.py \
  --repository . \
  --pack realization-engine/mission-02/recovery-rc2-transport/original-git/original-commits-and-trees.pack \
  --metadata realization-engine/mission-02/recovery-rc2-transport/original-git/metadata.json \
  > /tmp/valiris-original-git-restoration.json
```

La herramienta comprueba el manifiesto, el tamaño, SHA-256 y cabecera del pack antes de incorporarlo mediante `git index-pack --stdin`. Comprueba después el tipo de ambos commits, sus árboles y padres, y ejecuta `git fsck --full --no-reflogs` tomando ambos commits como raíces. Solo incorpora objetos en el almacén Git; no actualiza referencias, no hace checkout, no escribe archivos de trabajo ni inicia operaciones de red. Deshabilita la descarga diferida y los protocolos de transporte en sus subprocesos. El JSON de salida y el código de salida distinguen `PASS` de cualquier error.

Los objetos recuperados permanecen sin una referencia nueva creada por la herramienta. Esta operación permite inspeccionar las identidades originales y verificar su integridad; el mantenimiento posterior de referencias, checkout o archivos exportados corresponde a una acción separada del propietario.

**Estado comprobado: PASS.** La [ejecución completa de la herramienta](integrity/original-git-restoration-tool-receipt.json) incorporó el pack descargado de GitHub y recuperó exactamente ambos commits, árboles y padres; `git fsck` terminó con código 0. La [observación independiente del transporte y restauración](integrity/independent-github-transport-readback.json) comprobó que los objetos originales no estaban presentes antes, que todos los bytes procedían del clon GitHub y que las referencias, HEAD y el árbol de trabajo quedaron intactos. Se ejecutó la misma herramienta incluida aquí, SHA-256 `44a34f7792a11be5051fde0940e0f7bb3225745538c7aeae2449ba7d9b6a0df7`. No se reutilizaron objetos de Drive ni del entorno histórico.

El recibo conserva la salida de `fsck`, incluido el diagnóstico de un commit de transporte que queda fuera de las dos raíces históricas seleccionadas. Ese diagnóstico no produjo error de integridad; el código de salida fue 0.

### Bundle histórico conservado en GitHub

La [lectura independiente del bundle](integrity/independent-github-bundle-readback.json) también recuperó el entregable histórico de 103.678.945 bytes desde 13 nuevas partes de transporte, con SHA-256 `82d2cef4b4f358c24fd0f27b4a00b5464b5d6987f9d8479137e9fa3237806c83`. `git bundle verify` terminó con código 0 y confirmó el commit fuente y el requisito RC1. El [README de transporte](../recovery-rc2-transport/README.md) contiene el comando de reensamblado con comprobación de cada parte y del archivo completo. Este bundle contiene la fuente; el posterior commit de entrega se recupera mediante el pack descrito arriba o el delta de Drive descrito abajo.

## Desde los respaldos independientes de Drive

La [restauración independiente](integrity/independent-drive-restoration.json) ya ejecutó esta secuencia con descargas de Drive, sin copiar objetos del entorno histórico. Recuperó ambos commits exactos, sus árboles y padres, 1.501/1.557 entradas, y terminó con `git fsck` satisfactorio. Esta guía describe recuperación de bytes existentes; no vuelve a crear la aplicación ni sus evidencias.

### Descargar y verificar

En una carpeta nueva, descargar desde los enlaces observados de [ARTIFACTS.json](ARTIFACTS.json):

1. `rc1-base.parts.json` y las dos partes de `RC1_base_original.bundle`.
2. `VALIRIS_Realization_Engine_0.1.0-rc.2.bundle`, el bundle histórico de fuente.
3. `delivery-delta.parts.json` y las cuatro partes de `RC2_delivery_original_delta.bundle`.

Las copias de los dos manifiestos de partes se incluyen en `integrity/backup-manifests/`. Conservar los nombres exactos y los manifiestos junto a sus partes. `tools/reassemble_backup.py` verifica el tamaño y SHA-256 de cada parte, concatena en el orden declarado y verifica el archivo completo. Rechaza reemplazar un archivo existente diferente.

```bash
python3 /ruta/al/expediente/tools/reassemble_backup.py /ruta/descargas/rc1-base.parts.json
python3 /ruta/al/expediente/tools/reassemble_backup.py /ruta/descargas/delivery-delta.parts.json
```

| Archivo completo | Bytes | SHA-256 esperado |
|---|---:|---|
| Base RC1, nuevo respaldo de objetos exactos | 124.311.667 | `683f97b473e37c1d6e2d4186a60da7a297b8065ecb8a627b0205489df35e54a1` |
| Bundle histórico fuente RC2 | 103.678.945 | `82d2cef4b4f358c24fd0f27b4a00b5464b5d6987f9d8479137e9fa3237806c83` |
| Delta de entrega, nuevo respaldo de objetos exactos | 211.033.198 | `06370ad5d8a72a9dcc4a3c49338e2d5bebc7a77c0f63ddc264c6f8e6120f9816` |

El respaldo base es completo. El bundle RC2 histórico requiere RC1 y contiene el commit fuente; el delta de entrega requiere ese commit fuente. Los dos respaldos nuevos son transportes sin pérdida de objetos originales, no entregables históricos renombrados.

### Restaurar en un repositorio nuevo

Sustituir `/ruta/descargas` por la carpeta verificada y crear un repositorio nuevo. Los nombres de ramas siguientes pertenecen solo a ese repositorio local:

```bash
mkdir valiris-original-restored
cd valiris-original-restored
git init

git bundle verify /ruta/descargas/RC1_base_original.bundle
git fetch --no-tags /ruta/descargas/RC1_base_original.bundle \
  refs/heads/realization/mission-02:refs/heads/rc1-original
git checkout --detach 0d09e2304643aa68a915efd847db874b6105bddd

git bundle verify /ruta/descargas/VALIRIS_Realization_Engine_0.1.0-rc.2.bundle
git fetch --no-tags /ruta/descargas/VALIRIS_Realization_Engine_0.1.0-rc.2.bundle \
  refs/heads/realization/rc2-audit-resolution:refs/heads/rc2-source-original
git checkout --detach 1e4ca6a85953f81e9f392e3cadf8a293d7acfed7
git rev-parse HEAD 'HEAD^{tree}' 'HEAD^'

git bundle verify /ruta/descargas/RC2_delivery_original_delta.bundle
git fetch --no-tags /ruta/descargas/RC2_delivery_original_delta.bundle \
  HEAD:refs/heads/rc2-delivery-original
git checkout --detach 14495ea87bbc5a4b3f72fafc2b7c4f974b6ebeef
git rev-parse HEAD 'HEAD^{tree}' 'HEAD^'
git diff --exit-code
git status --porcelain
git fsck --full --no-reflogs
```

Árbol fuente esperado: `49ade3105e04833af7fa31660dd05f4e19faa45c`; padre fuente esperado: RC1. Árbol de entrega esperado: `1ae4a9f0245408ff53a9f41eeb5f6f1740f613c9`; padre de entrega esperado: `1e4ca6a85953f81e9f392e3cadf8a293d7acfed7`.

Esta ruta de recuperación conserva también las identidades de commit. Una publicación nueva que contiene el mismo árbol puede tener otro SHA de commit; no sustituir una identidad por otra.

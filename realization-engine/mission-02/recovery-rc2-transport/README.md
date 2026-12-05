# VALIRIS RC2 — originales y transportes verificables

**Documentación nueva de recuperación, 5 de diciembre de 2026.** Este directorio conserva paquetes originales y transportes nuevos sin pérdida. Dividir o concatenar sus bytes no recompila las fuentes, no vuelve a comprimir los ZIP y no convierte una evidencia nueva en histórica.

## Qué contiene

| Directorio | Archivos de datos | Procedencia y alcance |
|---|---:|---|
| `original-inputs/` | 2 | `agente-perdido.zip` y `VALIRIS_RC2_recuperacion_exacta.zip`: los dos paquetes de entrada recuperados, con sus bytes originales. |
| `original-packages/` | 1 | ZIP original de recibos `VALIRIS_Realization_Engine_0.1.0-rc.2_receipts.zip`, sin modificación. |
| `source-bundle/` | 14 | Trece fragmentos **nuevos de transporte** del bundle original y su manifiesto normalizado. La concatenación recupera exactamente el bundle de 103.678.945 bytes; no es un bundle reconstruido ni una nueva identidad Git. |
| `new-evidence/` | 6 | Cuatro fragmentos de **evidencia nueva** —uno de Claros y tres de TI/IH— y sus dos manifiestos normalizados. Reproducen los dos ZIP completos de esta misión, sin recomprimirlos. |
| `original-git/` | 4 | Nuevo pack de 271 objetos originales de commit y árboles, su metadata nueva y dos archivos `.commit` que conservan el contenido exacto de los commits históricos. El pack depende de los blobs ya presentes en un clon completo. |
| **Total** | **27** | Datos cubiertos por `SHA256SUMS.txt`. |

Las distribuciones operativa, de desarrollo y de cierre y los recibos de entrega históricos están en [`../releases/rc2/`](../releases/rc2/), con sus manifiestos y partes originales. El expediente M3 completo también se conserva en `../resolution-rc2/audit-original/`. Esta carpeta de transporte complementa esos originales; no sustituye sus inventarios.

Las identidades históricas son:

- Base RC1: `0d09e2304643aa68a915efd847db874b6105bddd`.
- Fuente RC2: commit `1e4ca6a85953f81e9f392e3cadf8a293d7acfed7`, árbol `49ade3105e04833af7fa31660dd05f4e19faa45c`.
- Entrega RC2: commit `14495ea87bbc5a4b3f72fafc2b7c4f974b6ebeef`, árbol `1ae4a9f0245408ff53a9f41eeb5f6f1740f613c9`.

El bundle original contiene la fuente RC2 y requiere RC1; **no incluye el commit posterior de entrega**. El pack de `original-git/` permite recuperar ambas identidades cuando el clon ya contiene los blobs de fuente y entrega. Una revisión nueva de publicación conserva su propio SHA, aunque publique exactamente un árbol histórico.

## Verificar los 27 archivos y reensamblar

Ejecutar desde este directorio, dentro del clon completo:

```bash
sha256sum -c SHA256SUMS.txt

python3 ../recovery-rc2-2026-12-05/tools/reassemble_backup.py \
  source-bundle/source-bundle.parts.json

python3 ../recovery-rc2-2026-12-05/tools/reassemble_backup.py \
  new-evidence/VALIRIS_RC2_new_evidence_claros_complete.zip.parts.json

python3 ../recovery-rc2-2026-12-05/tools/reassemble_backup.py \
  new-evidence/VALIRIS_RC2_new_TI_IH_all_evidence.zip.parts.json
```

Los manifiestos normalizados usan `original_name`, `size`, `sha256` y una lista ordenada de partes con `name`, `size` y `sha256`. La herramienta verifica cada fragmento, concatena en el orden declarado y comprueba el tamaño y SHA-256 del resultado. Rechaza reemplazar un archivo existente diferente. Los archivos completos se materializan junto a sus manifiestos.

| Archivo completo | Bytes | SHA-256 |
|---|---:|---|
| Bundle original RC2 | 103.678.945 | `82d2cef4b4f358c24fd0f27b4a00b5464b5d6987f9d8479137e9fa3237806c83` |
| Evidencia nueva completa Claros | 6.401.724 | `0a2c2d4661f676f28c6e63c14e24c3863d3853fa1496bea0e57b4af212f1c052` |
| Evidencia nueva completa TI/IH | 21.207.934 | `2e0249a665ace2231644e68e8a04024cc7d60ddb92a69994883be45704bf0d91` |

## Recuperar los commits históricos sin cambiar referencias

La herramienta de restauración del expediente se ha comprobado con resultado **PASS**. Requiere un clon completo, con todos los blobs de las fuentes y las 56 adiciones históricas de entrega; no basta un clon de la revisión fuente ni uno superficial o filtrado. Desde este directorio:

```bash
python3 ../recovery-rc2-2026-12-05/tools/restore_original_git.py \
  --repository ../../.. \
  --pack original-git/original-commits-and-trees.pack \
  --metadata original-git/metadata.json \
  > /tmp/valiris-original-git-restoration.json
```

La herramienta comprueba el pack, incorpora objetos mediante `git index-pack --stdin`, verifica commits, árboles y padres, y ejecuta `git fsck`. No actualiza referencias, no hace checkout, no modifica archivos de trabajo ni usa red. Los dos `.commit` son copias de contenido exacto para inspección; escribir esos archivos no crea por sí solo las referencias históricas. La [guía de restauración](../recovery-rc2-2026-12-05/RESTORE_ORIGINAL_GIT.md) contiene el procedimiento y sus recibos.

## Alcance del manifiesto de hashes

`SHA256SUMS.txt` cubre exactamente los **27 archivos de datos existentes al preparar este transporte**, incluidos los tres manifiestos de partes y la metadata Git. Excluye deliberadamente **este README y el propio `SHA256SUMS.txt`**, para evitar hashes autorreferentes. También excluye los ZIP y el bundle completos que el usuario materialice después; sus hashes completos están en los manifiestos correspondientes. La revisión Git y los recibos externos de publicación identifican esta documentación nueva y el manifiesto sin exigir que se contengan a sí mismos.

Los hashes comprueban identidad de bytes. Por sí solos no acreditan publicación remota, comportamiento de las aplicaciones ni aprobación independiente. Los recibos de recuperación y publicación se conservan en el [expediente reducido](../recovery-rc2-2026-12-05/README.md).

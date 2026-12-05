# Realization Engine 0.1.0-rc.2 · entrega local verificada

La candidata está construida, corregida y comprobada. **La publicación sigue pendiente de confirmación expresa del propietario**, después del rechazo de la revisión automática descrito en el [registro de publicación](../../resolution-rc2/publication-status.json). No se creó la rama RC2 remota ni se modificó main. Los [refs remotos cotejados después del bloqueo](receipts/remote-ref-verification.json) siguen iguales.

## Identidades y capas

La fuente congelada es **C1 `1e4ca6a85953f81e9f392e3cadf8a293d7acfed7`**, árbol `49ade3105e04833af7fa31660dd05f4e19faa45c`. Su único padre es la candidata auditada RC1 `0d09e2304643aa68a915efd847db874b6105bddd`.

Este directorio es la capa posterior de entrega. Añade recibos, índices y partes de los ZIP sin modificar las fuentes de C1. El hash del commit de entrega C2 se comunica desde fuera de él; ningún archivo incluye su propia identidad como una supuesta prueba circular. Los ZIP se construyeron desde C1 y excluyen `releases/` por política original del constructor.

El [recibo general](delivery.json) relaciona fuentes, paquetes y verificaciones. El [informe al propietario](../../resolution-rc2/REPORT.md), el [registro de cinco resoluciones](../../resolution-rc2/resolutions.json), la [evidencia final](../../resolution-rc2/verification.json) y la [preservación por archivo](../../resolution-rc2/preservation.json) pertenecen a C1.

## Paquetes y elección

| Objeto | Uso | Bytes del ZIP | Miembros | Índice verificable |
|---|---|---:|---:|---|
| Operativo | Usar la colección y las aplicaciones con sus recursos intelectuales locales | 46.128.147 | 597 | [operational.parts.json](operational.parts.json) |
| Desarrollo completo | Conservar construcción, evidencia histórica y nueva, y el original M3 íntegro | 187.100.007 | 1.358 | [development.parts.json](development.parts.json) |
| Cierre reducido | Examinar los cinco hallazgos y reproducir desde C1 | 3.688.260 | 306 | [closure.parts.json](closure.parts.json) |

Los SHA-256 completos aparecen en [downloads-SHA256SUMS.txt](downloads-SHA256SUMS.txt). La partición en bloques de hasta 8 MiB conserva los ZIP ya comprobados; no los vuelve a comprimir. El [cotejo de transporte](transport-verification.json) verifica cada parte, el orden y el hash de la concatenación completa.

El operativo reduce 140.971.860 bytes, **75,345727 %**, respecto del desarrollo completo. Ambos conservan las cinco especializaciones, doce referencias próximas, seis capítulos aplicados, 42 unidades históricas y 279 originales protegidos, con sus enlaces locales. Las trazas históricas realmente enlazadas siguen presentes y mantienen su estatuto anterior.

El reducido contiene 23 originales M3 seleccionados, cuatro de ellos capturas, y las fuentes, resultados e instrumentos pertinentes. Antes de seleccionar se comprobaron el ZIP original y los 443 miembros del registro. Es un dossier de lectura con reproducción desde C1; no es una instalación alternativa de la colección. Sus Markdown originales se conservan como `.md.txt` con ruta de origen declarada, y su navegación generada enlaza sólo miembros incluidos.

## Verificación realizada

Los tres ZIP se extrajeron en carpetas nuevas. Las comprobaciones cotejaron inventarios, bytes, SHA-256, CRC, modos y correspondencia con C1. El operativo pasó sus 3.252 enlaces/anclas y el desarrollo sus 3.488; ambos pasaron catálogo, estructura y cobertura intelectual. El reducido pasó 2.445 controles de integridad, con 314 enlaces activos válidos. Son unidades de integridad de paquete; no se suman a los escenarios funcionales como una tasa de calidad.

Recibos originales:

- [Resumen de los dos perfiles](receipts/profiles-delivery-summary.json) y [verificación detallada](receipts/profiles-verification.json).
- [Construcción de perfiles](receipts/profile-build-execution.json) y [extracción](receipts/extraction-execution.json).
- [Construcción del reducido](receipts/closure-build.json), [extracción](receipts/closure-extraction.json) y [verificación posterior](receipts/closure-verification.json).
- [Construcción del bundle fuente](receipts/source-bundle-build.json) e [importación en un repositorio que sólo contenía RC1](receipts/source-bundle-verification.json).

El expediente completo conserva el ZIP M3 exacto por sus diez partes: 76.388.204 bytes, SHA-256 `cd1a7561f9cb10d63f282d1106c57ec3590ce2af231b03c54ebe937dda5e443d`. LINTERNA y la variante independiente de Claros permanecen dentro del expediente histórico; no se incorporan a `cases/`.

## Reconstrucción desde las partes

Desde `realization-engine/mission-02/`, escoger el perfil necesario:

```bash
python3 scripts/materialize_archive.py releases/rc2/operational.parts.json
python3 scripts/materialize_archive.py releases/rc2/development.parts.json
python3 scripts/materialize_archive.py releases/rc2/closure.parts.json
```

Cada comando verifica bytes y publica el ZIP localmente de forma atómica; rechaza sobrescribir un archivo distinto. Extraer cada paquete a una carpeta nueva. Para operativo y desarrollo, abrir una ubicación independiente del repositorio Creative y seguir `START.md`. Para el reducido, leer `README.md` y `REPRODUCIR.md` y ejecutar su verificador autónomo.

## Bundle fuente y publicación pendiente

El archivo `VALIRIS_Realization_Engine_0.1.0-rc.2.bundle`, entregado junto a los paquetes, conserva **C1**, no este commit posterior de recibos. Ocupa 103.678.945 bytes y tiene SHA-256 `82d2cef4b4f358c24fd0f27b4a00b5464b5d6987f9d8479137e9fa3237806c83`. Es incremental: necesita los objetos de RC1 de un clon completo. La importación se verificó en un repositorio nuevo que recibió únicamente RC1 antes de recibir el bundle; el commit, árbol, padre y todos los objetos pasaron el cotejo.

Desde ese clon completo:

```bash
git bundle verify /ruta/VALIRIS_Realization_Engine_0.1.0-rc.2.bundle
git fetch /ruta/VALIRIS_Realization_Engine_0.1.0-rc.2.bundle \
  refs/heads/realization/rc2-audit-resolution:refs/remotes/rc2/closure
git checkout --detach 1e4ca6a85953f81e9f392e3cadf8a293d7acfed7
```

No se intenta clonar ese bundle sin su base. Después de una publicación autorizada, el commit fuente podrá recuperarse también de la rama del repositorio.

La confirmación pendiente debe autorizar expresamente publicar esta entrega, incluidas sus fuentes, evidencias RC2 y el expediente M3 original, en el repositorio público `yaboula/VALIRIS-CREATIVE-ENGINE`, mediante la nueva rama `realization/rc2-audit-resolution`, manteniendo main y las ramas históricas intactas. Hasta entonces no se reintentan cargas por otro canal. La activación nativa, eficacia comparativa y reservas audiovisuales conservan su estatuto pendiente.

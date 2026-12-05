# Distribuciones exactas · Integration 01

Los ZIP operativos, de desarrollo y de cierre se conservan completos en Drive y, con los mismos bytes, divididos en partes de 4 MiB en GitHub. [MANIFEST.json](MANIFEST.json) identifica versión, commit fuente, tamaños, hashes y destinos; [SHA256SUMS.txt](SHA256SUMS.txt) permite cotejar los archivos completos.

## Descargar directamente

- [Operativo — 05 Distribuciones operativas](https://drive.google.com/file/d/10n32BUxc0vPH2FuK0UVEPq8J0G5InXz3/view?usp=drivesdk).
- [Operativo — respaldo 06 Integración](https://drive.google.com/file/d/1TKoDhpcpyeoml_mUoiPtLotWx6NrP8OX/view?usp=drivesdk).
- [Expediente de desarrollo](https://drive.google.com/file/d/1DrupAqubgxCDQsyiGZEsPAp20wJbm4S5/view?usp=drivesdk).
- [Informe y recibos de cierre](https://drive.google.com/file/d/111ue9jvZpL_BMDhqn2BgSFQl5e2CkMi7/view?usp=drivesdk).
- [Recibo externo del último commit](https://drive.google.com/file/d/1zaJo4iP8W_ixOx6CyQlCBOpMJuSrIa52/view?usp=drivesdk).

## Recuperar desde GitHub

Clona la rama `valiris/integration-01`. Desde la raíz del repositorio:

```bash
python3 integration/01/releases/materialize_archive.py integration/01/releases/operational.parts.json
python3 integration/01/releases/materialize_archive.py integration/01/releases/development.parts.json
python3 integration/01/releases/materialize_archive.py integration/01/releases/closure.parts.json
```

En Windows puede utilizarse `py -3` en lugar de `python3`, si ese es el lanzador disponible. El recuperador comprueba cada parte y el SHA-256 del conjunto, y rechaza sustituir un archivo distinto. Se reutiliza sin cambios el instrumento RC2, SHA-256 `4181d5655dbffa52bf4dce1e6d46c9ca7bb2484589ad33f16b134c38edb1efe5`; sólo cambia su ubicación junto a estos índices. No hace falta red durante la reconstrucción.

Los ZIP aparecen en esta misma carpeta. Extrae el operativo en otra carpeta independiente y abre `START.md`; no mezcles sus archivos con un paquete anterior. La carpeta [operational](../operational/START.md) del repositorio ofrece el mismo contenido operativo para consulta directa.

## Alcance del expediente

El ZIP de desarrollo conserva toda la construcción nueva de esta integración y ambas auditorías independientes completas. Sus fuentes corresponden al commit `0a43948ac034767d3e4413d2a325419acc2b09ba`. Los antecedentes y grandes distribuciones históricas anteriores permanecen en la base canónica y los destinos originales; no se finge que este ZIP sea una copia autónoma de toda la historia Git. El operativo sí reúne todo el conocimiento necesario para utilizar ambos motores sin red ni repositorio padre.

La reconstrucción por partes recupera los bytes originales de estos ZIP. La construcción a partir de las fuentes es otro procedimiento: conserva contenido y procedencia, con versiones de Python y compresión registradas. Los recibos de cierre se generan después de leer los destinos y no se introducen a posteriori en los ZIP congelados.

El archivo de cierre reúne el informe al propietario y los recibos de recuperación de C4. Su manifiesto interno describe diecisiete archivos y se valida con el SHA-256 externo del ZIP. La comprobación de su propia publicación y del commit de cierre se registra después en el recibo externo estable; no se introduce una referencia circular en el archivo.

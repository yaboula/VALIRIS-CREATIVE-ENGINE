# Congelación y recibos de distribución RC2

## Dos commits con responsabilidades distintas

El commit **C1** fija las fuentes finales, los cinco registros de resolución, los resultados funcionales canónicos, la preservación, los constructores y los originales M3 divididos con su índice. Debe derivar de `0d09e2304643aa68a915efd847db874b6105bddd`. No contiene un ZIP que pretenda incluirse a sí mismo ni un recibo que anticipe el hash del propio commit.

C1 puede ser local: la identidad de las fuentes no requiere publicación. Los tres paquetes se construyen desde ese estado y se verifican fuera del repositorio. Sus metadatos enlazan con C1. El commit **C2** puede añadir exclusivamente recibos de entrega, índices de transporte y partes de los ZIP bajo `realization-engine/mission-02/releases/rc2/`. El constructor completo excluye todos los directorios llamados `releases` y `dist`; por tanto, esos recibos no cambian el inventario fuente de los paquetes construidos desde C1. El hash de C2 se comunica desde la referencia local verificable y, sólo si el destino está autorizado, desde la referencia publicada; no se intenta introducirlo dentro de C2.

Los documentos C1 pueden mencionar esa ubicación mediante texto de código. No deben crear enlaces Markdown locales hacia futuros archivos en `releases` o `dist`: el constructor cierra los enlaces locales y rechaza destinos excluidos, como corresponde.

## Comandos sobre destinos nuevos

Desde la raíz del repositorio, después de C1 y sin nuevas modificaciones de fuentes:

```bash
mkdir /workspace/scratch/2d22d739a845/rc2-delivery-c1

python3 realization-engine/mission-02/resolution-rc2/distribution/build_operational.py \
  --out /workspace/scratch/2d22d739a845/rc2-delivery-c1/operational \
  --zip /workspace/scratch/2d22d739a845/rc2-delivery-c1/VALIRIS_Realization_Engine_0.1.0-rc.2_operational.zip \
  > /workspace/scratch/2d22d739a845/rc2-delivery-c1/operational-build.json

python3 realization-engine/mission-02/scripts/build.py \
  --out /workspace/scratch/2d22d739a845/rc2-delivery-c1/development \
  --zip /workspace/scratch/2d22d739a845/rc2-delivery-c1/VALIRIS_Realization_Engine_0.1.0-rc.2_development.zip \
  > /workspace/scratch/2d22d739a845/rc2-delivery-c1/development-build.json

unzip -q /workspace/scratch/2d22d739a845/rc2-delivery-c1/VALIRIS_Realization_Engine_0.1.0-rc.2_operational.zip \
  -d /workspace/scratch/2d22d739a845/rc2-delivery-c1/extracted-operational

unzip -q /workspace/scratch/2d22d739a845/rc2-delivery-c1/VALIRIS_Realization_Engine_0.1.0-rc.2_development.zip \
  -d /workspace/scratch/2d22d739a845/rc2-delivery-c1/extracted-development

python3 realization-engine/mission-02/resolution-rc2/distribution/verify_profiles.py \
  --operational /workspace/scratch/2d22d739a845/rc2-delivery-c1/extracted-operational \
  --development /workspace/scratch/2d22d739a845/rc2-delivery-c1/extracted-development \
  --operational-zip /workspace/scratch/2d22d739a845/rc2-delivery-c1/VALIRIS_Realization_Engine_0.1.0-rc.2_operational.zip \
  --development-zip /workspace/scratch/2d22d739a845/rc2-delivery-c1/VALIRIS_Realization_Engine_0.1.0-rc.2_development.zip \
  --report /workspace/scratch/2d22d739a845/rc2-delivery-c1/profiles-verification.json
```

`unzip` conserva los bits de ejecución del ZIP en este entorno. Si se usa otra herramienta, debe restaurar los modos declarados y pasar la misma comprobación. La mera extracción mediante una API que pierda los permisos no acredita portabilidad de los instrumentos.

La construcción del expediente reducido tiene su propia selección explícita y su propio recibo. Debe ejecutarse después de fijar sus fuentes C1 y verificarse contra las mismas identidades; no se confunde con el perfil operativo ni con el expediente completo.

## Registro mínimo externo a los paquetes

El recibo C2 debe registrar:

- Commit y árbol fuente C1, commit auditado RC1 y relación de descendencia; referencia de la rama independiente.
- Versión, comando, perfil y fecha UTC de cada construcción, más SHA-256 de los constructores utilizados. Los hashes fuente individuales están en cada `DISTRIBUTION.json` o manifiesto del expediente reducido.
- Nombre, bytes, SHA-256 y número de miembros de cada ZIP, junto con el SHA-256 de su manifiesto de contenido. Si se divide por transporte, nombre, tamaño, SHA-256 y orden de cada parte, y hash total concatenado.
- Resultado de la verificación desde carpetas extraídas nuevas: integridad, bytes fuente finales, cierre de enlaces y anclas, modos, CRC, catálogo y cobertura intelectual 5/12/6/42/279.
- Referencias y SHA-256 de los resultados canónicos de MAT-01, MAT-02, TI-01, TI-02 e IH-02, distinguidos de ejecuciones históricas, fallidas o anteriores a las fuentes finales.
- Identidad del ZIP M3 preservado: `76,388,204` bytes y SHA-256 `cd1a7561f9cb10d63f282d1106c57ec3590ce2af231b03c54ebe937dda5e443d`.
- Límites comprobados: la integridad de distribución no acredita activación nativa, eficacia comparativa ni una nueva validación de percepción audiovisual.

El expediente completo se obtiene con `scripts/build.py` sin modificarlo. Su semilla incluye todos los archivos no excluidos de Misión 2: fuentes y evidencias RC2, índice y partes del original M3, y todos los recursos históricos protegidos. El ZIP M3 materializado es una copia opcional y no se duplica junto a sus partes. Los ejercicios independientes permanecen dentro del expediente original como evidencia, sin incorporarse a `cases/`.

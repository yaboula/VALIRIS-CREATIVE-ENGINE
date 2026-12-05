# Dos perfiles de distribución · RC2

La oportunidad TI-05 del auditor se desarrolla mediante separación de uso y evidencia, sin convertirla retrospectivamente en un defecto intelectual de RC1. La distribución completa anterior era íntegra. La ventaja buscada es reducir el transporte cotidiano manteniendo el conocimiento disponible y sus rutas locales.

## Perfil operativo

[build_operational.py](build_operational.py) selecciona cinco núcleos, doce recursos próximos, orientación, continuidad, puente, adaptadores, aplicaciones e instrumentos activos. Mantiene **los 279 archivos históricos completos** de P08 y Realization anterior. Eso conserva los seis capítulos aplicados de Misión 1, las 42 unidades históricas y sus fundamentos; no se sustituye el patrimonio por un resumen.

A partir de esas semillas, recorre todos los enlaces Markdown locales sin convertirlos en enlaces de red. Cuando encuentra un índice de archivo dividido declarado, verifica e incluye sus partes. Por esa razón permanecen algunas trazas y capturas históricas: están enlazadas desde casos que a su vez son recursos de conocimiento. Eliminarlas a ciegas produciría un enlace roto o una dependencia remota encubierta.

La selección preliminar antes del cierre ocupa unos 66 MB **sin comprimir**, incluyendo aproximadamente 34 MB de evidencia M2 realmente referenciada. Esta cifra describe el plan, no el tamaño definitivo del ZIP. Las matrices no referenciadas de RC2 y el expediente independiente M3 no se incorporan al perfil operativo. El resultado final debe medir tamaño y ahorro, sin confundir suma de miembros con tamaño del archivo comprimido.

No se editan los originales intelectuales. Se generan explícitamente la navegación de uso, un recibo de selección y una proyección **administrativa** del manifiesto: declara sólo los archivos divididos que pertenecen a este perfil y conserva el SHA-256 del manifiesto fuente. El recibo enumera las razones de inclusión. Las fichas históricas mantienen sus textos y límites; no se presentan sus pruebas como comprobaciones nuevas de RC2.

El constructor prepara una selección temporal y utiliza **el constructor completo existente sin modificarlo**. También utiliza el verificador existente. Las copias de descubrimiento mantienen el mismo rebasing local que la distribución anterior. Ningún enlace intelectual queda externalizado para reducir peso.

## Expediente completo de desarrollo

El [constructor existente](../../scripts/build.py) continúa siendo la entrada del expediente completo desde el repositorio de fuentes. Incluye la documentación, evidencias originales, correcciones, scripts, auditoría independiente preservada según el manifiesto final y archivos históricos requeridos. No se convierte una realización independiente de M3 en una aplicación candidata por conservar su expediente.

El perfil operativo no puede reconstruir los archivos de desarrollo que deliberadamente no contiene. Para reconstruir el expediente completo se utiliza el repositorio fuente completo. Los recibos finales de publicación/distribución se mantienen fuera del propio ZIP para evitar identidades circulares.

El [contrato de congelación y entrega](FREEZE.md) especifica los commits C1/C2, los comandos sobre destinos nuevos y el recibo mínimo que vincula fuentes, paquetes y comprobaciones sin un bucle de identidad.

El [expediente reducido de cierre](CLOSURE-BUILD.md) es un tercer objeto: un dossier de lectura con selección explícita de fuentes y evidencias, cuya reproducción se realiza desde el commit fuente. No sustituye a ninguno de los dos perfiles de distribución.

## Construcción y verificación

Desde la raíz del repositorio, inspeccionar primero la selección sin escribir paquete:

```bash
python3 realization-engine/mission-02/resolution-rc2/distribution/build_operational.py --plan
```

Con las fuentes finales congeladas, usar destinos nuevos externos al repositorio, o dentro de `realization-engine/mission-02/dist/`:

```bash
python3 realization-engine/mission-02/resolution-rc2/distribution/build_operational.py \
  --out /ruta/nueva/operativo --zip /ruta/nueva/operativo.zip

python3 realization-engine/mission-02/scripts/build.py \
  --out /ruta/nueva/desarrollo --zip /ruta/nueva/desarrollo.zip
```

El constructor operativo rechaza un destino con trabajo, un ZIP existente, un ZIP dentro de su propia carpeta de salida y una salida dentro de las fuentes fuera de `dist/`. Comprueba de nuevo que los bytes fuente no hayan cambiado mientras construía. La pérdida de esa estabilidad aborta la afirmación de construcción final.

[verify_profiles.py](verify_profiles.py) compara el contenido empaquetado con las fuentes finales. Comprueba también hashes, todos los originales protegidos, 5/12/6/42, enlaces y anclas locales, catálogo y validador desde cada raíz independiente, e inventario, bytes, CRC y modos del ZIP:

```bash
python3 realization-engine/mission-02/resolution-rc2/distribution/verify_profiles.py \
  --operational /ruta/extraida/operativo \
  --development /ruta/extraida/desarrollo \
  --operational-zip /ruta/nueva/operativo.zip \
  --development-zip /ruta/nueva/desarrollo.zip \
  --report /ruta/resultados/verificacion-perfiles.json
```

Las pruebas acotadas de protección de salida se ejecutan con:

```bash
python3 realization-engine/mission-02/resolution-rc2/distribution/test_profile_guards.py
```

Esta verificación acredita identidad de fuentes, completitud del perfil definido e integridad de distribución. Las pruebas funcionales de Claros/PULSO se vinculan por sus hashes finales; no se heredan resultados de RC1 por el solo hecho de conservar archivos históricos. La selección nativa, eficacia comparativa y reservas de percepción siguen separadas.

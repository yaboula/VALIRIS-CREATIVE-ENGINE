# Mesa de montaje · revisión focal de cierre M-01

**Conclusión:** M-01 queda corregido en el alcance examinado. El guardado y la descarga de la aplicación emplean una representación que su lector puede recuperar; la limitación afecta al horizonte de deshacer/rehacer y se comunica, sin truncar el contenido vigente. Esta conclusión procede de inspección de código, correspondencia de fuentes y contraste de resultados/artefactos ya ejecutados. No se repitió la batería de navegador ni se emite un dictamen independiente.

## Objeto y correspondencia

Se revisaron el [hallazgo original](mesa-cross-review.md), [app.js corregido](../../examples/mesa-de-montaje/app.js), el [instrumento focalizado](../../examples/mesa-de-montaje/verify-size.cjs), el [resultado de diez comprobaciones](../../examples/mesa-de-montaje/evidence/m01-run-2026-12-05T14-10-27-960Z/result.json) y la documentación actual del ejemplo. Se leyeron los archivos de descarga conservados; no se generaron otros.

| Fuente | SHA-256 cotejado |
|---|---|
| `app.js` actual y ejecutado | `62093b0e69a3e3c02c45e5232a6eb9a4c27a5032e29d6cb5869f4011a1bf75da` |
| `index.html` actual y ejecutado | `a30e7905c598bb8647e30a631e8f9eb141c96db67af4993d3a6ec12c5aab44dc` |
| `styles.css` actual y ejecutado | `5dc56b46c2d6c15382cc0af930ebed493574ba654bfbfad4bd5fe7b0d82e1f63` |
| `verify-size.cjs` actual y ejecutado | `47eb494260115b910e7bc9f6c5804b70c8bd32fc336073a204981a52b3aefc00` |
| Resultado focalizado | `689b43995d204795346c61dd94067a5cd8330262169771760e70a759b6e23b04` |
| Descarga antigua que reprodujo M-01, 535.273 bytes | `5f7732462560f1cdc7a04dd2a9583393a5a65393d10e78be58b6bd5ad96de742` |

Los cuatro hashes de fuente coinciden con los que registra la ejecución. El resultado contiene diez comprobaciones satisfactorias, lista de errores vacía y cierre de navegador/servidor. Declara Node 24.22.3 y Chromium 158.0.8127.0 headless. El artefacto antiguo cotejado es la descarga conservada de la reproducción inicial, no una reconstrucción aproximada.

## Separación de tres cosas distintas

**Contenido vigente.** La preparación conserva identidad y título del proyecto, revisión, referencia, ensayo actual, presupuesto, selección y fichas todavía sin aplicar. El comparador `core()` del instrumento incluye esos campos, incluida la revisión. Las notas actuales no se acortan para obtener un archivo pequeño. `portable()` trabaja sobre una copia y sólo retira elementos de las pilas de historial; la validación posterior comprueba el documento resultante.

**Horizonte de historial.** Cada pila mantiene como máximo treinta puntos. Por tamaño, se retira el punto más lejano del lado más largo hasta que la representación alcanza el presupuesto ordinario o se agota el historial. Deshacer y rehacer extraen por el extremo opuesto, por lo que la retirada no introduce huecos interiores en las secuencias retenidas. La interfaz muestra puntos disponibles y cantidad retirada. No promete treinta puntos siempre ni versiones ilimitadas. El respaldo de mesa anterior conserva una generación distinta del historial de la mesa vigente; las escrituras ordinarias no reemplazan ese respaldo.

**Lectura y exportación.** Escritura ordinaria, copia previa y exportación utilizan la misma preparación y JSON compacto. Una exportación no añade el sangrado que antes podía hacerla mayor que el estado guardado. La lectura de una copia antigua puede normalizar/podar el historial en memoria sin escribir sobre sus bytes originales; éstos sólo se sustituyen ante una operación posterior que guarde o una adopción explícita. Por tanto, «misma serialización» describe el mecanismo común y la igualdad medida después de guardados corrientes: no exige que una exportación compactada sea idéntica al bruto antiguo que deliberadamente se conserva al abrir.

Cuando el guardado está bloqueado, exportar prepara una copia de la sesión en memoria; cualquier reducción adicional de historial de esa copia se anuncia. Esa exportación no adopta silenciosamente un nuevo estado principal ni acredita que el usuario haya guardado el archivo fuera del navegador: el mensaje solicita comprobar las descargas.

## Tamaños, esquema y alcance del cálculo

La medida del límite es **bytes UTF-8**, mediante `TextEncoder`; el control previo de archivo usa su tamaño en bytes y el lector vuelve a medir el texto. Las longitudes de los campos JavaScript se acotan en **unidades UTF-16**, que no equivalen siempre a caracteres percibidos. El caso Unicode combina caracteres CJK y emoji precisamente para distinguir ambos recuentos.

El presupuesto ordinario es 500.000 bytes para mesa e historial. Si el contenido vigente por sí solo lo supera, se conserva completo sin historial. La entrada tiene una cota conservadora separada:

| Componente de la cota | Bytes |
|---|---:|
| Un fragmento, con sus campos y margen de sintaxis | 31.496 |
| Una ficha pendiente, con clave y margen de sintaxis | 18.232 |
| Dos conjuntos de 32 fragmentos, 32 fichas y 4096 bytes de metadatos | 2.603.264 |
| Cota de entrada, añadiendo el presupuesto ordinario de 500.000 | **3.103.264** |

La derivación se apoya en campos finitos, un máximo conservador de seis bytes JSON escapados por unidad UTF-16 y márgenes de claves/números/sintaxis. `knownKeys()` cierra las propiedades admitidas para que no se acumulen campos arbitrarios fuera de ese dominio. **3.103.264 no es el mayor archivo ensayado, ni una cuota de almacenamiento garantizada por el navegador.** Es un límite de entrada establecido a partir del modelo de datos.

La preparación sintética ejecutada conserva **1.160.966 bytes** de contenido esencial con 32 referencias, 32 elementos de ensayo y 32 fichas pendientes. No constituye una enumeración de todas las combinaciones máximas ni una prueba de todos los caracteres escapables. La lectura del código sostiene la cota conservadora; la ejecución demuestra ese caso concreto y los recorridos ordinarios registrados.

La compatibilidad anterior también tiene un dominio: se admite la ausencia de `historyPruned`, normalizándola a cero, siempre que los demás campos respeten el esquema reconocido y el límite de entrada. El lector rechaza un bruto superior a 3.103.264 bytes **antes** de podar y rechaza propiedades desconocidas. Por ello no debe describirse como lector universal de cualquier JSON antiguo, de historiales estructuralmente válidos de tamaño arbitrario o de variantes externas del formato.

## Qué respaldan las diez comprobaciones

| Comprobaciones | Evidencia y consecuencia |
|---|---|
| 1–3 · ASCII | Tras 29 ediciones ordinarias, 493.645 bytes y 25 puntos retenidos; notas actuales, referencia y respaldo previo conservados. Con ficha pendiente, exportación de 487.297 bytes, 24 puntos y contador de cinco retirados; igualdad exacta con el guardado, recarga, importación y recuperación anterior comprobadas. |
| 4–6 · Unicode | Tras 29 ediciones ordinarias, 477.254 bytes y diez puntos retenidos, con diecinueve retirados. La descarga con ficha pendiente ocupa 484.282 bytes; igualdad con el guardado y continuidad de la escritura comprobadas en los mismos recorridos. |
| 7 · Archivo de M-01 | La descarga antigua exacta de 535.273 bytes se abre mediante previsualización, comunica el ajuste del historial y conserva el contenido vigente. |
| 8 · Copia antigua en almacenamiento | El bruto antiguo se instala como preparación explícita del ensayo. La lectura permite continuar y no lo modifica al abrir; la descarga recuperada conserva el contenido vigente. No se presenta la inyección de preparación como edición ordinaria. |
| 9 · Contenido esencial grande | Fixture sintético de 32 fragmentos y 32 fichas. Se retira su único punto de historial, permanece el contenido de 1.160.966 bytes y se comprueban descarga, recarga e importación. |
| 10 · Entrada fuera de límite | Archivo bruto de 3.103.265 bytes, preparado como espacios. El control de tamaño lo rechaza y mantiene el documento válido idéntico. Es una prueba del límite previo; no una prueba adicional de validación semántica de un JSON válido mayor. |

Los archivos de salida inspeccionados concuerdan con las medidas registradas. El `core()` comparado incluye escritura actual y fichas, mientras el historial se comprueba por separado porque su reducción es parte expresa de la política. No se atribuye conservación de todo el historial cuando el contador informa retirada.

Esta evidencia responde al defecto concreto: operaciones admitidas generaban una representación guardada/descargada que la propia aplicación no podía volver a abrir. La corrección hace coherentes sus caminos de escritura, recuperación y transporte en el dominio declarado, y conserva el bruto rechazado o anterior en los caminos descritos. No introduce garantías de sincronización, atomicidad entre escritores, conservación física o permanencia fuera de las copias efectivamente descargadas.

## Cierre de INT-V01, INT-V02 e INT-V03

Se confirmó por lectura de las fuentes actuales, sin modificar builder ni entrada:

| Observación previa | Cambio comprobado |
|---|---|
| INT-V01 · manifiesto RE remitía al verificador histórico | [build.py](../../tools/build.py) preserva `historical_constituent_verifier`, proyecta `verify_integrity_and_resources` a `../../tools/verify.py` y declara `python3 ../../tools/verify.py ../..` como comando desde la misión. |
| INT-V02 · lugar de materialización poco explícito | [USAGE.md](../../entry/USAGE.md) indica que el resultado se escribe dentro del árbol según el índice y que se utilice una copia de trabajo para conservar la copia limpia. |
| INT-V03 · localizar se confundía con leer | [START.md](../../entry/START.md) y USAGE incluyen `--read`; START distingue metadatos/ruta de lectura completa y mantiene que ninguna operación acredita uso intelectual. |

Estos tres ajustes quedan cerrados en las fuentes de construcción/entrada. La siguiente verificación de paquete debe confirmar que sus bytes se incorporaron a la distribución final; no se adjudican retrospectivamente a `prototype-01`.

## Límite de esta revisión

No se ejecutó otra batería, no se cambió código, no se revisaron las reservas generales de los motores y no se amplió la prueba a otros navegadores o dispositivos. La valoración es una comprobación interna focal de cierre, con identidad de fuente y alcance explícitos. El resultado no certifica excelencia artística, experiencia humana ni concurrencia atómica de `localStorage`.

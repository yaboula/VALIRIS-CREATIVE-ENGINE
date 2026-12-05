# Mesa de montaje

**Aplicación local autónoma y ejercicio A/D de integración de VALIRIS.** Una mesa para ensayar el ritmo de una pequeña exposición sin perder una referencia estable. El proyecto «Lo que permanece», sus seis fragmentos y todas sus notas son ficticios.

La herramienta permite cambiar duraciones y orden, conservar intenciones, comparar el ensayo con la referencia, deshacer, recuperar trabajo y transportar una mesa mediante JSON. Una duración pendiente sigue participando en el razonamiento: la mesa inicial expresa **28 minutos conocidos más el tiempo aún no decidido de «Atravesar el patio»**. No lo convierte en cero, en una estimación ni en una duración total cierta.

## Abrir y utilizar

Desde la raíz de la distribución portátil:

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8765/examples/mesa-de-montaje/`. También puedes servir directamente esta carpeta y abrir `/`. Mantén el mismo origen —protocolo, dirección y puerto— para recuperar el mismo guardado del navegador. La aplicación no necesita paquetes, compilación, servicios externos ni conexión de red una vez servidos sus tres archivos: [index.html](index.html), [styles.css](styles.css) y [app.js](app.js). Abrir el HTML mediante `file:` puede mostrar la interfaz, pero esa modalidad de persistencia no se ha verificado.

Selecciona un fragmento; modifica su duración o deja explícitamente la decisión pendiente. Las notas y los campos sin aplicar se conservan como edición de ficha, separados de los valores del ensayo. «Aplicar a mi ensayo» adopta conjuntamente los cambios de esa ficha. Mover un fragmento conserva su identidad y su nota. Mientras haya fichas pendientes de aplicar o descartar, el historial lo indica y evita deshacer por encima de ellas.

«Guardar archivo» solicita una descarga JSON con referencia, ensayo, fichas pendientes e historial disponible. Comprueba el archivo en las descargas del navegador. «Abrir archivo» valida los datos y presenta una previsualización; al continuar, conserva primero una copia local de la mesa actual. «Recuperar mesa anterior» permite regresar a esa copia. El historial conserva hasta treinta puntos por dirección y está limitado también por tamaño; la interfaz muestra cuántos quedan y cuántos se han retirado. El respaldo local anterior conserva una generación, no un archivo ilimitado de versiones.

## Concepción y contribuciones ejercidas — A

La relación elegida es **ensayar conservando aquello con lo que se compara**. La exposición sirve de material para decisiones sobre ritmo y continuidad; no es una agenda que reserve espacios, comprometa personas o afirme que un recorrido ya ha sido acordado. La referencia de ejemplo permanece durante las operaciones ordinarias. Abrir otro archivo adopta explícitamente la referencia que contiene ese archivo.

Se leyeron los siete núcleos Creative y sus siete constituciones como parte del estudio inicial de las fuentes. La aplicación no fuerza siete intervenciones separadas. Arquitectura de la experiencia y experiencia del usuario quedaron disponibles como conocimiento leído; no se les atribuye aquí una contribución adicional sólo por haberlas leído. Tres núcleos Realization se abrieron para preguntas materiales concretas. Movimiento y diagnóstico no se activaron como casillas necesarias.

| Lectura efectiva | Decisión situada | Contribución que puede examinarse |
|---|---|---|
| [Concepto creativo](../../collection/skills/valiris-concepto-creativo/SKILL.md) y su [constitución](../../collection/skills/valiris-concepto-creativo/references/constitution.md) | Dar identidad al instrumento mediante la relación entre una referencia que permanece y un ritmo que se ensaya. | Dos estados distintos, texto que reconoce el ensayo y contenido ficticio explícito; la modificación de una duración conserva la referencia. |
| [Soluciones funcionales](../../collection/skills/valiris-soluciones-funcionales/SKILL.md) y su [constitución](../../collection/skills/valiris-soluciones-funcionales/references/constitution.md) | Continuar calculando lo conocido sin decidir por la persona el tiempo del patio. | Suma conocida más nombres de huecos; el presupuesto explica lo que todavía impide afirmar que el recorrido cabe. Validación que distingue una entrada vacía, cero y una decisión pendiente. |
| [Conceptos de interacción](../../collection/skills/valiris-conceptos-interaccion/SKILL.md) y su [constitución](../../collection/skills/valiris-conceptos-interaccion/references/constitution.md) | La unidad de recuperación es una intención aplicada; seleccionar o editar una ficha no equivale a adoptarla. | Aplicación conjunta de duración y nota, historial, permanencia de selección al reordenar y fichas sin aplicar recuperables tras recargar. |
| [Conceptos de interfaz](../../collection/skills/valiris-conceptos-interfaz/SKILL.md) y su [constitución](../../collection/skills/valiris-conceptos-interfaz/references/constitution.md) | Comparar fragmentos exige conservar su correspondencia aunque cambie su lugar. La dificultad observada en las bandas modifica esta decisión. | Tabla por identidad con duración, posición y diferencia; bandas con escala común. La corrección material y la nueva posibilidad de comparación se detallan en D. |
| [Dirección artística](../../collection/skills/valiris-direccion-artistica/SKILL.md) y su [constitución](../../collection/skills/valiris-direccion-artistica/references/constitution.md) | Una mesa editorial tranquila: pausas, jerarquía tipográfica y relación entre materia narrativa y cifras. | Fondo cálido, serif e itálica en el título, paleta oliva y acentos ligados al fragmento, márgenes y numeración. Es una intención sensible realizada, sin evidencia de recepción humana. |
| [Ingeniería de realización](../../realization-engine/mission-02/skills/valiris-ingenieria-realizacion/SKILL.md), [estado y recuperación](../../realization-engine/mission-02/skills/valiris-ingenieria-realizacion/references/state-and-recovery.md), [representaciones computacionales](../../realization-engine/mission-02/skills/valiris-ingenieria-realizacion/references/computational-representations.md) | Identidad, valores pendientes, derivaciones e historial deben conservar el mismo significado al guardar, abrir y recuperar. | Identificadores estables, esquema validado, copia previa comprobada mediante lectura, retención de esquemas desconocidos, guardado de fichas y defensa ante fallos de almacenamiento. |
| [Realización visual](../../realization-engine/mission-02/skills/valiris-realizacion-visual/SKILL.md) y [composición adaptable](../../realization-engine/mission-02/skills/valiris-realizacion-visual/references/responsive-craft.md) | Conservar comparación y operaciones al reducir el ancho, sin alterar la medida para acomodar etiquetas. | Composición observada a 1440 y 320 píxeles CSS, escala compartida, tabla legible y ausencia de desbordamiento global en cinco anchuras próximas y estrechas. |
| [Interacción y acceso](../../realization-engine/mission-02/skills/valiris-interaccion-acceso/SKILL.md) | Los controles deben actuar sobre el mismo referente con ratón o teclado y comunicar adopción, error, recuperación y guardado reales. | Botones nativos, etiquetas, selección por teclado, mensajes de estado, diálogo modal de importación y cancelación que conserva la mesa. |

La [orientación Creative](../../collection/shared/orientation.md), sus relaciones interdisciplinares y el [puente Creative–Realization](../../realization-engine/mission-02/shared/creative-bridge.md) permitieron sostener estas responsabilidades sobre el mismo objeto. No se instituyó un flujo entre especializaciones. La entrada integrada nueva —`START.md`, `ORIENTATION.md`, `catalog.json`— se leyó durante el refinamiento y la verificación, después de la primera versión material. Este ejercicio no demuestra que un anfitrión externo descubra o invoque automáticamente capacidades.

El [registro de lectura y contribución](evidence/source-use.json) distingue el estudio inicial, los recursos de realización usados para construir y dos capítulos patrimoniales leídos al cerrar el contraste. Esos capítulos finales profundizan el límite del caso; no se presentan retrospectivamente como causa de una implementación anterior. El mecanismo residual se limita aquí a sumas de duraciones con identidades. No constituye un evaluador general de programas incompletos.

## Una dificultad material volvió a la concepción — D

El [prototipo v0 conservado](evidence/baseline-v0.zip) comparaba dos bandas normalizadas por separado. Tras cambiar la pausa de un minuto a nueve, la primera ejecución a 320 píxeles CSS mostró dos dificultades concretas:

| Relación observada | Antes de ajustar | Versión revisada |
|---|---|---|
| Identificar el fragmento de un minuto | Su marca medía 8,015625 px; el contenido necesitaba 11 px dentro de 6 px disponibles. La etiqueta quedaba recortada. | La identidad y el valor figuran en una fila con espacio para leerlos; las bandas ya no contienen números diminutos. |
| Comparar una duración idéntica entre estados | Los cuatro minutos del umbral medían 26,078125 px en la referencia y 20,71875 px en el ensayo. | Ambos miden 20,944442749023438 px en la observación final: comparten escala. |
| Comprender la pausa modificada con un total incompleto | Las bandas exigían reconstruir mentalmente la correspondencia y la diferencia. | La misma fila muestra 1 min, 9 min y +8 min, junto a la posición en cada estado. El total conserva «36 min + ?». |

La respuesta fue más que aumentar una etiqueta: se añadió una comparación por correspondencias estables, que funciona también cuando cambia el orden. Las bandas mantienen un papel acotado y declaran que omiten los intervalos pendientes; no se presentan como cronología completa. La materialización reveló una relación que merecía volverse explícita en la capacidad de comparación.

La [observación inicial](evidence/baseline-observation.json), los [hashes de v0 e incidencias de entorno](evidence/baseline-sources.json), la [captura inicial a 320 px](evidence/baseline-320.png) y la [captura final a 320 px](evidence/run-2026-12-05T13-49-40-149Z/final-320.png) permiten inspeccionar esta intervención. Son medidas y decisiones de este caso; no establecen que esta representación sea universalmente superior.

## Verificación ejecutada y reproducción

El [informe vigente tras corregir M-01](evidence/run-2026-12-05T14-09-24-811Z/verification.json) registra **24 comprobaciones satisfactorias**, hashes de los cuatro archivos verificados, cero errores JavaScript registrados y cierre del navegador y del servidor. Se ejecutó con Node 24.22.3 y Chromium 158.0.8127.0. Las comprobaciones incluyen estados residuales, recuperación, persistencia de fichas, descarga real, importación inválida, texto hostil tratado como texto, conservación de esquema desconocido, fallo real provocado de escritura, conflicto entre dos pestañas, teclado y anchuras 761, 760, 759, 440 y 320 px. La [ejecución anterior](evidence/run-2026-12-05T13-49-40-149Z/verification.json) permanece como evidencia histórica; no cubría el crecimiento del historial que detectó después la revisión cruzada.

Para repetirlas desde esta carpeta, con Node, Playwright y un Chromium disponible:

```bash
node verify.cjs
```

Si el navegador disponible no es el gestionado por Playwright:

```bash
BROWSER_EXECUTABLE=/ruta/al/chromium node verify.cjs
```

Playwright puede resolverse mediante `NODE_PATH` o, en el entorno de ejecución que lo expone, `CODEX_PRIMARY_RUNTIME_NODE_MODULES`. Esas dependencias son del instrumento de prueba, no de la aplicación. [verify.cjs](verify.cjs) crea servidor y navegador dentro del mismo proceso de ejecución; produce una carpeta nueva por recorrido y actualiza [latest-verification.json](evidence/latest-verification.json). No sobrescribe la evidencia anterior.

Se conservan los intentos fallidos. El primer lanzador de Chromium apuntaba a un ejecutable ausente; el segundo intento encontró una separación de red entre procesos de herramientas. Ninguno llegó a observar la aplicación. El [primer recorrido final](evidence/run-2026-12-05T13-49-26-389Z/verification.json) se detuvo tras ocho comprobaciones porque el instrumento suponía que Tab nunca pasa al ámbito del navegador desde un diálogo nativo. Se corrigió esa aserción para comprobar modalidad y ausencia de foco en controles del fondo; no se cambió la aplicación para satisfacerla. El recorrido siguiente completó las 24 comprobaciones.

## Corrección M-01: el guardado debe poder volver a abrirse

La revisión cruzada reprodujo una incompatibilidad real: veintinueve aplicaciones de notas de 3000 caracteres generaban una copia persistida de **517.674 bytes UTF-8** y una descarga de **535.273 bytes**. La aplicación anunciaba guardado, pero su límite de lectura de 500 KB impedía recargar o importar esa copia. Los bytes se conservaban; la continuidad ofrecida quedaba bloqueada. El [hallazgo original](evidence/m01-before/cross-review.md), su [resultado](evidence/m01-before/result.json), la [descarga original](evidence/m01-before/ordinary-export.json) y la [versión de código anterior](evidence/m01-before/source.zip) permanecen sin sustituir.

La corrección cambia sólo `app.js`. La política distingue el contenido que debe conservarse de su horizonte de recuperación:

- **Referencia, ensayo actual, presupuesto, selección y fichas pendientes se conservan completos.** No se acortan notas ni se rellenan duraciones.
- **500.000 bytes UTF-8 es el presupuesto ordinario de mesa e historial.** Cuando se supera, se retiran los puntos más lejanos del lado más largo del historial. Los puntos próximos siguen formando secuencias contiguas de deshacer y rehacer. También permanece el máximo de treinta por dirección. La cantidad retirada y la disponible se comunican en la mesa.
- **Si el contenido esencial por sí solo supera ese presupuesto, se conserva sin historial.** El esquema ya permitía hasta 32 fragmentos, textos extensos y fichas simultáneas; imponerles una truncación silenciosa sería otra pérdida. Un tope de lectura derivado de esos máximos permite conservar ese contenido válido.
- **Almacenamiento, copia previa y exportación utilizan la misma serialización JSON compacta y la misma preparación.** La descarga no añade sangrado ni un envoltorio que la haga superar su propio dominio de lectura. La poda ordinaria no modifica la copia anterior ya almacenada. Una importación explícita mantiene la política existente de conservar una generación anterior.

El tope de entrada es **3.103.264 bytes**, derivado de la estructura admitida. Cada unidad UTF-16 puede ocupar hasta seis bytes en JSON escapado. Los límites de campos permiten acotar cada fragmento en 31.496 bytes y cada ficha en 18.232. Dos conjuntos de 32 fragmentos, 32 fichas y 4096 bytes reservados a claves y metadatos dan 2.603.264 bytes de contenido esencial; se añaden los 500.000 del presupuesto ordinario. Las propiedades desconocidas del esquema 1 se rechazan para que ese cálculo tenga un dominio definido. Los documentos anteriores que respetan este esquema y el límite de entrada pueden omitir `historyPruned`; su ausencia se interpreta como cero. Un archivo antiguo más pesado por su historial se presenta con el ajuste previsto antes de adoptarlo; su archivo original no se altera. Leer una copia antigua del navegador tampoco sobrescribe sus bytes al abrir la página.

La [verificación focalizada M-01](evidence/m01-run-2026-12-05T14-10-27-960Z/result.json) completó **10 comprobaciones**, además de repetir el recorrido general de 24 por afectar a persistencia. Tras 29 ediciones ordinarias, el caso ASCII conserva 25 puntos en 493.645 bytes y el caso Unicode, 10 puntos en 477.254 bytes. Ambos conservan todas las notas actuales, la referencia y el respaldo previo. También se conservaron fichas sin aplicar al descargar, recargar, importar y recuperar la mesa anterior; el archivo descargado coincidió exactamente con el texto persistido.

Se abrió la descarga original que reproducía M-01 y se ensayó la lectura de sus bytes como una copia antigua del navegador. Una preparación sintética adicional de 32 fragmentos produjo un contenido esencial de 1.160.966 bytes: conservó todas las referencias, borradores y fichas, retiró sólo su punto de historial y volvió a abrirse. Otra entrada por encima del límite derivado se rechazó dejando la copia válida byte por byte intacta. Las preparaciones sintéticas están identificadas en el resultado; no se presentan como ediciones humanas observadas.

Para repetir este contraste, con los mismos requisitos del instrumento general:

```bash
node verify-size.cjs
```

[verify-size.cjs](verify-size.cjs) crea un directorio nuevo por ejecución. La [identidad posterior a la corrección](evidence/m01-final-source.json) relaciona los archivos actuales, el diff, los dos instrumentos y sus resultados. El cambio no introduce sincronización remota ni nuevas garantías entre escritores concurrentes.

## Alcance y límites

Esta es autoverificación interna, no una auditoría independiente ni una evaluación causal de VALIRIS. Las capturas de escritorio y móvil se inspeccionaron visualmente; el recorrido automatizado se realizó sólo en Chromium sin dispositivo físico, otros motores, lector de pantalla real o participantes humanos.

El guardado es local al navegador y puede desaparecer si se borran sus datos. La aplicación anuncia «guardado» sólo tras preparar una representación recuperable, escribir y volver a leer. Ante un fallo mantiene el trabajo en memoria y permite descargarlo. Una copia incompatible no se reemplaza silenciosamente por el ejemplo; se conserva y su sustitución es explícita. Los archivos importados se miden en bytes UTF-8 y se validan estructural y semánticamente antes de ofrecer su adopción; su límite derivado y el horizonte de historial se explican en M-01.

La detección de otra pestaña combina el evento de almacenamiento con una comprobación previa a la escritura. Protege el conflicto observado en la prueba, pero no es una transacción atómica entre pestañas ni un protocolo de colaboración. El caso está concebido para una persona editando una mesa. Tampoco ofrece sincronización remota, reservas, acuerdos entre personas, un historial sin límite o garantías de durabilidad fuera de las copias descargadas.

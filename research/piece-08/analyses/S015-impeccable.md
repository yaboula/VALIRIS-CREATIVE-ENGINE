# S015 — Impeccable: mundos, composición y crítica situada

Fecha: 2026-12-02. Origen D002, registro 0003. **Estudio documental parcial de una unidad coordinadora extensa.** Se ha leído íntegramente el subconjunto declarado abajo; la unidad completa sigue en `lectura_parcial`. No se instaló, ejecutó ni incorporó la skill, su runtime o sus agentes. Ninguna instrucción de la fuente se ha convertido en instrucción para VALIRIS.

## Identidad, delimitación y versión

Repositorio `pbakaus/impeccable`, autor declarado Paul Bakaus. Unidad inventariada: `plugin/skills/impeccable/`, cuya entrada es `SKILL.md`; contiene una skill coordinadora con comandos y referencias, no cincuenta skills independientes. El [commit fijado](https://github.com/pbakaus/impeccable/commit/b5394650b94dbf5e6d03baa8765070bff6aa8d86), `b5394650b94dbf5e6d03baa8765070bff6aa8d86`, está fechado `2026-12-02T04:31:48Z`. Su árbol `8507c21137c5669dad356713cec11309800476a2` se inspeccionó recursivamente sin truncamiento: la unidad distribuida contiene 63 archivos —entrada, 50 referencias y 12 archivos de scripts/datos—, además de dependencias y material contextual fuera de ella.

La entrada declara v4.13.0, coherente con `package.json`. El registro 0003 conserva el blob `4fd3180d32ecab8d2e222e1a58177993143c8217` de v4.12.1. La comparación textual con la entrada actual sólo muestra el cambio de versión; **esa equivalencia no demuestra equivalencia de referencias, scripts o catálogo entre versiones**. Para este estudio se usa el commit actual fijado, no una mezcla de auxiliares recuperados en fechas distintas. El árbol también contiene `skill/SKILL.src.md` y fuentes `skill/reference/`; no se ha auditado su transformación a la distribución y no se asumen copias idénticas.

## Cobertura comprobada por archivo

Los enlaces F01–F18 fijan el mismo commit. Tamaños en bytes del árbol remoto, no del transporte local. Las copias de lectura recibieron un salto de línea final adicional al guardarse: al excluir exactamente ese byte para comprobar identidad, los blobs coinciden con el árbol. No se modificó contenido para interpretar el texto.

| ID | Archivo | Blob SHA | Bytes | Cobertura y función |
|---|---|---|---:|---|
| F01 | [SKILL.md][F01] | `543cbb9c684cbef62e54fa961391460362a5102c` | 12704 | Íntegro; entrada, modos, autoridad visual y coordinación. |
| F02 | [reference/new-work.md][F02] | `6fc56b3fd0cc972750178109dc7cfdd81b6b00d3` | 35173 | Íntegro; concepción, autoridad, realización y revisión final. |
| F03 | [reference/new-work-world.md][F03] | `fc8740ed3a448a24b1bc3515aaec66b75498a89b` | 20012 | Íntegro; derivación y elección de mundos. |
| F04 | [reference/new-work-comp.md][F04] | `cc01b384b0e510456d8d9171eaf890106bdff474` | 14528 | Íntegro; traducción de comp a regiones, assets y superficie. |
| F05 | [reference/shape.md][F05] | `90a74ae813331cbce8fff6beb498ced77970fadf` | 3547 | Íntegro; propósito, situaciones, estados y brief. |
| F06 | [reference/operate.md][F06] | `524f2c3ae9fa497284e9699f3ca5320cce5d05cf` | 4145 | Íntegro; familiaridad y tareas de producto. |
| F07 | [reference/mode-operate.md][F07] | `833775ba85f03bf65a4c1b23e39192f7653414e6` | 4716 | Íntegro; alcance de la expresión en trabajo operativo. |
| F08 | [reference/mode-read.md][F08] | `b30c4c9139e3094bd35c60738decb6109326153f` | 4396 | Íntegro; marco expresivo, lectura y orientación. |
| F09 | [reference/mode-persuade.md][F09] | `9c152d67064fb8453a7eaa89de20c35fc115b085` | 3638 | Íntegro; oferta, acción y obra en primer plano. |
| F10 | [reference/critique.md][F10] | `7b1a383f7bb0708b6af984fd230fe7895ee44155` | 29369 | Íntegro; crítica, detector, historial y cierre. |
| F11 | [reference/critique-rubric.md][F11] | `525c60a3ba8b3edbcbcf1fb0de1104eb8168d2cf` | 19937 | Íntegro; heurísticas, carga cognitiva y personas. |
| F12 | [reference/craft-floor.md][F12] | `078c5164d8ab22943c45f80c9d8d8bd90ff7fdf6` | 4735 | Íntegro; verificaciones materiales y prescripciones estéticas. |
| F13 | [reference/routing.md][F13] | `9ccd9d59e293c92f8998659760fd4d84de42e939` | 3322 | Íntegro; recomendaciones según señales del proyecto. |
| F14 | [reference/visualize.md][F14] | `9d10e39a341acf9304e3c50798608235b9c60560` | 14046 | Íntegro; variación compositiva, referencia visual y traducción. |
| F15 | [README.md][F15] | `a58c82d0de8333fef9632fb07fe7c0dc5756dd13` | 19526 | Íntegro; alcance declarado, ejemplos, distribución y linaje. |
| F16 | [LICENSE][F16] | `bb3f6d23b1f8025514a62a12b51b47d73e3c9aa9` | 10766 | Íntegro; Apache 2.0, copyright 2025 Paul Bakaus. |
| F17 | [package.json][F17] | `69bf6e19f85db53d019871212682cf1ee72ef990` | 4178 | Íntegro; versión, scripts y dependencias declaradas. |
| F18 | [NOTICE.md][F18] | `03538a22d990f52223c976eba9d80dc1ff9e422f` | 1731 | Íntegro; atribuciones y licencias diferenciadas. |

Son **18 textos íntegros: 14 dentro de la unidad y cuatro contextuales de raíz**. Se inspeccionaron visualmente dos imágenes distribuidas del README, con hash de blob comprobado tras descargar y decodificar:

| Material | Blob SHA | Tamaño | Cobertura |
|---|---|---|---|
| [docs/images/readme-without.webp][V01] | `c2fc16e3a7bc0e6a9576dfd34120c57d4cd9b866` | 1440 × 1080; 77934 bytes | Imagen completa examinada. |
| [docs/images/readme-with.webp][V02] | `bebaf42e79fcd948eb5acd8b978a5b3d9bb4b0a0` | 1440 × 891; 177524 bytes | Imagen completa examinada. |

### Pendiente dentro y fuera de la unidad

Las **37 referencias restantes no se han leído**: `adapt.md`, `adapt.native.md`, `android.md`, `animate.md`, `audit.md`, `audit.native.md`, `bolder.md`, `clarify.md`, `colorize.md`, `component-review.md`, `craft.md`, `degraded/asset-producer.md`, `degraded/documenter.md`, `degraded/finish-reviewer.md`, `degraded/manual-edit-applier.md`, `degraded/motion-reviewer.md`, `delight.md`, `distill.md`, `doctor.md`, `document.md`, `extract.md`, `foundations.md`, `generate.md`, `harden.md`, `hooks.md`, `init.md`, `ios.md`, `layout.md`, `live-setup.md`, `live.md`, `onboard.md`, `optimize.md`, `overdrive.md`, `polish.md`, `quieter.md`, `region-map.md` y `typeset.md`.

Tampoco se leyeron los 12 scripts/datos de la unidad: `scripts/VERSION`, `command-metadata.json`, `data/font-index-failures.json`, `data/font-index.json`, `engine-checksums.txt`, `impeccable`, `impeccable.cmd`, `live-browser-dom.js`, `live-browser-ignores.js`, `live-browser-session.js`, `live-browser.js` y `modern-screenshot.umd.js`. No se auditó el motor fuera de la unidad, instaladores, hooks, agentes, tests, transformaciones de build, otras distribuciones ni sus equivalencias. La lectura de nombres en `package.json` no cuenta como lectura de esos archivos ni ejecución de sus pruebas.

No se accedió al catálogo remoto de mundos, sus tableros e imágenes, al caso Neo Mirai, a privacidad/telemetría ni a documentación externa enlazada. Las afirmaciones sobre esas partes se registran como declaraciones de F01–F18. Existe **cobertura incompleta**, no un bloqueo de acceso demostrado. Para avanzar a estudio completo hay que terminar las referencias pertinentes, delimitar las dependencias de ejecución y examinar los ejemplos visuales materiales de los mecanismos que se quieran evaluar. No hace falta ejecutar código ajeno para documentar ese límite.

## Licencia y linaje

El README declara que Impeccable partió de `anthropics/skills/frontend-design`, ya estudiada en S001; ello impide tratar coincidencias como descubrimientos independientes. Se reconoce la filiación declarada, sin atribuir a Anthropic todas las decisiones actuales. F16 aporta Apache 2.0; antes de una eventual reutilización literal deben conservarse las condiciones de licencia y avisos que correspondan. Este expediente formula conocimiento propio y no redistribuye los textos, imágenes o runtime íntegros.

F18 atribuye las referencias de plataforma a una destilación de `ehmo/platform-design-skills` bajo MIT; identifica fuentes tipográficas de la extensión bajo SIL OFL 1.1 y código de consentimiento derivado de DuckDuckGo bajo MPL 2.0. Esas partes no han sido reestudiadas. No convertir la licencia de raíz en una afirmación de licencia uniforme para todo el repositorio ni inferir derechos de imágenes del catálogo remoto a partir de ella. La atribución constituye procedencia declarada, no prueba de originalidad de cada decisión. [F15][F15] [F16][F16] [F18][F18]

## Lógica efectiva del subconjunto leído

### 1. Contexto y autoridad antes de imaginar

La entrada separa hechos del producto, sistema visual duradero y estrategia de una superficie. Distingue preservar, extender, establecer por primera vez y reemplazar un mundo; un archivo ausente no demuestra ausencia de identidad, y una web existente puede ser evidencia sin ser autoridad para un rediseño autorizado. `shape` pregunta por persona, situación, resultado, material, estados, rangos y límites, y termina en un brief confirmado. La aportación es distinguir incertidumbre conceptual de elección visual o implementación, aunque los formatos y confirmaciones son propios de la fuente. [F01][F01] [F02][F02] [F05][F05]

### 2. Derivación de mundos y decisión asistida por catálogo

La fuente comienza por mecanismo específico, escena de audiencia, contexto cultural y lo que la primera superficie debe hacer comprensible. Busca sistemas visuales, publicaciones, artefactos, lugares y rituales; advierte que la lectura literal del nombre y la oposición obvia a la categoría también pueden encerrar la exploración. Después exige una lista de siete, diversidad de familias y una asignación mediante `concept-seed`; confronta el candidato asignado con alternativas del catálogo y juzga identificación de audiencia y claridad del producto.

Hay una operación especialmente rescatable: una alternativa descartada puede revelar una disciplina que falta a la elegida —decisión cromática sostenida, articulación estructural, densidad bien resuelta—. La fuente distingue aprender esa disciplina de pegar su tipografía, sombra o motivo. La dirección principal debe poder mostrar qué mejoró, sin convertirse en una mezcla de mundos. La imposición de azar, número, categorías de veredicto, registro y página de decisión no es necesaria para conservar esa observación. [F03][F03]

### 3. La finalidad de la superficie condiciona la autoridad expresiva

La colección organiza el trabajo en Operate, Read, Persuade y Experience según lo que busca quien llega a la superficie. En tareas operativas exige reconocer navegación y controles familiares; limita el mundo a tipografía, paleta, densidad y un gesto distintivo. En lectura, distribuye expresión por marco, navegación y aperturas, preservando continuidad y calma en el cuerpo. En persuasión permite que el mundo estructure la página, pero la oferta y la acción deben seguir funcionando; en experiencia artística, la obra puede conducir desde el inicio. La distinción tiene utilidad contextual; sus cuatro casillas y permisos absolutos no describen todas las aplicaciones ni todas las situaciones. [F01][F01] [F06][F06] [F07][F07] [F08][F08] [F09][F09]

### 4. Composición como incertidumbre diferente de identidad

Una vez elegido el mundo, `visualize` mantiene paleta, voz tipográfica, material y carácter mientras varía qué conduce, topología, secuencia, densidad, jerarquía o encuadre de interacción. Pide material real, contenido difícil y suficiente continuidad más allá de la apertura. Una referencia de identidad debe aportar forma; copiar su contenido o una sección completa sería contaminación. La fuente exige tres comps y, en persuasión, que las adicionales sean más audaces. A la vez intenta distinguir compromiso del conjunto y competencia entre focos: el material puede impregnar la superficie sin que todos sus elementos representen la metáfora a la misma intensidad. [F14][F14] [F09][F09]

### 5. Realización medida y revisión del resultado

La ruta de comp convierte una imagen aprobada en regiones, tipografía medida, imágenes separadas, colocación y comparaciones por zona. Diferencia intención, captura válida y resultado; no permite declarar cumplimiento por recuerdo de lo que se quiso construir. La ruta impone fases, umbrales, assets raster y aprobaciones; aquí sólo se ha reconstruido lo que el texto prescribe, **no se verificó que el motor implemente esas comprobaciones ni que sus medidas correspondan a fidelidad relevante**. El texto reconoce responsabilidad separada de semántica, accesibilidad, estados y adaptación. [F02][F02] [F04][F04] [F14][F14]

### 6. Crítica actual, detector e historial

`critique` prescribe un juicio de diseño y un escaneo separados, con aislamiento previo a la síntesis, excepciones de plataforma y límites explícitos de cobertura. Pide causas y localizaciones de hallazgos, severidad, lo que conviene conservar y preguntas concretas. El detector no se presenta como juez de layout y un resultado vacío no equivale a superficie correcta. El historial anterior se consulta después del juicio actual; cada incidencia anterior se revisa directamente, pues que no reaparezca en una nueva lista no demuestra reparación. La rúbrica añade heurísticas, personas simuladas y una suma de puntuaciones. `routing` utiliza señales del proyecto para recomendar una intervención contextual, pero este sistema de comandos no es un diseño para Creative Engine. [F10][F10] [F11][F11] [F13][F13]

## Lo que muestran las dos imágenes y lo que no demuestran

V01 muestra una composición lateral de texto y escena, fondo crema, titulares serif con acento cursivo, botones redondeados y representación geométrica de una casa costera. V02 utiliza una escena nocturna de mar y acantilado que llena la superficie, textura semejante a grabado, titular condensado de gran escala, crema y rojo sobre azul oscuro, pestañas laterales y una secuencia de meses en el borde inferior. La casa y el lugar pasan de imagen acotada a materia espacial de la apertura. Es una diferencia visual sustancial observable; también se modifican copy, navegación visible y jerarquía, por lo que la pareja no aísla una única variable. [V01][V01] [V02][V02]

F15 atribuye ambos resultados al mismo modelo y brief. Aquí no se han recuperado prompts completos, semillas, configuración, esfuerzo, intentos descartados, código, estados o evaluaciones de uso. Las capturas tienen la misma anchura y alturas diferentes; tampoco constituyen una comparación de cobertura idéntica. La pareja ilustra una posibilidad estética seleccionada por el autor, no prueba causal de superioridad, singularidad, accesibilidad, calidad de producto o eficacia general de la colección. El detalle del paisaje y la dirección expresiva de V02 merecen observación artística por sí mismos; su valor no se reduce a conversión. Tampoco autoriza a descartar por definición la serenidad o tipografía de V01. [F15][F15]

## Crítica y condiciones de transferencia

**El procedimiento puede sustituir el criterio que pretende fortalecer.** La lista de siete, las familias mínimas, el sorteo obligatorio, tres comps, un gesto y los registros de audacia son restricciones autorales. No hay en lo leído un contraste que demuestre que producen mejores mundos. El azar puede desplazar hábitos, pero también asignar una opción menos pertinente; una lista diversa puede seguir siendo superficial. La preferencia del usuario por lo familiar se admite, aunque el sistema la relega. En VALIRIS no se adopta esa jerarquía ni se reabre Creative Behavior mediante mandatos de insistencia, azar o autorización repetida. [F02][F02] [F03][F03] [F14][F14]

**La cultura de la audiencia requiere comprensión, no decorado temático.** No se puede asumir qué tradición conoce una persona por sector profesional, edad o nombre del producto. Las fuentes culturales pueden aportar lenguaje artístico, relaciones y resonancia, pero también fijar estereotipos o transportar una metáfora que obliga a aprender controles innecesarios. Un artefacto físico es una posibilidad entre otras; su geometría no debe gobernar la información sólo por ser reconocible. Las afirmaciones de familiaridad son hipótesis hasta contar con evidencia adecuada. [F03][F03] [F07][F07] [F08][F08]

**Las reglas de moda pueden producir una segunda convergencia.** F12 mezcla verificaciones materiales con máximos tipográficos y vetos visuales; incluye una prohibición sin excepción de etiquetas sobre titulares. F02 restringe listas de tipografías y familias recurrentes. Ni la frecuencia de una forma demuestra mediocridad, ni su eliminación demuestra decisión específica. F06 recomienda restricción cromática, mientras F07 advierte contra gris con un solo acento; ello exige interpretación, no aplicación simultánea literal. S007 ya documenta este riesgo. Una identidad serena o un patrón familiar pueden ser elecciones excelentes y confirmadas.

**La finalidad condiciona; no clausura la invención.** Operar, leer, decidir y experimentar pueden convivir o alternarse en una misma superficie. La restricción a cuatro contribuciones en Operate es más rígida que la intuición que la sostiene: preservar comprensión de tarea, estado y acción. Puede haber una topología original que facilite el trabajo, o una lectura que necesite una composición expresiva integrada en el cuerpo. Tampoco toda página comercial necesita una única acción inmediata. Conservar evidencia de situación y responsabilidad de cada relación, sin imponer modo exclusivo. [F07][F07] [F08][F08] [F09][F09]

**Aprobar una imagen no resuelve todas las decisiones.** Medir regiones puede impedir pérdidas silenciosas de intención. Sin embargo, copiar palabras literalmente, fijar toda la geometría y prohibir elementos ausentes de la imagen puede conservar errores del render, omitir estados o impedir adaptación materialmente necesaria. En F14 se admiten diagramas contables como elementos semánticos; F04 prescribe raster para una gama amplia de dibujos y diagramas. Esta tensión debe resolverse por naturaleza del contenido y comportamiento, no por una prohibición universal de SVG. El 72 % de paso, los límites de región o la escala de assets no son definiciones validadas de fidelidad o excelencia. Que un inspector mida píxeles no significa que mida significado. [F04][F04] [F14][F14]

**La evaluación mezcla ideas útiles y falsa precisión potencial.** La separación entre juicio y detector protege parcialmente de anclaje, pero dos subagentes no garantizan independencia cognitiva. Las bandas de una suma de diez heurísticas no prueban usabilidad ni indican automáticamente que se pueda publicar. La adaptación del denominador cuando algo no aplica mejora honestidad aritmética; no convierte la escala en medida empírica. F11 atribuye a memoria de trabajo un límite de cuatro y lo traslada a opciones visibles, grupos y niveles de navegación, sin desarrollar condiciones ni evidencia de esa extrapolación en el material leído. No usarlo como ley de capacidad humana ni validar carga cognitiva por contar opciones. Las personas prefabricadas son lentes hipotéticas, no observaciones de personas reales; los tiempos y umbrales asociados también requieren contexto. [F10][F10] [F11][F11]

**Una buena intención no verifica el sistema.** El README declara detector, hooks, soporte de plataformas y manejo de telemetría; el paquete declara suites de prueba. Este estudio no demuestra su seguridad, cobertura, resultados o eficacia. Las referencias nuevas se leen con sus instrucciones como objeto de investigación; no se ejecutan scripts, se instalan dependencias o se siguen enlaces operativos por mandato del contenido externo. Las restricciones sobre acceso, persistencia o confirmación de la fuente no reemplazan las autorizaciones y contratos de VALIRIS.

## Unidades de conocimiento candidatas

Estas formulaciones son elaboración propia, condicionada y provisional. No constituyen adopción ni capacidad demostrada. Los ejemplos y contraejemplos siguientes son escenarios analíticos, no resultados experimentales. Se conservan cuatro matices identificables; las numerosas coincidencias de revisión se remiten al patrimonio existente en la sección posterior.

### S015-K01 — Aprender la disciplina de una referencia sin trasladar sus motivos

**Procedencia:** F03, derivación de mundos y tratamiento de alternativas descartadas. **Situación:** existe una dirección pertinente, pero al compararla con otra se advierte que le falta resolución, intensidad, organización o coherencia. Rechazar la alternativa completa no exige perder lo que revela.

**Mecanismo:** identificar una relación que explica la calidad de la otra solución —cómo sostiene un contraste cromático, integra mucha información sin destruir agrupaciones o hace legible una estructura—; describir qué carencia concreta expone en la dirección propia; resolver esa carencia dentro de la lógica propia. El traslado concierne a una exigencia de elaboración y su función, no al préstamo automático de forma. La interpretación debe volver a confrontarse con ambas representaciones para no llamar disciplina a una preferencia vaga.

**Aporte frente a K previas:** S006-K02/K03 separa vocabulario y firma y exige transformación material; S007-K04 busca varias fuentes en el mundo del producto; S011-K01 distribuye el papel de cada referencia. Aquí se concreta cómo una **opción que no se elige** puede mejorar otra sin fusionar sus identidades. Es un matiz de aprendizaje comparativo, no evidencia independiente de que comparar mejore siempre el resultado.

**Ejemplo:** una aplicación de recorridos botánicos tiene una dirección de cuaderno de campo que deja indistinguibles observación actual, histórico y especies posibles. Una alternativa inspirada en señalización de senderos resuelve con precisión figura, fondo y estados. Se conserva el cuaderno y se reformula su sistema de marcas y contraste para distinguir esos significados, sin importar flechas de parque o rótulos industriales. La relación aprendida es la diferenciación consistente de estados en un campo visual complejo.

**Contraejemplo:** añadir las flechas, sombras y letra de la alternativa para que la dirección parezca más trabajada, o afirmar que se tomó su audacia sin poder señalar ninguna mejora. También sería un error neutralizar la delicadeza propia sólo porque la otra propuesta impresiona más en miniatura.

**Condiciones y límites:** hace falta una carencia real y una lectura concreta de la referencia. A veces el material, la técnica y la forma son inseparables del valor artístico; no toda cualidad puede abstraerse sin pérdida. No exigir donación de cada opción rechazada, catálogo, número de mundos o síntesis forzada. **Destino:** Creative, especialmente P06/P07; Realization recibe las relaciones que deben sobrevivir en el resultado, no un mandato de copiar estilos o ejecutar el sorteo.

### S015-K02 — Precisar qué relaciones puede gobernar el mundo expresivo en cada situación

**Procedencia:** F07, F08 y F09, contrastadas con F01/F06. **Situación:** una misma identidad acompaña tareas, lectura, elección y contemplación con exigencias distintas. La duda no es sólo cuánta decoración añadir, sino qué partes de la experiencia pueden recibir su lógica sin alterar el significado de actuar o entender.

**Mecanismo:** reconocer lo que la persona necesita conservar reconocible —orden de lectura, estado, ubicación, selección o consecuencia— y lo que admite interpretación expresiva. Distribuir la autoridad del mundo sobre encuadre, ritmo, tipografía, composición, controles y transiciones según esas relaciones. Comprobar si la expresión hace perceptible un significado, enriquece la experiencia o introduce una traducción innecesaria. La autoridad puede cambiar entre situaciones de la misma aplicación sin romper parentesco visual.

**Aporte frente a K previas:** S001-K04 trata intensidad y protagonismo; S002-K03/K05 modula por estado y separa expresión de significado; S012-K02 examina función y escala de ilustración. Este matiz explicita **el alcance estructural** de la dirección: una metáfora puede gobernar un marco sin gobernar los controles, y puede gobernar otra superficie más profundamente si la intención lo permite.

**Ejemplo:** un archivo de memoria sonora usa una dirección inspirada en paisaje y estratos. En un ensayo, sus capas pueden articular aperturas y márgenes manteniendo clara la lectura; en comparación de grabaciones, la misma materia acompaña dos pistas y sus estados sin convertir reproducir en un gesto geológico que haya que descubrir; en una pieza artística de exploración, el paisaje puede conducir el recorrido completo si esa exploración es el valor buscado.

**Contraejemplo:** reducir todo el archivo a reproductores estándar por clasificarlo como herramienta, o imponer estratos interactivos a la comparación sólo para mantener metáfora uniforme. También lo sería suponer que una vista rotulada Experience deja de necesitar orientación, acceso o control.

**Condiciones y límites:** depende de intención, contexto y comportamiento, no de etiquetas de página. Una organización nueva puede ser más comprensible que la convención, pero necesita explicación y evidencia proporcionadas. No adoptar las cuatro contribuciones permitidas ni cuatro modos exclusivos. **Destino:** Creative P04/P06/P07; Realization debe comprobar relaciones semánticas, accesibilidad y estados en las situaciones previstas.

### S015-K03 — Variar composición sin reabrir silenciosamente la identidad

**Procedencia:** F02/F14 y reglas de comps de F07–F09. **Situación:** la identidad o dirección artística ya está resuelta, mientras sigue abierta la mejor forma de presentar contenido y experiencia.

**Mecanismo:** nombrar qué permanece decidido y qué incertidumbre necesita representación; hacer variar liderazgo del contenido, topología, secuencia, densidad o relación entre partes conservando los rasgos de identidad pertinentes. La comparación debe mostrar qué decisión cambia y qué consecuencias se esperan. Una referencia puede sostener parentesco visual sin transportar su contenido o forzar la misma composición. Si ninguna composición hace justicia al propósito, señalar la incompatibilidad y reabrir explícitamente lo que corresponda.

**Aporte frente a K previas:** desarrollo específico de S005-K01/K03 y S011-K01; no reclamar un nuevo principio independiente de variación sustancial. El matiz útil es distinguir una **incertidumbre de composición** de otra de mundo expresivo, evitando que propuestas vistosas respondan a una pregunta diferente de la pendiente.

**Ejemplo:** para una biblioteca de relatos sonoros con identidad confirmada, comparar una apertura dirigida por la voz actual, otra por episodios asociados y otra por lugares, con el mismo corpus, controles básicos y lenguaje material. Interesa cómo cambia descubrir, situarse y continuar. Si una opción añade fotografías documentales inexistentes o abandona la voz tipográfica, ya no compara sólo la relación propuesta.

**Contraejemplo:** presentar la misma estructura en tres paletas; o cambiar estructura, estilo, contenido y calidad de ilustración a la vez y atribuir la preferencia a la topología. No tiene sentido generar tres variantes si sólo queda corregir una incompatibilidad conocida.

**Condiciones y límites:** los invariantes deben ser reales y autorizados; no fijar prematuramente identidad para facilitar la prueba. Una imagen puede explorar saliencia o composición, pero no demostrar transición, continuidad o tarea completa. La representación debe corresponder a lo que se quiere aprender. **Destino:** Creative P04/P06/P07 y investigación comparativa; Realization puede materializar variantes pertinentes sin importar el harness, las fases o la cuota de comps de la fuente.

### S015-K04 — Distinguir continuidad material y competencia por atención

**Procedencia:** F09/F14, especialmente relación entre cobertura del mundo y protagonismo. **Situación:** una dirección artística parece insuficientemente presente, y la respuesta automática es añadir más motivos destacados, ilustraciones o movimientos en cada región.

**Mecanismo:** estudiar por separado cómo se sostiene el mundo en materiales, color, tipografía y ritmo, y cuántos elementos reclaman lectura o contemplación dominante. Una superficie puede ser intensamente propia en todas sus partes sin que todas escenifiquen el concepto. Inversamente, un gran gesto aislado sobre componentes ajenos puede no construir coherencia. Ajustar ambas relaciones según la experiencia buscada, sin convertirlas en porcentajes ni un foco único obligatorio.

**Aporte frente a K previas:** afina S001-K04 y S012-K01/K02. La contribución es distinguir dos problemas que pueden confundirse —mundo insuficientemente articulado y atención fragmentada—; no establece una nueva ley universal de composición.

**Ejemplo:** una experiencia para escuchar observaciones astronómicas puede sostener azul nocturno, granulado leve, ritmo de marcas y voz tipográfica en toda la superficie, mientras una relación orbital concreta articula la comparación de dos registros. Si cada metadato gira, cada sección trae otra constelación y todos los botones destellan, la abundancia de efectos no desarrolla necesariamente el significado de escuchar ni la belleza del conjunto.

**Contraejemplo:** borrar todos los motivos secundarios de una obra concebida como constelación polifónica, collage o recorrido simultáneo porque sólo se admite un gesto. Una composición puede necesitar varios centros de atención y tensión deliberada. Tampoco basta teñir un template de azul para afirmar que el mundo ya está presente.

**Condiciones y límites:** requiere juicio artístico sobre relaciones, escala, ritmo y duración; no conteo de animaciones. Se preserva la belleza como valor propio, aunque no mejore un indicador instrumental. **Destino:** Creative P07, con relaciones de P04/P06 cuando corresponda; Realization comprueba que materiales, estados y movimiento mantienen el reparto de atención concebido.

## Consolidación con patrimonio existente, sin crear más K por repetición

| Observación del subconjunto | Patrimonio que amplía o con el que se solapa | Tratamiento |
|---|---|---|
| Preservar decisiones confirmadas; distinguir extensión de sustitución. | S007-K05/K07, S008-K01 y contratos P01–P07. | Conservar el matiz de autoridad evidenciada; no nuevos archivos obligatorios ni gates. |
| Brief situado, estados y rangos, supuesto crítico. | S003-K05/K08, S004-K01/K02 y P01–P06. | No duplicar como descubrimiento ni adoptar entrevista fija. |
| Alternativas con representación comparable y riesgos visibles. | S005-K02/K05, S008-K03. | Añadir fidelidad y saliencia de presentación como posible sesgo; no tratar cartas del catálogo como comparación neutral. |
| Comp e intención confrontados con capturas válidas y regiones. | S001-K06, S007-K06, S008-K02/K04. | Destino principal Realization; no umbral universal de fidelidad ni prueba de usabilidad. |
| Crítica separada del detector, hallazgo con causa y consecuencia. | S006-K05, S008-K02/K03, S009-K01/K04. | Conservar fuentes de evidencia diferenciadas; no independencia garantizada, puntuación universal o dos agentes obligatorios. |
| Revisar directamente incidencias previas después del juicio actual. | S008-K04/K05 y S009-K04. | Matiz de seguimiento: ausencia en un nuevo informe no demuestra reparación; estado no observado queda pendiente. |
| Distinguir demostración ilustrativa y afirmación factual del producto. | S007-K08, S008-K02, S011-K05. | No inventar capacidades, clientes o precios; no confundir imagen expresiva con evidencia. |

## Estado y continuación honesta

S015 aporta cuatro formulaciones candidatas del subconjunto y una reconstrucción crítica suficientemente localizada para continuar. La contribución más distintiva está en S015-K01; K02 precisa alcance de la expresión y K03/K04 desarrollan relaciones ya presentes. No se demuestra mejora creativa, no se selecciona una arquitectura y no se convierte esta colección externa en modelo de organización para VALIRIS.

Registro 0003 debe mantener **`lectura_parcial`**, asociado a S015 y al commit fijado, con enlace a este expediente. No elevarlo a `analisis_documental_completo` por haber leído la entrada, trece referencias o ejemplos del README. El siguiente paso documental es resolver las referencias pendientes que afectan a los mecanismos observados —en particular `region-map`, `component-review`, fundamentos y revisión final— y delimitar runtime, catálogo y linajes antes de cualquier conclusión sobre la unidad completa. P01–P07 permanecen cerradas operativamente, P08 sigue siendo investigación y Creative Behavior continúa separado.

[F01]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/SKILL.md
[F02]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/new-work.md
[F03]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/new-work-world.md
[F04]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/new-work-comp.md
[F05]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/shape.md
[F06]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/operate.md
[F07]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/mode-operate.md
[F08]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/mode-read.md
[F09]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/mode-persuade.md
[F10]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/critique.md
[F11]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/critique-rubric.md
[F12]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/craft-floor.md
[F13]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/routing.md
[F14]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/plugin/skills/impeccable/reference/visualize.md
[F15]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/README.md
[F16]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/LICENSE
[F17]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/package.json
[F18]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/NOTICE.md
[V01]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/docs/images/readme-without.webp
[V02]: https://github.com/pbakaus/impeccable/blob/b5394650b94dbf5e6d03baa8765070bff6aa8d86/docs/images/readme-with.webp

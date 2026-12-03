# Composición, espacio y tipografía: construir relaciones precisas

## Contenido

- [Elegir el trabajo de la composición](#elegir-el-trabajo-de-la-composición)
- [Construir una jerarquía material](#construir-una-jerarquía-material)
- [Anclar, espaciar y corregir ópticamente](#anclar-espaciar-y-corregir-ópticamente)
- [Componer tipografía real](#componer-tipografía-real)
- [Resolver cambios de contenido y carga](#resolver-cambios-de-contenido-y-carga)
- [Comparar y perfeccionar sin homogeneizar](#comparar-y-perfeccionar-sin-homogeneizar)

Este recurso desarrolla RE-M01, M02, M05 y M06, con RE-C01/C02 y RE-E02/E03. La fuente aplicada es el capítulo 01 de Misión 1, recuperable en el [índice común](../../../shared/heritage-index.md). Las recetas son construcciones de oficio de Misión 2. Sus números son puntos de partida explícitos para un material concreto, no leyes ni resultados experimentales; la evidencia de realizaciones vive fuera de esta referencia.

## Elegir el trabajo de la composición

Componer significa establecer relaciones materiales que producen una forma de mirar y actuar. Antes de decidir cuadrícula, reconocer el trabajo que la superficie debe permitir. No extraer la estructura de un kit por disponibilidad.

| Actividad o cualidad | Relación que necesita la composición | Decisión de oficio posible | Condición que cambia la solución |
|---|---|---|---|
| Leer un argumento largo | Continuidad del renglón y distinción entre voz principal, cita y nota | Medida contenida, bloques reconocibles, diferencias de ritmo entre voces | Un poema, escritura multicolumna o archivo con varias voces puede requerir otra topología. |
| Comparar cantidades | Correspondencia estable entre objeto, valor, unidad y denominador | Ejes y alineaciones comunes; cifras que no bailen al actualizar | Magnitudes de diferente unidad no se vuelven comparables por alinear números. |
| Sentir la fuerza de un acontecimiento editorial | Desproporción, tensión, contraste o simultaneidad decididos | Titular como masa, imagen recortada con propósito, anotación más tenue pero legible | Una acción urgente no debe perderse dentro de esa tensión. |
| Operar un instrumento denso | Grupos estables, relación control/objeto, estados discriminables | Compactar dentro de familias, separar familias y conservar referentes | Los grupos pueden requerir continuidad espacial y no admitir apilado. |
| Contemplar una obra | Intervalos, escala, profundidad o demora que constituyen la experiencia | Conservar campo y silencios; distribuir controles sin competir con el material | Si el espacio vacío solo apareció por un contenedor mal dimensionado, no es automáticamente una virtud. |

No imponer un único foco. En una comparación dos términos pueden tener peso equivalente; una composición polifónica puede sostener varios centros con relaciones precisas. Tampoco confundir claridad con uniformidad: una diferencia incómoda puede ser parte de la dirección, mientras la identidad del referente y la consecuencia práctica necesitan precisión.

## Construir una jerarquía material

### Asignar canales de énfasis

Examinar cada diferencia relevante en tamaño, peso, color, posición, borde, superficie y separación. Una jerarquía útil no exige cambiar todos los canales a la vez. A menudo conviene que un canal establezca el nivel y otro el papel: tamaño para voz editorial, posición y estilo para anotación, color para selección. Así un estado no necesita competir con el título.

Ante una pantalla donde todo reclama atención, localizar cuáles señales son redundantes. Si cada tarjeta tiene acento de color, sombra y encabezado grande, retirar solo la sombra puede no cambiar la competencia; la causa puede ser la equivalencia de masas. Reducir intensidad en contenido secundario preservando legibilidad; no volver grises los datos necesarios para decidir.

**Construcción localizada.** Un programa cultural presenta título, fecha, lugar, descripción y acción. Para dar presencia al evento sin perder la operación:

1. Componer título y fotografía como una región compartida; la fecha necesita proximidad suficiente para nombrar ese evento.
2. Separar descripción de los datos de visita mediante ritmo, no necesariamente otra caja.
3. Reservar un lugar estable para la acción. Puede ser pequeña respecto del título si su contraste local y formulación permiten reconocerla.
4. Probar un título corto y otro largo. Si el título largo expulsa la fecha de su región, corregir la estructura o distribución; no truncar de inmediato el nombre.

Esto es una posible realización de ese encargo. Una cartelera que compara muchos eventos puede necesitar igualar masas entre filas; la desproporción de una portada no se extiende automáticamente al índice.

### Convertir una sensación en intervención

| Síntoma | Pregunta discriminante | Intervención material | Riesgo que revisar |
|---|---|---|---|
| «No tiene fuerza» | ¿Falta masa del sujeto o hay demasiada competencia? | Aumentar área del sujeto o reducir intensidad de vecinos según la causa | Escala mayor puede destruir el intervalo que daba tensión. |
| «Está desordenado» | ¿Varían ejes sin función, o la topología exige varias regiones? | Hacer coincidir anclajes relacionados; conservar excepciones expresivas | La alineación total puede borrar relaciones diagonales intencionales. |
| «Parece una plantilla» | ¿La proporción y el activo son intercambiables o se repite el mismo gesto en todo? | Desarrollar una relación propia entre contenido, marco y voz; variar protagonismo por situación | Cambiar solo el color conserva la causa. Añadir decoración puede ocultarla. |
| «Demasiado vacío» | ¿El intervalo produce sentido o separa cosas que deben entenderse juntas? | Acercar unidades relacionadas o aumentar presencia del material | Llenar huecos puede eliminar silencio valioso. |
| «Demasiado denso» | ¿Sobra información o faltan grupos y ejes estables? | Reagrupar y regular lectura antes de ocultar datos | Ocultar términos de comparación aumenta trabajo de memoria. |

## Anclar, espaciar y corregir ópticamente

### Dar función al espacio

Nombrar los intervalos por relación: etiqueta/control, párrafo/párrafo, objeto/hermano, sección/sección, campo/borde. Un token puede servir a varias relaciones solo si las condiciones son comparables. No reutilizar un `space-4` como argumento de por qué dos elementos deben estar separados.

Como ensayo, hacer perceptiblemente menor el intervalo interior de un conjunto que el intervalo entre conjuntos. No fijar una proporción universal: el peso de los elementos, sus bordes y la densidad cambian la agrupación. Si una tarjeta ya tiene región común fuerte, no necesita la misma separación que una lista sin marcos. Comprobar la pertenencia con el contenido efectivo, incluidos saltos de línea.

```css
/* Ejemplo: relación explícita entre título, explicación y grupo siguiente. */
.field { display: grid; gap: .45rem; }
.field + .field { margin-block-start: 1.5rem; }
.field__label { font-weight: 650; }
.field__help { margin: 0; max-inline-size: 58ch; }
```

Si la ayuda pertenece visualmente al siguiente campo, intervenir en `gap` y `margin-block-start` por separado. Evitar reglas genéricas que añadan margen a todos los párrafos y destruyan la relación interna.

### Elegir retícula sin convertirla en dogma

En una retícula, decidir qué alineaciones tienen significado: inicio de texto, imágenes, columnas cuantitativas, acciones repetidas. Mantenerlas cuando el contenido varía. Una excepción puede cruzar la retícula para establecer una relación específica. Conservar su anclaje y condición, para que no dependa de offsets accidentales.

```css
.edition {
  display: grid;
  grid-template-columns: minmax(0, .9fr) minmax(0, 1.1fr);
  column-gap: clamp(1.25rem, 3vw, 3.5rem);
  align-items: start;
}
.edition__title { margin: 0; }
.edition__figure { margin: 0; min-inline-size: 0; }
```

La relación `.9fr/1.1fr` es una composición de prueba, no una recomendación para cualquier página. Si el título necesita una masa más extensa, modificar esa relación. Si la imagen necesita una relación de aspecto que revele la acción, conservar ese encuadre aunque el borde inferior no coincida con el texto. Alinear todo por la altura de una captura puede forzar un recorte sin fundamento.

### Separar geometrías

Antes de afinar un icono tipográfico, comprobar que el glifo existe en la fuente realmente aplicada. Un cuadrado de sustitución no se corrige con interletraje; un emoji puede cambiar dibujo, color y caja entre entornos. Cuando la silueta constituye una decisión de dirección artística, realizarla con SVG o CSS y conservar su nombre en el control semántico. Esta solución es adecuada para un dibujo propio; no convertir el texto de lectura en contornos ni perder copia, traducción o selección. Observar después el contorno efectivo y el foco al tamaño de uso. La cobertura de fuentes forma parte de la realización, aunque una máquina de desarrollo mostrara el signo esperado.

Un botón puede tener una región de acción amplia y un dibujo pequeño. Centrar primero el contenedor. Examinar después la masa visible del icono y ajustar únicamente su dibujo si lo requiere. Mantener la indicación de foco alrededor del referente operable.

```css
.icon-button {
  inline-size: 2.75rem;
  block-size: 2.75rem;
  display: inline-grid;
  place-items: center;
  position: relative;
}
.icon-button__drawing { inline-size: 1.1rem; block-size: 1.1rem; }
.icon-button[data-glyph="play"] .icon-button__drawing {
  translate: .06em 0; /* Ajuste candidato: observar el icono concreto. */
}
```

La medida del ejemplo no establece conformidad por sí sola ni un mínimo para todas las plataformas. Comprobar la distancia respecto de acciones vecinas y las modalidades previstas. Si el dibujo representa una coordenada, no desplazarlo: ampliar el área de selección separadamente o ofrecer otra vía de ajuste.

Para un título con comilla inicial, puede ensayarse una sangría del signo en una anchura delimitada. No aplicar un margen negativo genérico que corte el signo al ampliar ni manipular cada glifo con spans. Si la corrección óptica depende de una fuente y una frase, conservar esa condición; el cambio de contenido puede invalidarla.

## Componer tipografía real

### Seleccionar por muestra de uso

Preparar una muestra del propio producto: título con acentos, párrafo largo, nombres, precio, fecha, controles, una cadena difícil y las escrituras pertinentes. Comprobar:

- Repertorio: signos, acentos, números y lenguas efectivamente disponibles.
- Diferenciación: `I/l/1`, `O/0` o signos relevantes cuando su confusión afecta la tarea.
- Pesos: qué archivos o rangos existen; si el navegador simula un peso no cargado.
- Textura: relación de altura visible, apertura, ancho y densidad al tamaño de uso.
- Carga: cómo cambia la composición antes y después de la fuente.

No necesita un espécimen exhaustivo para corregir una etiqueta, pero sí evitar elegir una fuente por un pangrama irrelevante. Una dirección con varias voces puede justificar varias familias. Darles una relación concreta: parentesco por proporción, contraste por estructura o coexistencia editorial deliberada; no una cuota fija.

### Ajustar tamaño, medida y ritmo conjuntamente

Para un cuerpo de lectura, ensayar la medida con el contenido real. `max-inline-size: 64ch` produce un ancho ligado al cero de la fuente; no garantiza 64 caracteres por renglón. Si la lectura pierde el retorno, reducir medida o aumentar interlineado según el material. Si el párrafo se fragmenta en frases cortísimas, ampliar medida o revisar tamaño. No diagnosticarlo solamente como problema de serif/sans.

```css
.reading {
  max-inline-size: 66ch;
  font-size: 1.125rem;
  line-height: 1.55;
}
.reading p { margin-block: 0 1.05em; }
.reading blockquote {
  margin-inline: 1.25em 0;
  padding-inline-start: 1em;
  border-inline-start: .12em solid currentColor;
}
```

Estos valores componen una hipótesis de lectura, no una plantilla artística. Una cita puede requerir otra voz y no una barra. Conservar acceso al texto cuando el usuario amplíe o cambie espaciado: evitar alturas cerradas, `nowrap` amplio y recortes de contenedor.

Para escala fluida, `clamp` limita una expresión entre mínimo y máximo. La componente `rem` conserva relación con preferencias de texto; una fórmula basada solo en viewport puede responder mal a ampliación. El rango no sustituye pruebas.

```css
.headline {
  font-size: clamp(2.8rem, 1.2rem + 5.2vw, 7rem);
  line-height: .96;
  letter-spacing: -.025em;
  max-inline-size: 12ch;
  margin: 0;
}
```

La compacidad solo es aceptable si el dibujo, las tildes y los saltos la sostienen. Comparar un titular de varias líneas; los valores que producen una masa hermosa en una palabra pueden colisionar en tres líneas. No imponer tracking negativo a un cuerpo ni a escrituras que requieren otra construcción.

### Microtipografía con significado

| Decisión | Cuándo aporta | Excepción o fallo que evitar |
|---|---|---|
| `font-variant-numeric: tabular-nums` | Columnas de cantidades o cifras que actualizan | La fuente puede no aportar esas cifras; observar. No hace comparables unidades diferentes. |
| `font-variant-numeric: lining-nums` | Alineación de cifras con mayúsculas o interfaz donde convenga | Las cifras de caja baja pueden pertenecer a la voz de lectura adoptada. |
| `font-kerning: normal` | Parejas tipográficas con tablas adecuadas | No corrige automáticamente toda pareja ni equivale al algoritmo óptico de software editorial. |
| `font-optical-sizing: auto` | Fuentes con eje óptico pertinente | No existe efecto si no hay eje o soporte efectivo. Inspeccionar fuente y render. |
| Espacio no separable entre cifra y unidad | Una línea partida separaría el valor de su unidad | Un bloque largo sin cortes puede producir overflow; limitar la unión al conjunto necesario. |
| `hyphens: auto` con `lang` correcto | Texto que se beneficia de partición y dispone de diccionario | Nombre propio, código o denominación legal puede requerir otra política. |
| `overflow-wrap: anywhere` | Identificadores o URL sin cortes en regiones estrechas | No reemplaza una composición tipográfica cuidada de títulos. |

Separar signo, texto y dibujo. No convertir texto en una imagen para conseguir un espaciado que el documento puede resolver, salvo que su condición de obra lo justifique y se conserve una alternativa pertinente. No sustituir el signo menos por un guion sin examinar su significado y copia.

### Cantidades y texto en la misma superficie

```css
.amount-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) max-content;
  align-items: baseline;
  column-gap: 1rem;
  padding-block: .7rem;
  border-block-end: 1px solid var(--rule);
}
.amount-row__value {
  font-variant-numeric: tabular-nums lining-nums;
  white-space: nowrap;
  text-align: end;
}
```

Usar HTML de tabla cuando las relaciones sean tabulares; esta receta de layout no decide la semántica. Si un importe legítimo ya no cabe, resolver superficie, abreviación reversible o vista de detalle según la tarea. No recortar dígitos ni mostrar menor precisión sin señalizar el cambio.

## Resolver cambios de contenido y carga

### Un título largo rompe la portada

Inspeccionar la causa antes de reducirlo:

1. Si una columna tiene un mínimo implícito, permitir su encogimiento con `minmax(0, …)` y `min-inline-size: 0`.
2. Si el título depende de un alto fijo, permitir crecimiento y trasladar el anclaje del contenido siguiente al flujo.
3. Si la medida produce un remate débil, ajustar ancho de la región, rango de tamaño o corte editorial autorizado.
4. Si el contenido es incorrecto, corregirlo con base; no reescribir un nombre propio para salvar layout.

No hacer los cuatro cambios a la vez si se pretende discriminar la causa. Conservar una captura y el texto que la reproduce cuando el problema sea relevante para futuras variaciones.

### La fuente desplaza la composición

Comparar fuente efectiva y sustituta en el mismo texto y contenedor. Medir saltos, altura y posición de acciones, además del tiempo de carga. Revisar la declaración de familia y peso, el archivo que llegó, la estrategia de `font-display` y el número de variantes. Servir menos archivos puede ser pertinente; eliminar el peso que construye el contraste artístico puede no serlo.

Cuando se calibran métricas de una sustituta mediante descriptores de `@font-face`, hacerlo con los archivos reales y documentación de la versión objetivo; no copiar porcentajes de otra pareja. Reservar alturas solo donde el contenido tiene una geometría legítimamente conocida. Una caja rígida que esconde texto evita un desplazamiento visible a costa de una pérdida mayor.

### Texto ampliado y espaciado

Probar crecimiento del texto con los contenedores que lo rodean. La prueba WCAG de espaciado permite que el usuario imponga valores concretos; no exige usarlos como diseño inicial. Identificar dónde se produce pérdida: controles con alto fijo, barras con `nowrap`, etiquetas posicionadas encima de texto o recorte heredado. Reparar la restricción causal y volver a mirar el carácter del conjunto. La conformidad requiere su alcance propio, no solo este ejemplo.

## Comparar y perfeccionar sin homogeneizar

Comparar una corrección con el mismo contenido y estado. Para juzgar topología, conservar activos y calidad de acabado equivalentes. Para escoger una dirección artística completa, permitir cambios acoplados y declarar que se compara un conjunto. Un cambio atractivo no acredita que una sola propiedad lo causó.

Observar a la distancia pertinente: conjunto para masas, tamaño de uso para lectura y detalle para encuentros. Una miniatura puede revelar una masa débil y ocultar un cuerpo ilegible. Un recorte ampliado puede exagerar una imperfección que no afecta al uso. La evaluación vuelve siempre a la relación que motivó el cambio.

La precisión puede aumentar la exuberancia: un titular más compacto y un encuadre más abrupto pueden fortalecer un mundo intenso. En otro encargo, una pausa más amplia puede hacer legible el silencio. Conservar la dirección no obliga a repetir todos sus gestos en cada superficie. Cerrar cuando la intervención resuelve la relación y preserva la virtud, con evidencia suficiente para ese alcance.

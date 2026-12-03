# Color, imagen y materia: hacer visible una dirección

## Contenido

- [Dar papeles al color](#dar-papeles-al-color)
- [Resolver contraste compuesto](#resolver-contraste-compuesto)
- [Componer profundidad y textura](#componer-profundidad-y-textura)
- [Elegir imagen, marco y recorte](#elegir-imagen-marco-y-recorte)
- [Desarrollar una familia con variación](#desarrollar-una-familia-con-variación)
- [Trabajar una cualidad sensible hasta hacerla concreta](#trabajar-una-cualidad-sensible-hasta-hacerla-concreta)
- [Conservar procedencia y alcance del juicio](#conservar-procedencia-y-alcance-del-juicio)

Desarrollo de RE-M03–M07, RE-C01/C02 y RE-E01/E02/E03/E06 a partir del capítulo aplicado 01 de Misión 1. Recuperar esos antecedentes y sus límites en el [índice común](../../../shared/heritage-index.md). Los casos aquí construidos son mecanismos de oficio; no se presentan como obras ejecutadas ni experimentos.

## Dar papeles al color

Diseñar primero relaciones entre campo, figura, acento, estado y dato. Un nombre técnico como `primary` no explica su función material. Elegir tokens que permitan preservar una intención al cambiar implementación: tinta principal sobre papel, señal activa sobre plano de trabajo, borde de separación entre capas. No imponer esos nombres a un proyecto que ya tiene un sistema significativo.

Una paleta necesita examinarse en proporciones y tamaños reales. Un rojo que ocupa un pequeño punto tiene otra presencia que un campo de media pantalla. Una línea fina puede debilitarse aunque una muestra grande del mismo color parezca intensa. Componer las áreas relativas antes de afirmar que la pareja funciona.

| Papel | Cómo realizarlo | Qué no debe deducirse |
|---|---|---|
| Campo expresivo | Dar continuidad y atmósfera a regiones, incluyendo variación deliberada | Que un campo debe ser neutro para permitir trabajo preciso. |
| Figura principal | Crear contraste local por luminosidad, matiz, forma o material | Que el elemento con mayor ratio es siempre el protagonista adecuado. |
| Acento de identidad | Reservar una forma de intensidad o una relación reconocible | Que deba ocupar un porcentaje fijo de todas las superficies. |
| Estado operacional | Combinar color con nombre, icono, forma o posición suficiente | Que un color llamado «éxito» prueba que ocurrió la operación. |
| Categoría de datos | Mantener correspondencia consistente y acceso a la etiqueta | Que distancia entre matices representa una distancia numérica. |

Evitar colisiones de significado. Si naranja identifica una categoría y también una advertencia, separar forma, ubicación o tratamiento de la advertencia. No hace falta prohibir todo uso múltiple de un matiz: el problema es que el contexto no permita distinguir los papeles.

Para temas claro y oscuro, recomponer relaciones. Invertir valores puede hacer que una sombra parezca luz o que el acento absorba toda la atención. Probar texto, bordes, imágenes, estados y capas en cada tema que se vaya a entregar. No anunciar un tema no observado por el solo hecho de tener variables duplicadas.

## Resolver contraste compuesto

### Medir lo que llega al render

Un token opaco no representa todos sus usos. Transparencia, mezcla, textura, imagen, filtros y estado pueden cambiar los colores adyacentes. Calcular o muestrear el resultado pertinente y examinar después la lectura en el render. No medir el antialiasing de un borde de glifo como si fuera el color declarado de toda la letra, ni elegir un píxel favorable del fondo variable.

Para colores sRGB opacos, la luminancia relativa usada en el cálculo WCAG se obtiene linealizando cada canal normalizado: `c/12.92` cuando `c ≤ 0.04045`, y `((c + 0.055)/1.055)^2.4` en otro caso. La luminancia es `0.2126R + 0.7152G + 0.0722B`; el ratio es `(L_mayor + .05)/(L_menor + .05)`. Ese cálculo no declara conformidad completa, no juzga belleza y no cubre automáticamente capas o espacios cromáticos distintos.

La referencia normativa de Misión 1 conserva 4,5:1 para texto AA ordinario y 3:1 para texto grande, con excepciones. El criterio no textual de 3:1 se refiere a información visual necesaria para reconocer componentes, estados y gráficos pertinentes; no exige bordes en cada caja. Verificar versión y alcance cuando el proyecto reclame conformidad normativa. En texto fino o pequeño, un ratio nominal suficiente puede seguir necesitando más presencia.

### Resolver texto sobre imagen sin borrar la imagen

Determinar qué región debe leerse y qué parte de la imagen es irreemplazable. Comparar intervenciones con distintas pérdidas:

| Intervención | Cuándo conviene | Pérdida o condición |
|---|---|---|
| Cambiar encuadre o posición del texto | Hay una región de baja variación y se conserva el sujeto | Puede romper la relación adoptada entre título y figura. |
| Introducir un campo local | La identidad admite un plano tipográfico reconocible | Puede separar texto e imagen donde se buscaba fusión. |
| Aplicar un gradiente localizado | La variación de fondo es previsible y permite mantener material | Su eficacia puede depender de anchura, recorte o fotograma. |
| Cambiar voz, peso o tamaño | El texto necesita más presencia sin perder su papel | Puede alterar jerarquía o volver agresivo un tono delicado. |
| Oscurecer toda la imagen | Su información soporta esa transformación y el efecto pertenece al lenguaje | Puede borrar color, detalle o acontecimiento que justificaba el activo. |

```css
/* Ejemplo de plano local. Su color debe comprobarse contra el fondo efectivo. */
.image-caption {
  color: #fff9ec;
  background: #22231f;
  padding: .8rem 1rem;
  max-inline-size: 32ch;
}
```

Una superficie opaca hace explícito el par, pero su pertinencia artística sigue necesitando juicio. Si se usa transparencia, comprobar su mezcla en todas las regiones relevantes. Un fondo de vídeo exige observación temporal o una estrategia que mantenga contraste independientemente de los fotogramas; una captura del fotograma oscuro no resuelve los claros.

### Preservar intensidad sin sacrificar lectura

No retirar saturación por reflejo. Un campo lima intenso puede requerir tinta oscura; no concluir que necesita convertirse en gris porque el blanco falla. Separar luminosidad del fondo, espesor del texto y área relativa del acento. Un mismo matiz puede permanecer en el mundo expresivo con otra relación de luminancias.

Si una indicación secundaria es necesaria, reducir su peso jerárquico mediante tamaño adecuado, ubicación o separación, conservando lectura. Bajar opacidad por debajo de lo legible no produce una jerarquía conseguida.

## Componer profundidad y textura

### Construir planos con consecuencias

Determinar qué relación requiere profundidad: una herramienta flotante sobre un lienzo, una ficha que tapa el contexto, una imagen que emerge del campo o un acontecimiento puramente artístico. Elegir oclusión, borde, desenfoque y sombra coherentes con esa relación.

En una interfaz plana, usar espacio y color puede ser más fiel que añadir sombras. En una escena material, retirar toda profundidad puede empobrecer el lenguaje. La decisión responde al encargo. No sumar sombras porque varios componentes tengan el mismo token disponible.

Para una capa elevada, separar tres problemas:

1. **Separación:** debe distinguirse del fondo. Un borde o cambio de superficie puede resolverlo mejor que una sombra difusa sobre fondo complejo.
2. **Jerarquía de planos:** debe entenderse qué tapa a qué y qué sigue disponible. El `z-index` no decide semántica modal ni captura de foco.
3. **Carácter:** distancia aparente, nitidez y dirección de luz deben pertenecer al mundo elegido.

```css
.floating-tool {
  background: var(--tool-surface);
  border: 1px solid var(--tool-edge);
  box-shadow: 0 .4rem 1rem rgb(0 0 0 / .16);
}
```

El ejemplo expresa un plano; no prescribe un estilo. Si produce suciedad, separar contraste de borde, color de sombra, radio y distancia antes de reducir todo a «menos sombra». Si el defecto aparece durante desplazamiento, comprobar composición y pintura con ingeniería; la captura no explica por sí sola el coste.

### Tratar textura por frecuencia y escala

Una textura tiene tamaño de rasgo, contraste, dirección y repetición. Verla al tamaño de salida y en combinación con letras e imágenes. Al reducirse, una trama puede formar interferencias o desaparecer; al ampliarse, puede revelar repetición que antes no importaba. Reconsiderar el activo o su escala, no solo su opacidad.

Colocar textura en una capa decorativa separada cuando así sea su función. Evitar que intercepte eventos, oculte foco o cambie la semántica. Si se genera mediante CSS, su simplicidad técnica no acredita su adecuación estética. Si requiere una imagen, conservar su origen y tamaño de uso.

```css
.textured-region { position: relative; isolation: isolate; }
.textured-region::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: -1;
  pointer-events: none;
  background: var(--surface-texture);
  opacity: var(--texture-strength, .12);
}
```

Verificar la combinación real: el orden de capas y el fondo pueden hacer que la textura quede oculta. No usar la pseudo-capa como licencia para aplicar ruido a toda la aplicación. En una página de lectura, la materia puede ser más tenue que en la apertura y seguir perteneciendo a la misma identidad.

## Elegir imagen, marco y recorte

### Determinar qué debe sobrevivir

Nombrar el sujeto, la relación o información que el activo aporta. Una figura que mira al margen puede crear tensión; recortarle la mirada o invertirla para «equilibrar» puede cambiar el sentido. Una imagen de producto puede exigir mostrar escala, textura o estado. Una imagen documental no admite inventar sus zonas ausentes sin declarar la transformación.

Componer el marco con el activo: proporción, altura visible, relación con título, área de vacío, dirección del gesto. No elegir un ratio estándar y pedir luego al recorte que resuelva todas las pérdidas.

```css
.work-image {
  display: block;
  inline-size: 100%;
  block-size: 100%;
  object-fit: cover;
  object-position: var(--subject-x, 50%) var(--subject-y, 50%);
}
.work-frame { aspect-ratio: 4 / 5; }
```

El punto focal es propio de cada activo. Un `50% 50%` por defecto puede cortar lo que importa. Con `object-fit: contain`, examinar la relación de las bandas vacías con el conjunto; pueden ser apropiadas para preservar un documento completo. No disfrazar una falta de encuadre como márgenes elegantes.

### Resolución y dirección de imagen resuelven problemas diferentes

Usar variantes de resolución cuando la misma composición sirve a diferentes densidades y tamaños. Usar variantes de encuadre cuando el marco exige otra dirección de imagen. El atributo `sizes` debe describir la anchura de layout esperada, no el tamaño del archivo fuente.

```html
<picture>
  <source media="(max-width: 42rem)"
          srcset="portrait-tight-640.webp 640w, portrait-tight-960.webp 960w"
          sizes="calc(100vw - 2rem)">
  <img src="portrait-wide-1280.webp"
       srcset="portrait-wide-960.webp 960w, portrait-wide-1280.webp 1280w"
       sizes="(min-width: 76rem) 42rem, 55vw"
       width="1280" height="960"
       alt="Descripción pertinente de la información que aporta el retrato">
</picture>
```

Los nombres son ilustrativos; no son activos incluidos. Asegurar la reserva geométrica correspondiente si las variantes tienen ratios diferentes. Probar el cambio de fuente y carga; declarar `width`/`height` no obliga a deformar la imagen si el CSS mantiene su proporción. No usar una resolución menor que vuelva ilegible un detalle esencial solo para reducir bytes.

### Carga y fallo también forman parte de la composición

Durante carga, conservar el marco si su geometría se conoce. Un placeholder debe representar un estado de carga, no hacerse pasar por la imagen final. Si falla el activo, mantener nombre y operación pertinente, ofrecer reintento solo si existe y evitar mostrar un vacío indescifrable. No cargar todas las imágenes por anticipado sin medir la necesidad; ingeniería determina estrategia con la prioridad material.

En fondos decorativos, el texto puede estar disponible aunque la imagen no llegue. En una comparación de piezas, la falta del activo cambia qué se puede juzgar: indicarlo. La estética del esqueleto no resuelve la ausencia de información.

## Desarrollar una familia con variación

Identificar relaciones constitutivas de la familia: forma de contorno, simplificación, proporción, lógica de luz, textura, color, detalle y forma de participar en el espacio. Luego decidir qué debe variar por función. «Mismo estilo» es insuficiente para dibujar o seleccionar el siguiente miembro.

| Situación | Variación útil | Invariante posible | Error que empobrece la familia |
|---|---|---|---|
| Personaje en navegación | Gesto breve que señala una zona | Silueta, contorno y forma de ojos | Repetir una gran escena que compite con cada etiqueta. |
| Personaje junto al material | Mirada o postura que establece relación con el objeto | Proporciones y lenguaje de trazo | Añadirlo como sticker sin relación compositiva. |
| Estado vacío | Acción congruente con lo que falta y lo que puede hacerse | Mundo y voz | Atribuir tristeza o entusiasmo al usuario sin base. |
| Icono operacional | Simplificar a rasgos discriminables a pequeño tamaño | Peso y terminaciones | Miniaturizar una ilustración hasta perder la acción. |
| Imagen principal | Desarrollar detalle, composición y tensión propios | Parentesco material | Extender automáticamente esa complejidad a todos los controles. |

Comparar los miembros a tamaños reales, no solo en una lámina grande. Una pose puede conservar identidad y cambiar una emoción por una pequeña alteración de ojos o boca; observar ese detalle, no afirmar fidelidad por coincidencia de colores. Si se produce una variante mediante una herramienta de imagen, inspeccionar la salida real antes de integrarla.

## Trabajar una cualidad sensible hasta hacerla concreta

Una dirección necesita mecanismos materiales. Esta tabla muestra traducciones posibles, deliberadamente diferentes; no equivalencias universales entre adjetivo y forma.

| Cualidad del encargo | Relación que se puede ensayar | Qué observar | Excepción |
|---|---|---|---|
| Fragilidad | Intervalo generoso alrededor de un contorno fino; contraste de una pieza pequeña con un campo amplio | Si la presencia se sostiene y el contorno sigue visible | Un contorno demasiado tenue puede desaparecer y dejar de realizar fragilidad. |
| Fuerza editorial | Desproporción entre masa tipográfica y anotación; recorte abrupto con referente claro | Si el conjunto tiene tensión sin ocultar el acceso | No necesita gigantismo en todos los módulos. |
| Proximidad | Escala que muestra detalle y distancia entre voces que mantiene vínculo | Si la superficie permite sentir relación sin invadir la lectura | Menos espacio no produce intimidad por sí solo. |
| Precisión instrumental | Alineaciones estables, marcas graduadas y diferencia clara de estados | Si control, valor y objeto permanecen relacionados | Neutralizar la identidad no es condición de precisión. |
| Extrañeza | Relación inesperada de escala, material o continuidad que conserve referentes necesarios | Si la diferencia pertenece al mundo y abre una lectura | Ocultar el resultado de una operación introduce incertidumbre práctica, no necesariamente extrañeza artística. |

Desarrollar una cualidad lograda cuando una pequeña intervención pueda intensificarla sin cambiar dirección: llevar una masa hasta su borde significativo, ajustar un intervalo para que dos planos se aproximen sin confundirse, variar densidad dentro de una familia. Conservar evidencia antes/después si la relación es difícil de explicar sin material. No añadir significado verbal después para salvar un resultado débil.

## Conservar procedencia y alcance del juicio

Mantener para el activo concreto origen, condición de uso, transformación y función en el producto. Una referencia de lenguaje no otorga derechos sobre imágenes, fuentes o marcas presentes en ella. Si se usa contenido ficticio para una realización de prueba, hacerlo reconocible en la superficie cuando pueda confundirse con un hecho.

Una comparación bilateral exige ambas versiones. Si falta la referencia original, limitar el juicio a la relación observada y a las decisiones documentadas. Un hash demuestra identidad de bytes, no percepción, titularidad ni belleza. Una captura permite juzgar ese estado y soporte; el brillo, gamut, escala física y reproducción del entorno pueden limitar otras afirmaciones.

Cerrar la intervención distinguiendo lo realizado, lo visto y la interpretación. «La anotación mantiene contraste y separación en los estados examinados» puede estar demostrado. «Todos los usuarios sienten intimidad» requiere otra evidencia. La claridad de ese límite fortalece el oficio en vez de eliminar su juicio artístico.

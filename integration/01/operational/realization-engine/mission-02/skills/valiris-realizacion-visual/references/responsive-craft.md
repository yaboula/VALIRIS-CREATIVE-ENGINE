# Oficio entre superficies, estados e implementación

## Contenido

- [Transformar relaciones entre anchuras](#transformar-relaciones-entre-anchuras)
- [Construir layout que admita contenido real](#construir-layout-que-admita-contenido-real)
- [Conservar una composición durante los estados](#conservar-una-composición-durante-los-estados)
- [Integrar forma, acceso y comportamiento](#integrar-forma-acceso-y-comportamiento)
- [Adaptar idioma, dirección y ampliación](#adaptar-idioma-dirección-y-ampliación)
- [Observar y corregir el resultado](#observar-y-corregir-el-resultado)
- [Trabajar junto a ingeniería sin separar diseño de código](#trabajar-junto-a-ingeniería-sin-separar-diseño-de-código)

Desarrollo aplicado de RE-M01/M02/M05/M06, RE-O02, RE-T06, RE-C01/C02 y RE-E01–E04. Integra capítulo 01 de Misión 1 con secciones de adaptación, render, interacción y observación de los capítulos 02–06; las fuentes y perímetros están en el [patrimonio común](../../../shared/heritage-index.md). Los ejemplos CSS son fragmentos para adaptar y observar en el proyecto; no acreditan por sí mismos funcionamiento o conformidad.

## Transformar relaciones entre anchuras

Adaptar una superficie comienza por distinguir invariantes y libertades. No conservar todos los píxeles: conservar las relaciones que sostienen actividad y carácter. Tampoco dar por equivalente cualquier disposición que contenga los mismos elementos.

| Relación | Invariante posible | Transformación material | Pérdida que debe examinarse |
|---|---|---|---|
| Título e imagen editorial | El título nombra la imagen y mantiene contraste de masas | Pasar de convivencia lateral a superposición o secuencia próxima | La imagen puede perder protagonismo; el título puede dejar de dialogar con el sujeto. |
| Dos términos de comparación | Correspondencia de atributos y recuperación de referentes | Filas por atributo, alternancia con posición conservada o región bidimensional desplazable | Apilar objetos completos puede obligar a recordar el primero. |
| Herramienta y objeto | El control actúa sobre el objeto presente y el estado es reconocible | Herramienta en borde, panel plegable o contextual | Ocultar el panel puede dejar invisible el estado que gobierna la acción. |
| Índice y lectura | Se puede orientarse, entrar y volver con contexto | Índice lateral o apertura controlada en pantalla estrecha | Un menú modal puede interrumpir una lectura que antes era continua. |
| Obra que depende del campo vacío | La distancia y la escala relativa tienen sentido | Reducir número de elementos simultáneos o cambiar marco | Comprimir todo por igual puede eliminar la pausa. |

Elegir el punto de cambio por un conflicto observable. Si la navegación necesita una nueva forma a 760 px con textos reales, ese conflicto puede justificar el breakpoint; «tablet» no es la razón. Probar cerca de ambos lados. En un componente dentro de una columna estrecha, el viewport no describe su espacio disponible: considerar una consulta de contenedor y comprobar sus efectos de contención en la implementación real.

No convertir la excepción bidimensional en exención de toda la página. Un mapa, partitura o tabla puede necesitar desplazamiento en dos ejes; la navegación y el contenido circundante deben conservar acceso apropiado. Señalar la posibilidad de explorar el área y preservar un referente, sin ocultar el defecto global con `overflow-x: hidden`.

## Construir layout que admita contenido real

### Flujo antes que coordenadas de captura

El texto que puede crecer necesita participar en el flujo. Una etiqueta pegada a una imagen puede usar posicionamiento relativo a su marco; una descripción de longitud abierta no debería depender de un `top` fijo para no tocar la sección siguiente. Decidir qué debe crecer y qué tiene geometría conocida.

```css
/* Ejemplo: apertura editorial con relaciones distintas según espacio. */
.opening {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr);
  gap: clamp(1.25rem, 3vw, 3rem);
  align-items: start;
}
.opening > * { min-inline-size: 0; }
.opening__copy { display: grid; gap: 1.4rem; }
.opening__media { margin: 0; }
.opening__media img { display: block; inline-size: 100%; block-size: auto; }
@media (max-width: 48rem) {
  .opening { grid-template-columns: minmax(0, 1fr); }
}
```

La receta mantiene el orden DOM y permite crecimiento. No decide que toda apertura deba apilarse a 48 rem; ese valor es una hipótesis para el contenido del ejemplo. Si la relación exige que una figura atraviese el título, construir esa superposición dentro de un marco que conserve legibilidad y acceso, y observar su variante estrecha.

### Diagnosticar overflow

| Causa | Señal que la distingue | Reparación candidata | Qué podría romperse |
|---|---|---|---|
| Mínimo implícito de una pista | La columna se niega a encoger aunque el viewport disminuye | `minmax(0, 1fr)` en esa pista | El contenido interior sigue necesitando una política de corte. |
| Mínimo de un hijo flex/grid | La pista cabe pero el hijo conserva anchura intrínseca | `min-inline-size: 0` en el hijo correcto | Aplicarlo sin observar puede permitir una compresión ilegible. |
| Cadena sin cortes | URL, identificador o término muy largo desborda | `overflow-wrap: anywhere` o acceso al valor completo según tarea | Romper nombres o texto artístico indiscriminadamente puede dañar la composición. |
| Medio rígido | Imagen, SVG o canvas tiene anchura fija mayor que su región | Dimensión CSS proporcional y relación de aspecto correcta | Un canvas necesita adaptar también su backing store; CSS solo puede degradar nitidez. |
| Ancho más padding | La caja supera el espacio previsto | Revisar `box-sizing`, cálculo y márgenes | La regla global puede alterar componentes de terceros; inspeccionar integración. |
| Región legítimamente bidimensional | La operación necesita una coordenada o simultaneidad preservada | Scroll localizado, orientación y controles pertinentes | Hacer desplazable todo el documento pierde lectura y acceso. |

La medición de `scrollWidth > clientWidth` localiza una diferencia geométrica. No demuestra que exista un defecto: una región desplazable intencional también la produce. Tampoco cero overflow acredita buena composición; el texto puede estar recortado y el elemento oculto.

### Emplear límites con sentido

`max-inline-size` limita una región sin obligarla a ocupar toda la pantalla. `min-block-size` puede sostener una presencia mínima sin recortar contenido que crece. `aspect-ratio` reserva una geometría cuando corresponde al material. Evitar `height` cerrado en texto que no tiene longitud fija.

Un alto de pantalla (`100vh`) puede no coincidir con el espacio visible bajo barras y teclado de un dispositivo. Si la experiencia requiere una escena de altura disponible, elegir unidades y fallback después de comprobar el navegador objetivo. Permitir que contenido y controles sigan siendo alcanzables cuando el espacio cambia; una portada de altura exacta no justifica ocultar el cierre.

### No arreglar la densidad eliminando contexto por defecto

Una herramienta de varias pistas puede necesitar simultaneidad. Antes de convertirla en tarjetas grandes, localizar dónde reside el esfuerzo: agrupación, contraste de estados, lectura de valores, correspondencia entre filas o ausencia de escala. Compactar dentro de una familia y separar familias puede facilitar lectura sin retirar datos. Si se reduce simultaneidad, conservar una vía para comparar los términos esenciales y registrar qué cambia.

## Conservar una composición durante los estados

Los estados visibles pertenecen al objeto. Diseñarlos por lo que conservan y lo que cambia, con la misma dirección artística. Un estado de error no es una oportunidad para sustituir toda la interfaz por otro lenguaje.

| Estado | Qué conviene conservar | Cómo materializar el cambio | Error frecuente |
|---|---|---|---|
| Cargando parte de una vista | Título, navegación y datos válidos independientes | Reserva geométrica pertinente y señal de espera local | Pantalla completa vacía por una sola dependencia lenta. |
| Sin resultados | Consulta, filtros y criterio aplicado | Mensaje concreto y recuperación pertinente | Confundir ausencia de resultados con fallo de carga. |
| Error con trabajo guardado localmente | Entrada, selección y contexto | Texto que nombra el fallo y qué sigue disponible | Declarar «guardado» si solo hay una copia temporal no persistida. |
| Seleccionado | Referente y operación siguiente | Marca persistente distinta del foco | Color hover tratado como selección permanente. |
| Deshabilitado | Razón y alternativa cuando sean necesarias | Diferencia suficiente sin borrar información indispensable | Opacidad extrema que vuelve ilegible el motivo. |
| Contenido reemplazado | Identidad, posición y relación con la acción | Sustitución o transición que permita reconocer el cambio | Animar desde un objeto sin identidad estable y afirmar continuidad. |

La reserva de espacio debe corresponder al material real. Un esqueleto de una línea que luego se convierte en ocho no estabiliza la composición. Si no puede saberse la altura, permitir crecimiento y preservar un anclaje de lectura. No inventar datos para completar un estado visual ni presentar métricas ficticias como negocio real.

### Relación entre contenido y transición

Cuando una tarjeta crece a detalle, decidir por separado qué se transforma: marco, imagen, texto, recorte, controles. Escalar el contenedor completo puede estirar texto o deformar borde. Conservar un anclaje significativo y dejar que el texto se recomponga puede ser mejor. La elección depende del acontecimiento buscado, no de usar siempre `transform`.

Una captura final no acredita esa transición. Trabajar con movimiento para examinar recorrido, interrupción y modalidad reducida. Evitar usar eventos de fin de animación como única autoridad para que exista el estado: si se omite o reduce el efecto, el contenido y la operación deben continuar.

## Integrar forma, acceso y comportamiento

### Dibujar foco, selección y hover como relaciones distintas

El foco señala la próxima entrada de teclado; la selección identifica un objeto o conjunto; hover describe una condición momentánea de puntero. Pueden coincidir sin ser intercambiables. Diseñar señales que permitan distinguirlas cuando la actividad lo requiere.

```css
.object-choice[aria-pressed="true"] {
  background: var(--selected-surface);
  border-color: var(--selected-edge);
}
.object-choice:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 3px;
}
@media (hover: hover) {
  .object-choice:hover { text-decoration: underline; }
}
```

La semántica `aria-pressed` corresponde a un botón de alternancia, no a cualquier elemento seleccionado. No añadirla por conveniencia visual. Observar los colores reales, el contorno completo y si un ancestro lo corta. El recorrido debe comprobar además el destino de foco; un indicador impecable sobre el objeto equivocado sigue siendo un fallo.

Una cabecera fija puede ocultar un objetivo al navegar. `scroll-margin-block-start` en destinos puede reservar separación para ese contexto, pero no sustituye la observación: altura dinámica de cabecera, zoom y barras pueden modificarla. Un foco parcialmente tapado y uno totalmente oculto tienen condiciones normativas diferentes; no deducir conformidad solo de medir un borde.

### Mantener áreas de acción sin deformar la superficie

Conservar la marca visible pequeña cuando su papel lo requiere y ampliar su región operable de forma inequívoca. Si las regiones se solapan, resolver prioridad o proporcionar selección alternativa; no apilar pseudo-elementos transparentes que capturen acciones vecinas. Mantener el nombre y la consecuencia asociados a la marca seleccionada.

Una vía táctil no puede depender de hover. Si la información aparece al pasar el puntero, realizar una apertura controlada o hacerla persistente según su función; conservar cierre, foco y contexto. La preferencia `hover` informa capacidades del entorno, no identifica de forma completa todas las entradas usadas. Comprobar la operación con la vía que se afirma haber resuelto.

### Acceso a representaciones visuales

Una representación cuantitativa necesita conservar unidades, escala, periodo y denominador. Una marca agrandada para ser visible no puede fingir mayor duración o cantidad. Mantener posición significativa y ampliar su hit area separadamente si procede. Si se agregan datos por espacio, describir la operación; ocultar una marca, filtrar una entidad y resumir varios valores cambian cosas distintas.

Una tabla alternativa puede permitir consultar valores y no la misma operación de comparar estructura. Construir el acceso desde la actividad necesaria: consultar un punto, reconocer excepciones, seleccionar un intervalo o seguir una dependencia. Interacción e ingeniería deben mantener los mismos datos, selección y reglas. No producir dos interfaces con autoridades diferentes.

## Adaptar idioma, dirección y ampliación

Usar contenido significativo de las lenguas previstas. No estimar toda traducción mediante un porcentaje universal de expansión. Declarar `lang` para idioma y `dir` para dirección cuando corresponda; una no sustituye a la otra. Usar propiedades lógicas para relaciones de inicio y final. Examinar texto bidireccional mixto, números e identificadores cuando sean parte real del producto.

```css
.note {
  border-inline-start: .2rem solid var(--accent);
  padding-inline-start: 1rem;
  margin-inline: 0;
}
.note__meta { text-align: start; }
```

No invertir automáticamente imágenes, cronologías o gestos cuyo significado sea independiente de la dirección de escritura. Una flecha de navegación, una coordenada y una marca documental pueden necesitar tratamientos diferentes. La simetría visual no decide semántica.

La ampliación de texto y el zoom de página son observaciones relacionadas pero distintas. Cambiar solo el viewport no simula todas sus consecuencias; `transform: scale` tampoco es un sustituto general del zoom del navegador. Si solo se puede simular tamaño de fuente, nombrar ese alcance. Probar crecimiento en controles, mensajes, cabeceras, regiones sticky y composición superpuesta que el cambio pueda afectar.

Los valores de espaciado de WCAG 1.4.12 son una prueba de adaptabilidad: interlineado 1,5, separación posterior de párrafo 2, entre letras 0,12 y entre palabras 0,16 veces el tamaño de fuente, con las excepciones de escritura pertinentes. Aplicarlos como prueba no implica que deban constituir el diseño inicial. Examinar contenido o función perdida, no solo si la captura se vuelve menos atractiva.

## Observar y corregir el resultado

### Elegir evidencia según la pregunta

| Pregunta | Evidencia adecuada | Lo que no demuestra |
|---|---|---|
| ¿El título sigue nombrando la imagen en una anchura estrecha? | Render con texto y activo efectivos, inspección de la relación | Que todo idioma o título futuro está cubierto. |
| ¿La zona de acción ampliada elige el objeto correcto? | Interacción en borde y cerca de vecinos; resultado identificado | Que medir su rectángulo CSS acredita toda operabilidad. |
| ¿La composición evita saltos por carga? | Secuencia de carga y medidas de regiones pertinentes | Que una captura posterior a la carga cubre el primer encuentro. |
| ¿El foco se ve y conserva referente? | Recorrido de teclado más inspección del estado y geometría | Compatibilidad completa con tecnologías asistidas no usadas. |
| ¿El cambio conserva carácter? | Comparación material contra decisiones y virtudes relevantes | Superioridad artística general o recepción de una audiencia. |
| ¿La textura produce coste temporal? | Ejecución instrumentada correlacionada con la interacción | Que el tamaño del CSS o una captura midan pintura y composición. |

Conservar captura original del estado y condiciones suficientes para reproducirlo: revisión, ruta, contenido, viewport, estado y fuente/tema cuando importen. Si se desactivó una animación o se forzó un estado, indicarlo. El [adaptador de observación](../../../adapters/observation.md) resuelve herramientas disponibles; el registro no las crea.

### Ciclo causal de una reparación visual

Ejemplo: una anotación tapa parte de una figura al estrechar la pantalla.

- Reproducir el conflicto con el activo y texto reales. Observar qué virtud existe: la anotación se siente próxima a la figura y pertenece al mismo plano.
- Contrastar causas: anchura mínima del texto, posición absoluta anclada al viewport, tamaño de imagen o estado de fuente sustituta.
- Si la causa es el anclaje, moverlo al contenedor de la figura y limitar el bloque a su región; no reducir toda la tipografía.
- Volver al ancho que falló y a los anchos vecinos. Comprobar foco y área operable si la anotación contiene un enlace.
- Comparar el conjunto: si la anotación perdió proximidad, afinar su intervalo dentro del nuevo anclaje. Cerrar cuando la relación y la lectura quedan realizadas; no rediseñar el resto por haber abierto el archivo.

Este mecanismo también permite desarrollar una virtud: si la proximidad es valiosa pero débil, cambiar el intervalo y la proporción para intensificarla, conservando el sujeto. Una corrección que no produce avisos puede seguir siendo expresivamente pobre; el juicio positivo tiene una pregunta diferente.

## Trabajar junto a ingeniería sin separar diseño de código

Compartir relaciones materiales, no una pantalla muda ni una lista descontextualizada de tokens. «El título y la figura mantienen cercanía mientras la nota puede crecer» permite elegir flujo, anclaje y reserva. «El panel no pierde selección al cambiar de anchura» involucra identidad y estado, además de CSS.

| Decisión material | Contribución que necesita de otra especialización | Comprobación integrada |
|---|---|---|
| Fuente y sustituta | Ingeniería: archivos reales, carga, pesos y métricas | Primer encuentro y estado final con el mismo contenido. |
| Imagen y marco | Ingeniería: selección de archivo, geometría reservada y fallo | Activo realmente elegido, recorte y continuidad durante carga. |
| Capa flotante | Interacción: modalidad, salida, foco y alcance; ingeniería: estructura y estado | Operación real con indicador visible y plano correcto. |
| Cambio de composición | Ingeniería: identidad preservada; interacción: orden y continuidad | Cambiar anchura durante una actividad, sin perder trabajo ni referente. |
| Transición de forma | Movimiento: trayectoria e interrupción; ingeniería: estado autoritativo | Secuencia ejecutada y alternativa reducida, no solo final. |
| Densidad de representación | Ingeniería: datos y transformación; interacción: operaciones alternativas | Misma pregunta, datos y selección en todas las vías entregadas. |

Elegir la técnica con menos complejidad que conserve la relación. Un componente nativo puede resolver bien una operación; uno convencional puede perder una interacción concebida. La disponibilidad de un kit no decide por sí sola cuál corresponde. Si falta una capacidad del entorno, preservar el trabajo realizado y declarar qué observación o integración no pudo hacerse.

La suficiencia se sostiene en el resultado. Una compilación correcta confirma la construcción del programa; una captura acredita una manifestación; un recorrido prueba la operación delimitada; el juicio artístico explica la relación conseguida. Integrarlas permite entregar con precisión, sin confundirlas ni multiplicar documentación por rutina.

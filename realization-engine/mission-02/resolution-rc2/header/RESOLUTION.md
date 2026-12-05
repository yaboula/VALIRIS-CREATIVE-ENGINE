# MAT-02 · recomposición de la cabecera de Claros

## Objeto y estado

Corrección localizada de la cabecera de la candidata RC1 `0d09e2304643aa68a915efd847db874b6105bddd`. Se conserva su identidad, texto, contador, orden de lectura, foco y enlace al ensayo. El informe y los instrumentos originales del auditor se cotejan en [audit-concordance.json](audit-concordance.json). El [registro individual](resolution.json) distingue las comprobaciones preliminares de la ejecución sobre las cinco fuentes finales de Claros.

**Estado: resuelto y verificado por el constructor sobre las fuentes finales.** La [ejecución final](run-after-2026-12-05T08-36-30.305Z/results.json) completa **53/53 aserciones**, 14 condiciones de cabecera y un contracaso vecino de recuperación con conflicto real entre pestañas. Se ejecutó después de integrar MAT-01. Los SHA-256 de `app.js`, `index.html`, `style.css`, `persistence.js` y `persistence.css` permanecieron iguales al inicio, al final y en el cotejo posterior con las fuentes de entrega. Esta comprobación localizada aporta evidencia para el cierre independiente; no sustituye el dictamen del auditor.

## Episodio del auditor y reproducción

Se leyeron el registro estructurado, los scripts `observe_candidates.py` y `focused_followup.py`, sus resultados originales y el juicio material anterior al ejercicio independiente. No se tomó el resumen al propietario como sustituto de esas fuentes.

El episodio usa Chromium 158.0.8127.0, viewport **320 × 720 CSS px**, escala 1 y esta inyección:

```css
*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}
p{margin-bottom:2em!important}
```

Las tres [fuentes RC1](rc1-sources/) conservadas proceden del commit auditado. Sus SHA-256 coinciden con `source_hashes` de la observación original M3. La [reproducción cotejada](run-before-2026-12-05T08-30-25.724Z/results.json) vuelve a obtener **340 → 320 → 340 px**: desbordamiento original, perturbación temporal `.masthead{flex-wrap:wrap}` y retirada de la perturbación. El enlace termina en **339,890625 px**; el contador empieza en **315,890625 px**. La perturbación discrimina la causa; no se adopta como un rediseño completo.

Las primeras corridas locales anteriores a la recepción del expediente usaban altura 900 px y los mismos valores de espaciado. Se conservan como preliminares y no sustituyen la reproducción cotejada de 720 px.

## Causa y decisión material

La marca tiene anchura intrínseca y `white-space:nowrap`. La cabecera original los reúne con el enlace y su contador en una única fila flex. Al crecer el espaciado, esa fila ya no puede contenerlos dentro de sus márgenes. Reducir globalmente el texto, esconder el contador o recortar el borde dejaría sin resolver la relación.

La intervención se limita a doce líneas añadidas al final de `cases/claros/style.css`:

- La composición ancha pasa a tres pistas: identidad, nota con anchura flexible y acceso al ensayo. Conserva los márgenes, masas, tipografía, colores y altura original de escritorio.
- En anchuras de hasta 42 rem, la marca ocupa la primera fila. La nota y el acceso al ensayo comparten la segunda, en el mismo orden del DOM.
- La nota de cabecera permanece visible también en estrecho. Su texto puede ocupar varias líneas; no se sustituye por icono, elipsis o recorte.
- El enlace dispone de al menos 44 px de altura y el contador mantiene su tamaño mínimo y centra el número aunque cambie el interlineado.

La cabecera estrecha ocupa más altura: a 320 px pasa de 86 a 136 px en condiciones ordinarias, y a 161,5 px con espaciado, mediciones confirmadas en la ejecución final. Es el espacio necesario para conservar también la nota y reunir contenido y acción sin colisión. No se compensa reduciendo el texto del paisaje ni modificando su composición. No se introducen nuevos adornos, cabecera persistente, renglones, huellas SVG ni modificaciones de la variante independiente.

## Evidencia y regresiones pertinentes

El [runner](verify-header.cjs) usa el navegador configurado mediante el helper común. Conserva hashes de las fuentes, su propio código, el helper, condiciones, geometría, capturas originales, recorrido de teclado y resultado de cierre de recursos. La ejecución final espera `html[data-storage-ready=true]`, y las operaciones esperan el contador observado; no confunde la mera presencia inicial del DOM con la disponibilidad de la aplicación.

La comprobación preliminar más amplia anterior a MAT-01 completó **42 aserciones**: 320 px normal y con espaciado; 360, 390, 500, 760, 1050 y 1440 px; y 671/672/673 px a ambos lados de la transformación. También comprobó ausencia de overflow de página, visibilidad del texto sin recorte, ausencia de solapamiento, orden de foco `salto → identidad → ensayo`, contorno completo, navegación real al ensayo e incorporación real de las tres referencias con contador `0 → 1 → 2 → 3`. Véase [resultado preliminar](run-after-2026-12-05T08-28-54.876Z/results.json).

La ejecución final incorpora la altura exacta del auditor, 1280 × 800 y un contracaso de **nota de cabecera más larga** a 320 px con espaciado. Ese contenido se introduce sólo en el DOM de prueba y se identifica en el resultado; no altera el texto original de la candidata. La cabecera crece hasta 206,5 px y conserva la nota entera, el enlace y su contador. El documento mide exactamente 320 px en los tres casos de 320 px. Las 14 condiciones finales abarcan 320, 360, 390, 500, 671, 672, 673, 760, 1050, 1280 y 1440 px; los resultados conservan cada altura y su inyección de espaciado.

El mismo recorrido final confirma `salto → identidad → ensayo`, contorno completo de foco de 3 px con separación de 5 px, activación por teclado del enlace real `#ensayo` y actualización del contador tras incorporar las tres referencias mediante los controles de la aplicación. La cabecera no requiere desplazamiento horizontal, tampoco con el contador en 3. No se registraron errores de página sin capturar.

Como regresión pertinente junto a la nueva persistencia, dos pestañas introducen versiones distintas y largas de notas mediante los campos reales. A 320 × 720 con el mismo espaciado, el panel abierto muestra las dos versiones completas, incluidas cadenas sin espacios, y conserva `scrollWidth: 320`. Sus opciones de elección reciben foco por Tab y quedan enteras dentro de la ventana con contorno visible. Este contracaso comprueba presentación, acceso y lectura del conflicto; la resolución funcional de versiones pertenece a la matriz MAT-01.

Una corrida iniciada durante la integración de MAT-01 quedó incompleta esperando un control de diálogo. Se conserva en [su resultado original](run-after-2026-12-05T08-30-31.365Z/results.json), junto con el cierre correcto del navegador y servidor. No representa una regresión adjudicada ni una comprobación final.

La [primera ejecución integrada](run-after-2026-12-05T08-36-02.124Z/results.json) completó todas las comprobaciones de cabecera y de contenido del panel, pero midió sus dos controles inmediatamente después de Tab, durante el desplazamiento suave nativo. Sus rectángulos transitorios fallaron el requisito de estar completamente dentro de la ventana. Se conserva esa observación original. El runner final espera la visibilidad efectiva del control enfocado antes de medir, sin desplazarlo mediante código ni modificar la aplicación para este ajuste. Los dos contornos completos se comprobaron también en las capturas finales. Entre ambas ejecuciones se integró además el aviso de recuperación de legado de MAT-01: las huellas de cada corrida impiden confundir sus fuentes.

La [salida del ciclo de recursos](run-after-2026-12-05T08-36-30.305Z/lifecycle.json) identifica `/tmp/chromium` como ejecutable elegido explícitamente por `BROWSER_EXECUTABLE`, Chromium 158.0.8127.0, Playwright 1.62.1 y Node v24.22.3. Confirma navegador cerrado, servidor cerrado y `serverListening: false`.

## Inspección y límites

Se observaron las capturas originales de RC1 y de la corrección preliminar: 320 px ordinario, 320 px con espaciado, escritorio y ancho intermedio. Después se inspeccionaron ocho capturas de la ejecución final, identificadas por nombre y SHA-256 en [visual-review.json](visual-review.json): 320 px ordinario, espaciado original, nota larga, foco del ensayo, contador con tres referencias, dos opciones enfocadas de recuperación y escritorio a 1440 px. La nota completa y la acción siguen legibles, el contorno no llega al borde de la ventana y el contador conserva su centro. El papel cálido, verde de tinta, marca, punto terracota y contraste entre voces siguen presentes; el cambio responde a la cabecera concreta. Las mediciones por sí solas no sustituyen esta inspección.

La reproducción usa Chromium headless y teclado automatizado. No acredita teléfono físico, lector de pantalla, otros motores, comprensión por personas ni conformidad integral WCAG. Las oportunidades no bloqueantes y la variante independiente se tratan en [material-opportunities.md](material-opportunities.md); no se convierten en defectos de RC1 ni se importan a RC2.

## Reproducir

Desde `realization-engine/mission-02/`, con las dependencias de observación disponibles y un ejecutable autorizado:

```bash
BROWSER_EXECUTABLE=/ruta/al/chromium node resolution-rc2/header/verify-header.cjs before
BROWSER_EXECUTABLE=/ruta/al/chromium node resolution-rc2/header/verify-header.cjs after
```

Cada ejecución crea un directorio nuevo. `before` conserva como fallos esperados las dos mediciones que muestran el defecto de RC1; `after` exige que todas sus aserciones pasen. Los snapshots `runner-source.cjs` y `browser-helper-source.cjs` son evidencia de la fuente utilizada, no otros runners de entrada.

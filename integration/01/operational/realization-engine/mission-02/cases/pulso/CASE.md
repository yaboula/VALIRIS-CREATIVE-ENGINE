# PULSO — reconstrucción 01

## Procedencia y alcance

Esta es una **nueva revisión candidata de la aplicación**, realizada después de perder el volumen de trabajo durante la publicación de la misión. No se presenta como recuperación exacta de las cuatro fuentes perdidas ni hereda sus resultados de pruebas. Los 22 grupos históricos no acreditan esta revisión.

Se conserva exactamente `initial-state.js`: 14.656 bytes, SHA-256 `5a73c206230aeb256c4677ed1ebefb8aea7dc9cbacf2d807089cccb0c2532019`. Contiene el dominio preciso, la validación del guardado y la proyección inicial compartida. `index.html`, `style.css`, `app.js` y `domain.mjs` fueron escritos de nuevo; este último reexporta el dominio recuperado, sin mantener un cálculo paralelo. Los PNG históricos restaurados siguen intactos en sus rutas originales y describen la revisión anterior.

## Decisiones materiales

Se observaron como referencias `evidence/pulso/run-06/desktop-final.png` y `evidence/pulso/inspection-delivery/narrow.png`: masa sans de gran escala, campos ácidos/coral/tinta/violeta y densidad instrumental. La realización nueva usa Arial del sistema y SVG nativo. Una segunda vista de los mismos motivos aproxima el resultado temporal a sus controles en móvil. No se afirma identidad visual exacta con las fuentes perdidas.

La altura del campo gráfico permanece fija y su ancho representa w. Los SVG interiores se comprimen horizontalmente con ese campo: una decisión material que mantiene el registro vertical y hace visible el ancho variable, especialmente a 320 px. Las cifras y la ecuación dan el valor exacto; el dibujo no promete una escala física de pantalla. El pie conserva la identidad del taller; la procedencia técnica pertenece a este informe.

## Operación construida

Tres módulos comparten ancho w y dos intervalos comparten separación g, con **T = 3w + 2g**. Elegir la causa conservada determina la inversión desde la última relación adoptada. El dominio usa enteros `w3 = 3w` y `g2 = 2g`, de modo que tercios y medias unidades se presentan sin redondear una igualdad. El ámbito es w de 60 a 320 u y g de 0 a 180 u; el intervalo válido de T depende de la causa.

Campo exacto, ±12, clic en regla y arrastre comparten el cálculo de candidato. El tirador permite flechas de 1 u, Mayús de 12 u, PageUp/PageDown de 60 u e Inicio/Fin al límite. Enter adopta y Escape cancela; deshacer está disponible por botón y Ctrl/Meta+Z fuera de campos editables. La regla depende de la resolución de coordenadas del puntero; campo y teclado conservan precisión unitaria.

Previsualizar mantiene el documento adoptado; cancelar restaura; adoptar genera una unidad de deshacer de la sesión, con hasta treinta adopciones. Una propuesta imposible se conserva escrita, muestra la relación adoptada y desactiva Adoptar. El arrastre conserva un único propietario por `pointerId`, atiende cancelación/pérdida de captura y no adopta al soltar. Una liberación después de Escape no se convierte en un clic nuevo sobre la regla.

El guardado conserva relación adoptada y preferencias **sólo en el navegador y origen actuales**. Valida el esquema, mantiene intacta una copia desconocida hasta la acción de reemplazo, informa de escrituras fallidas y detecta cambios de otra pestaña. Puede continuarse en memoria. No conserva prueba pendiente, historial ni reproducción; no es una copia externa ni un sistema colaborativo transaccional.

La partitura dura ocho segundos y ofrece Encuentro, Relevo y Órbita. Durante reproducción, cambiar de objetivo mantiene posición y velocidad del integrador; pausa congela la presentación. El reloj usa tiempo transcurrido y el integrador limita la recuperación de un frame largo. La alternativa reducida ofrece objetivos, pasos y posición exacta. La reproducción se pausa al ocultar la página. Sólo se mueven los motivos interiores; las medidas permanecen.

## Fuentes de oficio realmente abiertas

- [Orientación común](../../shared/orientation.md).
- Núcleos completos de [visual/material](../../skills/valiris-realizacion-visual/SKILL.md), [interacción/acceso](../../skills/valiris-interaccion-acceso/SKILL.md), [ingeniería](../../skills/valiris-ingenieria-realizacion/SKILL.md) y [movimiento](../../skills/valiris-movimiento-medios/SKILL.md).
- Referencias completas de [estado y recuperación](../../skills/valiris-ingenieria-realizacion/references/state-and-recovery.md), [render y rendimiento](../../skills/valiris-ingenieria-realizacion/references/rendering-and-performance.md) y [mecánica temporal](../../skills/valiris-movimiento-medios/references/temporal-mechanics.md).

Su aplicación concreta es conservar carácter y anclajes al reducir anchura, distinguir prueba de compromiso, impedir sobreescritura silenciosa, preparar estado real antes del módulo interactivo y separar reloj de partitura de estabilidad numérica.

## Verificación nueva y observación

La aplicación usa HTML/CSS/JavaScript/SVG nativos, sin dependencias externas de ejecución, cuentas, sonido ni backend. La composición está identificada como demostración. Servir la raíz de la misión y abrir `/cases/pulso/`.

[verify-05/results.json](../../evidence/pulso/reconstruction-01/verify-05/results.json) registra **12 grupos aprobados**, con Node 24.22.3, Chromium 158.0.8127.0, Playwright 1.62.1 y axe-core 4.14.1. HTTP y navegador se ejecutaron en el mismo proceso, con puerto efímero. Los grupos cubren inversión de ambas causas y tercios exactos; previsualizar/cancelar/adoptar/deshacer; teclado y puntero; propiedad del gesto; recarga; movimiento e interrupción; reducción; guardado incompatible/corrupto/denegado; otra pestaña; preferencia del sistema; anchos/foco/texto; arranque y errores de página. Los resultados detallan qué eventos son sintéticos.

Se midieron 390, 320, 760, 768 y 1000 px sin desbordamiento frente al ancho solicitado. Con interlineado 1,5, espaciado de letra 0,12 em, palabras 0,16 em y párrafos 2 em, también se conservaron 390 y 320 px. Cuatro observaciones locales de arranque —1440 limpio, T972 recuperado, 320 limpio y app.js demorado 250 ms— no registraron layout shifts sin entrada reciente y mantuvieron los primeros y últimos rectángulos de módulos y partitura. La demora es una perturbación diagnóstica separada, no una condición de red real.

Axe no notificó violaciones en el estado reducido de escritorio y el estado inválido móvil, con treinta reglas aprobadas en cada uno. Quedaron resultados automáticos incompletos de contraste y correspondencia del nombre, incluidos glifos de flechas, letras aisladas y fondos que el motor no determinó. Las flechas tienen nombres de acción explícitos. Esto no equivale a una auditoría integral de accesibilidad ni a una prueba con lector de pantalla.

Se observaron con `view_image` las capturas [desktop](../../evidence/pulso/reconstruction-01/render-final/desktop.png), [390 px](../../evidence/pulso/reconstruction-01/render-final/mobile.png) y [320 px](../../evidence/pulso/reconstruction-01/render-final/narrow.png), además de previsualización, causa incompatible, los cuatro hitos temporales, reducción y estados de guardado de verify-05. Las posiciones y velocidades de retarget se compararon dentro de una misma tarea, además de activaciones reales por Playwright. Las muestras y capturas no se presentan como percepción continua del movimiento: esa cualidad no queda acreditada por imágenes estáticas ni por la mera existencia de una traza.

## Cambios nacidos de lo observado

- `render-01` mostró etiquetas tapadas por los motivos y una anotación superior partida a 320 px. Se añadieron fondos del propio campo a las etiquetas y se ajustó esa anotación.
- `verify-01` exigía T1080 desde una coordenada fraccionaria que Chromium entregó como entero: produjo T1079. Se corrigió la expectativa del ensayo, conservando la prueba de entrada exacta. No fue un defecto del cálculo.
- `verify-02` usó `pointercancel` sintético, que no cancela por sí mismo la secuencia de entrada del navegador. La sonda posterior **con Escape y liberación reales** sí reprodujo un defecto: la prueba restaurada volvía a T1043 por el clic al soltar. Se corrigió comprobando dónde comenzó el clic de la regla; el antes/después conserva eventos `isTrusted` y código exacto.
- `verify-03` consultaba la preferencia de movimiento inmediatamente después de emular un cambio. Las sondas inmediata y diferida dieron comportamientos distintos del evento en este runtime. La prueba espera ahora el estado visible del control antes de consultar el modelo; no se modificó producción por esa observación instrumental.
- `verify-04` pasó una aserción móvil insuficiente: comparaba `scrollWidth` contra un `innerWidth` que el navegador había expandido. La imagen reveló el defecto real de reflujo. Las sondas conservaron 492/407 px antes y 390/320 después. Se permitió partir título/nombres y envolver los controles del reproductor; verify-05 compara contra el ancho solicitado.
- Después de verify-05 se observó un foco tenue en la línea de tiempo. La única modificación nativa posterior fue `#timeline:focus-visible {outline-color:var(--ink)}`. [focus-before](../../evidence/pulso/reconstruction-01/focus-before/measurement.json) conserva el contraste medido de 1,074:1; [focus-after](../../evidence/pulso/reconstruction-01/focus-after/results.json) verifica Tab, avance de 100 ms en pausa, contorno 3 px/offset 4 px, separación de etiquetas 8/8 px y píxeles de tinta con contraste **5,891:1**, en 1440 y 320 px. Ambas imágenes posteriores fueron observadas. No se reasigna a verify-05 el hash de este CSS posterior.

La observación posterior detectó que `verify-05/text-spacing-390.png` omite parte del texto, pese a conservar el ancho medido. Se preserva como anomalía de evidencia, con origen no aislado. [spacing-paint-probe](../../evidence/pulso/reconstruction-01/spacing-paint-probe/results.json) volvió a ejercitar acciones, resize y axe: DOM, estilos y rectángulos eran correctos y las capturas inmediata, tras dos frames y a 150 ms mostraron el contenido; las dos últimas coinciden en bytes. [spacing-current-clean](../../evidence/pulso/reconstruction-01/spacing-current-clean/results.json) registró páginas limpias de 390/320 con las cinco fuentes finales. Se observaron esas imágenes completas y se seleccionan para el estado de espaciado. La anomalía no se reprodujo en esas condiciones; no se atribuye una causa al navegador ni se oculta el original.

## Estado de entrega y reproducción

Nativas congeladas tras el ajuste de foco; hashes finales completos en [native-manifest.json](../../evidence/pulso/reconstruction-01/native-manifest.json). El [índice de evidencia](../../evidence/pulso/reconstruction-01/INDEX.md) distingue recorridos finales, fallos de aplicación, fallos del ensayo y trazas redundantes.

Desde la raíz de la misión, con las dependencias de prueba instaladas:

```sh
node cases/pulso/capture-reconstruction.cjs otra-captura
node cases/pulso/verify-reconstruction.cjs otra-verificacion
node cases/pulso/verify-focus-reconstruction.cjs otro-foco
```

Cada nombre crea una carpeta nueva y falla si ya existe, para evitar sobrescribir originales. Las pruebas usan `/tmp/chromium`, `headless:true` y no añaden flags de otro distribuidor. La medición de píxeles del foco usa Python/Pillow.

**Límites:** pruebas locales en Chromium, sin dispositivo físico ni tecnología de apoyo humana; no se afirma rendimiento de campo, continuidad perceptual certificada, accesibilidad exhaustiva, identidad con las fuentes perdidas ni excelencia universal. Se entrega una realización operativa y una colección candidata con observaciones y límites rastreables.

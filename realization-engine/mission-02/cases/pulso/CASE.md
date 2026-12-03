# PULSO — reconstrucción 01

## Procedencia y alcance

Esta es una **nueva revisión de la aplicación**, realizada después de perder el volumen de trabajo durante la publicación de la misión. No se presenta como recuperación exacta de las cuatro fuentes perdidas ni hereda sus resultados de pruebas.

Se conserva exactamente `initial-state.js`: 14.656 bytes, SHA-256 `5a73c206230aeb256c4677ed1ebefb8aea7dc9cbacf2d807089cccb0c2532019`. Ese archivo recuperado contiene el dominio preciso, la validación del guardado y la proyección inicial compartida. `index.html`, `style.css`, `app.js` y `domain.mjs` fueron escritos de nuevo. Los PNG históricos restaurados se conservan intactos en sus rutas originales; describen la revisión anterior.

La referencia visual observada fue `evidence/pulso/run-06/desktop-final.png` y `evidence/pulso/inspection-delivery/narrow.png`: masa sans de gran escala, campos ácidos/coral/tinta/violeta, tres módulos y una segunda vista temporal junto a los controles. La nueva geometría, los motivos SVG y los detalles no se afirman idénticos a los originales.

La altura del campo gráfico permanece fija y su ancho representa w. Los SVG interiores se comprimen horizontalmente con ese campo: una decisión material que mantiene el registro vertical y hace visible el ancho variable, especialmente a 320 px. Las cifras y la ecuación dan el valor exacto; el dibujo no promete una escala física de pantalla. El pie conserva la identidad del taller; esta procedencia técnica pertenece al informe.

## Capacidad realizada

Tres módulos comparten ancho w y dos intervalos comparten separación g, con T = 3w + 2g. Elegir la causa conservada determina la inversión. El dominio usa enteros `w3 = 3w` y `g2 = 2g`, de modo que tercios y medias unidades se presentan sin redondear una igualdad. Las entradas por campo, regla, botones y teclado comparten el cálculo de candidato.

Previsualizar mantiene el documento adoptado; cancelar restaura; adoptar genera una unidad de deshacer de la sesión. El arrastre conserva un único propietario por `pointerId`, atiende cancelación/pérdida de captura y no adopta al soltar. Una propuesta imposible se conserva escrita y no permite adoptar.

El guardado local conserva relación adoptada y preferencias, con validación de esquema, protección de formato desconocido, fallo de escritura y detección de cambios de otra pestaña. No conserva prueba pendiente, historial ni reproducción y no constituye una copia externa o un sistema colaborativo transaccional.

La partitura dura ocho segundos y ofrece Encuentro, Relevo y Órbita. Durante reproducción el cambio de objetivo mantiene posición y velocidad del integrador; pausa congela la presentación. La alternativa reducida ofrece objetivos, pasos y posición exacta. La reproducción se pausa al ocultar la página. Sólo se mueven los motivos interiores; las medidas permanecen.

## Fuentes de oficio abiertas en esta reconstrucción

- [Orientación común](../../shared/orientation.md).
- Núcleos completos de [visual/material](../../skills/valiris-realizacion-visual/SKILL.md), [interacción/acceso](../../skills/valiris-interaccion-acceso/SKILL.md), [ingeniería](../../skills/valiris-ingenieria-realizacion/SKILL.md) y [movimiento](../../skills/valiris-movimiento-medios/SKILL.md).
- Referencias completas de [estado y recuperación](../../skills/valiris-ingenieria-realizacion/references/state-and-recovery.md), [render y rendimiento](../../skills/valiris-ingenieria-realizacion/references/rendering-and-performance.md) y [mecánica temporal](../../skills/valiris-movimiento-medios/references/temporal-mechanics.md).

Su aplicación concreta es conservar carácter y anclajes al reducir anchura, distinguir prueba de compromiso, impedir sobreescritura silenciosa, preparar estado real antes del módulo interactivo y separar reloj de partitura de estabilidad numérica del integrador.

## Ejecución y evidencia nueva

Servir la raíz de la misión y abrir `/cases/pulso/`. La aplicación usa HTML/CSS/JavaScript/SVG nativos, sin dependencias externas de ejecución, cuentas, sonido ni backend. La composición está identificada como demostración.

`node cases/pulso/capture-reconstruction.cjs` crea una carpeta nueva en `evidence/pulso/reconstruction-01`, levanta HTTP y Chromium en el mismo proceso, registra hashes y captura 1440, 390 y 320 px. La primera corrida `render-01` comprobó arranque, previsualizar +12, adoptar, deshacer y ausencia de desbordamiento en esos tres anchos, sin errores de página. Su observación detectó etiquetas de módulo cubiertas por el motivo y una línea superior partida a 320 px; se añadió respaldo del mismo campo cromático a las etiquetas y se ajustó esa anotación.

Estado de este primer punto de continuidad: aplicación funcional y render inicial observados; la verificación detallada de recuperación, gesto, temporalidad y acceso se está completando con registros nuevos. No se atribuyen a esta revisión los 22 grupos de la batería anterior perdida.

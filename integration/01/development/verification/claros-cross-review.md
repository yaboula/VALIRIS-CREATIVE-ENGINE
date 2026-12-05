# Revisión cruzada de Claros — integración 01

**2026-12-05. Revisión breve de otro integrante del equipo constructor; no auditoría independiente.** Se examinaron fuentes y evidencia existentes, sin ejecutar una batería nueva ni modificar código. El resultado es favorable respecto a la continuidad conceptual y la delimitación de C/E, con una reserva concreta sobre la preparación de datos del recorrido `final-run`.

## Material efectivamente revisado

Se leyeron íntegros `examples/claros-continuidad/README.md`, la concepción E02, el contexto E05 y `realization-engine/mission-02/cases/claros/CASE.md`. Las rutas de esta revisión se expresan desde `integration/01/` salvo las fuentes canónicas, que parten de la raíz del repositorio.

Se examinaron los diffs C/E, el módulo `portable-writing.js`, las funciones originales de escritura y persistencia que utiliza y las aserciones pertinentes de `scripts/verify-continuity.cjs`. Se abrieron las cuatro capturas de `evidence/final-run/`: `preview-desktop.png`, `preview-narrow.png`, `after-choice-viewport.png` y `after-choice-narrow-viewport.png`. También se leyeron resultados y ciclo de ejecución. La anomalía de la captura motivó consultar las trazas ya conservadas de C, E y final; no una repetición rutinaria de pruebas.

Los siete archivos de producto actuales coinciden con los hashes de `final-run/results.json`. `app.js`, `style.css` y `persistence.css` coinciden además byte por byte con los originales canónicos. El informe revisado tiene SHA-256 `b585248fa9efbfe448357a89c2bb96193655008cc4554841b4a721f5071a1be2`; su traza, `ae52005ce59a417c293ab15ed6dbea75c9678d97b06fe23f4f6deabf4c37e313`.

## Relaciones preservadas

| Pregunta de revisión | Evidencia y juicio |
|---|---|
| ¿Continúa la identidad de Claros? | E02/E05 distinguen herramienta, episodio relatado y ensayo privado; contemplar no obliga a preparar y una huella no acredita posesión, disponibilidad ni préstamo. C se incorpora dentro de «Versiones de mi escritura»; no cambia paisaje, huellas, comparación ni dirección visual. Las tres fuentes originales de interfaz y composición conservan sus bytes. La ampliación desarrolla la continuidad de escritura propia dentro del briefing declarado. |
| ¿Se confunden archivo, referencia, autoridad y escritura? | `readArchive` valida identidad interna del archivo, pero devuelve solamente fecha y versiones de intención/notas. `choose` envía un único campo a `writeField`; no importa `essayId`, referencias, extractos o estado de fuentes. La transacción crea la revisión bajo el ensayo actual. Las capturas muestran la nota adoptada mientras el banco continúa retirado y su extracto sigue ausente. El recorrido comprueba explícitamente la identidad actual y las referencias. |
| ¿La vista previa modifica el ensayo? | La apertura produce memoria transitoria y DOM; no llama a escritura. La elección tiene un botón propio por versión. El cierre vacía esa vista sin operación de persistencia. El instrumento compara el documento completo antes/después de abrir y cerrar, y tras recargar verifica que la escritura adoptada permanece mientras la vista del archivo desaparece. La captura estrecha conserva las explicaciones de alcance y los botones legibles. |
| ¿La continuación conserva recuperación y ramas? | C reutiliza `writeField` y la transacción existente con la base del campo. No pasa una lista `resolve`, de modo que abrir o adoptar un archivo no decide por sí solo las ramas pendientes. La prueba final induce explícitamente una rama previa y una escritura concurrente y verifica ambas junto a la importada. La inyección está reconocida como sintética. |
| ¿E permanece localizada? | `change-E.diff` añade una sola línea después del foco: `scrollIntoView({block: 'center', behavior: 'instant'})`. No cambia datos, fuente, significado de adopción ni estructura de la aplicación. La dificultad anterior era foco real fuera de vista; las capturas finales muestran el campo completo y su contorno, a escritorio y 320 px. Las medidas registradas sitúan el campo entre aproximadamente 388 y 532 px de un viewport de 900 px. |

No se identifica en estos materiales una ampliación encubierta hacia préstamo, publicación, restauración completa de ensayos o autoridad sobre fuentes. La copia del archivo se usa para continuar palabras elegidas, con una frontera explícita que la implementación respeta en los recorridos observados.

## Reserva concreta: la preparación de `final-run` no contiene la nota previa pretendida

La captura final amplia de foco muestra en **Intención** dos frases concatenadas. El instrumento quería escribir:

- Intención: `Averiguar qué puedo conservar de mi macetero`.
- Notas: `Ya he medido mi espacio. Esta nota debe poder recuperarse.`

La traza existente confirma que no es sólo una anomalía visual. `trace.trace` registra `call@32` como `fill('#intention', …)` y `call@34` como `fill('#notes', …)`. Sin embargo, la instantánea posterior a `call@34` contiene ambas frases en el valor de `#intention`. Los documentos leídos por `call@42` y `call@54` contienen:

```json
{
  "intention": "Averiguar qué puedo conservar de mi maceteroYa he medido mi espacio. Esta nota debe poder recuperarse.",
  "notes": "",
  "revision": 4
}
```

Después de adoptar, `call@66` contiene la nota importada y conserva la intención concatenada. La aserción de recuperación busca el valor de `initial.notes` en el historial; en este recorrido ese valor es vacío. Por ello, sus 19 aserciones satisfactorias **no acreditan por sí solas la recuperación de la nota previa no vacía que el instrumento pretendía preparar**. Sí mantienen el valor inicial que efectivamente existía y siguen aportando las otras observaciones descritas.

La comparación con evidencia ya existente acota el alcance: en `refinement-run/trace.zip` y `local-adjustment-run/trace.zip`, los documentos de `call@42` y `call@54` contienen ambas frases en sus campos correctos; `call@66` conserva la intención y adopta la nota importada. E ya cuenta, por tanto, con evidencia anterior del caso no vacío y los mismos bytes de producto final. La anomalía no prueba una pérdida introducida por el importador.

El retorno asíncrono de foco al cerrar el diálogo es una hipótesis plausible al leer los manejadores originales `returnToWriting` y `close`; esta revisión no establece causalidad. No se clasifica como defecto del canon ni se reabre su auditoría a partir de esa hipótesis.

**Acción mínima recomendada:** conservar `final-run`, comprobar el cierre y foco antes de preparar campos, añadir aserciones de los dos valores literales tanto en DOM como en documento persistido, y realizar una comprobación focalizada posterior. El objetivo es cerrar esta insuficiencia concreta de evidencia, sin ampliar rutinariamente la batería ni cambiar producto para satisfacer un instrumento. El hallazgo se comunicó al responsable de integración y al autor de Claros.

## Alcance del juicio

La revisión respalda la preservación conceptual, la separación de autoridades, la naturaleza transitoria de la vista previa y el carácter local de E. Mantiene abierta la reserva factual anterior hasta que exista una comprobación posterior o se acote expresamente la afirmación sobre `final-run`.

No observa recepción humana, comprensión vecinal, lector de pantalla, dispositivos físicos ni otros motores. La carrera de lecturas de archivos sigue implementada pero no ensayada específicamente, como declara el README. Estas limitaciones no se transforman en fallos inventados ni en solicitudes de cambios fuera del encargo.

## Seguimiento del constructor · reserva cerrada mediante evidencia posterior

Se conserva íntegra la revisión anterior y `final-run`. El constructor reforzó `scripts/verify-continuity.cjs` y ejecutó únicamente el modo focalizado `CLAROS_SCOPE=focused` con comprobación del foco visible. El [resultado posterior](../../examples/claros-continuidad/evidence/post-review-focused-run/results.json) registra **8/8 PASS** sobre los mismos hashes de los siete archivos de producto. Ninguno se modificó para satisfacer el instrumento.

La preparación esperó la incorporación confirmada de referencias y el evento `close` efectivamente procesado, con foco devuelto a Intención; no utilizó un sleep. Después comprobó literalmente en DOM, IndexedDB y revisión vigente de historial:

- Intención: `Averiguar qué puedo conservar de mi macetero`.
- Notas: `Ya he medido mi espacio. Esta nota debe poder recuperarse.`

Abrir la copia conservó el documento completo. Adoptar la versión elegida añadió una única revisión de Notas; Intención y su cabeza, identidad, referencias y estado de fuente no cambiaron. La revisión de la nota previa no vacía y todas las demás entradas históricas conservaron exactamente su contenido y metadatos. Tras recargar, la nota previa seguía en el historial visible. Se verificó también el foco dentro del viewport.

La [preparación capturada](../../examples/claros-continuidad/evidence/post-review-focused-run/prepared-writing.png), la [adopción](../../examples/claros-continuidad/evidence/post-review-focused-run/after-choice-viewport.png) y el [historial posterior](../../examples/claros-continuidad/evidence/post-review-focused-run/exact-previous-note-in-history.png) se inspeccionaron visualmente. El informe enlaza los valores antes/después, conserva el registro de foco y hashes y comprueba que los ocho archivos de `final-run` permanecieron byte por byte.

**Cierre:** esta ejecución subsana la insuficiencia factual de preparación señalada por la revisión. No convierte el antiguo `final-run` en una prueba distinta, ni establece causalidad general sobre el retorno de foco del canon. Las reservas restantes conservan su alcance. No se repitió la batería completa ni se reabrió la auditoría RC2.

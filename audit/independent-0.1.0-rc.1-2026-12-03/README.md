# Auditoría independiente — VALIRIS Creative Engine 0.1.0-rc.1

Auditoría cerrada el **3 de diciembre de 2026** sobre la candidata
[`051a01726708b41572b0d70864e7a079ac48a73c`](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/tree/051a01726708b41572b0d70864e7a079ac48a73c).

## Dictamen y alcance

**FAVORABLE CON RESERVAS NO BLOQUEANTES** para la suficiencia intelectual,
la integridad documental y la preparación y el uso mediante lectura explícita de archivos.

- **Funcionamiento nativo:** no concluyente, por bloqueo anterior a la inicialización.
- **Eficacia creativa comparativa:** no demostrada.
- La aceptación definitiva sigue siendo una decisión del propietario.

## Entregables

| Archivo | Contenido |
|---|---|
| [VALIRIS_auditoria_integral.pdf](deliverables/VALIRIS_auditoria_integral.pdf) | Informe completo de 93 páginas. |
| [VALIRIS_registro_auditoria.html](deliverables/VALIRIS_registro_auditoria.html) | Registro consultable; descargar y abrir localmente para utilizar las búsquedas y filtros. |
| [VALIRIS_auditoria_integral.json](deliverables/VALIRIS_auditoria_integral.json) | Resultados, evaluaciones originales y normalizadas, localizadores, cobertura y comprobaciones. |
| [VALIRIS_expediente_auditoria.zip](deliverables/VALIRIS_expediente_auditoria.zip) | Expediente completo original entregado al propietario. |

El registro incluye **62 elementos de conocimiento y 264 destinos**, **54 correspondencias
contractuales**, **ocho ejercicios originales** y **cinco nuevas ejecuciones creativas**.
La evaluación ciega del contraste N01 se conserva como tarea adicional.

## Evidencias consultables

- [Síntesis y dictamen](evidence/narrative.md).
- [Hallazgos y límites](evidence/findings-synthesis.json).
- [Registro de conocimientos](evidence/knowledge-normalized.json).
- [Correspondencias contractuales](evidence/contracts-normalized.json).
- [Cobertura efectiva](evidence/coverage-normalized.json).
- [Evaluaciones de las especializaciones](analysts/).
- [Consignas, respuestas originales, recursos y evaluación de ensayos nuevos](experiments/).
- [Comprobaciones técnicas](technical/).
- [Scripts utilizados](scripts/).
- [Mandato original de auditoría](sources/owner-audit-mandate.txt).

## Publicación autorizada posterior al cierre

Rama de publicación: **`audit/independent-rc1-2026-12-03`**. La auditoría se conserva
en esta carpeta aislada de una rama independiente. Su publicación no integra cambios en `main`.

Esta carpeta se publica por instrucción expresa del propietario: **«puedes subirlo en
carpeta aislada»**. La autorización se refiere a incorporar la auditoría y sus evidencias.

Los cuatro entregables se conservan **idénticos, byte a byte**, a los entregados antes de
esta publicación. Cuando el informe, el mandato o el expediente indican que no se
modificó GitHub, describen el mandato y el estado al cierre de la auditoría. La autorización
posterior permite esta incorporación aislada. Publicar el informe no modifica el dictamen
ni constituye una aceptación definitiva de la colección.

[PUBLICATION.json](PUBLICATION.json) conserva el alcance de publicación y las identidades
de los cuatro entregables. [MANIFIESTO_SHA256.json](MANIFIESTO_SHA256.json) es el manifiesto
del expediente original, cuyos 134 miembros registrados se han verificado al extraerlo.
[SHA256SUMS](SHA256SUMS) registra todos los archivos de esta carpeta salvo el propio listado.

Los archivos de evidencia están también descomprimidos para su lectura en GitHub. Los
informes enlazan las fuentes mediante revisiones fijas. Los programas se entregan como
evidencia del método; antes de reejecutarlos deben revisarse sus rutas y dependencias.

# S006 — MengTo / audit-reference-originality

Estado: estudio documental completo de los cinco archivos pertinentes identificados; no ejecución, no validación experimental, no incorporación automática.

## Fuente y alcance

- Repositorio: [MengTo/Skills](https://github.com/MengTo/Skills), commit observado `a207db3baf42c07aa13323ee6830da1081da4a24` (2026-12-01).
- Unidad: [agent-skills/codex/audit-reference-originality](https://github.com/MengTo/Skills/tree/a207db3baf42c07aa13323ee6830da1081da4a24/agent-skills/codex/audit-reference-originality).
- SKILL.md: blob `ed6aaf9d0a5052f692cc615fa9ad59f7c189a4d1`.
- agents/openai.yaml: `4b6280b25a7a145d0a7c381c9c1d1ae2ae6d8d5c`.
- references/audit-rubric.md: `76eb1b4b66ed6ee3439a3c73f29dee25628dc0f0`.
- scripts/build_evidence_inventory.py: `5fd6717263058eeaaf55375f802d35d235fc7f63`.
- LICENSE raíz: `b3a5f823a69b4b010f92930ac09e8a776daf65c6`, MIT, Meng To 2026.
- Lectura integral de instrucciones, rúbrica, configuración, código y licencia. No hay tests observados dentro de esta unidad. Los hallazgos del código son inspección estática, no resultados de ejecución.

## Qué resuelve realmente

La unidad audita una experiencia digital existente frente a referencias declaradas. Su propósito no es inventar mejores conceptos ni certificar originalidad mundial; es documentar solapamientos, procedencia, incertidumbre y alcance de la comparación. Exige evidencia de ambos lados y distingue observación de inferencia. Separa similitud en vocabulario visual corriente de semejanza en una combinación distintiva. No convierte similitud en conclusión jurídica ni presupone autorización para modificar archivos.

La rúbrica ordena señales por evidencia: coincidencias exactas de bytes o historia, coincidencias textuales, nombres/cifras, frames o imágenes, combinación distintiva y estilo genérico. El orden es útil como orientación, no como prueba de infracción. Un archivo idéntico puede ser un recurso autorizado; una transformación sin coincidencia exacta puede seguir conservando una firma reconocible. Derechos, atribución, similitud y originalidad son ejes diferentes.

## Inspección del mecanismo técnico

El script genera pistas comparativas sobre raíces explícitas de proyecto y referencias:
- inventario recursivo por extensión; excluye .git, node_modules, .next, build, dist y otras carpetas; omite .DS_Store;
- SHA-256 de archivos en bloques, coincidencia de nombres base sin distinción de mayúsculas;
- texto hasta 2.000.000 bytes, decodificación UTF-8 ignorando errores;
- conjuntos de secuencias de ocho tokens normalizados; candidato si comparte al menos tres y el máximo de los dos porcentajes de contención alcanza 12%;
- coincidencia de tokens numéricos con expresión regular; hasta 50 valores comunes;
- coincidencia histórica exacta de objetos Git alcanzables desde las referencias locales: rev-list --objects --all y hash-object --stdin;
- informe de coincidencias y muestras, no un análisis semántico o visual.

### Fallos y límites del mecanismo

1. No compara píxeles, composición, audio, vídeo, movimiento ni DOM renderizado. Esas comprobaciones requieren artefactos y revisión adicional. La ausencia de coincidencias no prueba diferencia visual.
2. Archivos de licencia, boilerplate, pruebas negativas o nombres funcionales producen coincidencias legítimas. Los umbrales de tokens omiten texto corto, reformulación, traducción y archivos grandes; son heurísticas, no probabilidades de copia.
3. Cifras sin contexto ni unidades normalizadas generan falsos positivos; nunca justifican sustituir datos por números inventados.
4. Etiquetas basadas en basename de raíz pueden colisionar y sobrescribir contadores de referencias. Las muestras de secuencias provienen de iteración de conjuntos: ordenar después de seleccionar no garantiza muestras deterministas.
5. Git sólo prueba objetos exactos alcanzables en historia local disponible. Repositorios shallow, contenido transformado, despliegues remotos y errores de Git requieren estado desconocido; devolver lista vacía al fallar no significa que no haya coincidencias.
6. La exclusión de build/dist puede dejar fuera salidas que la propia auditoría pide verificar. Debe delimitarse y examinarse aparte el artefacto desplegado.
7. No se debe ejecutar sobre repositorios privados amplios sin alcance autorizado. Referencias simbólicas, rutas absolutas y muestras de texto merecen control de contención y privacidad. El informe no debe publicarse indiscriminadamente.
8. No se observa validación empírica de sensibilidad, especificidad o eficacia de umbrales. El script no puede ser el criterio de aceptación de originalidad.

## Extracción para VALIRIS

### K01 — Procedencia explícita de referencias y estado de captura
**Destino: ambos motores.** Registrar qué se toma de cada referencia, su función, qué fuente se vio y cuándo; conservar captura original y distinguirla de versión actual. 
**Ejemplo:** una biblioteca inspirada en señalética ferroviaria toma la claridad de relaciones destino/andén, no la identidad de una empresa concreta; documenta el principio y sus límites.
**Condición:** cuando una referencia material pueda condicionar decisiones o derechos, no burocracia de cada estímulo cotidiano.
**Contraejemplo:** guardar únicamente URL de inspiración y concluir después que su diseño actual es exactamente la referencia original.

### K02 — Diferencia entre vocabulario compartido y firma compuesta
**Destino: Creative y Realization.** Comparar relaciones distintivas, secuencia, composición, comportamiento y voz; no penalizar convencionalidad útil de un elemento aislado.
**Ejemplo:** una lista lateral es común; la misma jerarquía, transiciones, iconografía peculiar, tono y organización de contenidos de una referencia concreta puede merecer examen.
**Límite:** semejanza estructural no prueba copia ni falta de valor. No obliga a evitar patrones accesibles.

### K03 — Transformación material de una referencia
**Destino: Creative (P01/P06/P07).** Preguntar qué problema resuelve la relación observada y qué decisión nueva se deriva de la necesidad propia. Cambiar color o radios sin reconsiderar la composición no garantiza transformación relevante.
**Ejemplo:** de una carta náutica tomar el principio de representar incertidumbre de posición; aplicarlo a relatos de memoria familiar mediante intervalos temporales y procedencia, sin replicar apariencia náutica.
**Vínculo:** profundiza R02 (transferencia de estructura), no es una técnica independiente validada.
**Contraejemplo:** imponer metáfora o apariencia completamente distinta cuando el usuario necesita una convención reconocible.

### K04 — Evidencia bilateral y alternativas explicativas
**Destino: ambos motores, especialmente revisión.** Una crítica de semejanza debe indicar rasgo concreto en referencia y candidato, coincidencia, diferencia, explicaciones alternativas y cobertura. Separar hechos comprobados, interpretación y lo que no pudo examinarse.
**Ejemplo:** mostrar qué secuencia de estados y tratamiento de una ficha coinciden y qué se derivan de una tarea compartida; no emitir veredicto por impresión global.
**Condición:** material suficiente; no simular evidencia de la referencia no disponible.

### K05 — Inventario técnico como detector de pistas, no juez
**Destino: Realization Engine.** Huellas exactas, comprobación textual contextual, inventario de activos y revisión de historia pueden facilitar inspección humana. Mantener identificadores únicos de referencia, alcance, errores explícitos y comparación renderizada complementaria.
**Límite:** no copiar automáticamente umbrales, regex ni script; requerir pruebas de casos positivos, negativos y fallos antes de cualquier adopción técnica.

### K06 — Reparación material, procedencia y exposición histórica
**Destino: Realization Engine.** Resolver problemas concretos en lugar de disimularlos. Separar lo actualmente desplegado, lo históricamente registrado y los derechos de uso. Sustituir recurso no autorizado por recurso legítimo, conservar atribución cuando corresponda.
**Límites:** no reescribir historia, borrar evidencia o modificar trabajo del usuario por defecto; no inventar hechos comerciales ni datos personales para diferenciar cifras; no declarar situación legal sin evaluación pertinente.

## Decisión provisional

Retener seis formulaciones candidatas, no seis nuevas responsabilidades. K02–K03 profundizan la diferenciación y transferencia ya estudiadas. K01, K04, K05 y K06 aportan disciplina de verificación para Realization. El valor diferencial principal es separar la crítica de originalidad de la acusación estética sin evidencia y de la coincidencia técnica automática. No hay prueba de que activar esta skill aumente la calidad de conceptos. No adoptar su severidad como umbral normativo, ni importar la auditoría exhaustiva a todas las tareas de Creative.

Lectura: 5/5 archivos pertinentes identificados. Código no ejecutado. Evaluación experimental y comparación con otras unidades: pendientes. 

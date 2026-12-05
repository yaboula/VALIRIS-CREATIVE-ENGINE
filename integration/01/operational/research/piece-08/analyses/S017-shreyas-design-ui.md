# S017 — shreyas-makes / design-ui

Fecha de estudio: 2026-12-02. Registro histórico 0068. Unidad seleccionada al completar la dependencia obligatoria de [S013](S013-shreyas-design-critique.md); se reconoce como responsabilidad propia de concepción y realización frontend, no como una segunda lectura independiente de sus referencias compartidas. Sin adopción ni ejecución.

## Fuente y cobertura

[Entrada fijada](https://github.com/shreyas-makes/agent-skills/blob/3864a12cc72e5b74d77ab898a2102bad9a433ac1/design-ui/SKILL.md), blob e2350cb924836ca91fc38ea7f7ea42b10dd252e0. Commit 3864a12cc72e5b74d77ab898a2102bad9a433ac1, árbol 65424a61925498e7843de79df3759674eaf7d713 recuperado sin truncamiento. La entrada coincide con la fila 0068 del inventario histórico.

Se leyeron íntegramente los ocho archivos bajo design-ui, la dependencia meta-design-setup/SKILL.md y README.md: diez archivos pertinentes, compartidos con el inventario de S013. Los siete archivos de referencia y sus blobs exactos constan en la tabla de [S013](S013-shreyas-design-critique.md); su directorio fijado es [design-ui/reference](https://github.com/shreyas-makes/agent-skills/tree/3864a12cc72e5b74d77ab898a2102bad9a433ac1/design-ui/reference). Ningún script, fixture, imagen o eval propio aparece en este directorio. Los ejemplos CSS/HTML/JS se leyeron estáticamente, sin ejecutarlos. Las recomendaciones de librerías externas son enlaces de herramientas, no evidencia leída ni dependencias instaladas.

La entrada declara Apache 2.0 y procedencia de Anthropic, remitiendo a NOTICE.md; no se localizó ese aviso ni licencia raíz o de unidad en el árbol. README no documenta atribución adicional. Las coincidencias de vocabulario y .impeccable.md sugieren examinar un linaje relacionado, pero no prueban identidad con la versión actual de Impeccable; cuatro blobs comparados no coinciden. No afirmar una cadena histórica verificada ni recomendar reutilización literal. La licencia declarada se distingue de la cobertura documental incompleta de atribución.

## Reconstrucción de la lógica

Design-ui sirve a construcción o rediseño sustancial de interfaces, páginas y artefactos frontend. Obtiene contexto de audiencia, casos de uso y tono, selecciona una dirección estética clara y luego exige código funcional y refinado. Deriva decisiones de tipografía, color, espacio, detalles, movimiento, interacción, adaptación y texto de siete referencias. Incluye routing hacia unidades de auditoría o ajustes focales; ese routing pertenece a la colección fuente y no se adopta.

La instrucción mezcla tres niveles: intención artística y diferenciación; heurísticas de composición y conducta; implementación CSS y HTML. La calidad se juzga contra un conjunto de vetos estilísticos y contra una prueba subjetiva de apariencia de IA. La fuerza normativa varía poco entre una recomendación estética, una técnica de rendimiento y una afirmación atribuida a WCAG, aunque sus justificaciones y ámbitos son muy diferentes.

Las referencias añaden contenido relevante que no cabe inferir de la entrada: métricas de fuentes de respaldo, números tabulares, alineación óptica, área operable distinta de tamaño gráfico, modalidades de entrada distintas del ancho de pantalla, semántica de estados, roles cromáticos, secuencias de carga y precisión de texto. Su valor más concreto está en oficio y realización. No desarrollan de forma equivalente invención funcional ni arquitectura de productos complejos.

## Crítica de los mecanismos

### Dirección expresiva, exclusividad y convenciones

La fuente defiende intención y precisión, tanto minimalistas como maximalistas. A la vez exige evitar fuentes frecuentes, colores, retículas y curvas de movimiento, y no converger nunca entre generaciones. Esa diversidad impuesta puede desconectar una decisión del producto y producir los clichés de segundo orden ya señalados por S007. La convención puede sostener reconocimiento y continuidad; el carácter no depende de excluir la tipografía neutral ni de una única audacia.

La exigencia de un rasgo memorable no es una medida de identidad reconocida. Sin una realización y observación adecuadas, solo se puede evaluar coherencia y potencial expresivo. P07 y S001-K04 permiten modular la intensidad sin imponer un hero ni una cantidad de efectos.

### Relaciones perceptivas frente a recetas numéricas

La proximidad, la escala, el peso y el espacio pueden hacer legibles relaciones, pero la referencia convierte a menudo sus ejemplos en universales: base de 4 puntos, relación de tamaños 3:1, número de tamaños, escala modular y porcentajes cromáticos. No son condiciones necesarias de buena representación. Una tabla experta puede necesitar diferencias pequeñas y estables; una partitura visual puede depender de una alineación matemática que un ajuste óptico local alteraría.

El contraste entre caja geométrica y apariencia de una letra, o entre icono visible y área operable, sí introduce preguntas concretas de realización. Se retienen abajo con límites. No se concluye que todo elemento deba desplazarse una cantidad fija o que cualquier espacio libre pueda absorber un blanco táctil.

### Color: roles útiles y afirmaciones excesivas

Separar primitivas y roles semánticos ayuda a mantener la relación entre estado y representación al cambiar tema. Esto ya está en S010-K03. OKLCH ofrece un instrumento de manipulación cromática, pero un espacio aproximadamente perceptual no garantiza contraste, armonía, legitimidad cultural ni equivalencia perceptiva absoluta. Las frases sobre grises muertos, negros inexistentes en la naturaleza o cohesión subconsciente son justificaciones del autor, no evidencia verificada.

La propia referencia llama incorrecta a la transparencia general y recomienda transparencia para texto sobre fondos de color en otro apartado. El resultado depende del fondo efectivo y debe verificarse en composición. No adoptar reglas cromáticas globales ni inferir la legibilidad por el nombre del espacio de color.

### Conducta, recuperación y condiciones de entrada

La entrada propone actualización optimista general; la referencia la acota a acciones de bajo riesgo. Esa condición importa. Una señal inmediata puede confirmar recepción de una intención sin fingir que el cambio remoto ya se confirmó. La regla undo antes que confirmación necesita el alcance real de la reversión, como S003-K02: diferir borrado hasta terminar una notificación no basta para resolver consecuencias compartidas o accesibilidad temporal.

Hover, foco, active, loading y estado de negocio no son una lista obligatoria de ocho estados para cualquier control. Un control que no envía datos no necesita un éxito ficticio; un enlace no debe parecer una transacción en curso. Los ocho rótulos son preguntas, no una máquina de estados universal. Los ejemplos de popover, inert y roving tabindex son fragmentos; no demuestran por sí solos semántica completa, foco, teclado ni recuperación.

La referencia responsive sí separa geometría de modalidad: un tablet con teclado y un portátil táctil impiden deducir entrada a partir de ancho. Es una concreción útil de P05/P06 y S010-K08, no una capacidad independiente. Las consultas CSS tampoco sustituyen conocer todos los dispositivos disponibles o garantizar alternativa: una misma sesión puede combinar entradas.

### Movimiento y texto: significado antes que persuasión

Se prescriben duraciones, curvas y reglas sobre espera percibida con afirmaciones psicológicas sin fuentes en el documento. No se aceptan como leyes: tampoco el umbral universal de 80 ms, el porcentaje de trastornos vestibulares o la causalidad atribuida al efecto de una curva. No se hace aquí una revisión médica de esos datos porque no se utilizan para retener conocimiento; el principio de respetar preferencias de movimiento no depende de esas cifras.

La orden transform/opacity solamente convive con una excepción grid-template-rows que no demuestra ausencia de trabajo de layout. Se conserva la necesidad de probar rendimiento real, no una promesa absoluta. Añadir espera para sugerir esfuerzo puede falsear el servicio y contradice la recuperación honesta de S002.

UX writing ofrece claridad de objeto, acción y consecuencia, ya desarrollada por S001-K05. Sus equivalencias fijas entre delete/remove o su sustitución sistemática de cancel pueden ser incorrectas según el modelo del producto. El texto «estamos investigándolo» no debe inventar una actuación real. Un vacío puede ser resultado correcto, no onboarding. Los porcentajes de expansión por idioma no describen todas las cadenas ni escrituras; hacen falta contenidos reales para evaluar composición.

## Contraste normativo selectivo

Estas verificaciones corrigen afirmaciones materiales que podrían transferirse erróneamente. No constituyen una auditoría exhaustiva de accesibilidad de la skill ni certifican una interfaz.

| Afirmación de la referencia | Contraste primario consultado el 02-12-2026 | Consecuencia |
|---|---|---|
| Texto grande definido como 18px o 14px bold. | WCAG 2.2 define large scale mediante 18 puntos o 14 puntos en negrita, con equivalencia para CJK: [definición normativa](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#dfn-large-scale). | Confusión de unidades; no trasladar su tabla literalmente. |
| Menos de 16px en móvil incumple WCAG. | [1.4.4](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html) establece ampliación hasta 200% sin pérdida, con excepciones indicadas; no impone allí un tamaño base de 16px. | Distinguir recomendación de legibilidad y criterio normativo. |
| Área de 44px como mínimo universal. | [2.5.8 AA](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) usa 24×24 CSS px y excepciones de espacio/equivalencia/inline/control de agente/esencialidad; [2.5.5 AAA](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html) usa 44×44 con sus excepciones. | Conservar nivel, alcance y excepciones; 44 puede ser orientación propia, no descripción universal de AA. |
| Tabla presenta 4,5:1 como objetivo AAA universal de componentes/iconos. | [1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) es AA y exige 3:1 para información visual necesaria de componentes/estados y gráficos, con excepciones. | La fila de autor no acredita un requisito AAA general adicional de 4,5:1. |

La precisión de estos contrastes importa más que reemplazar una lista de números por otra: antes de reusar cualquier regla debe saberse qué información o acción protege, a qué nivel se refiere y qué prueba puede sostenerla.

## Unidades de conocimiento candidatas

### S017-K01 — Separar tamaño perceptible y superficie operable sin alterar relaciones ni crear colisiones

**Fuente:** spatial-design, apartados Optical Adjustments y Touch Targets vs Visual Size; interaction-design, foco y alternativas. **Destino:** principalmente Realization; Creative P05/P06 como condición de viabilidad y de acceso de una representación.

**Escenario y mecanismo:** un elemento puede tener una marca visual pequeña por densidad o precisión y requerir otra superficie para localizarlo o activarlo. Separar marca, caja, área operable y foco; examinar qué objeto selecciona cada zona, si hay solapamientos, si cambia el referente y cómo se opera con otras entradas. Elegir mayor área, agrupación, zoom, selección contextual u otra representación según la tarea; no aplicar un pseudo-elemento indiscriminadamente.

**Contribución potencial:** concreta el criterio general de continuidad de tarea de S003-K06 y de representación operable de P06. Su delta es hacer explícita la diferencia entre geometría visible y geometría de acción, que una captura no revela. No es evidencia de mejora creativa.

**Ejemplo original:** en una línea temporal para comparar restauraciones de un objeto, varias intervenciones se representan como marcas estrechas. Un foco y una zona de selección más amplios pueden facilitar elegir la intervención, pero si dos zonas se solapan se muestra una elección contextual estable o una vista ampliada conservando fechas y relaciones. La ampliación no puede aparentar una duración mayor de la intervención.

**Contraejemplo:** ensanchar de manera invisible todos los puntos de un editor de curvas puede activar el vecino equivocado y volver impreciso un instrumento creativo; elegir una zona ya forma parte del significado espacial. Tampoco mover una letra por alineación óptica autoriza a desplazar el dato o su coordenada.

**Condiciones/límites:** verificar foco, orden y operación real en densidades y entradas pertinentes; respetar esencialidad espacial y tamaños normativos aplicables. No adoptar el valor numérico fijo ni el fragmento CSS como solución validada.

### S017-K02 — Conservar relaciones tipográficas cuando cambian fuente, contenido y medida

**Fuente:** typography, Readability & Measure, Web Font Loading, OpenType Features y Fluid Type; responsive-design, adaptación por contenido. **Destino:** Realization; información para P06/P07 sobre qué relaciones necesita preservar su dirección.

**Escenario y mecanismo:** una dirección puede depender de una diferencia de jerarquía, una alineación numérica o una relación texto–control. Examinar qué cambia mientras carga una fuente, cuando se usa un respaldo, con cifras distintas, aumento de texto o medidas estrechas. Separar lo semánticamente estable de lo expresivamente variable; ajustar familia, métricas, espacio y composición sin fingir identidad de apariencia.

**Contribución potencial:** profundiza una condición material de S010-K02/K08 y S001-K06: no basta declarar una familia o token; su sustitución puede alterar la relación que la concepción necesita comunicar. Es oficio de realización, no algoritmo de belleza ni obligación de una escala modular.

**Ejemplo original:** un comparador de grabaciones muestra tiempos y marcas de procedencia en dos columnas. Cifras tabulares y una fuente de respaldo compatible pueden mantener comparable el tiempo cuando cambia de 09:59 a 10:00, sin que el control de escucha salte o se confunda la correspondencia; títulos extensos pueden reordenar espacio conservando la identidad de cada grabación.

**Contraejemplo:** forzar métricas idénticas a una composición poética o tipográfica cuyo cambio de forma es el propósito puede borrar su valor. Mantener el número de líneas tampoco justifica truncar una advertencia, reducir texto o bloquear ampliación.

**Condiciones/límites:** probar el resultado y contenido reales; no copiar porcentajes de ajuste de la muestra. No asumir que una familia común es inadecuada, que dos familias similares siempre fallan o que fuente fluida/fija determina por sí sola calidad.

## Decisión provisional y pendientes

Retener dos formulaciones como especialización de oficio condicionada y vinculada al patrimonio anterior. Mantener documentales las heurísticas de estilos, escalas, voz y movimiento; excluir vetos universales, cuotas, atribución de autoría por apariencia, supuestos emocionales y routing como método de VALIRIS.

Estado: análisis documental completo de diez archivos pertinentes identificados, con contraste normativo selectivo. Sin efectos medidos, fuentes de herramientas no estudiadas como validación, sin realización de ejemplos y sin adopción. La licencia/atribución histórica mantiene una carencia explícita. La fila 0068 pasa a estudio documental completo; la fila 0074 se registra como dependencia leída de S013/S017, sin convertir meta-design-setup en otra especialización de P08.

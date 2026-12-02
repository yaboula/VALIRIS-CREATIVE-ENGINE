# P08 — Patrimonio provisional para un futuro Realization Engine

Fecha: 2026-12-02. Dossier separado de realización técnica y artística. Recupera el destino pertinente de S011–S020 y lo relaciona con S001–S010; no implementa, instala ni diseña un motor. Las 96 formulaciones siguen en sus expedientes: este dossier **no añade otra serie de K** ni duplica el cómputo.

## 1. Frontera y criterio de conservación

Creative concibe relaciones de valor, experiencia, interacción, representación y dirección artística. Realization tendría que materializar decisiones confirmadas con fidelidad de significado, calidad de oficio y funcionamiento comprobable. Algunos conocimientos atraviesan la frontera con aplicaciones diferentes: decidir qué significa deshacer pertenece a concepción; restaurar efectivamente el estado, agrupar operaciones y devolver orientación pertenece a realización.

El patrimonio previo conserva revisión materializada S001-K06; evidencia y reparación S008; alternativas comparables S005; procedencia y reparación de referencias S006; continuidad accesible S003-K06; y los recursos de color, material, datos, feedback, imagen y adaptación S010-K03–K08. No se repiten ni se sustituyen. Fuentes canónicas: [anexo histórico](12-transfer-knowledge-annex.md), [recapitulación transversal](11-transversal-knowledge-recap.md) y [síntesis incremental](16-incremental-knowledge-synthesis.md).

## 2. Materialidad, tipografía e imagen

| Conocimiento y fuente | Aplicación de realización | Condición, comprobación y límite |
|---|---|---|
| Relaciones tipográficas — S017-K02, S010-K02/K08. | Conservar jerarquía, medida, agrupación y legibilidad bajo fuente real, fallback, ampliación y contenido variable. | Una escala CSS no acredita la relación percibida. Revisar carga, textos largos, idiomas y espacio efectivo. No fijar aquí fuente, tamaño mínimo o ratio universal. |
| Geometría visible y operable — S017-K01. | Ampliar una superficie de acción sin alterar por fuerza el dibujo; mantener identificación, foco y relaciones entre controles. | Dos áreas ampliadas pueden solaparse y volver ambigua la acción. La referencia de plataforma debe verificarse en su contexto; no trasladar pt a px por reflejo. |
| Gramática de ilustración — S012-K01/K02, S010-K07. | Mantener relaciones de línea, forma, volumen, textura y paleta en una familia; ajustar detalle, recorte y contraste a cada uso. | Una ilustración rica a gran tamaño puede perder su sentido como miniatura. Una imagen artística no necesita justificar cada rasgo por utilidad, pero información esencial y alternativas pertinentes deben seguir accesibles. |
| Continuidad expresiva — S011-K03, S015-K02–K04. | Realizar variación coherente entre apertura, lectura, edición, espera y recuperación. | Compartir material no significa repetir composición ni igual intensidad. Verificar escenas concretas, no solo una pantalla de promoción. |
| Disciplina aprendida — S015-K01 y S006. | Mejorar articulación, ritmo o decisión tomando una alternativa como evidencia de oficio, sin copiar motivos o mezclar identidades. | Explicar qué relación se mejora y qué se conserva. La semejanza estilística o un porcentaje de fidelidad no prueban calidad ni originalidad. |

**Ejemplo de aplicación.** En un archivo de memoria sonora, una textura que evoca capas temporales podría mantenerse en superficies de fondo mientras el editor reduce contraste y movimiento para permitir atención sostenida. La identidad puede sobrevivir mediante ritmo, proporción o gesto tipográfico. El contraejemplo es imponer la misma textura animada sobre todas las pistas porque apareció en la portada: conservaría un activo y podría destruir la relación que la dirección pretendía crear.

Esta es una elaboración de aplicación, no una pantalla construida ni evaluada. Los cinco JPG de S011 y las dos imágenes comparativas de S015 se inspeccionaron; su alcance no incluye referencias originales ausentes, interacción ejecutable ni comparaciones controladas.

## 3. Estado, operación y continuidad entre contextos

| Conocimiento y fuente | Aplicación de realización | Riesgo que una comprobación debe resolver |
|---|---|---|
| Foco, selección y compromiso — S016-K01. | Implementar estados diferenciados, entradas equivalentes, indicación y retorno de foco. | Navegar no debe activar por accidente una decisión con consecuencias. Un anillo dibujado no acredita teclado ni accesibilidad. |
| Unidad de reversión — S016-K02, S003-K02. | Agrupar operaciones según intención, nombrar recuperación y restaurar el estado pertinente. | Un historial técnico puede deshacer media acción o restaurar datos sin orientar a la persona. Hay efectos externos que no se revierten automáticamente. |
| Transferencia — S016-K03. | Negociar formato y semántica entre origen y destino, conservar identidad pertinente y ofrecer alternativas al arrastre. | Copia, movimiento y referencia tienen consecuencias distintas. Un gráfico como imagen pierde operaciones de datos; mantener su aspecto no conserva toda su función. |
| Colaboración — S016-K04, S019-K03. | Hacer efectivos roles, permisos, actualizaciones y estado de participación. | Mostrar una invitación no acredita acceso real; quitar acceso no recupera copias ya entregadas. Conflictos simultáneos siguen requiriendo investigación específica. |
| Continuidad de estado — S018-K02/K03/K05, S019-K01/K05. | Hacer corresponder identidades y estados entre vistas, entradas y sesiones según el alcance concebido. | Una vista puede mostrar un dato obsoleto o tratar dos proyecciones como objetos separados. La persistencia técnica no decide por sí sola el significado de continuidad. |

**Ejemplo de aplicación.** En una mesa de edición con lista, mapa y línea temporal, una selección puede ser local a una vista, compartida entre vistas o persistente en la sesión. La decisión debe llegar explícita desde concepción. Realization comprueba que filtros, retorno, cambios de vista y operaciones de edición respetan ese alcance. No se presume que «sincronizar todo» sea más coherente: una comparación paralela puede requerir selecciones independientes.

S018 y S019 proporcionan preguntas para comprobar correspondencia semántica; no son especificaciones de base de datos o gestión de estado. Los wrappers y scripts externos estudiados se leyeron estáticamente. Ninguno se ejecutó ni quedó integrado.

## 4. Representación, granularidad y acceso

S010-K05 ya protege escala, unidades, incertidumbre y comparabilidad. S020 añade selección de relaciones perceptivas, topologías, transformaciones analíticas y cambios de granularidad; S016-K05 exige conservar la pregunta al cambiar de canal.

En realización, esto exige comprobar qué conjunto representa cada vista, cómo se propaga selección o filtrado, qué preserva una agregación, si el layout inventa agrupaciones visuales y cómo puede recuperarse el detalle pertinente. Una reducción para rendimiento tiene consecuencias semánticas si oculta una anomalía, rellena un hueco o cambia un denominador. Cambiar SVG por Canvas o WebGL es una decisión técnica posterior; el número de puntos no basta para decidirla y los umbrales de la fuente no se adoptan sin medición contextual.

**Ejemplo de aplicación.** Una serie ambiental puede resumirse por semana para una tendencia estacional, pero un fallo de sensor requiere conservar huecos y duración. Una alternativa accesible puede ofrecer recorridos por tendencias, regiones y excepciones además de valores. El contraejemplo es una tabla con miles de filas presentada como equivalente a toda operación visual, o una línea suavizada que comunica continuidad inexistente. No se ha construido ni evaluado esa alternativa: es conocimiento candidato para orientar una realización futura.

Las afirmaciones normativas requieren fuente exacta y vigente al aplicarse. S016 registra que la propia página Apple atribuye a WCAG AA una tabla de contraste que no coincide en todos los casos con la definición normativa de texto grande del W3C. El expediente atribuye correctamente la discrepancia; no culpa al extractor por inventarla. El script también elimina material visual y partes de la documentación, por lo que su corpus no sustituye la guía original completa. [S016](analyses/S016-apple-design-skill.md) y [S020](analyses/S020-data-visualization.md) conservan los contrastes primarios y su alcance.

## 5. Verificación, evidencia y procedencia

El patrimonio de S008 exige correspondencia entre afirmación y evidencia. En esta continuación aparecen aplicaciones concretas:

- **Un gate comprueba exactamente lo que ejecuta.** Taste contiene un wrapper que usa un subconjunto de comprobaciones y `consistency --quick`; su PASS no acredita automáticamente todas las pruebas mencionadas en el flujo. Se leyó el código estáticamente, no se observó un PASS real. Véase [S014](analyses/S014-taste-skill.md).
- **Un render acredita un estado visible.** Las comparativas visuales de promoción no prueban interacción, condiciones equivalentes, causalidad o uso real. Las imágenes ausentes de S011 y las pendientes de S007 deben permanecer explícitas.
- **La procedencia debe corresponder a lo que se presenta.** Metadata e informes sobre imágenes o datos provisionales no resuelven lo que un visitante puede interpretar como hecho. La ficha de hechos de Taste es útil; su tensión con avisos prohibidos en página necesita juicio situado, no adopción literal.
- **Una equivalencia de archivo no equivale a equivalencia de unidad.** Entrada idéntica no demuestra iguales referencias, scripts o datos; el cambio de versión de Impeccable no autoriza trasladar cobertura anterior a todo su árbol.

Son especializaciones y críticas de fuentes existentes; no justifican un nuevo framework obligatorio de revisión, un score de belleza ni aumentar por defecto agentes, herramientas o iteraciones.

## 6. Derechos y materiales pendientes

Se conservan análisis propios y metadatos de trazabilidad. No se incorpora el texto íntegro ni activos de las fuentes externas al repositorio VALIRIS. El inventario de permisos es documental, sin convertirlo en asesoramiento jurídico:

| Fuente | Situación observada y límite de reutilización |
|---|---|
| S011 y S012 | Licencias MIT raíz leídas. No autorizan por sí solas referencias futuras de terceros ni cualquier activo externo. |
| S014 Taste | Licencia raíz leída; faltan familias de assets, ejemplos y créditos. La licencia del código no resuelve por sí sola todos los activos. |
| S015 Impeccable | LICENSE y NOTICE leídos; se declaran procedencias y licencias diferenciadas. No asumir licencia uniforme para fuentes, herramientas y materiales asociados. |
| S016 Apple | MIT para la skill y materiales propios según distribución; README distingue copyright de Apple para HIG. Textos extraídos no equivalen a activos originales libremente reutilizables. |
| S013/S017/S018 | Declaraciones parciales o ausencia de aviso global aplicable; no queda resuelta reutilización literal de la unidad. Las equivalencias de cuerpo no conceden permisos. |
| S019 OOUX | LICENSE MIT leído para esta adaptación. No atribuirle autorización o integridad de todo el material oficial OOUX/ORCA. |
| S020 | No se localizó licencia aplicable. Se conserva análisis original; no se recomienda copia literal. |

El [registro reconciliado](14-candidate-reconciliation.md) y los manifiestos mantienen versiones y estados. Las lecturas pendientes de Taste, Impeccable, Apple y otras candidatas pueden aportar oficio valioso, pero no están incorporadas por anticipado. La selección de librerías, parámetros, sistemas de tokens o mecanismos de ejecución queda fuera de esta fase. Este dossier conserva patrimonio para que la futura realización pueda deliberarse con conocimiento y sin perder las diferencias entre concebir, materializar y comprobar.

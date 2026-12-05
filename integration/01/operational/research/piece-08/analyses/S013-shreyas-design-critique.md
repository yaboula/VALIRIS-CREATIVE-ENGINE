# S013 — shreyas-makes / design-critique

Fecha de estudio: 2026-12-02. Registro histórico 0053, anteriormente lectura parcial. Estudio documental de la unidad y sus dependencias textuales pertinentes; sin ejecución, adopción o evaluación de eficacia. P01–P07 permanecen cerradas.

## Identidad, versión y alcance

[Instrucción fijada](https://github.com/shreyas-makes/agent-skills/blob/3864a12cc72e5b74d77ab898a2102bad9a433ac1/design-critique/SKILL.md), blob 0eee8225d7d186da511c01d4331a372e36d378ea. La consulta de commits/main devuelve 3864a12cc72e5b74d77ab898a2102bad9a433ac1, fechado 2026-07-16T21:19:13Z; esa es la fecha del commit consultado, no una fecha de publicación de la skill inferida. Árbol 65424a61925498e7843de79df3759674eaf7d713, completo sin truncamiento. El blob de la entrada coincide exactamente con el de la fila 0053: se completa lectura, no se presenta una versión nueva.

La unidad canónica es design-critique/SKILL.md, no toda la colección ni otra design-critique homónima. Requiere design-ui y su protocolo de contexto; este remite a meta-design-setup cuando falta contexto. Las siete referencias de design-ui condicionan las reglas contra las que se pide criticar. Por eso se leyeron también; design-ui tiene responsabilidad propia y se estudia separadamente en [S017](S017-shreyas-design-ui.md). La lectura compartida no es una corroboración independiente.

### Inventario de cobertura

Todas las rutas de la tabla son del commit fijado. Los enlaces se resuelven desde [el árbol de la colección](https://github.com/shreyas-makes/agent-skills/tree/3864a12cc72e5b74d77ab898a2102bad9a433ac1).

| Ruta | Blob | Cobertura y función |
|---|---|---|
| design-critique/SKILL.md | 0eee8225d7d186da511c01d4331a372e36d378ea | Leído íntegro; instrucción propia. |
| design-ui/SKILL.md | e2350cb924836ca91fc38ea7f7ea42b10dd252e0 | Leído íntegro; dependencia normativa explícita. |
| design-ui/reference/typography.md | fc201c8a6f7736ef23594fcaf079ed23f306dee3 | Leído íntegro. |
| design-ui/reference/color-and-contrast.md | 77aaf03296ef84f3699268dab9c605502c883938 | Leído íntegro. |
| design-ui/reference/spatial-design.md | 27c8e74f3d6a3a52133d28d9e07f76b717bc67bc | Leído íntegro. |
| design-ui/reference/motion-design.md | eff2788b4aea3b159f3819bdde97c827204fd32d | Leído íntegro. |
| design-ui/reference/interaction-design.md | 10a77564bc2d3e860fa9c78a45c29fda5cd2d28e | Leído íntegro. |
| design-ui/reference/responsive-design.md | 74f5a10013f1f37e1938c20b9274be927d82db81 | Leído íntegro. |
| design-ui/reference/ux-writing.md | 42109217a651769c6a9de4475a87cc2855581f6a | Leído íntegro. |
| meta-design-setup/SKILL.md | a0909417d6a1adf8780eb5d8320d04a1b786cfad | Leído íntegro como dependencia de preparación; no activado. |
| README.md | aec2fa34ca3d2523b0f7615f91cd5dc8bad555cd | Leído íntegro para organización/procedencia. |

Son once archivos textuales, varios compartidos con S017 y leídos una vez. No hay scripts, imágenes, fixtures ni evals propios bajo design-critique. Los comandos de reparación sugeridos (design-motion, design-audit, etc.) son destinos opcionales del informe, no dependencias ejecutadas: no se atribuye lectura ni efecto de esas otras unidades. No se inspeccionó una aplicación real.

**Licencia y linaje:** no se localizó LICENSE ni NOTICE aplicable a design-critique en la raíz o su directorio. Design-ui declara Apache 2.0 y atribución a una skill de Anthropic, remitiendo a NOTICE.md, pero ese archivo no aparece en el árbol consultado; otras licencias dentro de otras skills no se extienden automáticamente a esta. El uso de .impeccable.md y vocabulario coincidente es pista de linaje, no prueba de derivación exacta. La comparación del árbol actual de Impeccable realizada en esta tanda no halló identidad de los blobs de entrada, tipografía, color e interacción. Procedencia histórica precisa pendiente; no recomendar reutilización literal. El análisis documental se conserva como elaboración propia y enlaces.

## Reconstrucción del mecanismo real

La skill se anuncia para crítica rápida y focal de producto/UX, separada de implementación y auditoría amplia. Su preparación exige audiencia, casos de uso, personalidad y finalidad. Después propone examinar diez dimensiones: apariencia genérica atribuida a IA, jerarquía, arquitectura informativa, resonancia emocional, descubribilidad, composición, tipografía, color, estados y voz. La primera tiene prioridad explícita sobre las demás y se aplica contra todos los vetos de design-ui.

La salida prescrita comienza por un veredicto binario de apariencia de IA, continúa con impresión global, dos o tres fortalezas, tres a cinco problemas priorizados, detalles menores y preguntas. Cada problema debe expresar rasgo, consecuencia, arreglo y comando de reparación. El mecanismo efectivo es una crítica de artefacto existente guiada por una biblioteca de heurísticas; no genera por sí mismo mecanismos funcionales, modelos conceptuales ni evidencia de experiencia.

Hay tensión entre el alcance anunciado de crítica focal y la exigencia de recorrer todas las prohibiciones de una dependencia extensa. También entre el énfasis en intención/contexto y la prioridad de clasificar una apariencia como atribuible a IA. La práctica puede aportar observaciones precisas, pero el formato dirige la atención hacia conformidad estilística y a reparaciones ya empaquetadas en comandos.

## Crítica y contraste con el patrimonio VALIRIS

### Autoría aparente y calidad del diseño son afirmaciones diferentes

La pregunta de si alguien creería que una interfaz fue hecha por IA no observa originalidad, valor ni pertinencia. Ni siquiera prueba su procedencia sin una comparación independiente con condiciones y participantes definidos. Un diseño excelente puede usar Inter, una cuadrícula o cristal; uno mediocre puede evitar todos esos recursos. Anteponer ese veredicto puede desviar una crítica de representación o de mecanismo hacia la eliminación de señales frecuentes.

Ejemplo propio: una herramienta de comparación de ediciones musicales puede necesitar columnas simétricas, tipografía neutral y numeración estable para localizar variaciones. Penalizar esos rasgos por parecer generados puede empeorar su lógica. El contraejemplo complementario es una landing intercambiable donde una cuadrícula idéntica no expresa ninguna relación relevante: ahí hay una pregunta de pertinencia, sin necesidad de diagnosticar autoría. S001-K01, S006-K02, S007-K01/K03/K06 ya contienen las distinciones útiles.

### La evidencia disponible limita la clase de crítica

Un mockup permite examinar organización y contraste medible de pares concretos; no demuestra que la navegación sea intuitiva, que un público se sienta identificado o que el flujo conserve estado. La resonancia emocional declarada por el autor de la interfaz es una intención; la reacción del crítico es juicio situado. La regla de encontrar una acción en dos segundos no equivale a usabilidad ni sirve por defecto a un espacio profesional con varias tareas simultáneas. S008-K02 y S009-K01/K03 ya delimitan esas inferencias.

### Las recomendaciones generales necesitan reconstruir la causa

Las preguntas sobre vacíos suponen que deben enseñar una acción; las de éxito, guiar un siguiente paso. Un vacío por filtro, permiso o ausencia de incidencias puede pedir otra cosa. Un cierre valioso puede ser abandonar el producto. Las etiquetas y la composición deben expresar realidad, no rellenar el informe con oportunidades. S003-K03 y S002-K03 evitan tratar toda ausencia como déficit o toda conclusión como celebración.

La arquitectura informativa se inspecciona mediante preguntas amplias sobre agrupación, opciones y orientación, sin un procedimiento especializado para reconstruir entidades, relaciones, tareas concurrentes o espacios no lineales. Es una lente general de revisión, no cobertura nueva de la prioridad de arquitectura de experiencia.

### Preservar fortalezas ayuda; una cuota de elogios no aporta criterio

La exigencia de explicar qué funciona y por qué puede proteger valor durante revisión, pero ya está desarrollada en S009-K02. No hay motivo para forzar dos o tres fortalezas, tres a cinco problemas ni un comando por hallazgo. Un problema causal único puede ser decisivo; una observación artística puede requerir explorar y no ejecutar de inmediato un ajuste. La franqueza no elimina la necesidad de reconocer incertidumbre.

### La preparación contiene un conflicto real

Design-ui afirma que solo el creador puede proporcionar contexto y prohíbe inferirlo del código. Meta-design-setup ordena primero leer README, documentación, activos, tokens y componentes para inferir lo disponible, y preguntar solo lo que falte. No debe trasladarse esa contradicción a VALIRIS. Contexto explícitamente documentado, patrón existente, inferencia y decisión del propietario tienen diferente autoridad; la conservación de decisiones en P01–P07 ya ofrece una base más precisa.

Los errores normativos y generalizaciones de las referencias de design-ui se documentan en S017. Una crítica que las consume como normas puede reproducirlos; no se concluye por ello que todas sus observaciones sean incorrectas.

## Aportación, conservación y exclusión

| Contenido de esta fuente | Relación con patrimonio existente | Decisión |
|---|---|---|
| Rasgo–consecuencia–arreglo y prioridad | S009-K04, S003-K07 | Conservar vínculo, no duplicar como hallazgo nuevo. |
| Reconocer fortalezas | S009-K02 | Ya cubierto. |
| Jerarquía y atención situada | S009-K03, S010-K02 | Preguntas útiles; no adoptar intervalo fijo. |
| Contexto de audiencia, intención y significado | P01–P07, S001-K02, S002-K01 | Base ya existente; distinguir evidencia de inferencia. |
| Antigenericidad | S001-K01, S007-K01–K04 | Reinterpretación contextual disponible; rechazar veredicto de autoría y blacklist. |
| Revisión de causas de estado | S003-K03, S009-K04 | Preservar las distinciones previas, más finas que la plantilla. |

**Nuevas unidades K: cero.** La comparación completa no identifica un mecanismo suficientemente diferenciado que justifique un nuevo identificador en esta unidad. Eso no es prueba de inutilidad: el resultado útil de este estudio es delimitar alcance, dependencias, redundancias, riesgos y linaje pendiente, y evitar que el nombre homónimo se cuente como otra corroboración o capacidad.

**Estado:** análisis documental completo del conjunto textual pertinente identificado; sin adopción, sin pruebas de eficacia y con licencia/linaje histórico no resueltos. La cobertura de otras skills sugeridas como comandos no se atribuye a este expediente. Registro 0053 puede pasar de lectura parcial a análisis documental completo, preservando blob y ref fijada. No modifica contratos ni diseña P08.

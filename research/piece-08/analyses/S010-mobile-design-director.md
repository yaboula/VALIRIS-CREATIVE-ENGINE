# S010 — Mobile Design Director v5.0

Fecha: 2026-12-02. Estado: estudio documental completo del corpus textual localizado. No adoptada, instalada, ejecutada ni validada experimentalmente.

## 1. Identificación y persistencia de fuentes

- Origen: candidato D040; repositorio kafka000/mobile-design-director.
- Revisión fijada: [97185374dfd3ebd258492f157056310925647065](https://github.com/kafka000/mobile-design-director/tree/97185374dfd3ebd258492f157056310925647065).
- Entrada: [SKILL.md](https://github.com/kafka000/mobile-design-director/blob/97185374dfd3ebd258492f157056310925647065/SKILL.md), versión declarada 5.0.
- Licencia: MIT declarada en documentación; no se localizó archivo LICENSE en el árbol inspeccionado. No se presupone autorización para redistribuir contenido. Conservar únicamente análisis propio, referencias y citas indispensables.
- Alcance: 18/18 archivos textuales localizados y leídos íntegramente. No hay scripts de auditoría, casos empíricos ni suites de pruebas en el corpus localizado. Los ejemplos de código son propuestas documentales no compiladas. Las referencias normativas se han contrastado selectivamente, no auditado en su totalidad.

| Archivo | Blob SHA fijado |
|---|---|
| README.md | 5fef96f4204f85085a1655f5dcff10b025f18c66 |
| README_CN.md | b6ba1ac15e121c1072927c392581e1dcfe369dc2 |
| SKILL.md | 2fe37131dd6ede9467b36a9bf008ab1c145b7087 |
| references/aesthetic-formulas.md | 56be71c92ef67d4cc914f86348479421a494d33c |
| references/asset-strategy.md | 226d6741267f09ed9b2ddfd93ed59721e90c9655 |
| references/bento-color-playbook.md | 599cfd7522aaf0a7a3cf946204fea87f5cef7b48 |
| references/brand-experience-loop.md | 4d3214beb88cfd4dab4cae2f77314724270312d3 |
| references/color-physics.md | f486acdaf81c3b812704b459fba1b6f37a8f514f |
| references/container-micro-texture.md | 8606ac510537eca8e8ee46f388c27962df72ae20 |
| references/data-visualization-art.md | abfd544e35ff1e91ea46f28a437acedb448ef2b6 |
| references/depth-composition.md | 3d58691b4e1905e24a279a89eec9749ce2ccad51 |
| references/gestalt-cognition.md | 8338d71cd62782ba06c2c24782233479e728fbbf |
| references/mathematical-proportion.md | 7e5058cb6065374f63fd570c705b85a2e3200d06 |
| references/motion-physics.md | 77c7bb1e2a2e9ec6fbf55974acb04ed453600e34 |
| references/platform-guidelines.md | f067618578eb722b26bca3fe7859c4a41f32c304 |
| references/typographic-rhythm.md | f75173a9f74fe64e6ef66aeee679babf167b1074 |
| references/ux-psychology-playbook.md | d280f36ec7698a87b01d63c2983527ffdb4aee9f |
| references/visual-architecture.md | 624731f9e3ecc17d753a4a063de33dbc65414f3b |

## 2. Mecanismo real

La skill intenta convertir la dirección de diseño móvil en un sistema de recetas explícitas: panorama de contexto, diagnóstico de pantallas, formulación de dos o tres propuestas combinando técnicas nominadas y veredicto con especificaciones de realización. En modo macro extiende el proceso hacia marca, adquisición, entrada, uso diario y compartición. Utiliza tablas de diagnóstico y parámetros concretos para varios frameworks.

Su aportación no consiste en descubrir por qué una solución debe existir, sino en poner a disposición del diseñador un vocabulario de recursos compositivos, materiales, dinámicos y técnicos. Su principal debilidad es confundir el vocabulario con leyes estéticas y asociar sus recetas a efectos psicológicos y comerciales no demostrados. No hay evidencia de que obedecer la skill produzca mejores conceptos o productos.

La activación amplia, la cuota de alternativas y técnicas, el sistema de puntuación y la mezcla entre idea, representación, implementación y crecimiento comercial no deben importarse a Creative Engine. Se puede seleccionar conocimiento sin adoptar su proceso.

## 3. Lectura crítica por fuente

### SKILL.md y ambos README
El mapa de contexto y de alcance es pertinente: situación en el recorrido, tarea, audiencia, restricciones de plataforma, intención y radio de impacto de un cambio. Un diagnóstico de una tarjeta no es equivalente a la dirección de toda una aplicación. Sin embargo, la obligación de preguntar si falta información y producir propuestas en cantidades fijas puede interrumpir una investigación ya suficientemente informada y fomentar diferencias superficiales. El veredicto híbrido tampoco es necesariamente mejor que una opción coherente.

### aesthetic-formulas
Introduce contraste de pesos tipográficos, espaciado, sombras compuestas, bordes delicados y sistemas de color. La identificación de lujo con espacio dividido por información, márgenes fijos, escala 1.333, número máximo de zonas y etiquetas en mayúsculas es una preferencia estilística, no un teorema. Un instrumento profesional denso puede ser excelente. La baja densidad puede dificultar comparación y navegación. Las fórmulas son ensayos posibles de materialización, no criterios de valor.

### color-physics
Separa color dominante, secundario y acento; sugiere variantes HSB según analogías de luz. Conviene conservar la distinción de funciones de color y evaluar estados en condiciones reales. Los porcentajes 60/30/10, la temperatura, saturación y brillo fijos no garantizan armonía ni contraste; HSB no es perceptualmente uniforme. El propio conjunto propone también 80/20. Su tabla de tamaños de texto para WCAG confunde umbrales en puntos y píxeles. Consultas primarias del W3C el 2026-12-02:
- https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum : texto normal 4.5:1 AA; texto grande 3:1, con umbral 18 pt normal o 14 pt negrita, no 24 pt normal y 18 pt negrita como indica la skill.
- https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast : 3:1 para información visual necesaria para identificar componentes y estados, con excepciones; no significa borde obligatorio en toda tarjeta o componente.
La variante propuesta de texto blanco sobre #BAFD50 alcanza aproximadamente 1.217:1, y negro sobre #BAFD50 17.254:1, calculado con luminancia relativa sRGB, colores opacos. Esto contradice una adopción acrítica de la receta CTA. El contraste debe comprobarse en las combinaciones reales, con capas y estados.

### mathematical-proportion
Cuadrícula, escalas y proporción sirven como instrumentos de consistencia. No toda medida debe ser múltiplo de ocho: bordes, ajustes ópticos, texto escalable, dimensiones nativas y anchos adaptativos pueden exigir otras medidas. No hay evidencia aportada de que phi o raíz de dos produzcan belleza universal. La orientación de la proporción de algún ejemplo es inconsistente. Usar relaciones por intención y contenido, no fetichizar números.

### gestalt-cognition
La agrupación, similitud, separación, continuidad y figura-fondo son útiles como hipótesis perceptivas. El mínimo 3:1 entre espacios, las cuotas de familias, tamaños y pesos, la lectura en menos de 100 ms y la equivalencia entre pocas líneas y alta calidad no están justificados. Quitar divisores o etiquetas puede borrar relaciones esenciales. En datos comparativos, una cuadrícula explícita puede mejorar la interpretación. No confundir cierre perceptivo con todo tipo de agrupación por espacio.

### typographic-rhythm
Propone alternancia de peso, tamaño, tracking, jerarquía y un examen en escala de grises o visión desenfocada. Útil para revelar distribuciones de peso, bloques compitiendo y pérdida de foco, pero no para certificar lectura ni accesibilidad. La lectura F/Z y la zona del pulgar dependen de tarea, escritura, dispositivo, lateralidad y modalidad. No imponer títulos extremos y microetiquetas comprimidas; considerar longitud real, fuentes y escalado.

### visual-architecture
Modelo de tokens primitivos, semánticos y de componente; capas, estados y temas. Especialmente útil para realización y continuidad de una identidad a escala de producto. Las correspondencias son relaciones que deben existir realmente, no una propiedad automática del nombre del token. Una equivalencia visual puede requerir mapeos diferentes por plataforma. Matriz de estados es útil, sin ilustración obligatoria en vacío, ni color como único indicador, ni paleta fija en toda situación. El error de contraste calculado arriba surge en la propuesta de CTA.

### container-micro-texture
Borde interior, grano sutil, iluminación localizada y sombra pueden formar un lenguaje de materia. La receta de tres capas con puntuación 3/3 no mide calidad; ruido, brillo y volumen pueden ser improcedentes para una aplicación documental o un instrumento de trabajo. Verificar rendimiento, legibilidad, escala, contraste y motivo. No presupone que todo contenedor deba imitar un objeto físico. El grano no garantiza eliminar banding.

### depth-composition
Diferencia capas, oclusión parcial, planos y superposición. La profundidad puede comunicar relaciones reales entre contenido, herramienta y contexto. Si solo teatraliza el contenido, añade carga sin significado. La prescripción de tipografía gigante de fondo, tres planos y un borde roto es estilística. Los mockups inclinados y ornamentos flotantes pertenecen a representación promocional; no prueban calidad de uso. Evaluar además la pantalla real sin montaje, estados y geometría táctil. Evitar duplicar información accesible u ocultar contenido crítico.

### bento-color-playbook
Ofrece una estética concreta: compartimentos, esquinas amplias, números grandes, etiquetas pequeñas, neutros y acentos controlados. Es un lenguaje posible, no estructura universal. La imposición de cajas y métricas hero puede producir exactamente los patrones criticados por S007. La asociación de color con categoría es útil cuando codifica datos, pero el color expresivo también puede tener propósito. No convertir toda gráfica en juguete ni suprimir señales cromáticas significativas por una regla de fondo monocromo.

### data-visualization-art
Propone reducir ejes, marcas y leyendas, utilizar trazos gruesos, interpolación suave, glow, rellenos y nodos. Reducir elementos redundantes es válido si la tarea conserva las referencias necesarias; la precisión no es secundaria por tratarse de móvil. La interpolación puede introducir extremos o cambios no observados; el relleno depende de la línea base; suprimir unidades, escalas o intervalos desiguales puede inducir lecturas falsas. La estética nunca debe cambiar el significado de los datos. Comparar tendencias, valores y umbrales exige representación adecuada; ofrecer valores, intervalos y alternativas accesibles cuando corresponda. Ninguna fórmula de neón define calidad. Los ejemplos SwiftUI/SVG no se ejecutaron.

### motion-physics
Presenta resortes con masa, rigidez y amortiguación, feedback háptico, escala al pulsar, entrada secuencial, transición de elemento compartido y tablas de latencia. Es un catálogo útil de posibilidades, no evidencia de que todo UI deba moverse. Mantener relación entre intención, acción, cambio y confirmación; considerar interrupción, cancelación, respuesta inmediata y confirmación asíncrona; respetar reducción de movimiento, ajustes hápticos y modalidad. No celebrar el éxito al tocar antes de verificar el resultado. Una acción irreversible no necesita animación más llamativa sino comprensión y protección. Los 50 ms de stagger, 0.96 de escala, 100/200/500 ms y cinco elementos son presets no universales; la propia skill contradice su condena de easing al proponer curvas y reconocer usos lineales. El símil físico no demuestra sensación subjetiva ni rendimiento real.

### platform-guidelines
Conservar adaptación a navegación, insets, tipografía escalable, semántica, foco, gestos y targets de plataforma. No universalizar alturas del status bar, teclado, objetivos táctiles o la prohibición de gestos de retorno en Android. Las convenciones y APIs dependen de versión, dispositivo y framework. Las guías normativas no son lo mismo que recomendaciones de implementación; no se verificaron todas las tablas contra HIG/Material vigentes. No copiar snippets ni declarar conformidad a partir de ellos. El contraste mínimo no garantiza accesibilidad general.

### asset-strategy
Separación conceptual entre iconos funcionales reconocibles y recursos expresivos de marca. Marco, fondo, relación con contenido y estado de carga deben planearse junto con el activo, no después. Reservar la relación de aspecto ayuda a evitar saltos. El corte transparente, blur, salida de marco, squircle, 3D, fade-in y haptics obligatorios son elecciones estéticas o técnicas, no reglas. En archivo histórico, foto documental o imagen clínica el fondo puede ser información esencial. Conservar atribución, origen, contenido significativo, recortes honestos, alt adecuado y preferencias del usuario. No inferir liberación de dopamina ni efectos en Gen Z sin evidencia.

### ux-psychology-playbook
Progresión, reversibilidad, defaults, feedback y rituales pueden favorecer comprensión, agencia y celebración. La skill los reinterpreta como mecanismos de conversión y adicción, usando afirmaciones de dopamina y aumentos de retención/completitud sin estudios ni denominadores. No trasladar manipulación, presión social, culpa, defaults sensibles ni confianza aparente. Ejemplo: proponer perder peso como objetivo recomendado sin conocer intención no es una buena decisión general; preseleccionar datos sensibles requiere justificación y control. Undo de 5 s no sirve para acciones de efectos externos irreversibles o cuando el usuario necesita más tiempo. No suprimir una confirmación material por estética. Elegir progresión según estructura de tarea, no fraccionar todo en formularios. La recompensa no debe convertir el objetivo del usuario en dependencia del producto.

### brand-experience-loop
Modelo de promesa exterior, primera entrada, uso sostenido y salida/compartición. El aprendizaje útil es que una dirección debe sobrevivir a estados, tiempo y situaciones reales, no limitarse a la primera pantalla. La identidad puede ser más silenciosa en uso frecuente y más expresiva cuando un momento lo merece. La viralidad no es criterio universal; descartar explícitamente culpa por inactividad, manipulación del deseo de presumir, cifras sociales no comprobadas, confianza basada en apariencia y presión para compartir. Permisos con finalidad y consentimiento, no un disfraz de mascota. Compartición opcional con control de información, no por defecto ni en el supuesto pico emocional. La metáfora de flywheel es de marketing, no una ley de experiencia.

## 4. Extracción provisional de conocimiento

Estos K son formulaciones propias y candidatas a consolidación. No se incorporan automáticamente a P08 ni constituyen resultados empíricos.

| ID | Formulación | Destino | Aplicación y límite |
|---|---|---|---|
| S010-K01 | Delimitar la situación de diseño y su radio de impacto antes de evaluar una solución. | Creative/Realization | Un cambio puede afectar una acción, un recorrido o la identidad global. No imponer cuestionario ni procedimiento fijo. |
| S010-K02 | Explorar cómo agrupación, peso, escala y densidad manifiestan relaciones de contenido. | Creative P06/P07 | Comparar siluetas y jerarquía; no confundir orden visual con lectura real ni aplicar cuotas. Se solapa con S007-K02 y S009-K03. |
| S010-K03 | Diseñar color, estados y componentes mediante relaciones semánticas persistentes y verificar la combinación efectiva. | Realization | Roles de tokens, tema y estado con prueba de contraste y render; no porcentajes, paletas ni nombres fijos. |
| S010-K04 | Tratar textura, material, luz y profundidad como recursos expresivos seleccionables. | Realization (información para P07) | Elegirlos porque expresan una intención; valorar alternativas planas, reducción y rendimiento. No fórmula estética obligatoria. |
| S010-K05 | Proteger la semántica de datos antes de estilizar la visualización. | Creative P06/Realization | Escala, unidades, incertidumbre, interpolación, comparabilidad y acceso a valores según tarea; reducir solo elementos redundantes. |
| S010-K06 | Concebir feedback y transición como relación entre intención, cambio y estado confirmado. | Creative P05/P07 y Realization | Realizar con parámetros ajustables, interrupción, cancelación, preferencias y alternativas. No haptics o motion universales. |
| S010-K07 | Diferenciar semántica funcional y expresión de marca en iconografía e imágenes, con integración del activo al contexto. | Creative P07/Realization | Mantener reconocimiento y autenticidad, marco/estado de carga coherentes, no imponer estilo 3D ni recortar información necesaria. |
| S010-K08 | Mantener identidad y utilidad a través de plataformas y modalidades sin forzar clonación visual. | Realization | Adaptación de navegación, insets, semántica y escala; verificar contra requisitos actuales y dispositivos reales. |
| S010-K09 | Probar si la identidad permanece reconocible desde promesa inicial hasta uso rutinario, interrupciones y salida. | Creative P03/P04/P07 | La frecuencia y el significado del momento modulan expresión. No instrumentalizar emociones ni hacer viralidad obligatoria. |
| S010-K10 | Separar experiencia valiosa de técnicas de persuasión que optimizan métricas a costa del usuario. | Creative/Realization, criterio de descarte | Defaults, reversibilidad, consentimiento y confianza merecen verificación por sus consecuencias; no por conversión, retención ni brillo visual. |

## 5. Contradicciones transversales

- S007 señala cajas, iconos, métricas hero, tipografía de microetiquetas, glow y ciertas paletas como indicios de genericidad; S010 prescribe varios de esos recursos como recetas premium. Ninguna lista decide por sí misma la idoneidad. El significado de la relación y la intención del producto prevalecen sobre frecuencia o prestigio estético.
- S007 utiliza visión desenfocada para detectar monotonía de pesos; S010 sugiere que irregularidades y clumps son defectos. Ambas observaciones son lentes parciales; una jerarquía requiere diferencias de peso, no igualdad ni caos.
- S003 enfatiza acciones y consecuencias reales, mientras S010 asocia feedback e inmediatez a recompensa; distinguir confirmación de acción, resultado confirmado y recompensa opcional.
- S006 exige transformación auténtica y procedencia de referencias; un catálogo estilístico no basta para justificar imitación.
- S008 separa comprobaciones observables de juicio abierto; los porcentajes, fórmulas y puntuaciones de S010 no se elevan a puertas de calidad.

## 6. Decisión de investigación y limitaciones

Valor principal: inventario de recursos para Realization Engine, con posibles aportaciones a concepción de representación, experiencia y dirección expresiva. No adoptar workflow obligatorio, fórmulas de premium, cuotas, reglas cromáticas, métricas o efectos psicológicos postulados. Rechazar manipulación, falsa confianza y afirmaciones comerciales sin prueba. Mantener P08 abierta: ningún K ha demostrado capacidad creativa nueva ni constituye un módulo decidido.

Fuentes normativas selectivamente contrastadas; no se probaron snippets, librerías, render, interacción ni accesibilidad de aplicaciones reales; no se comprobaron todos los parámetros de plataforma, inferencias psicológicas o métricas. El corpus textual está leído, pero las afirmaciones no equivalen a evidencia. No se verificó un archivo de licencia separado. Próxima etapa: confrontar estos recursos con otras fuentes y preservar distinción entre técnica disponible, criterio situacional y resultado demostrado.

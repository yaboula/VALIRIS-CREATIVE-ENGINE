# Observación material, diagnóstico y perfeccionamiento

Estado: patrimonio aplicado y diseño de capacidades, no un protocolo ejecutado sobre una aplicación. Los ejemplos son ejercicios de razonamiento. Fecha de consulta: 3 de diciembre de 2026.

Este capítulo desarrolla [RE-E01–E07](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/06-material-evidence-and-craft-judgment.md), preservando la distinción entre código, manifestación, comportamiento y recepción. Su contribución es una inteligencia causal de intervención: encontrar el problema que importa, adquirir evidencia capaz de discriminar sus causas, modificar la realización y volver a juzgar lo que se pretendía mejorar.

## 1. La unidad de trabajo es una relación material que debe resolverse o desarrollarse

«Se ve genérico», «se siente lento» o «el usuario se pierde» pueden iniciar una investigación, pero todavía no identifican una causa. Es preciso acercarlos a relaciones observables: un título compite con tres acentos de igual peso; la respuesta visible llega después de terminar una tarea síncrona larga; el regreso a resultados pierde el filtro y la selección. Nombrar la relación evita corregir mediante preferencias de estilo.

También puede existir una relación lograda que merece más desarrollo: hacer más reconocible un motivo, enriquecer un encuentro entre materiales o afinar una pausa. No es necesario inventar un defecto para perfeccionarla. En ese caso se compara la contribución positiva y lo que se pierde, sin presentar una preferencia artística como reparación objetiva.

La referencia de calidad tiene tres componentes: intención recibida, obligaciones efectivas y manifestación observada. Una página puede respetar una maqueta y fracasar con contenido real; un componente puede cumplir una norma y quedar mal integrado; un gesto puede ser original y carecer de señales para descubrirlo. Ninguna de esas constataciones autoriza por sí sola a sustituir la concepción aprobada.

**Aplicación.** En una portada solemne, un problema de jerarquía se describe por quién adquiere prioridad y qué relación expresiva pierde fuerza. En una aplicación densa de inventario, se describe por qué datos dejan de compararse o qué acciones se confunden. El mismo incremento de espacio puede mejorar la primera y empeorar la segunda. La intervención nace del objeto y de sus condiciones.

**Conocimiento próximo necesario.** Distinguir síntoma, hipótesis causal, prueba, corrección y decisión artística. Conservar también aquello que funciona: el ritmo de columnas, la respuesta al gesto, la economía de una pantalla o el carácter de una imagen. El resultado previo sirve de evidencia, sin convertirse en una obligación de perpetuar sus defectos.

## 2. Adquirir la evidencia que puede responder a la pregunta

| Afirmación a examinar | Evidencia material mínima pertinente | Complemento que puede discriminar causas | Límite que debe conservarse |
|---|---|---|---|
| Un texto se corta o pierde contraste | Render del estado afectado a escala y superficie identificadas | DOM, estilo calculado, fuente efectivamente usada, fondo compuesto | Una captura favorable no cubre todos los estados |
| Una interacción conserva trabajo | Recorrido con entrada, interrupción y retorno | Estado, URL, almacenamiento o respuesta de servidor pertinentes | Un mock prueba el contrato simulado, no el servicio real |
| La navegación tiene orientación suficiente | Recorridos situados y relaciones visibles entre vistas | Foco, historial, rótulos, posición y selección | Juicio experto no acredita comprensión de una población |
| El movimiento tiene una cualidad temporal | Secuencia continua observada o reproducción suficiente | Traza, eventos, frames y reloj correlacionados | Una lámina de frames no acredita ritmo continuo |
| El comportamiento es accesible en una vía concreta | Uso con esa vía y estado | Árbol semántico, contrastes y comprobaciones automatizadas | Automatización parcial no acredita accesibilidad integral |
| Hay un cuello de rendimiento | Ejecución instrumentada bajo condiciones declaradas | Red, tareas, layout, paint, memoria según el síntoma | Un resultado de laboratorio no es experiencia de todos los dispositivos |
| La dirección produce el carácter perseguido | Encuentro con la manifestación y razones comparativas situadas | Variantes pertinentes y referencia autorizada | Juicio artístico no equivale a efecto emocional universal |

La selección de pruebas se organiza por lo que la aplicación promete y por lo que el cambio puede romper. No por la cantidad de herramientas disponibles. En una corrección local puede bastar una reproducción y una comparación; en una transición entre operaciones persistentes, hará falta seguir el estado antes y después.

W3C explica que las herramientas de evaluación ayudan, pero algunas comprobaciones requieren intervención manual y pueden producir resultados inexactos. Esto fundamenta la combinación de automatización y juicio; no obliga a convertir cualquier ajuste visual en una auditoría completa. [O01]

## 3. Hacer que una captura sea interpretable

Una captura necesita contexto suficiente para ser comparable. Conservar la revisión de la aplicación, la ruta y el estado que importan; identificar superficie, zoom y datos relevantes. Cuando influyan, añadir tema, idioma, dirección de escritura, preferencia de movimiento, condiciones de carga y punto temporal. El registro puede ser breve; no requiere rellenar todos los campos para cada imagen.

**Fuentes de engaño frecuentes.** Una fuente de reserva cambia anchuras; una imagen diferida ocupa después otro espacio; una captura de página completa aplana lo que se experimenta por ventanas; un puntero deja un estado hover; un componente fuera de vista permanece en otra fase temporal. La coincidencia de dimensiones de archivo no demuestra equivalencia de condiciones.

Playwright advierte que el render depende de sistema, navegador, configuración y entorno; recomienda mantener condiciones compatibles con las de la referencia. Esa estabilidad sirve para localizar cambios. Los umbrales de diferencia de píxeles toleran variación, pero no juzgan si una diferencia es deseable. [O02]

**Técnica de diagnóstico.** Cuando una captura revela desalineación, cotejar el encuadre general con un detalle a escala útil. Inspeccionar geometría y estilo calculado puede separar un error de caja de una necesidad de alineación óptica. Una imagen reducida ayuda a juzgar masas; no permite afirmar microtipografía. La ampliación revela artefactos; no representa por sí sola cómo se percibe una pantalla a distancia normal.

**Contraejemplo.** Comparar versiones con distinta fotografía, texto, recorte y longitud puede servir para elegir entre dos direcciones completas. No permite atribuir la preferencia sólo a un cambio de padding. El registro debe conservar qué pregunta se estaba resolviendo.

**Efecto del instrumento.** Registrar un fenómeno y preparar un estado artificial para registrarlo son operaciones distintas. Desactivar animaciones, sustituir datos o esconder elementos puede estabilizar una captura y cambiar lo que se pretende observar. Conservar esas alteraciones y observar además el comportamiento pertinente cuando puedan cambiar la conclusión. La [distinción documentada entre capturas de Playwright](05-motion-and-temporal-media.md#10-saber-qué-se-ha-observado) ofrece un caso concreto.

## 4. Del síntoma a una intervención causal

El procedimiento siguiente es útil cuando existe un problema ambiguo o recurrente; una corrección evidente no necesita administrarlo entero. Formular el síntoma en su situación; conservar las virtudes relevantes; considerar causas plausibles; escoger una comprobación que las distinga; intervenir en la causa mejor sostenida; volver al caso original y a las relaciones afectadas. La hipótesis puede cambiar al observar.

| Síntoma | Causas que conviene separar | Comprobación discriminante | Intervención posible que conserva la intención |
|---|---|---|---|
| Una composición exuberante parece confusa | Acentos equivalentes, grupos sin relación, contenido repetido o recorte defectuoso | Retirar temporalmente un canal de competencia y comparar la estructura, sin concluir sólo por esa variante | Mantener riqueza y redistribuir un acento, relación espacial o secuencia |
| El título parece descentrado | Caja centrada con masa óptica asimétrica, icono desplazado o fuente de reserva | Medir caja y observar el contorno efectivo con fuente correcta | Compensación local justificada; no alterar toda la retícula por una letra |
| Un control responde tarde | Trabajo síncrono, red, debounce, montaje o animación que espera antes de reconocer | Correlacionar evento de entrada, siguiente presentación y confirmación | Respuesta local veraz, trabajo diferido o menor coste; no fingir éxito |
| Un panel salta al abrir | Dimensiones desconocidas, fuente tardía, scroll bar, cambio de anclaje o estado duplicado | Observar dimensiones y estados antes/durante/después | Reservar geometría pertinente o conservar anclaje e identidad |
| Un gesto se corta | Captura, cancelación nativa, cambio de nodo o componente que se desmonta | Registrar eventos y continuidad del objeto | Reparar arbitraje y modelo; no suprimir todo el scroll de la página |
| El usuario no encuentra una acción | Ausencia de señal, rótulo ambiguo, jerarquía o agrupación incorrecta | Examinar el lugar y la vía donde debería reconocerse; prueba de tarea si se necesita evidencia de comprensión | Añadir indicio y feedback sin reemplazar automáticamente la interacción singular |
| Hay fallos intermitentes en búsqueda | Respuestas fuera de orden, identidad de consulta incompleta o caché de otro contexto | Secuencia controlada de consultas y respuestas | Vincular respuesta a la solicitud vigente y revisar autoridad de caché |
| Una alternativa accesible pierde valor | Conserva sólo el resultado final, pierde comparación o añade una carga indebida | Realizar la operación completa por ambas vías | Conservar operaciones esenciales, posición y retorno sin prometer identidad sensible |

Estas intervenciones son hipótesis propias, no diagnósticos de una aplicación observada durante la misión. Su valor operativo está en conectar un síntoma con una diferencia comprobable. Si distintas causas siguen siendo compatibles con la evidencia, no presentarlas como una certeza única.

## 5. Reparar con un alcance suficiente

La reparación afecta a relaciones. Cambiar una fuente modifica saltos, alturas y ritmo; alterar una clave de React puede restaurar un panel y borrar su estado; quitar un overlay puede liberar un clic y exponer una acción durante una transición inválida. El alcance de la verificación debe seguir esas consecuencias, no todo el repositorio por rutina.

**Ejemplo conceptual.** Un selector de variantes en una tienda tiene controles pequeños. Ampliar el área operable es pertinente, pero una superposición invisible puede capturar la variante vecina. Revisar objetivo, separación, foco, etiqueta y resultado seleccionado. La corrección no se acredita sólo porque el rectángulo CSS alcance un tamaño.

**Ejemplo conceptual.** Una textura impide leer el precio. Se puede ajustar la zona de apoyo del texto, el recorte, la luminancia local o la jerarquía. Eliminar toda la textura puede destruir materialidad sin necesidad. Si el diseño depende de una combinación imposible de sostener en las condiciones requeridas, concretar la incompatibilidad y la alternativa; conservar visible que se propone reconsiderar una decisión artística.

Una corrección puede descubrir una oportunidad mejor. La libertad para desarrollarla procede del encargo, no de haber encontrado un fallo. La frontera de autoridad se desarrolla en [transferencia](../05-creative-realization-boundary.md).

## 6. Combinar instrumentos sin confundir sus resultados

Storybook puede aislar estados y combinaciones; Playwright puede recorrer la aplicación; una traza puede localizar la acción o petición que precede a un fallo; una herramienta de accesibilidad puede detectar determinadas infracciones; una captura puede mostrar el resultado visible. La coordinación debe conservar qué pregunta respondió cada uno.

La documentación de Trace Viewer muestra acciones, snapshots, consola y red vinculados al recorrido. Eso resulta útil para distinguir un fallo de localización, una respuesta inválida y una presentación incorrecta. Una traza no demuestra por sí sola comprensión, ritmo expresivo ni experiencia táctil de un dispositivo físico. [O03] Tampoco basta una story aislada para acreditar integración de navegación, estilos, autenticación y datos reales.

**Regresión y mejora tienen objetivos distintos.** Una comparación con una referencia estable protege cualidades conocidas y ayuda a detectar cambios. Si la referencia contiene un defecto, conservarla perpetúa el problema. Actualizarla exige examinar el cambio y su razón; aceptar en bloque todas las nuevas imágenes puede ocultar precisamente una regresión. Una nueva dirección autorizada puede justificar nuevas referencias sin fingir que son la misma expectativa anterior.

**Pruebas con contenido significativo.** Elegir extremos capaces de cambiar decisiones: traducción extensa, lista sin resultados, permiso insuficiente, imagen ausente, operación lenta, entrada inválida, regreso desde un detalle. No fabricar decenas de estados de valor nulo. Conservar combinaciones cuando una interacción entre condiciones sea la causa plausible; comprobar cada condición aislada no cubre automáticamente su encuentro.

**Medidas y juicio.** Un porcentaje de píxeles distintos no mide belleza; el número de componentes no mide mantenimiento; una puntuación de rendimiento no demuestra continuidad; cero avisos no demuestra conformidad total. Las métricas son valiosas cuando se conserva su objeto, unidad y alcance. La ausencia de una prueba debe registrarse como falta de evidencia, sin convertirla en un defecto observado.

**Semántica del detector.** Una búsqueda textual de reglas de foco puede omitir comportamiento nativo o heredado; encontrar una declaración de movimiento reducido no acredita que se aplique a todas las animaciones. Revisar qué archivos, estados y recorridos lee el instrumento, qué excluye y cómo informa errores. Un pase de una vía abreviada sólo cubre lo que ésta examinó. RE-E05 y S014 conservan ejemplos históricos concretos; su lección se aplica al alcance del instrumento, sin presumir fallos de toda automatización.

**Formas variables.** En una obra o representación cuya manifestación cambia legítimamente, conviene reproducir un encuentro suficientemente controlado para investigar una causa y variar después las condiciones relevantes para juzgar qué carácter se conserva. Congelar una semilla o recorrido sirve al primer propósito; no examina por sí solo la apertura del sistema. La selección de encuentros responde a relaciones decisivas, sin una cuota de variantes ni promesa de cobertura exhaustiva.

## 7. La excelencia necesita objetivos positivos

La depuración puede retirar fallos y dejar una aplicación sin carácter. Perfeccionar implica también desarrollar lo que el encargo busca: presencia, precisión, energía, delicadeza, comprensión, control, continuidad o riqueza. Los nombres expresivos necesitan manifestaciones observables. «Solemnidad», por ejemplo, puede desarrollarse mediante proporciones, pausas, densidad y peso de voz; no queda acreditada por elegir serif y negro.

**Juicio de conjunto.** Preguntar qué relaciones hacen reconocible la dirección, dónde adquieren intensidad y dónde pierden fuerza. Una segunda voz gráfica puede enriquecer un editorial y distraer en un formulario. La regla de un solo foco puede ayudar en una decisión urgente y empobrecer una obra de atención distribuida. Conservar la posibilidad de soluciones estéticas distintas.

**Intervenciones de perfeccionamiento conceptual.** En una composición delicada, ajustar la relación entre filete, blanco y textura en vez de añadir decoración. En una interfaz industrial densa, fortalecer alineaciones de comparación, estados y ritmo sin convertirla en tarjetas grandes. En una experiencia humorística, afinar la preparación y respuesta de un personaje sin retrasar la operación práctica. En una herramienta de dibujo, mejorar continuidad y precisión del trazo antes de añadir más efectos.

La capacidad nativa de juicio permite proponer y comparar; el patrimonio aporta distinciones y medios para hacerlo con más fundamento. Esta arquitectura no presume haber demostrado que el agente posea una percepción infalible o una sensibilidad superior. Una evaluación con personas resulta pertinente cuando la decisión depende de comprensión, aprendizaje o recepción efectiva; no es una puerta universal para cada ajuste.

## 8. Priorizar y detener la intervención

Dar prioridad a lo que impide la actividad o contradice una decisión esencial; después, a las relaciones que más condicionan la calidad del conjunto. La magnitud visual no decide toda la prioridad: una pérdida de trabajo invisible puede ser más grave que una gran irregularidad decorativa. Cuando no existe bloqueo, la intervención con mayor promesa puede ser artística y no técnica.

La suficiencia se argumenta respecto al encargo. No existe un umbral general de «extraordinario». Para una portada, puede requerir carácter sostenido, jerarquía intencionada y adaptación convincente. Para un editor, requiere además continuidad de operaciones, precisión e interrupciones bien resueltas. Para una reparación localizada, resolver esa relación y proteger lo que podía verse afectado puede completar la tarea.

**Se puede cerrar una intervención cuando:** el problema relevante ha desaparecido en la condición que lo reveló; las relaciones afectadas conservan su calidad; las obligaciones determinantes están comprobadas con evidencia adecuada; y las mejoras adicionales identificadas son menores, especulativas o desproporcionadas respecto al alcance. Esto es criterio, no una lista que deba documentarse siempre.

**Se debe ampliar la investigación cuando:** reaparece el fallo, la causa sigue sin distinguirse, la corrección desplaza el problema, falta una condición que puede cambiar la conclusión o se descubre una incompatibilidad sustancial con la concepción. Si la mejora requiere autoridad adicional, presentar una alternativa concreta y sus efectos. Si la herramienta necesaria no existe, conservar el resultado parcial útil y delimitar la afirmación.

**Contraejemplos.** Repetir capturas idénticas para aparentar diligencia; rehacer la estética por cansancio; perseguir una puntuación máxima que perjudica el material; multiplicar agentes sin preguntas distintas; corregir diferencias que pertenecen a la variación expresiva. Ninguna de esas actividades acredita perfeccionamiento.

## 9. Continuidad sobre una aplicación real

La continuidad útil conserva la revisión del código y del resultado, intención vigente, decisiones materiales relevantes, evidencia localizable, problemas abiertos que cambian el siguiente paso y una acción concreta de reanudación. Los recursos y estados pueden vivir en el repositorio autorizado, historias de componentes, pruebas o registros del proyecto. No se exige duplicarlos en un nuevo sistema de tickets.

Una nota útil podría decir: «La apertura conserva foco y selección en escritorio; la inversión durante carga larga todavía no se observó. Se mantuvo la textura y se corrigió el apoyo del texto. Continuar desde el estado de datos X y revisar cancelación». No necesita transcribir todo el razonamiento ni convertir cada observación en un acta.

**Para una aplicación ajena a Creative Engine.** Recuperar intención desde el encargo, el producto, sus materiales y decisiones conocidas. Distinguir lo confirmado de lo inferido. Se pueden realizar correcciones evidentes dentro de autoridad sin reconstruir retrospectivamente siete entregables creativos. Si un rasgo extraño podría ser deliberado y su eliminación cambia el carácter, concretar primero la relación y la alternativa.

**Para equipos o varios agentes.** Todos necesitan referirse al mismo objeto y revisión; los informes parciales no sustituyen integración. Repartir investigación o zonas con cambios compatibles puede ayudar. La decisión final y la comprobación de relaciones pertenecen al agente que lleva la continuidad. Una revisión de otro agente en la misma sesión es contraste de equipo, no una auditoría independiente ni una validación con usuarios.

**Si la procedencia está cuestionada.** Localizar el material y su fuente antes de inferir copia o permiso a partir de semejanza. Distinguir identidad de bytes, relación formal, autenticidad de lo que representa y condiciones de uso. La reparación debe alcanzar la versión efectivamente entregada y los activos que continúan circulando dentro del alcance autorizado; cambiar sólo la copia de trabajo no demuestra eso. Una nota interna tampoco corrige una afirmación pública engañosa. RE-E06 fundamenta este conocimiento de intervención; no se convierte en una auditoría de derechos para cualquier ajuste.

## 10. Implicación para la futura colección

El diagnóstico debe estar presente en cada especialización: visual reconoce relaciones perceptivas; interacción reconoce problemas de acción y acceso; temporal reconoce ritmo e interrupción; ingeniería reconoce identidad, coste y causalidad técnica. Una entrada especializada de diagnóstico permite empezar desde una aplicación existente o un síntoma de causa incierta, organizar observación e integrar correcciones. No monopoliza el juicio, no es el último paso obligatorio y no absuelve a las otras capacidades de mirar lo que construyen.

El conocimiento próximo contiene la correspondencia afirmación→evidencia, la distinción síntoma/causa, la preservación de virtudes y el cierre proporcional. Los procedimientos de captura, trazas, accesibilidad y rendimiento son recursos recuperables cuando el caso los necesita. Un archivo llamado `verify` no concede herramientas ni acredita que una prueba se ejecutó: la viabilidad se detalla en [fundamento técnico](../04-runtime-and-critical-foundation.md).

## Fuentes

- **Herencia** · [RE-E01–E07, revisión canónica](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/71834e4b155cb9f1bed11a95738e2a6b25c3ee2c/research/piece-08/consolidated/realization/06-material-evidence-and-craft-judgment.md), junto con los expedientes S008, S009 y S014, recuperados y estudiados en esta misión. El [mapa de patrimonio](../evidence/heritage-map.json) conserva procedencia y límites.
- **O01** · [W3C WAI — Selecting Web Accessibility Evaluation Tools](https://www.w3.org/WAI/test-evaluate/tools/selecting/), posibilidades y límites de la automatización.
- **O02** · [Playwright — Visual comparisons](https://playwright.dev/docs/test-snapshots), condiciones de referencia y comparación; no se ha ejecutado una regresión de producto en esta misión.
- **O03** · [Playwright — Trace viewer](https://playwright.dev/docs/trace-viewer), instrumentos de investigación de recorridos.
- Para la diferencia entre captura estática y observación temporal, véanse [fuentes M12 y M16–M18](05-motion-and-temporal-media.md#fuentes-y-alcance).

El resto del capítulo es síntesis aplicada y propuesta propia, construida a partir de esas distinciones; los casos no se presentan como evidencia experimental.

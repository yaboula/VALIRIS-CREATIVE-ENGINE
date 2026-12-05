# S016 — Apple Design Skill: convenciones situadas, continuidad y operaciones sobre objetos

Fecha: 2026-12-02. Registro histórico 0649. **Estudio documental parcial de una biblioteca extensa**, con núcleo y subconjunto pertinente leídos íntegramente. No instalación, ejecución, adopción ni evaluación de eficacia de agente. P01–P07 permanecen cerradas operativamente y P08 sigue como investigación transversal.

## Identidad, procedencia y cobertura efectiva

Repositorio `dickwu/apple-design-skill`, autor del aviso de licencia Peilin Wu. [Árbol fijado](https://github.com/dickwu/apple-design-skill/tree/ab027f02f51572fcf494cbc182dd26b888a1d2bd), commit `ab027f02f51572fcf494cbc182dd26b888a1d2bd`, fechado 2026-11-27T16:55:56Z. [Entrada](https://github.com/dickwu/apple-design-skill/blob/ab027f02f51572fcf494cbc182dd26b888a1d2bd/SKILL.md), blob `433da56a5683ca10e06f97d09d2caa3c861e1f1b`, idéntico al de 0649. No se convierte una mención a Apple en autoría o respaldo de Apple de la skill comunitaria.

El árbol contiene 137 archivos: 124 en `references/hig/` (123 páginas generadas y una guía curada), más 13 archivos de envoltura, documentación, licencia y script. El índice declara una extracción de HIG del 2026-10-28 y conserva fechas de modificación de páginas originales. Esa fecha es la del corpus declarado, no una verificación de todas las páginas actuales.

El [manifiesto por archivo](../evidence/S016-file-coverage.csv) conserva ruta, blob, tamaño y estado para los 137 archivos. Lectura completa de **29 contenidos textuales distintos**, que cubre **30 rutas** al incluir la equivalencia por blob de `.cursorrules` y `GEMINI.md`. No se suma esa envoltura dos veces como conocimiento. Son:

- `SKILL.md`, `README.md`, `LICENSE`, `AGENTS.md`, `GEMINI.md`; `.cursorrules` tiene el mismo blob que este último.
- `references/cross-platform.md`, `heritage.md`, `code-audit.md`, `hig-lookup.md` y lectura estática completa de `scripts/pull-hig.mjs` (787 líneas).
- Las 19 referencias HIG: `design-principles`, `accessibility`, `layout`, `typography`, `color`, `designing-for-ios`, `designing-for-macos`, `branding`, `modality`, `undo-and-redo`, `drag-and-drop`, `focus-and-selection`, `charting-data`, `charts`, `split-views`, `sidebars`, `generative-ai`, `collaboration-and-sharing` y la guía curada `liquid-glass`.

**105 páginas HIG disponibles siguen sin lectura.** `.gitignore` y `.github/FUNDING.yml` quedan fuera del análisis de mecanismos de diseño. No se han inspeccionado las ilustraciones y vídeos de las páginas originales que la extracción elimina; leer el texto o su leyenda no equivale a verlos. No hay un conjunto local de resultados experimentales o evaluaciones de creatividad en el árbol inspeccionado. Los ejemplos narrados son ilustraciones de las guías, no observaciones propias de uso.

La [licencia MIT](https://github.com/dickwu/apple-design-skill/blob/ab027f02f51572fcf494cbc182dd26b888a1d2bd/LICENSE) está presente. El README distingue expresamente el material del autor —skill, guías curadas y script— del texto de Apple reproducido en HIG, que conserva su propia titularidad. No se atribuye MIT al conjunto de HIG ni se copia ese corpus a VALIRIS. Este expediente es síntesis y formulación propias con procedencia.

## Qué hace realmente

La skill combina dos papeles: revisión de convenciones de plataforma y dirección de oficio visual. Primero establece producto, público, soporte y objetivo; después carga referencias por elementos presentes; revisa accesibilidad, convenciones, oficio, interacción y escritura; finalmente entrega hallazgos con gravedad, localización, explicación, propuestas y aspectos que funcionan. Su modo de mejora añade dirección visual y cambios de implementación. La envoltura reproduce el procedimiento; no es una segunda fuente independiente.

La referencia actual tiene precedencia declarada sobre `heritage.md`. Esta última reconstruye principios históricos —modelos mentales, manipulación directa, estabilidad, control, modelessness— mediante una síntesis del autor. No se han leído los manuales históricos originales citados: no se presenta esa síntesis como investigación histórica verificada. La guía entre plataformas traduce funciones y vocabulario a distintos frameworks; eso no demuestra que todas las convenciones de Apple sean apropiadas en otros entornos.

La lectura del script revela una selección editorial activa. Consulta JSON de Apple, conserva iOS/iPadOS/macOS, filtra páginas y secciones específicas de otras plataformas, renombra encabezados por clase de dispositivo y convierte tablas y pestañas a Markdown. Elimina imágenes y vídeo salvo sustituciones textuales de algunas celdas, reduce recursos a enlaces relacionados y transforma enlaces a páginas no incluidas en texto sin destino. Protege la guía curada del borrado y limita la poda masiva de archivos; no se ejecutó. No es una captura íntegra de HIG ni una representación visual equivalente. La exclusión de páginas y secciones dedicadas a interacción espacial u otros servicios responde a su alcance, no a falta de interés para P08. El filtrado no elimina toda mención: subsisten ejemplos de tvOS en foco y de visionOS en arrastre y modalidad dentro del texto común.

El valor más transferible del subconjunto está en distinguir operaciones y conservar relaciones durante cambios de contexto. Las reglas específicas de tipografía, materiales, APIs y controles sirven principalmente a Realization y necesitan verificación de versión y ejecución. El estilo de informe, cinco lentes, cuotas de archivos, severidades y secuencia de mejora son decisiones de la skill, no una arquitectura propuesta para Creative Engine.

## Evaluación crítica y contraste

### Principios generales y especialización real

Propósito, agencia, flexibilidad, claridad, oficio y emoción son compatibles con VALIRIS pero, por sí solos, añaden poco a sus contratos. La contribución útil aparece al resolver situaciones: selección que no debe activar todavía, undo cuyo efecto ocurre fuera de la vista, transferencia que cambia de representación, o colaboración que modifica quién puede actuar sobre un mismo objeto. Son especializaciones candidatas, no descubrimientos originales de esos principios ni pruebas de superioridad.

La posibilidad de mantener la función mientras cambia la distribución visible concreta S010-K08 y S003-K06: un panel que se convierte en navegación secuencial debe preservar la tarea y su referente, no solamente una paleta. No se abre otra K para renombrar adaptación. La tipografía y los colores semánticos amplían material de oficio ya cubierto por S010-K03 y S017; las tablas de tamaños y tracking permanecen referencias situadas, no reglas estéticas universales.

### Pérdidas de matiz y discrepancias internas

En `SKILL.md > Lens 4`, la modalidad se resume como tarea breve y única. La página `modality.md` permite también experiencias complejas a pantalla completa. El coste relevante es qué contexto se interrumpe, qué necesita seguir accesible y cómo se sale o recupera el trabajo; una prohibición general de modos eliminaría herramientas legítimas de edición o concentración. No se conserva el resumen como ley.

El lenguaje de crítica mezcla defectos de acceso, fricción y juicios estilísticos bajo grados de gravedad. Una receta genérica puede ser inadecuada, pero una apariencia no basta para afirmar daño de uso o incumplimiento. La propuesta de una firma visual, una paleta acotada o ciertos emparejamientos tipográficos puede ayudar a un encargo concreto; imponerla produciría otra convergencia. Se mantiene la intención de decisiones expresivas relacionadas y se descartan cuotas como requisito de calidad. La belleza sigue teniendo valor propio en VALIRIS.

`code-audit.md` ofrece localización de patrones y revisión de áreas especiales. El código puede revelar una implementación prevista o una ausencia; no acredita el resultado renderizado, todas las configuraciones ni la experiencia real. Las afirmaciones sobre APIs, compatibilidad o nuevas clases de dispositivo quedan documentadas como contenido de la fuente salvo contraste específico. No se certifica su vigencia por haber leído el archivo.

### Contraste normativo acotado: mantener el entorno de la afirmación

Se abrió la [página oficial actual de accesibilidad de Apple](https://developer.apple.com/design/human-interface-guidelines/accessibility.md) para contrastar sus tablas. La simplificación de contraste que aparece en la skill también está en esa página; **no es evidencia de una alteración introducida por el autor de la skill**. La propia guía Apple atribuye esa tabla a WCAG AA. Existe, por tanto, una discrepancia entre ese resumen y la definición normativa de texto grande de [WCAG 2.2, 1.4.3 y glosario](https://www.w3.org/TR/WCAG22/#contrast-minimum), que distingue 18 pt normales o 14 pt en negrita, con equivalentes previstos por la norma. No se interpreta cualquier texto en negrita como exento del contraste normal de WCAG. Véase también la [explicación W3C](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). Se preserva la discrepancia con su procedencia; una tabla de guía nativa no acredita equivalencia universal de conformidad web.

La tabla actual de Apple distingue tamaños predeterminados y mínimos por plataforma. Tampoco se traduce un número en puntos de una plataforma a un mínimo universal en píxeles. Este contraste es selectivo, no una auditoría completa de accesibilidad ni de todas las afirmaciones técnicas del corpus.

## Conocimiento candidato con delta explícito

Las siguientes cinco unidades son **especializaciones documentales**. Su utilidad depende de la situación. No se suman como cinco principios creativos independientes de los 64 anteriores ni se incorporan todavía como instrucciones del motor.

### S016-K01 — Separar foco, selección y compromiso cuando sus consecuencias divergen

**Fuentes:** `references/hig/focus-and-selection.md`, introducción y Best practices; `split-views.md`, selección persistente; `drag-and-drop.md`, selección después de la operación. Todos en el commit fijado.

**Escenario y mecanismo:** un mismo objeto puede estar disponible para la siguiente entrada, seleccionado para una operación o ya activado. Si recorrerlo cambia de contexto o ejecuta una acción, conviene representar esas condiciones como relaciones distintas. Cuando desaparece el referente, decidir dónde queda la atención según modo de entrada y tarea, sin saltar arbitrariamente a otro objeto.

**Delta:** S003-K01 relaciona elección y consecuencia; S003-K06 exige continuidad accesible. Aquí se concreta qué estado posee cada relación y por qué navegar no siempre debe ejecutar. Amplía P05 y P06, con apoyo P03/P04.

**Ejemplo propio:** en una mesa de montaje sonoro, una pista conserva su selección como destino de edición mientras el teclado recorre muestras para escucharlas. Escuchar una muestra no reemplaza la pista. Insertarla requiere un compromiso reconocible; después el fragmento insertado puede ser el nuevo objeto de trabajo.

**Contraejemplo y condiciones:** un instrumento expresivo puede producir sonido al contacto como parte esencial de su respuesta; exigir selección y confirmación separadas destruiría ese valor. Tampoco se presupone que cualquier plataforma implemente el mismo modelo de foco.

**Destino:** Creative, para concebir los estados y efectos; Realization, separadamente, para implementar orden de foco, indicación, selección y retorno verificables en cada entrada. No basta con dibujar un anillo.

### S016-K02 — Hacer comprensibles la unidad y el lugar de una reversión

**Fuente:** `references/hig/undo-and-redo.md`, Best practices, con contraste de S003-K02.

**Escenario y mecanismo:** ofrecer undo no basta cuando la persona desconoce qué conjunto de cambios deshace o dónde se verá el resultado. Definir una unidad significativa de acción, nombrarla y hacer localizable su efecto evita que la recuperación se convierta en una secuencia a ciegas.

**Delta:** S003-K02 ya trata reversibilidad real y consecuencias externas. Esta unidad añade la segmentación perceptible de la historia y la orientación durante su recorrido. No sustituye el análisis de efectos irreversibles.

**Ejemplo propio:** al reorganizar una exposición virtual se mueven varias obras como un grupo. Deshacer restaura ese movimiento conjunto y señala su sala de destino, aunque ahora se esté viendo otra sala; la persona puede entender la reversión sin volver a pulsar por falta de feedback.

**Contraejemplo y límites:** un undo global que borre trabajo posterior de otros colaboradores no se vuelve correcto por mostrar una animación. Una edición continua puede necesitar puntos de recuperación distintos de cada evento de entrada. La granularidad debe respetar intención, propiedad y concurrencia.

**Destino:** ambos, diferenciados. Creative P02/P05/P06 define el compromiso y su recuperación comprensible; Realization implementa agrupación, historial, nombres, foco y comprobación del estado realmente restaurado.

### S016-K03 — Acordar efecto y representación al transferir un objeto

**Fuente:** `references/hig/drag-and-drop.md`, Best practices, Providing feedback y Accepting drops.

**Escenario y mecanismo:** transferir contenido implica decidir si se mueve, copia o referencia y qué representación puede aprovechar el destino. Un objeto editable, una imagen y una extracción de atributos no son equivalentes. Mostrar la consecuencia prevista antes del compromiso y explicar una degradación material conserva un modelo comprensible de lo que sobrevive.

**Delta:** precisa S003-K01 y S010-K06 con la relación entre objeto, destino y fidelidad funcional. No importa automáticamente el comportamiento de copiar entre apps de Apple a todo sistema.

**Ejemplo propio:** una curva de medición pasa de una herramienta de análisis a un cuaderno. Si el cuaderno admite datos, conserva valores y edición; si admite solo imágenes, la representación queda fijada y se comunica esa limitación. Un campo de destinatario, en cambio, puede necesitar únicamente una dirección del contacto: más datos no siempre aportan más valor.

**Contraejemplo y condiciones:** transportar el objeto completo puede exponer información innecesaria o fingir capacidad de edición que el destino no tiene. Una referencia viva introduce dependencia del origen; una copia preserva autonomía pero no actualizaciones. La elección debe pertenecer al mecanismo de producto, no a una animación de arrastre.

**Destino:** Creative P02/P05/P06; Realization para formatos, negociación, estados de transferencia, alternativas de entrada y confirmación real del resultado. No es obligación de introducir drag and drop.

### S016-K04 — Distinguir entregar una copia de abrir una relación de colaboración

**Fuente:** `references/hig/collaboration-and-sharing.md`, distinción send copy/collaboration y opciones de permisos.

**Escenario y mecanismo:** dos acciones llamadas compartir pueden producir mundos posteriores diferentes. Una copia crea otro artefacto; una relación colaborativa mantiene un objeto compartido y modifica quién puede acceder, editar o incorporar participantes. La experiencia debe expresar esa diferencia antes y después del acto.

**Delta:** concreta alcance y consecuencia de S003-K02 mediante identidad persistente y relaciones entre personas. La representación del estado compartido no es solo feedback transitorio ni un botón de envío.

**Ejemplo propio:** una colección de relatos familiares puede enviarse como edición cerrada o abrirse para añadir testimonios. En el segundo caso, la obra indica su condición compartida, quién puede contribuir y dónde revisar cambios; en el primero, actualizar el original no altera silenciosamente la edición entregada.

**Contraejemplo y límites:** una interfaz no debe ofrecer colaboración si solo exporta archivos ni prometer revocar copias ya recibidas. Hacer visibles todos los participantes puede requerir límites de privacidad. Las condiciones de conflicto, acceso y salida necesitan definición propia; esta página no resuelve por sí sola el trabajo colaborativo complejo.

**Destino:** Creative P02/P03/P04/P05/P06; Realization para permisos efectivos, actualizaciones, notificaciones y concordancia entre el estado mostrado y el servidor. No se adopta la ubicación ni la apariencia del control de Apple.

### S016-K05 — Preservar la pregunta sobre los datos al cambiar de canal de lectura

**Fuentes:** `references/hig/charts.md`, Enhancing the accessibility of a chart y navegación; `charting-data.md`, niveles de detalle.

**Escenario y mecanismo:** una representación accesible necesita permitir la operación intelectual pertinente. A veces importa explorar una tendencia por tramos; otras, recuperar cada valor con su contexto. Elegir la granularidad de descripción y recorrido desde esa pregunta evita tanto una lista interminable como un resumen que borra datos necesarios.

**Delta:** S010-K05 protege semántica y comparabilidad; S003-K06 exige completar la tarea. Aquí la precisión adicional está en conservar la misma pregunta y relaciones al pasar de percepción visual a descripción, navegación o sonido, sin imitar literalmente píxeles.

**Ejemplo propio:** un archivo de paisajes sonoros muestra actividad por estaciones. Para descubrir periodos de cambio ofrece un recorrido por intervalos y un resumen de sus límites; para estudiar una grabación concreta permite llegar al valor, fecha y procedencia. La versión hablada mantiene ambas posibilidades según tarea.

**Contraejemplo y límites:** una única descripción de tendencia no permite comprobar una observación puntual; narrar miles de puntos puede impedir percibir la estructura. Los adjetivos interpretativos no deben sustituir valores cuando la persona necesita formar su propio juicio. La equivalencia de acceso se verifica con personas y medios pertinentes, no se presume desde el texto de una especificación.

**Destino:** Creative P06 y P04/P05; Realization para estructura accesible, navegación, etiquetas, agregación y pruebas. No se obliga a incorporar sonido o interacción cuando una representación más sencilla basta.

## Material conservado sin abrir nuevas K

Las guías de tipografía, color, materiales y adaptación constituyen referencia de oficio para Realization. `liquid-glass.md` separa aproximaciones técnicas y especificaciones, pero su receta conserva supuestos de un lenguaje de plataforma. La materialidad puede informar P07; el efecto particular no se vuelve sinónimo de calidad.

Las recomendaciones de AI generativa añaden ejemplos de agencia, revisión, incertidumbre, latencia y feedback, ya conectados con S003-K05, S008-K02 y S010-K06/K10. No constituyen una autorización para alterar Creative Behavior ni una evaluación de modelos. Los principios de propósito, emoción y cuidado amplían contexto documental; no se cuentan de nuevo como mecanismos inéditos.

## Conclusión y cursor exacto

Se conservan cinco especializaciones condicionadas y un corpus de realización que exige lectura selectiva posterior. El paquete completo **no está analizado**: quedan 105 HIG y material visual de los originales. Las cinco K se apoyan en archivos completos, pero no autorizan conclusiones sobre áreas aún no leídas.

Próxima lectura pertinente: `references/hig/multitasking.md`, `windows.md`, `loading.md`, `feedback.md`, `progress-indicators.md`, `searching.md`, `notifications.md` y `machine-learning.md`; sus rutas están verificadas en el manifiesto. Prioridad: estados simultáneos, interrupción y retorno, tareas largas y coordinación; después determinar qué referencias especializadas siguen siendo pertinentes para los escenarios abiertos. Las ilustraciones originales necesarias para juzgar percepción, jerarquía o movimiento requieren inspección aparte. No empezar de nuevo por el SKILL ni cambiar a «completo» por haber terminado este subconjunto.

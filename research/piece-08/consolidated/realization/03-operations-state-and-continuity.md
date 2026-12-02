# Realization — Operaciones, estado y continuidad

Etapa 05. Estas unidades reúnen conocimiento para hacer efectivas operaciones concebidas, sin prescribir modelos de datos, servicios, bibliotecas o una arquitectura. Su parentesco no las hace equivalentes: conservar datos, recuperar una acción, mantener una relación, recordar una interpretación y sostener un compromiso resuelven problemas distintos. Los casos de aplicación son hipotéticos y no ejecutados.

<a id="re-o01"></a>

## RE-O01 — Un estado se realiza desde su causa y su alcance, no desde su apariencia

Un campo vacío puede significar que aún no existe contenido, que un filtro no encuentra coincidencias, que la persona carece de acceso, que la carga no terminó o que el sistema no conoce el resultado. Una misma apariencia no autoriza la misma explicación ni la misma acción. [S003-K03/K05](../../analyses/S003-mblode-product-design.md) hace de esa diferencia un objeto de oficio: producir estados que correspondan a hechos alcanzables y mantener lo desconocido como desconocido.

La respuesta temporal necesita la misma precisión. Inicio de carga y operación en curso no son necesariamente la misma situación; una copia conservada puede ser útil y estar desactualizada; una reacción optimista puede hacer posible continuidad sin demostrar confirmación remota. El problema no consiste en enumerar una cuota de estados. Consiste en saber qué realidad permite afirmar cada uno, qué referencia conserva y qué decisión abre. Un texto «sin resultados» que ofrece crear un objeto puede ser falso si la causa es un permiso insuficiente; un mensaje de éxito puede cerrar una actividad y no necesitar otra llamada a la acción.

**Ejemplo propio.** En una mesa de archivo, una búsqueda devuelve cero grabaciones. Si el conjunto consultado está completo y el filtro es válido, puede ser útil revisar el criterio. Si una parte de los archivos todavía no se ha consultado, esa misma conclusión sería prematura. Si el acceso está limitado, explicar la ausencia debe respetar lo que legítimamente puede revelarse. Las tres situaciones pueden tener superficies parecidas, pero una realización coherente preserva sus causas y no invita a actuar sobre una certeza inexistente.

La continuidad fuera del caso ideal incluye contenido largo, datos extremos pertinentes, idiomas, latencias, pérdida de referencia y modalidades de entrada. Esas condiciones se eligen por el producto, no como una lista obligatoria que añada capacidades nuevas. [S003-K08](../../analyses/S003-mblode-product-design.md) no autoriza introducir una cola sin conexión o persistencia de borradores cuando no han sido concebidas; ayuda a descubrir qué afirmaciones del mecanismo siguen sin sostén.

**Contraejemplo.** Ocho capturas con nombres de estados no demuestran que los estados puedan alcanzarse ni que sus transiciones sean coherentes. Tampoco una demostración que fuerza directamente una variable acredita permisos, recuperación o efecto externo. El estado mostrado puede ser correcto por casualidad y provenir de una cadena insuficiente.

La explicación de esa cadena necesita un nivel de detalle pertinente. [S018-K01/K04](../../analyses/S018-product-breadboarding.md) permite seguir quién aporta información, qué transformación cambia el resultado y cómo llega a la persona. Una normalización interna puede permanecer resumida; una fusión de identidades, una decisión de elegibilidad o una atribución de responsabilidad no debe esconderse bajo «procesar» si cambia la promesa. Completar flechas no autoriza inventar el servicio o dato que falta. Las fronteras de implementación pueden apoyar esa explicación sin reemplazar los ámbitos de experiencia.

**Correspondencia.** Creative P02/P05/P06 decide qué condiciones importan y qué significado tienen. Realization conserva su relación con las causas, el tiempo, la fuente y el alcance de la operación. Si ningún mecanismo produce la información prometida, hace falta revisar la concepción o reconocer la incertidumbre; no dibujar un estado más convincente.

<a id="re-o02"></a>

## RE-O02 — La continuidad depende de qué permanece siendo lo mismo, para quién y en qué contexto

Una entidad puede aparecer en una lista, un mapa, un montaje y una consulta de archivo sin convertirse en cuatro objetos distintos. También puede compartir un título con otras realidades que no deben fusionarse: fotografía, objeto fotografiado y afirmación de procedencia. [S019-K01/K05](../../analyses/S019-ooux-facilitator.md) precisa identidad y proyecciones; [S018-K02/K03](../../analyses/S018-product-breadboarding.md) distingue pertenencia, contexto de acción, navegación, flujo de información y portador de estado.

La realización necesita mantener esas relaciones sin sincronizar indiscriminadamente. Una selección puede ser local a una vista, compartida durante una actividad o conservada para otra sesión. La fotografía puede seguir perteneciendo a una colección mientras cambia su exposición en un inspector. Una actualización de datos no implica navegación; un panel visible puede modificar el alcance de una acción sin crear otro lugar. Ventana nativa, URL y componente técnico son evidencias de implementación, no definiciones automáticas de ámbito experiencial.

El soporte de continuidad también cambia su significado. Un enlace puede conservar dos referencias y un filtro, pero no notas privadas ni un borrador local. El receptor puede carecer de acceso a una versión o ver información actualizada. Portapapeles, historial, copia y vínculo vivo no preservan lo mismo. «Retomar la comparación» necesita precisar qué se retoma y qué se vuelve a calcular; disponer de una URL no acredita recuperación íntegra.

**Ejemplo propio.** Una grabación aparece en búsqueda con lugar y duración, en comparación con el intervalo escuchado y condiciones de captura, y en archivo con procedencia y permisos. La realización conserva su identidad sin mostrar siempre los mismos campos. Al adaptar un panel simultáneo a una secuencia de vistas, el referente y la actividad deben seguir comprensibles. Eso puede requerir otra forma de contexto visible, no la reproducción reducida del diseño anterior. [S010-K08](../../analyses/S010-mobile-design-director.md) y [S016](../../analyses/S016-apple-design-skill.md) aportan esa continuidad entre soportes.

La independencia conceptual de una relación importa técnicamente. Una cesión puede necesitar plazo, responsable y devolución; una revisión puede necesitar identidad, fecha y hallazgos. Reducirlas a etiquetas puede borrar historia o capacidad de actuar. Promover cada propiedad a entidad también puede añadir complejidad sin valor. Retirar una pertenencia de una relación compartida no equivale a borrar el objeto; una cascada técnica no decide esa semántica.

Las entradas convergentes necesitan conservar sus diferencias de causa. Una observación de campo, una contribución declarada y una revisión tras lluvia pueden cambiar la necesidad de riego sin significar lo mismo. Hacer que todos los caminos terminen en «completado» pierde quién observó, qué cambió y qué compromiso sigue pendiente. [S018-K05](../../analyses/S018-product-breadboarding.md) aporta esa coherencia entre mecanismos; representarlos en un mismo modelo no resuelve automáticamente conflictos ni prioridad.

**Correspondencia.** Creative concibe qué identidad, ámbitos y perspectivas sirven al valor. Realization mantiene correspondencias, accesos, versiones y transición entre contextos. La solución existente en código puede revelar una restricción o un precedente; no convierte su ontología en autoridad sobre la experiencia.

<a id="re-o03"></a>

## RE-O03 — Recuperar exige una unidad comprensible y un efecto realmente recuperable

La reversión tiene al menos tres preguntas: qué conjunto constituye una acción para la persona, dónde se reconocerá su efecto y qué consecuencias puede deshacer de verdad. [S003-K02](../../analyses/S003-mblode-product-design.md) conserva reversibilidad semántica; [S016-K02](../../analyses/S016-apple-design-skill.md) añade unidad y lugar. Restaurar bytes no basta si otras personas recibieron información, actuaron sobre ella o si una recuperación borra trabajo posterior válido.

Un historial de eventos físicos puede segmentar demasiado: un arrastre continuo quizá deba reconocerse como una transformación, con puntos pertinentes de recuperación, y no como cientos de acciones. La agrupación excesiva produce el problema opuesto: deshacer una revisión completa puede eliminar decisiones que se querían conservar. Nombrar la acción y hacer localizable su resultado ayuda a que una persona no pulse repetidamente por no percibir lo ocurrido. Mostrar una animación no legitima una unidad mal elegida ni una reversión global sobre trabajo ajeno.

**Ejemplo propio.** Se mueven varias obras de una exposición como grupo y luego se trabaja en otra sala. Deshacer puede restaurar aquel movimiento y señalar su destino, manteniendo el contexto necesario para comprenderlo. Si desde entonces otra participante reorganizó una obra del grupo, restaurar una instantánea completa puede destruir su trabajo. La recuperación deseada necesita una decisión sobre alcance y dependencias; no se obtiene añadiendo un botón undo a la interfaz.

Las operaciones persistentes complican esa relación. Una decisión local puede depender de una regla general y de una versión del material. Retirar solo un valor puede dejar vínculos incoherentes; volver a una instantánea puede borrar excepciones posteriores. La realización debe conservar qué decisiones permanecen y cuáles necesitan revisión conforme al concepto acordado. La posibilidad de recuperar no obliga a conservar toda historia indefinidamente: privacidad, contexto compartido y coste pueden hacer pertinente otra política.

**Contraejemplo.** Ofrecer cinco segundos de undo tras enviar una invitación puede expresar una convención de la fuente, pero no garantiza recuperar lo ya visto o utilizado. Un plazo fijo tampoco demuestra que todas las personas puedan actuar a tiempo. En sentido contrario, exigir confirmación antes de cada nota de un instrumento impediría la acción inmediata que constituye su valor. El grado de compromiso y la recuperabilidad efectiva orientan la decisión; no una regla de fricción mínima o máxima.

**Correspondencia.** Creative concibe compromiso, unidad, recuperación y límites. Realization restaura efectivamente lo pertinente, agrupa, nombra, orienta y comprueba dependencias. Las observaciones normativas fechadas sobre tiempos y prevención de errores se conservan en los expedientes: persistir datos no equivale por sí solo a cumplir un criterio temporal, y el alcance de prevención no cubre automáticamente cualquier acción de producto.

<a id="re-o04"></a>

## RE-O04 — Transferir contenido decide qué sobrevive y quién controla los cambios futuros

Mover, copiar y referenciar pueden tener una apariencia semejante y producir relaciones posteriores muy distintas. Un gráfico editable, una imagen fija y una extracción de valores no son transferencias equivalentes. [S016-K03/K04](../../analyses/S016-apple-design-skill.md) conserva efecto, representación y condición compartida; [C001](../../complementary/C001-instrumental-interaction.md) añade que reutilizar puede mantener vínculos que siguen actuando.

La realización de una transferencia necesita concordancia entre lo que se ofrece, lo que el destino puede usar y lo que realmente recibe. Preservar el aspecto no acredita conservar operaciones de datos; transportar el objeto completo puede exponer información innecesaria. Un campo de destinatario quizá necesite una dirección de contacto y nada más. Una referencia viva conserva actualización a costa de depender del origen y su acceso; una copia gana autonomía y deja de seguir cambios. La elección pertenece al mecanismo de producto, no a una animación de arrastre.

**Ejemplo propio.** Una curva de medición llega a un cuaderno. Si se preservan datos y relaciones, puede seguir permitiendo consulta y edición; si llega como imagen, queda fijada. El cuaderno debe comunicar la capacidad disponible sin fingir que el gráfico aún responde a cambios de datos. Si el vínculo exige que la fuente permanezca accesible, una retirada de permiso puede cambiar lo que se ve. No corresponde reconstruir silenciosamente una versión distinta y llamarla la misma evidencia.

Compartir abre otra distinción: entregar una edición cerrada o mantener un objeto sobre el que otras personas pueden contribuir. En el segundo caso importan autoridad, incorporación de participantes, actualizaciones, salida y conflicto. En el primero, cambiar el original no debería prometer modificar una copia ya entregada. Quitar acceso al vínculo no recupera esa copia. Mostrar una invitación o un icono de colaboración no demuestra acceso efectivo ni aceptación del trabajo compartido.

**Contraejemplo.** Presentar una exportación como colaboración porque todos pueden descargarla confunde independencia y continuidad. El error opuesto sería imponer un vínculo vivo cuando una persona necesita un resultado autónomo para trabajar sin el origen. Una transferencia más rica no siempre es mejor.

**Correspondencia.** Creative decide identidad, alcance, pérdida admisible y relación entre participantes. Realization trabaja formatos, negociación de representación, estados, permisos, actualización y alternativas de entrada. No se prescribe arrastre, formato ni plataforma. La colaboración humana requiere además las distinciones del [capítulo 05](05-shared-agency.md): compartir estado no produce por sí mismo acuerdo.

<a id="re-o05"></a>

## RE-O05 — Una operación persistente conserva la deliberación local mientras cambia el criterio general

Una transformación que afecta a muchos elementos puede seguir siendo material de trabajo en vez de desaparecer al aplicarse. [C001-K01](../../complementary/C001-instrumental-interaction.md) distingue definición, conjunto afectado, decisiones por elemento y resultado conservado. El conocimiento de realización consiste en mantener esas relaciones cuando se ajusta la operación, cambia el material o se incorpora otra decisión.

La persistencia es útil cuando evita rehacer una deliberación significativa. En la preparación de entrevistas, una pauta general puede coexistir con silencios preservados por su sentido. Modificar el criterio no debería borrar inadvertidamente esas excepciones. Pero el vínculo necesita límites: añadir un archivo a una colección no autoriza procesarlo; un fragmento confirmado no tiene por qué seguir cambiando con una propuesta; una edición del origen puede invalidar una excepción referida a posiciones anteriores.

**Ejemplo propio.** Una editora mantiene una propuesta de preparación sonora con intervalos y decisiones locales. Al escuchar un silencio decide conservarlo; después compara una pauta más breve para el resto. La realización puede permitir que el criterio cambie sin perder aquella decisión, conservando el origen y haciendo visible su alcance. Si el intervalo se ha desplazado por un corte en el archivo, mantener el número de segundos ya no conserva necesariamente la excepción. Puede hacer falta reconstruir su referencia o reconocer que dejó de ser válida.

El conjunto también importa. Aplicar una operación a una colección puede no equivaler a aplicarla por separado a cada miembro. Un mismo verbo sobre audio, imagen y texto puede esconder operaciones distintas. La reutilización necesita una relación semántica comprensible, no solo una etiqueta común. La operación persistente tampoco tiene que convertirse en automatización permanente ni en una herramienta visible para cada acción.

**Contraejemplo.** Conservar una red de reglas y excepciones para renombrar un único archivo puede añadir administración. Mantener aparentemente reversible una invitación ya entregada puede ocultar un efecto externo. Una versión provisional también consume recursos o altera expectativas si alguien la ve; provisional no significa inocua.

**Correspondencia.** Creative concibe qué deliberación y control abre la operación. Realization conserva identidad de rangos, dependencias, parámetros, versiones, excepciones y estados de publicación. La extracción de una operación nueva a partir de una construcción es otro mecanismo, tratado en [RE-C07](04-representations-and-computation.md#re-c07); guardar una configuración no realiza automáticamente esa abstracción.

<a id="re-o06"></a>

## RE-O06 — Las relaciones mantenidas y los controles continuos necesitan fijaciones explícitas

Una relación que sigue actuando sobre sus miembros puede convertirse en instrumento. Su realización necesita distinguir pertenencia, regla, desviación local y duración del vínculo. Suspender una relación, cambiarla y borrar sus participantes son operaciones diferentes. [C001-K02/K03](../../complementary/C001-instrumental-interaction.md) permite conservar estas decisiones sin convertir cualquier vínculo en una línea visible o cualquier producto en un editor de nodos.

En una composición temporal, «mantener dos minutos» y «mantener el mismo porcentaje del total» producen resultados diferentes cuando cambia la duración. Una hora de salida fijada puede entrar en conflicto con una relación que desplaza todos los momentos posteriores. La realización no debe resolver la incompatibilidad cambiando silenciosamente la condición menos visible. Una desviación puede ser intencional; necesita conservar respecto de qué referencia existe y qué cambios futuros la afectan.

**Ejemplo propio.** Una coordinadora alarga la escucha en una propuesta de sesión. La conversación sigue a la lectura, un descanso conserva cierta separación y una invitada tiene una salida fija. Hacer manipulables esas relaciones permite percibir qué acompaña el cambio y dónde aparece una incompatibilidad. El material manipulado sigue siendo propuesta; mover los bloques no reprograma compromisos ajenos. El [capítulo de agencia compartida](05-shared-agency.md) conserva ese límite humano.

El control continuo plantea la misma pregunta desde otra dirección: qué material o parámetro queda fijo y qué puede variar conjuntamente. Mantener dos fragmentos sonoros y explorar su mezcla no equivale a mantener una trayectoria y sustituir fuentes. Posición, velocidad, proporción y valor absoluto son correspondencias diferentes. Una respuesta visual con muelle puede mejorar la sensación de un control y no abrir ninguna posibilidad nueva de acción. El ruido motor tampoco debe convertirse automáticamente en decisión artística registrada.

Una modalidad alternativa necesita conservar el problema creativo pertinente. Introducir el valor final puede bastar para una magnitud exacta, pero perder la exploración de una trayectoria. Pasos, puntos editables o valores pueden ofrecer otras formas de recorrerla. La elección depende de la actividad y requiere examen; no se deduce superioridad de más grados de libertad, gesto bimanual o apariencia física. Una reacción inmediata del control no demuestra que el resultado haya terminado de calcularse.

**Correspondencia.** Creative define fijaciones, acoplamientos y valor de la exploración. Realization mantiene restricciones, precisión, correspondencias, latencia, cancelación y alternativas operables. No se importa una teoría total de interacción: lenguaje, explicación y controles convencionales pueden seguir siendo necesarios.

<a id="re-o07"></a>

## RE-O07 — Oportunidades y memoria se realizan conservando sus causas, no fabricando actividad continua

Una experiencia organizada por oportunidades puede permitir que resolver una situación cambie lo que tiene sentido hacer después. Su realización necesita separar disponibilidad, sugerencia y elección. Una condición cumplida no obliga a destacar una oportunidad; destacarla no la ejecuta ni concede autorización. [S022-K01](../../analyses/S022-storylet-system.md) concibe esa arquitectura y la distingue de un recorrido fijo adornado con escenas.

Las combinaciones importan. Dos oportunidades válidas por separado pueden contradecirse juntas o consumir el mismo recurso. Una condición puede cambiar mientras se examina una opción. Una selección editorial puede desplazar indefinidamente a quienes participan menos o llegan más tarde. Las preguntas de cobertura permiten localizar esos problemas; contar opciones no demuestra una distribución justa ni una experiencia valiosa. No se necesita mostrar todo simultáneamente, pero la causa de una restricción funcional relevante debe conservarse.

**Ejemplo propio.** En un archivo vecinal, dos grabaciones del mismo lugar y autorizaciones de escucha pueden hacer pertinente una comparación. Descripciones divergentes pueden abrir una oportunidad de contraste sin declarar cuál es verdadera. Si se retira una autorización, cambia qué puede compartirse. Registrar que una persona abrió la grabación no demuestra que comprendió su contenido; esa señal no debe habilitar una conclusión como si el sistema conociera su mente. La información real carece de la omnisciencia que un autor puede atribuir a personajes de ficción.

La memoria puede transformar un regreso sin necesidad de una actividad nueva. Volver a un lugar del jardín con otra observación puede cambiar la pregunta que se formula. Para realizar esa continuidad interesa conservar qué antecedente explica el retorno, permitir corregirlo y reconocer obsolescencia, retirada o pérdida. Una interpretación errónea no debería fijarse como identidad de la persona. Más memoria no equivale a más valor; olvidar, dejar descansar o cerrar una relación también pueden ser decisiones pertinentes.

**Contraejemplo.** Añadir una actividad de relleno cuando no hay nada útil que hacer cambia una oportunidad en obligación de consumo. Una racha de días o un dato aleatorio no realiza por sí misma el retorno con significado. En otro extremo, reunir dos ramas de una experiencia y suponer que todo participante recibió una evidencia opcional rompe la continuidad aunque todos lleguen a la misma pantalla.

**Correspondencia.** Creative concibe actividades, causas, retorno y valor. Realization conserva reglas, memoria, versiones, concurrencia y estados de ausencia sin inferencias indebidas. La descomposición informativa de S028 tiene otro objeto —qué puede concluirse de cada combinación de evidencias—, desarrollado en [RE-C03](04-representations-and-computation.md#re-c03). No se fusiona con el mero hecho de que una experiencia reaccione al estado.

<a id="re-o08"></a>

## RE-O08 — Separar regímenes o reutilizar recursos conserva beneficios solo si la recomposición sostiene su significado

[S021-K01](../../analyses/S021-oma-brainstorm-triz-lite.md) transforma un acoplamiento que hace costoso conseguir un beneficio; [S026-K01/K02](../../analyses/S026-thinking-triz.md) precisa separación y recurso con función adicional; [S027-K02](../../analyses/S027-generative-thinking.md) cambia qué entidad soporta una restricción. Sus consecuencias de realización son específicas: el coste puede desplazarse y el nombre de la prestación puede ocultar una pérdida.

Separar un estado de ensayo y una referencia publicada puede permitir exploración sin alterar lo que otras personas preparan. Para conservar ambos beneficios, el tránsito necesita significado: qué cambios pasan, qué versión recibe cada participante, qué permanece vinculado y cómo se comparan. Si la actividad exige escuchar y modificar juntos el mismo estado en continuo, posponer toda comunicación hasta una publicación cambia la promesa. Dos estados perfectamente implementados no resuelven esa contradicción conceptual.

La reutilización de una traza exige suficiencia semántica. Una entrega bilateral de un instrumento puede actualizar custodia sin pedir inventario diario. No demuestra funcionamiento, ubicación permanente ni disponibilidad inmediata. Una fecha prometida no acredita devolución efectiva; una fotografía de accesorios no prueba que cada pieza funcione. Añadir una confirmación de estado es trabajo nuevo que debe reconocerse. La existencia de datos tampoco autoriza otro uso por sí sola.

**Ejemplo propio.** Para conservar variantes audiovisuales, podría mantenerse una fuente fijada y decisiones de transformación en lugar de copias completas. Esto abre revisión y comparación de decisiones, pero desplaza coste a cálculo, tiempo y disponibilidad. Si depende de un servicio cambiante, de azar no conservado o de una elección humana ausente, la receta quizá no reconstruya lo pertinente. Puede ser necesario conservar además un resultado. Si la entrega exige obras completas sin fuentes ni capacidad de cálculo, conservar solo recetas incumple la tarea; una ejecución irrepetible tampoco se sustituye por su instrucción.

Los casos de evaluación de S026 muestran sustituciones que deben nombrarse: respuesta aproximada no es ranking completo; convergencia posterior no es consistencia compartida en todo momento; muestra de trazas no es visibilidad de todos los casos; separar colas no crea capacidad física adicional; conducta pasiva no revela necesariamente intención. No se descartan esas soluciones: se conserva qué beneficio real admiten y cuál sacrifican.

**Correspondencia.** Creative puede inventar otro acoplamiento o reparto. Realization trabaja transiciones, dependencias, reconstrucción y costes efectivos. La pertinencia y autoridad del recurso pueden limitar ya la concepción. El patrimonio no exige eliminar toda tensión: un compromiso explícito o una solución convencional suficiente pueden ser mejores que una separación compleja.

## Alcance conjunto

No se construyó ninguna operación, historial, sistema de oportunidades o mecanismo de transferencia. Las lecturas estáticas y los ejemplos publicados no acreditan corrección de un sistema futuro. El oficio conservado permite reconocer qué relación necesita materializarse y qué clase de fallo cambiaría su significado; las tecnologías y pruebas pertinentes dependerán de la concepción que llegue a seleccionarse.

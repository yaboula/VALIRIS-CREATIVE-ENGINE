import hashlib
import json
import pathlib
import re

AUDIT = pathlib.Path('/workspace/scratch/55235b97f453/audit-valiris-rc1')
ROOT = pathlib.Path('/workspace/scratch/55235b97f453/valiris-source')
OUT = AUDIT / 'analysts/p05-p06-p07'
REV = '051a01726708b41572b0d70864e7a079ac48a73c'
INPUT = AUDIT / 'evidence/knowledge-normalized.json'
normalized = json.loads(INPUT.read_text())
expected = {(x['id'], d['specialization']) for x in normalized['items'] for d in x['destinations'] if d.get('status') == 'peer_group_corroboration' and d['specialization'] in ['P05','P06','P07']}
source_items = {x['id']: x for x in normalized['items']}
prefixes = {'P05':'collection/skills/valiris-conceptos-interaccion','P06':'collection/skills/valiris-conceptos-interfaz','P07':'collection/skills/valiris-direccion-artistica'}
suffixes = {'N':'/SKILL.md','C':'/references/constitution.md','Q':'/references/questions.md'}
rows = []


def add(unit, specialization, level, judgment, refs):
    identifier = f'CE-{unit}'
    locators = []
    for part, start, end in refs:
        path = prefixes[specialization] + suffixes[part]
        assert 1 <= start <= end <= len((ROOT/path).read_text().splitlines())
        locators.append({'path':path,'lines':[start,end],'commit':REV,'basis':'lectura propia del destino; localizador individual pertinente'})
    own_canonical = unit.startswith('F') and (6 <= int(unit[1:]) <= 11 or 23 <= int(unit[1:]) <= 33)
    source = source_items[identifier]
    foundation = {
        'destination_reader':'audit_p05_p06_p07',
        'destination_basis':'Lectura propia íntegra previa de SKILL.md, constitution.md y questions.md; este suplemento desglosa el juicio individual, sin nueva ejecución.',
        'destination_reading_record':'analysts/p05-p06-p07/coverage.json',
        'source_reader':'audit_p01_p02',
        'source_basis':'Lectura fuente realizada por el analista P01/P02; su juicio individual y matices se han consultado en los campos judgment y nuances_limits de la normalización, sin adoptar la declaración del constructor.',
        'source_review':{'path':'analysts/p01-p02/knowledge-assessment.json','json_selector':f'/items[id={identifier}]'},
        'source_review_access':{'path':'evidence/knowledge-normalized.json','json_selector':f'/items[id={identifier}]/judgment,nuances_limits,source'},
        'source_locator':source['source'],
        'own_prior_canonical_reading':own_canonical,
        'own_prior_canonical_reading_note':'Además, el capítulo canónico de esta unidad fue leído íntegro por este analista y está registrado en coverage.json.' if own_canonical else 'No se atribuye lectura propia completa de esta unidad canónica; la evaluación de fuente se atribuye al analista P01/P02.',
        'new_original_source_reading':False,
    }
    rows.append({'id':identifier,'specialization':specialization,'level':level,'judgment':judgment,'locators':locators,'foundation':foundation})


add('F01','P06','sustantiva próxima',
    'La identidad se transforma en una decisión de representación: una grabación puede conservar su referente entre búsqueda, comparación y procedencia aunque cambien atributos o permisos. El contraste con dos archivos de aspecto idéntico impide inferir identidad por apariencia; la pluralidad de vocabularios legítimos y la identidad dudosa tienen menos desarrollo aquí que en la unidad fuente.',
    [('N',36,38),('C',21,27)])
add('F03','P06','sustantiva próxima',
    'La cadena fuente, operación y resultado permite juzgar qué afirma una explicación perceptible, de modo que animación o etiqueta de IA no rellenan un mecanismo desconocido. La interfaz puede proponer una capacidad nueva y desarrollar sus condiciones; esta dependencia semántica no exige que toda función esté cerrada antes de explorar una forma.',
    [('N',47,49),('C',40,42)])
add('F06','P05','sustantiva próxima',
    'Escuchar una muestra sin insertarla permite separar exploración y modificación del material, mientras el mapa sonoro desarrolla la diferencia entre foco, selección y compromiso. El instrumento que suena al contacto funciona como contracaso concreto: convertir la distinción en una previa y aprobación obligatorias destruiría su valor.',
    [('N',17,21),('C',17,17)])
add('F06','P06','sustantiva próxima',
    'La distinción se vuelve una cuestión de significado perceptible: señalar una pieza, incorporarla a una comparación y aprobar recursos producen estados distintos que la interfaz debe hacer comprensibles. El dibujo directo mantiene la posibilidad de reunir gesto y efecto, sin introducir confirmación por el mero hecho de que existan categorías analíticas diferentes.',
    [('N',47,49),('C',38,38)])
add('F07','P05','sustantiva próxima',
    'El paso de panorama a detalle conserva o cambia referentes y facultades, y la selección analítica se distingue de filtrar el conjunto o recortar material. El ejemplo de un denominador que cambia convierte la continuidad en una cuestión de actividad y transformación, aunque los dominios de cálculo y la variedad de filtros quedan menos desplegados que en la fuente.',
    [('C',19,23),('N',17,19)])
add('F08','P05','sustantiva próxima',
    'El mismo arrastre de una curva puede producir imagen, datos editables, referencia viva o colaboración sobre un objeto común; la constitución utiliza esa semejanza gestual para inventar y distinguir capacidades. También conserva la pérdida de precisión o editabilidad y el hecho de que revocar un enlace no retire una copia, sin convertir un soporte técnico en garantía de continuidad.',
    [('C',21,23),('N',17,19)])
add('F08','P06','sustantiva próxima según responsabilidad',
    'El enlace de comparación se descompone en objetos, consulta, versión, orden, escala y permisos, de modo que recuperar una ubicación o apariencia no equivale a recuperar la misma pregunta. La elaboración es específica de la representación compartida y sus denominadores; las otras formas de transferencia parcial permanecen principalmente en la fuente y en P05.',
    [('N',38,40),('C',27,29)])
add('F09','P05','sustantiva próxima',
    'La recuperación se concibe por unidades de intención, como mover conjuntamente tres fragmentos, en vez de reproducir cada evento físico del puntero. Su efecto debe poder localizarse y respetar trabajo posterior de otras personas; restaurar datos no retira una invitación leída ni repara por sí mismo la expectativa creada.',
    [('N',44,44),('C',52,52)])
add('F10','P05','sustantiva próxima',
    'La respuesta distingue reconocimiento local, operación en curso y resultado confirmado, y la constitución conecta causas de vacío con continuaciones distintas. Así, una ausencia por filtro o permiso no invita automáticamente a crear otro elemento, y una curva expresiva no cambia el tiempo real de un contador; no se acredita latencia ni éxito por describir una animación.',
    [('N',42,42),('C',54,54)])
add('F10','P06','sustantiva próxima',
    'El estado visible se interpreta como una afirmación: vacío puede significar filtro, falta de acceso, datos aún no recibidos o trabajo completo. Esto permite concebir señales y continuaciones distintas sin una taxonomía universal, preservando que una reacción inmediata del medio no demuestra un efecto externo concluido.',
    [('N',47,49),('C',40,40)])
add('F11','P05','sustantiva próxima',
    'El cambio de modalidad conserva el problema creador pertinente: llegar a dos extremos no sustituye componer una trayectoria ni tener controles etiquetados permite recuperar una pareja sonora perdida. Se admiten puntos, valores, teclado, contacto y puntero según la actividad, mientras continuidad operativa, acceso material y equivalencia sensible conservan comprobaciones distintas.',
    [('N',56,58),('C',63,67)])
add('F11','P06','sustantiva próxima',
    'La representación alternativa debe sostener la comparación que importaba, por lo que un texto puede organizar diferencias y excepciones en lugar de recitar una lista de valores. La skill permite otra precisión y otro camino mediante teclado o cambio de canal, sin declarar idéntico razonamiento, percepción o experiencia por conservar todos los datos.',
    [('N',36,40),('C',25,29)])
add('F11','P07','incorporación selectiva próxima',
    'La continuidad modal se convierte en una decisión artística: una versión sin sonido o con menos movimiento puede conservar agencia y adquirir una cualidad sensible propia. La incorporación diferencia acción, pensamiento y expresión y preserva información esencial, pero no desarrolla aquí el diseño completo de gestos alternativos ni promete la misma experiencia del original.',
    [('N',60,60),('C',72,74)])

add('F23','P05','sustantiva próxima',
    'La limpieza de reproducciones de cartas hace de criterio, ámbito y excepciones una operación reconsiderable que persiste mientras se explora el material. La posible invalidación de una excepción cuando cambia el escaneo y el contracaso del comando puntual dan profundidad causal; mantener esa operación no vuelve provisional una copia ya enviada.',
    [('N',26,26),('C',28,28)])
add('F23','P06','sustantiva próxima según responsabilidad',
    'La representación deja de mostrar sólo el resultado y permite pensar con una operación, reconocer su alcance y conservar una excepción frente a cambios generales. El mecanismo está cerca y no exige dibujar un grafo para renombrar un archivo; las políticas de pertenencia y la invalidación concreta de excepciones al cambiar fuente quedan más desarrolladas en el canon y en P05.',
    [('N',63,63),('C',62,62)])
add('F24','P05','sustantiva próxima',
    'Una distancia, proporción o dependencia puede ser el material de la acción, conservando regla, pertenencia, excepción y posibilidad de suspender el vínculo. El ejemplo de heredar una expresión evaluada en cada instancia frente a copiar un número evita reducir la relación a apariencia compartida, y se mantiene el límite entre compatibilidad geométrica y compromiso humano.',
    [('N',28,28),('C',30,30)])
add('F24','P06','sustantiva próxima con desarrollo selectivo',
    'La interfaz hace visibles diferencias entre transmitir valor, estructura o expresión, y entre pertenencia y regla, para abrir libertades como conservar una relación al cambiar la escala. La línea dibujada no crea por sí misma esa capacidad; la evaluación contextual de cada instancia está menos ejemplificada aquí que en P05 y en la fuente.',
    [('N',63,63),('C',64,64)])
add('F25','P05','sustantiva próxima',
    'Fijar materiales y duración, fijar trayectoria o cambiar duración sobre lo conservado produce instrumentos y preguntas diferentes en el ejemplo sonoro. La trayectoria puede ser el resultado relevante y el control numérico puede superar al gesto vistoso; mayor libertad o ruido de la mano no se convierten automáticamente en dominio expresivo.',
    [('N',30,30),('C',32,34)])
add('F25','P06','sustantiva próxima según responsabilidad',
    'Las fijaciones se representan como libertades comprensibles: mantener un punto, una relación, materiales o un orden deja explorar dimensiones distintas de la construcción. La constitución convierte esa elección en oportunidad generadora sin equiparar parámetros ilimitados con riqueza, y reconoce teclado o entrada numérica como otro control del problema.',
    [('N',63,65),('C',64,64)])
add('F25','P07','incorporación selectiva próxima',
    'La elección de materiales, parámetros o trayectorias se traslada a autoría de un campo de realizaciones, donde más control puede empobrecer una obra. El texto juzga lo que ocurre al prolongarse una estancia, faltar una línea o variar el encuentro, sin exigir todas las combinaciones ni confundir una regla admisible con calidad sensible.',
    [('N',49,51),('C',53,59)])
add('F26','P05','sustantiva próxima',
    'Pedir que una imagen llegue más tarde abre causas distintas, como cambiar inicio, intervalo anterior o regla, y la skill conserva sus consecuencias futuras en vez de presentar una inversa única. El contracaso de alargar la propia imagen y la necesidad de procedencia conocida impiden inferir intención verdadera o procedimiento original desde cualquier resultado.',
    [('N',35,35),('C',39,41)])
add('F26','P06','sustantiva próxima',
    'La representación puede ofrecer causas editables de una consecuencia cuando la construcción conserva operaciones y dependencias, como en la aparición de una voz. Se concibe una capacidad nueva a partir del resultado sin afirmar que una imagen final permite recuperar su proceso verdadero; semejanza y genealogía permanecen separadas.',
    [('N',65,65),('C',66,66)])
add('F27','P05','sustantiva próxima',
    'Una anotación comparativa se vuelve operación al decidir fragmentos de entrada, correspondencias, detalles ligados e intervalos, lo que va más allá de copiar coordenadas o guardar ajustes. La constitución reconoce constantes accidentales, excepciones y posible pérdida de carácter al abstraer; reproducir el primer caso no acredita generalización.',
    [('N',37,37),('C',43,43)])
add('F27','P06','sustantiva próxima',
    'La interfaz convierte una construcción en material que permite decidir qué queda interno, qué pasa a entrada y qué referencia sigue vinculada. Generalizar puede perder una excepción decisiva y reutilización no equivale a adopción comunitaria, por lo que la operación nueva se concibe con sus libertades y obligaciones específicas.',
    [('N',65,67),('C',68,68)])
add('F27','P07','incorporación selectiva próxima',
    'La transformación de obra en instrumento se juzga por lo que se generaliza y por la singularidad que podría perderse, manteniendo la excepción irrepetible como resultado legítimo. La relación amplía la autoría sin convertir reutilización o adopción comunitaria en una escala obligatoria; la mecánica detallada de abstracción de construcciones permanece en otras especializaciones y en la fuente.',
    [('N',78,80),('C',59,59)])
add('F28','P05','sustantiva próxima',
    'Las expresiones de doce minutos más una transición y veinte minutos más otra instancia conservan preguntas y contextos distintos mientras falta una regla. Esa elaboración supera el mero rótulo de pendiente y evita sustituir un hueco por cero, pero no traslada una semántica de cálculo puro a reservas o compromisos externos sin concebir su mecanismo adicional.',
    [('N',37,37),('C',45,47)])
add('F28','P06','sustantiva próxima',
    'Una expresión residual puede mantener hueco, dependencias y contexto de instancia de forma perceptible y discutible, en lugar de colapsar cero, desconocido o contradicción en el mismo estado. El cruce con una apertura artística sirve para distinguir trabajos distintos y no autoriza ejecutar efectos reales pendientes de decisión.',
    [('N',58,58),('C',70,72)])
add('F28','P07','distinción selectiva y acceso al mecanismo profundo',
    'La aportación próxima consiste en impedir que una apertura autoral se trate como cálculo pendiente, dato ausente, incompatibilidad o compromiso sin asumir. Conserva además el límite de efectos externos, pero P07 no desarrolla expresiones residuales por instancia: esa capacidad computacional permanece en la fuente y en P05/P06, sin que la afinidad artística la sustituya.',
    [('N',78,78),('C',57,59)])

add('F29','P06','sustantiva próxima',
    'La representación puede distinguir dato, afirmación, interpretación, apoyo y decisión, de modo que compartir un documento aporta contexto sin adherirse a su conclusión. Esto genera un objeto de discusión más preciso que una marca de visto o acuerdo, sin inferir comprensión o intención privada ni imponer una ontología exhaustiva a todas las notas.',
    [('N',54,54),('C',49,49)])
add('F30','P06','sustantiva próxima con alcance selectivo',
    'Corregir la fecha de una fotografía cambia su posición histórica sin alterar automáticamente permisos, y revisar una duración cambia viabilidad sin renegociar por sí solo compromisos. La dependencia localizada está desarrollada con consecuencias distintas; adquirir partes por recorridos alternativos queda menos próximo que recomponer lo afectado por nueva información.',
    [('N',54,54),('C',51,51)])
add('F31','P06','sustantiva próxima',
    'El reparto de tiempo de un taller puede abrir categorías de valor, premisas y autoridad organizadora, en vez de limitarse a mover horas dentro de un modelo fijo. La representación se transforma así en medio para discutir el argumento y puede cambiar la función, pero no sustituye la decisión de los participantes ni demuestra un modelo validado.',
    [('N',56,56),('C',47,47),('C',55,57)])
add('F32','P06','cautela sustantiva próxima; capacidad generadora más distante',
    'El ejemplo de A y B demuestra que marginales iguales admiten parejas distintas y cambian la frecuencia de que B supere a A, por lo que la independencia inventada altera la pregunta. La distinción entre condición observada e intervención causal también está próxima. En cambio, explorar situaciones completas y fijar condiciones como operación creadora se anuncia por acceso, con menos desarrollo que la cautela matemática.',
    [('N',56,56),('C',53,53),('Q',29,31)])
add('F33','P06','sustantiva próxima con desarrollo selectivo',
    'Examinar varias explicaciones permite distinguir información que realmente discrimina modelos de una observación compatible con todos, y juzgar una decisión dentro de los casos examinados. El texto mantiene valores y creencias separados y no convierte más modelos en más evidencia; la capacidad se sostiene conceptualmente sin especificar una interfaz completa de comparación ni prometer robustez universal.',
    [('N',56,56),('C',55,57),('Q',31,31)])
add('F34','P05','sustantiva próxima',
    'Una demostración de qué significa acabar antes puede reparar el referente compartido sin resolver qué alternativa desea cada persona. La interacción mantiene suficiente comprensión para la tarea, apoyo, compromiso y ejecución como relaciones diferentes, evitando que la reparación se convierta en confirmación rutinaria o consenso forzado.',
    [('N',49,51),('C',56,58),('Q',31,31)])
add('F34','P06','sustantiva próxima',
    'El mismo documento no asegura referencia común si cambian selección, versión o práctica, y recorrer un caso o comparar consecuencias puede reparar esa diferencia. La interfaz hace disponible esa reparación material sin marcar adopción por comprensión ni exigir validar cada gesto; la relación genera una capacidad discutible, no sólo una salvaguarda abstracta.',
    [('N',67,67),('C',77,77)])
add('F35','P05','incorporación selectiva breve',
    'El núcleo reconoce que una representación ayuda a negociar pero no concede autoridad ni calcula un acuerdo justo, y las preguntas abren el paso de mostrar relaciones a organizar decisiones. La diferencia entre comprender, recomendar y gobernar tiene así una entrada próxima, aunque el pluralismo entre prácticas y sus topologías no se desarrolla con un caso propio como en P06.',
    [('N',49,51),('C',56,58),('Q',31,31)])
add('F35','P06','sustantiva próxima',
    'Técnico, intérprete y coordinación organizan el mismo ensayo mediante dependencias, continuidad y compromisos, mostrando cómo un formulario único puede quitar autoridad a una práctica. La correspondencia parcial conserva diferencias productivas en vez de imponer un mapa total, de modo que el conocimiento transforma la representación y el papel mediador del producto.',
    [('C',79,83),('N',67,67)])
add('F36','P05','sustantiva próxima',
    'Aceptar horario y recursos puede depender del paquete, por lo que cambiar una carga de trabajo crea otra relación y no hereda automáticamente el apoyo. La interacción conserva referente, alcance y versión con posibilidad de desacuerdo o salida, sin confundir compatibilidad calculada con aceptación del conjunto.',
    [('N',49,51),('C',56,58)])
add('F36','P06','sustantiva próxima',
    'La propuesta conjunta se vuelve material editable con versiones, dependencias y consecuencias, como cuando la participación de alguien depende de quién más colabore. La aceptación no se traslada a una recombinación y un cálculo de compatibilidad no obtiene compromiso, pero la representación sí puede abrir una negociación que antes no tenía objeto claro.',
    [('N',67,67),('C',81,83)])
add('F37','P05','acceso cercano con distinción condensada',
    'Las preguntas nombran un compromiso condicionado por un hecho observable y remiten a diferencias de expectativas, mientras el núcleo protege alcance de aceptación y autoridad. Ese acceso es pertinente, pero núcleo y constitución no desarrollan la operación de actuar juntos sin compartir pronóstico ni quién observa la condición y cuándo, por lo que el mecanismo específico sigue dependiendo de profundización.',
    [('Q',31,31),('N',49,51),('C',56,58)])
add('F37','P06','incorporación selectiva próxima',
    'El núcleo y la constitución permiten acordar qué hacer ante una contingencia observable sin exigir una previsión compartida, convirtiendo el desacuerdo sobre futuro en otra clase de objeto negociable. El mecanismo central está próximo, mientras momento, atribución de observación, capacidad de respuesta y posibles asimetrías de la señal requieren la unidad fuente cuando determinen la concepción.',
    [('N',67,67),('C',81,85)])
add('F38','P06','incorporación selectiva próxima',
    'La herramienta local se separa de su adopción por una comunidad y de derechos sobre obras, aprendizaje o mantenimiento, preservando que una invención no impone obligaciones colectivas. La representación puede hacer discutibles esas decisiones, pero la evolución prolongada de una práctica y sus mecanismos de aprendizaje comunitario permanecen más desarrollados en la fuente.',
    [('N',67,67),('C',68,68),('C',83,85)])

add('J01','P05','incorporación próxima condensada',
    'La suficiencia se define por el objeto: una intervención parcial puede concluir, mientras una capacidad global debe sostener consecuencias y continuación fuera del caso ideal. El alcance del juicio y de lo todavía indeterminado está explícito, aunque la caracterización detallada de incertidumbres pertinentes y destinatarios se recupera mediante el acceso al canon.',
    [('N',70,74),('C',72,76)])
add('J01','P06','sustantiva próxima',
    'La evidencia y la precisión se eligen según la afirmación: un boceto sirve para discutir relación espacial y otra evidencia hace falta para que una persona encuentre antes una anomalía. Se permite terminar una señal local o desarrollar una consecuencia conceptual, sin que incertidumbre de otro alcance obligue a convertir la concepción en investigación exhaustiva.',
    [('N',72,76),('C',90,90),('C',96,98)])
add('J01','P07','sustantiva próxima según responsabilidad',
    'El ajuste de imagen y título de una cubierta puede ser un trabajo profundo y completo sin reformular todo el producto, y la evidencia se escoge por la cualidad afirmada. Una secuencia escrita deja pendiente el ritmo sensible y una laguna relevante permanece delimitada, sin exigir que toda decisión artística abra un programa de pruebas.',
    [('N',80,89),('C',117,123)])
add('J02','P05','incorporación próxima condensada',
    'La alternativa pertinente cambia relación, acciones o consecuencias y debe hacer reconocible qué conserva y qué pierde, incluida una convención cuando ayude a decidir. El contracaso del instrumento inmediato muestra una diferencia sustancial sin obligar a comparar variantes en todo encargo ni a producir novedad gestual.',
    [('N',17,21),('N',70,72),('C',47,47)])
add('J02','P06','sustantiva próxima',
    'Matriz estable y secuencia contextual conservan datos pero pueden ofrecer decisiones diferentes, de modo que sustancial no significa cambiarlo todo ni sólo cambiar apariencia. También son candidatos una convención, una herramienta fuera de pantalla o ninguna intervención, y la comparación no impone cuota, novedad ni una única variable cuando se está explorando una dirección.',
    [('N',74,74),('C',92,92)])
add('J02','P07','sustantiva próxima',
    'Las alternativas se juzgan por relaciones expresivas y pérdidas reales, no por una cuota de variantes o una diferencia superficial de estilo. La skill permite conservar una composición convencional y decidir entre obras logradas sin mezclarlas, manteniendo la escala y materialidad pertinentes al objeto artístico.',
    [('N',69,71),('N',87,87),('C',100,106)])
add('J03','P05','incorporación breve con dependencia de profundización',
    'El núcleo pide explicar qué cambia, qué se conserva y qué se pierde, y la constitución permite discutir una interacción por su relación con el valor del encargo. Esa comparación situada está próxima, pero control de condiciones, cambios simultáneos y límites de inferencia causal tienen menos elaboración propia que en P06/P07 y requieren el canon para un juicio más exigente.',
    [('N',70,72),('C',72,76)])
add('J03','P06','sustantiva próxima',
    'La constitución distingue aislar una variable para estudiar su efecto de cambiar varias relaciones para abrir una dirección, y admite que lo segundo impida atribuir una causa única. El juicio separa defecto, intención todavía no sostenida y preferencia entre alternativas logradas, sin convertir comparación material en superioridad universal.',
    [('N',74,76),('C',92,94)])
add('J03','P07','sustantiva próxima',
    'Contenido, proporción, escala, duración, contexto y madurez determinan qué permite comparar una manifestación, por lo que una textura real frente a un marcador no aísla la dirección. Una versión posterior no gana por fecha y una preferencia no demuestra fallo de una intención distinta, sin que estas distinciones impidan elegir con razones sensibles.',
    [('N',69,69),('N',87,87),('C',100,102)])
add('J04','P05','sustantiva próxima',
    'El núcleo distingue viabilidad concebida, revisión documental, funcionamiento ejecutado y experiencia observada, impidiendo que una aprobación se convierta en prueba de usabilidad o acceso. El límite se aplica a la promesa específica de interacción, incluidos precisión, latencia y recuperación, y no obliga a dejar de concebir mientras falte comprobación material.',
    [('N',42,44),('N',58,58),('N',72,74),('C',67,67)])
add('J04','P06','sustantiva próxima',
    'Un boceto puede sostener una relación espacial o una muestra permitir discutir alineación sin demostrar comprensión, legibilidad efectiva o accesibilidad. La constitución identifica escala y tiempo pertinentes y conserva la diferencia entre aprobación y efectos humanos, además de no trasladar a la colección los resultados textuales históricos de P06.',
    [('N',76,76),('C',90,90),('C',98,98)])
add('J04','P07','sustantiva próxima',
    'Un estudio de color permite juzgar relaciones a su escala y una secuencia escrita permite discutir una idea temporal, sin demostrar emoción, recuerdo, acceso o ritmo efectivo. La constitución añade que revisar con el mismo modelo no equivale a evaluación independiente y citar un dossier no demuestra observación de sus materiales, preservando concepción sin fingir recepción.',
    [('N',31,31),('N',87,89),('C',121,123)])
add('J05','P05','incorporación selectiva condensada',
    'Una dificultad material puede revelar un problema conceptual y permitir reconsiderar la dirección como alternativa explícita, mientras la comparación conserva lo que cambia y lo valioso del encargo. La orientación crítica está presente sin obligar a reparación mínima o siete intervenciones, pero el análisis de causas y transferencia de virtudes tiene menos ejemplo propio que en P06/P07.',
    [('N',70,72),('C',72,76)])
add('J05','P06','sustantiva próxima',
    'La crítica puede reparar una señal local o revelar que la representación equivocó la pregunta, y el alcance del hallazgo decide si hace falta otro juicio sobre la misma posibilidad. La virtud de otra dirección sólo se transfiere con sus dependencias, como estabilidad de referencias frente a una textura inseparable de escala, sin sumar rasgos para evitar una elección.',
    [('N',74,76),('C',94,96)])
add('J05','P07','sustantiva próxima',
    'El juicio articula qué relación tiene fuerza y qué cambio la conservaría o transformaría, pudiendo cuestionar el origen de la dirección sin cuota de elogios ni obligación de arreglo mínimo. El caso de trasladar un encuentro denso a una versión espaciada conserva la dependencia de saturación y acepta una pérdida real cuando la virtud no sobrevive al nuevo conjunto.',
    [('N',69,71),('C',104,106)])

actual = {(row['id'],row['specialization']) for row in rows}
assert len(rows) == len(actual), 'Duplicate destination'
assert actual == expected, {'missing':sorted(expected-actual),'unexpected':sorted(actual-expected)}
for row in rows:
    sentences = [s for s in re.split(r'(?<=[.!?])\s+',row['judgment']) if s]
    assert 2 <= len(sentences) <= 3, (row['id'],row['specialization'],len(sentences))
    declared = next(d for d in source_items[row['id']]['destinations'] if d['specialization'] == row['specialization'])['declared_mapping']
    assert row['judgment'] not in [declared.get('contribution'), declared.get('adaptation'), declared.get('preserved_limits')]
rows.sort(key=lambda r:(r['id'],r['specialization']))
counts = {s:sum(r['specialization']==s for r in rows) for s in ['P05','P06','P07']}
result = {
    'schema':'valiris.audit.destination-supplement.v1',
    'analyst':'audit_p05_p06_p07',
    'candidate_commit':REV,
    'scope':'Desglose individual de todos los pares P05/P06/P07 con status peer_group_corroboration en el archivo de entrada; no reevaluación global ni ejecución adicional.',
    'input_snapshot':{'path':'evidence/knowledge-normalized.json','sha256':hashlib.sha256(INPUT.read_bytes()).hexdigest(),'selection':'items[*].destinations[*] where status=peer_group_corroboration and specialization in P05,P06,P07'},
    'number_of_records':len(rows),
    'counts_by_specialization':counts,
    'level_note':'Próxima designa mecanismo o juicio desarrollado en núcleo/constitución; selectiva reconoce transformación pertinente sin desplegar toda la unidad; acceso indica dependencia de profundización. Ningún nivel atribuye eficacia observada.',
    'source_review_note':'La lectura fuente de P01/P02 y sus matices se conservan como fundamento identificado; los juicios de destino se redactan aquí desde lectura propia, no desde la contribución declarada del constructor.',
    'new_original_source_readings':[],
    'validation':{'expected_pairs':len(expected),'actual_pairs':len(actual),'exact_set_match':actual==expected,'duplicate_pairs':0,'all_judgments_two_or_three_sentences':True,'new_exercises':0,'source_mutations':False},
    'records':rows,
}
(OUT/'destination-supplement.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')

new_reads = [
    {'path':'evidence/knowledge-normalized.json','mode':'partial_structured','selectors':['metadata keys','items[id in selected 29 units]/id,title,source,judgment,nuances_limits','items[*]/destinations[*]/status,specialization','selected pair identifiers'],'note':'La primera salida de destinos completos se truncó y no se cuenta como lectura íntegra; campos pertinentes recuperados selectivamente.'},
    {'path':'analysts/p01-p02/knowledge-assessment.json','mode':'metadata','selectors':['top-level keys','items length'],'note':'Juicios fuente consultados mediante su normalización, no se declara relectura completa de este archivo.'},
    {'path':prefixes['P06']+'/references/constitution.md','commit':REV,'mode':'focused_rereading','ranges':[[21,29],[34,42],[47,57],[62,72],[77,85],[90,98]]},
    {'path':prefixes['P06']+'/SKILL.md','commit':REV,'mode':'focused_rereading','ranges':[[36,58]]},
    {'path':prefixes['P05']+'/SKILL.md','commit':REV,'mode':'focused_rereading','ranges':[[70,74]],'note':'70–72 recuperado por separado tras truncación.'},
    {'path':prefixes['P07']+'/references/constitution.md','commit':REV,'mode':'focused_rereading','ranges':[[53,59],[100,110],[115,123]]},
    {'path':prefixes['P05']+'/references/questions.md','commit':REV,'mode':'focused_rereading','ranges':[[29,32]]},
    {'path':prefixes['P06']+'/references/questions.md','commit':REV,'mode':'focused_rereading','ranges':[[27,31]]},
]
coverage = {'schema':'valiris.audit.supplement-coverage.v1','analyst':'audit_p05_p06_p07','candidate_commit':REV,'prior_full_destination_reading':'analysts/p05-p06-p07/coverage.json','new_original_source_readings':[],'note':'No se necesitó nueva lectura de unidades originales; se recuperaron sólo pasajes de destinos ya leídos para individualizar profundidad y límites. No se repitieron ejercicios.','records':new_reads}
(OUT/'destination-supplement-coverage.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n')
parsed = json.loads((OUT/'destination-supplement.json').read_text())
assert parsed['number_of_records']==57 and parsed['validation']['exact_set_match']
print(json.dumps({'records':len(rows),'counts':counts,'exact_set_match':True,'new_original_source_readings':0,'output':'analysts/p05-p06-p07/destination-supplement.json'},ensure_ascii=False))

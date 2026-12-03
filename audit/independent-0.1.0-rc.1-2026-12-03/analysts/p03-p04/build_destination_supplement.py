import hashlib
import json
from collections import Counter
from pathlib import Path

AUDIT = Path('/workspace/scratch/55235b97f453/audit-valiris-rc1')
REPO = Path('/workspace/scratch/55235b97f453/valiris-source')
OUT = AUDIT / 'analysts/p03-p04'
COMMIT = '051a01726708b41572b0d70864e7a079ac48a73c'
BASES = {
    'P03': 'collection/skills/valiris-arquitectura-experiencia/',
    'P04': 'collection/skills/valiris-experiencia-usuario/',
}
FILES = {'core': 'SKILL.md', 'constitution': 'references/constitution.md', 'questions': 'references/questions.md'}
DIRECT = 'incorporación directa con desarrollo próximo'
SELECTIVE = 'incorporación selectiva con desarrollo próximo'
CONDENSED = 'desarrollo próximo sustantivo; núcleo condensado'

normal_path = AUDIT / 'evidence/knowledge-normalized.json'
normal_bytes = normal_path.read_bytes()
normal = json.loads(normal_bytes)
source_review_path = AUDIT / 'analysts/p01-p02/knowledge-assessment.json'
source_review_bytes = source_review_path.read_bytes()
source_review = json.loads(source_review_bytes)
source_index = {x['id']: (n, x) for n, x in enumerate(source_review['items'])}
normal_index = {x['id']: (n, x) for n, x in enumerate(normal['items'])}
coverage = json.loads((OUT / 'coverage.json').read_text())
coverage_by_path = {x['path']: x for x in coverage['files']}
expected = {
    (x['id'], d['specialization'])
    for x in normal['items']
    for d in x['destinations']
    if d['specialization'] in BASES and d['status'] == 'peer_group_corroboration'
}
assert len(expected) == 41, f'Cambió el conjunto pendiente: {len(expected)}'
records = []


def add(knowledge_id, specialization, level, judgment, refs):
    knowledge_id = 'CE-' + knowledge_id
    n, source_item = source_index[knowledge_id]
    m, normal_item = normal_index[knowledge_id]
    assert normal_item['judgment'] == source_item['assessment']
    assert normal_item['nuances_limits'] == source_item['nuances_and_limits']
    locators = []
    for kind, a, b in refs:
        path = BASES[specialization] + FILES[kind]
        lines = (REPO / path).read_text().splitlines()
        assert 1 <= a <= b <= len(lines), (path, a, b, len(lines))
        previous = coverage_by_path[path]
        assert previous['commit'] == COMMIT
        assert previous['status'] == 'lectura completa'
        assert previous['sha256'] == hashlib.sha256((REPO / path).read_bytes()).hexdigest()
        locators.append({
            'path': path,
            'commit': COMMIT,
            'lines': [a, b],
            'url': f'https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/{COMMIT}/{path}#L{a}-L{b}',
            'basis': 'lectura propia del destino; no mera localización del constructor',
        })
    records.append({
        'id': knowledge_id,
        'specialization': specialization,
        'level': level,
        'judgment': judgment,
        'locators': locators,
        'foundation': {
            'destination_reader': 'audit_p03_p04',
            'destination_reading': 'Lectura completa previa de SKILL.md, constitution.md y questions.md del paquete, acreditada en analysts/p03-p04/coverage.json; el juicio individual se formula en este suplemento.',
            'source_reader': 'audit_p01_p02',
            'source_reading': source_item['source_read'],
            'source_locator': source_item['source'],
            'source_review': {
                'path': 'analysts/p01-p02/knowledge-assessment.json',
                'json_selector': f'/items/{n}',
                'id': knowledge_id,
                'sha256': hashlib.sha256(source_review_bytes).hexdigest(),
            },
            'source_assessment_consulted_here': {
                'path': 'evidence/knowledge-normalized.json',
                'json_selector': f'/items/{m}',
                'fields': ['id', 'title', 'judgment', 'nuances_limits', 'source'],
                'sha256': hashlib.sha256(normal_bytes).hexdigest(),
                'note': 'Se leyó el juicio individual del analista de fuente, no se adoptó la declaración del constructor; assessment y nuances_and_limits coinciden con el registro del analista.',
            },
            'new_original_source_reading_by_this_analyst': False,
            'scope': 'Juicio textual sobre incorporación y transformación del conocimiento en el destino. No acredita ejecución, calidad de una experiencia observada ni beneficio causal.',
        },
    })


add('F01', 'P03', DIRECT,
    'La identidad se vuelve un criterio arquitectónico para hacer converger accesos sin confundir la pieza, su reproducción, las afirmaciones sobre ella y los derechos que tienen historias distintas. La posibilidad de mantener una identidad dudosa y descripciones incompatibles evita que organizar exija fusionar prematuramente referentes; el núcleo aporta la distinción y la constitución desarrolla ese contracaso.',
    [('core',22,24),('constitution',9,9),('questions',9,9)])
add('F02', 'P03', DIRECT,
    'Dar vida propia al préstamo permite concebir prórroga, sustitución y desacuerdo sin alterar la identidad del instrumento: la distinción produce posibilidades organizativas concretas. El contracaso del horario estable limita esa promoción a entidad o ámbito independiente, de modo que la profundidad del ejemplo no se convierte en una obligación de representar cada sustantivo como objeto autónomo.',
    [('core',22,22),('constitution',11,13),('questions',9,9)])
add('F03', 'P03', SELECTIVE,
    'P03 incorpora la promesa explicable al exigir que la organización haga accesible el mecanismo central y sostenga sus consecuencias, actores y momentos; separar categorías de exposición no realiza por sí mismo el transporte de una obra. Es una transformación pertinente hacia la suficiencia arquitectónica, con abstracción proporcional al encargo, aunque no desarrolla aquí toda la descomposición funcional del mecanismo original.',
    [('core',66,68),('constitution',13,17),('constitution',101,107),('questions',11,11)])
add('F04', 'P03', DIRECT,
    'La convergencia de entradas por pieza, fecha o compromiso preserva diferencias entre estado del mundo y obligación: retirar una exposición puede dejar pendiente retirar un compromiso, y completar un envío no demuestra que la exposición ocurrió. La distinción entre fecha del hecho y llegada de su observación añade profundidad temporal; la organización compartida no convierte por sí sola esas entradas en acuerdo humano.',
    [('core',22,24),('constitution',15,17),('questions',11,11)])
add('F05', 'P04', DIRECT,
    'El contraste entre aprender a observar un grabado y localizar una pieza ya conocida hace que la carga se juzgue por la actividad que posibilita, en lugar de por el número de pasos. P04 desarrolla también quién recibe el coste y qué trabajo cognitivo desaparece al automatizar, por lo que la reducción de esfuerzo puede ser una mejora o vaciar la experiencia según la situación; no se presupone que dificultad o duración produzcan aprendizaje.',
    [('core',30,34),('constitution',23,33),('questions',15,17)])
add('F06', 'P04', DIRECT,
    'Enfocar, seleccionar, actuar y asumir consecuencias se traducen en relaciones que una persona debe poder anticipar y comprender cuando tienen efectos diferentes. El instrumento musical aporta el límite generador: unir percepción y acción puede ser precisamente el control buscado, de modo que distinguir significados no impone confirmaciones ni separación temporal a todo gesto.',
    [('core',40,40),('constitution',39,39),('questions',23,23)])
add('F07', 'P03', SELECTIVE,
    'Distinguir pertenencia, contexto de acción, navegación y transformación permite concebir comparación, consulta de procedencia y revisión de resultados como ámbitos simultáneos sin trasladar ni duplicar el referente. La incorporación es arquitectónicamente sustantiva, pero el filtro se explica aquí como cambio de visibilidad sin cambio necesario del conjunto: el destino no despliega la precisión analítica sobre dominio de cálculo o denominadores que el analista de fuente ha contrastado en P02.',
    [('core',32,34),('constitution',23,23),('questions',17,17)])
add('F08', 'P03', CONDENSED,
    'La constitución distingue transportar un resultado, una referencia viva, una selección o la definición de una operación y muestra pérdidas diferentes de versión, permisos o gesto expresivo. Esa diferenciación convierte el paso entre ámbitos en una decisión de continuidad con costes propios; el límite no es conservarlo todo, sino identificar lo que la relación necesita, mientras el núcleo condensa sobre todo la insuficiencia de que un enlace siga abriendo.',
    [('core',32,32),('core',52,52),('constitution',25,25),('questions',17,17)])
add('F09', 'P03', DIRECT,
    'La recuperación se sitúa allí donde ocurrió el efecto: deshacer la edición de un compromiso no retira lo leído ni la acción que otra persona realizó fuera del sistema. Esto genera una exigencia de acceso y relación entre el cambio, sus destinatarios y la reparación pendiente, sin atribuir a un historial o a la sincronización técnica la reparación humana que todavía falta.',
    [('core',56,56),('constitution',79,81),('questions',45,45)])
add('F09', 'P04', DIRECT,
    'P04 desarrolla qué significa recuperar una intención cuando volver a una versión puede borrar aportes posteriores y no deshacer las consecuencias que otras personas ya asumieron. La unidad de recuperación, el lugar del efecto, quién resulta afectado y la explicación o compensación vuelven el problema experiencialmente concreto; restaurar datos no ofrece por ello una promesa general de reversibilidad.',
    [('core',44,44),('constitution',45,45),('questions',23,23)])
add('F10', 'P04', DIRECT,
    'Las distintas causas de vacío importan porque una ausencia mal interpretada puede provocar trabajo repetido o conclusiones sociales falsas, no sólo una pantalla poco clara. La distinción entre recibir una entrada, completar un efecto, reproducir contenido y comprenderlo desarrolla honestidad de estados con consecuencias humanas; se limita a estados significativos que la capacidad pueda alcanzar y no obliga a inventar una taxonomía universal.',
    [('core',42,42),('constitution',41,47),('questions',23,23)])
add('F11', 'P04', DIRECT,
    'P04 distingue acceder a controles de conservar una actividad, un razonamiento o una trayectoria expresiva: enumerar valores puede perder la comparación y alcanzar el parámetro final puede perder el gesto de composición. La constitución añade combinaciones situadas de entrada, salida, asistencia y postura, permitiendo concebir otra relación valiosa sin afirmar equivalencia sensible ni accesibilidad ya verificada.',
    [('core',76,78),('constitution',105,111),('questions',59,59)])
add('F12', 'P04', DIRECT,
    'Ante cualidades en tensión, el núcleo propone examinar qué acoplamiento causa la pérdida y permite alterar la relación entre ensayo, compromiso y trabajo compartido. La constitución conserva recomposición y coste trasladado a participantes concretos, por lo que separar puede producir otra experiencia pero no demuestra que haya desaparecido el conflicto de intereses ni que todo compromiso admita una solución conjunta.',
    [('core',32,34),('constitution',29,33),('questions',15,15)])
add('F13', 'P04', DIRECT,
    'Distribuir exploración privada y estabilidad compartida, o una propuesta nueva y una versión ya comunicada, se transforma en una organización temporal de la experiencia con obligación de recomponer. El contracaso de la interpretación continua conserva el límite de la fuente: separar gesto y percepción puede destruir el valor buscado, de modo que borrador y publicación no se convierten en estados obligatorios de toda actividad.',
    [('core',32,32),('constitution',29,33),('questions',15,15)])
add('F23', 'P03', DIRECT,
    'Una selección por criterio puede permanecer como definición con ámbito, excepciones y resultados, permitiendo volver sobre la intención en vez de limitarse a recordar o deshacer el acto. P03 desarrolla qué efecto sigue activo y qué revisión afectaría a otros, lo que da a la operación una presencia arquitectónica reconocible; la invalidación concreta de excepciones al cambiar una fuente sigue requiriendo la unidad más detallada.',
    [('core',52,52),('constitution',55,55),('questions',35,35)])
add('F27', 'P03', DIRECT,
    'La segunda vida de una construcción como instrumento se concreta mediante entradas, dependencias, decisiones fijas y grados de libertad, y mediante un parentesco reconocible entre obra e instrumento con vidas distintas. La singularidad que una plantilla podría destruir funciona como contracaso real; la incorporación no desarrolla toda la comprobación de generalización en otro caso que el analista de fuente localiza en P01/P02.',
    [('core',52,52),('constitution',57,57),('questions',35,35)])
add('F28', 'P03', SELECTIVE,
    'La expresión residual y el contexto que explica su límite permiten dar sitio arquitectónico a un resultado parcial sin convertir una incógnita en cero ni una decisión pendiente en autorización. El ejemplo diferencia cálculo, autoridad e interpretación artística, por lo que supera la mera tolerancia de un formulario incompleto; la semántica más detallada de ramas, sumas y contextos de instancia no se reproduce en este destino.',
    [('core',54,54),('constitution',59,63),('questions',37,37)])
add('F28', 'P04', SELECTIVE,
    'Una escena de sombras permite trabajar con relaciones espaciales mientras sigue abierta su duración, conservando el valor presente de la exploración y diferenciando intención artística de elección ausente. P04 desarrolla la vivencia de esa incompletitud y su límite frente a un efecto físico pendiente de autorización, aunque no incorpora el mecanismo computacional completo de evaluación residual por instancia.',
    [('core',52,52),('constitution',55,57),('questions',31,31)])
add('F29', 'P04', DIRECT,
    'La experiencia de examinar una afirmación mantiene separadas evidencia, interpretación y posición: más datos pueden cambiar una conclusión sin resolver valores incompatibles ni producir adhesión. El desarrollo de comprensión mediante material y la posibilidad de reparar una interpretación sin apoyar la propuesta ofrecen acciones concretas para esa diferencia, sin atribuir estados mentales a partir de reproducción, lectura o presencia.',
    [('core',42,42),('core',50,50),('core',58,58),('constitution',55,61),('constitution',73,73),('questions',33,33)])
add('F30', 'P04', SELECTIVE,
    'La llegada fragmentaria de información puede revisar la conclusión dependiente sin invalidar todo el trabajo ni interrumpir cada actividad, y P04 hace examinable qué afirmación depende de qué evidencia. El destino desarrolla especialmente la reconsideración localizada y la continuidad de la experiencia, preservando la independencia de autoridad, compromisos y preferencias; las vías alternativas de adquisición y la compatibilidad detallada entre aportes quedan menos desplegadas.',
    [('core',50,52),('constitution',59,59),('questions',33,33)])
add('F31', 'P04', SELECTIVE,
    'P04 permite distinguir variar dentro de un modelo de cuestionar lo que el modelo omite, y reconoce que pedir más datos o añadir parámetros puede ser irrelevante ante otra clase de desacuerdo. Esa distinción puede transformar la actividad de examen y deliberación, pero el destino desarrolla sobre todo la experiencia de la discrepancia y no una autoría completa de la estructura del modelo.',
    [('core',50,50),('constitution',55,61),('questions',33,33)])
add('F33', 'P04', SELECTIVE,
    'Los escenarios se presentan como consecuencias bajo supuestos y la dirección que funciona en ellos conserva un alcance delimitado, sin convertirse en predicción ni en robustez universal. P04 distingue discrepancias sobre modelo, valores y propuesta sin imponer utilidad numérica; la comparación de acciones a través de familias de explicaciones y la localización detallada de su sensibilidad no se desarrollan aquí con la profundidad que el analista de fuente identifica en P02.',
    [('core',50,52),('constitution',55,65),('questions',33,33)])
add('F34', 'P03', DIRECT,
    'Seleccionar un fragmento, demostrar o modificar un material permite construir un referente común y conservar aquello a lo que otra persona responde, originando una organización más precisa que registrar recepción. La comprensión suficiente depende de la actividad y puede repararse sin adhesión; la constitución protege además el límite de conservar el material pertinente sin exigir documentar toda conversación.',
    [('core',54,54),('constitution',71,71),('questions',43,43)])
add('F34', 'P04', DIRECT,
    'La respuesta material —ejemplo, demostración o transformación de una versión— permite contrastar una interpretación y producir cooperación con más contenido que una reacción. P04 profundiza en la suficiencia relativa a la tarea y en la carga de pedir reparaciones sucesivas a quien tiene menos tiempo o poder; que el mecanismo permita mostrar comprensión no demuestra que una persona concreta haya comprendido o aceptado.',
    [('core',58,58),('constitution',73,75),('questions',39,39)])
add('F35', 'P03', DIRECT,
    'Montaje, conservación y autoría pueden mantener categorías, ritmos y zonas privadas diferentes mientras cooperan mediante traducciones parciales y un referente compartido. Convertir un boceto en calendario de trabajo muestra que el formato común cambia responsabilidades y distribuye poder, por lo que la mediación no se reduce a unificar vocabulario o sincronizar información y necesita una autoridad reconocible.',
    [('core',36,36),('constitution',73,73),('questions',43,45)])
add('F35', 'P04', SELECTIVE,
    'La mediación se concreta especialmente en hacer contrastables las interpretaciones y reconocer el paso de un artefacto que ayuda a comprender a otro que distribuye trabajo. P04 desarrolla las asimetrías de participación, la carga de reparar y el cambio de autoridad, mientras la diferenciación de categorías y ritmos propios de cada práctica queda menos explícita que esa transformación del papel del artefacto.',
    [('core',58,62),('constitution',71,79),('questions',39,43)])
add('F36', 'P03', DIRECT,
    'La propuesta adquiere una organización propia cuando fecha, lugar y participante forman una combinación a la que se responde, en vez de elementos aceptados por separado. Conservar combinación y versión hace posible recomponer sin fingir continuidad del consentimiento, y ofrece un material arquitectónico para negociar sin convertir la ausencia de respuesta en aceptación.',
    [('core',54,54),('constitution',61,61),('constitution',75,75),('questions',45,45)])
add('F36', 'P04', DIRECT,
    'Mantener a una persona como aceptante después de cambiar el lugar falsea el alcance de su respuesta, y el ejemplo permite juzgar una consecuencia experiencial precisa de recombinar propuestas. Vincular la respuesta tardía a su versión conserva lo que la persona llegó a asumir y permite otra propuesta sin imponer acuerdo a quienes están ausentes; la incorporación genera un material negociable además de un límite de autorización.',
    [('core',60,60),('constitution',77,77),('questions',43,43)])
add('F37', 'P03', SELECTIVE,
    'Cuando una consecuencia depende de una condición futura, P03 organiza quién observa la condición, cómo puede discutirse y quién soporta su coste, sin dejar que un cálculo cree un nuevo mandato humano. La contingencia tiene así lugar y responsables en la arquitectura, aunque la posibilidad originaria de cooperar con previsiones distintas y el detalle sobre manipulación de la señal quedan menos desarrollados que observación, discusión y autoridad.',
    [('core',54,56),('constitution',75,75),('questions',45,45)])
add('F37', 'P04', SELECTIVE,
    'La condición futura se vuelve parte comprensible del compromiso al distinguir qué se observará, quién podrá discutirlo y qué consecuencia quedó autorizada. El destino preserva la experiencia de un acuerdo condicionado sin ampliar por conveniencia su alcance, pero no desarrolla con igual detalle cómo construir ese acuerdo entre previsiones discrepantes ni las asimetrías de manipular la señal.',
    [('core',60,60),('constitution',77,77),('questions',43,43)])
add('F38', 'P03', DIRECT,
    'La arquitectura puede dar continuidad diferenciada a una extensión local, su ensayo, su adopción y su mantenimiento, reconociendo quién sostiene cada posibilidad. La bifurcación que pierde materiales o relaciones esenciales y la legitimidad de participar ocasionalmente impiden reducir la evolución comunitaria a disponer de un editor o exigir que toda persona adopte la extensión.',
    [('core',52,54),('constitution',57,57),('constitution',77,77),('questions',45,45)])
add('F38', 'P04', DIRECT,
    'P04 distingue crear una mejora, ensayarla, compartirla y mantenerla para que contribuir no convierta automáticamente a alguien en programador, representante o responsable permanente. La experiencia de salida se juzga por la posibilidad de conservar trabajo y relaciones esenciales, no sólo por la existencia formal de una bifurcación; la evolución de la práctica puede abrir participación sin imponerla.',
    [('core',62,62),('constitution',79,79),('questions',45,45)])
add('J01', 'P03', DIRECT,
    'El radio del juicio se concreta al permitir que una relación temporal baste para una pregunta local y exigir, para una concepción global, acceso al mecanismo central y coherencia entre consecuencias, actores y momentos. El núcleo vincula ese alcance con contexto pertinente e incertidumbres que puedan cambiar la elección, por lo que suficiencia no equivale ni a completar un mapa de todo ni a dejar sin sostén la promesa global.',
    [('core',14,14),('core',66,68),('constitution',107,107),('questions',59,59)])
add('J01', 'P04', DIRECT,
    'La dirección se juzga por situaciones, decisiones y relaciones capaces de sostener lo que promete vivir, con posibilidad de concluir una intervención parcial dentro de su alcance. Contexto e incertidumbre relevante no obligan a recorrer todas las dimensiones o un journey completo, pero tampoco permiten presentar una escena plausible como suficiencia de una propuesta global.',
    [('core',14,14),('core',88,90),('constitution',123,127),('questions',9,9),('questions',67,69)])
add('J02', 'P03', DIRECT,
    'Comparar direcciones requiere conservar la pregunta que las hace comparables y explicar otra promesa cuando cambian a la vez función, participación y organización. La transferencia de una relación valiosa conserva sus dependencias o acepta perderla, lo que preserva invariantes significativos sin imponer una cuota de alternativas ni una síntesis de todos los rasgos preferidos.',
    [('core',64,64),('constitution',105,105),('questions',59,59)])
add('J02', 'P04', DIRECT,
    'Las alternativas se vuelven sustanciales cuando cambian quién interpreta, cuándo se compromete, qué esfuerzo conserva, cómo comparte o dónde termina la actividad, y el núcleo exige explicar si también cambian mecanismo, participantes o promesa. Conservar una relación fértil depende de que sobrevivan condiciones como la privacidad; admitir la pérdida evita confundir variedad o mezcla de virtudes con una mejora coherente.',
    [('core',86,86),('constitution',121,121),('questions',67,67)])
add('J03', 'P04', DIRECT,
    'La comparación situada se concreta en conservar qué se comparó y qué evidencia existe, distinguiendo elaboración interna, muestra material, ejecución y experiencia observada. La constitución reconoce que los pilotos textuales no demostraron superioridad causal y que esfuerzo no verificado no acredita condiciones equitativas; la incorporación sostiene razones comparativas sin imponer una escala universal ni presentar la revisión propia como independiente.',
    [('core',86,90),('constitution',125,129),('questions',67,69)])
add('J04', 'P03', DIRECT,
    'Organización concebida, capacidad hipotética, decisión adoptada y experiencia observada quedan diferenciadas en el núcleo, y la constitución especifica por qué un mapa completo no demuestra mecanismo ni una escena demuestra recepción. También separa acceder a recursos de ejercer su juicio, conservando la posibilidad de concebir con fundamento sin convertir cobertura documental, modelos mentales supuestos o un piloto textual en eficacia observada.',
    [('core',68,68),('constitution',103,109),('questions',59,59)])
add('J04', 'P04', DIRECT,
    'La distinción entre vivencia imaginada, concepción desarrollada, dirección adoptada y experiencia observada limita afirmaciones sobre lo que las personas sentirán o conseguirán. Su desarrollo próximo separa muestra, ejecución y observación, y niega que un piloto textual, un juicio propio o el uso de recursos demuestren beneficio causal; el límite permite proponer una experiencia sin darla por alcanzada.',
    [('core',22,24),('core',90,90),('constitution',125,129),('questions',69,69)])
add('J05', 'P03', SELECTIVE,
    'La proliferación de secciones o una entidad central que borra diferencias sirven como indicios para investigar la causa organizativa de una pérdida, sin obligar a reemplazar una estructura sencilla que ya cumple su alcance. Conservar relaciones valiosas junto con sus dependencias aporta un criterio para corregir sin destruirlas, aunque el destino no despliega por separado todo el método de crítica, revisión de criterios y conservación de virtudes de la unidad fuente.',
    [('core',64,66),('constitution',101,107),('questions',59,59)])
add('J05', 'P04', SELECTIVE,
    'Contradicciones como prometer pausa y penalizar inactividad permiten localizar qué mecanismo destruye una cualidad, en lugar de limitar la crítica a una preferencia de tono. La conservación de relaciones valiosas con sus condiciones, incluida la posibilidad de aceptar una pérdida, ofrece un criterio de corrección proporcionado; aquí se desarrolla especialmente la coherencia experiencial y no un procedimiento completo o permanente de crítica.',
    [('core',86,86),('constitution',119,121),('questions',67,69)])

actual = [(x['id'], x['specialization']) for x in records]
assert len(actual) == len(set(actual)) == len(expected)
assert set(actual) == expected, {'missing': sorted(expected-set(actual)), 'extra': sorted(set(actual)-expected)}
assert {x['foundation']['source_reader'] for x in records} == {'audit_p01_p02'}
counts = dict(Counter(x['specialization'] for x in records))
assert counts == {'P03': 19, 'P04': 22}
data = {
    'schema': 'valiris-audit-destination-supplement/v1',
    'candidate_commit': COMMIT,
    'author': 'audit_p03_p04',
    'scope': 'Juicios individuales de todos los destinos P03/P04 que tenían status=peer_group_corroboration en la instantánea de normalización identificada por hash.',
    'number_of_source_units': len({x['id'] for x in records}),
    'number_of_destinations': len(records),
    'counts_by_specialization': counts,
    'new_original_source_reads': 0,
    'levels_are': 'Descripciones de ubicación y profundidad textual; no puntuaciones de calidad ni prueba de desempeño.',
    'limitations': [
        'La fuente original de estas treinta unidades fue leída por audit_p01_p02; este suplemento no reasigna aquella lectura a audit_p03_p04.',
        'La lectura completa previa de los destinos pertenece a audit_p03_p04 y se acredita en su coverage.json; las comprobaciones parciales realizadas para precisar localizadores se registran aparte.',
        'Las selecciones o condensaciones descritas no constituyen por sí mismas una pérdida bloqueante ni acreditan suficiencia de toda la auditoría.',
        'No se ejecutaron nuevos ejercicios, pruebas de producto ni observaciones de personas o materiales sensibles.',
    ],
    'items': records,
    'validation': {
        'expected_pair_count': 41,
        'actual_pair_count': len(actual),
        'unique_pair_count': len(set(actual)),
        'pair_set_matches_requested_snapshot': set(actual) == expected,
        'source_review_fields_match_normalized_fields': True,
        'all_destination_locator_ranges_exist': True,
        'all_destination_files_match_hash_of_prior_complete_read': True,
        'normalized_snapshot_sha256': hashlib.sha256(normal_bytes).hexdigest(),
    },
}
destination_file = OUT / 'destination-supplement.json'
destination_file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
parsed = json.loads(destination_file.read_text())
assert len(parsed['items']) == 41

reading_log = {
    'actor': 'audit_p03_p04',
    'task': 'Cierre individual de los 41 destinos antes corroborados por grupos',
    'candidate_commit': COMMIT,
    'prior_complete_destination_coverage': 'analysts/p03-p04/coverage.json',
    'new_original_source_reads': [],
    'source_assessment_reads': [{
        'path': 'evidence/knowledge-normalized.json',
        'sha256': hashlib.sha256(normal_bytes).hexdigest(),
        'status': 'parcial por campos y selectores',
        'ids': sorted({x['id'] for x in records}),
        'fields': ['id','title','judgment','nuances_limits','source'],
        'additional_full_destination_record_read': '/items[id=CE-F07]/destinations[specialization=P03]',
        'meaning': 'Lectura de evaluaciones individuales del analista de fuente; no lectura nueva de las unidades originales ni adopción del mapeo declarado.',
    }],
    'destination_passages_reread': [
        {'path': BASES['P03']+'SKILL.md', 'ranges': [[32,32],[52,52],[54,54],[56,56],[62,68]], 'status': 'relectura parcial de un archivo ya leído completo'},
        {'path': BASES['P03']+'references/constitution.md', 'ranges': [[23,23],[25,25],[55,55],[57,57],[59,59],[61,61],[71,71],[73,73],[75,75],[77,77],[79,79],[101,109]], 'status': 'relectura parcial de un archivo ya leído completo'},
        {'path': BASES['P04']+'SKILL.md', 'ranges': [[84,90]], 'status': 'relectura parcial de un archivo ya leído completo'},
        {'path': BASES['P04']+'references/constitution.md', 'ranges': [[55,55],[57,57],[59,59],[61,61],[73,73],[77,77],[79,79],[119,129]], 'status': 'relectura parcial de un archivo ya leído completo'},
    ],
    'metadata_and_identity_only': [
        {'path': 'analysts/p01-p02/knowledge-assessment.json', 'scope': 'estructura, inicio del primer registro y comparación mecánica de assessment/nuances_and_limits; no lectura completa nueva'},
        {'path': 'analysts/p03-p04/coverage.json', 'scope': 'estructura, primer registro y comprobación mecánica de estados, rangos y hashes; no nueva lectura semántica de los archivos que enumera'},
    ],
}
for passage in reading_log['destination_passages_reread']:
    passage['commit'] = COMMIT
(OUT / 'destination-supplement-readings.json').write_text(json.dumps(reading_log, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({
    'output': str(destination_file),
    'pairs': len(actual),
    'unique_source_units': data['number_of_source_units'],
    'specializations': counts,
    'new_original_source_reads': 0,
    'validation': 'JSON parseado; pares únicos y conjunto exacto; localizadores acotados; archivos idénticos a la lectura completa previa',
}, ensure_ascii=False))

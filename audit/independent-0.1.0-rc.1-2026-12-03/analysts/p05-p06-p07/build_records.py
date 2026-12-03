import hashlib
import json
import pathlib
import subprocess

ROOT = pathlib.Path('/workspace/scratch/55235b97f453/valiris-source')
OUT = pathlib.Path('/workspace/scratch/55235b97f453/audit-valiris-rc1/analysts/p05-p06-p07')
REV = '051a01726708b41572b0d70864e7a079ac48a73c'
BASE = '71834e4b155cb9f1bed11a95738e2a6b25c3ee2c'
P = {
    'P05': 'collection/skills/valiris-conceptos-interaccion',
    'P06': 'collection/skills/valiris-conceptos-interfaz',
    'P07': 'collection/skills/valiris-direccion-artistica',
    'P01': 'collection/skills/valiris-concepto-creativo',
    'P02': 'collection/skills/valiris-soluciones-funcionales',
    'P03': 'collection/skills/valiris-arquitectura-experiencia',
    'P04': 'collection/skills/valiris-experiencia-usuario',
}
CAN = 'research/piece-08/consolidated/creative/'
OBS = CAN + 'observacion-transformacion.md'
COMP = CAN + 'lenguaje-composicion.md'
REF = CAN + 'juicio-referencias.md'
SIGN = CAN + 'expresion-significado.md'
ATLAS = CAN + 'atlas-materiales.md'
EN = 'research/piece-08/35-intellectual-enrichments.md'


def write(name, data):
    (OUT / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def loc(path, first, last=None, commit=REV):
    return {'path': path, 'lines': [first, last if last is not None else first], 'commit': commit}


def sk(s, part, first, last=None):
    suffix = {'N': '/SKILL.md', 'C': '/references/constitution.md', 'Q': '/references/questions.md'}[part]
    return loc(P[s] + suffix, first, last)


meta = {
    'analyst': '/root/audit_p05_p06_p07',
    'candidate': 'VALIRIS CE 0.1.0-rc.1',
    'source_root': str(ROOT),
    'candidate_commit': REV,
    'historical_commit': BASE,
    'date': '2026-12-03',
    'scope': 'P05, P06, P07; catorce elementos patrimoniales asignados; no dictamen global',
    'no_new_material_observation': True,
    'no_execution_exercises_by_this_analyst': True,
}

findings = [
    {
        'id': 'IP567-R01', 'tipo': 'riesgo', 'severidad': 'baja', 'bloqueo': False,
        'titulo': 'Descubribilidad y aprendizaje de acciones tienen menor proximidad explícita en P05',
        'localizadores': [
            loc('research/29-creative-engine-master-transfer.md', 314, commit=BASE),
            loc('research/piece-05/06-p05-operational-closure.md', 10, 14, BASE),
            sk('P05', 'N', 17, 21), sk('P05', 'N', 63), sk('P05', 'C', 17, 23),
            sk('P05', 'N', 1, 74), sk('P05', 'C', 1, 76), sk('P05', 'Q', 1, 41),
        ],
        'evidencia': 'El contrato original pide considerar acciones descubribles y ajustar aprendizaje. La lectura completa de las tres piezas P05 muestra desarrollo próximo de efectos, referente, control, reversibilidad y modalidades, pero no una elaboración de comparable proximidad sobre cómo una persona reconoce una acción nueva o aprende su gramática. La palabra descubrir suele describir invención del agente o de la actividad. No se diagnostica ausencia completa de inteligencia sobre comprensión.',
        'mitigantes': [
            'P05-N17 advierte que apariencia física no garantiza comprensión.',
            'P05-N19 pide hacer comprensible qué puede pasar y qué permite continuar.',
            'P05-N63 puede incorporar juicio de esfuerzo o exclusión desde P04.',
            'El contrato y el canon permanecen disponibles; no hay pérdida binaria de la fuente.',
            'No se ha observado una ejecución que produzca una acción inaprendible.',
        ],
        'consecuencia': 'Un encargo que nace de un gesto novedoso podría activar las consecuencias del mecanismo con más facilidad que su descubrimiento y aprendizaje por la persona. Es una vulnerabilidad de saliencia, no un fallo probado.',
        'orientacion': 'Contrastar con un caso de gesto fértil pero poco descubrible. Si se confirma el hueco, acercar una pregunta o un ejemplo situado sobre reconocimiento y aprendizaje; no imponer tutoriales, onboarding, convenciones ni una secuencia universal.',
        'grado_de_confianza': 'alto sobre diferencia textual; no establecido sobre consecuencia conductual',
        'estado': 'pendiente de contraste independiente de ejecución',
    },
    {
        'id': 'IP567-H01', 'tipo': 'hipótesis', 'severidad': 'baja', 'bloqueo': False,
        'titulo': 'Un repertorio próximo concentrado puede anclar las respuestas en huella, persistencia y retorno',
        'localizadores': [
            sk('P07', 'C', 8, 16), sk('P07', 'C', 23, 29), sk('P07', 'C', 36, 44),
            sk('P07', 'C', 51, 59), sk('P07', 'C', 100, 106), sk('P07', 'C', 115),
            loc(OBS, 59, 67), loc('research/piece-08/complementary/C003-artistic-perception-and-composition.md', 65, 69),
            sk('P07', 'N', 38, 40), sk('P07', 'N', 47, 51), sk('P05', 'N', 21),
        ],
        'evidencia': 'La constitución P07 desarrolla reiteradamente una misma hipótesis de huellas, próxima al ejemplo A02/C003. Eso ofrece continuidad interdisciplinaria real, pero no acredita transferencia generativa distante. En el conjunto P05–P07 abundan edición, archivo, comparación, dependencias, pausa y retorno. No hay ejercicio de este analista que demuestre anclaje efectivo.',
        'mitigantes': [
            'P07 permite explícitamente composición exuberante y no prescribe sobriedad o espectáculo.',
            'P07 conserva fusión, quietud, forma fija, duración libre y contemplación.',
            'P05 preserva el instrumento que suena inmediatamente al contacto como contracaso de selección y confirmación.',
            'Una familia de ejemplos sostenida tiene valor pedagógico y no tiene que representar todo el arte.',
        ],
        'consecuencia': 'Podría favorecer ciertas relaciones aun cuando un encargo lúdico, inmediato, estridente o sin memoria exigiera otras. La posible consecuencia no debe presentarse como defecto observado ni como gusto incorrecto.',
        'orientacion': 'Examinar casos nuevos con valor inmediato, poco solemne y sin obligación de archivo, utilidad o regreso. Juzgar la manifestación y su pertinencia. Sólo ampliar o variar los ejemplos si la evidencia lo aconseja; no exigir cobertura enciclopédica.',
        'grado_de_confianza': 'alto sobre concentración de ejemplos; bajo sobre anclaje conductual todavía no observado',
        'estado': 'hipótesis falsable; contracasos comunicados al coordinador',
    },
]
write('findings.json', {'metadata': meta, 'findings': findings, 'blocking_findings': 0, 'proven_defects': 0})

sources = {
    'CE-A01': (OBS, 11, 39, 'Práctica situada, transferencia de propiedad dinámica y transformación de una relación observada abren orígenes diferentes.', 'No convertir sector en estética ni analogía en identidad de efectos.'),
    'CE-A02': (OBS, 43, 73, 'La materia puede cambiar la intención; estudio controlado y transformación conjunta tienen fines diferentes.', 'No atribuir una causa aislada cuando cambian varias propiedades; hipótesis escrita no es muestra observada.'),
    'CE-A03': (REF, 11, 41, 'Distinguir referencia que inspira, evidencia material, modelo técnico y autoridad de una dirección.', 'Sin original o versión previa no inferir fidelidad, evolución ni originalidad; calidad y licencia son distintas.'),
    'CE-A04': (COMP, 11, 41, 'Gramática de relaciones; parentesco entre manifestaciones, continuidad entre situaciones y reconocimiento humano son distintos.', 'Hibridación y excepciones posibles; genealogía técnica o símbolo repetido no acreditan reconocimiento.'),
    'CE-A05': (COMP, 45, 81, 'Autoridad expresiva, intensidad y organización de atención son variables distintas de composición.', 'No universalizar sobriedad, protagonismo único, contraste o regla de armonía; los recursos artesanales no son leyes.'),
    'CE-A06': (COMP, 85, 117, 'Desarrollo, recontextualización y contrapunto producen relaciones temporales diferentes.', 'No imponer arco, clímax o variación; simultaneidad no basta para contrapunto; analogía musical no acredita efecto visual.'),
    'CE-A07': (COMP, 121, 147, 'Distinguir generación de candidatos de un campo abierto que forma parte de la obra; autoría sobre dependencias y libertades.', 'Reglas coherentes no garantizan calidad de encuentros; obra fija, contemplación y duración breve legítimas.'),
    'CE-A08': (SIGN, 11, 53, 'Apertura expresiva y precisión operativa pueden coexistir; tiempo, voz y medio conservan significados propios.', 'No falsear estado, duración, emoción o actividad; traducción de canal no garantiza equivalencia sensible.'),
    'CE-A09': (REF, 45, 87, 'Distinguir defecto, intención no sostenida y elección entre alternativas logradas; razones situadas y pérdidas.', 'No puntuación universal; versiones posteriores no son mejores por ser posteriores; comparabilidad condicionada.'),
    'CE-A10': (REF, 91, 127, 'Investigar genericidad como intercambiabilidad en relación con objeto; crítica también de fórmulas de singularidad.', 'Frecuencia y rareza no prueban calidad u originalidad; detectores y prohibiciones de estilos no deciden.'),
    'EN04': (EN, 84, 104, 'Componer encuentros exige un juicio de elegibilidad y otro de cualidad sensible.', 'Regla cumplida no belleza; apertura temporal no superioridad; libertad temporal no debe reservar valor al final obligatorio.'),
    'EN05': (EN, 106, 128, 'Obra singular, nueva operación e instrumento o práctica adoptados son transformaciones diferentes.', 'No imponer generalización, adopción, derechos sobre materiales o mantenimiento; conservar singularidad y excepciones.'),
    'EN07': (EN, 154, 176, 'Una relación de una alternativa descartada puede enriquecer otra si se comprenden sus dependencias.', 'No sumar mejores rasgos de conjuntos incompatibles; puede haber virtudes inseparables y pérdida aceptada.'),
    'ATLAS': (ATLAS, 1, 180, 'Acceso a materiales y observaciones históricas con propiedades, decisiones, procedencia y límites de observación.', 'Leer síntesis no es nueva inspección; S011 sin original/V1; S015 cambia dimensiones/contenido; S023 uso personal no comercial; C003 sin escucha; C007 parcial.'),
}

own = {}


def own_dest(unit, s, level, explanation, loci):
    own[(unit, s)] = {
        'evaluador': '/root/audit_p05_p06_p07', 'base_de_evaluacion': 'lectura íntegra propia de núcleo, constitución y preguntas',
        'grado_de_incorporacion': level, 'evaluacion': explanation, 'localizadores': loci,
        'eficacia_en_ejecucion': 'no observada por este analista',
    }


for u in ['CE-A01', 'CE-A02']:
    own_dest(u, 'P07', 'sustantiva próxima', 'El núcleo distingue fuentes de invención y hace que la materia transforme intención; la constitución desarrolla el caso de huellas. Es elaboración de un ejemplo heredado, no observación material nueva ni demostración de originalidad distante.', [sk('P07','N',27,31),sk('P07','C',8,18),sk('P07','Q',5,9)])
own_dest('CE-A03','P07','sustantiva próxima','Los papeles y autoridad de una referencia se distinguen en núcleo, no sólo en enlaces; constitución y preguntas recuperan casos y condiciones de comparación.',[sk('P07','N',65,67),sk('P07','C',79,95),sk('P07','Q',48,53)])
for u in ['CE-A04','CE-A05']:
    own_dest(u,'P07','sustantiva próxima','Gramática, tres problemas de identidad, intensidad, autoridad expresiva y organización de atención permiten concebir relaciones. Exuberancia, convención e hibridación siguen abiertas; no se convierten en reglas universales.',[sk('P07','N',36,40),sk('P07','C',23,31),sk('P07','Q',12,18)])
own_dest('CE-A06','P07','sustantiva próxima','Desarrollo, recontextualización y contrapunto tienen mecanismos distintos, un ejemplo armónico y contracasos de fusión/quietud. La analogía conserva límites de medio y no atribuye escucha.',[sk('P07','N',45,47),sk('P07','C',36,46),sk('P07','Q',21,27)])
own_dest('CE-A06','P05','acceso con afinidad selectiva','El núcleo abre ritmo/pausa y otras temporalidades desde P07, y la constitución trata trayectorias y medios. No desarrolla por sí mismo la tríada desarrollo/recontextualización/contrapunto. El canon sigue accesible; no contar como incorporación equivalente a P07.',[sk('P05','N',63,65),sk('P05','C',63,67),sk('P05','Q',36)])
for u in ['CE-A07','EN04']:
    own_dest(u,'P07','sustantiva próxima','Distingue candidatos seleccionados y obra variable, autoría de libertades, regla válida y encuentro valioso. Conserva obra fija, contemplación y duración libre. Dos juicios diferentes están explícitos.',[sk('P07','N',49,51),sk('P07','N',76),sk('P07','C',51,61),sk('P07','Q',30,38)])
own_dest('CE-A08','P05','incorporación selectiva próxima','Desarrolla continuidad de acción, pensamiento y expresión y preserva verdad de compromisos; transcripción/timbre y lista/tendencia son contracasos concretos. No reproduce toda la amplitud artística de voz/ambigüedad.',[sk('P05','N',42,44),sk('P05','N',56,58),sk('P05','C',63,67),sk('P05','Q',36)])
own_dest('CE-A08','P06','sustantiva próxima según responsabilidad','La forma puede tener valor artístico propio; cuando declara estado, acción o relación no puede insinuar capacidad inexistente. La apertura de imagen no se reduce a representación de datos.',[sk('P06','N',38,49),sk('P06','C',34,42),sk('P06','Q',20,25)])
own_dest('CE-A08','P07','sustantiva próxima','Apertura expresiva precisa y verdad de guardar/enviar/borrar se sostienen juntas. Trata voz, tiempo real, estado de reposo y traducción de canal sin equivalencia sensible o cultural universal.',[sk('P07','N',56,60),sk('P07','C',66,74),sk('P07','Q',41,45)])
own_dest('CE-A09','P07','sustantiva próxima','Tres clases de juicio y comparabilidad material están en núcleo/constitución; reconoce intuición y preferencia legítima sin acreditarlas como recepción.',[sk('P07','N',69,71),sk('P07','N',87,89),sk('P07','C',100,110),sk('P07','Q',56,60)])
own_dest('CE-A10','P07','sustantiva próxima','La crítica depende de relación forma/objeto y detecta segunda genericidad; conserva aportes S013/S014 aunque no den K numeradas. No prescribe un repertorio de estilos prohibidos.',[sk('P07','N',71),sk('P07','C',106,110),sk('P07','Q',56,60)])
own_dest('EN05','P05','incorporación selectiva próxima','Construcción→operación exige entradas/dependencias; singularidad puede merecer conservarse. La parte de práctica comunitaria está menos desarrollada que la creación del instrumento y depende de otros accesos.',[sk('P05','N',37),sk('P05','C',43,47),sk('P05','C',76),sk('P05','Q',24,26)])
own_dest('EN05','P06','sustantiva próxima según responsabilidad','La construcción editable permite nueva operación sin confundir plantilla; herramienta local no impone adopción, derechos ni mantenimiento. El medio puede hacer visibles esas decisiones.',[sk('P06','N',65,67),sk('P06','C',62,72),sk('P06','C',77,85),sk('P06','Q',34,39)])
own_dest('EN05','P07','sustantiva próxima','Una obra puede ampliar instrumento, conservando singularidad, excepciones y posibles pérdidas. La comunidad no es etapa obligatoria ni apropiación de derechos.',[sk('P07','N',78,80),sk('P07','C',51,61),sk('P07','Q',30,38)])
own_dest('EN07','P05','incorporación breve con dependencia de profundización','Aprender de otra alternativa sin sumar controles y conservar la decisión vigente está cerca. El examen específico de separabilidad/dependencias de la virtud reside sobre todo en la fuente; no equiparar con P06/P07.',[sk('P05','N',70,74),sk('P05','C',72,76),sk('P05','Q',39,41)])
own_dest('EN07','P06','sustantiva próxima','Transferir virtud exige comprender dependencias, no mezclar para evitar elegir; la constitución desarrolla pérdida aceptada y condiciones de conjunto.',[sk('P06','N',74,76),sk('P06','C',90,98),sk('P06','Q',54,60)])
own_dest('EN07','P07','sustantiva próxima','Distingue relación transferible y rasgo superficial; no mezcla obligatoria y acepta pérdida de virtud inseparable. La crítica puede incluso cambiar intención.',[sk('P07','N',69),sk('P07','C',100,110),sk('P07','Q',56,60)])
own_dest('ATLAS','P05','acceso material distante','No hay análisis próximo de Matisse/Kentridge/LeWitt en núcleo o constitución. Se abre profundización y se preserva el límite entre lectura histórica y muestra observada. Disponibilidad útil, no incorporación completa del atlas.',[sk('P05','N',63,65),sk('P05','C',63,67),sk('P05','Q',36)])
own_dest('ATLAS','P07','síntesis relacional próxima más acceso profundo','El núcleo nombra tres relaciones artísticas y la constitución despliega casos S011/S015/S023/C003/C007 con límites. Es aprendizaje de observaciones anteriores; no nueva inspección, reproducción o escucha.',[sk('P07','N',65,67),sk('P07','C',79,95),sk('P07','Q',48,53)])

peer = {}


def peer_dest(unit, s, level, explanation, loci):
    analyst = '/root/audit_p01_p02' if s in ['P01','P02'] else '/root/audit_p03_p04'
    peer[(unit,s)] = {'evaluador': analyst, 'base_de_evaluacion': 'corroboración comunicada por analista que leyó íntegro el paquete; no lectura propia de este analista', 'grado_de_incorporacion': level, 'evaluacion': explanation, 'localizadores': loci, 'eficacia_en_ejecucion': 'no atribuida; sin inspección material nueva en esta corroboración'}


peer_dest('CE-A01','P01','sustantiva próxima','Relación observada como germen; tres aperturas desarrolladas.',[sk('P01','N',48),sk('P01','C',77),sk('P01','Q',64)])
peer_dest('CE-A02','P01','sustantiva próxima','Materia cambia intención; constitución elabora Matisse/Kentridge con límites de observación.',[sk('P01','N',50),sk('P01','C',79)])
peer_dest('CE-A02','P02','indicio en núcleo; desarrollo cercano','Excepción expresiva en núcleo; constitución desarrolla transformación material y singularidad.',[sk('P02','N',74),sk('P02','C',127)])
peer_dest('CE-A03','P01','sustantiva próxima','Distingue inspiración, precedente, evidencia y autoridad; juicio situado.',[sk('P01','N',48),sk('P01','N',59,65),sk('P01','C',90)])
peer_dest('CE-A04','P04','sustantiva selectiva','Carácter e intensidad variable según situación, conservando identidad.',[sk('P04','N',70),sk('P04','C',93)])
peer_dest('CE-A06','P01','sustantiva próxima','Diferencia tres mecanismos temporales; sin ejemplo material nuevo.',[sk('P01','N',52),sk('P01','C',81)])
peer_dest('CE-A06','P03','sustantiva próxima','Desarrollo/recontextualización/contrapunto como organización, no arco obligatorio.',[sk('P03','N',46),sk('P03','C',85,95)])
peer_dest('CE-A06','P04','sustantiva selectiva','Desarrollo temporal experiencial con límites de transferencia.',[sk('P04','N',70),sk('P04','C',93,99)])
peer_dest('CE-A07','P01','sustantiva próxima','Campo de realizaciones, invariantes/variación y juicio.',[sk('P01','N',52),sk('P01','C',83),sk('P01','Q',64,68)])
peer_dest('CE-A07','P02','sustantiva próxima','Regla no garantiza interés; constitución separa dos juicios.',[sk('P02','N',74),sk('P02','C',125)])
peer_dest('CE-A07','P03','sustantiva próxima','Campo de encuentros distinto de calidad; orden fijo y duración libre conservados.',[sk('P03','N',46),sk('P03','C',89,93)])
peer_dest('CE-A07','P04','sustantiva selectiva','Apertura de encuentros no impone permanencia o variación; límites experienciales.',[sk('P04','N',70),sk('P04','C',93,99)])
peer_dest('CE-A08','P01','sustantiva próxima','Ambigüedad expresiva frente a efectos operativos.',[sk('P01','N',54),sk('P01','C',85)])
peer_dest('CE-A08','P02','sustantiva próxima','Apertura y traducción preservan efectos; canal distinto no equivale a cualidad sensible.',[sk('P02','N',74),sk('P02','C',133)])
peer_dest('CE-A08','P04','sustantiva próxima','Apertura artística y hechos; cambio de medio/afecto sin equivalencia automática.',[sk('P04','N',42),sk('P04','C',47,49),sk('P04','C',107,113)])
peer_dest('CE-A09','P01','sustantiva próxima','Preferencia situada y clases de juicio preservadas.',[sk('P01','N',59,65),sk('P01','C',92)])
peer_dest('CE-A10','P01','sustantiva próxima','Segunda genericidad y pertinencia, sin premio automático de novedad.',[sk('P01','N',63),sk('P01','C',96)])
peer_dest('EN04','P01','sustantiva próxima','Dos juicios: posibilidad de encuentro y carácter sensible.',[sk('P01','N',52),sk('P01','C',63)])
peer_dest('EN04','P02','sustantiva próxima','Diferencia elegibilidad y calidad sensible.',[sk('P02','N',74),sk('P02','C',125)])
peer_dest('EN04','P03','sustantiva próxima','Reglas de encuentro no garantizan composición; forma fija legítima.',[sk('P03','N',46),sk('P03','C',89,95)])
peer_dest('EN04','P04','sustantiva próxima','Posibilidad funcional y cualidad experiencial/sensible reciben juicios distintos.',[sk('P04','N',70),sk('P04','C',93,99)])
peer_dest('EN05','P01','sustantiva próxima','Separa obra, operación y práctica adoptada.',[sk('P01','N',41),sk('P01','C',68,70)])
peer_dest('EN05','P02','sustantiva próxima','Obra/operación/práctica; singularidad no obliga a generalizar.',[sk('P02','N',47),sk('P02','N',65),sk('P02','C',127)])
peer_dest('EN05','P03','sustantiva próxima','Obra/instrumento, singularidad y generalización no universal.',[sk('P03','N',52),sk('P03','C',55,65)])
peer_dest('EN05','P04','sustantiva selectiva','Participación ocasional, ensayo, adopción y mantenimiento no son equivalentes.',[sk('P04','N',62),sk('P04','C',79,81)])
peer_dest('EN07','P01','sustantiva próxima','Transferir virtud relacional sin mezclar direcciones.',[sk('P01','N',65),sk('P01','C',94)])
peer_dest('EN07','P02','breve en núcleo; desarrollo cercano','Núcleo genérico de crítica/conservación; constitución sí desarrolla transferencia relacional.',[sk('P02','N',74),sk('P02','C',131)])
peer_dest('EN07','P03','sustantiva próxima','Transferir relación sólo con dependencias y pérdida aceptada.',[sk('P03','N',64),sk('P03','C',105)])
peer_dest('EN07','P04','sustantiva próxima','Transferir relación experiencial con condiciones; aceptar pérdida.',[sk('P04','N',86),sk('P04','C',121)])
peer_dest('ATLAS','P01','acceso en núcleo; síntesis cercana','Núcleo disciplina observación; constitución desarrolla Matisse/LeWitt y límites, sin incorporar atlas completo.',[sk('P01','N',50),sk('P01','C',79,83),sk('P01','Q',66)])
peer_dest('ATLAS','P02','acceso en núcleo; síntesis cercana breve','No casos concretos en núcleo; constitución Matisse/LeWitt y límites, preguntas como acceso.',[sk('P02','N',74),sk('P02','C',135),sk('P02','Q',87)])
peer_dest('ATLAS','P03','síntesis cercana y acceso profundo','Kentridge operación, Matisse conjunto cambiado, LeWitt obras distintas/reglas no calidad; límites materiales explícitos.',[sk('P03','C',89,95),sk('P03','Q',53)])
peer_dest('ATLAS','P04','síntesis cercana y acceso profundo','Relaciones temporales de C007 y afecto distinto de S023; no observación nueva.',[sk('P04','C',97,99),sk('P04','C',111,113),sk('P04','Q',53),sk('P04','Q',61)])

correspondence = json.loads((ROOT/'collection/evidence/operative-correspondence.json').read_text())['knowledge']
records = []
for unit, (path, start, end, relation, limits) in sources.items():
    current = (ROOT/path).read_bytes()
    original = subprocess.check_output(['git','show',BASE+':'+path],cwd=ROOT)
    destinations = []
    for declared in correspondence[unit]:
        s = declared['specialization']
        assessment = own.get((unit,s)) or peer.get((unit,s))
        if assessment is None:
            raise RuntimeError(f'Missing independent destination assessment: {unit}/{s}')
        destinations.append({'specialization':s, 'declaracion_constructor': {k:declared[k] for k in ['skill_section','constitution_section','question_section','layers'] if k in declared}, **assessment})
    records.append({
        'id': unit,
        'fuente': loc(path,start,end),
        'conservacion_canonica': {'identidad_binaria_con_base':current==original,'original_commit':BASE,'sha256_actual':hashlib.sha256(current).hexdigest(),'sha256_original':hashlib.sha256(original).hexdigest()},
        'relacion_intelectual_evaluada':relation,
        'matices_y_limites_clave':limits,
        'dictamen_de_conservacion':'La fuente canónica permanece íntegra; esa conservación no acredita por sí sola incorporación al comportamiento.',
        'destinos':destinations,
        'perdida_demostrada':'Ninguna pérdida textual del canon. La condensación y distancia operativa se describen por destino; no se equiparan a pérdida automática.',
        'potencial_generador':'Reconocible en los mecanismos próximos descritos; no se deduce eficacia por contar enlaces o filas de correspondencia.',
        'contraste_material':'Lectura de fuente y registros históricos. No nueva observación visual, sonora, temporal, física o de recepción por este analista.',
    })
write('knowledge-assessment.json',{'metadata':meta,'expected_ids':list(sources),'number_of_elements':len(records),'distance_legend':{'sustantiva próxima':'Mecanismo y límite reconocibles sin salir de núcleo/constitución; no significa eficacia observada.','selectiva':'Se desarrolla una relación pertinente a la especialización; otras dimensiones quedan en el canon.','acceso':'Ruta pertinente preservada, sin desarrollo equivalente de toda la unidad.','corroboración':'Evaluación ajena identificada; no se suma a la cobertura de lectura propia.'},'records':records})

contract_destinations = {
 'R2-P05-ENTRY': ([sk('P05','N',10,19)],'Adaptación cumplida: gesto o interacción pueden originar y descubrir actividad; no se exigen P01–P04 confirmadas.'),
 'R2-P05-AUTHORITY': ([sk('P05','N',10),sk('P05','C',72,76)],'Conserva decisiones adoptadas, alcance y diferencia entre alternativa y sustitución.'),
 'R2-P05-COGENERATIVE': ([sk('P05','N',10,19),sk('P05','C',34),sk('P05','C',74)],'La forma de actuar puede descubrir valor y experiencia, no sólo materializar un concepto anterior.'),
 'R2-P05-MECHANISM_LIMITS': ([sk('P05','N',35,44),sk('P05','N',58)],'Preserva causalidad, reversibilidad condicionada, tiempo real y distinción entre capacidad concebida y observada.'),
 'R2-P05-ALTERNATIVES': ([sk('P05','N',17,21),sk('P05','N',70,74)],'Compara cuando hay disyuntiva; convención legítima; decisiones abiertas pueden variar sin permiso ritual.'),
 'R2-P05-SCOPE': ([sk('P05','N',63,65),sk('P05','C',34)],'Retira prohibición cronológica de interfaz/arte; conserva diferencias de juicio y alcance.'),
 'R2-P05-PRECISION': ([sk('P05','N',70,74),sk('P05','C',67)],'Precisión suficiente sin techo de representación mínima ni prototipo obligatorio; no certifica efectos.'),
 'R2-P05-HANDOFF': ([sk('P05','N',12),sk('P05','N',63,74),sk('P05','C',76)],'No tránsito universal a P06; continuidad y cierre parcial; confirmación no valida usabilidad.'),
 'R2-P06-ENTRY': ([sk('P06','N',18,27),sk('P06','N',81,83)],'Forma sin uso definido y representación pueden originar producto; no dependencia universal P01–P05.'),
 'R2-P06-AUTHORITY': ([sk('P06','N',20),sk('P06','N',83)],'Decisiones adoptadas conservan alcance; explorar no equivale a adoptar.'),
 'R2-P06-CORE': ([sk('P06','N',27,49),sk('P06','C',8,16)],'Medio perceptible permite razonar y actuar; topología puede generar función y sentido.'),
 'R2-P06-TRUTH': ([sk('P06','N',45,58),sk('P06','C',47,57)],'No apariencia de capacidad, estado, certeza, causalidad o autoridad sin relación pertinente.'),
 'R2-P06-ALTERNATIVES': ([sk('P06','N',74,76)],'Disyuntivas sustanciales, sin cuota ni novedad forzada; dependencia de virtudes y pérdidas.'),
 'R2-P06-PRECISION': ([sk('P06','N',72,76)],'Puede usar disposición estática, secuencia o estudio; no catálogo exhaustivo ni fidelidad fija.'),
 'R2-P06-SCOPE': ([sk('P06','N',81,83),sk('P06','C',34,42)],'Arte puede ser constitutivo; estudios no son producción final ni reactivación histórica.'),
 'R2-P06-HANDOFF': ([sk('P06','N',81,83)],'No P06→P07 obligatorio ni ronda de siete; encargo parcial puede concluir.'),
 'R2-P07-ENTRY': ([sk('P07','N',18,22)],'Materia, imagen o intuición pueden originar; no P01–P06 como precondición universal.'),
 'R2-P07-AUTHORITY': ([sk('P07','N',20),sk('P07','N',40),sk('P07','N',89)],'Preserva decisiones con autoridad y distingue alternativa de adopción; arte no altera permisos por arrastre.'),
 'R2-P07-ARTISTIC_VALUE': ([sk('P07','N',18),sk('P07','N',27,40),sk('P07','N',80)],'Arte como valor propio, exploración material, composición concreta y libertad de estilo; no subordinación utilitaria.'),
 'R2-P07-CONCRETENESS': ([sk('P07','N',36,51),sk('P07','N',85,87)],'Dirección tangible y variación pertinente; no sólo adjetivos o pantalla ideal; sin cuota de medios.'),
 'R2-P07-ALTERNATIVES': ([sk('P07','N',69,71),sk('P07','N',87)],'Razones de relación sensible y pérdida; comparación pertinente sin número universal.'),
 'R2-P07-MEANING': ([sk('P07','N',56,60),sk('P07','N',87)],'Apertura expresiva, verdad operativa, acceso a información esencial y significado cultural situado.'),
 'R2-P07-PRODUCTION': ([sk('P07','N',31),sk('P07','N',85,89)],'Estudio puede descubrir concepción; no se exige realización final ni se finge observación.'),
 'R2-P07-CONFIRMATION': ([sk('P07','N',89)],'Aceptación de visión no confirma efectos, accesibilidad ni dimensiones abiertas por arrastre.'),
}
adaptation = json.loads((ROOT/'architecture/deliberation-02/evidence/contracts-adaptation.json').read_text())
contract_rows=[]
for package in adaptation['contracts']:
    if package['id'] not in ['P05','P06','P07']: continue
    for clause in package['clause_mappings']:
        loci, assessment = contract_destinations[clause['id']]
        original_lines=sorted(set(x['line'] for x in clause['source_clauses']))
        contract_rows.append({'id':clause['id'],'specialization':package['id'],'original_locators':[loc(package['source']['path'],n,commit=BASE) for n in original_lines],'adaptation_locator':{'path':'architecture/deliberation-02/evidence/contracts-adaptation.json','json_selector':f"/contracts[id={package['id']}]/clause_mappings[id={clause['id']}]",'commit':REV},'candidate_locators':loci,'independent_assessment':assessment,'status':'correspondencia intelectual defendible en lectura; eficacia conductual no medida aquí','blocking':False})
write('contracts-assessment.json',{'metadata':meta,'number_of_clause_mappings':len(contract_rows),'warning':'Las 24 filas deliberadas no agotan cada matiz del contrato original. IP567-R01 procede de un matiz de calidad original que exige contraste aparte.','clause_assessments':contract_rows,'final_correction_check':{'id':'RCI-02','status':'corrección editorial presente en versión final; no backdating de ejercicios','locators':[sk('P05','N',15,19),sk('P06','N',27),loc('collection/evidence/internal-critical-review.md',62,77),loc('collection/evidence/internal-critical-review-resolution.md',26,36)]}})

coverage=[]


def coverage_entry(path, mode='completo', ranges=None, commit=REV, selectors=None, note=None):
    if commit==REV:
        content=(ROOT/path).read_bytes()
    elif commit=='external-mandate':
        content=pathlib.Path(path).read_bytes()
    else:
        content=subprocess.check_output(['git','show',commit+':'+path],cwd=ROOT)
    lines=len(content.decode().splitlines())
    row={'path':path,'commit':commit,'modo':mode,'line_count':lines,'sha256':hashlib.sha256(content).hexdigest(),'rangos_leidos':ranges if ranges is not None else ([[1,lines]] if mode=='completo' else [])}
    if selectors is not None:row['selectores_leidos']=selectors
    if note:row['nota']=note
    coverage.append(row)


coverage_entry('/workspace/scratch/55235b97f453/audit-valiris-rc1/sources/owner-audit-mandate.txt',commit='external-mandate')
for s in ['P05','P06','P07']:
    for suffix in ['/SKILL.md','/references/constitution.md','/references/questions.md','/agents/openai.yaml']:
        coverage_entry(P[s]+suffix,note='Texto completo leído; tramos afectados por truncación de salida se recuperaron en lecturas posteriores.')
    coverage_entry(f'collection/docs/design-{s.lower()}.md')
    coverage_entry(f'collection/evidence/coverage-{s.lower()}.json','parcial',selectors=['/contracts','top-level keys'],note='No lectura semántica de todas las unidades del constructor.')
for path in ['collection/shared/orientation.md','collection/shared/context.md','collection/shared/interdisciplinary.md','collection/evidence/internal-critical-review.md','collection/evidence/internal-critical-review-resolution.md']:
    coverage_entry(path)
coverage_entry('research/29-creative-engine-master-transfer.md','parcial',[[1,89],[309,333]],BASE)
coverage_entry('research/29-creative-engine-master-transfer.md','identidad',note='Identidad binaria contrastada con 71834e4; la lectura intelectual de los rangos se hizo en el original.')
coverage_entry('architecture/12-owner-architecture-approval.md',commit='70fe95900ea593422c5dcc67c5260bb52b0a1c91')
coverage_entry('architecture/deliberation-02/evidence/contracts-adaptation.json','parcial',selectors=['/contracts/4','/contracts/5','/contracts/6'],note='Tres objetos completos de contratos P05/P06/P07; no lectura íntegra del documento.')
coverage_entry('collection/evidence/operative-correspondence.json','parcial',selectors=['top-level keys']+[f'/knowledge/{k}' for k in sources]+['/knowledge/*/specialization,skill_section,constitution_section,question_section,layers for CE-F* and CE-J* destinations P05–P07'],note='La correspondencia se trata como declaración del constructor; conocimiento valorado por lectura de destino y canon. EN05 y demás filas con salidas truncadas se contrastaron por destinos, sin declarar lectura íntegra del JSON.')
for path in [OBS,COMP,REF,SIGN,ATLAS,'research/piece-08/34-intellectual-atlas.md',CAN+'accion-continuidad.md',CAN+'operaciones-construcciones.md',CAN+'representaciones-razonamiento.md',CAN+'incertidumbre-decisiones.md','research/piece-08/complementary/C003-artistic-perception-and-composition.md','research/piece-08/complementary/C007-artistic-judgment-through-real-works.md','research/piece-08/analyses/S025-music-composition.md']:
    coverage_entry(path)
coverage_entry(EN,'parcial',[[1,6],[84,129],[154,177],[202,206]],note='EN04/EN05/EN07 completos; otros enriquecimientos no se cuentan como leídos íntegramente.')
for path in [OBS,COMP,REF,SIGN,ATLAS,'research/piece-08/34-intellectual-atlas.md',EN]:
    coverage_entry(path,'identidad',commit=BASE,note='git show y comparación binaria con candidata; no lectura intelectual adicional de toda la copia histórica.')
for path,ranges in [('research/piece-05/06-p05-operational-closure.md',[[8,14]]),('research/piece-06/06-p06-operational-closure.md',[[8,14]]),('research/piece-07/06-p07-operational-closure.md',[[9,16]])]:
    coverage_entry(path,'parcial',ranges,BASE,note='Lectura directa de contrato original mediante git show; no sólo transcripción en adaptación.')
write('coverage.json',{'metadata':meta,'interpretation':'completo = texto entero efectivamente leído; parcial = rangos o selectores especificados; identidad = comparación binaria/metadata, no lectura intelectual. Corroboraciones de P01–P04 no están contadas como lectura propia.','records':coverage,'excluded_from_claimed_reading':['Imágenes, audio y vídeo originales enlazados en atlas: no examinados de nuevo.','Documento S024: sólo encabezados/longitud consultados; no contado como lectura de contenido.','Ejercicios nuevos: no ejecutados por este analista.','Salidas truncadas no recuperadas: no utilizadas como fundamento de lectura completa.'],'source_mutations':False,'external_mutations':False})

print(json.dumps({'findings':len(findings),'knowledge_records':len(records),'contract_rows':len(contract_rows),'coverage_records':len(coverage),'outputs':[x.name for x in sorted(OUT.iterdir())]},ensure_ascii=False))

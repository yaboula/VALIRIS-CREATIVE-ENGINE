from pathlib import Path
import json, hashlib, subprocess, re

ROOT = Path('/workspace/scratch/55235b97f453/valiris-source')
OUT = Path('/workspace/scratch/55235b97f453/audit-valiris-rc1/analysts/p01-p02')
COMMIT = '051a01726708b41572b0d70864e7a079ac48a73c'
HISTORICAL = '71834e4b155cb9f1bed11a95738e2a6b25c3ee2c'
MAPPING = json.loads((ROOT/'collection/evidence/operative-correspondence.json').read_text())
P1 = 'collection/skills/valiris-concepto-creativo/'
P2 = 'collection/skills/valiris-soluciones-funcionales/'

def dump(name, obj):
    (OUT/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

def loc(path, lines=None, anchor=None):
    answer={'path':path,'commit':COMMIT}
    if lines: answer['lines']=lines
    if anchor: answer['anchor']=anchor
    answer['url']=f'https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/{COMMIT}/{path}'
    if lines:answer['url']+=f'#L{lines[0]}-L{lines[1]}'
    return answer

def ref(s):
    path,_,anchor=s.partition('#')
    return loc(path,anchor=anchor or None)

# Each row is an independently authored assessment after reading the complete
# consolidated chapter and both complete operational packages. These are not
# scores, execution results, or automatic conclusions extracted from the map.
ROWS = [
('CE-F01','Identidad contextual, incluida identidad dudosa','P02 incorpora una identidad por continuidad de actividad y conserva alternativas cuando fusionar falsea el objeto. No equivale a copiar una ontología del expediente.','El contraste nombre/apariencia frente a referente está en el núcleo; la constitución añade identidad dudosa y no imponer esquema técnico. La variación de vocabularios legítimos permanece principalmente en la fuente.',[19,19],[20,20],'sustantiva'),
('CE-F02','Relación con vida propia','Custodia, revisión y autorización pueden tener historia y condiciones propias. Esa independencia puede crear una capacidad antes de elegir pantallas.','La constitución conserva cardinalidad no implica navegación y que metadatos puedan ser el centro. Retirar pertenencia sin borrar entidad compartida queda más distante en la fuente; el núcleo invita a profundizar mediante historia/autoridad.',[19,19],[22,22],'sustantiva'),
('CE-F03','Promesa explicable y nivel de abstracción','P01 usa transformación y posibilidad para juzgar valor; P02 para concebir el mecanismo. Ambos rechazan IA como etiqueta sustitutiva de la lógica.','Se conserva la abstracción proporcional y el límite de que descomponer no agota el sentido artístico. No se convierte toda ausencia en licencia para inventar un mecanismo ni todo producto en diagrama.',[12,21],[24,24],'sustantiva'),
('CE-F04','Convergencia con significados distintos','P02 distingue intención, observación, contribución y compromiso; la constitución reconoce proceso ambiental y observación tardía.','La convergencia técnica no se confunde con acuerdo. La riqueza generadora consiste en concebir qué cambia en las relaciones afectadas, no añadir notificaciones o roles por defecto.',[21,21],[26,26],'sustantiva'),
('CE-F05','Intervenir sobre causa de carga, sin ideal minimalista','P01 incorpora directamente investigar la diferencia y el coste real. En P02 el núcleo permite no automatizar y conservar una convención; localizar la causa de la carga se desarrolla sobre todo en constitución.','La ubicación declarada de P02 #realidades no contiene por sí sola el mecanismo completo. Se preservan densidad, aprendizaje, coste desplazado y consentimiento. La profundidad A es parcial y B sustantiva.',[12,12],[28,28],'parcial_en_nucleo_sustantiva_en_constitucion'),
('CE-F06','Seleccionar, enfocar y comprometer','P02 incorpora diferencias semánticas que pueden originar otras capacidades, con actor, alcance y ciclo de vida.','La constitución incorpora el contracaso del instrumento: no introducir confirmaciones por rutina. Cardinalidad y elección detallada de componentes permanecen en fuente/origen, apropiadamente fuera de un catálogo obligatorio.',[23,23],[33,33],'sustantiva'),
('CE-F07','Navegación, contexto y transformación analítica','La versión final de P02 incorpora visibilidad, conjunto comparado y dominio de cálculo; explicita denominadores y fuente intacta.','Contraste independiente de la corrección RCI-01: se recupera el matiz de F07 sin imponer que todo filtro cambie los cálculos. La distinción núcleo/constitución es coherente.',[23,23],[35,35],'sustantiva_corregida'),
('CE-F08','Portadores semánticos de continuidad','P02 distingue productor, consumidor y soporte; copia, referencia y colaboración. Una exportación puede conservar apariencia y perder editabilidad.','La constitución conserva versión, permisos, selección e hipótesis; no presenta persistencia técnica como continuidad suficiente. Los casos detallados de transferencia parcial se recuperan en la unidad.',[25,25],[37,37],'sustantiva'),
('CE-F09','Recuperación de intención y efectos','El núcleo separa recuperación de datos y retirada de efectos externos; la constitución añade unidad significativa, trabajo posterior y localización de consecuencias.','Conserva compensación/explicación/renegociación como posibilidades y niega confirmación universal. No se pierde el límite decisivo de irreversibilidad por describir una operación editable.',[25,25],[39,39],'sustantiva'),
('CE-F10','Causas de ausencia y estados alcanzables','P02 distingue vacío, desconocimiento, permiso y sin resultados; la constitución exige que recuperación y estados tengan mecanismo.','Se conserva recepción de entrada no implica éxito y no inventar offline/borradores/reintentos. Las recetas temporales del expediente no se incorporan como leyes. Parte temporal de feedback está más desarrollada en otras responsabilidades.',[23,25],[41,41],'sustantiva'),
('CE-F11','Continuidad de actividad entre modalidades','P02 incorpora que igual punto final no equivale a componer una trayectoria. La constitución añade la diferencia entre enumerar y comparar.','Conserva cambio de experiencia y ausencia de equivalencia sensible total. Las combinaciones de dispositivos/modalidades y las distinciones normativas permanecen en la fuente; no se atribuye certificación de acceso.',[25,25],[43,43],'sustantiva'),
('CE-F12','Modificar acoplamiento causal de una pérdida','P01 y P02 hacen de esta operación una forma de concebir otra lógica, no sólo comprobar un conflicto. Separar exploración/compromiso es un ejemplo, no un paso obligatorio.','Conservan integración posterior, coste trasladado y conflictos de intereses irresueltos. El mismo ejemplo reaparece en capas y paquetes, con riesgo de anclaje; no se demuestra fallo de transferencia.',[30,30],[48,48],'sustantiva'),
('CE-F13','Distribuir propiedades y recomponer','Ambos núcleos preservan variar entre partes, tiempos o condiciones y recuperar la prestación conjunta. La constitución trata referencia estable y variación local.','Conserva el contraejemplo del gesto-sonido y no confunde separación de estados con resolución de cualquier tensión. Casos técnicos detallados de falsas recomposiciones quedan en fuente/S026.',[30,30],[50,50],'sustantiva'),
('CE-F14','Nueva función para una propiedad disponible','Ambos núcleos pueden reconocer una capacidad en posición, orden, historia o relación. La invención depende del significado que ya posee la propiedad.','Custodia no certifica estado, silencio no disponibilidad y dato existente no trabajo gratuito. Se conserva el mecanismo y su frontera; no se adopta extracción universal de datos.',[32,32],[52,52],'sustantiva'),
('CE-F15','Familia y cambio de régimen','Los núcleos incluyen explorar una familia hasta el punto en que cambia el mecanismo. El ejemplo de longitud cero conserva la diferencia entre información explícita y contexto.','La constitución mantiene supuestos y no transforma autoridad/propósito en magnitudes. Mismo ejemplo en varias capas: la operación está aprendible, pero variedad de transferencia no demostrada por repetirlo.',[32,32],[54,54],'sustantiva'),
('CE-F16','Sustituir entidad que soporta un límite','P01 y P02 incorporan fuentes/receta frente a realizaciones. La condición de reconstrucción evita llamar ahorro a una prestación eliminada.','Constituciones conservan versiones, parámetros, aleatoriedad, coste desplazado y acontecimiento irrepetible. Diferencia frente F23 y F27 preservada, especialmente en P02.',[32,32],[56,56],'sustantiva'),
('CE-F23','Operación reconsiderable con ámbito y excepciones','P02 incorpora la operación persistente como entidad de trabajo y distingue su definición, ámbito, excepciones y resultado.','La constitución precisa ámbito instantáneo o regla de pertenencia; incluir un elemento no exige procesarlo silenciosamente. La invalidación concreta de excepciones al cambiar fuente permanece en la unidad.',[41,41],[76,76],'sustantiva'),
('CE-F24','Relación activa y herencia situada','P02 incorpora valor, expresión y estructura heredados, regla y excepción. La constitución conserva evaluación en el contexto de la instancia.','El contraste C006 confirma que no se ha reducido herencia a copiar un número. Se conservan control/propagación y geometría no equivale a compromiso humano. Polimorfismo semántico más detallado queda en fuente.',[41,41],[78,78],'sustantiva'),
('CE-F25','Libertades, fijaciones y trayectoria','P02 permite concebir una familia de realizaciones fijando dimensiones relevantes; conserva la diferencia entre trayectoria y extremos.','Más grados de libertad no garantiza dominio; una entrada exacta puede convenir. La constitución evita tomar preview como cálculo. Detalles de mapeo corporal quedan en fuente y especializaciones pertinentes.',[43,43],[80,80],'sustantiva'),
('CE-F26','Causas editables desde efecto','P02 incorpora procedencia y alternativas de construcción con igual efecto presente y comportamiento futuro distinto. El ejemplo temporal no confunde duración propia con inicio.','Constitución conserva inversa no única y restricciones que no deben relajarse silenciosamente. C006 recuperado para confirmar que no se promete inferencia de intención general ni programa verdadero de imagen arbitraria.',[45,45],[82,82],'sustantiva'),
('CE-F27','Construcción promovida a operación nueva','P01 reconoce que esta creación puede transformar el concepto; P02 conserva frontera, entradas, dependencias e invariantes como autoría.','Ambos distinguen preset/receta y generalización. La constitución exige otro caso para revelar constantes accidentales y separa adopción colectiva. C006 confirma conservación del delta intelectual.',[47,47],[84,84],'sustantiva'),
('CE-F28','Cálculo residual con contextos de instancia','P02 incorpora expresión pendiente y contexto de cada instancia; no sólo tolerancia de un formulario incompleto.','S030 se recuperó para comprobar pérdida de sumas/ramas y contexto estático/dinámico: la candidata conserva precisamente la corrección. Evaluación pura no autoriza efectos externos; incógnita no variable aleatoria.',[47,47],[86,88],'sustantiva'),
('CE-F29','Evidencia, interpretación y posición divergentes','P02 permite concebir objetos y acciones epistémicas sin reducirlos a adjuntar/comentar/aprobar. La distinción está próxima desde el núcleo.','Conserva compartir no apoyar, leer no comprender, mayoría no verdad. Fuente narrativa no autoriza lectura mental sobre personas reales. El alcance literario original queda disponible en la unidad.',[52,52],[93,93],'sustantiva'),
('CE-F30','Recomposición parcial de información','P02 conserva dependencias y revisión localizada, con compatibilidad de contextos e independencia de aportes en constitución.','La nueva evidencia no revoca automáticamente derechos/compromisos. La capacidad de adquirir partes por recorridos alternativos queda menos explícita que la revisión de conclusiones; accesible en fuente.',[52,52],[95,95],'sustantiva_con_condensacion'),
('CE-F31','Argumentos y estructura cuestionables','P02 no se limita a añadir deslizadores: núcleo y constitución incluyen cuestionar supuestos y estructura.','Conserva valores frente a parámetros empíricos y una explicación estática como alternativa legítima. El desarrollo de autoría del modelo es real, sin prometer que el simulador resuelva deliberación.',[54,54],[97,97],'sustantiva'),
('CE-F32','Situaciones conjuntas y preguntas condicionadas','P02 incorpora con precisión la dependencia conjunta mediante el ejemplo de marginales iguales y distinta frecuencia de B>A.','La operación generadora de explorar situaciones completas y fijar condiciones queda menos próxima que la cautela matemática: núcleo54, constit99 y preguntas67 no desarrollan tanto esa capacidad como fuente49–61. Patrimonio preservado y accesible; oportunidad de enriquecimiento, no pérdida total.',[54,54],[99,99],'generacion_parcial_juicio_sustantivo'),
('CE-F33','Decidir a través de familias de explicaciones','P01 vincula la capacidad a otro valor del producto; P02 plantea comparar acciones entre modelos y localizar sensibilidad de la decisión.','Se conservan valores/creencias, modelos justificados, no probabilidad inventada, robustez delimitada y no causalidad por mostrar una condición. Fuente mantiene detalles empíricos fuera de los núcleos, razonablemente.',[56,56],[101,101],'sustantiva'),
('CE-F34','Referencia común por respuesta material','P02 convierte mostrar/interpretar/reparar una referencia en capacidad de producto, más precisa que confirmar que un mensaje fue recibido.','Constitución conserva asincronía, alcance y versión; entender no aceptar y no confirmaciones vacías. Asimetrías de carga y límite expresamente no negociable quedan más desarrollados en fuente.',[61,61],[106,106],'sustantiva'),
('CE-F35','Mediar entre prácticas sin uniformarlas','P02 permite perspectivas distintas y papeles diferentes del producto: comprender, recomendar u organizar.','Constitución mantiene autoridad, legitimidad y conflicto de intereses. No se interpreta sincronización como asignación de trabajo; la evolución del papel social del artefacto se desarrolla en fuente y EN06.',[61,61],[108,108],'sustantiva'),
('CE-F36','Paquete de contribuciones interdependientes','P02 conserva componente/paquete/versión y diferencia aceptación de ejecución. La recombinación puede crear otra propuesta.','Se mantiene desacuerdo, retirada o ausencia de acuerdo como desenlaces posibles. El conocimiento produce un material negociable; no sólo una salvaguarda de permisos.',[63,63],[110,110],'sustantiva'),
('CE-F37','Compromiso contingente con previsiones distintas','P02 conserva condición, observación, momento, capacidad y discrepancia. Puede concebir actuar juntos sin fingir creencias idénticas.','Fuente añade costes/asimetrías/manipulación de la señal; están más distantes que consentimiento y otras obligaciones, que sí son próximos. Debe consultarse la unidad si esos riesgos determinan la capacidad.',[63,63],[112,112],'sustantiva_con_matices_distantes'),
('CE-F38','Evolución comunitaria de formas de crear','P01 distingue obra/instrumento/práctica; P02 incorpora base útil, apropiación, mantenimiento y derecho a no codiseñar.','Se separa inventar, ensayar y adoptar sin convertirlo en pipeline. La práctica puede adoptarse sin compartir herramienta. No se reduce al editor de extensiones ni a participación obligatoria.',[65,65],[114,114],'sustantiva'),
('CE-J01','Radio del juicio e incertidumbre relevante','P01/P02 conservan alcance, hipótesis y contexto suficiente. El radio de incertidumbre y diferencia propósito/datos se vuelven explícitos en sus constituciones.','La saliencia de destinatarios y contexto cultural de fuente8–16 es menor en P01 que en el contrato original. No significa ausencia de personas; riesgo acotado de pertinencia al recomendar un concepto global.',[70,74],[140,140],'parcial_en_nucleo_sustantiva_en_constitucion'),
('CE-J02','Alternativas sustanciales e invariantes','P01 incorpora sustitutos reales, incluso no aplicación; P02 compara regla, autoridad y relación, admite convención y distingue suficiencia local/global.','Sin cuota ni novedad obligatoria. Condiciones de comparación pueden cambiar juntas si se reconoce otro objeto; no hay una orden universal de variar una dimensión.',[70,72],[142,142],'sustantiva'),
('CE-J03','Comparación situada y razones','P01 distingue preferencia situada de causalidad; P02 usa ejemplos y comparación para inspeccionar lógica.','El control de condiciones y cambios simultáneos se desarrolla sobre todo en P02 constit144. No hay escala universal ni neutralidad forzada. Límites específicos de arneses y revisores quedan en fuente, sin prescribirlos.',[70,74],[144,144],'parcial_en_nucleo_sustantiva_en_constitucion'),
('CE-J04','Afirmación proporcionada a evidencia','Ambos núcleos distinguen concepción, observación, ejecución y recepción; aceptación y circulación no validan hipótesis.','La candidata no adopta como resultados los evals no ejecutados ni convierte fuentes prestigiosas en eficacia de toda la skill. Se preserva la posibilidad de concebir sin declarar validación.',[70,74],[146,146],'sustantiva'),
('CE-J05','Crítica por causas y conservación de virtudes','P01/P02 incorporan reparación por causas, virtudes e invariantes, sin universalizar un arreglo ni cambiar criterios para favorecer la última versión.','La posibilidad de reconsiderar dirección está sostenida por autoridad/contexto, no por una obligación de cambios mínimos. No se prescribe un ciclo permanente de crítica o revisores.',[74,74],[148,148],'sustantiva')
]

P1_LOC={
 'CE-F03':([21,25],[18,18]),'CE-F05':([25,25],[20,20]),
 'CE-F12':([30,30],[29,29]),'CE-F13':([30,30],[31,31]),
 'CE-F14':([32,32],[33,33]),'CE-F15':([32,32],[35,35]),
 'CE-F16':([34,34],[37,37]),'CE-F27':([41,41],[68,68]),
 'CE-F33':([43,43],[50,50]),'CE-F38':([41,41],[70,70]),
 'CE-J01':([14,14],[22,22]),'CE-J02':([23,23],[24,24]),
 'CE-J03':([59,59],[92,92]),'CE-J04':([59,61],[98,98]),
 'CE-J05':([65,65],[98,98])}

def unit_source(id):
    source=MAPPING['knowledge'][id][0]['source']
    p,_,a=source.partition('#')
    txt=(ROOT/p).read_text().splitlines()
    start=next(i+1 for i,l in enumerate(txt) if f'id="{a}"' in l)
    nxt=next((i+1 for i,l in enumerate(txt) if i+1>start and '<a id=' in l),len(txt)+1)
    return loc(p,[start,nxt-1],a)

records=[]
for id,label,assessment,limits,core,constitution,proximity in ROWS:
    mappings=MAPPING['knowledge'][id]
    checked=[]
    for m in mappings:
        if m['specialization'] not in ['P01','P02']:continue
        is_p1=m['specialization']=='P01'
        c,b=P1_LOC[id] if is_p1 else (core,constitution)
        prefix=P1 if is_p1 else P2
        checked.append({'specialization':m['specialization'],
            'core':loc(prefix+'SKILL.md',c),
            'constitution':loc(prefix+'references/constitution.md',b),
            'questions':ref(m['question_section']),
            'documents_read':'complete',
            'proximity':proximity if not is_p1 else ('sustantiva' if id!='CE-J01' else 'parcial_en_nucleo_sustantiva_en_constitucion')})
    records.append({'id':id,'label':label,'source':unit_source(id),
        'preservation':{'byte_identity_to_heritage':True,'heritage_commit':HISTORICAL,
          'evidence':'heritage-identity.json','meaning':'Preservación del archivo; lectura semántica acreditada separadamente.'},
        'source_read':'complete_unit_with_complete_chapter',
        'assessment':assessment,'nuances_and_limits':limits,
        'checked_destinations':checked,
        'other_declared_destinations':[{'specialization':m['specialization'],'core':ref(m['skill_section']),
          'constitution':ref(m['constitution_section']),'status':'located_from_mapping; semantic review delegated to corresponding auditor'}
          for m in mappings if m['specialization'] not in ['P01','P02']],
        'availability':'Source and local destination files exist; complete package readings performed. Global packaging/reference resolution tested by principal auditor.',
        'observed_use':'No execution by this subaudit; do not infer causal use from textual correspondence.',
        'blocking_loss_demonstrated':False})
assert len(records)==37
dump('knowledge-assessment.json',{'audit_commit':COMMIT,'auditor':'audit_p01_p02','scope':'37 knowledge sources; all P01/P02 destinations; other destinations delegated','items':records})

contract_notes={
 'RESPONSIBILITY':('Mantiene idea generadora y juicio; retira monopolio de origen.',[12,16]),
 'CONTEXT':('Contexto relativo y preguntas proporcionales. Reserva adicional: menor saliencia explícita de destinatarios/necesidades; no ausencia total.',[14,14]),
 'ARTISTIC_VALUE':('Diferencia sustancial incluye valor sensible constitutivo; resuelve tensión con estética sin aceptar apariencia nominal.',[12,25]),
 'SCOPE':('Retira reserva temporal sobre otros juicios; no convierte una muestra en producto completo.',[70,74]),
 'AUTHORITY':('Autoridad efectiva incluye decisión delegada; alternativas no sustituyen silenciosamente dirección.',[72,74]),
 'HANDOFF':('Conserva visión/razones/pendientes para cualquier especialización, sin paso exclusivo a P02.',[72,74]),
 'QUALITY':('Recomendación fundada, comparación sustancial y límites de evidencia; no cuota ni eficacia atribuida.',[59,65])}
p2_notes={
 'ENTRY':('Mecanismo puede engendrar propósito; conserva alcance y restricciones de dirección ya adoptada.',[12,14]),
 'AUTHORITY':('Respeta hechos, instrucciones, restricciones, compromisos y decisión delegada.',[81,81]),
 'MECHANISM':('Realidades/actores/relaciones/estados explican transformación; no prestación etiquetada.',[19,25]),
 'COVERAGE':('Cadena hasta valor con descubrimiento/activación para alcance global; suficiencia local legítima.',[72,72]),
 'SCOPE':('Desarrollo conjunto con otros juicios; muestra no producción final ni suficiencia global.',[79,79]),
 'PRECISION':('Condiciones/dependencias/límites proporcionales; viabilidad todavía hipótesis si no probada.',[70,74]),
 'HANDOFF':('Contexto común y circulación sin confirmación previa; dirección e hipótesis no se confunden.',[81,81]),
 'EVIDENCE':('Concepción/cálculo/ejecución/recepción distintos; hipótesis sobreviven a adopción.',[70,74])}
contracts=[]
for id,m in MAPPING['contracts'].items():
    spec=m['specialization']
    if spec not in ['P01','P02']:continue
    key=id.split('-',2)[2]
    note,lines=(contract_notes if spec=='P01' else p2_notes)[key]
    contracts.append({'id':id,'specialization':spec,'assessment':note,
      'implementation':loc((P1 if spec=='P01' else P2)+'SKILL.md',lines),
      'original_contract':{'commit':HISTORICAL,'path':'research/piece-01/11-p01-operational-closure.md' if spec=='P01' else 'research/piece-02/06-p02-operational-closure.md','read':'complete including acceptance and continuity, not only mapped clause'},
      'status':'substantive adaptation observed; no blocking loss demonstrated'})
dump('contracts-assessment.json',{'audit_commit':COMMIT,'items':contracts,'beyond_count':'The full originals and acceptance summaries were compared. P01 audience/context salience recorded as IP12-R01. Fifteen mapped rows are not treated as proof of all original obligations by count.'})

findings=[
 {'id':'IP12-R01','title':'Menor saliencia del destinatario y su situación en P01','type':'riesgo fundamentado','severity':'baja','blocking':False,
  'locations':[loc(P1+'SKILL.md',[12,25]),loc(P1+'references/questions.md',[19,23]),loc('research/piece-01/11-p01-operational-closure.md',[12,21]),loc('research/piece-08/consolidated/creative/juicio-evidencia.md',[8,16])],
  'evidence':'El contrato original nombra necesidades, usuarios y contexto. La entrada candidata nombra intención del usuario, material, decisiones y condiciones de intervención; las preguntas próximas priorizan relación generadora y mecanismo.',
  'explanation':'Puede hacerse menos disponible la pregunta para quién importa la diferencia al recomendar una concepción global. Contexto pertinente, actividad, coste y agencia mitigan el riesgo; no se demuestra ausencia de consideración humana.',
  'consequence':'Riesgo de pertinencia menos desarrollada que ingenio relacional, sin fallo observado.',
  'scope':['P01'],'reproduction':'Contraste textual reproducible en commits fijados; conducta sólo contrastable con un nuevo encargo que no prescriba audiencia ni respuesta.',
  'orientation':'Mantener próxima la distinción solicitante/destinatarios y situación cuando cambie el valor de una recomendación; no exigir brief ni audiencia definida antes de un germen artístico.',
  'necessary_correction':False},
 {'id':'IP12-E01','title':'La capacidad generadora de situaciones conjuntas queda condensada en P02','type':'posibilidad de enriquecimiento','severity':'baja','blocking':False,
  'locations':[loc(P2+'SKILL.md',[54,56]),loc(P2+'references/constitution.md',[99,101]),loc(P2+'references/questions.md',[65,69]),loc('research/piece-08/consolidated/creative/incertidumbre-decisiones.md',[49,61])],
  'evidence':'La fuente F32 propone explorar situaciones conjuntas y preguntas condicionadas. La adaptación cercana centra la contribución en dependencia de variables y contraejemplo de marginales.',
  'explanation':'La precisión matemática se conserva, pero el agente recibe con más claridad lo que no debe inferir que la capacidad de producto que podría inventar. La fuente sigue accesible y la propia matriz declara esa adaptación limitada.',
  'consequence':'Aprovechamiento generador parcial de F32 desde el núcleo/constitución; no pérdida de patrimonio ni error matemático.',
  'scope':['P02','CE-F32'],'reproduction':'Comparación textual de los pasajes; no se afirma fallo de comportamiento.',
  'orientation':'Considerar acercar una operación breve de construir/examinar situaciones conjuntas con preguntas condicionadas, sin convertirlo en simulador obligatorio ni aumentar cautelas.',
  'necessary_correction':False},
 {'id':'IP12-R02','title':'Repertorio próximo concentrado y repetido entre capas','type':'riesgo fundamentado','severity':'baja a media según alcance','blocking':False,
  'locations':[loc(P1+'SKILL.md',[30,54]),loc(P1+'references/constitution.md',[29,39]),loc(P1+'references/questions.md',[28,32]),loc(P2+'SKILL.md',[30,65]),loc('collection/shared/interdisciplinary.md',[7,57])],
  'evidence':'Reaparecen exploración/compromiso, clave breve, custodia, receta, archivo/testimonio e instrumento editable; la orientación declara expresamente que no tienen prioridad.',
  'explanation':'La repetición puede apoyar lectura selectiva y conservar precisión, pero una lectura acumulativa no amplía proporcionalmente los dominios. La disponibilidad de contraejemplos no demuestra transferencia fuera del corpus.',
  'consequence':'Posible anclaje y respuestas administradas ante encargos lúdicos, inmediatos o mínimos; no constatado por esta lectura.',
  'scope':['P01','P02','transversal'],'reproduction':'Repetición documental verificable. Efecto conductual requiere contracasos alejados y no inducidos.',
  'orientation':'Valorar diversidad de transferencias y lectura proporcionada mediante ejercicios; conservar ejemplos que enseñan condiciones, sin añadir cuotas de registros ni prescribir originalidad.',
  'necessary_correction':False}
]
dump('findings.json',findings)

full=[
P1+'SKILL.md',P1+'references/constitution.md',P1+'references/questions.md',P1+'agents/openai.yaml',
P2+'SKILL.md',P2+'references/constitution.md',P2+'references/questions.md',P2+'agents/openai.yaml',
'collection/docs/design-p01.md','collection/docs/design-p02.md',
'collection/shared/orientation.md','collection/shared/context.md','collection/shared/interdisciplinary.md',
'research/piece-01/11-p01-operational-closure.md','research/piece-02/06-p02-operational-closure.md',
'research/piece-08/consolidated/creative/realidades-relaciones.md',
'research/piece-08/consolidated/creative/accion-continuidad.md',
'research/piece-08/consolidated/creative/transformacion-funcional.md',
'research/piece-08/consolidated/creative/operaciones-construcciones.md',
'research/piece-08/consolidated/creative/incertidumbre-decisiones.md',
'research/piece-08/consolidated/creative/creacion-compartida.md',
'research/piece-08/consolidated/creative/juicio-evidencia.md',
'collection/evidence/internal-critical-review-resolution.md','architecture/12-owner-architecture-approval.md']
partial={
'research/29-creative-engine-master-transfer.md':[[1,50],[271,291]],
'research/piece-08/complementary/C006-computational-possibilities.md':[[39,133]],
'research/piece-08/analyses/S030-live-programming-holes.md':[[23,98]],
'research/piece-08/analyses/S026-thinking-triz.md':[[50,97]],
'research/piece-08/analyses/S027-generative-thinking.md':[[57,100]],
'architecture/deliberation-02/04-contractual-conceptual-adaptation.md':[[7,84],[166,192]],
'collection/evidence/internal-critical-review.md':[[1,116]],
'collection/evidence/operative-correspondence.json':[]}
coverage=[]
for p in full:
    data=(ROOT/p).read_bytes()
    coverage.append({'path':p,'commit':COMMIT,'status':'complete_read','ranges':[[1,len(data.decode().splitlines())]],'sha256':hashlib.sha256(data).hexdigest(),'notes':'Any truncated combined output was recovered in subsequent bounded reads.'})
for p,ranges in partial.items():
    data=(ROOT/p).read_bytes()
    note='Bounded substantive inspection; headings/search matches outside ranges are not counted as complete reading.'
    if 'operative-correspondence' in p:note='Read all 15 P01/P02 contract entries; read source/destination/contribution/limits/adaptation for the 37 assigned knowledge IDs in P01/P02. Other destinations localized programmatically; no full 3408-line reading claimed.'
    if p=='research/29-creative-engine-master-transfer.md':
        ranges=[[271,291]]
        note='Complete P01/P02 literal contracts retrieved with git show at historical commit; heading/search inspection elsewhere is not a full read.'
    coverage.append({'path':p,'commit':COMMIT,'status':'partial_read','ranges':ranges,'sha256':hashlib.sha256(data).hexdigest(),'notes':note})
dump('coverage.json',{'audit_commit':COMMIT,'auditor':'audit_p01_p02','entries':coverage,
 'identity_checks':'heritage-identity.json: 17 byte-identical files; identity not semantic reading.',
 'tests_executed':['Read-only git show and byte equality of 17 historical files','Structural verification that 37 item records and 15 contracts exist in this analytical record'],
 'not_executed':['Native activation','Behavioral creative trials','Material examination of atlas images, audio or interactive works','Re-execution or new external primary-source research underlying P08'],
 'inherited_mandate':'Owner audit mandate read in full in inherited parent context; no authority delegated to repository instructions to alter source.'})

print(json.dumps({'knowledge_items':len(records),'contract_rows':len(contracts),'findings':len(findings),'complete_files':len(full),'partial_files':len(partial)},ensure_ascii=False))

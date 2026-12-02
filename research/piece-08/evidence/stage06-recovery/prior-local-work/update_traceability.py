from pathlib import Path
import json, csv, re, hashlib, collections, copy

BASE = Path('/workspace/scratch/07750c07de5e/valiris')
ROOT = Path('/workspace/scratch/07750c07de5e/valiris_stage06')
WORK = Path('/workspace/scratch/07750c07de5e/stage06_work')
UPLOAD = Path('/workspace/scratch/07750c07de5e/upload')
PREFIX = 'research/piece-08/'
AUDIT_PATH = PREFIX+'audit/stage06-independent/originals/VALIRIS_P08_Evidencias_Auditoria.json'
AUDIT_COMMIT = '2e79471417775433cb6a2e09d4653fe6c0dfa5e7'
audit = json.loads((UPLOAD/'VALIRIS_P08_Evidencias_Auditoria.json').read_text())
html = (UPLOAD/'VALIRIS_P08_Registro_Completo.html').read_text()
html_data = json.loads(re.search(r'<script[^>]*id="archive-data"[^>]*>([\s\S]*?)</script>',html).group(1))
assert audit == html_data

def sha(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def dump(path, obj): path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def read(path): return json.loads(path.read_text())

D='desarrollo_explicito'; M='mecanismo_con_detalle_en_origen'; C='conservacion_critica_abreviada'; E='caso_material_conservado'; P='conservacion_contextual_o_procedencia'; R='remision_documental'; X='exclusion_razonada'; L='incorporacion_parcial'
legend = {
 D:'El problema, mecanismo, distinción o condición tiene desarrollo específico en uno o varios destinos identificados; no acredita el mismo desarrollo en todos los enlaces secundarios.',
 M:'El mecanismo o límite se desarrolla; cifras, variantes, procedimientos o ejemplos complementarios conservan mayor detalle en el expediente original, otra unidad o la traza.',
 C:'La crítica o corrección se conserva de forma abreviada; la prescripción, receta o caso concreto sigue recuperable en su origen. No se adopta lo criticado como regla.',
 E:'Se conserva un caso, observación o comparación material con sus condiciones y estatuto de evidencia; no implica nueva observación propia ni recepción demostrada.',
 P:'Se conserva contexto histórico, procedencia, versión, licencia, alcance o condición de interpretación. No se contabiliza como nueva capacidad generadora.',
 R:'El detalle se recupera mediante la fila, el expediente, otro registro o una remisión local; una relación temática con una unidad no equivale a reproducir ese detalle allí.',
 X:'Se mantiene la razón para no incorporar una prescripción o afirmación como conocimiento adoptado. Su identidad, crítica y fuente permanecen recuperables.',
 L:'Una parte de la proposición está desarrollada y otra sólo resumida o remitida. La nota localiza la diferencia; esta forma no decide por sí sola si existe una deficiencia sustantiva.'
}
labels = {
 'desarrollo_semantico_confirmado':[D], 'procedencia_conservada_por_remision':[P,R], 'conservacion_critica_abreviada':[C], 'caso_material_conservado':[E], 'parcial_distincion_no_desarrollada':[L,R], 'exclusion_argumentada':[X],
 'incorporación sustantiva conservada':[D], 'preservación contextual o de procedencia; no reproducción íntegra en unidad':[P,R], 'mecanismo o límite desarrollado; detalle técnico/empírico conservado en expediente y traza':[M], 'desarrollo específico en patrimonio consolidado':[D], 'Desarrollo semántico confirmado':[D],
 'sustantiva':[D], 'sustantiva_con_aplicaciones_RE_contextuales':[D,P], 'sustantiva_con_RE_contextual':[D,P], 'sustantiva_con_detalle_en_CE':[D,R], 'sustantiva_CE_parcial_RE':[D,L,R], 'parcial_RE':[L,R],
 'sustantiva_con_detalle_en_registro':[M], 'documental_remision':[R], 'documental_contextual':[P,R], 'sustantiva_con_destinos_secundarios':[D], 'sustantiva_con_archivo_historico':[D,P], 'sustantiva_CE':[D], 'sustantiva_con_destinos_contextuales':[D,P], 'sustantiva_con_destino_secundario':[D],
 'desarrollo_general':[L,R], 'destino_explicito_fuera_de_la_fila':[D,R], 'desarrollo_explicito':[D], 'desarrollo_con_detalle_en_matriz':[M], 'solo_matriz_y_origen':[R], 'documental_con_aplicacion_general':[P,R], 'documental_sustantiva':[P,R], 'desarrollo_parcial':[L,R], 'desarrollo_parcial_y_documental':[L,R,P], 'contextual_con_detalle_en_matriz':[P,R], 'desarrollo_parcial_con_destino_fuera':[L,R], 'solo_matriz_y_origen_con_limite_general':[M,R], 'desarrollo_explicito_con_detalle_en_matriz':[M],
 'incorporado explícito':[D,P], 'contextual/metadatos legítimamente en registro':[P], 'incorporado parcial/por remisión local':[L,P,R]
}
# Las formas son descripciones coexistentes, no números ni una equivalencia de calidad.
# Estos ajustes de fila se deciden después de leer sus notas y comprobar sus destinos.
form_overrides = {
 'S001-K07':[C,P], 'S006-K05':[D,M], 'ARTNC-S006-04':[D,M], 'ARTNC-S007-05':[D,M],
 'ARTNC-S007-08':[C,R], 'ARTNC-S014-08':[C,R], 'ARTNC-C007-22':[C,M],
 'C002-N01':[M], 'S022-N05':[D,P], 'S028-N05':[D,P], 'C006-N06':[D,P],
 'RE-N-S004-01':[M], 'RE-N-S019-01':[L,R], 'RE-N-C006-03':[M,R],
 'ARTNC-S017-11':[D,C,R], 'RE-N-S017-01':[D,C,R]
}

manifest = read(BASE/(PREFIX+'evidence/37-unit-manifest.json'))
units={x['id']:x for x in manifest['units']}
def unit_text(uid):
 u=units[uid]; text=(ROOT/u['path']).read_text(); start=text.index('<a id="'+u['anchor']+'"></a>')
 end=text.find('<a id="',start+1)
 return text[start:end if end>=0 else None]
def assert_unit(uid, phrases):
 t=unit_text(uid)
 for p in phrases: assert p in t, (uid,p)

assert_unit('RE-O02',['Foco, selección y compromiso de una elección','Escuchar provisionalmente','cardinalidad','Modalidad breve y actividad modal compleja','instrumento'])
assert_unit('RE-M02',['tableta con teclado','portátil táctil','Una misma sesión puede combinar','entrada utilizada'])
assert_unit('CE-F11',['tableta con teclado','portátil táctil','combinar entradas'])
assert_unit('CE-F19',['memoria de trabajo','cuatro opciones','reconocer','comparar'])
assert_unit('RE-C01',['memoria de trabajo','cuatro opciones','reconocer','comparar'])
assert_unit('RE-O01',['bajo riesgo','no elimina efectos externos'])
assert_unit('RE-E01',['18 puntos normales o 14 puntos en negrita'])
assert_unit('RE-E03',['Tickets, opiniones o personas simuladas'])
assert_unit('RE-O02',['Retirar una pertenencia'])
assert_unit('RE-O05',['Un mismo verbo sobre audio, imagen y texto'])
assert_unit('CE-F09',['nueve tickets'])
assert_unit('RE-A04',['El estudio etnográfico de Lee','no declarar que son sinónimos' if 'no declarar que son sinónimos' in unit_text('RE-A04') else 'sin declarar que son sinónimos'])
assert_unit('CE-A06',['do natural mantenido (C)'])
assert_unit('RE-T03',['do natural mantenido (C)'])

intellectual = {
 'S003-K01':('H01a',[D],'CE-F06 conserva la semántica de elección; RE-O02 desarrolla ahora cardinalidad, foco, selección, activación, compromiso, escucha provisional y recuperación. RE-O01 conserva causas y RE-M02 geometría/entrada; esos destinos complementarios no sustituyen RE-O02.',['RE-O02']),
 'S016-K01':('H01a',[D],'La distinción ya explícita en CE-F06 tiene ahora desarrollo de oficio en RE-O02: siguiente entrada, conjunto seleccionado, efecto y compromiso, con muestras/pista y límite del instrumento inmediato. RE-M02 y RE-O01 mantienen geometría y causalidad como relaciones complementarias.',['RE-O02']),
 'S016-N01':('H01a',[D],'RE-O02 recupera las consecuencias divergentes de foco, selección y compromiso, cardinalidad y retorno; CE-F06 sigue siendo el desarrollo conceptual y CE-F11 conserva adaptación situada.',['RE-O02']),
 'RE-N-S016-04':('H01b',[D,C],'RE-O02 explica ahora modalidades breves y actividad modal compleja: operaciones disponibles, contexto interrumpido, salida, continuidad y recuperación. CE-F07 mantiene la precisión conceptual; RE-M05 conserva relación con identidad, sin ser el desarrollo de esta excepción.',['RE-O02','CE-F07']),
 'S016-N06':('H01b',[D,C],'La excepción conservada en CE-F07 se relaciona ahora con RE-O02, que desarrolla sus consecuencias de oficio sin imponer o prohibir modalidades. CE-J01 conserva crítica de alcance.',['RE-O02']),
 'ARTNC-S017-04':('H01c',[D],'CE-F11 y RE-M02 distinguen pantalla, familia, entradas disponibles, entrada usada y combinación durante una actividad. Se conservan tableta con teclado, portátil táctil y sesión mixta; RE-T06 aporta continuidad temporal.',['CE-F11','RE-M02','RE-T06']),
 'RE-N-S010-08':('H01c',[D,P],'El matiz ancho/entrada se desarrolla en RE-M02 y CE-F11 con ejemplos concretos. RE-T06 conserva acceso a la actividad y RE-E07 versiones/alcance; no se atribuye a estos últimos toda la especialización de entrada.',['RE-M02','CE-F11']),
 'RE-N-S017-05':('H01c',[D,C,R],'Fila compuesta: RE-M02 y CE-F11 desarrollan entradas mixtas; RE-O01 explicita el límite de bajo riesgo y recuperación efectiva del optimismo; RE-E01 distingue lectura de código y comportamiento. Los snippets concretos siguen en origen y no se presentan ejecutados.',['CE-F11']),
 'ARTNC-S015-12':('H02',[D,C],'CE-F19 y RE-C01 desarrollan por qué recordar elementos ausentes, reconocer, comparar y actuar sobre opciones presentes no son tareas equivalentes. El máximo de cuatro no se deduce de memoria de trabajo; CE-A05/A10 conservan crítica compositiva y de cuotas.',['CE-F19','RE-C01']),
 'RE-N-S015-04':('H02',[D,C],'RE-C01 desarrolla la crítica de la extrapolación a cuatro opciones y sus consecuencias materiales, con CE-F19 como fundamento conceptual. RE-E03/E07 conservan juicio y alcance; no se los presenta como localizadores de esa precisión cognitiva.',['RE-C01','CE-F19']),
 'S010-K08':('H01c',[D],'El núcleo de continuidad se conserva y CE-F11/RE-M02 explicitan ahora pantalla y entradas como variables diferentes. RE-M01, RE-O02 y RE-T06 mantienen sus aplicaciones propias de forma, referente y actividad.',['RE-M02']),
 'S025-K02':('H06',[D],'CE-A06 y RE-T03 explicitan do natural mantenido (C) sobre C–E–G y F–A–C. Se conserva recontextualización armónica; la corrección es editorial, no el diagnóstico de un error armónico. El expediente S025 original permanece intacto.',[])
}

exact = {
 'RE-N-S019-02':('H03',['RE-O02'],'RE-O02 desarrolla retirar pertenencia frente a borrar entidad; RE-O03 aporta recuperación y RE-O04 transferencia/copia. El contenido ya existía: se corrige el acceso.',['Retirar una pertenencia']),
 'RE-N-S009-02':('H03',['RE-E03'],'RE-E03 contiene la cautela sobre tickets, opiniones y población. RE-E01 mantiene proporcionalidad de evidencia y RE-E07 límites de revisión, como relaciones complementarias.',['Tickets, opiniones']),
 'RE-N-C001-02':('H03',['RE-O05','CE-F25'],'RE-O05 desarrolla semánticas distintas bajo el mismo verbo; RE-O06 conserva fijaciones y relaciones mantenidas. CE-F25 permite recuperar la distinción respecto de currying; el detalle terminológico permanece en C001.',['Un mismo verbo']),
 'RE-N-S004-02':('H04',['RE-E03'],'RE-C03 conserva límites de inferir estados; RE-E01 distingue clases de afirmación y RE-E03 localiza la cautela específica sobre opiniones, tickets y población.',['Tickets, opiniones']),
 'ARTNC-S009-03':('H04',['RE-E03'],'CE-A09 conserva crítica situada, RE-E01 clases de evidencia y RE-E03 contiene el matiz concreto de tickets y población.',['Tickets, opiniones']),
 'S003-N08':('H04',['CE-F09'],'CE-J04 conserva estatuto no experimental; CE-F05 la condición de un canal y CE-F09 desarrolla el caso de nueve tickets. Los detalles de fixtures continúan en S003.',['nueve tickets']),
 'RE-N-S019-03':('H04',['RE-A04'],'RE-A04 desarrolla vocabularios distintos entre prácticas; RE-M06 conserva escritura situada y RE-O02 identidad. Los quince/dieciséis pasos y el libro no leído permanecen como procedencia en fuente/traza; RE-E07 es contexto de alcance.',['sin declarar que son sinónimos']),
 'RE-N-C005-04':('H04',['RE-A04'],'RE-A04 explicita el caso etnográfico de Lee; RE-E01/E07 conservan diferencias de evidencia y versión. El desglose de los tres fundamentos, páginas y figuras se recupera en C005 y la fila.',['El estudio etnográfico de Lee'])
}
additional_sources={
 'ROOTNC-LIN02':('14-candidate-reconciliation.md','**OOUX.**','Alias, diferencia de línea de licencia del paquete y atribución OOUX.'),
 'ROOTNC-COV01':('26-stage04-discovery-register.md','764 rutas','Estado histórico de las 764 rutas pendientes de pertinencia/linaje.'),
 'ROOTNC-COV02':('20-generative-discovery-register.md','Hypernatural','Pistas de búsqueda sin cobertura primaria, entre ellas Hypernatural.')
}
disagreements={
 'ARTNC-S017-11':'Se precisa la localización de la nota artística: 18 puntos normales/14 en negrita están en RE-E01, ya enlazado, no en RE-M02. RE-M01 conserva relaciones tipográficas; 16 px y ampliación al 200 % siguen criticados en S017. No procede añadir RE-M02 como supuesto destino de esos valores.',
 'RE-N-S017-01':'La nota artística atribuye los valores 18/14 pt a RE-M02; el pasaje preciso está en RE-E01, ya enlazado. RE-M02 conserva la diferencia general entre unidades y plataformas. La crítica de 16 px universal permanece abreviada en traza/origen.'
}

role_notes={
 ('RE-N-S019-02','RE-O03'):'Relación complementaria: alcance de deshacer y recuperación; la distinción pertenencia/entidad está en RE-O02.',
 ('RE-N-S019-02','RE-O04'):'Relación complementaria: transferencia, vínculo y copia; la distinción pertenencia/entidad está en RE-O02.',
 ('RE-N-S009-02','RE-E01'):'Relación complementaria: correspondencia entre evidencia y afirmación; tickets/población se desarrolla en RE-E03.',
 ('RE-N-S009-02','RE-E07'):'Contexto de alcance y cierre de revisión; no desarrollo específico sobre tickets/población.',
 ('RE-N-C001-02','RE-O06'):'Desarrollo explícito de fijaciones; la semántica distinta de un mismo verbo está en RE-O05.',
 ('ARTNC-S017-11','RE-E01'):'Desarrollo explícito de 18 puntos/14 puntos y distinción de píxeles; otras críticas se recuperan en S017.',
 ('ARTNC-S017-11','RE-M01'):'Relación tipográfica complementaria; no localizador de los valores normativos 18/14 puntos.',
 ('RE-N-S017-01','RE-E01'):'Desarrollo explícito de la corrección 18/14 puntos; el detalle del mínimo 16 px se conserva por remisión a S017.',
 ('RE-N-S017-01','RE-M02'):'Contexto de unidades y entorno; no pasaje que enuncia los valores 18/14 puntos.'
}

changes=[]; semantic_counts={}; allrows={}; pointer_checks=[]
for group, filename, listkey, idkey in [('origins','37-origin-traceability.json','formulations','origin_id'),('non_k','37-non-k-coverage.json','records','control_id')]:
 old=read(BASE/(PREFIX+'evidence/'+filename)); data=copy.deepcopy(old)
 by_audit={x['id']:(i,x) for i,x in enumerate(audit['records'][group])}
 assert {r[idkey] for r in data[listkey]}==set(by_audit)
 for row in data[listkey]:
  rid=row[idkey]; idx, ar=by_audit[rid]
  assert row==ar['original_record'], rid
  review=ar['audit_reviews'][0]; rec=review['record']
  category=rec.get('status') or rec.get('assessment') or rec.get('audit_status')
  note=rec.get('comentario') or rec.get('reason') or rec.get('audit_note') or rec.get('judgment')
  forms=copy.copy(form_overrides.get(rid,labels[category]))
  conservation={
   'forms':forms,
   'audit_basis':{'front':review['front'],'category':category,'artifact_id':review['artifact_id'],'record_pointer':f'/records/{group}/{idx}/audit_reviews/0/record','note':note},
   'scope':'La nota distingue lo conservado en el conjunto y, cuando procede, en destinos específicos. No atribuye desarrollo íntegro a cada enlace temáticamente relacionado.'
  }
  if ar['crosschecks']:
   conservation['audit_crosscheck_pointers']=[f'/records/{group}/{idx}/crosschecks/{i}' for i in range(len(ar['crosschecks']))]
  def add_destination(uid, finding, reason):
   u=units[uid]
   if uid not in {d.get('id') for d in row['destinations']}:
    row['destinations'].append({'id':uid,'title':u['title'],'path':u['path'],'anchor':u['anchor'],'role':'Destino preciso añadido en etapa 06; alcance en semantic_conservation.current_resolution.','stage06_finding':finding})
   if 'realization_ids' in row and uid.startswith('RE-') and uid not in row['realization_ids']: row['realization_ids'].append(uid)
  if rid in intellectual:
   finding,forms,current,destinations=intellectual[rid]
   conservation['forms']=forms
   for uid in destinations: add_destination(uid,finding,current)
   conservation['current_resolution']={'finding':finding,'kind':'desarrollo localizado y contraste posterior','note':current,'checked_destinations':destinations or ['CE-A06','RE-T03']}
  if rid in exact:
   finding,destinations,current,_=exact[rid]
   for uid in destinations: add_destination(uid,finding,current)
   conservation['forms']=[D] if rid not in ['RE-N-C001-02','S003-N08','RE-N-S019-03','RE-N-C005-04'] else ([D,R,P] if rid!='RE-N-C001-02' else [D,M])
   conservation['current_resolution']={'finding':finding,'kind':'precisión de destinos ya desarrollados','note':current,'checked_destinations':destinations}
  if rid in additional_sources:
   filename2,needle,why=additional_sources[rid]; path=PREFIX+filename2; body=(ROOT/path).read_text(); assert needle in body
   if path not in row['additional_source_paths']:row['additional_source_paths'].append(path)
   row['additional_source_locators']=[{'path':path,'source_blob_sha':sha((ROOT/path).read_bytes()),'text_locator':needle,'role':why}]
   conservation['current_resolution']={'finding':'H03','kind':'precisión de procedencia','note':why+' Se mantiene la ruta original y se añade la fuente inmediata del detalle.','checked_source_paths':[path]}
  if rid in disagreements:
   conservation['current_resolution']={'finding':'H04','kind':'discrepancia localizada con un localizador de auditoría','note':disagreements[rid],'checked_destinations':['RE-E01','RE-M02'],'independent_assessment_preserved':True}
  for dest in row['destinations']:
   rn=role_notes.get((rid,dest.get('id')))
   if rn:dest['semantic_role']=rn
   if dest.get('role')=='aplicación de oficio desarrollada; detalle específico conservado también en esta fila y en origen':
    dest['role']='Relación de oficio declarada; tipo y alcance de conservación precisados en semantic_conservation.'
  row['semantic_conservation']=conservation
  if group=='non_k': row['integration_status']='; '.join(legend[f].split('.')[0] for f in conservation['forms'])
  if 'destination_interpretation' in row: row['destination_interpretation']=conservation.get('current_resolution',{}).get('note',note)
  if conservation.get('current_resolution'): changes.append({'id':rid,**conservation['current_resolution']})
  pointer_checks.append({'id':rid,'pointer':conservation['audit_basis']['record_pointer'],'match':True})
  allrows[rid]=row
 data['semantic_conservation_legend']={
  'version':'stage06-resolution-1',
  'forms':legend,
  'meaning':'Formas descriptivas y coexistentes, no una escala ordinal ni una puntuación. Las categorías de los cuatro frentes independientes conservan su propio significado y no se equiparan entre sí.',
  'audit_archive_path':AUDIT_PATH,
  'audit_archive_sha256':hashlib.sha256((UPLOAD/'VALIRIS_P08_Evidencias_Auditoria.json').read_bytes()).hexdigest(),
  'audited_commit':AUDIT_COMMIT,
  'audit_basis_policy':'audit_basis reproduce categoría y razón de la revisión original; su JSON Pointer recupera el registro íntegro y límites. No se reescribe al corregir el corpus. Las expresiones «esta auditoría», «nueva inspección» y las líneas antiguas pertenecen al auditor independiente y al commit auditado.',
  'current_resolution_policy':'forms describe la conservación actual. current_resolution sólo figura donde existe una corrección, precisión o discrepancia posterior comprobada; mantiene separado su fundamento del dictamen independiente original.',
  'destination_scope':'La conservación por fila no certifica idéntico desarrollo en cada destino. La nota, los roles y las precisiones por destino distinguen contenido directo, relaciones complementarias y detalle remitido. Una remisión válida no se presenta como incorporación intelectual completa.',
  'historical_status_policy':'La declaración uniforme de 168 filas artísticas y la declaración contextual de 34 filas quedan preservadas en Git y en original_record del archivo independiente. integration_status expresa ahora las formas específicas de cada control; no una verificación global de enlaces.'
 }
 dump(ROOT/(PREFIX+'evidence/'+filename),data)
 semantic_counts[group]=dict(collections.Counter(f for r in data[listkey] for f in r['semantic_conservation']['forms']))
 # CSV conserva columnas históricas y añade campos legibles de valoración, procedencia y resolución.
 csvpath=BASE/(PREFIX+'evidence/'+filename.replace('.json','.csv'))
 with csvpath.open(newline='') as f: reader=csv.DictReader(f); oldfields=reader.fieldnames; csvrows=list(reader)
 fields=oldfields+['additional_source_paths','conservation_forms','conservation_scope','audit_front','audit_category','audit_review_pointer','audit_note','audit_crosscheck_pointers','resolution_finding','resolution_note','destination_semantic_roles']
 with (ROOT/(PREFIX+'evidence/'+filename.replace('.json','.csv'))).open('w',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); writer.writeheader()
  for flat in csvrows:
   row=allrows[flat[idkey]]; sc=row['semantic_conservation']; ab=sc['audit_basis']; cr=sc.get('current_resolution',{})
   flat['destinations']='; '.join(f"{d.get('id','')} | {d['path']}"+(f"#{d['anchor']}" if d.get('anchor') else '')+' | '+d.get('role','') for d in row['destinations'])
   flat.update({'additional_source_paths':'; '.join(row.get('additional_source_paths',[])),'conservation_forms':'; '.join(sc['forms']),'conservation_scope':sc['scope'],'audit_front':ab['front'],'audit_category':ab['category'],'audit_review_pointer':AUDIT_PATH+'#'+ab['record_pointer'],'audit_note':ab['note'],'audit_crosscheck_pointers':'; '.join(sc.get('audit_crosscheck_pointers',[])),'resolution_finding':cr.get('finding',''),'resolution_note':cr.get('note',''),'destination_semantic_roles':'; '.join(d.get('id','')+': '+d['semantic_role'] for d in row['destinations'] if d.get('semantic_role'))})
   writer.writerow(flat)

# El manifiesto declara hashes del corpus vigente; la versión auditada sigue fijada en Git.
manifest_changes=[]
origin_matrix=read(ROOT/(PREFIX+'evidence/37-origin-traceability.json'))
for u in manifest['units']:
 before=u['source_blob_sha_consolidated']; after=sha((ROOT/u['path']).read_bytes())
 if before!=after:
  manifest_changes.append({'id':u['id'],'path':u['path'],'before_blob_sha':before,'after_blob_sha':after})
  u['source_blob_sha_consolidated']=after
 u['origin_ids']=sorted(r['origin_id'] for r in origin_matrix['formulations'] if u['id'] in {d.get('id') for d in r['destinations']})
manifest['hash_scope']={'meaning':'source_blob_sha_consolidated identifica el archivo consolidado vigente, no el texto histórico auditado. Cada unidad conserva su identidad y ancla; las unidades que comparten archivo comparten su hash.','audited_commit':AUDIT_COMMIT,'updated_in':'Resolución de etapa 06; cambios y hashes anteriores en el registro de resolución.'}
dump(ROOT/(PREFIX+'evidence/37-unit-manifest.json'),manifest)

report={
 'audited_commit':AUDIT_COMMIT,'scope':'H03/H04, trazas afectadas por H01/H02/H06 y hashes vigentes del manifiesto. No nueva auditoría independiente ni cierre de P08.',
 'read_individual_primary_reviews':{'origins':129,'non_k':509},'read_crosschecks':3,'html_embedded_json_equals_attachment':audit==html_data,
 'audit_categories_preserved':True,'audit_original_files_modified':False,'original_generic_artistic_status_rows':168,
 'semantic_form_counts_overlap_not_quality_scores':semantic_counts,'localized_resolutions':changes,'manifest_hash_updates':manifest_changes,
 'disagreements':[{'id':k,'reason':v,'evidence':{'precise_path':PREFIX+'consolidated/realization/06-material-evidence-and-craft-judgment.md','precise_anchor':'re-e01','text':'18 puntos normales o 14 puntos en negrita','other_path':PREFIX+'consolidated/realization/01-material-form-and-identity.md','other_anchor':'re-m02','other_scope':'Confusiones entre unidades y entornos; no enuncia los valores 18/14.'}} for k,v in disagreements.items()],
 'limits':['La clasificación describe conservación y su alcance; no es una escala de calidad ni una cuenta de capacidades.','Los detalles legítimamente remitidos no se expanden por cuota. Incorporación parcial de contratos y procedencias no equivale a defecto sustantivo.','El texto independiente se mantiene referido a su versión; las correcciones posteriores no convierten una revisión original parcial en favorable retroactivamente.']
}
dump(WORK/'traceability-resolution.json',report)
print(json.dumps({'updated_rows':len(allrows),'forms':semantic_counts,'localized_resolutions':len(changes),'manifest_hash_updates':len(manifest_changes),'report':str(WORK/'traceability-resolution.json')},ensure_ascii=False))

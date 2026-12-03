"""Normalize existing audit evidence without new substantive review.

Source bytes are accessed only to validate pinned paths, anchors, JSON selectors
and line bounds. All intellectual judgments are retained from analyst records.
"""
from pathlib import Path, PurePosixPath
from collections import Counter
import json, hashlib, subprocess, re, copy

BASE = Path('/workspace/scratch/55235b97f453/audit-valiris-rc1')
REPO = Path('/workspace/scratch/55235b97f453/valiris-source')
CANDIDATE = '051a01726708b41572b0d70864e7a079ac48a73c'
HISTORICAL = '71834e4b155cb9f1bed11a95738e2a6b25c3ee2c'
OUT = BASE/'evidence'
SPEC_PATH = {
 'P01':'collection/skills/valiris-concepto-creativo',
 'P02':'collection/skills/valiris-soluciones-funcionales',
 'P03':'collection/skills/valiris-arquitectura-experiencia',
 'P04':'collection/skills/valiris-experiencia-usuario',
 'P05':'collection/skills/valiris-conceptos-interaccion',
 'P06':'collection/skills/valiris-conceptos-interfaz',
 'P07':'collection/skills/valiris-direccion-artistica',
}
DOCS = {}
BLOBS = {}
ERRORS = []
LOCATOR_RESULTS = []

def load(rel):
    raw=(BASE/rel).read_bytes()
    obj=json.loads(raw)
    DOCS[rel]={'path':rel,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
    return obj

def actor(value):
    return value.removeprefix('/root/')

def provenance(rel, container, item_id, who):
    return {**DOCS[rel],'json_selector':f'/{container}[id={item_id}]','analyst':actor(who)}

def blob(path, commit):
    key=(commit,path)
    if key not in BLOBS:
        if commit not in {CANDIDATE,HISTORICAL}:
            raise ValueError(f'Unpinned or unexpected commit: {commit}')
        if PurePosixPath(path).is_absolute() or '..' in PurePosixPath(path).parts:
            raise ValueError(f'Unsafe source locator: {path}')
        BLOBS[key]=subprocess.check_output(['git','show',f'{commit}:{path}'],cwd=REPO)
    return BLOBS[key]

def locator(path, lines=None, anchor=None, commit=CANDIDATE, basis=None):
    out={'path':path,'commit':commit}
    if lines is not None:out['lines']=lines
    if anchor:out['anchor']=anchor
    out['url']=f'https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/{commit}/{path}'
    if lines:out['url']+=f'#L{lines[0]}-L{lines[1]}'
    elif anchor:out['url']+='#'+anchor
    if basis:out['basis']=basis
    return out

def from_ref(value):
    p,_,a=value.partition('#')
    return locator(p,anchor=a or None,basis='declared map; locator is not an independent judgment')

def declared_locations(m):
    return [from_ref(m[k]) for k in ['skill_section','constitution_section','question_section']]

def text_locations(text, spec):
    """Only parse explicit labels followed by numeric line references."""
    locs=[]
    for m in re.finditer(r'\b(núcleo|nucleo|constitución|constitucion|const|preguntas)\s*([0-9][0-9\s,–—\-/y]*)',text,re.I):
        label=m.group(1).lower()
        name='SKILL.md' if label in {'núcleo','nucleo'} else 'references/questions.md' if label=='preguntas' else 'references/constitution.md'
        for n in re.finditer(r'(\d+)(?:\s*[-–—]\s*(\d+))?',m.group(2)):
            a=int(n.group(1));b=int(n.group(2) or a)
            locs.append(locator(SPEC_PATH[spec]+'/'+name,[a,b],basis='mechanically parsed from analyst reference text; no new semantic reading'))
    seen=set();unique=[]
    for l in locs:
        k=(l['path'],tuple(l['lines']))
        if k not in seen:seen.add(k);unique.append(l)
    return unique

def ids_from_prefix(prefix):
    current=None;ids=[]
    for m in re.finditer(r'([FJ])?(\d{1,2})(?:\s*[-–—]\s*[FJ]?(\d{1,2}))?',prefix):
        current=m.group(1) or current
        if not current:continue
        a=int(m.group(2));b=int(m.group(3) or a)
        ids.extend(f'CE-{current}{v:02d}' for v in range(a,b+1))
    return ids

K12REL='analysts/p01-p02/knowledge-assessment.json'
K34REL='analysts/p03-p04/knowledge-review.json'
K567REL='analysts/p05-p06-p07/knowledge-assessment.json'
C12REL='analysts/p01-p02/contracts-assessment.json'
C34REL='analysts/p03-p04/contracts-review.json'
C567REL='analysts/p05-p06-p07/contracts-assessment.json'
PEERREL='analysts/p01-p02/peer-destination-corroboration.json'
K12=load(K12REL);K34=load(K34REL);K567=load(K567REL)
C12=load(C12REL);C34=load(C34REL);C567=load(C567REL);PEER=load(PEERREL)
MAP_PATH='collection/evidence/operative-correspondence.json'
MAP_RAW=blob(MAP_PATH,CANDIDATE)
MAP=json.loads(MAP_RAW)

groups=[]
for who,entry in PEER.items():
    for spec,text in entry.items():
        if spec not in SPEC_PATH:continue
        segments=re.split(r'[.;] (?=[FJ]\d)|, (?=[FJ]\d)',text)
        for segment in segments:
            if not re.match(r'^[FJ]\d',segment):continue
            hit=re.search(r'\b(?:núcleo|constitución)',segment)
            if not hit:continue
            prefix=segment[:hit.start()]
            group_ids=ids_from_prefix(prefix)
            if not group_ids:continue
            groups.append({'id':f'group-{len(groups)+1:02d}','analyst':who,'specialization':spec,
              'knowledge_ids':group_ids,'literal_group_statement':segment,
              'level':'corroboración agrupada de lectura; profundidad individual no desglosada',
              'locators':text_locations(segment,spec),
              'provenance':{**DOCS[PEERREL],'json_selector':f'/{who}/{spec}'},
              'original_specialization_statement':text,
              'basis_statement':entry['basis'],
              'scope_note':'Grouped report from the analyst who read the destination package. It does not constitute a fresh reading by the normalizer or a per-unit execution result.'})

def base_destination(m):
    return {'specialization':m['specialization'],
      'declared_mapping':copy.deepcopy(m),
      'declared_mapping_provenance':{'path':MAP_PATH,'commit':CANDIDATE,
          'json_selector':f'/knowledge/{m["id"]}[specialization={m["specialization"]}]',
          'sha256':hashlib.sha256(MAP_RAW).hexdigest(),
          'status':'builder declaration only; not independent assessment'},
      'declared_locators':declared_locations(m)}

items=[]
for raw in K12['items']:
    id=raw['id'];destinations=[]
    checked={x['specialization']:x for x in raw['checked_destinations']}
    for m in MAP['knowledge'][id]:
        spec=m['specialization'];d=base_destination(m)
        if spec in checked:
            q=checked[spec]
            d.update({'status':'direct_read_assessment','level':q['proximity'],
              'judgment':raw['assessment'],'judgment_scope':'Joint assessment of the checked P01/P02 destinations; not a new destination-specific judgment.',
              'nuances_limits':raw['nuances_and_limits'],
              'foundation':'Complete source chapter and complete destination package read by audit_p01_p02; textual audit, not execution.',
              'readers':[{'analyst':'audit_p01_p02','role':'source and destination reader'}],
              'locators':[copy.deepcopy(q[k]) for k in ['core','constitution','questions']],
              'provenance':[provenance(K12REL,'items',id,'audit_p01_p02')],
              'original_destination_record':copy.deepcopy(q)})
        else:
            match=[g for g in groups if g['specialization']==spec and id in g['knowledge_ids']]
            if match:
                d.update({'status':'peer_group_corroboration','level':'corroboración agrupada de lectura; profundidad individual no desglosada',
                 'judgment':'\n'.join(g['literal_group_statement'] for g in match),
                 'judgment_scope':'Only the grouped statement is asserted; it has not been rewritten as an individual substantive assessment.',
                 'foundation':'Existing peer-destination-corroboration.json, attributed to the corresponding destination analyst.',
                 'readers':[{'analyst':g['analyst'],'role':'destination reader reported in grouped corroboration'} for g in match],
                 'locators':[l for g in match for l in g['locators']],
                 'group_corroborations':copy.deepcopy(match),
                 'provenance':[g['provenance'] for g in match]})
            else:
                d.update({'status':'declared_only_located','level':'localizado; sin evaluación independiente específica en los registros integrados',
                 'judgment':None,'foundation':'The original record locates this declared destination. No matching group corroboration was documented; the declaration is not promoted to judgment.',
                 'readers':[],'locators':[],'provenance':[provenance(K12REL,'items',id,'audit_p01_p02')]})
        destinations.append(d)
    items.append({'id':id,'title':raw['label'],'title_origin':'analyst label',
      'judgment':raw['assessment'],'nuances_limits':raw['nuances_and_limits'],
      'source':copy.deepcopy(raw['source']),'source_status':raw['source_read'],
      'preservation':copy.deepcopy(raw['preservation']),'availability':raw['availability'],
      'observed_use':raw['observed_use'],'blocking_loss_demonstrated':raw['blocking_loss_demonstrated'],
      'readers':[{'analyst':'audit_p01_p02','role':'primary source reviewer'}],
      'destinations':destinations,'provenance':[provenance(K12REL,'items',id,'audit_p01_p02')],
      'original_record':copy.deepcopy(raw)})

for raw in K34['elements']:
    id=raw['id'];destinations=[]
    byspec={d['specialization']:d for d in raw['destinations']}
    for m in MAP['knowledge'][id]:
        spec=m['specialization'];d=base_destination(m);q=byspec.get(spec)
        if q is None:
            d.update({'status':'declared_only_located','level':'localizado; destino no evaluado en registro original','judgment':None,'foundation':'Declared map only','readers':[],'locators':[]})
        elif 'corroboration' in q:
            c=q['corroboration'];who=actor(c['actor'])
            d.update({'status':'peer_destination_corroboration','level':c['incorporation_level'],
             'judgment':c['locators_and_judgment'],'foundation':q['audit_scope'],
             'readers':[{'analyst':who,'role':'destination reader reported by primary source reviewer'}],
             'locators':text_locations(c['locators_and_judgment'],spec),
             'reported_reference_text':c['locators_and_judgment'],
             'provenance':[provenance(K34REL,'elements',id,who)]})
        else:
            d.update({'status':'direct_read_assessment','level':'destino examinado directamente; profundidad descrita en juicio y matices',
             'judgment':raw['intellectual_judgment'],
             'judgment_scope':'Element-level independent judgment retained verbatim; source does not assign a separate depth label to this destination.',
             'foundation':q['audit_scope'],
             'readers':[{'analyst':'audit_p03_p04','role':'source and destination reader'}],
             'locators':[copy.deepcopy(l) for l in raw['direct_evidence'] if l['path'].startswith(SPEC_PATH[spec]+'/')],
             'provenance':[provenance(K34REL,'elements',id,'audit_p03_p04')]})
        if q is not None:d['original_destination_record']=copy.deepcopy(q)
        destinations.append(d)
    items.append({'id':id,'title':raw['title'],'title_origin':'analyst title',
      'judgment':raw['intellectual_judgment'],'nuances_limits':raw['nuance_and_losses'],
      'source':copy.deepcopy(raw['source']),'source_status':'complete source review reported in analyst coverage',
      'preservation':{'statement':raw['preservation'],'identity':copy.deepcopy(raw['source_identity_at_candidate'])},
      'availability':raw['availability'],'observed_use':raw['execution_use'],
      'blocking_loss_demonstrated':raw['blocking_loss_found'],
      'readers':[{'analyst':'audit_p03_p04','role':'primary source reviewer'}],
      'destinations':destinations,'provenance':[provenance(K34REL,'elements',id,'audit_p03_p04')],
      'original_record':copy.deepcopy(raw)})

for raw in K567['records']:
    id=raw['id'];destinations=[];byspec={d['specialization']:d for d in raw['destinos']}
    for m in MAP['knowledge'][id]:
        spec=m['specialization'];d=base_destination(m);q=byspec.get(spec)
        if q is None:
            d.update({'status':'declared_only_located','level':'localizado; destino no evaluado en registro original','judgment':None,'foundation':'Declared map only','readers':[],'locators':[]})
        else:
            who=actor(q['evaluador'])
            d.update({'status':'direct_read_assessment' if who=='audit_p05_p06_p07' else 'peer_destination_corroboration',
              'level':q['grado_de_incorporacion'],'judgment':q['evaluacion'],
              'foundation':q['base_de_evaluacion'],
              'readers':[{'analyst':who,'role':'destination reader' if who=='audit_p05_p06_p07' else 'destination reader reported by primary source reviewer'}],
              'locators':copy.deepcopy(q['localizadores']),
              'observed_use':q['eficacia_en_ejecucion'],
              'provenance':[provenance(K567REL,'records',id,who)],
              'original_destination_record':copy.deepcopy(q)})
        destinations.append(d)
    items.append({'id':id,'title':raw['relacion_intelectual_evaluada'],
      'title_origin':'Existing analyst relation used as audit title; no canonical title was supplied in this source record.',
      'judgment':raw['relacion_intelectual_evaluada'],'nuances_limits':raw['matices_y_limites_clave'],
      'source':copy.deepcopy(raw['fuente']),'source_status':'complete source review reported in analyst coverage',
      'preservation':{'statement':raw['dictamen_de_conservacion'],'identity':copy.deepcopy(raw['conservacion_canonica'])},
      'availability':'Source preserved; declared operative destinations and independent destination judgments retained separately.',
      'observed_use':raw['contraste_material'],
      'loss_statement':raw['perdida_demostrada'],'generative_potential':raw['potencial_generador'],
      'readers':[{'analyst':'audit_p05_p06_p07','role':'primary source reviewer'}],
      'destinations':destinations,'provenance':[provenance(K567REL,'records',id,'audit_p05_p06_p07')],
      'original_record':copy.deepcopy(raw)})

contracts=[]
for raw in C12['items']:
    id=raw['id'];m=MAP['contracts'][id]
    contracts.append({'id':id,'title':id,'title_origin':'stable clause identifier',
      'specialization':raw['specialization'],'judgment':raw['assessment'],'status':raw['status'],
      'nuances_limits':C12['beyond_count'],
      'original_locators':[copy.deepcopy(raw['original_contract'])],
      'candidate_locators':[copy.deepcopy(raw['implementation'])],
      'declared_mapping':copy.deepcopy(m),
      'readers':[{'analyst':'audit_p01_p02','role':'complete original contract and candidate package reader'}],
      'provenance':[provenance(C12REL,'items',id,'audit_p01_p02')],
      'original_record':copy.deepcopy(raw)})
for raw in C34['contracts']:
    id=raw['id'];m=MAP['contracts'][id]
    contracts.append({'id':id,'title':id,'title_origin':'stable clause identifier',
      'specialization':m['specialization'],'judgment':raw['rationale'],'status':raw['status'],
      'nuances_limits':'Mapped row and its reasoning retained; count alone does not establish all nuances of the original contract.',
      'original_locators':[copy.deepcopy(raw['source_evidence'])],
      'candidate_locators':[copy.deepcopy(raw['candidate_evidence'])],
      'declared_mapping':copy.deepcopy(m),
      'readers':[{'analyst':'audit_p03_p04','role':'original contract and candidate package reader'}],
      'provenance':[provenance(C34REL,'contracts',id,'audit_p03_p04')],
      'original_record':copy.deepcopy(raw)})
for raw in C567['clause_assessments']:
    id=raw['id'];m=MAP['contracts'][id]
    contracts.append({'id':id,'title':id,'title_origin':'stable clause identifier',
      'specialization':raw['specialization'],'judgment':raw['independent_assessment'],'status':raw['status'],
      'nuances_limits':C567['warning'],'blocking':raw['blocking'],
      'original_locators':copy.deepcopy(raw['original_locators']),
      'candidate_locators':copy.deepcopy(raw['candidate_locators']),
      'adaptation_locator':copy.deepcopy(raw['adaptation_locator']),
      'declared_mapping':copy.deepcopy(m),
      'readers':[{'analyst':'audit_p05_p06_p07','role':'original contract and candidate package reader'}],
      'provenance':[provenance(C567REL,'clause_assessments',id,'audit_p05_p06_p07')],
      'original_record':copy.deepcopy(raw)})

def sorted_key(id):
    if id.startswith('CE-F'):return (0,int(id[-2:]))
    if id.startswith('CE-A'):return (1,int(id[-2:]))
    if id.startswith('CE-J'):return (2,int(id[-2:]))
    if id.startswith('EN'):return (3,int(id[-2:]))
    return (4,id)

items.sort(key=lambda i:sorted_key(i['id']))
contracts.sort(key=lambda i:i['id'])
for clause in contracts:
    clause['declared_implementation_locator']=from_ref(clause['declared_mapping']['implementation'])
expected_knowledge={*(f'CE-F{i:02d}' for i in range(1,39)),*(f'CE-A{i:02d}' for i in range(1,11)),*(f'CE-J{i:02d}' for i in range(1,6)),*(f'EN{i:02d}' for i in range(1,9)),'ATLAS'}
assert len(expected_knowledge)==62
assert set(MAP['knowledge'])==expected_knowledge
assert len(items)==62 and len({i['id'] for i in items})==62
assert {i['id'] for i in items}==expected_knowledge
assert len(contracts)==54 and len({i['id'] for i in contracts})==54
assert {i['id'] for i in contracts}==set(MAP['contracts'])
original_knowledge={r['id']:r for r in K12['items']+K34['elements']+K567['records']}
original_contracts={r['id']:r for r in C12['items']+C34['contracts']+C567['clause_assessments']}
assert all(i['original_record']==original_knowledge[i['id']] for i in items)
assert all(i['original_record']==original_contracts[i['id']] for i in contracts)
for item in items:
    expected={d['specialization'] for d in MAP['knowledge'][item['id']]}
    got=[d['specialization'] for d in item['destinations']]
    assert len(got)==len(set(got)) and set(got)==expected,(item['id'],expected,got)
    for d in item['destinations']:
        assert d['status'] and d['level'] and d['foundation']
        if d['status']!='declared_only_located':assert d['readers']

def validate_locator(d,where):
    try:
        data=blob(d['path'],d['commit']);lines=data.decode('utf-8').splitlines()
        result={'path':d['path'],'commit':d['commit'],'line_count':len(lines),'location_in_normalized_record':where,'valid':True}
        if 'lines' in d:
            a,b=d['lines']
            if not isinstance(a,int) or not isinstance(b,int) or not 1<=a<=b<=len(lines):raise ValueError(f'Invalid range {d["lines"]}; file has {len(lines)} lines')
            result['lines']=d['lines']
        if d.get('anchor'):
            a=d['anchor']
            # Operative refs use explicit anchors. Fallback handles headings.
            found=any(f'id="{a}"' in line or f"id='{a}'" in line for line in lines)
            if not found:
                heading_ids=[]
                for line in lines:
                    if re.match(r'^#{1,6}\s',line):
                        h=re.sub(r'^#{1,6}\s+','',line).lower().strip()
                        h=re.sub(r'[^\w\- ]','',h)
                        heading_ids.append(h.replace(' ','-'))
                found=a in heading_ids
            if not found:raise ValueError('Missing anchor '+a)
            result['anchor']=a
        if 'json_selector' in d:
            obj=json.loads(data)
            for name,selector in re.findall(r'/([^/\[]+)(?:\[id=([^\]]+)\])?',d['json_selector']):
                obj=obj[name]
                if selector:obj=next(x for x in obj if x['id']==selector)
            result['json_selector']=d['json_selector']
        LOCATOR_RESULTS.append(result)
    except Exception as exc:
        ERRORS.append({'where':where,'locator':d,'error':str(exc)})

def walk(obj,where):
    if isinstance(obj,dict):
        if 'path' in obj and 'commit' in obj:validate_locator(obj,where)
        for k,v in obj.items():walk(v,where+'/'+k)
    elif isinstance(obj,list):
        for n,v in enumerate(obj):walk(v,where+f'/{n}')

knowledge_out={'schema':'valiris-independent-knowledge-normalized-v1','candidate_commit':CANDIDATE,
 'historical_commit':HISTORICAL,'normalizer':'audit_p01_p02','normalization_scope':'Schema integration and locator validation only. No source reinterpretation or new intellectual judgments.',
 'number_of_elements':len(items),'number_of_declared_destinations':sum(len(i['destinations']) for i in items),
 'expected_ids':sorted(expected_knowledge,key=sorted_key),
 'status_legend':{'direct_read_assessment':'Existing judgment by the analyst who read source/destination; level labels retained, not scored.',
   'peer_destination_corroboration':'Existing destination-specific report by another named analyst.',
   'peer_group_corroboration':'Existing grouped statement, with group members and original formulation retained; no invented individual depth.',
   'declared_only_located':'Declared destination exists; no independent destination-specific or matching grouped judgment in the integrated records.'},
 'limitations':['Correspondence is not observed causal use.','Preservation, availability, direct incorporation and nearby development remain distinct.','No material inspection or native execution is added by normalization.','Some free-text references retain their original wording; only unambiguous numeric references are parsed into validated locators.','Artistic source records supplied no separate title: their existing intellectual relation is retained as audit title.'],
 'source_documents':{rel:copy.deepcopy(DOCS[rel]) for rel in [K12REL,K34REL,K567REL,PEERREL]},
 'source_document_metadata':{K12REL:{k:v for k,v in K12.items() if k!='items'},K34REL:{k:v for k,v in K34.items() if k!='elements'},K567REL:{k:v for k,v in K567.items() if k!='records'},PEERREL:copy.deepcopy(PEER)},
 'items':items}
contract_out={'schema':'valiris-independent-contracts-normalized-v1','candidate_commit':CANDIDATE,
 'historical_commit':HISTORICAL,'normalizer':'audit_p01_p02','normalization_scope':'Schema integration and locator validation only; original contract/candidate locators and reasoning retained verbatim.',
 'number_of_clauses':len(contracts),'expected_ids':sorted(MAP['contracts']),
 'limitation':'The 54 correspondence rows are not treated as an exhaustive list of every nuance of the original contracts. Independent beyond-map reservations remain in analyst reports/findings.',
 'source_documents':{rel:copy.deepcopy(DOCS[rel]) for rel in [C12REL,C34REL,C567REL]},
 'source_document_metadata':{C12REL:{k:v for k,v in C12.items() if k!='items'},C34REL:{k:v for k,v in C34.items() if k!='contracts'},C567REL:{k:v for k,v in C567.items() if k!='clause_assessments'}},
 'items':contracts}
walk(knowledge_out,'knowledge');walk(contract_out,'contracts')

counts=Counter(d['status'] for i in items for d in i['destinations'])
validation={'candidate_commit':CANDIDATE,'historical_commit':HISTORICAL,
 'knowledge_expected':62,'knowledge_actual':len(items),'knowledge_ids_exact':True,
 'contracts_expected':54,'contracts_actual':len(contracts),'contract_ids_exact':True,
 'duplicates':0,'declared_destinations':264,'normalized_destinations':sum(counts.values()),
 'original_knowledge_records_preserved_exactly':62,'original_contract_records_preserved_exactly':54,
 'destinations_by_status':dict(counts),
 'destinations_without_independent_corroboration':[{'id':i['id'],'specialization':d['specialization']} for i in items for d in i['destinations'] if d['status']=='declared_only_located'],
 'group_reports_used':len(groups),'unique_pinned_files_inspected_for_locator_validation':len(BLOBS),
 'structured_locator_occurrences_valid':len(LOCATOR_RESULTS),'invalid_locators':ERRORS,
 'all_structured_locators_valid':not ERRORS,
 'validation_scope':'Existence at pinned commits, explicit anchor/heading existence, JSON selector resolution and line bounds. No new semantic review. Original records retained unchanged.',
 'locators':LOCATOR_RESULTS}
OUT.mkdir(exist_ok=True)
for name,obj in [('knowledge-normalized.json',knowledge_out),('contracts-normalized.json',contract_out),('normalization-validation.json',validation)]:
    (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in validation.items() if k!='locators'},ensure_ascii=False,indent=2))
if ERRORS:raise SystemExit(1)

from pathlib import Path
import json,hashlib,collections,subprocess
R=Path('/workspace/scratch/55235b97f453/audit-valiris-rc1');REPO=R.parent/'valiris-source'
p=R/'evidence/knowledge-normalized.json';d=json.loads(p.read_text()); updates=[]; problems=[]
for folder in ['p03-p04','p05-p06-p07']:
 src=R/f'analysts/{folder}/destination-supplement.json';v=json.loads(src.read_text());arr=v.get('records',v.get('items',v.get('assessments',[])))
 if not arr:
  print('keys',folder,list(v));raise ValueError('no supplement items')
 for x in arr:
  k=next(y for y in d['items'] if y['id']==x['id']);dst=next(y for y in k['destinations'] if y['specialization']==x['specialization'])
  if dst['status']=='peer_group_corroboration':dst['previous_group_corroboration']={key:dst[key] for key in ['status','level','judgment','judgment_scope','foundation','locators'] if key in dst}
  for loc in x['locators']:
   data=subprocess.check_output(['git','show',loc.get('commit',d['candidate_commit'])+':'+loc['path']],cwd=REPO).decode()
   if 'lines' in loc and not (1<=loc['lines'][0]<=loc['lines'][-1]<=len(data.splitlines())):problems.append(loc)
   if not loc.get('url'):
    loc['url']=f"https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/{loc.get('commit',d['candidate_commit'])}/{loc['path']}"
    if loc.get('lines'):loc['url']+=f"#L{loc['lines'][0]}-L{loc['lines'][-1]}"
  dst.update(status='individual_destination_review',level=x['level'],judgment=x['judgment'],judgment_scope='Individual judgment for this source–destination pair, completed after grouped corroboration.',foundation=x['foundation'],locators=x['locators'],supplement_record=x,supplement_provenance={'path':str(src.relative_to(R)),'sha256':hashlib.sha256(src.read_bytes()).hexdigest()})
  updates.append([x['id'],x['specialization']])
counts=collections.Counter(y['status'] for x in d['items'] for y in x['destinations'])
assert len(updates)==98 and len(set(tuple(x) for x in updates))==98 and not problems and not counts['peer_group_corroboration']
d['final_supplement_note']='Los 98 destinos inicialmente corroborados en grupo recibieron después juicios individuales de sus lectores. Se conserva el registro agrupado original y se separa la lectura de la fuente por otro analista.'
d['status_legend']['individual_destination_review']='Juicio específico del lector del destino, con fuente revisada por el analista asignado y fundamento atribuido.'
d['final_destination_status_counts']=dict(counts)
p.write_text(json.dumps(d,ensure_ascii=False,indent=2))
(R/'evidence/integration-validation-final.json').write_text(json.dumps({'updated_pairs':updates,'updated_count':98,'destinations_total':264,'final_status_counts':dict(counts),'invalid_locators':problems,'group_only_destinations_remaining':0,'note':'No new experiment or universal efficacy claim; source and destination reading attributions remain explicit.'},ensure_ascii=False,indent=2))
print(dict(counts))

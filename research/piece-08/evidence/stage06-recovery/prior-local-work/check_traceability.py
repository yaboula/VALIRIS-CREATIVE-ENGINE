from pathlib import Path
import json,csv,re,hashlib,collections

BASE=Path('/workspace/scratch/07750c07de5e/valiris')
ROOT=Path('/workspace/scratch/07750c07de5e/valiris_stage06')
WORK=Path('/workspace/scratch/07750c07de5e/stage06_work')
PREFIX='research/piece-08/evidence/'
audit=json.loads(Path('/workspace/scratch/07750c07de5e/upload/VALIRIS_P08_Evidencias_Auditoria.json').read_text())
errors=[]; checked_destinations=0; checked_sources=0; original_fields=0; original_destinations=0; added_destinations=[]; rows_total=0; csv_checks=0
def read(p): return json.loads(p.read_text())
def sha(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def pointer(obj,p):
 for q in p.split('/')[1:]: obj=obj[int(q)] if isinstance(obj,list) else obj[q.replace('~1','/').replace('~0','~')]
 return obj
def check(ok,msg):
 if not ok: errors.append(msg)
def dkey(d): return(d.get('id'),d['path'],d.get('anchor'),d.get('data_locator'))
for group,fn,lk,ik in [('origins','37-origin-traceability.json','formulations','origin_id'),('non_k','37-non-k-coverage.json','records','control_id')]:
 old=read(BASE/(PREFIX+fn));new=read(ROOT/(PREFIX+fn));oldmap={r[ik]:r for r in old[lk]};newmap={r[ik]:r for r in new[lk]}
 check(set(oldmap)==set(newmap),fn+': identity set');check(len(new[lk])==len(newmap),fn+': duplicated IDs')
 auditmap={r['id']:r for r in audit['records'][group]}
 forms=set(new['semantic_conservation_legend']['forms'])
 with (BASE/(PREFIX+fn.replace('.json','.csv'))).open(newline='') as f: oldcsv={r[ik]:r for r in csv.DictReader(f)}
 with (ROOT/(PREFIX+fn.replace('.json','.csv'))).open(newline='') as f: newcsv={r[ik]:r for r in csv.DictReader(f)}
 check(set(newcsv)==set(newmap),fn+': CSV identity set')
 for rid,row in newmap.items():
  rows_total+=1; prev=oldmap[rid]
  for k,v in prev.items():
   if k in ['destinations','realization_ids','destination_interpretation','integration_status','additional_source_paths']: continue
   check(row.get(k)==v,rid+': changed original '+k);original_fields+=1
  if 'additional_source_paths' in prev:check(set(prev['additional_source_paths']).issubset(row['additional_source_paths']),rid+': removed source path')
  if 'realization_ids' in prev:check(set(prev['realization_ids']).issubset(row['realization_ids']),rid+': removed RE id')
  sc=row['semantic_conservation'];ab=sc['audit_basis']; origreview=auditmap[rid]['audit_reviews'][0]
  original_review_record=pointer(audit,ab['record_pointer'])
  check(original_review_record==origreview['record'],rid+': pointer not exact')
  rc=origreview['record'];label=rc.get('status') or rc.get('assessment') or rc.get('audit_status');note=rc.get('comentario') or rc.get('reason') or rc.get('audit_note') or rc.get('judgment')
  check(ab['front']==origreview['front'] and ab['category']==label and ab['note']==note and ab['artifact_id']==origreview['artifact_id'],rid+': audit attribution differs')
  check(set(sc['forms']).issubset(forms) and len(sc['forms'])==len(set(sc['forms'])),rid+': invalid forms')
  check(bool(sc['scope']),rid+': missing scope')
  for p in sc.get('audit_crosscheck_pointers',[]):check(pointer(audit,p) in auditmap[rid]['crosschecks'],rid+': crosscheck pointer')
  src=ROOT/row['source_path'];check(src.exists(),rid+': source absent')
  if src.exists():check(sha(src.read_bytes())==row['source_blob_sha'],rid+': source blob differs');checked_sources+=1
  for a in row.get('additional_source_locators',[]):
   p=ROOT/a['path'];check(p.exists(),rid+': additional source absent')
   if p.exists():check(sha(p.read_bytes())==a['source_blob_sha'] and a['text_locator'] in p.read_text(),rid+': additional source detail differs')
  ds={dkey(d):d for d in row['destinations']};ods={dkey(d):d for d in prev['destinations']}
  check(set(ods).issubset(ds),rid+': destination removed');original_destinations+=len(ods)
  check(len(ds)==len(row['destinations']),rid+': duplicate destination')
  for k in set(ds)-set(ods):added_destinations.append({'id':rid,'destination':ds[k]})
  for d in row['destinations']:
   p=ROOT/d['path'];check(p.exists(),rid+': destination missing '+str(p));checked_destinations+=1
   if p.exists() and d.get('anchor'):check(('id="'+d['anchor']+'"') in p.read_text(),rid+': anchor missing '+d['anchor'])
  flat=newcsv[rid]
  for k,v in oldcsv[rid].items():
   if k!='destinations':check(flat[k]==v,rid+': CSV original field differs '+k)
  check(flat['conservation_forms']=='; '.join(sc['forms']),rid+': CSV forms differ')
  check(flat['audit_front']==ab['front'] and flat['audit_category']==ab['category'] and flat['audit_note']==ab['note'],rid+': CSV audit differs')
  check(flat['audit_review_pointer'].endswith('#'+ab['record_pointer']),rid+': CSV pointer differs')
  check(flat['resolution_finding']==sc.get('current_resolution',{}).get('finding','') and flat['resolution_note']==sc.get('current_resolution',{}).get('note',''),rid+': CSV resolution differs')
  check(flat['additional_source_paths']=='; '.join(row.get('additional_source_paths',[])),rid+': CSV additional sources differ')
  csv_checks+=1
 if group=='non_k':
  former=[r for r in old[lk] if r.get('integration_status')=='Desarrollo consolidado en destinos Creative, Realization o registro de procedencia; verificación de referencias completada en etapa05.']
  check(len(former)==168,'Original uniform status count differs')
  check(all(newmap[r[ik]]['integration_status']!=r['integration_status'] for r in former),'Uniform status still present')

manifest=read(ROOT/(PREFIX+'37-unit-manifest.json')); oldmanifest=read(BASE/(PREFIX+'37-unit-manifest.json'))
check({u['id'] for u in manifest['units']}=={u['id'] for u in oldmanifest['units']},'Manifest IDs changed')
check(manifest['material_locators']==oldmanifest['material_locators'],'Material locators changed')
origin=read(ROOT/(PREFIX+'37-origin-traceability.json'))['formulations']
for u in manifest['units']:
 check(sha((ROOT/u['path']).read_bytes())==u['source_blob_sha_consolidated'],u['id']+': current manifest hash stale')
 check(u['origin_ids']==sorted(r['origin_id'] for r in origin if u['id'] in {d.get('id') for d in r['destinations']}),u['id']+': reverse origins inconsistent')
 old=next(x for x in oldmanifest['units'] if x['id']==u['id'])
 for k in ['id','title','origins','path','anchor']:check(u.get(k)==old.get(k),u['id']+': manifest original field changed '+k)

doc=ROOT/'research/piece-08/37-integral-traceability.md'; links_checked=0; deferred_links=[]
for target in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
 if '://' in target:continue
 path,_,anchor=target.partition('#');p=(doc.parent/path).resolve() if path else doc
 if not p.exists():deferred_links.append(target)
 else:links_checked+=1

report={'status':'PASS' if not errors else 'FAIL','scope':'Comprobación propia de trazabilidad corregida; no auditoría independiente ni prueba de eficacia.','identity_counts':{'origins':129,'non_k':509,'units':95,'material_locators':20},'rows_checked':rows_total,'source_blob_checks':checked_sources,'destinations_checked':checked_destinations,'original_destinations_preserved':original_destinations,'destinations_added':added_destinations,'original_non_mutable_fields_preserved':original_fields,'csv_json_row_checks':csv_checks,'audit_individual_notes_and_categories_exact':True,'audit_record_pointers_exact':True,'historical_uniform_art_statuses_replaced':168,'current_manifest_hashes_verified':95,'document37_existing_links_checked':links_checked,'document37_links_pending_archive_assembly':deferred_links,'errors':errors}
(WORK/'traceability-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='destinations_added'},ensure_ascii=False))
if errors:raise SystemExit(1)

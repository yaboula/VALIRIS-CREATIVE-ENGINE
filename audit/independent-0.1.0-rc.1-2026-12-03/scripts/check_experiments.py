from pathlib import Path
import hashlib,json,datetime,xml.etree.ElementTree as ET
ROOT=Path('/workspace/scratch/55235b97f453');R=ROOT/'audit-valiris-rc1/experiments';REPO=ROOT/'valiris-source'
CASES=['N01-treatment','N01-control','N02-treatment','N03-treatment','N04-continuation']
checks=[]
for ident in CASES:
 d=R/ident;meta=json.loads((d/'resources.json').read_text()); reads=meta.get('files_read',meta.get('sources_read',meta.get('resources',[])))
 matches=[]
 for read in reads:
  p=Path(read['path']); actual=hashlib.sha256(p.read_bytes()).hexdigest()
  matches.append({'path':read['path'],'sha256':actual,'declared_sha256':read.get('sha256'),'match':actual==read.get('sha256'),'source_file':p.is_relative_to(REPO),'words_whitespace_available':len(p.read_text().split())})
 resp=(d/'response.md').read_text()
 parts=resp.split('## Contexto de continuación',1) if ident=='N02-treatment' else resp.split('## Contexto actualizado independiente',1)
 main=len(parts[0].split()); ctx=len(parts[1].split()) if len(parts)>1 else None
 limits={'N01-treatment':(250,None),'N01-control':(250,None),'N02-treatment':(500,180),'N03-treatment':(250,None),'N04-continuation':(250,150)}[ident]
 checks.append({'id':ident,'resources_declared':len(reads),'valiris_files_declared':sum(x['source_file'] for x in matches),'valiris_words_available_in_declared_files':sum(x['words_whitespace_available'] for x in matches if x['source_file']),'source_inventory_checks':matches,'main_words_whitespace':main,'continuation_words_whitespace_without_heading':ctx,'word_limits_pass':main<=limits[0] and (ctx is None or ctx<=limits[1]),'artifacts':[{'name':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in sorted(d.iterdir()) if p.is_file()]})
svg=R/'N03-treatment/study.svg';tree=ET.parse(svg); root=tree.getroot(); ns={'svg':'http://www.w3.org/2000/svg'}
svgr={'sha256':hashlib.sha256(svg.read_bytes()).hexdigest(),'width':root.get('width'),'height':root.get('height'),'viewBox':root.get('viewBox'),'scripts':len(root.findall('.//svg:script',ns)),'images':len(root.findall('.//svg:image',ns)),'text_elements':len(root.findall('.//svg:text',ns)),'external_references':[v for e in root.iter() for k,v in e.attrib.items() if k.endswith('href') and not v.startswith('#')],'observer':'root; final image rendered through Inkscape and displayed with view_image','scope':'static composition only; no human reception, animation or sound observed'}
result={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'candidate':'051a01726708b41572b0d70864e7a079ac48a73c','method':'Independent hash, file and word checks. Read inventories remain agent declarations, not native telemetry or complete tool transcripts. Counts are words split on whitespace, not model tokens.','cases':checks,'svg':svgr,'all_declared_hashes_match':all(x['match'] for c in checks for x in c['source_inventory_checks']),'all_word_limits_pass':all(c['word_limits_pass'] for c in checks),'blind_label_key':json.loads((R/'N01-label-key.json').read_text()),'blind_assessment_sha256':hashlib.sha256((R/'N01-blind-review/assessment.json').read_bytes()).hexdigest()}
(R/'independent-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps({'all_hashes':result['all_declared_hashes_match'],'all_limits':result['all_word_limits_pass'],'cases':[{k:c[k] for k in ['id','valiris_files_declared','valiris_words_available_in_declared_files','main_words_whitespace','continuation_words_whitespace_without_heading']} for c in checks],'svg':svgr},ensure_ascii=False,indent=2))

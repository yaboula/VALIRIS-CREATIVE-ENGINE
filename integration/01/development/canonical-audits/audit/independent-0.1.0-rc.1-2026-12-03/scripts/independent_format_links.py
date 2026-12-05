from pathlib import Path
import re, json, hashlib, unicodedata
from urllib.parse import urlparse, unquote
import yaml
ROOT=Path('/workspace/scratch/55235b97f453')
OUT=ROOT/'audit-valiris-rc1/technical'
checks=[]
for base,kind in [(ROOT/'valiris-source','repository'),(OUT/'portable-f9-a','distribution-f9'),(OUT/'portable-final','distribution-final')]:
 manifest=json.loads((base/'collection/manifest.json').read_text())
 packages=[]
 for x in manifest['specializations']:
  p=base/'.agents/skills'/x['name']/'SKILL.md'
  s=p.read_text(); fm=yaml.safe_load(s.split('---',2)[1]); name=fm.get('name',''); desc=fm.get('description','')
  packages.append({'id':x['id'],'path':str(p.relative_to(base)), 'name':name,'description_characters':len(desc),'name_matches_directory':name==p.parent.name,'valid_name':bool(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name)) and len(name)<=64,'valid_description':isinstance(desc,str) and 1<=len(desc)<=1024,'canonical_bytes_identical':p.read_bytes()==(base/x['path']/'SKILL.md').read_bytes()})
 files=sorted((base/'.agents').rglob('*.md'))
 # Path.rglob does not follow directory symlinks. Enumerate declared discovery surfaces explicitly.
 if kind=='repository':
  files=[]
  for x in manifest['specializations']: files+=sorted((base/'.agents/skills'/x['name']).rglob('*.md'))
  files+=sorted((base/'collection/shared').rglob('*.md'))
 files += [base/'AGENTS.md',base/'COLLECTION.md']
 links=[]; issues=[]
 for p in files:
  text=p.read_text()
  # This is an independent scan of inline Markdown links; no constructor parser imported.
  for m in re.finditer(r'!?\[[^\]\n]+\]\(([^\s)]+)(?:\s+"[^"]*")?\)',text):
   dest=m.group(1).strip('<>'); u=urlparse(dest)
   if u.scheme or dest.startswith('//'): continue
   q=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve()
   item={'from':str(p.relative_to(base)), 'line':text[:m.start()].count('\n')+1,'target':dest,'exists':q.exists(),'within_distribution':q.is_relative_to(base.resolve())}
   if not q.exists() or not item['within_distribution']: issues.append(item)
   if q.is_file() and q.suffix=='.md' and u.fragment:
    seen={}; anchors=set()
    for line in q.read_text().splitlines():
     h=re.match(r'^#{1,6}\s+(.+?)\s*#*$',line)
     if not h: continue
     slug=re.sub(r'[^\w\-\s]','',h.group(1).lower()).replace(' ','-')
     count=seen.get(slug,0);seen[slug]=count+1
     anchors.add(slug if count==0 else f'{slug}-{count}')
    frag=unquote(u.fragment)
    item['anchor_found']=frag in anchors or bool(re.search(r'(?:id|name)=["\']'+re.escape(frag)+r'["\']',q.read_text()))
    if not item['anchor_found']: issues.append(item)
   links.append(item)
 checks.append({'surface':kind,'operative_markdown_scanned':len(files),'local_inline_links':len(links),'packages':packages,'issues':issues,'passed':not issues and all(all(p[k] for k in ['name_matches_directory','valid_name','valid_description','canonical_bytes_identical']) for p in packages),'links':links})
data={'method':'Independent YAML parse and inline Markdown path/anchor scan from actual discovery locations. Does not verify native loading, all Markdown syntax variants or remote links.','checks':checks}
(OUT/'format-and-references-independent.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
for c in checks: print(c['surface'],c['operative_markdown_scanned'],c['local_inline_links'],c['passed'],c['issues'][:4])

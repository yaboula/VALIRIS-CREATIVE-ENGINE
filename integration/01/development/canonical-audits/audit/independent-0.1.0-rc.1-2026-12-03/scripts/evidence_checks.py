from pathlib import Path
import subprocess, json, hashlib, collections, re, os, sys

B=Path('/workspace/scratch/55235b97f453');R=B/'valiris-source';A=B/'audit-valiris-rc1';T=A/'technical'
H='051a01726708b41572b0d70864e7a079ac48a73c';OLD='76252b573e9bfaf1bdc7df9cb57b7d5c55080048'
def sha(b):return hashlib.sha256(b).hexdigest()
def gitfile(rev,p):return subprocess.check_output(['git','show',rev+':'+p],cwd=R)
versions=[]
for name in ['first-seven-run-manifest.json','E08-run-manifest.json']:
    d=json.loads((R/'collection/evidence/exercises'/name).read_text());items=[]
    for row in d['core_files']:
        path=row['path'];current=sha((R/path).read_bytes());old=sha(gitfile(OLD,path))
        items.append({'path':path,'declared_sha256':row['sha256'],'matches_final':current==row['sha256'],'matches_first_core':old==row['sha256'],'final_sha256':current,'first_core_sha256':old})
    artifacts=d.get('artifacts',[])+[x for c in d.get('cases',[]) for x in c['artifacts']]
    artifact_check=[dict(x,matches_final=sha((R/x['path']).read_bytes())==x['sha256']) for x in artifacts]
    versions.append({'manifest':name,'core_files':items,'artifact_checks':artifact_check,'first_core_commit':OLD,'candidate_commit':H,'nonfinal_core_files':[x['path'] for x in items if not x['matches_final']],'unresolved_core_identity':[x['path'] for x in items if not x['matches_final'] and not x['matches_first_core']],'artifact_mismatches':[x['path'] for x in artifact_check if not x['matches_final']]})
(T/'exercise-version-identity.json').write_text(json.dumps(versions,ensure_ascii=False,indent=2))
print('EXERCISE VERSIONS',json.dumps([{k:v for k,v in x.items() if k not in ['core_files','artifact_checks']} for x in versions],ensure_ascii=False,indent=2))

portable=T/'portable-f9-a';manifest=json.loads((portable/'DISTRIBUTION.json').read_text());counts=collections.defaultdict(lambda:{'files':0,'bytes':0});large=[]
for x in manifest['files']:
    p=portable/x['path'];size=p.stat().st_size;prefix=x['path'].split('/')[0]
    counts[prefix]['files']+=1;counts[prefix]['bytes']+=size;large.append({'path':x['path'],'bytes':size})
skills=[]
for s in json.loads((R/'collection/manifest.json').read_text())['specializations']:
    row={'id':s['id']}
    for path in ['SKILL.md','references/constitution.md','references/questions.md']:
        raw=(R/s['path']/path).read_bytes();row[path]={'words_whitespace':len(raw.decode().split()),'bytes':len(raw),'lines':len(raw.decode().splitlines())}
    skills.append(row)
sizes={'distribution':dict(counts),'top_15_files':sorted(large,key=lambda x:x['bytes'],reverse=True)[:15],'skill_sizes':skills,'orientation_bytes':(R/'AGENTS.md').stat().st_size,'no_automatic_full_repository_loading_inferred':True}
(T/'size-and-context.json').write_text(json.dumps(sizes,ensure_ascii=False,indent=2));print('SIZES',json.dumps(sizes,ensure_ascii=False,indent=2))

env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1');clone=T/'source-final';results=[]
for id,dest in [('source-root',clone),('source-child',clone/'rejected-output'),('source-ancestor',T),('nonempty',T/'protected-existing')]:
    if id=='nonempty':dest.mkdir(exist_ok=True);(dest/'sentinel.txt').write_text('existing user work - must remain intact\n')
    p=subprocess.run([sys.executable,str(clone/'collection/scripts/build.py'),'--out',str(dest)],cwd=clone,capture_output=True,text=True,env=env)
    results.append({'id':id,'exit_code':p.returncode,'expected_rejection':p.returncode!=0,'error_excerpt':p.stderr.splitlines()[-1:]})
results.append({'id':'nonempty-preserved','passed':(T/'protected-existing/sentinel.txt').read_text()=='existing user work - must remain intact\n'})
results.append({'id':'source-clean-after-rejections','passed':not subprocess.check_output(['git','status','--porcelain'],cwd=clone).strip()})
# A distinct isolated fixture exercises protection of existing project instructions.
fixture=T/'exposure-protection-fixture'
if not fixture.exists():
    (fixture/'collection').mkdir(parents=True)
    shutil=__import__('shutil');shutil.copytree(clone/'collection/skills',fixture/'collection/skills');shutil.copytree(clone/'collection/shared',fixture/'collection/shared');shutil.copy2(clone/'collection/manifest.json',fixture/'collection/manifest.json')
(fixture/'AGENTS.md').write_text('# Existing project\nKeep this independent instruction.\n')
p=subprocess.run([sys.executable,str(clone/'collection/scripts/expose.py'),'--root',str(fixture)],capture_output=True,text=True,env=env)
results.append({'id':'foreign-AGENTS-protected','passed':p.returncode!=0 and (fixture/'AGENTS.md').read_text()=='# Existing project\nKeep this independent instruction.\n' and not (fixture/'.agents').exists(),'exit_code':p.returncode,'error_excerpt':p.stderr.splitlines()[-1:]})
(T/'safe-boundaries-independent.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print('BOUNDARIES',json.dumps(results,ensure_ascii=False,indent=2))

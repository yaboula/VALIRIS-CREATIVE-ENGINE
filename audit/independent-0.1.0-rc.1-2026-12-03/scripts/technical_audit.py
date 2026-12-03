from pathlib import Path
import subprocess, json, os, hashlib, shutil, datetime, re, sys

BASE=Path('/workspace/scratch/55235b97f453')
SRC=BASE/'valiris-source'
AUD=BASE/'audit-valiris-rc1'
OUT=AUD/'technical'
env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
FINAL='051a01726708b41572b0d70864e7a079ac48a73c'
DIST='f9a5406748bad880c566748ef107b8a462698e54'
BASELINE='70fe95900ea593422c5dcc67c5260bb52b0a1c91'
checks=[]
def sha(b): return hashlib.sha256(b).hexdigest()
def run(name,cmd,cwd=SRC,timeout=60):
    p=subprocess.run(cmd,cwd=cwd,env=env,text=True,capture_output=True,timeout=timeout)
    result={'id':name,'command':cmd,'cwd':str(cwd),'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    (OUT/(name+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print(name,p.returncode,p.stdout[-1200:],flush=True)
    return p
def git(*args): return subprocess.check_output(['git',*args],cwd=SRC)
def add(id,passed,**data):checks.append({'id':id,'passed':passed,**data})

baseline=json.loads((SRC/'collection/evidence/source-baseline.json').read_text())
tree=git('ls-tree','-r','--name-only',BASELINE).decode().splitlines()
rows=[]
for path in tree:
    b=git('show',f'{BASELINE}:{path}')
    f=git('show',f'{FINAL}:{path}')
    declared=next((x for x in baseline['files'] if x['path']==path),None)
    rows.append({'path':path,'baseline_sha256':sha(b),'final_sha256':sha(f),'equal':b==f,'manifest_matches':bool(declared and declared['sha256']==sha(b))})
(OUT/'historical-identity.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
add('T01-historical-independent',len(tree)==417 and len(baseline['files'])==417 and all(x['equal'] and x['manifest_matches'] for x in rows),count=len(tree),missing_in_manifest=sorted(set(tree)-{x['path'] for x in baseline['files']}))
changed=git('diff','--name-only',DIST,FINAL).decode().splitlines()
operative=[p for p in git('ls-tree','-r','--name-only',FINAL).decode().splitlines() if p.startswith(('collection/skills/','collection/shared/','collection/scripts/','.agents/')) or p in ['AGENTS.md','collection/manifest.json','collection/requirements-verification.txt']]
add('T02-final-versus-distributed',not set(changed)&set(operative),changed=changed,operative_files=len(operative),operative_changed=sorted(set(changed)&set(operative)))
run('T03-constructor-validator-source',[sys.executable,str(SRC/'collection/scripts/validate.py'),'--root',str(SRC),'--report',str(OUT/'validation-source.json'),'--correspondence',str(OUT/'regenerated-correspondence.json')])
add('T03-correspondence-regeneration',json.loads((OUT/'regenerated-correspondence.json').read_text())==json.loads((SRC/'collection/evidence/operative-correspondence.json').read_text()))

for revision,label in [(DIST,'f9'),(FINAL,'final')]:
    clone=OUT/('source-'+label)
    if not clone.exists():
        run('clone-'+label,['git','clone','--shared','--no-checkout',str(SRC),str(clone)],cwd=BASE)
        run('checkout-'+label,['git','checkout','--detach',revision],cwd=clone)
    targets=['portable-'+label+'-a','portable-'+label+'-b'] if label=='f9' else ['portable-final']
    for dest in targets:
        target=OUT/dest
        if not target.exists():run('build-'+dest,[sys.executable,str(clone/'collection/scripts/build.py'),'--out',str(target)],cwd=clone)
        run('validate-'+dest,[sys.executable,str(target/'collection/scripts/validate.py'),'--root',str(target),'--report',str(OUT/('validation-'+dest+'.json'))],cwd=OUT)
        manifest=json.loads((target/'DISTRIBUTION.json').read_text())
        actual={str(p.relative_to(target)) for p in target.rglob('*') if p.is_file()}
        registered={x['path'] for x in manifest['files']}
        issues=[]
        for item in manifest['files']:
            path=target/item['path'];source=clone/item['source']
            if sha(path.read_bytes())!=item['sha256']:issues.append({'path':item['path'],'kind':'hash'})
            if item['path']!='AGENTS.md' and path.read_bytes()!=source.read_bytes():issues.append({'path':item['path'],'kind':'source-identity'})
        add('T04-'+dest,not issues and actual==registered|{'DISTRIBUTION.json'} and len(registered)==len(manifest['files']),files=len(registered),actual_files=len(actual),bytes=sum((target/x).stat().st_size for x in registered),issues=issues,missing=sorted(registered-actual),unregistered=sorted(actual-registered-{'DISTRIBUTION.json'}),symlinks=[str(p.relative_to(target)) for p in target.rglob('*') if p.is_symlink()],manifest_sha256=sha((target/'DISTRIBUTION.json').read_bytes()))

m1=(OUT/'portable-f9-a/DISTRIBUTION.json').read_bytes();m2=(OUT/'portable-f9-b/DISTRIBUTION.json').read_bytes()
tested=(SRC/'collection/evidence/tested-distribution-manifest.json').read_bytes()
add('T05-reproducible-f9',m1==m2,byte_identical_manifests=m1==m2,recorded_manifest_byte_identical=m1==tested,computed_sha256=sha(m1),recorded_sha256=sha(tested))
add('T06-source-clean',not git('status','--porcelain').strip(),git_status=git('status','--porcelain').decode())
(OUT/'independent-checks.json').write_text(json.dumps({'date_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks},ensure_ascii=False,indent=2))
print(json.dumps(checks,ensure_ascii=False,indent=2))

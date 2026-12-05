#!/usr/bin/env python3
"""Verify operational/development profiles against final source bytes and extracted archives."""
from __future__ import annotations

import argparse
import hashlib
import json
import stat
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
MISSION = HERE.parents[1]
ROOT = MISSION.parents[1]
sys.path.insert(0,str(MISSION/'scripts'))
import build as development
from common import read_json
from verify_distribution import verify
from materialize_archive import confined_path, inspect_archive

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def inspect_profile(root, kind, archive=None):
    root=Path(root).resolve()
    result={'profile':kind,'root':str(root),'checks':[],'errors':[]}
    def check(name,good,detail=None):
        result['checks'].append({'name':name,'passed':bool(good),'detail':detail})
        if not good:result['errors'].append(name)
    integrity=verify(root)
    result['integrity']=integrity
    check('Standalone manifest, protected blobs/modes and complete Markdown closure',integrity['status']=='PASS',integrity['errors'])
    manifest=read_json(root/'DISTRIBUTION.json')
    entries={entry['path']:entry for entry in manifest['files']}
    selected=[]
    for name,entry in entries.items():
        source=ROOT/entry.get('source','')
        if entry['kind']=='byte-identical-source':
            good=source.is_file() and sha(source)==entry['sha256'] and source.read_bytes()==(root/name).read_bytes()
            check('Current canonical bytes: '+name,good)
            if good:selected.append(name)
    for relative in ('cases/claros/app.js','cases/claros/index.html','cases/claros/style.css','cases/claros/persistence.js','cases/claros/persistence.css','cases/pulso/app.js','cases/pulso/index.html','cases/pulso/style.css','cases/pulso/domain.mjs','cases/pulso/initial-state.js'):
        name='realization-engine/mission-02/'+relative
        check('Final application source included: '+relative,name in selected)
    specs=read_json(MISSION/'manifest.json')['specializations']
    actual=read_json(root/'realization-engine/mission-02/manifest.json')
    check('Current collection version preserved',actual['version']==read_json(MISSION/'manifest.json')['version'],actual['version'])
    check('Five declared specializations preserved',actual['specializations']==specs and len(specs)==5)
    check('Twelve proximal reference files preserved',len(list((root/'realization-engine/mission-02/skills').glob('*/references/*.md')))==12)
    check('Six full applied Mission 1 chapters preserved',len(list((root/'realization-engine/knowledge').glob('*.md')))==6)
    check('All 42 historical identities preserved',read_json(root/'realization-engine/mission-02/evidence/heritage-correspondence.json')==read_json(MISSION/'evidence/heritage-correspondence.json') and len(read_json(root/'realization-engine/mission-02/evidence/heritage-correspondence.json')['units'])==42)
    for label,script,args in [('catalog','catalog.py',[]),('structure','validate.py',['--no-preservation'])]:
        command=[sys.executable,str(root/'realization-engine/mission-02/scripts'/script),*args]
        completed=subprocess.run(command,cwd=root,capture_output=True,text=True)
        try:payload=json.loads(completed.stdout)
        except ValueError:payload={'stdout':completed.stdout,'stderr':completed.stderr}
        result[label]={'exit_code':completed.returncode,'result':payload}
        check(label+' executes from standalone extracted profile',completed.returncode==0,payload.get('errors'))
    if kind=='operational':
        profile=read_json(root/'realization-engine/mission-02/OPERATIONAL-PROFILE.json')
        result['selection']=profile
        check('Operational manifest projection identifies current source manifest',actual['source_manifest_sha256']==sha(MISSION/'manifest.json'))
        check('No intellectual links redirected to network',profile['policy']['links_redirected_to_network'] is False)
        check('No independent exercise incorporated as a candidate case',not any('/linterna/' in name or '/claros-refinement/' in name for name in entries))
        check('No execution matrix from RC2 included',not any('/instruments/verification-' in name or '/instruments/auditor-replay-' in name for name in entries))
        check('No M3 archive pulled into operational profile',not any('audit-m3' in name.lower() or 'valiris_m3_expediente' in name.lower() for name in entries))
        result['generated_administrative_entries']=[entry for entry in entries.values() if entry['kind'] in ('operational-manifest-projection','generated-operational-navigation','generated-operational-selection-receipt','generated-operational-start')]
    else:
        split=[inspect_archive(confined_path(MISSION,name),MISSION) for name in read_json(MISSION/'manifest.json').get('materialized_archives',[])]
        outputs={confined_path(MISSION,entry['output']).resolve() for entry in split}
        expected=[p.relative_to(ROOT).as_posix() for p in MISSION.rglob('*') if p.is_file() and not development.excluded(p,outputs)]
        missing=sorted(set(expected)-set(selected))
        check('Complete current development source and evidence inventory included',not missing,missing)
    if archive:
        archive=Path(archive).resolve()
        with zipfile.ZipFile(archive) as bundle:
            members=bundle.infolist();names=[entry.filename for entry in members]
            unsafe=[name for name in names if PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts or '\\' in name]
            check('Archive contains unique confined paths',not unsafe and len(names)==len(set(names)),unsafe)
            check('Archive CRC passes',bundle.testzip() is None)
            wanted=set(entries)|{'DISTRIBUTION.json'}
            check('Archive inventory equals extracted profile',set(names)==wanted,{'missing':sorted(wanted-set(names)),'extra':sorted(set(names)-wanted)})
            mismatches=[name for name in names if bundle.read(name)!=(root/name).read_bytes()]
            check('Archive bytes equal extracted validated profile',not mismatches,mismatches)
            mode_mismatches=[entry.filename for entry in members if ((entry.external_attr>>16)&0o111)!=((root/entry.filename).stat().st_mode&0o111)]
            check('Archive executable modes equal extracted profile',not mode_mismatches,mode_mismatches)
        result['archive']={'path':str(archive),'bytes':archive.stat().st_size,'sha256':sha(archive),'entries':len(names)}
    result['canonical_source_files_compared']=len(selected)
    result['status']='PASS' if not result['errors'] else 'FAIL'
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--operational',type=Path,required=True)
    parser.add_argument('--development',type=Path)
    parser.add_argument('--operational-zip',type=Path)
    parser.add_argument('--development-zip',type=Path)
    parser.add_argument('--report',type=Path)
    args=parser.parse_args()
    results=[inspect_profile(args.operational,'operational',args.operational_zip)]
    if args.development:results.append(inspect_profile(args.development,'development',args.development_zip))
    report={'schemaVersion':1,'kind':'final-source-and-profile-integrity','status':'PASS' if all(x['status']=='PASS' for x in results) else 'FAIL','profiles':results,'scope':'Every included canonical source compared to current bytes; complete protected history, intellectual coverage, local links/anchors, catalog/structure, archive bytes/CRC/modes. No application behavior, native activation or efficacy claim.'}
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'status':report['status'],'profiles':[{'profile':x['profile'],'status':x['status'],'checks':len(x['checks']),'errors':x['errors'],'archive':x.get('archive')} for x in results]},ensure_ascii=False,indent=2))
    raise SystemExit(0 if report['status']=='PASS' else 1)

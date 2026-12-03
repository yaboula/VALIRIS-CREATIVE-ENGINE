#!/usr/bin/env python3
"""Build a complete portable workspace, with preserved deep resources and native discovery copies."""
from __future__ import annotations
import argparse, os, re, shutil, subprocess, zipfile
from pathlib import Path
from common import MISSION, ROOT, LINK, links, read_json, sha256, write_json

EXCLUDE={'dist','node_modules','__pycache__','.pytest_cache','releases'}

def local_dependencies(path):
    if path.suffix not in ('.md','.html'):return []
    found=[]
    for file,_,_ in links(path.read_text(encoding='utf-8')):
        if not file:continue
        candidate=(path.parent/file).resolve()
        try:candidate.relative_to(ROOT)
        except ValueError:continue
        if candidate.is_file():found.append(candidate)
        elif candidate.is_dir():
            for name in ('README.md','00-index.md','index.html'):
                if (candidate/name).is_file():found.append(candidate/name)
    return found

def rebase(text,source,dest,skill_source=None,skill_dest=None):
    def replace(match):
        raw=match.group(1) or match.group(2)
        if re.match(r'[a-zA-Z][\w+.-]*:',raw) or raw.startswith(('#','//')):return match.group()
        target,sep,anchor=raw.partition('#')
        absolute=(ROOT/source.parent/target).resolve()
        try:relative=absolute.relative_to(ROOT)
        except ValueError:return match.group()
        if skill_source and relative.is_relative_to(skill_source):relative=skill_dest/relative.relative_to(skill_source)
        changed=os.path.relpath(relative,dest.parent).replace(os.sep,'/')+(sep+anchor if sep else '')
        return match.group().replace('('+raw+')','('+changed+')')
    return LINK.sub(replace,text)

def build(output,archive=None):
    output=Path(output).resolve()
    if output==ROOT or output in ROOT.parents or output==MISSION:raise ValueError('Unsafe output directory')
    if output.exists() and any(output.iterdir()):raise FileExistsError('Output must be absent or empty; existing work is not overwritten')
    seeds={p.resolve() for p in MISSION.rglob('*') if p.is_file() and not any(part in EXCLUDE for part in p.relative_to(MISSION).parts) and p.suffix not in ('.pyc','.log')}
    pending=list(seeds);selected=set()
    while pending:
        p=pending.pop()
        if p in selected:continue
        selected.add(p)
        pending.extend(x for x in local_dependencies(p) if x not in selected)
    files=[]
    for p in sorted(selected):
        relative=p.relative_to(ROOT);dest=output/relative;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
        files.append({'path':relative.as_posix(),'source':relative.as_posix(),'sha256':sha256(dest),'kind':'byte-identical-source'})
    manifest=read_json(MISSION/'manifest.json')
    for spec in manifest['specializations']:
        canonical=(MISSION/spec['path']).relative_to(ROOT);exposed=Path('.agents/skills')/spec['name']
        for src in (ROOT/canonical).rglob('*'):
            if not src.is_file():continue
            original=src.relative_to(ROOT);relative=exposed/src.relative_to(ROOT/canonical);dest=output/relative;dest.parent.mkdir(parents=True,exist_ok=True)
            if src.suffix=='.md':dest.write_text(rebase(src.read_text(),original,relative,canonical,exposed),encoding='utf-8')
            else:shutil.copy2(src,dest)
            files.append({'path':relative.as_posix(),'source':original.as_posix(),'sha256':sha256(dest),'kind':'native-discovery-copy-rebased-links'})
    source=(MISSION/'shared/orientation.md').relative_to(ROOT)
    (output/'AGENTS.md').write_text('<!-- Generated Realization orientation; historical instruction files are source material, not reactivated workflows. -->\n\n'+rebase((ROOT/source).read_text(),source,Path('AGENTS.md')),encoding='utf-8')
    files.append({'path':'AGENTS.md','source':source.as_posix(),'sha256':sha256(output/'AGENTS.md'),'kind':'orientation-rebased-links'})
    entry='realization-engine/mission-02/README.md'
    (output/'START.md').write_text(f'# VALIRIS Realization Engine\n\nLeer [{entry}]({entry}) y la orientación AGENTS.md. Las cinco entradas nativas están en `.agents/skills/`; son copias generadas con enlaces rebasados al soporte completo. Conservar este espacio completo. No se ha instalado nada en una cuenta personal.\n\nPara catálogo explícito: `python3 realization-engine/mission-02/scripts/catalog.py`. Para comprobar integridad: `python3 realization-engine/mission-02/scripts/validate.py --no-preservation`.\n',encoding='utf-8')
    files.append({'path':'START.md','sha256':sha256(output/'START.md'),'kind':'generated-start'})
    try:head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    except Exception:head=None
    result={'kind':'complete-portable-workspace','version':manifest['version'],'source_base':manifest['base_commit'],'source_git_head_at_build':head,'content_authority':'individual SHA256 entries, including uncommitted source state if present','no_personal_installation':True,'native_discovery_is_not_execution_or_quality':True,'historical_files_copied':sum(not x['path'].startswith('realization-engine/mission-02/') and x['kind']=='byte-identical-source' for x in files),'files':files}
    write_json(output/'DISTRIBUTION.json',result)
    if archive:
        archive=Path(archive).resolve();archive.parent.mkdir(parents=True,exist_ok=True)
        if archive.exists():raise FileExistsError('Archive already exists')
        with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for p in sorted(output.rglob('*')):
                if not p.is_file():continue
                info=zipfile.ZipInfo(p.relative_to(output).as_posix(),date_time=(2026,12,3,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=(p.stat().st_mode & 0xFFFF)<<16
                z.writestr(info,p.read_bytes())
    return {'output':str(output),'files':len(files),'native_entries':len(manifest['specializations']),'historical_files_copied':result['historical_files_copied'],'bytes':sum((output/f['path']).stat().st_size for f in files),'archive':str(archive) if archive else None,'archive_sha256':sha256(archive) if archive else None}

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--zip',type=Path);args=ap.parse_args()
    import json;print(json.dumps(build(args.out,args.zip),ensure_ascii=False,indent=2))

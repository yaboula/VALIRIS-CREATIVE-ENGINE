#!/usr/bin/env python3
"""Validate authored resources and preserved history; not artistic certification."""
from __future__ import annotations
import argparse, re, stat
from pathlib import Path
from common import MISSION, ROOT, anchors, frontmatter, git_blob, links, read_json, write_json

def validate(mission=MISSION, preserve=True):
    mission=Path(mission).resolve();root=mission.parents[1]
    manifest=read_json(mission/'manifest.json'); errors=[]; counts={'skills':0,'local_links':0,'protected_files':0}
    specs=manifest['specializations']
    if len(specs)!=5:errors.append('Expected five specializations')
    for spec in specs:
        folder=mission/spec['path']
        try:
            data,body=frontmatter(folder/'SKILL.md')
            if data['name']!=spec['name'] or folder.name!=spec['name']:errors.append(f'Name mismatch: {folder}')
            if not re.fullmatch(r'[a-z0-9-]{1,64}',data['name']):errors.append(f'Invalid name: {data["name"]}')
            if len(body.splitlines())>500:errors.append(f'Entry exceeds 500 lines: {folder}')
            if 'TODO' in body or '[INSERT' in body:errors.append(f'Unfinished entry: {folder}')
            metadata=(folder/'agents/openai.yaml').read_text()
            if '$'+data['name'] not in metadata:errors.append(f'Metadata prompt lacks name: {folder}')
            if not any((folder/'references').glob('*.md')):errors.append(f'No proximal resources: {folder}')
            counts['skills']+=1
        except Exception as exc:errors.append(str(exc))
    for p in mission.rglob('*.md'):
        relative=p.relative_to(mission)
        if any(part in ('dist','node_modules','releases','before','__pycache__') for part in relative.parts):continue
        for file,anchor,target in links(p.read_text()):
            counts['local_links']+=1
            dest=(p.parent/file).resolve() if file else p
            if not dest.exists():errors.append(f'Broken link: {relative} -> {target}');continue
            if anchor and dest.is_file() and dest.suffix=='.md' and anchor not in anchors(dest.read_text()):
                errors.append(f'Broken anchor: {relative} -> {target}')
    if preserve:
        base=read_json(mission/'evidence/source-baseline.json')
        for item in base['files']:
            p=root/item['path']
            if not p.exists() and not p.is_symlink():errors.append(f'Missing protected: {item["path"]}');continue
            if git_blob(p)!=item['sha']:errors.append(f'Changed protected: {item["path"]}')
            current='120000' if p.is_symlink() else ('100755' if p.stat().st_mode & stat.S_IXUSR else '100644')
            if current!=item['mode']:errors.append(f'Changed protected mode: {item["path"]}')
            counts['protected_files']+=1
    correspondence=mission/'evidence/heritage-correspondence.json'
    if correspondence.exists():
        units=read_json(correspondence)['units'];counts['heritage_units']=len(units)
        if len(units)!=42 or len({u['id'] for u in units})!=42:errors.append('Heritage correspondence is not 42 distinct units')
        for unit in units:
            for dest in unit['constitutive_resources']:
                if not (mission/dest).is_file():errors.append(f'Missing correspondence resource: {unit["id"]}: {dest}')
    return {'status':'PASS' if not errors else 'FAIL','counts':counts,'errors':errors,'scope':'Authored metadata, resource paths, anchors, correspondence destinations and byte/mode preservation. Does not assess artistic excellence, runtime behaviour or human accessibility.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--mission',type=Path,default=MISSION);ap.add_argument('--no-preservation',action='store_true');ap.add_argument('--report',type=Path)
    args=ap.parse_args();result=validate(args.mission,not args.no_preservation)
    if args.report:write_json(args.report,result)
    import json;print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result['status']=='PASS' else 1)

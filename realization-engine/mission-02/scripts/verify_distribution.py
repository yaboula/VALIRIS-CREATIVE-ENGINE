#!/usr/bin/env python3
"""Verify archive contents and generated discovery resources, without invoking an agent."""
import argparse,json
from pathlib import Path
from common import anchors,frontmatter,links,read_json,sha256,write_json

def verify(root):
    root=Path(root).resolve();manifest=read_json(root/'DISTRIBUTION.json');errors=[];checked=0
    for entry in manifest['files']:
        p=root/entry['path']
        if not p.is_file():errors.append(f'Missing file: {entry["path"]}')
        elif sha256(p)!=entry['sha256']:errors.append(f'Hash mismatch: {entry["path"]}')
    entries=list((root/'.agents/skills').glob('*/SKILL.md'))
    if len(entries)!=5:errors.append(f'Expected five discovery entries; found {len(entries)}')
    resources=[root/'AGENTS.md']+list((root/'.agents/skills').rglob('*.md'))
    for p in resources:
        if p.name=='SKILL.md':
            try:frontmatter(p)
            except Exception as exc:errors.append(str(exc))
        for file,anchor,target in links(p.read_text()):
            dest=(p.parent/file).resolve() if file else p;checked+=1
            if not dest.is_relative_to(root):errors.append(f'Resource escapes bundle: {p.relative_to(root)} -> {target}')
            elif not dest.exists():errors.append(f'Broken discovery link: {p.relative_to(root)} -> {target}')
            elif anchor and dest.is_file() and dest.suffix=='.md' and anchor not in anchors(dest.read_text()):errors.append(f'Broken anchor: {p.relative_to(root)} -> {target}')
    return {'status':'PASS' if not errors else 'FAIL','hashed_files':len(manifest['files']),'native_entries':len(entries),'checked_discovery_links':checked,'errors':errors,'scope':'File integrity and complete local resource resolution. Does not demonstrate native host discovery or intellectual contribution.'}

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('root',type=Path);ap.add_argument('--report',type=Path);args=ap.parse_args();result=verify(args.root)
    if args.report:write_json(args.report,result)
    print(json.dumps(result,ensure_ascii=False,indent=2));raise SystemExit(0 if result['status']=='PASS' else 1)

#!/usr/bin/env python3
"""Explicit discovery and reading for hosts without native Agent Skills discovery."""
import argparse,json
from common import MISSION,frontmatter,read_json,sha256

def catalog():
    items=[]
    for spec in read_json(MISSION/'manifest.json')['specializations']:
        path=MISSION/spec['path']/'SKILL.md';meta,_=frontmatter(path)
        items.append({**meta,'path':str(path),'sha256':sha256(path)})
    return items

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--read',metavar='SKILL_NAME');ap.add_argument('--find',metavar='TEXT');args=ap.parse_args();items=catalog()
    if args.read:
        selected=[x for x in items if x['name']==args.read]
        if not selected:raise SystemExit('Unknown skill; use catalog.py to list exact names.')
        from pathlib import Path
        print(Path(selected[0]['path']).read_text())
    else:
        if args.find:items=[x for x in items if args.find.lower() in (x['name']+' '+x['description']).lower()]
        print(json.dumps({'mode':'explicit-file-discovery','does_not_invoke_an_agent':True,'skills':items},ensure_ascii=False,indent=2))

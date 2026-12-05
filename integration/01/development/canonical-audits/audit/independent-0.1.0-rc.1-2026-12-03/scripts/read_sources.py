import argparse, datetime, hashlib, json, subprocess
from pathlib import Path

BASE = Path('/workspace/scratch/55235b97f453')
REPO = BASE / 'valiris-source'
AUDIT = BASE / 'audit-valiris-rc1'
p = argparse.ArgumentParser()
p.add_argument('paths', nargs='+')
p.add_argument('--revision', default='051a01726708b41572b0d70864e7a079ac48a73c')
p.add_argument('--start', type=int, default=1)
p.add_argument('--end', type=int)
p.add_argument('--reader', default='root')
args = p.parse_args()
events = []
for path in args.paths:
    raw = subprocess.check_output(['git', 'show', f'{args.revision}:{path}'], cwd=REPO)
    lines = raw.decode().splitlines()
    end = min(args.end or len(lines), len(lines))
    print(f'\nFILE {path} @ {args.revision} L{args.start}-L{end} / {len(lines)}')
    for i in range(args.start-1, end): print(f'{i+1:4}: {lines[i]}')
    events.append({'path':path,'revision':args.revision,'start_line':args.start,'end_line':end,'total_lines':len(lines),'sha256':hashlib.sha256(raw).hexdigest(),'reader':args.reader,'coverage':'full_text' if args.start==1 and end==len(lines) else 'partial_text','at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
with (AUDIT/'evidence/read-events-root.jsonl').open('a') as f:
    for event in events: f.write(json.dumps(event,ensure_ascii=False)+'\n')

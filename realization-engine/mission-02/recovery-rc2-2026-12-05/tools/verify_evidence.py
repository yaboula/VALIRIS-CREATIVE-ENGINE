#!/usr/bin/env python3
"""Verify the immutable selected evidence; does not execute application tests."""
from pathlib import Path, PurePosixPath
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
manifest = json.loads((ROOT / 'EVIDENCE_SELECTION.json').read_text())
errors = []
seen = set()
for entry in manifest['files']:
    relative = PurePosixPath(entry['path'])
    if relative.is_absolute() or '..' in relative.parts or entry['path'] in seen:
        errors.append({'path': entry['path'], 'error': 'Unsafe or duplicate path'})
        continue
    seen.add(entry['path'])
    path = ROOT.joinpath(*relative.parts)
    if not path.is_file() or path.is_symlink():
        errors.append({'path': entry['path'], 'error': 'Missing regular evidence file'})
        continue
    content = path.read_bytes()
    if len(content) != entry['bytes'] or hashlib.sha256(content).hexdigest() != entry['sha256']:
        errors.append({'path': entry['path'], 'error': 'Size or SHA-256 mismatch'})
result = {'status': 'PASS' if not errors else 'FAIL', 'checked_files': len(seen), 'errors': errors,
          'scope': 'Selected bytes only; does not execute apps, validate publication or replace auditor judgement.'}
print(json.dumps(result, ensure_ascii=False, indent=2))
raise SystemExit(bool(errors))

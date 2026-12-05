#!/usr/bin/env python3
"""Losslessly concatenate verified recovery backup parts; no network or Git writes."""
from pathlib import Path
import argparse
import hashlib
import json

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('manifest', type=Path)
args = parser.parse_args()
manifest = args.manifest.resolve()
root = manifest.parent
data = json.loads(manifest.read_text())

def local_name(value):
    if not isinstance(value, str) or value in ('', '.', '..') or Path(value).name != value or '/' in value or '\\' in value:
        raise ValueError('Only a local basename is allowed')
    path = root / value
    if path.is_symlink():
        raise ValueError('Symlink backup paths are not accepted')
    return path

def identity(path):
    digest = hashlib.sha256()
    size = 0
    with path.open('rb') as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
            size += len(chunk)
    return size, digest.hexdigest()

parts = []
for part in data['parts']:
    path = local_name(part['name'])
    if identity(path) != (part['size'], part['sha256']):
        raise ValueError('Part size or SHA-256 mismatch: ' + part['name'])
    parts.append(path)
output = local_name(data['original_name'])
expected = (data['size'], data['sha256'])
if output.exists():
    if identity(output) != expected:
        raise FileExistsError('Refusing to overwrite a different existing file')
else:
    with output.open('xb') as destination:
        for path in parts:
            with path.open('rb') as stream:
                while chunk := stream.read(1024 * 1024):
                    destination.write(chunk)
    if identity(output) != expected:
        raise ValueError('Combined size or SHA-256 mismatch; output is not verified')
print(json.dumps({'status': 'PASS', 'file': str(output), 'bytes': expected[0], 'sha256': expected[1]}))

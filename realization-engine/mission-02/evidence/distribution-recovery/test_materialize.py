#!/usr/bin/env python3
"""Focused, new checks for lossless archive transport; no application reruns."""
from __future__ import annotations
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
MISSION = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / 'materialization-01'
OUT.mkdir(exist_ok=False)
TEMP = Path(tempfile.mkdtemp(prefix='valiris-archive-materialization-'))
TEST = TEMP / 'mission-02'
TEST.mkdir()
INDEX = 'evidence/claros/main-journey-trace.parts.json'
source_index = json.loads((MISSION / INDEX).read_text())
files = ['scripts/materialize_archive.py', INDEX, *(part['path'] for part in source_index['parts'])]
report = {'status': 'running', 'kind': 'new-local-materialization-test', 'started_at': datetime.now(timezone.utc).isoformat(),
          'temporary_mission': str(TEST), 'source_mission': str(MISSION), 'checks': [], 'commands': []}


def sha(path):
    value = hashlib.sha256()
    with path.open('rb') as stream:
        while data := stream.read(1024 * 1024):
            value.update(data)
    return value.hexdigest()


def save():
    (OUT / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')


def check(name, **detail):
    report['checks'].append({'name': name, 'status': 'PASS', **detail})
    save()


def run(label, expected):
    args = [sys.executable, 'scripts/materialize_archive.py', INDEX]
    process = subprocess.run(args, cwd=TEST, text=True, capture_output=True)
    (OUT / (label + '.log')).write_text(process.stdout + process.stderr)
    report['commands'].append({'label': label, 'args': args, 'cwd': str(TEST), 'exit_code': process.returncode})
    assert process.returncode == expected, label + ': ' + process.stdout + process.stderr
    return json.loads(process.stdout)


try:
    original = MISSION / source_index['output']
    original_sha = sha(original)
    assert original_sha == source_index['sha256']
    report['source_archive'] = {'path': str(original), 'bytes': original.stat().st_size, 'sha256': original_sha}
    report['source_files'] = {name: {'bytes': (MISSION / name).stat().st_size, 'sha256': sha(MISSION / name)} for name in files}
    for name in files:
        target = TEST / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MISSION / name, target)
    assert not TEST.is_relative_to(MISSION)
    destination = TEST / source_index['output']
    assert not destination.exists()
    created = run('create-exact-archive', 0)
    assert created['status'] == 'created' and sha(destination) == original_sha
    assert destination.stat().st_size == source_index['bytes']
    check('Reassembly outside source root creates the exact original bytes after checking both parts and total', result=created)

    identity = (destination.stat().st_ino, destination.stat().st_mtime_ns)
    again = run('identical-output', 0)
    assert again['status'] == 'already-present-identical'
    assert identity == (destination.stat().st_ino, destination.stat().st_mtime_ns)
    check('An identical existing output is verified and left untouched', result=again)

    destination.unlink()
    sentinel = b'Existing different file: preserve this exact sentinel.\n'
    destination.write_bytes(sentinel)
    rejected = run('reject-different-output', 1)
    assert destination.read_bytes() == sentinel and 'Refusing to overwrite' in rejected['error']
    check('A different existing output is refused without modification', result=rejected)
    destination.unlink()

    part = TEST / source_index['parts'][0]['path']
    with part.open('r+b') as stream:
        byte = stream.read(1)
        stream.seek(0)
        stream.write(bytes([byte[0] ^ 1]))
    rejected = run('reject-corrupt-part', 1)
    assert not destination.exists() and 'Part SHA256/size mismatch' in rejected['error']
    assert not list(destination.parent.glob('.' + destination.name + '.tmp-*'))
    shutil.copy2(MISSION / source_index['parts'][0]['path'], part)
    check('Corrupt part rejected before publication; temporary output cleaned up', result=rejected)

    index_path = TEST / INDEX
    index_bytes = index_path.read_bytes()
    changed = json.loads(index_bytes)
    changed['parts'].reverse()
    index_path.write_text(json.dumps(changed))
    rejected = run('reject-wrong-concatenation', 1)
    assert not destination.exists() and 'Reassembled archive SHA256/size mismatch' in rejected['error']
    index_path.write_bytes(index_bytes)
    check('Valid individual parts in the wrong order fail the total SHA256', result=rejected)

    guards = []
    for label, output in [('parent-output', '../escaped.zip'), ('absolute-output', str(TEMP / 'escaped.zip'))]:
        changed = json.loads(index_bytes)
        changed['output'] = output
        index_path.write_text(json.dumps(changed))
        result = run('reject-' + label, 1)
        assert 'Unsafe archive path' in result['error'] and not (TEMP / 'escaped.zip').exists()
        guards.append(result)
    changed = json.loads(index_bytes)
    changed['parts'][0]['path'] = '../outside.part'
    index_path.write_text(json.dumps(changed))
    result = run('reject-parent-part', 1)
    assert 'Unsafe archive path' in result['error']
    guards.append(result)
    index_path.write_bytes(index_bytes)
    part.unlink()
    part.symlink_to(MISSION / source_index['parts'][0]['path'])
    result = run('reject-symlink-part', 1)
    assert 'Symlink archive path' in result['error']
    guards.append(result)
    part.unlink()
    shutil.copy2(MISSION / source_index['parts'][0]['path'], part)
    check('Parent, absolute and symlink escapes are rejected for output and part paths', results=guards)

    sys.path.insert(0, str(MISSION / 'scripts'))
    from materialize_archive import inspect_archive
    from build import excluded
    inspected = inspect_archive(index_path, TEST)
    assert inspected['output_present'] is False and inspected['sha256'] == original_sha
    outputs = {MISSION / source_index['output']}
    assert excluded(MISSION / source_index['output'], outputs)
    assert not excluded(MISSION / INDEX, outputs)
    assert all(not excluded(MISSION / part['path'], outputs) for part in source_index['parts'])
    check('Read-only inspection verifies optional unmaterialized output; builder selects parts/index and omits only the duplicate ZIP', inspection=inspected)
    assert sha(original) == original_sha
    assert all(sha(MISSION / name) == item['sha256'] for name, item in report['source_files'].items())
    report['original_archive_unchanged'] = True
    report['status'] = 'PASS'
except Exception as error:
    report['status'] = 'FAIL'
    report['failure'] = repr(error)
finally:
    report['completed_at'] = datetime.now(timezone.utc).isoformat()
    report['evidence_sha256'] = {p.name: sha(p) for p in OUT.iterdir() if p.is_file() and p.name != 'results.json'}
    save()
    print(json.dumps({'status': report['status'], 'checks': len(report['checks']), 'evidence': str(OUT), 'failure': report.get('failure')}, ensure_ascii=False, indent=2))
    if report['status'] != 'PASS':
        raise SystemExit(1)

#!/usr/bin/env python3
"""Verify an extracted reduced closure dossier; optionally compare its frozen checkout or restore selected M3 inputs."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

sys.dont_write_bytecode = True
MANIFEST = 'CLOSURE-MANIFEST.json'
sha = lambda data: hashlib.sha256(data).hexdigest()
blob = lambda data: hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def confined(name):
    p = PurePosixPath(name)
    if not name or p.is_absolute() or '..' in p.parts or '\\' in name or '\n' in name or '\r' in name or str(p) != name:
        raise ValueError('Unsafe relative path: ' + repr(name))
    return name


def verify(root, archive=None, checkout=None):
    root = Path(root).resolve()
    checks, errors = [], []
    def check(name, passed, detail=None):
        checks.append({'name': name, 'passed': bool(passed), 'detail': detail})
        if not passed:
            errors.append(name)
    manifest_path = root / MANIFEST
    manifest = json.loads(manifest_path.read_bytes())
    check('Explicit dossier profile and execution limit', manifest.get('profile') == 'focused-independent-closure-dossier' and
          manifest.get('complete_runtime_distribution') is False and manifest.get('complete_development_dossier') is False)
    records = manifest['files']
    names = [confined(x['path']) for x in records]
    check('Unique member paths, excluding self-hashing manifest', len(names) == len(set(names)) and MANIFEST not in names)
    expected = set(names) | {MANIFEST}
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    check('Exact extracted inventory', actual == expected, {'missing': sorted(expected - actual), 'extra': sorted(actual - expected)})
    content = {}
    for item in records:
        p = root / item['path']
        good = p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(root)
        check('Confined regular file: ' + item['path'], good)
        if not good:
            continue
        data = p.read_bytes(); content[item['path']] = data
        check('Bytes and SHA-256: ' + item['path'], len(data) == item['bytes'] and sha(data) == item['sha256'])
        if item.get('git_blob'):
            check('Original Git blob: ' + item['path'], blob(data) == item['git_blob'])
        if os.name == 'posix':
            check('Executable mode: ' + item['path'], bool(p.stat().st_mode & 0o111) == bool(int(item['mode'], 8) & 0o111))
        if item.get('markdown_archived_as_text'):
            check('Original Markdown remains textual, unmodified navigation', item['path'].lower().endswith('.md.txt'))
    # Only generated Markdown is active navigation. Historical documents are exact .md.txt copies.
    for name in sorted(n for n in names if n.lower().endswith('.md')):
        text = content.get(name, b'').decode('utf-8')
        for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', text):
            parts = urlsplit(target)
            if parts.scheme or parts.netloc:
                continue
            candidate = (root / name).parent / unquote(parts.path)
            check('Generated navigation: ' + name + ' -> ' + target, not parts.fragment and candidate.is_file() and candidate.resolve().is_relative_to(root))
    check('All archive originals identify the same omitted M3 archive',
          all(x.get('archive_sha256') == manifest['audit']['archive_sha256'] for x in records if x['kind'] == 'independent-audit-original'))
    check('Selected M3 member count', sum(x['kind'] == 'independent-audit-original' for x in records) == manifest['audit']['selected_members'])
    if checkout:
        checkout = Path(checkout).resolve()
        revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=checkout, text=True).strip()
        check('Checkout is the exact frozen source commit', revision == manifest['source_commit'], revision)
        for item in records:
            if item.get('source_label') != 'RC2':
                continue
            source = checkout / confined(item['source_path'])
            check('Checkout bytes: ' + item['source_path'], source.is_file() and not source.is_symlink() and sha(source.read_bytes()) == item['sha256'])
    archive_record = None
    if archive:
        archive = Path(archive).resolve()
        with zipfile.ZipFile(archive) as package:
            entries = package.infolist(); archived = [confined(x.filename) for x in entries]
            check('ZIP unique complete inventory', len(archived) == len(set(archived)) and set(archived) == expected)
            check('ZIP CRC', package.testzip() is None)
            by_name = {x['path']: x for x in records}
            for entry in entries:
                p = root / entry.filename
                check('ZIP bytes: ' + entry.filename, p.is_file() and package.read(entry) == p.read_bytes())
                mode = int(by_name[entry.filename]['mode'], 8) if entry.filename in by_name else 0o644
                check('ZIP executable mode: ' + entry.filename, bool((entry.external_attr >> 16) & 0o111) == bool(mode & 0o111))
        archive_record = {'path': str(archive), 'bytes': archive.stat().st_size, 'sha256': sha(archive.read_bytes())}
    return {'schemaVersion': 1, 'profile': manifest['profile'], 'status': 'PASS' if not errors else 'FAIL',
            'source_commit': manifest['source_commit'], 'manifest_sha256': sha(manifest_path.read_bytes()),
            'checked_members': len(records), 'check_count': len(checks), 'errors': errors, 'checks': checks,
            'archive': archive_record, 'scope': 'Package identity and generated navigation only. No application replay, native activation or efficacy claim.'}


def materialize_audit(root, output):
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.exists() or output == root or output.is_relative_to(root):
        raise ValueError('Use a new audit input directory outside the dossier.')
    manifest = json.loads((root / MANIFEST).read_bytes())
    originals = [x for x in manifest['files'] if x['kind'] == 'independent-audit-original']
    names = [confined(x['archive_entry']) for x in originals]
    if len(names) != len(set(names)):
        raise ValueError('Duplicate original audit paths.')
    output.mkdir(parents=True, exist_ok=False)
    for item in originals:
        data = (root / item['path']).read_bytes()
        if sha(data) != item['sha256']:
            raise ValueError('Original changed after verification: ' + item['path'])
        p = output / item['archive_entry']; p.parent.mkdir(parents=True, exist_ok=True)
        with p.open('xb') as stream:
            stream.write(data)
    return {'root': str(output), 'members': len(originals), 'complete_audit': False,
            'scope': 'Exact selected inputs, including original Markdown names required by hash-reading scripts. Not a navigable or complete M3 distribution.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--zip', dest='archive', type=Path)
    parser.add_argument('--checkout', type=Path)
    parser.add_argument('--materialize-audit', type=Path)
    parser.add_argument('--report', type=Path, help='New external report; not written into the checked dossier.')
    args = parser.parse_args()
    try:
        result = verify(args.root, args.archive, args.checkout)
        if args.materialize_audit and result['status'] == 'PASS':
            result['audit_inputs'] = materialize_audit(args.root, args.materialize_audit)
        if args.report:
            report = args.report.resolve()
            if report.exists() or report.is_relative_to(args.root.resolve()):
                raise ValueError('Use a new report path outside the checked dossier.')
            report.parent.mkdir(parents=True, exist_ok=True)
            with report.open('x') as stream:
                json.dump(result, stream, ensure_ascii=False, indent=2); stream.write('\n')
        print(json.dumps({k: v for k, v in result.items() if k != 'checks'}, ensure_ascii=False, indent=2))
        raise SystemExit(0 if result['status'] == 'PASS' else 1)
    except Exception as error:
        print(json.dumps({'status': 'FAIL', 'error': type(error).__name__, 'message': str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(1)

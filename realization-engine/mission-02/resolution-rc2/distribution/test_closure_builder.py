#!/usr/bin/env python3
"""Bounded packaging guards and integrity countercases; temporary synthetic bytes, no final RC2 package."""
from __future__ import annotations

import json
import stat
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
import build_closure as builder
import verify_closure as checker

checks = []


def check(name, passed):
    checks.append({'name': name, 'passed': bool(passed)})
    if not passed:
        raise AssertionError(name)


def rejects(name, action):
    try:
        action()
    except (ValueError, KeyError):
        check(name, True)
    else:
        check(name, False)


with tempfile.TemporaryDirectory(prefix='valiris-closure-fixture-') as temporary:
    temp = Path(temporary)
    check('Fresh external output paths accepted', builder.check_outputs(temp / 'new', temp / 'new.zip', temp / 'receipt.json')[0] == temp / 'new')
    (temp / 'occupied').mkdir()
    rejects('Existing output rejected', lambda: builder.check_outputs(temp / 'occupied', temp / 'new.zip', None))
    rejects('ZIP within dossier rejected', lambda: builder.check_outputs(temp / 'new', temp / 'new/archive.zip', None))
    rejects('Receipt within dossier rejected', lambda: builder.check_outputs(temp / 'new', temp / 'new.zip', temp / 'new/report.json'))
    rejects('Source repository destination rejected', lambda: builder.check_outputs(builder.ROOT / 'never-created', temp / 'new.zip', None))
    rejects('Traversal member rejected', lambda: builder.archived_name('../outside.md'))
    check('Markdown mapping changes filename only', builder.archived_name('context/original.md') == 'context/original.md.txt')

    root = temp / 'synthetic'; root.mkdir()
    originals = {'README.md': b'# Synthetic dossier\n\n[Original](audit-original/VALIRIS_M3/reports/example.md.txt)\n',
                 'audit-original/VALIRIS_M3/reports/example.md.txt': b'# Exact original\n\n[Historical omitted link](not-in-this-subset.md)\n'}
    records = []
    for name, data in originals.items():
        p = root / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data); p.chmod(0o644)
        is_audit = name.startswith('audit-original/')
        entry = {'path': name, 'bytes': len(data), 'sha256': builder.sha(data), 'mode': '100644',
                 'kind': 'independent-audit-original' if is_audit else 'generated-navigation'}
        if is_audit:
            entry.update(archive_entry='VALIRIS_M3/reports/example.md', archive_sha256='fixture-archive', markdown_archived_as_text=True)
        records.append(entry)
    manifest = {'profile': 'focused-independent-closure-dossier', 'source_commit': 'synthetic-fixture-only',
                'complete_runtime_distribution': False, 'complete_development_dossier': False,
                'audit': {'archive_sha256': 'fixture-archive', 'selected_members': 1}, 'files': records}
    (root / checker.MANIFEST).write_bytes(builder.encode_json(manifest))
    check('Exact text originals with historical links do not create active broken navigation', checker.verify(root)['status'] == 'PASS')
    bad = root / records[1]['path']; saved = bad.read_bytes(); bad.write_bytes(saved + b'altered')
    check('Byte tampering detected', checker.verify(root)['status'] == 'FAIL'); bad.write_bytes(saved)
    extra = root / 'unexpected.txt'; extra.write_text('fixture')
    check('Unexpected member detected', checker.verify(root)['status'] == 'FAIL'); extra.unlink()
    readme = root / 'README.md'; saved = readme.read_bytes(); readme.write_text('[Missing](missing.txt)\n')
    check('Generated broken navigation detected', any(x.startswith('Generated navigation:') for x in checker.verify(root)['errors']))
    readme.write_bytes(saved)
    archive = temp / 'synthetic-fixture.zip'
    with zipfile.ZipFile(archive, 'x') as out:
        for p in sorted(x for x in root.rglob('*') if x.is_file()):
            info = zipfile.ZipInfo(p.relative_to(root).as_posix()); info.external_attr = (stat.S_IFREG | 0o644) << 16
            out.writestr(info, p.read_bytes())
    check('Synthetic ZIP bytes inventory CRC and modes verified', checker.verify(root, archive)['status'] == 'PASS')
    restored = temp / 'selected-audit'
    result = checker.materialize_audit(root, restored)
    check('Selected audit restores exact original names and bytes', result['complete_audit'] is False and
          (restored / 'VALIRIS_M3/reports/example.md').read_bytes() == originals[records[1]['path']])
    rejects('Existing audit input destination rejected', lambda: checker.materialize_audit(root, restored))
    result = subprocess.run([sys.executable, str(Path(builder.__file__))], capture_output=True, text=True)
    check('Final build without frozen source commit rejected', result.returncode == 2 and 'requires --source-commit' in result.stderr)

print(json.dumps({'status': 'PASS', 'checks': checks, 'count': len(checks),
                  'scope': 'Temporary synthetic packaging fixtures only. No final closure dossier or RC2 ZIP was built.'}, ensure_ascii=False, indent=2))

#!/usr/bin/env python3
"""New recovery-era package evidence; never a reconstruction of lost test output."""
from __future__ import annotations
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
MISSION = Path(__file__).resolve().parents[2]
ROOT = MISSION.parents[1]
EVIDENCE = Path(__file__).resolve().parent
index = 1
while (EVIDENCE / f'run-{index:02}').exists():
    index += 1
OUT = EVIDENCE / f'run-{index:02}'
OUT.mkdir()
TEMP = Path(tempfile.mkdtemp(prefix='valiris-distribution-recovery-'))
BUILD = TEMP / 'built'
EXTRACTED = TEMP / 'extracted'
ARCHIVE = TEMP / 'package.zip'
report = {'status': 'running', 'kind': 'new-execution-after-runtime-recovery',
          'started_at': datetime.now(timezone.utc).isoformat(), 'checks': [],
          'temporary_workspace': str(TEMP), 'source_root': str(ROOT)}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save():
    (OUT / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')


def command(label, args, cwd, expected=0):
    process = subprocess.run(args, cwd=cwd, text=True, capture_output=True)
    (OUT / (label + '.log')).write_text(process.stdout + process.stderr)
    report.setdefault('commands', []).append({'label': label, 'args': list(map(str, args)),
                                              'cwd': str(cwd), 'exit_code': process.returncode})
    if process.returncode != expected:
        raise AssertionError(f'{label}: exit {process.returncode}, expected {expected}; see {label}.log')
    return json.loads(process.stdout)


def check(name, **detail):
    report['checks'].append({'name': name, 'status': 'PASS', **detail})
    save()


def extracted_verify(label, expected=0):
    return command(label, [sys.executable, 'realization-engine/mission-02/scripts/verify_distribution.py', '.'], EXTRACTED, expected)


try:
    report['source_head'] = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    paths = ['scripts/build.py', 'scripts/verify_distribution.py', 'manifest.json', '.gitignore',
             'evidence/distribution-recovery/test_package.py']
    report['source_sha256'] = {name: sha(MISSION / name) for name in paths}
    # Explicit fixtures test source selection. They do not represent app observations.
    fixture = OUT / 'preserved-observation.log'
    fixture.write_text('Distribution recovery test fixture: an ordinary evidence .log must be included exactly.\n')
    excluded = [OUT / 'npm-debug.log-fixture', *(OUT / name / 'excluded-fixture.txt' for name in ('dist', 'releases', 'node_modules'))]
    for path in excluded:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('Distribution selection fixture: this runtime/output path must not enter the package.\n')
    save()
    build = command('build', [sys.executable, 'scripts/build.py', '--out', str(BUILD), '--zip', str(ARCHIVE)], MISSION)
    report['build'] = build
    archive_manifest = json.loads((BUILD / 'DISTRIBUTION.json').read_text())
    (OUT / 'built-manifest.json').write_bytes((BUILD / 'DISTRIBUTION.json').read_bytes())
    ordinary = fixture.relative_to(ROOT).as_posix()
    names = {entry['path'] for entry in archive_manifest['files']}
    assert ordinary in names
    assert (BUILD / ordinary).read_bytes() == fixture.read_bytes()
    assert all(path.relative_to(ROOT).as_posix() not in names for path in excluded)
    check('Ordinary evidence log retained; npm-debug.log*, dist, releases and node_modules fixtures excluded')

    EXTRACTED.mkdir()
    with zipfile.ZipFile(ARCHIVE) as bundle:
        for info in bundle.infolist():
            target = EXTRACTED / info.filename
            assert target.resolve().is_relative_to(EXTRACTED)
            bundle.extract(info, EXTRACTED)
            if target.is_file():
                target.chmod((info.external_attr >> 16) & 0o777)
    assert not EXTRACTED.is_relative_to(ROOT) and not (EXTRACTED / '.git').exists()
    verified = extracted_verify('verify-extracted')
    assert verified['status'] == 'PASS' and verified['protected_heritage_files'] == 279
    report['extracted_verification'] = verified
    report['extraction_ancestor_instruction_files'] = [str(p / 'AGENTS.md') for p in EXTRACTED.parents if (p / 'AGENTS.md').exists()]
    check('Extracted outside source repository without Git; all 279 protected blobs and all distributed Markdown verified', **{k: verified[k] for k in ('hashed_files', 'checked_markdown_files', 'checked_markdown_links', 'native_entries')})
    structured = command('validate-structure', [sys.executable, 'realization-engine/mission-02/scripts/validate.py', '--no-preservation'], EXTRACTED)
    assert structured['status'] == 'PASS'
    report['structural_validation'] = structured
    check('Structural validation runs separately from distribution integrity on the extracted package')

    distribution_path = EXTRACTED / 'DISTRIBUTION.json'
    original_distribution = distribution_path.read_bytes()
    manifest = json.loads(original_distribution)
    baseline = json.loads((EXTRACTED / 'realization-engine/mission-02/evidence/source-baseline.json').read_text())
    protected = next(item for item in baseline['files'] if item['path'].startswith('research/piece-08/') and item['path'].endswith('.json'))
    target = EXTRACTED / protected['path']
    original = target.read_bytes()
    mode = target.stat().st_mode
    target.unlink()
    manifest['files'] = [item for item in manifest['files'] if item['path'] != protected['path']]
    distribution_path.write_text(json.dumps(manifest))
    failed = extracted_verify('reject-missing-protected', 1)
    assert any('Protected baseline file absent' in error for error in failed['errors'])
    assert any('Missing or unsafe protected file' in error for error in failed['errors'])
    target.write_bytes(original)
    target.chmod(mode)
    distribution_path.write_bytes(original_distribution)
    check('Removing an implicit historical JSON plus its manifest entry is rejected against the independent baseline', file=protected['path'], observed_errors=failed['errors'])

    canonical = 'realization-engine/mission-02/skills/valiris-realizacion-visual/references/composition-and-type.md'
    target = EXTRACTED / canonical
    original = target.read_bytes()
    target.write_bytes(original + b'\n[Diagnostic missing deep resource](does-not-exist-recovery-fixture.md)\n')
    manifest = json.loads(original_distribution)
    for item in manifest['files']:
        if item['path'] == canonical:
            item['sha256'] = sha(target)
            item['bytes'] = target.stat().st_size
    distribution_path.write_text(json.dumps(manifest))
    failed = extracted_verify('reject-deep-markdown-link', 1)
    assert any('Broken Markdown link' in error and canonical in error for error in failed['errors'])
    assert not any('Hash mismatch' in error for error in failed['errors'])
    target.write_bytes(original)
    distribution_path.write_bytes(original_distribution)
    check('A broken canonical deep Markdown link is rejected even when its manifest hash is updated', observed_errors=failed['errors'])

    target = EXTRACTED / ordinary
    original = target.read_bytes()
    target.write_bytes(original + b'Intentional integrity-test mutation.\n')
    failed = extracted_verify('reject-altered-content', 1)
    assert any('Hash mismatch: ' + ordinary in error for error in failed['errors'])
    target.write_bytes(original)
    check('Changed file content is rejected by SHA256', observed_errors=failed['errors'])
    report['restored_verification'] = extracted_verify('verify-restored')
    assert report['restored_verification']['status'] == 'PASS'
    assert all(sha(MISSION / name) == digest for name, digest in report['source_sha256'].items())
    check('Test mutations restored and the extracted package passes again; implementation sources unchanged')
    report['status'] = 'PASS'
except Exception as error:
    report['status'] = 'FAIL'
    report['failure'] = repr(error)
    sys.exitcode = 1
finally:
    report['completed_at'] = datetime.now(timezone.utc).isoformat()
    report['archive'] = {'path': str(ARCHIVE), 'sha256': sha(ARCHIVE), 'bytes': ARCHIVE.stat().st_size} if ARCHIVE.exists() else None
    report['evidence_sha256'] = {p.name: sha(p) for p in OUT.iterdir() if p.is_file() and p.name != 'results.json'}
    save()
    print(json.dumps({'status': report['status'], 'evidence': str(OUT), 'checks': len(report['checks']), 'failure': report.get('failure')}, ensure_ascii=False, indent=2))
    if report['status'] != 'PASS':
        raise SystemExit(1)

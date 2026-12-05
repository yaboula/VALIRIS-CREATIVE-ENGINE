#!/usr/bin/env python3
"""Bind existing observations to delivered sources and inventory RC1 preservation.

This is a collector/verifier, not another browser run or an independent audit.
Run from the full repository. The two generated reports exclude themselves from
their addition inventory; release receipts/packages are a later, separate layer.
"""
from __future__ import annotations

import hashlib
import json
import os
import stat
import subprocess
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
MISSION = HERE.parent
ROOT = MISSION.parents[1]
BASE = '0d09e2304643aa68a915efd847db874b6105bddd'
PREFIX = 'realization-engine/mission-02/'
ALLOWED_MODIFIED = {
    'AGENTS.md': 'Current authorized resolution scope and branch; previous bytes retained in RC1.',
    'README.md': 'Current candidate navigation and browser/distribution instructions.',
    'manifest.json': 'RC2 metadata and original M3 archive declaration; historical bases retained.',
    'package.json': 'Candidate version only.',
    'package-lock.json': 'Root candidate version only; fixed dependencies retained.',
    'cases/claros/app.js': 'MAT-01 transaction integration, scoped actions, truthful state and recovery UI.',
    'cases/claros/index.html': 'MAT-01 persistence loading and recovery/warning surfaces.',
    'cases/claros/style.css': 'MAT-02 header composition with full content retained.',
    'scripts/browser.cjs': 'TI-01/TI-02 executable resolution and resource lifecycle.',
    'scripts/prepare-browser.cjs': 'TI-01 shared configuration reporting.',
    'adapters/examples/motion-position.test.cjs': 'TI-02 equivalent early-launch cleanup.',
    'scripts/heritage.py': 'IH-02 durable generator correction.',
    'shared/heritage-index.md': 'IH-02 semantically relevant destinations.',
    'evidence/heritage-correspondence.json': 'IH-02 active generated correspondence; RC1 bytes remain historical.',
    **{f'cases/pulso/{name}.cjs': 'TI-01/TI-02 shared executable resolution and lifecycle; scenarios retained.'
       for name in ('capture-reconstruction', 'probe-gesture-cancel', 'probe-motion-preference',
                    'probe-spacing-paint', 'probe-text-spacing', 'verify-focus-reconstruction',
                    'verify-reconstruction')},
}
GENERATED = {PREFIX + 'resolution-rc2/preservation.json', PREFIX + 'resolution-rc2/verification.json'}
RUNS = [
    ('MAT-01 focal', 'persistence/rc2-2026-12-05T08-36-41.250Z/results.json', 'checks', 'scenarios', 18,
     'sourceBefore', 'sourceAfter', 'cases/claros/'),
    ('Claros regression', 'persistence-regression/run-2026-12-05T08-36-37-208Z/verification.json', 'checks', 'groups', 32,
     'conditions.sources', 'conditions.sourcesAfter', 'cases/claros/'),
    ('Recovery UI', 'persistence-regression/recovery-ui-2026-12-05T08-36-37-297Z/verification.json', 'checks', 'countercases', 5,
     'sourceHashes', 'sourceHashesAfter', 'cases/claros/'),
    ('MAT-02 rendered header', 'header/run-after-2026-12-05T08-36-30.305Z/results.json', 'checks', 'assertions', 53,
     'sourceHashes', 'sourceHashesAtEnd', 'cases/claros/'),
    ('TI-01/TI-02 instruments', 'instruments/verification-2026-12-05T08-28-49-767Z/summary.json', 'results', 'scenarios', 23,
     'sourceHashes', 'finalSourceHashes', ''),
    ('IH-02 recovery routes', 'knowledge/verification.json', 'checks', 'structural/preservation assertions', 166,
     'sources', 'sources', None),
]


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def get(data, path):
    for key in path.split('.'):
        data = data[key]
    return data


def mode(path):
    return '120000' if path.is_symlink() else ('100755' if path.stat().st_mode & stat.S_IXUSR else '100644')


def filedata(path):
    return os.readlink(path).encode() if path.is_symlink() else path.read_bytes()


def check_runs():
    records, errors = [], []
    for label, relative, key, unit, expected, before, after, scope in RUNS:
        path = HERE / relative
        data = read(path)
        values = data[key]
        status = data.get('status', 'passed' if data.get('passed') else 'failed').lower()
        if status != 'pass' and status != 'passed':
            errors.append(f'{label}: non-passing result')
        if len(values) != expected or data.get('errors') or data.get('failures'):
            errors.append(f'{label}: unexpected count/errors')
        if key == 'checks':
            for value in values:
                result = value.get('passed', value.get('pass', value.get('result')))
                if result not in (True, 'passed'):
                    errors.append(f'{label}: non-passing individual check')
        before_hashes, after_hashes = get(data, before), get(data, after)
        mapped = {}
        for name, expected_hash in before_hashes.items():
            source = (ROOT / name) if scope is None else MISSION / scope / name
            current = sha256(source.read_bytes())
            okay = after_hashes.get(name) == expected_hash == current
            mapped[str(source.relative_to(ROOT))] = {'observed': expected_hash, 'current': current, 'match': okay}
            if not okay:
                errors.append(f'{label}: final source mismatch {name}')
        records.append({'label': label, 'path': relative, 'sha256': sha256(path.read_bytes()),
                        'status': 'PASS', 'count': len(values), 'unit': unit,
                        'hash_coverage': mapped, 'source_identity_matches': all(x['match'] for x in mapped.values())})
    replay_path = HERE / 'instruments/auditor-replay-01/comparison.json'
    replay = read(replay_path)
    if replay['status'] != 'passed' or len(replay['checks']) != 10 or not all(replay['checks'].values()):
        errors.append('Exact auditor launch replay failed')
    records.append({'label': 'Exact auditor launch episode and RC2 counterpart', 'path': str(replay_path.relative_to(HERE)),
                    'sha256': sha256(replay_path.read_bytes()), 'status': replay['status'],
                    'count': len(replay['checks']), 'unit': 'comparison assertions',
                    'scope': replay['method_limit'],
                    'source_identity_matches': replay['checks']['rc2_fixture_uses_exact_candidate_sources']})
    baseline_path = HERE / 'persistence/rc1-2026-12-05T08-33-24.257Z/results.json'
    baseline = read(baseline_path)
    if not baseline['passed'] or len(baseline['checks']) != 2:
        errors.append('MAT-01 baseline replay failed')
    for name, expected in baseline['sourceBefore'].items():
        raw = git('show', BASE + ':' + PREFIX + 'cases/claros/' + name)
        if sha256(raw) != expected or baseline['sourceAfter'][name] != expected:
            errors.append('RC1 baseline identity mismatch: ' + name)
    original = {'path': str(baseline_path.relative_to(HERE)), 'sha256': sha256(baseline_path.read_bytes()),
                'episodes': 2, 'expected_result': 'loss reproduced on exact RC1, not a passing application result',
                'status': baseline['passed']}
    return records, original, errors


def preservation():
    records, errors = [], []
    base = {}
    for line in git('ls-tree', '-r', '-z', BASE).split(b'\0'):
        if not line:
            continue
        metadata, raw_path = line.split(b'\t', 1)
        original_mode, kind, expected = metadata.decode().split(' ')
        relative = raw_path.decode()
        base[relative] = (original_mode, expected)
        path = ROOT / relative
        row = {'path': relative, 'mode_rc1': original_mode, 'git_blob_rc1': expected}
        if not path.exists() and not path.is_symlink():
            row['classification'] = 'deleted'
            errors.append('Deleted baseline file: ' + relative)
        else:
            raw = filedata(path)
            row.update({'mode_current': mode(path), 'git_blob_current': blob(raw), 'sha256_current': sha256(raw)})
            same = row['git_blob_current'] == expected and row['mode_current'] == original_mode
            row['classification'] = 'unchanged' if same else 'authorized-modification'
            if not same:
                short = relative[len(PREFIX):] if relative.startswith(PREFIX) else None
                if short not in ALLOWED_MODIFIED:
                    row['classification'] = 'unexpected-modification'
                    errors.append('Unexpected modification: ' + relative)
                else:
                    row['purpose'] = ALLOWED_MODIFIED[short]
                row['sha256_rc1'] = sha256(git('show', BASE + ':' + relative))
        records.append(row)
    current = {x.decode() for x in git('ls-files', '--cached', '--others', '--exclude-standard', '-z').split(b'\0') if x}
    additions = []
    for relative in sorted(current - base.keys() - GENERATED):
        if relative.startswith(PREFIX + 'releases/'):
            continue
        path = ROOT / relative
        if not path.exists() and not path.is_symlink():
            continue
        if not (relative.startswith(PREFIX + 'resolution-rc2/') or relative in
                (PREFIX + 'cases/claros/persistence.js', PREFIX + 'cases/claros/persistence.css')):
            errors.append('Unexpected added path: ' + relative)
        raw = filedata(path)
        additions.append({'path': relative, 'mode': mode(path), 'git_blob': blob(raw), 'sha256': sha256(raw),
                          'bytes': len(raw), 'classification': 'addition'})
    for relative, _ in base.items():
        if relative.startswith(PREFIX + 'skills/') and next(x for x in records if x['path'] == relative)['classification'] != 'unchanged':
            errors.append('Changed constitutive skill resource: ' + relative)
    archive_path = HERE / 'audit-original/manifest.json'
    archive = read(archive_path)
    concatenated = hashlib.sha256()
    archive_parts = []
    for entry in archive['parts']:
        path = MISSION / entry['path']
        raw = path.read_bytes()
        okay = len(raw) == entry['bytes'] and sha256(raw) == entry['sha256']
        if not okay:
            errors.append('Audit part mismatch: ' + entry['path'])
        concatenated.update(raw)
        archive_parts.append({'path': entry['path'], 'bytes': len(raw), 'sha256': sha256(raw), 'match': okay})
    if concatenated.hexdigest() != archive['sha256']:
        errors.append('Original audit archive concatenation mismatch')
    changed = [x for x in records if x['classification'] != 'unchanged']
    output = {'schemaVersion': 1, 'candidate': '0.1.0-rc.2', 'base_commit': BASE,
              'status': 'PASS' if not errors else 'FAIL',
              'scope': 'Every file in the exact RC1 Git tree, bytes and modes, plus current source additions. No sum of overlapping historical inventories.',
              'counts': {'rc1_files': len(records), 'unchanged_rc1_files': len(records) - len(changed),
                         'authorized_modified_rc1_files': sum(x['classification'] == 'authorized-modification' for x in changed),
                         'deleted_rc1_files': sum(x['classification'] == 'deleted' for x in changed),
                         'added_files_indexed': len(additions)},
              'all_changes_confined_to_mission02': not any(not x['path'].startswith(PREFIX) for x in changed + additions),
              'intellectual_skill_files_unchanged': all(x['classification'] == 'unchanged' for x in records if x['path'].startswith(PREFIX + 'skills/')),
              'outside_mission02_unchanged': all(x['classification'] == 'unchanged' for x in records if not x['path'].startswith(PREFIX)),
              'modified': changed, 'rc1_files': records, 'added': additions,
              'inventory_exclusions': {'self_referential_generated_reports': sorted(GENERATED),
                                       'later_delivery_layer': PREFIX + 'releases/',
                                       'ignored_runtime_files': 'Git ignore rules, including node_modules and caches'},
              'historical_inventories_are_distinct': {'pre_mission02_source_baseline': 582,
                                                      'protected_files_in_distribution': 279,
                                                      'm3_manifest_entries': 443},
              'original_audit': {'archive_sha256': concatenated.hexdigest(), 'bytes': sum(x['bytes'] for x in archive_parts),
                                 'parts': archive_parts, 'integrity_record': 'audit-original/integrity.json',
                                 'independent_exercises_adopted': False},
              'errors': errors}
    return output


def main():
    records, original, errors = check_runs()
    preserved = preservation()
    errors.extend(preserved['errors'])
    write(HERE / 'preservation.json', preserved)
    final_sources = {name: sha256((MISSION / 'cases/claros' / name).read_bytes())
                     for name in ('app.js', 'index.html', 'style.css', 'persistence.js', 'persistence.css')}
    gates = []
    for name in ('structure.json', 'continuity.json'):
        path = HERE / 'gates' / name
        if path.exists():
            data = read(path)
            if data.get('status') not in ('PASS', 'passed'):
                errors.append('Gate did not pass: ' + name)
            gates.append({'path': str(path.relative_to(HERE)), 'sha256': sha256(path.read_bytes()), 'result': data})
    output = {'schemaVersion': 1, 'candidate': '0.1.0-rc.2', 'audited_commit': BASE,
              'status': 'PASS' if not errors else 'FAIL',
              'generated_at_utc': datetime.now(timezone.utc).isoformat(),
              'kind': 'constructor-targeted-closure-evidence-binding',
              'final_claros_sources': final_sources, 'observations': records, 'mat01_baseline': original,
              'hash_attribution_limit': 'General regression and recovery UI register four application hashes. The focal persistence and rendered header runs register all five, including persistence.css. No fifth hash is attributed retroactively to a four-hash run.',
              'additional_gates': gates, 'preservation': {'path': 'preservation.json', 'sha256': sha256((HERE / 'preservation.json').read_bytes()), 'counts': preserved['counts']},
              'result_accounting': 'Units remain separate. Assertions, browser scenarios, regression groups and preservation checks are not added into a global quality score.',
              'distribution_verification': 'External delivery receipts bind later ZIPs and extracted trees to the immutable source commit; not self-referential package hashes.',
              'pending': ['Independent closure judgement', 'Native host activation', 'Comparative effectiveness',
                          'OBS-01 causal attribution', 'TI-04 capture anomaly cause', 'Unobserved audiovisual perception',
                          'Human reception, real screen readers/devices and other browser engines', 'Documentary-only technology coverage'],
              'errors': errors}
    write(HERE / 'verification.json', output)
    print(json.dumps({'status': output['status'], 'observation_groups': len(records), 'preservation': preserved['counts'], 'errors': errors}, ensure_ascii=False))
    raise SystemExit(0 if not errors else 1)


if __name__ == '__main__':
    main()

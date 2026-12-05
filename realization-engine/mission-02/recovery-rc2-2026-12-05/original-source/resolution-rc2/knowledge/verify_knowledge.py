#!/usr/bin/env python3
"""Check IH-02 routes and preserve the identities supporting the semantic review."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MISSION = HERE.parents[1]
ROOT = MISSION.parents[1]
sys.path.insert(0, str(MISSION / 'scripts'))
from common import anchors, links


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(root=ROOT):
    root = Path(root).resolve()
    mission = root / 'realization-engine/mission-02'
    baseline = json.loads((HERE / 'baseline.json').read_text())
    review = json.loads((HERE / 'semantic-review.json').read_text())
    errors, checks = [], []

    def check(name, passed, detail=None):
        checks.append({'name': name, 'pass': bool(passed), 'detail': detail})
        if not passed:
            errors.append(name)

    for item in baseline['files']:
        path = root / item['path']
        check('Preserved: ' + item['path'], path.is_file() and sha(path) == item['sha256'])

    current = json.loads((mission / 'evidence/heritage-correspondence.json').read_text())
    old_units = {u['id']: u for u in baseline['correspondence']['units']}
    new_units = {u['id']: u for u in current['units']}
    check('All 42 canonical identities preserved', len(current['units']) == 42 and set(old_units) == set(new_units))
    changed = []
    for identity, old in old_units.items():
        new = new_units.get(identity, {})
        if old.get('constitutive_resources') != new.get('constitutive_resources'):
            changed.append(identity)
        old_text = {k: v for k, v in old.items() if k != 'constitutive_resources'}
        new_text = {k: v for k, v in new.items() if k != 'constitutive_resources'}
        check('Canonical formulation and limits: ' + identity, old_text == new_text)
        for resource in new.get('constitutive_resources', []):
            check(f'Resource exists: {identity}: {resource}', (mission / resource).is_file())
    check('Only the two authorized correspondences changed', set(changed) == {'RE-M06', 'RE-O07'}, changed)

    index = mission / 'shared/heritage-index.md'
    index_text = index.read_text()
    for identity in ('RE-M06', 'RE-O07'):
        row = next((line for line in index_text.splitlines() if f'[{identity} · ' in line), '')
        check('Index row exists: ' + identity, bool(row))
        for filename, anchor, target in links(row):
            dest = (index.parent / filename).resolve() if filename else index
            good = dest.is_file() and (not anchor or anchor in anchors(dest.read_text()))
            check(f'Index destination resolves: {identity}: {target}', good)

    microcopy = next((line for line in index_text.splitlines() if '[RE-M06 · ' in line), '')
    check('RE-M06 exposes microcopy, operative writing and typography together',
          all(label in microcopy for label in ('[Microcopy aplicado]', '[Escritura operativa]', '[Composición y tipografía]')))
    opportunities = next((line for line in index_text.splitlines() if '[RE-O07 · ' in line), '')
    check('RE-O07 directly opens the semantic development',
          '#oportunidades-memoria-y-recomposición)' in opportunities)

    for item in review['decisions']:
        path, fragment = item['target'].split('#', 1)
        source = root / path
        check('Semantic reading is attached to unchanged bytes: ' + item['target'],
              source.is_file() and sha(source) == item['target_sha256'])
        check('Semantic reading heading is addressable: ' + item['heading'],
              source.is_file() and fragment in anchors(source.read_text()) and
              ('## ' + item['heading']) in source.read_text())

    return {
        'finding': 'IH-02',
        'status': 'PASS' if not errors else 'FAIL',
        'base_commit': baseline['base_commit'],
        'checks': checks,
        'check_count': len(checks),
        'errors': errors,
        'semantic_review': 'semantic-review.json',
        'sources': {p.relative_to(root).as_posix(): sha(p) for p in
                    (mission / 'scripts/heritage.py', index, mission / 'evidence/heritage-correspondence.json')},
        'scope': 'Canonical wording and limits, exact preserved files, focused routes, anchors and source identity supporting the explicit semantic reading. This program does not infer semantic quality from link resolution.',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    result = verify(args.root)
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(serialized)
    print(json.dumps({key: result[key] for key in ('finding', 'status', 'check_count', 'errors')}, ensure_ascii=False))
    raise SystemExit(0 if result['status'] == 'PASS' else 1)

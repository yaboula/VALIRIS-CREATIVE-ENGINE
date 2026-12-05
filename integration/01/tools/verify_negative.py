#!/usr/bin/env python3
"""Exercise concrete failure modes of verify.py on disposable package copies.

No source or canonical distribution is changed. The positive package must pass
first. Recomputed manifests in semantic probes ensure the failure is detected
by the relevant catalog, canonical-identity or link check, not an old hash.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
from verify import EXPECTED_SKILLS, markdown_links, verify


def load_manifest(root):
    return json.loads((root / 'DISTRIBUTION.json').read_text(encoding='utf-8'))


def save_manifest(root, manifest):
    (root / 'DISTRIBUTION.json').write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def rehash(root, relative):
    """Update declared hashes to isolate a semantic check from integrity checks."""
    data = (root / relative).read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    blob = hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()
    manifest = load_manifest(root)
    entry = next(item for item in manifest['files'] if item['path'] == relative)
    entry.update(bytes=len(data), sha256=sha)
    if entry.get('kind') == 'byte-identical-source':
        entry.update(source_sha256=sha, source_git_blob=blob)
    save_manifest(root, manifest)


def corrupt_file(root):
    name = next(iter(EXPECTED_SKILLS.values()))['path']
    with (root / name).open('ab') as stream:
        stream.write(b'\nCORRUPTION-PROBE\n')


def missing_skill(root):
    (root / next(iter(EXPECTED_SKILLS.values()))['path']).unlink()


def escaped_path(root):
    manifest = load_manifest(root)
    entry = dict(manifest['files'][0])
    entry['path'] = '../outside-distribution.txt'
    manifest['files'].append(entry)
    save_manifest(root, manifest)


def duplicate_name(root):
    path = root / 'catalog.json'
    catalog = json.loads(path.read_text(encoding='utf-8'))
    catalog['skills'][1]['name'] = catalog['skills'][0]['name']
    path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    rehash(root, 'catalog.json')


def extra_file(root):
    (root / 'unlisted-probe.txt').write_text('Unlisted content\n', encoding='utf-8')


def truncated_canonical_with_rehashed_manifest(root):
    relative = next(iter(EXPECTED_SKILLS.values()))['path']
    path = root / relative
    original = path.read_text(encoding='utf-8')
    # Keep frontmatter so that the package identity check has to detect the loss.
    frontmatter, _ = original.split('\n---\n', 1)
    path.write_text(frontmatter + '\n---\n\n# Truncated by a negative probe\n', encoding='utf-8')
    rehash(root, relative)


def broken_operational_link(root):
    relative = 'ORIENTATION.md'
    with (root / relative).open('a', encoding='utf-8') as stream:
        stream.write('\n[Dependency probe](missing-probe-resource.md#unavailable)\n')
    rehash(root, relative)


def symlink_escape(root):
    outside = root.parent / 'outside-symlink-probe.txt'
    outside.write_text('Outside the package\n', encoding='utf-8')
    (root / 'symlink-probe.txt').symlink_to(outside)


PROBES = (
    ('corrupt_file', corrupt_file, 'integrity.sha256'),
    ('missing_skill', missing_skill, 'canonical.missing'),
    ('escaped_manifest_path', escaped_path, 'manifest.path'),
    ('duplicate_skill_name_rehashed', duplicate_name, 'catalog.duplicate-name'),
    ('extra_file', extra_file, 'inventory.extra'),
    ('truncated_canonical_rehashed', truncated_canonical_with_rehashed_manifest, 'canonical.blob'),
    ('broken_operational_link_rehashed', broken_operational_link, 'markdown.missing-path'),
    ('symlink_escape', symlink_escape, 'security.symlink'),
)


def run(root):
    root = Path(root).resolve()
    baseline = verify(root)
    if baseline['status'] != 'PASS':
        return {'schema_version': 1, 'status': 'FAIL',
                'reason': 'Positive distribution failed before any negative mutation.',
                'baseline': baseline, 'probes': []}
    # Bounded parser regression: literal code is not an operational dependency.
    sample = ('`[literal](absent.md)`\n\n'
              '```md\n[example](absent-too.md)\n```\n\n'
              '[live](actual.md) and [named][r]\n\n[r]: <actual two.md> "Title"\n')
    parsed = list(markdown_links(sample))
    parser_ok = ({item['target'] for item in parsed} == {'actual.md', 'actual two.md'})
    results = []
    for name, mutate, expected in PROBES:
        with tempfile.TemporaryDirectory(prefix='valiris-negative-') as temporary:
            copy = Path(temporary) / 'distribution'
            shutil.copytree(root, copy, symlinks=True, copy_function=shutil.copy2)
            mutate(copy)
            result = verify(copy)
            codes = sorted({item['code'] for item in result['errors']})
            passed = result['status'] == 'FAIL' and expected in codes
            results.append({'probe': name, 'expected_error': expected,
                            'observed_status': result['status'],
                            'observed_error_codes': codes, 'passed': passed,
                            'source_distribution_unchanged': True})
    after = verify(root)
    status = 'PASS' if parser_ok and all(item['passed'] for item in results) and after['status'] == 'PASS' else 'FAIL'
    return {'schema_version': 1, 'status': status, 'source': str(root),
            'baseline_status': baseline['status'], 'after_status': after['status'],
            'literal_code_parser_probe': {'passed': parser_ok, 'references': parsed},
            'probes': results,
            'scope': 'Eight destructive mutations applied only to independent temporary copies; original package verified before and after.'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--json', type=Path, dest='report')
    args = parser.parse_args(argv)
    if args.report and args.report.resolve().is_relative_to(args.root.resolve()):
        parser.error('--json must be outside the distribution')
    result = run(args.root)
    text = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(text, encoding='utf-8')
    print(text, end='')
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())

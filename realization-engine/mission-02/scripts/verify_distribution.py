#!/usr/bin/env python3
"""Verify a portable package independently of its source Git checkout."""
from __future__ import annotations

import argparse
import json
import stat
import sys
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True
from common import anchors, frontmatter, git_blob, links, read_json, sha256, write_json
from materialize_archive import confined_path, inspect_archive

PROTECTED_PREFIXES = ('research/piece-08/', 'realization-engine/')
BASELINE = 'realization-engine/mission-02/evidence/source-baseline.json'
COLLECTION = 'realization-engine/mission-02/manifest.json'


def verify(root):
    root = Path(root).resolve()
    errors = []
    checked_links = discovery_links = markdown_files = protected_count = 0
    manifest = read_json(root / 'DISTRIBUTION.json')
    indexed = {}
    for entry in manifest['files']:
        name = entry.get('path', '')
        relative = PurePosixPath(name)
        if not name or relative.is_absolute() or '..' in relative.parts or '\\' in name:
            errors.append(f'Unsafe manifest path: {name}')
            continue
        if name in indexed:
            errors.append(f'Duplicate manifest path: {name}')
        indexed[name] = entry
        source = root / name
        if source.is_symlink() or not source.resolve().is_relative_to(root):
            errors.append(f'File escapes bundle or is a symlink: {name}')
        elif not source.is_file():
            errors.append(f'Missing file: {name}')
        elif sha256(source) != entry['sha256']:
            errors.append(f'Hash mismatch: {name}')

    materialized_archives = []
    permitted_outputs = set()
    try:
        declaration = read_json(root / COLLECTION)
        mission = (root / COLLECTION).parent
        for name in declaration.get('materialized_archives', []):
            entry = inspect_archive(confined_path(mission, name), mission)
            materialized_archives.append(entry)
            resources = [entry['manifest'], *(part['path'] for part in entry['parts'])]
            for resource in resources:
                relative = confined_path(mission, resource).relative_to(root).as_posix()
                if relative not in indexed:
                    errors.append(f'Archive index/part missing from distribution manifest: {relative}')
            permitted_outputs.add(confined_path(mission, entry['output']).relative_to(root).as_posix())
        if {entry['manifest'] for entry in manifest.get('materialized_archives', [])} != set(declaration.get('materialized_archives', [])):
            errors.append('Materialized archive declarations do not match collection manifest')
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append(f'Cannot verify materialized archive: {exc}')

    # The separately invoked validator can produce bytecode; other unlisted
    # files remain visible to the integrity gate.
    for source in root.rglob('*'):
        if not source.is_file() and not source.is_symlink():
            continue
        relative = source.relative_to(root)
        if '__pycache__' in relative.parts or source.suffix in ('.pyc', '.pyo'):
            continue
        if relative.as_posix() != 'DISTRIBUTION.json' and relative.as_posix() not in indexed and relative.as_posix() not in permitted_outputs:
            errors.append(f'Unlisted file: {relative.as_posix()}')

    try:
        baseline = read_json(root / BASELINE)
        required = [item for item in baseline['files'] if item['path'].startswith(PROTECTED_PREFIXES)]
        if not required or any(item['path'].startswith('realization-engine/mission-02/') for item in required):
            errors.append('Invalid pre-Mission-2 heritage baseline')
        for item in required:
            source = root / item['path']
            if item['path'] not in indexed:
                errors.append(f'Protected baseline file absent from distribution manifest: {item["path"]}')
            if not source.is_file() or source.is_symlink() or not source.resolve().is_relative_to(root):
                errors.append(f'Missing or unsafe protected file: {item["path"]}')
                continue
            protected_count += 1
            if git_blob(source) != item['sha']:
                errors.append(f'Protected Git blob mismatch: {item["path"]}')
            mode = '100755' if source.stat().st_mode & stat.S_IXUSR else '100644'
            if mode != item['mode']:
                errors.append(f'Protected mode mismatch: {item["path"]}')
        metadata = manifest.get('protected_heritage', {})
        if metadata.get('required_files') != len(required) or metadata.get('verified_git_blobs_and_modes') != len(required):
            errors.append('Protected heritage counts do not match baseline inventory')
    except (OSError, ValueError, KeyError) as exc:
        errors.append(f'Cannot verify protected baseline: {exc}')

    entries = list((root / '.agents/skills').glob('*/SKILL.md'))
    try:
        specs = read_json(root / COLLECTION)['specializations']
        expected_names = {spec['name'] for spec in specs}
        if len(specs) != 5 or {p.parent.name for p in entries} != expected_names:
            errors.append('Discovery entries do not match the five declared specializations')
    except (OSError, ValueError, KeyError) as exc:
        errors.append(f'Cannot verify discovery declaration: {exc}')
    if len(entries) != 5:
        errors.append(f'Expected five discovery entries; found {len(entries)}')
    for source in entries:
        try:
            metadata, _ = frontmatter(source)
            if metadata['name'] != source.parent.name:
                errors.append(f'Discovery metadata name mismatch: {source.relative_to(root)}')
        except Exception as exc:
            errors.append(str(exc))

    # Canonical, historical and generated Markdown are all checked.
    for source in sorted(root.rglob('*.md')):
        if source.is_symlink() or not source.resolve().is_relative_to(root):
            errors.append(f'Unsafe Markdown source: {source.relative_to(root)}')
            continue
        markdown_files += 1
        text = source.read_text(encoding='utf-8')
        for filename, anchor, target in links(text):
            checked_links += 1
            if source == root / 'AGENTS.md' or source.is_relative_to(root / '.agents/skills'):
                discovery_links += 1
            destination = (source.parent / filename).resolve() if filename else source
            if not destination.is_relative_to(root):
                errors.append(f'Markdown resource escapes bundle: {source.relative_to(root)} -> {target}')
            elif not destination.exists():
                errors.append(f'Broken Markdown link: {source.relative_to(root)} -> {target}')
            elif anchor and destination.is_file() and destination.suffix == '.md' and anchor not in anchors(destination.read_text(encoding='utf-8')):
                errors.append(f'Broken Markdown anchor: {source.relative_to(root)} -> {target}')

    return {
        'status': 'PASS' if not errors else 'FAIL', 'hashed_files': len(indexed),
        'protected_heritage_files': protected_count, 'native_entries': len(entries),
        'checked_markdown_files': markdown_files, 'checked_markdown_links': checked_links,
        'checked_discovery_links': discovery_links, 'errors': errors,
        'materialized_archives': materialized_archives,
        'scope': 'Manifest hashes, complete baseline P08/prior Realization blobs and modes, and every distributed Markdown path/anchor. No source Git checkout required.',
        'separate_structural_command': 'python3 realization-engine/mission-02/scripts/validate.py --no-preservation',
        'limits': 'Not a signature, application-runtime test, native-host discovery, artistic judgment, human accessibility evaluation or arbitrary code-dependency resolver.',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.root)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        result = {'status': 'FAIL', 'errors': [f'Unreadable or invalid distribution: {exc}']}
    if args.report:
        write_json(args.report, result)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result['status'] == 'PASS' else 1)

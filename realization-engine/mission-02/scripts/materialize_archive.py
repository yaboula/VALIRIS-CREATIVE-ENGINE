#!/usr/bin/env python3
"""Verify and reconstruct an exact multipart archive using local files only."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path, PurePosixPath

MISSION = Path(__file__).resolve().parents[1]
FORMAT = 'valiris-archive-parts-v1'
CHUNK = 1024 * 1024


def confined_path(root, relative):
    root = Path(root).resolve()
    if not isinstance(relative, str) or not relative or relative == '.':
        raise ValueError('A nonempty mission-relative file path is required')
    value = PurePosixPath(relative)
    if value.is_absolute() or '..' in value.parts or '\\' in relative or re.match(r'^[A-Za-z]:', relative):
        raise ValueError(f'Unsafe archive path: {relative}')
    current = root
    for component in value.parts:
        current = current / component
        if current.is_symlink():
            raise ValueError(f'Symlink archive path is not accepted: {relative}')
    if not current.resolve().is_relative_to(root):
        raise ValueError(f'Archive path escapes mission: {relative}')
    return current


def digest(path):
    result = hashlib.sha256()
    size = 0
    with Path(path).open('rb') as stream:
        while data := stream.read(CHUNK):
            result.update(data)
            size += len(data)
    return size, result.hexdigest()


def load_index(manifest_path, root=MISSION):
    root = Path(root).resolve()
    candidate = Path(manifest_path).absolute()
    if not candidate.is_relative_to(root):
        raise ValueError('Archive manifest must be inside the mission root')
    manifest_path = confined_path(root, candidate.relative_to(root).as_posix())
    data = manifest_path.read_bytes()
    index = json.loads(data)
    if index.get('format') != FORMAT:
        raise ValueError('Unsupported archive-parts manifest format')
    if type(index.get('bytes')) is not int or index['bytes'] < 0:
        raise ValueError('Invalid total archive size')
    if not re.fullmatch(r'[0-9a-f]{64}', str(index.get('sha256', ''))):
        raise ValueError('Invalid total archive SHA256')
    output = confined_path(root, index.get('output'))
    parts = index.get('parts')
    if not isinstance(parts, list) or not parts:
        raise ValueError('An ordered, nonempty parts list is required')
    seen = set()
    normalized = []
    for part in parts:
        source = confined_path(root, part.get('path'))
        if source in seen or source == output or source == manifest_path:
            raise ValueError('Part paths must be unique and separate from output and manifest')
        if type(part.get('bytes')) is not int or part['bytes'] <= 0:
            raise ValueError(f'Invalid part size: {part.get("path")}')
        if not re.fullmatch(r'[0-9a-f]{64}', str(part.get('sha256', ''))):
            raise ValueError(f'Invalid part SHA256: {part.get("path")}')
        seen.add(source)
        normalized.append({**part, 'absolute': source})
    if output == manifest_path:
        raise ValueError('Archive output cannot replace its own manifest')
    if sum(part['bytes'] for part in normalized) != index['bytes']:
        raise ValueError('Part sizes do not sum to the declared archive size')
    return {**index, 'parts': normalized, 'root': root, 'output_absolute': output,
            'manifest_absolute': manifest_path, 'manifest_sha256': hashlib.sha256(data).hexdigest()}


def stream_parts(index, sink=None):
    whole = hashlib.sha256()
    total = 0
    for part in index['parts']:
        source = part['absolute']
        if not source.is_file() or source.stat().st_size != part['bytes']:
            raise ValueError(f'Missing part or wrong part size: {part["path"]}')
        part_hash = hashlib.sha256()
        count = 0
        with source.open('rb') as stream:
            while data := stream.read(CHUNK):
                part_hash.update(data)
                whole.update(data)
                count += len(data)
                total += len(data)
                if sink:
                    sink.write(data)
        if count != part['bytes'] or part_hash.hexdigest() != part['sha256']:
            raise ValueError(f'Part SHA256/size mismatch: {part["path"]}')
    if total != index['bytes'] or whole.hexdigest() != index['sha256']:
        raise ValueError('Reassembled archive SHA256/size mismatch')
    return {'bytes': total, 'sha256': whole.hexdigest(), 'parts_verified': len(index['parts'])}


def inspect_archive(manifest_path, root=MISSION):
    """Read-only validation, including the complete concatenated content hash."""
    index = load_index(manifest_path, root)
    result = stream_parts(index)
    output = index['output_absolute']
    present = output.exists()
    if present and (not output.is_file() or digest(output) != (index['bytes'], index['sha256'])):
        raise FileExistsError(f'Existing archive differs from manifest: {index["output"]}')
    return {**result, 'manifest': index['manifest_absolute'].relative_to(index['root']).as_posix(),
            'manifest_sha256': index['manifest_sha256'], 'output': index['output'],
            'output_present': present, 'parts': [{key: value for key, value in part.items() if key != 'absolute'} for part in index['parts']]}


def materialize(manifest_path, root=MISSION):
    index = load_index(manifest_path, root)
    output = index['output_absolute']
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='wb', prefix='.' + output.name + '.tmp-', dir=output.parent, delete=False) as stream:
            temporary = Path(stream.name)
            result = stream_parts(index, stream)
            stream.flush()
            os.fsync(stream.fileno())
        # An atomic hard-link publication refuses an existing path, unlike a
        # rename/replace that could overwrite a different file during a race.
        try:
            os.link(temporary, output, follow_symlinks=False)
            status = 'created'
        except FileExistsError:
            if output.is_symlink() or not output.is_file() or digest(output) != (index['bytes'], index['sha256']):
                raise FileExistsError(f'Refusing to overwrite a different existing file: {index["output"]}')
            status = 'already-present-identical'
        if digest(output) != (index['bytes'], index['sha256']):
            raise ValueError('Final output verification failed')
        return {'status': status, 'output': index['output'], **result,
                'manifest_sha256': index['manifest_sha256'], 'network_used': False}
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path, help='JSON index inside this mission; part/output paths are relative to the mission')
    args = parser.parse_args()
    try:
        result = materialize(args.manifest)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(json.dumps({'status': 'FAIL', 'error': str(error)}, ensure_ascii=False, indent=2))
        raise SystemExit(1)
    print(json.dumps(result, ensure_ascii=False, indent=2))

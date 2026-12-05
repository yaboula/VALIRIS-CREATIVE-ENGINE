#!/usr/bin/env python3
"""Prepare a frozen staged-tree plan for the authorized GitHub connector.

This program performs no network writes and handles no credentials. Publication
uses the service connector with a parent lease; returned blob/tree identities
must match this plan before the dedicated integration branch can move.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
PREFIX = 'integration/01/'
AUDITS = ['0b480053e4c03fd69d428c2c364fccea16ea0686', 'a18748b226b825f27d772da2dd4ebf7ccb8829a9']


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--parent', required=True)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    known = {line.split(b' ', 1)[0].decode() for line in git('rev-list', '--objects', args.parent, *AUDITS).splitlines()}
    changed = [p.decode() for p in git('diff', '--cached', '--name-only', '-z', args.parent).split(b'\0') if p]
    if any(not p.startswith(PREFIX) for p in changed):
        raise ValueError('Staged changes escape the authorized integration subtree.')
    entries, uploads, seen = [], [], set()
    for path in changed:
        raw = git('ls-files', '--stage', '-z', '--', path)
        if not raw:
            raise ValueError('Deletion requires explicit review; not included in this publication plan: ' + path)
        attrs, staged_name = raw.rstrip(b'\0').split(b'\t', 1)
        mode, sha, stage = attrs.decode().split()
        if stage != '0' or mode not in ('100644', '100755') or staged_name.decode() != path:
            raise ValueError('Unsupported staged entry: ' + path)
        entry = {'path': path, 'mode': mode, 'type': 'blob'}
        if sha in known:
            entry['sha'] = sha
        else:
            data = git('cat-file', 'blob', sha)
            try:
                text = data.decode('utf-8') if len(data) <= 250000 and b'\0' not in data else None
            except UnicodeDecodeError:
                text = None
            if text is not None:
                entry['content'] = text
            else:
                entry['sha'] = sha
                if sha not in seen:
                    uploads.append({'sha': sha, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'path': path})
                    seen.add(sha)
        entries.append(entry)
    value = {'schema_version': 1, 'repository': 'yaboula/VALIRIS-CREATIVE-ENGINE',
             'branch': 'valiris/integration-01', 'parent': args.parent,
             'base_tree': git('rev-parse', args.parent + '^{tree}').decode().strip(),
             'expected_tree': git('write-tree').decode().strip(), 'entries': entries, 'uploads': uploads}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'plan': str(args.out), 'paths': len(entries), 'new_blobs': len(uploads),
                      'new_blob_bytes': sum(x['bytes'] for x in uploads), 'expected_tree': value['expected_tree']}))


if __name__ == '__main__':
    main()

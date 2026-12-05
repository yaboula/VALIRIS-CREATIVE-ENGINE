#!/usr/bin/env python3
"""Restore exact historical Git objects locally; never fetch, checkout or update refs."""

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
import sys


PACK_NAME = 'original-commits-and-trees.pack'
PACK_BYTES = 63428
PACK_SHA256 = '1641623da0cb18aeb77050bfdd5db3ae6d8e3b3124c8c725f2e66b3f1cd08ea6'
PACK_OBJECTS = 271
ORIGINALS = [
    {
        'commit': '1e4ca6a85953f81e9f392e3cadf8a293d7acfed7',
        'tree': '49ade3105e04833af7fa31660dd05f4e19faa45c',
        'parent': '0d09e2304643aa68a915efd847db874b6105bddd',
    },
    {
        'commit': '14495ea87bbc5a4b3f72fafc2b7c4f974b6ebeef',
        'tree': '1ae4a9f0245408ff53a9f41eeb5f6f1740f613c9',
        'parent': '1e4ca6a85953f81e9f392e3cadf8a293d7acfed7',
    },
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', type=Path, default=Path.cwd(),
                        help='Existing complete Git clone; default: current directory.')
    parser.add_argument('--pack', type=Path,
                        default=Path(__file__).resolve().parents[2] /
                        'recovery-rc2-transport' / 'original-git' / PACK_NAME)
    parser.add_argument('--metadata', type=Path,
                        help='Exact metadata.json; default: beside the pack.')
    args = parser.parse_args()
    repository = args.repository.resolve()
    pack_path = args.pack.resolve()
    metadata_path = (args.metadata or pack_path.with_name('metadata.json')).resolve()
    report = {
        'kind': 'local-exact-original-git-object-restoration',
        'classification': 'nueva_evidencia',
        'observed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'repository': str(repository),
        'pack_path': str(pack_path),
        'metadata_path': str(metadata_path),
        'scope': 'Index exact recovered commit/tree objects, then verify both original identities, trees, parents and full Git object integrity.',
        'writes_requested': 'Git object store only, through git index-pack --stdin.',
        'ref_worktree_or_network_actions_requested': False,
        'commands': [],
        'identities': [],
        'status': 'FAIL',
    }
    environment = os.environ.copy()
    environment.update({
        'GIT_NO_REPLACE_OBJECTS': '1',
        'GIT_NO_LAZY_FETCH': '1',
        'GIT_TERMINAL_PROMPT': '0',
        'GIT_ALLOW_PROTOCOL': '',
        'GIT_OPTIONAL_LOCKS': '0',
    })

    def git(arguments, input_bytes=None, accepted_exit_codes=(0,)):
        command = ['git', '-c', 'gc.auto=0', '-c', 'maintenance.auto=false',
                   '-C', str(repository), *arguments]
        completed = subprocess.run(command, input=input_bytes, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, env=environment, check=False)
        stdout = completed.stdout.decode('utf-8', errors='replace')
        stderr = completed.stderr.decode('utf-8', errors='replace')
        report['commands'].append({'arguments': arguments, 'exit_code': completed.returncode,
                                   'stdout': stdout, 'stderr': stderr})
        if completed.returncode not in accepted_exit_codes:
            raise RuntimeError('Git command failed: ' + ' '.join(arguments))
        return stdout.strip()

    try:
        metadata_bytes = metadata_path.read_bytes()
        metadata = json.loads(metadata_bytes)
        pack_bytes = pack_path.read_bytes()
        pack_hash = hashlib.sha256(pack_bytes).hexdigest()
        expected_commits = [item['commit'] for item in ORIGINALS]
        if (metadata.get('pack') != PACK_NAME or metadata.get('bytes') != PACK_BYTES
                or metadata.get('sha256') != PACK_SHA256
                or metadata.get('objects') != PACK_OBJECTS
                or metadata.get('commits') != expected_commits):
            raise ValueError('Metadata does not describe the expected exact original object pack.')
        if len(pack_bytes) != PACK_BYTES or pack_hash != PACK_SHA256:
            raise ValueError('Pack size or SHA-256 differs from the verified original object backup.')
        signature, version, objects = struct.unpack('>4sII', pack_bytes[:12])
        if signature != b'PACK' or version not in (2, 3) or objects != PACK_OBJECTS:
            raise ValueError('Unexpected Git pack header or object count.')
        report['pack'] = {'bytes': len(pack_bytes), 'sha256': pack_hash, 'objects': objects,
                          'metadata_sha256': hashlib.sha256(metadata_bytes).hexdigest(),
                          'verified': True}
        report['git_directory'] = git(['rev-parse', '--absolute-git-dir'])
        if git(['rev-parse', '--is-shallow-repository']) != 'false':
            raise ValueError('A complete clone is required; this repository is shallow.')
        partial_configuration = git(
            ['config', '--get-regexp', r'^(extensions\.partialclone|remote\..*\.promisor)$'],
            accepted_exit_codes=(0, 1))
        if partial_configuration:
            raise ValueError('Use a complete clone without partial-clone or promisor configuration.')
        report['index_pack_result'] = git(['index-pack', '--stdin'], input_bytes=pack_bytes)
        for expected in ORIGINALS:
            commit = expected['commit']
            object_type = git(['cat-file', '-t', commit])
            tree = git(['rev-parse', commit + '^{tree}'])
            commit_and_parents = git(['rev-list', '--parents', '-n', '1', commit]).split()
            identity = {
                'commit': commit, 'object_type': object_type, 'tree': tree,
                'parents': commit_and_parents[1:], 'expected': expected,
                'pass': object_type == 'commit' and tree == expected['tree']
                        and commit_and_parents == [commit, expected['parent']],
            }
            report['identities'].append(identity)
            if not identity['pass']:
                raise ValueError('Original identity, tree or parent mismatch: ' + commit)
        git(['fsck', '--full', '--no-reflogs', *expected_commits])
        report['fsck_pass'] = True
        report['status'] = 'PASS'
    except (OSError, ValueError, RuntimeError, struct.error) as error:
        report['error'] = str(error)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report['status'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())

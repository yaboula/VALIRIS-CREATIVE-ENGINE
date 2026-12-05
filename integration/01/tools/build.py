#!/usr/bin/env python3
"""Build the integrated portable collection from immutable approved sources.

Reuse the Creative protected inventory and RC2's operational dependency closure.
Only administrative navigation/manifest projections are replaced, with exact
original bytes retained and a per-file provenance record. No host is installed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
INTEGRATION = HERE.parent
ROOT = INTEGRATION.parents[1]
BASE = '558b1c7ec45a7c4ed9dc1b2c8a5f61851ed58e38'
CREATIVE = '051a01726708b41572b0d70864e7a079ac48a73c'
RE_MISSION = 'realization-engine/mission-02/'
EXCLUDE = {'.git', 'node_modules', '__pycache__', '.pytest_cache', '.DS_Store'}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def base_inventory():
    found = {}
    for row in git('ls-tree', '-r', '-z', BASE).split(b'\0'):
        if not row:
            continue
        attributes, name = row.split(b'\t', 1)
        mode, kind, sha = attributes.decode().split()
        if kind != 'blob':
            raise ValueError('Unsupported canonical entry: ' + name.decode())
        found[name.decode()] = {'mode': mode, 'blob': sha}
    return found


def read_original(relative, inventory):
    p = ROOT / relative
    if relative not in inventory or p.is_symlink() or not p.is_file():
        raise ValueError('Source is absent, untracked, or unsafe: ' + relative)
    data = p.read_bytes()
    mode = '100755' if p.stat().st_mode & stat.S_IXUSR else '100644'
    if git_blob(data) != inventory[relative]['blob'] or mode != inventory[relative]['mode']:
        raise ValueError('Approved source bytes or mode changed: ' + relative)
    return data, mode


def selection():
    # A separate interpreter avoids collisions among the two original common.py/build.py modules.
    code = '''import importlib.util,json,sys
from pathlib import Path
root=Path(sys.argv[1])
path=root/'realization-engine/mission-02/resolution-rc2/distribution/build_operational.py'
spec=importlib.util.spec_from_file_location('canonical_rc2_operational',path)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
snapshots,modes,manifest,profile=module.select_sources()
print(json.dumps({'paths':sorted(str(p.relative_to(root)) for p in snapshots),'manifest':manifest,'profile':profile},ensure_ascii=False))
'''
    result = subprocess.run([sys.executable, '-c', code, str(ROOT)], capture_output=True, text=True, check=True)
    realization = json.loads(result.stdout)
    creative_base = json.loads((ROOT / 'collection/evidence/source-baseline.json').read_text())
    creative_paths = {e['path'] for e in creative_base['files']}
    for p in (ROOT / 'collection').rglob('*'):
        if p.is_file() and not any(part in EXCLUDE or part == '.build' for part in p.parts) and p.suffix not in ('.pyc', '.pyo'):
            creative_paths.add(p.relative_to(ROOT).as_posix())
    creative_paths.add('COLLECTION.md')
    chosen = creative_paths | set(realization['paths'])
    return sorted(chosen), creative_paths, realization


def source_identity(relative, data, inventory):
    return {'source': relative, 'source_commit': BASE if relative.startswith('realization-engine/') else CREATIVE,
            'source_git_blob': inventory[relative]['blob'], 'source_sha256': digest(data)}


def make_zip(root, target):
    if target.exists() or target.resolve().is_relative_to(root.resolve()):
        raise FileExistsError('Archive must be new and outside the packaged directory.')
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9, allowZip64=True) as archive:
        for p in sorted(root.rglob('*')):
            if p.is_file():
                info = zipfile.ZipInfo(p.relative_to(root).as_posix(), date_time=(2026, 12, 5, 0, 0, 0))
                info.create_system = 3
                info.external_attr = (p.stat().st_mode & 0xFFFF) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, p.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(target) as archive:
        if archive.testzip() is not None:
            raise ValueError('ZIP CRC verification failed.')
    return {'path': str(target), 'bytes': target.stat().st_size, 'sha256': digest(target.read_bytes())}


def build(output, archive=None):
    output = output.resolve()
    if output == ROOT or output in ROOT.parents or ROOT in output.parents:
        raise ValueError('Build into a new directory outside the source repository.')
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError('Output must be absent or empty; existing work is never overwritten.')
    if archive and archive.exists():
        raise FileExistsError('Archive already exists.')
    inventory = base_inventory()
    chosen, creative_paths, realization = selection()
    source_head = git('rev-parse', 'HEAD').decode().strip()
    source_dirty = bool(git('status', '--porcelain', '--untracked-files=normal'))
    output.mkdir(parents=True, exist_ok=True)
    entries, occupied, snapshots = [], set(), {}

    def write(relative, data, kind, mode='100644', **extra):
        if relative in occupied or relative.startswith('/') or '..' in Path(relative).parts:
            raise ValueError('Duplicate or unsafe distribution path: ' + relative)
        occupied.add(relative)
        p = output / relative
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        p.chmod(0o755 if mode == '100755' else 0o644)
        entries.append({'path': relative, 'bytes': len(data), 'sha256': digest(data),
                        'mode': mode, 'kind': kind, **extra})

    projections = {
        'README.md': 'root-README.md.txt',
        'AGENTS.md': 'root-AGENTS.md.txt',
        RE_MISSION + 'AGENTS.md': 'realization-AGENTS.md.txt',
        RE_MISSION + 'README.md': 'realization-README.md.txt',
        RE_MISSION + 'manifest.json': 'realization-manifest.json.txt',
    }
    for relative in chosen:
        data, mode = read_original(relative, inventory)
        snapshots[relative] = (data, mode)
        if relative not in projections:
            write(relative, data, 'byte-identical-source', mode, **source_identity(relative, data, inventory))

    originals = {}
    for relative, basename in projections.items():
        data, mode = read_original(relative, inventory)
        snapshots[relative] = (data, mode)
        preserved = 'provenance/original-navigation/' + basename
        identity = source_identity(relative, data, inventory)
        write(preserved, data, 'byte-identical-source', mode, **identity)
        originals[relative] = {**identity, 'original_preserved_at': preserved,
                               'reason': 'Administrative navigation/status projection for one autonomous integrated entry; intellectual sources unchanged.'}

    for p in sorted((INTEGRATION / 'entry').iterdir()):
        if not p.is_file():
            continue
        if p.name in projections:
            write(p.name, p.read_bytes(), 'administrative-projection', **originals[p.name])
        else:
            write(p.name, p.read_bytes(), 'integration-entry', source=str(p.relative_to(ROOT)))

    re_agents = '''# Realization dentro de VALIRIS integrado

La [entrada conjunta](../../START.md) sitúa este motor en la colección actual. La [orientación Realization](shared/orientation.md) mantiene sus cinco oficios y el [puente Creative](shared/creative-bridge.md) conserva intención y autoridad. Elige por necesidad concreta y conserva un contexto de proyecto; no hay una secuencia de cinco tareas.

Los documentos de construcción y sus ramas son antecedentes. La misión vigente permite utilizar ambos motores y no reactiva esas restricciones administrativas históricas. Las fuentes y sus reservas permanecen íntegras. Esta navegación se ha proyectado explícitamente; el original se conserva en el manifiesto de procedencia.
'''
    re_readme = '''# Realization Engine RC2 · componente íntegro de VALIRIS

Accede por la [entrada conjunta](../../START.md) o la [orientación Realization](shared/orientation.md). Las cinco especializaciones, doce referencias próximas, seis capítulos aplicados, 42 unidades históricas y las aplicaciones Claros/PULSO se conservan con sus fuentes originales.

El [perfil de selección](OPERATIONAL-PROFILE.json) procede del selector operativo RC2 sin modificar. El [manifiesto integrado](../../DISTRIBUTION.json) distingue originales y proyecciones. Los documentos históricos conservados identifican sus propias revisiones y no acreditan pruebas nuevas.

La [guía de uso conjunta](../../USAGE.md) contiene los comandos actuales de navegación y verificación. El verificador original de este motor espera su distribución de cinco entradas y permanece como instrumento histórico, sin aplicarse como verificador del conjunto de doce.
'''
    for relative, text in [(RE_MISSION + 'AGENTS.md', re_agents), (RE_MISSION + 'README.md', re_readme)]:
        write(relative, text.encode(), 'administrative-projection', **originals[relative])
    projected = realization['manifest']
    projected['integrated_entrypoint'] = '../../START.md'
    projected['integrated_context'] = 'Constituent metadata preserved; current joint scope and twelve-source catalog live at distribution root.'
    policy = projected.setdefault('distribution_policy', {})
    policy['historical_constituent_verifier'] = policy.get('verify_integrity_and_resources')
    policy['verify_integrity_and_resources'] = '../../tools/verify.py'
    policy['integrated_verification_command_from_mission_directory'] = 'python3 ../../tools/verify.py ../..'
    write(RE_MISSION + 'manifest.json', json_bytes(projected), 'administrative-projection', **originals[RE_MISSION + 'manifest.json'])
    write(RE_MISSION + 'OPERATIONAL-PROFILE.json', json_bytes(realization['profile']), 'reused-operational-selection')

    for name in ['catalog.py', 'verify.py', 'verify_portable_runtime.cjs']:
        source = HERE / name
        # All public commands invoke Python/Node explicitly; no executable bit
        # is needed, including after extraction on filesystems without Unix modes.
        write('tools/' + name, source.read_bytes(), 'integration-instrument', '100644', source=str(source.relative_to(ROOT)))
    for p in sorted((INTEGRATION / 'examples').rglob('*')):
        if p.is_file() and not any(part in EXCLUDE for part in p.parts) and p.suffix not in ('.pyc', '.pyo'):
            if p.is_symlink():
                raise ValueError('Example symlink is not transportable: ' + str(p))
            relative = 'examples/' + p.relative_to(INTEGRATION / 'examples').as_posix()
            mode = '100755' if p.stat().st_mode & stat.S_IXUSR else '100644'
            write(relative, p.read_bytes(), 'integration-realization', mode, source=str(p.relative_to(ROOT)))

    provenance = {
        'schema_version': 1, 'source_base': BASE, 'creative_source': CREATIVE,
        'creative_audit': '0b480053e4c03fd69d428c2c364fccea16ea0686',
        'realization_audit': 'a18748b226b825f27d772da2dd4ebf7ccb8829a9',
        'creative_selection': {'protected_originals': 417, 'files': len(creative_paths),
                               'rule': 'Complete approved Creative protected inventory plus full canonical collection and COLLECTION.md.'},
        'realization_selection': {'files': len(realization['paths']), 'coverage': realization['profile']['coverage'],
                                  'rule': 'Unmodified RC2 build_operational.py::select_sources() including complete local dependency closure.'},
        'deduplicated_original_selection': len(chosen), 'administrative_projections': originals,
        'intellectual_originals_modified': False, 'host_exposure_installed': False,
        'historical_monolithic_creative': 'Preserved as inert source, excluded from the twelve-entry active catalog.',
        'no_external_knowledge_download_needed': True,
        'historical_adapters': 'Per-skill original agents metadata remains source data. No .agents exposure is installed.',
    }
    write('provenance/INTEGRATION.json', json_bytes(provenance), 'integration-provenance')
    manifest = {
        'schema_version': 1, 'name': 'VALIRIS', 'version': 'integration-01',
        'kind': 'operational-portable-integrated-collection', 'entrypoint': 'START.md',
        'source_base': BASE, 'creative_source': CREATIVE, 'integration_source_commit_at_build': source_head,
        'source_worktree_dirty_at_build': source_dirty,
        'identity_note': 'Per-file bytes are authoritative for this build; the source commit is a construction reference, not a circular identifier for generated packages.',
        'files': sorted(entries, key=lambda x: x['path']),
        'manifest_self_hash': 'Excluded from its own file inventory; the external archive/release manifest hashes DISTRIBUTION.json and the complete ZIP.',
        'coverage': {'specializations': 12, 'creative': 7, 'realization': 5,
                     'creative_historical_units': 53, 'creative_enrichments': 8,
                     'realization_historical_units': 42, 'realization_applied_chapters': 6},
    }
    (output / 'DISTRIBUTION.json').write_bytes(json_bytes(manifest))
    for relative, (expected, mode) in snapshots.items():
        data, current_mode = read_original(relative, inventory)
        if data != expected or current_mode != mode:
            raise ValueError('Source changed during build: ' + relative)
    check = subprocess.run([sys.executable, str(HERE / 'verify.py'), str(output)], capture_output=True, text=True)
    try:
        verification = json.loads(check.stdout)
    except ValueError:
        verification = {'stdout': check.stdout, 'stderr': check.stderr}
    if check.returncode:
        raise RuntimeError('Integrated distribution verification failed:\n' + json.dumps(verification, ensure_ascii=False, indent=2))
    zipped = make_zip(output, archive.resolve()) if archive else None
    return {'status': 'PASS', 'output': str(output), 'source_commit': source_head,
            'files': len(entries) + 1, 'bytes': sum(x['bytes'] for x in entries) + (output / 'DISTRIBUTION.json').stat().st_size,
            'coverage': manifest['coverage'], 'verification': verification, 'archive': zipped}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--zip', type=Path)
    parser.add_argument('--plan', action='store_true')
    args = parser.parse_args()
    if args.plan:
        paths, creative, realization = selection()
        result = {'canonical_union': len(paths), 'creative': len(creative),
                  'realization': len(realization['paths']), 'realization_coverage': realization['profile']['coverage']}
    else:
        if args.out is None:
            parser.error('--out is required unless --plan is selected')
        result = build(args.out, args.zip)
    print(json.dumps(result, ensure_ascii=False, indent=2))

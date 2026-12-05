#!/usr/bin/env python3
"""Package the integration development dossier and split exact release archives.

Recovery reuses the unmodified RC2 materialize_archive.py. No credential, remote
mutation, arbitrary source rebuilding or modification of an approved input occurs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[3]
INTEGRATION = ROOT / 'integration/01'
BASE = '558b1c7ec45a7c4ed9dc1b2c8a5f61851ed58e38'
RECOVERER = 'realization-engine/mission-02/scripts/materialize_archive.py'
PART_BYTES = 4 * 1024 * 1024


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def member(archive, name, data, mode='100644'):
    info = zipfile.ZipInfo(name, date_time=(2026, 12, 5, 0, 0, 0))
    info.create_system = 3
    info.external_attr = (0o100755 if mode == '100755' else 0o100644) << 16
    info.compress_type = zipfile.ZIP_DEFLATED
    archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def development(commit, output):
    if output.exists():
        raise FileExistsError('Refusing to overwrite an existing development archive.')
    output.parent.mkdir(parents=True, exist_ok=True)
    records = []
    start = f'''# Expediente de desarrollo · VALIRIS Integration 01

Este expediente conserva las fuentes nuevas de integración, la misión, decisiones,
estudios, instrumentos, realizaciones y sus estados anteriores, resultados brutos,
revisiones y ambas auditorías independientes completas. Corresponde al commit
`{commit}`. No es el paquete que debe cargarse para trabajar: la distribución
`VALIRIS_Integration_01_operational.zip` contiene la entrada autónoma y todo el
conocimiento operativo de ambos motores.

## Qué está conservado y dónde

- La carpeta `integration/01/` contiene la construcción completa de esta integración.
- `DEVELOPMENT-MANIFEST.json` identifica sus archivos y los blobs del commit fuente.
- Las auditorías completas se conservan en `integration/01/development/canonical-audits/`.
- Las fuentes canónicas y sus antecedentes permanecen sin cambios en el repositorio,
  con base `{BASE}`; su contenido operativo íntegro está también en el ZIP operativo.
- Los grandes archivos históricos de publicaciones RC2 no se duplican en este ZIP:
  permanecen recuperables en el árbol canónico y sus destinos originales, con los
  manifiestos existentes. Este expediente es completo para la nueva integración;
  no se presenta como una copia autónoma de toda la historia Git anterior.

## Reconstruir exactamente desde el repositorio

```bash
git clone https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE.git valiris
cd valiris
git checkout --detach {commit}
python3 integration/01/tools/build.py --out ../VALIRIS-Integration-01 --zip ../VALIRIS_Integration_01_operational.zip
```

La construcción exige las fuentes canónicas y sus objetos Git para comprobar
identidades; el paquete operativo se utiliza sin Git ni acceso de red. Las plantillas
de `entry/` se colocan en su raíz al construir. Los resultados nuevos de pruebas
deben escribirse separados de la evidencia histórica conservada.

El informe al propietario y los recibos de publicación final acompañan los paquetes
como archivos de cierre; no se introducen a posteriori dentro de ZIPs congelados.
La integridad de este manifiesto se comprueba por el SHA-256 externo del ZIP.
'''.encode('utf-8')
    with zipfile.ZipFile(output, 'x', zipfile.ZIP_DEFLATED, compresslevel=9, allowZip64=True) as archive:
        for row in git('ls-tree', '-r', '-z', commit, '--', 'integration/01').split(b'\0'):
            if not row:
                continue
            attrs, raw_name = row.split(b'\t', 1)
            mode, kind, blob = attrs.decode().split()
            name = raw_name.decode()
            if name.startswith(('integration/01/releases/', 'integration/01/operational/')):
                continue
            if kind != 'blob' or mode not in ('100644', '100755'):
                raise ValueError('Unsafe source entry: ' + name)
            data = git('cat-file', 'blob', blob)
            member(archive, name, data, mode)
            records.append({'path': name, 'bytes': len(data), 'sha256': sha256(data), 'mode': mode,
                            'source_commit': commit, 'source_git_blob': blob})
        member(archive, 'DEVELOPMENT-START.md', start)
        records.append({'path': 'DEVELOPMENT-START.md', 'bytes': len(start), 'sha256': sha256(start),
                        'mode': '100644', 'kind': 'generated-development-entry'})
        member(archive, 'DEVELOPMENT-MANIFEST.json', encode({'schema_version': 1, 'source_commit': commit,
               'canonical_base': BASE, 'scope': 'Complete integration dossier; canonical repository history is preserved separately, not silently omitted or represented as a self-contained Git backup.', 'files': records}))
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None:
            raise ValueError('Development ZIP CRC failed.')
        index = json.loads(archive.read('DEVELOPMENT-MANIFEST.json'))
        if set(archive.namelist()) != {x['path'] for x in index['files']} | {'DEVELOPMENT-MANIFEST.json'}:
            raise ValueError('Development inventory mismatch.')
        for item in index['files']:
            content = archive.read(item['path'])
            if len(content) != item['bytes'] or sha256(content) != item['sha256']:
                raise ValueError('Development member mismatch: ' + item['path'])
    return {'file': output.name, 'bytes': output.stat().st_size, 'sha256': sha256(output.read_bytes()),
            'members': len(records) + 1, 'profile': 'development-integration-dossier'}


def split_archive(archive, label, releases, source_commit):
    if label not in ('operational', 'development', 'closure'):
        raise ValueError('Unknown release profile.')
    data = archive.read_bytes()
    parts = []
    for i, offset in enumerate(range(0, len(data), PART_BYTES), 1):
        chunk = data[offset:offset + PART_BYTES]
        name = f'{archive.name}.part-{i:03d}'
        target = releases / name
        if target.exists() and target.read_bytes() != chunk:
            raise FileExistsError('Part already exists with different bytes: ' + name)
        target.write_bytes(chunk)
        parts.append({'path': 'releases/' + name, 'bytes': len(chunk), 'sha256': sha256(chunk)})
    index = {'format': 'valiris-archive-parts-v1', 'output': 'releases/' + archive.name,
             'bytes': len(data), 'sha256': sha256(data), 'parts': parts,
             'provenance': {'source_commit': source_commit, 'profile': label, 'original_zip_not_recompressed': True},
             'materialize_from_repository_root': f'python3 integration/01/releases/materialize_archive.py integration/01/releases/{label}.parts.json'}
    path = releases / f'{label}.parts.json'
    if path.exists() and path.read_bytes() != encode(index):
        raise FileExistsError('Different release index already exists.')
    path.write_bytes(encode(index))
    return {'profile': label, 'file': archive.name, 'bytes': len(data), 'sha256': sha256(data),
            'parts': len(parts), 'parts_index': 'releases/' + path.name}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-commit', required=True)
    parser.add_argument('--development-out', type=Path)
    parser.add_argument('--operational', type=Path)
    parser.add_argument('--split-development', type=Path)
    parser.add_argument('--closure', type=Path)
    args = parser.parse_args()
    git('cat-file', '-e', args.source_commit + '^{commit}')
    result = {'source_commit': args.source_commit, 'packages': []}
    if args.development_out:
        result['development_archive'] = development(args.source_commit, args.development_out)
    if any((args.operational, args.split_development, args.closure)):
        releases = INTEGRATION / 'releases'
        releases.mkdir(parents=True, exist_ok=True)
        original = git('show', BASE + ':' + RECOVERER)
        (releases / 'materialize_archive.py').write_bytes(original)
        result['reused_recoverer'] = {'source': RECOVERER, 'source_commit': BASE, 'sha256': sha256(original)}
        for label, p in [('operational', args.operational), ('development', args.split_development), ('closure', args.closure)]:
            if p:
                result['packages'].append(split_archive(p, label, releases, args.source_commit))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

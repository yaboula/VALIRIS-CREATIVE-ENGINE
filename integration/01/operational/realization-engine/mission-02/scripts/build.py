#!/usr/bin/env python3
"""Build a portable Realization workspace with complete protected heritage."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
from common import MISSION, ROOT, LINK, links, read_json, sha256, write_json
from materialize_archive import confined_path, inspect_archive

EXCLUDE = {'dist', 'releases', 'node_modules', '__pycache__', '.pytest_cache', '.git'}
PROTECTED_PREFIXES = ('research/piece-08/', 'realization-engine/')
BASELINE = Path('realization-engine/mission-02/evidence/source-baseline.json')


def excluded(path, materialized_outputs=frozenset()):
    """Evidence logs remain sources; only npm diagnostic logs are excluded."""
    relative = path.relative_to(ROOT)
    return (path.resolve() in materialized_outputs
            or any(part in EXCLUDE for part in relative.parts)
            or path.suffix in ('.pyc', '.pyo')
            or path.name.startswith('npm-debug.log'))


def file_mode(path):
    return '120000' if path.is_symlink() else ('100755' if path.stat().st_mode & stat.S_IXUSR else '100644')


def blob_sha(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def local_dependencies(path, data, materialized_outputs=frozenset()):
    """Close actual Markdown links; historical HTML snapshots stay byte-identical."""
    if path.suffix.lower() != '.md':
        return []
    found = []
    for filename, _, target in links(data.decode('utf-8')):
        if not filename:
            continue
        candidate = (path.parent / filename).resolve()
        if not candidate.is_relative_to(ROOT):
            raise ValueError(f'Markdown dependency escapes source root: {path.relative_to(ROOT)} -> {target}')
        if not candidate.exists():
            raise FileNotFoundError(f'Missing Markdown dependency: {path.relative_to(ROOT)} -> {target}')
        if excluded(candidate, materialized_outputs):
            raise ValueError(f'Markdown dependency points into excluded runtime/output: {target}')
        if candidate.is_file():
            found.append(candidate)
        elif candidate.is_dir():
            found.extend(p.resolve() for p in candidate.rglob('*') if p.is_file() and not excluded(p, materialized_outputs))
    return found


def rebase(text, source, dest, skill_source=None, skill_dest=None):
    def replace(match):
        raw = match.group(1) or match.group(2)
        if re.match(r'[a-zA-Z][\w+.-]*:', raw) or raw.startswith(('#', '//')):
            return match.group()
        target, separator, anchor = raw.partition('#')
        absolute = (ROOT / source.parent / target).resolve()
        if not absolute.is_relative_to(ROOT):
            return match.group()
        relative = absolute.relative_to(ROOT)
        if skill_source and relative.is_relative_to(skill_source):
            relative = skill_dest / relative.relative_to(skill_source)
        changed = os.path.relpath(relative, dest.parent).replace(os.sep, '/')
        changed += separator + anchor if separator else ''
        return match.group().replace('(' + raw + ')', '(' + changed + ')')
    return LINK.sub(replace, text)


def build(output, archive=None):
    output = Path(output).resolve()
    archive = Path(archive).resolve() if archive else None
    if output == ROOT or output in ROOT.parents or output == MISSION:
        raise ValueError('Unsafe output directory')
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError('Output must be absent or empty; existing work is not overwritten')
    if archive and (archive.exists() or archive.is_relative_to(output)):
        raise FileExistsError('Archive must be new and outside its source output directory')

    declared = read_json(MISSION / 'manifest.json')
    split_archives = [inspect_archive(confined_path(MISSION, name), MISSION)
                      for name in declared.get('materialized_archives', [])]
    materialized_outputs = {confined_path(MISSION, entry['output']).resolve() for entry in split_archives}
    for entry in split_archives:
        resources = [entry['manifest'], *(part['path'] for part in entry['parts'])]
        if any(excluded(confined_path(MISSION, name), materialized_outputs) for name in resources):
            raise ValueError('Declared archive index/parts cannot live in excluded output or runtime paths')
    baseline = read_json(ROOT / BASELINE)
    protected = {item['path']: item for item in baseline['files']
                 if item['path'].startswith(PROTECTED_PREFIXES)}
    if not protected or any(p.startswith('realization-engine/mission-02/') for p in protected):
        raise ValueError('Baseline must identify the complete protected heritage before Mission 2')

    seeds = {p.resolve() for p in MISSION.rglob('*') if p.is_file() and not excluded(p, materialized_outputs)}
    # These complete baseline inventories include implicit code/data dependencies.
    seeds.update(ROOT / relative for relative in protected)
    pending = list(seeds)
    snapshots = {}
    modes = {}
    while pending:
        source = pending.pop()
        if source in snapshots:
            continue
        if not source.is_relative_to(ROOT) or source.is_symlink() or not source.is_file():
            raise ValueError(f'Unsupported or unavailable source: {source}')
        snapshots[source] = source.read_bytes()
        modes[source] = file_mode(source)
        pending.extend(p for p in local_dependencies(source, snapshots[source], materialized_outputs) if p not in snapshots)

    for relative, expected in protected.items():
        source = ROOT / relative
        if blob_sha(snapshots[source]) != expected['sha'] or modes[source] != expected['mode']:
            raise ValueError(f'Protected baseline blob or mode changed: {relative}')
    changed = [str(p.relative_to(ROOT)) for p, data in snapshots.items()
               if not p.is_file() or p.read_bytes() != data or file_mode(p) != modes[p]]
    if changed:
        raise RuntimeError('Sources changed while selecting distribution: ' + ', '.join(changed))

    manifest = json.loads(snapshots[MISSION / 'manifest.json'])
    files = []
    occupied = set()

    def write(relative, data, kind, source=None, mode='100644', extra=None):
        name = relative.as_posix()
        if name in occupied:
            raise ValueError(f'Distribution path collision: {name}')
        occupied.add(name)
        destination = output / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        destination.chmod(0o755 if mode == '100755' else 0o644)
        entry = {'path': name, 'sha256': sha256(destination), 'bytes': len(data), 'mode': mode, 'kind': kind}
        if source:
            entry['source'] = source.as_posix()
        if extra:
            entry.update(extra)
        files.append(entry)

    for source in sorted(snapshots):
        relative = source.relative_to(ROOT)
        if relative.as_posix() in ('AGENTS.md', 'START.md', 'DISTRIBUTION.json') or relative.parts[:2] == ('.agents', 'skills'):
            raise ValueError(f'Historical source would collide with Realization entry points: {relative}')
        extra = {'baseline_git_blob': protected[relative.as_posix()]['sha']} if relative.as_posix() in protected else None
        write(relative, snapshots[source], 'byte-identical-source', relative, modes[source], extra)

    for spec in manifest['specializations']:
        canonical = (MISSION / spec['path']).relative_to(ROOT)
        exposed = Path('.agents/skills') / spec['name']
        for source in sorted(p for p in snapshots if p.is_relative_to(ROOT / canonical)):
            original = source.relative_to(ROOT)
            relative = exposed / source.relative_to(ROOT / canonical)
            data = snapshots[source]
            if source.suffix == '.md':
                data = rebase(data.decode('utf-8'), original, relative, canonical, exposed).encode('utf-8')
            write(relative, data, 'native-discovery-copy-rebased-links', original, modes[source])

    orientation = (MISSION / 'shared/orientation.md').relative_to(ROOT)
    text = '<!-- Generated Realization orientation; historical instruction files are source material, not reactivated workflows. -->\n\n'
    text += rebase(snapshots[ROOT / orientation].decode('utf-8'), orientation, Path('AGENTS.md'))
    write(Path('AGENTS.md'), text.encode('utf-8'), 'orientation-rebased-links', orientation)
    start = '''# VALIRIS Realization Engine

Extraer este paquete en una carpeta nueva **fuera del repositorio VALIRIS original** y abrir esa carpeta como raíz de trabajo. Así se evita heredar la orientación Creative del repositorio padre. Si el anfitrión aplica instrucciones desde carpetas antecesoras, escoger también una ubicación sin instrucciones ajenas en esos antecesores.

Leer [la orientación Realization](AGENTS.md) y [la entrada de la colección](realization-engine/mission-02/README.md). Conservar este espacio completo: las cinco entradas de `.agents/skills/` son copias generadas cuyos enlaces apuntan al soporte incluido. Una carpeta de skill aislada no es el paquete. No se ha instalado nada en una cuenta personal ni se ha probado la selección automática por un anfitrión.

## Comprobaciones distintas

Desde la raíz extraída, verificar hashes, los paquetes históricos completos y **todos los enlaces y anclas Markdown distribuidos**:

```bash
python3 realization-engine/mission-02/scripts/verify_distribution.py .
```

Comprobar por separado la estructura editorial, metadatos y correspondencias de las especializaciones:

```bash
python3 realization-engine/mission-02/scripts/validate.py --no-preservation
```

`--no-preservation` omite el baseline completo de 582 archivos del repositorio original. La verificación de distribución sí coteja los blobs del patrimonio P08 y Realization anterior incluidos en el paquete. Ninguna de estas comprobaciones acredita ejecución de aplicaciones, calidad artística, descubrimiento nativo ni recepción con personas.

Catálogo explícito: `python3 realization-engine/mission-02/scripts/catalog.py`. Los HTML, datos y scripts históricos se conservan; la verificación Markdown no afirma resolver dependencias arbitrarias de código ni reparar enlaces internos de capturas HTML históricas.
'''
    if split_archives:
        start += '\n## Trazas originales divididas por transporte\n\n'
        start += 'Los enlaces documentales llevan al índice de partes. El verificador comprueba sus tamaños, SHA-256 individuales y el SHA-256 total concatenado; el ZIP materializado es opcional y no se duplica dentro del paquete. Para abrir una traza, reconstruir localmente sus bytes originales desde esta raíz:\n\n'
        for entry in split_archives:
            index = (MISSION.relative_to(ROOT) / entry['manifest']).as_posix()
            start += f'```bash\npython3 realization-engine/mission-02/scripts/materialize_archive.py {index}\n```\n\n'
        start += 'La división responde al límite de transporte de 16 MiB de la herramienta GitHub para una carga codificada en base64; no a una denegación de permisos. La utilidad no usa red, no instala nada y rechaza sobrescribir un archivo distinto.\n'
    write(Path('START.md'), start.encode('utf-8'), 'generated-start')

    try:
        head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    except (OSError, subprocess.SubprocessError):
        head = None
    files.sort(key=lambda item: item['path'])
    distribution = {
        'kind': 'complete-portable-workspace', 'version': manifest['version'], 'status': manifest['status'],
        'source_base': manifest['base_commit'], 'source_git_head_at_build': head,
        'content_authority': 'Individual SHA256 entries, including uncommitted source state if present; not a signature.',
        'no_personal_installation': True, 'native_discovery_is_not_execution_or_quality': True,
        'historical_files_copied': sum(not x['path'].startswith('realization-engine/mission-02/') and x['kind'] == 'byte-identical-source' for x in files),
        'protected_heritage': {'baseline': BASELINE.as_posix(), 'prefixes': list(PROTECTED_PREFIXES),
                              'required_files': len(protected), 'verified_git_blobs_and_modes': len(protected)},
        'markdown_scope': 'Every distributed .md file, including canonical, historical and generated discovery resources.',
        'excluded_runtime_or_output_directories': sorted(EXCLUDE),
        'evidence_logs_included': True, 'excluded_diagnostic_log_pattern': 'npm-debug.log*',
        'materialized_archives': [{'manifest': entry['manifest'], 'output': entry['output'],
                                  'bytes': entry['bytes'], 'sha256': entry['sha256'],
                                  'parts': entry['parts'], 'output_optional': True} for entry in split_archives],
        'files': files,
    }
    write_json(output / 'DISTRIBUTION.json', distribution)
    from verify_distribution import verify
    verification = verify(output)
    if verification['status'] != 'PASS':
        raise ValueError('Built distribution failed integrity/resource verification: ' + json.dumps(verification['errors'], ensure_ascii=False))
    if archive:
        archive.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(archive, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
            for source in sorted(output.rglob('*')):
                if not source.is_file():
                    continue
                info = zipfile.ZipInfo(source.relative_to(output).as_posix(), date_time=(2026, 12, 3, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (source.stat().st_mode & 0xFFFF) << 16
                bundle.writestr(info, source.read_bytes())
    return {'output': str(output), 'files': len(files), 'native_entries': len(manifest['specializations']),
            'protected_heritage_files': len(protected), 'historical_files_copied': distribution['historical_files_copied'],
            'bytes': sum(item['bytes'] for item in files), 'verification': verification,
            'archive': str(archive) if archive else None, 'archive_sha256': sha256(archive) if archive else None}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--zip', type=Path)
    args = parser.parse_args()
    print(json.dumps(build(args.out, args.zip), ensure_ascii=False, indent=2))

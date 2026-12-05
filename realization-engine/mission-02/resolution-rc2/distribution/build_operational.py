#!/usr/bin/env python3
"""Build the operational profile through the unchanged, verified development builder.

Knowledge and historical sources remain byte-identical. Selection closes every
local Markdown dependency and every reachable declared split archive. Only the
administrative package manifest and navigation are explicit generated projections.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
MISSION = HERE.parents[1]
ROOT = MISSION.parents[1]
sys.path.insert(0, str(MISSION / 'scripts'))
import build as development
from common import read_json, write_json
from materialize_archive import confined_path, inspect_archive
from verify_distribution import verify

sha_bytes = lambda data: hashlib.sha256(data).hexdigest()
PROFILE_PATH = Path('realization-engine/mission-02/OPERATIONAL-PROFILE.json')
MISSION_PATH = Path('realization-engine/mission-02')
MANIFEST_PATH = MISSION_PATH / 'manifest.json'
README_PATH = MISSION_PATH / 'README.md'
# These are source instruments, not snapshots in historical execution directories.
RC2_INSTRUMENTS = (
    'resolution-rc2/header/verify-header.cjs',
    'resolution-rc2/persistence/verify.cjs',
    'resolution-rc2/persistence-regression/verify.cjs',
    'resolution-rc2/persistence-regression/probe-recovery-envelope.cjs',
    'resolution-rc2/knowledge/verify_knowledge.py',
    'resolution-rc2/knowledge/baseline.json',
    'resolution-rc2/knowledge/semantic-review.json',
    'resolution-rc2/distribution/build_operational.py',
)


def select_sources():
    declared = read_json(MISSION / 'manifest.json')
    baseline = read_json(ROOT / development.BASELINE)
    protected = {item['path']: item for item in baseline['files']
                 if item['path'].startswith(development.PROTECTED_PREFIXES)}
    if len(protected) != 279:
        raise ValueError('The RC2 profile expects the 279 complete protected P08/M1 files; inspect any change.')
    declared_archives = {confined_path(MISSION, name): name for name in declared.get('materialized_archives', [])}
    # Excluding a materialized duplicate never excludes the indexed original parts.
    materialized_outputs = {confined_path(MISSION, read_json(index)['output']) for index in declared_archives}
    seeds = {ROOT / name for name in protected}
    for folder in ('skills', 'shared', 'adapters', 'scripts'):
        seeds.update(p for p in (MISSION / folder).rglob('*') if p.is_file() and not development.excluded(p, materialized_outputs))
    seeds.update(MISSION / name for name in (
        'manifest.json', 'package.json', 'package-lock.json',
        'evidence/source-baseline.json', 'evidence/heritage-correspondence.json',
    ))
    # Runtime/data assets are selected in full, even if they are implicit code dependencies.
    seeds.update(p for p in (MISSION / 'cases').rglob('*') if p.is_file() and p.suffix.lower() != '.md' and not development.excluded(p, materialized_outputs))
    for relative in RC2_INSTRUMENTS:
        source = MISSION / relative
        if not source.is_file():
            raise FileNotFoundError('Required current RC2 instrument is absent: ' + relative)
        seeds.add(source)
    before = MISSION / 'resolution-rc2/header/rc1-sources'
    if before.is_dir():
        seeds.update(p for p in before.iterdir() if p.is_file())
    snapshots, modes, reasons, archives = {}, {}, {}, {}
    for source in sorted(seeds):
        name = source.relative_to(ROOT).as_posix()
        reasons[name] = {'kind':'complete-protected-baseline' if name in protected else 'operational-seed'}
    pending = sorted(seeds)
    while pending:
        source = pending.pop().resolve()
        if source in snapshots:
            continue
        if not source.is_relative_to(ROOT) or source.is_symlink() or not source.is_file():
            raise ValueError(f'Unsupported source: {source}')
        snapshots[source] = source.read_bytes()
        modes[source] = development.file_mode(source)
        dependencies = development.local_dependencies(source, snapshots[source], materialized_outputs)
        if source in declared_archives:
            archive = inspect_archive(source, MISSION)
            archives[source] = archive
            for part in archive['parts']:
                dependency = confined_path(MISSION, part['path'])
                dependencies.append(dependency)
                reasons.setdefault(dependency.relative_to(ROOT).as_posix(), {'kind':'reachable-split-archive-part','from':source.relative_to(ROOT).as_posix()})
        for dependency in sorted(set(dependencies)):
            reasons.setdefault(dependency.relative_to(ROOT).as_posix(), {'kind':'local-markdown-dependency','from':source.relative_to(ROOT).as_posix()})
            if dependency not in snapshots:
                pending.append(dependency)
    for name, expected in protected.items():
        source = ROOT / name
        if development.blob_sha(snapshots[source]) != expected['sha'] or modes[source] != expected['mode']:
            raise ValueError('Protected source changed: ' + name)
    if MISSION / 'README.md' in snapshots:
        raise ValueError('Operational closure now reaches the development README. Review the dependency before replacing its navigation.')
    group_bytes, group_count = collections.Counter(), collections.Counter()
    for source, data in snapshots.items():
        name = source.relative_to(ROOT).as_posix()
        group = ('mission02-referenced-evidence' if name.startswith('realization-engine/mission-02/evidence/')
                 else 'mission02-operational' if name.startswith('realization-engine/mission-02/')
                 else 'protected-P08' if name.startswith('research/piece-08/') else 'other-local-foundations')
        group_bytes[group] += len(data)
        group_count[group] += 1
    old_archives = declared.get('materialized_archives', [])
    selected_archives = sorted(declared_archives[source] for source in archives)
    projected_manifest = json.loads(json.dumps(declared))
    projected_manifest['materialized_archives'] = selected_archives
    projected_manifest['distribution_profile'] = 'operational-with-complete-local-intellectual-closure'
    projected_manifest['source_manifest_sha256'] = sha_bytes(snapshots[MISSION / 'manifest.json'])
    external_records = {key: projected_manifest.pop(key) for key in ('resolution', 'owner_report', 'closure_record') if key in projected_manifest}
    if external_records:
        projected_manifest['development_records'] = {
            'scope': 'Paths in the separate complete development dossier, not local links in this operational profile.',
            'paths': external_records,
        }
    projected_manifest['distribution'] = 'Operational workspace with complete protected P08/M1 heritage, intellectual local-link closure, applications and active instruments; development evidence is selected only when required by those dependencies.'
    projected_manifest['distribution_policy'] = {
        **declared.get('distribution_policy', {}),
        'evidence_selection':'Only local dependencies reached from operational seeds; no remote redirection.',
        'preserve_evidence_logs':'All selected source bytes are unchanged; unreferenced development logs are outside this profile.',
    }
    profile = {
        'schemaVersion':1,
        'profile':'operational',
        'version':declared['version'],
        'source_manifest_sha256':projected_manifest['source_manifest_sha256'],
        'source_base':declared['base_commit'],
        'coverage':{
            'specializations':len(declared['specializations']),
            'proximal_references':len(list((MISSION / 'skills').glob('*/references/*.md'))),
            'applied_mission01_chapters':len(list((ROOT / 'realization-engine/knowledge').glob('*.md'))),
            'historical_units':len(read_json(MISSION / 'evidence/heritage-correspondence.json')['units']),
            'complete_protected_files':len(protected),
            'applications':['Claros','PULSO'],
        },
        'selection':{'files':len(snapshots),'bytes':sum(map(len,snapshots.values())),
                     'groups':{name:{'files':group_count[name],'bytes':group_bytes[name]} for name in sorted(group_count)},
                     'reasons':dict(sorted(reasons.items()))},
        'selected_materialized_archives':selected_archives,
        'excluded_materialized_archives':sorted(set(old_archives)-set(selected_archives)),
        'development_administrative_records_outside_profile':external_records,
        'policy':{
            'intellectual_sources_edited':False,
            'local_markdown_destinations_closed':True,
            'links_redirected_to_network':False,
            'historical_context_is_current_evidence':False,
            'unreferenced_mission02_and_rc2_results_included':False,
            'independent_m3_exercises_adopted_as_candidate':False,
            'reason_referenced_traces_remain':'Their indexes or files are actual local Markdown dependencies of the unchanged knowledge/case resources. Keeping them avoids a broken or silently remote path.',
            'development_profile':'Use scripts/build.py from the complete source repository for the full development dossier. The operational profile cannot reconstruct omitted development evidence.',
        },
    }
    try:
        profile['source_git_head_at_selection'] = subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True,stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.SubprocessError):
        profile['source_git_head_at_selection'] = None
    if profile['coverage'] != {'specializations':5,'proximal_references':12,'applied_mission01_chapters':6,'historical_units':42,'complete_protected_files':279,'applications':['Claros','PULSO']}:
        raise ValueError('Unexpected intellectual coverage: ' + repr(profile['coverage']))
    return snapshots, modes, projected_manifest, profile


def assert_unchanged(snapshots, modes):
    changed = [p.relative_to(ROOT).as_posix() for p,data in snapshots.items()
               if not p.is_file() or p.read_bytes()!=data or development.file_mode(p)!=modes[p]]
    if changed:
        raise RuntimeError('Source changed during profile construction: ' + ', '.join(changed))


def operational_readme(version):
    return f'''# VALIRIS Realization Engine · {version}

## Perfil operativo con conocimiento local completo

Este perfil conserva las cinco [especializaciones](shared/orientation.md), sus doce recursos próximos, [adaptadores](adapters/README.md), [puente con Creative](shared/creative-bridge.md), seis capítulos aplicados de Misión 1 y las 42 unidades históricas mediante el [índice de patrimonio](shared/heritage-index.md). Los 279 originales protegidos de P08 y Realization anterior están completos. Ningún enlace local incluido se transforma en un destino remoto para adelgazar el paquete.

El [recibo de selección](OPERATIONAL-PROFILE.json) distingue archivos operativos, fundamentos y evidencias conservadas por dependencia. Los documentos históricos de los casos explican decisiones y ejecuciones de RC1; **no acreditan por sí mismos las nuevas fuentes RC2**. La identidad de la candidata empaquetada está en los hashes individuales de `DISTRIBUTION.json`. El expediente completo de desarrollo conserva los informes y pruebas de resolución, las versiones anteriores y la auditoría M3 íntegra; esos resultados no se vuelven instrucciones ni nuevas aplicaciones de la colección.

### Usar la colección

Leer [orientación común](shared/orientation.md) y el núcleo que ayude al encargo. El catálogo sigue disponible:

```bash
python3 realization-engine/mission-02/scripts/catalog.py
```

La lectura por archivos no acredita selección nativa automática. Las entradas de `.agents/skills/` son copias generadas con enlaces rebasados hacia el mismo conocimiento local.

### Abrir las aplicaciones

Desde la raíz del paquete:

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory realization-engine/mission-02/cases
```

Abrir `http://127.0.0.1:8765/`. Claros y PULSO son aplicaciones locales de demostración con datos ficticios. El origen del navegador delimita el almacenamiento; un cambio de puerto u origen no traslada los datos. El almacenamiento local no equivale a copia remota ni resiste necesariamente el borrado de datos del navegador.

### Comprobar el paquete y reproducir

```bash
python3 realization-engine/mission-02/scripts/verify_distribution.py .
python3 realization-engine/mission-02/scripts/validate.py --no-preservation
```

Los instrumentos necesitan las dependencias opcionales fijadas y un Chromium autorizado. Desde `realization-engine/mission-02/`:

```bash
npm ci --ignore-scripts --no-audit --no-fund
BROWSER_EXECUTABLE=/ruta/autorizada/chromium node cases/pulso/verify-reconstruction.cjs corrida-nueva
BROWSER_EXECUTABLE=/ruta/autorizada/chromium node resolution-rc2/persistence/verify.cjs
BROWSER_EXECUTABLE=/ruta/autorizada/chromium node resolution-rc2/persistence-regression/verify.cjs
BROWSER_EXECUTABLE=/ruta/autorizada/chromium node resolution-rc2/header/verify-header.cjs after
```

El resolvedor común acepta `BROWSER_EXECUTABLE`, luego el alias compatible `VALIRIS_BROWSER_PATH`, y, sin ambos, Chromium gestionado por Playwright. No sustituye una configuración explícita que falla. `node scripts/prepare-browser.cjs` puede preparar el paquete opcional Linux en un entorno compatible; usar la ruta devuelta explícitamente. Las salidas nuevas se conservan separadas de las históricas. Los runners históricos citados en las fichas permanecen como fuentes originales y pueden exigir los hashes de su revisión; los comandos RC2 de este apartado son los instrumentos actuales.

### Alcance de la separación

El perfil operativo omite evidencia de desarrollo no alcanzada por los recursos elegidos, incluidos los resultados M3 y matrices RC2; conserva la evidencia histórica que sí es una dependencia local. No es un expediente completo de cierre. No acredita activación nativa, eficacia comparativa, recepción humana o percepción audiovisual. Las anomalías históricas conservan sus límites.
'''


def build_operational(output, archive=None):
    output = Path(output).resolve()
    archive = Path(archive).resolve() if archive else None
    allowed_dist = MISSION / 'dist'
    if output == ROOT or output in ROOT.parents or (output.is_relative_to(ROOT) and not output.is_relative_to(allowed_dist)):
        raise ValueError('Output must be outside the source repository or inside mission-02/dist/.')
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise FileExistsError('Output must be absent or empty; existing work is not overwritten.')
    if archive and (archive.exists() or archive.is_relative_to(output) or (archive.is_relative_to(ROOT) and not archive.is_relative_to(allowed_dist))):
        raise FileExistsError('Archive must be new, outside its output directory, and outside sources or inside dist/.')
    snapshots, modes, manifest, profile = select_sources()
    assert_unchanged(snapshots,modes)
    with tempfile.TemporaryDirectory(prefix='valiris-operational-stage-') as name:
        stage = Path(name)
        for source,data in snapshots.items():
            destination = stage / source.relative_to(ROOT)
            destination.parent.mkdir(parents=True,exist_ok=True)
            destination.write_bytes(data)
            destination.chmod(0o755 if modes[source]=='100755' else 0o644)
        write_json(stage / MANIFEST_PATH,manifest)
        write_json(stage / PROFILE_PATH,profile)
        (stage / README_PATH).write_text(operational_readme(manifest['version']),encoding='utf-8')
        command = [sys.executable,str(stage / MISSION_PATH / 'scripts/build.py'),'--out',str(output)]
        completed = subprocess.run(command,cwd=stage,capture_output=True,text=True)
        if completed.returncode:
            raise RuntimeError('Unchanged development builder failed on the selected stage:\n'+completed.stdout+completed.stderr)
        original_receipt = json.loads(completed.stdout)
    # Only generated administrative entries change after using the original builder.
    distribution = read_json(output / 'DISTRIBUTION.json')
    distribution['kind']='operational-portable-workspace'
    distribution['profile']='operational'
    distribution['source_git_head_at_selection']=profile['source_git_head_at_selection']
    distribution['source_git_head_at_build']=profile['source_git_head_at_selection']
    distribution['build_source_context']='Selected immutable byte snapshots of the original working tree; administrative profile projection declared per entry.'
    distribution['profile_receipt']=PROFILE_PATH.as_posix()
    distribution['evidence_logs_included']='Only those selected by complete local dependency closure.'
    extra='''# Perfil operativo RC2

Este paquete conserva el conocimiento y su cierre local íntegro, las dos aplicaciones y sus instrumentos activos. Su selección deliberada omite evidencias de desarrollo no referenciadas; el expediente completo de desarrollo se entrega por separado. Algunas trazas históricas permanecen porque sus enlaces forman parte de recursos conservados. No se ocultó esa dependencia ni se sustituyó por red. El documento [de selección](realization-engine/mission-02/OPERATIONAL-PROFILE.json) explica la procedencia.

Las fichas y revisiones históricas incluidas documentan sus propias versiones. No son pruebas nuevas de RC2. Los hashes de este paquete identifican las fuentes presentes; el informe de resolución completo y sus evidencias pertenecen al expediente de desarrollo.

---

'''
    start=output/'START.md'
    start.write_text(extra+start.read_text(),encoding='utf-8')
    for entry in distribution['files']:
        rel=Path(entry['path'])
        if rel==MANIFEST_PATH:
            entry.update(kind='operational-manifest-projection',source_sha256=profile['source_manifest_sha256'])
        elif rel==README_PATH:
            entry.update(kind='generated-operational-navigation')
            entry.pop('source',None)
        elif rel==PROFILE_PATH:
            entry.update(kind='generated-operational-selection-receipt')
            entry.pop('source',None)
        elif rel==Path('START.md'):
            entry.update(kind='generated-operational-start',sha256=sha_bytes(start.read_bytes()),bytes=start.stat().st_size)
        else:
            original=ROOT/entry.get('source','')
            if original in snapshots:
                entry['source_sha256']=sha_bytes(snapshots[original])
    write_json(output/'DISTRIBUTION.json',distribution)
    validation=verify(output)
    if validation['status']!='PASS':
        raise ValueError('Operational integrity failed: '+json.dumps(validation['errors'],ensure_ascii=False))
    assert_unchanged(snapshots,modes)
    if archive:
        archive.parent.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as bundle:
            for source in sorted(output.rglob('*')):
                if source.is_file():
                    info=zipfile.ZipInfo(source.relative_to(output).as_posix(),date_time=(2026,12,5,0,0,0))
                    info.compress_type=zipfile.ZIP_DEFLATED
                    info.external_attr=(source.stat().st_mode & 0xFFFF)<<16
                    bundle.writestr(info,source.read_bytes())
    return {
        'profile':'operational','version':manifest['version'],'output':str(output),'files':len(distribution['files']),
        'source_selection':{'files':profile['selection']['files'],'bytes':profile['selection']['bytes'],'groups':profile['selection']['groups']},
        'coverage':profile['coverage'],'verification':validation,
        'unchanged_development_builder_used':True,'development_builder_verification':original_receipt['verification'],
        'archive':str(archive) if archive else None,'archive_bytes':archive.stat().st_size if archive else None,
        'archive_sha256':sha_bytes(archive.read_bytes()) if archive else None,
    }


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path)
    parser.add_argument('--zip',type=Path)
    parser.add_argument('--plan',action='store_true',help='Read and validate selection only; no package output is written.')
    args=parser.parse_args()
    if args.plan:
        _,_,_,profile=select_sources()
        result={key:value for key,value in profile.items() if key!='selection'}
        result['selection']={key:value for key,value in profile['selection'].items() if key!='reasons'}
    else:
        if args.out is None:parser.error('--out is required unless --plan is selected')
        result=build_operational(args.out,args.zip)
    print(json.dumps(result,ensure_ascii=False,indent=2))

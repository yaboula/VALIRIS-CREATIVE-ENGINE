#!/usr/bin/env python3
"""Build a small reading dossier from an explicit frozen source commit, never a runtime distribution."""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MISSION = 'realization-engine/mission-02'
RC2 = MISSION + '/resolution-rc2'
SELF = RC2 + '/distribution/build_closure.py'
SELECTION = RC2 + '/distribution/closure-selection.json'
MANIFEST = 'CLOSURE-MANIFEST.json'
sha = lambda data: hashlib.sha256(data).hexdigest()
blob = lambda data: hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
encode_json = lambda data: (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def confined(name):
    p = PurePosixPath(name)
    if not name or p.is_absolute() or '..' in p.parts or '\\' in name or '\n' in name or '\r' in name or str(p) != name:
        raise ValueError('Unsafe relative path: ' + repr(name))
    return name


def archived_name(name):
    return confined(name) + ('.txt' if name.lower().endswith('.md') else '')


class Repository:
    def __init__(self, revision=None):
        self.revision = revision
        self.cache = {}
        self.entries = {}
        if revision:
            self.revision = subprocess.check_output(['git', 'rev-parse', '--verify', revision + '^{commit}'], cwd=ROOT, text=True).strip()
            raw = subprocess.check_output(['git', 'ls-tree', '-r', '-z', self.revision], cwd=ROOT)
            for record in raw.split(b'\0'):
                if not record:
                    continue
                meta, name = record.split(b'\t', 1)
                mode, kind, oid = meta.decode().split()
                if kind == 'blob':
                    self.entries[name.decode()] = (mode, oid)

    def exists(self, name):
        return name in self.entries if self.revision else (ROOT / confined(name)).is_file()

    def read(self, name):
        name = confined(name)
        if name not in self.cache:
            if self.revision:
                mode, oid = self.entries[name]
                if mode not in ('100644', '100755'):
                    raise ValueError('Unsupported Git mode: ' + name)
                data = subprocess.check_output(['git', 'cat-file', 'blob', oid], cwd=ROOT)
            else:
                p = ROOT / name
                if p.is_symlink() or not p.resolve().is_relative_to(ROOT):
                    raise ValueError('Unsupported source: ' + name)
                data = p.read_bytes()
                mode = '100755' if p.stat().st_mode & 0o111 else '100644'
                oid = blob(data)
            self.cache[name] = (data, mode, oid)
        return self.cache[name]

    def json(self, name):
        return json.loads(self.read(name)[0])

    def under(self, prefix):
        prefix = confined(prefix).rstrip('/') + '/'
        if self.revision:
            return sorted(n for n in self.entries if n.startswith(prefix))
        p = ROOT / prefix
        return sorted(f.relative_to(ROOT).as_posix() for f in p.rglob('*') if f.is_file()) if p.is_dir() else []


class Dossier:
    def __init__(self, source):
        self.source = source
        self.config = source.json(SELECTION)
        self.baseline = Repository(self.config['baselineCommit'])
        self.files = {}
        self.missing = []
        self.checks = []

    def add(self, name, role, baseline=False):
        repo = self.baseline if baseline else self.source
        if not repo.exists(name):
            self.missing.append(name)
            return
        data, mode, oid = repo.read(name)
        target = archived_name('snapshots/' + ('rc1/' if baseline else 'rc2/') + name)
        if target in self.files:
            if role not in self.files[target]['roles']:
                self.files[target]['roles'].append(role)
            return
        self.files[target] = {'data': data, 'mode': mode, 'kind': 'git-source' if repo.revision else 'unfrozen-source',
                              'source_path': name, 'source_commit': repo.revision, 'git_blob': oid,
                              'source_label': 'RC1' if baseline else 'RC2', 'roles': [role],
                              'markdown_archived_as_text': name.lower().endswith('.md')}

    def generated(self, name, data, kind='generated-navigation'):
        name = confined(name)
        if name in self.files:
            raise ValueError('Duplicate target: ' + name)
        self.files[name] = {'data': data, 'mode': '100644', 'kind': kind, 'roles': [kind]}

    def check(self, name, passed, scope):
        self.checks.append({'name': name, 'passed': bool(passed), 'scope': scope})

    def collect(self):
        c = self.config
        for n in c['documents']:
            self.add(RC2 + '/' + n, 'resolution-or-review-document')
        for n in c['runners']:
            self.add(RC2 + '/' + n, 'focused-reproduction-instrument')
        for n in c['missionSources']:
            self.add(MISSION + '/' + n, 'active-source-or-configuration')
        for case in ('claros', 'pulso'):
            for n in self.source.under(MISSION + '/cases/' + case):
                if Path(n).suffix.lower() in ('.html', '.css', '.js', '.mjs', '.cjs', '.svg'):
                    self.add(n, 'active-application-or-runner')
                    if case == 'pulso' and n.endswith('.cjs'):
                        self.add(n, 'original-runner-before-resolution', baseline=True)
        for n in self.source.under(MISSION + '/adapters/examples'):
            if Path(n).suffix.lower() in ('.js', '.mjs', '.cjs', '.html', '.css'):
                self.add(n, 'instrument-dependency')
        for n in self.source.under(MISSION + '/skills'):
            if n.lower().endswith('.md'):
                self.add(n, 'unchanged-constituted-knowledge')
        for n in self.source.json(RC2 + '/knowledge/baseline.json')['files']:
            self.add(n['path'], 'semantic-review-preserved-source')
        for n in self.source.under('realization-engine/knowledge'):
            if n.lower().endswith('.md'):
                self.add(n, 'applied-mission01-context')
        for n in self.source.under('research/piece-08/consolidated/realization'):
            if n.lower().endswith('.md'):
                self.add(n, 'original-heritage-formulation')
        for n in c['baselineSources']:
            self.add(MISSION + '/' + n, 'original-before-resolution', baseline=True)
        for n in self.source.under(RC2 + '/header/rc1-sources'):
            self.add(n, 'baseline-fixture-used-by-focused-runners')
        for label in ('persistence', 'persistenceBefore', 'regression', 'recoveryUI', 'header', 'headerBefore'):
            prefix = RC2 + '/' + c['runs'][label]
            for n in self.source.under(prefix):
                rel = n[len(prefix) + 1:]
                # Results, exact runner-as-run, exports and machine-readable observations; source copies are redundant.
                if '/' not in rel and Path(rel).suffix.lower() in ('.json', '.txt', '.cjs'):
                    self.add(n, 'canonical-result' if not label.endswith('Before') else 'constructor-reproduction-of-rc1')
            for image in c['screenshots'].get(label, []):
                self.add(prefix + '/' + image, 'selected-rendered-observation')
        matrix = RC2 + '/' + c['runs']['instruments']
        self.add(matrix + '/summary.json', 'canonical-instrument-matrix')
        for r in self.source.json(matrix + '/summary.json')['results']:
            for n in self.source.under(matrix + '/' + r['label']):
                if Path(n).suffix.lower() in ('.json', '.txt', '.log'):
                    self.add(n, 'instrument-result-and-lifecycle')
        replay = RC2 + '/' + c['runs']['launchReplay']
        for n in self.source.under(replay):
            if Path(n).suffix.lower() in ('.json', '.txt') or n.endswith('/inject-launch-failure.cjs'):
                self.add(n, 'exact-auditor-launch-episode-replay')
        self.validate_results()

    def validate_results(self):
        c = self.config
        get = lambda key, name: self.source.json(RC2 + '/' + c['runs'][key] + '/' + name)
        p, r, u = get('persistence', 'results.json'), get('regression', 'verification.json'), get('recoveryUI', 'verification.json')
        h, t, a = get('header', 'results.json'), get('instruments', 'summary.json'), get('launchReplay', 'comparison.json')
        k = self.source.json(RC2 + '/knowledge/verification.json')
        specs = [('MAT-01 concurrent scenarios', p['checks'], 18, 'passed', p.get('passed') is True),
                 ('Claros regression groups', r['checks'], 32, 'result', r.get('status') == 'passed'),
                 ('Recovery UI countercases', u['checks'], 5, 'result', u.get('status') == 'passed'),
                 ('MAT-02 rendered assertions', h['checks'], 53, 'passed', h.get('status') == 'passed'),
                 ('IH-02 documentary checks', k['checks'], 166, 'pass', k.get('status') == 'PASS')]
        for name, rows, count, field, status_ok in specs:
            self.check(name, status_ok and len(rows) == count and all(x.get(field) in (True, 'passed') for x in rows),
                       'Documentary/hash/link checks, not browser execution.' if name.startswith('IH') else 'Recorded execution only; not rerun by this builder.')
        self.check('TI instrument matrix: 23 scenarios', t.get('status') == 'passed' and len(t['results']) == 23 and not t['failures'], 'Recorded process and browser matrix.')
        self.check('Exact auditor launch replay: 10 checks', a.get('status') == 'passed' and len(a['checks']) == 10 and all(a['checks'].values()), 'Dependency-injected rejection; not a natural browser crash.')
        groups = [
            ('persistence', p['sourceBefore'], p['sourceAfter'], MISSION + '/cases/claros/'),
            ('regression', r['conditions']['sources'], r['conditions']['sourcesAfter'], MISSION + '/cases/claros/'),
            ('recovery UI', u['sourceHashes'], u['sourceHashesAfter'], MISSION + '/cases/claros/'),
            ('header', h['sourceHashes'], h['sourceHashesAtEnd'], MISSION + '/cases/claros/'),
            ('instruments', t['sourceHashes'], t['finalSourceHashes'], MISSION + '/'),
            ('IH-02', k['sources'], k['sources'], ''),
        ]
        for label, before, after, prefix in groups:
            self.check('Stable execution sources: ' + label, before == after, 'Source hashes in the canonical result.')
            for n, expected in before.items():
                self.check('Frozen source equals observed ' + label + ': ' + n, sha(self.source.read(prefix + n)[0]) == expected, 'SHA-256 equality, not inherited behavior.')
        for name, expected in [(RC2 + '/persistence/verify.cjs', p['runnerSha256']), (MISSION + '/scripts/browser.cjs', p['helperSha256']), (RC2 + '/header/verify-header.cjs', h['runnerHash'])]:
            self.check('Exact executed instrument: ' + name, sha(self.source.read(name)[0]) == expected, 'Instrument provenance.')
        for label, filename, active in [('regression', 'verify.cjs', 'persistence-regression/verify.cjs'), ('recoveryUI', 'verify-recovery-ui.cjs', 'persistence-regression/verify-recovery-ui.cjs')]:
            self.check('Exact executed instrument: ' + active,
                       self.source.read(RC2 + '/' + c['runs'][label] + '/' + filename)[0] == self.source.read(RC2 + '/' + active)[0], 'Copied runner-as-run equals the selected source.')

    def audit_selection(self):
        declared = self.source.json(RC2 + '/audit-original/manifest.json')
        integrity = self.source.json(RC2 + '/audit-original/integrity.json')
        if declared['sha256'] != self.config['auditArchiveSha256'] or integrity['archive_sha256'] != declared['sha256']:
            raise ValueError('Audit archive identity changed.')
        if len(integrity['checks']) != 443 or not integrity['all_passed'] or not all(x['ok'] for x in integrity['checks']):
            raise ValueError('Original audit integrity ledger is not the expected complete successful ledger.')
        with tempfile.TemporaryFile() as joined:
            digest = hashlib.sha256()
            for part in declared['parts']:
                data = self.source.read(MISSION + '/' + confined(part['path']))[0]
                if len(data) != part['bytes'] or sha(data) != part['sha256']:
                    raise ValueError('Audit part identity mismatch: ' + part['path'])
                joined.write(data); digest.update(data)
            if joined.tell() != declared['bytes'] or digest.hexdigest() != declared['sha256']:
                raise ValueError('Reassembled original audit identity mismatch.')
            joined.seek(0)
            with zipfile.ZipFile(joined) as archive:
                names = archive.namelist()
                if len(names) != len(set(names)):
                    raise ValueError('Duplicate audit archive entries.')
                ledger = {x['path']: x for x in integrity['checks']}
                for n, entry in ledger.items():
                    data = archive.read('VALIRIS_M3/' + confined(n))
                    if sha(data) != entry['sha256'] or entry['sha256'] != entry['expected']:
                        raise ValueError('Original audit member changed: ' + n)
                for n in self.config['auditMembers']:
                    data = archive.read('VALIRIS_M3/' + confined(n))
                    # SHA256SUMS is itself authenticated by the exact original ZIP, not by a self-hash in its ledger.
                    if n != 'SHA256SUMS.txt' and (n not in ledger or sha(data) != ledger[n]['sha256']):
                        raise ValueError('Selected original is absent from the matched integrity ledger: ' + n)
                    target = archived_name('audit-original/VALIRIS_M3/' + n)
                    self.files[target] = {'data': data, 'mode': '100644', 'kind': 'independent-audit-original',
                        'archive_entry': 'VALIRIS_M3/' + n, 'archive_sha256': declared['sha256'],
                        'roles': ['historical-independent-evidence'], 'markdown_archived_as_text': n.lower().endswith('.md')}
        self.check('Original audit ZIP and 443 ledger members rechecked', True, 'Byte integrity only; the audit is not repeated and only the declared subset is packaged.')
        return {'archive_sha256': declared['sha256'], 'archive_bytes': declared['bytes'], 'ledger_members_rechecked': 443,
                'selected_members': len(self.config['auditMembers']), 'complete_archive_included': False,
                'source_manifest': RC2 + '/audit-original/manifest.json'}


def check_outputs(out, archive, receipt):
    if out is None or archive is None:
        raise ValueError('--out and --zip are required when building.')
    paths = [p.resolve() for p in (out, archive, receipt) if p is not None]
    out, archive = paths[:2]
    if any(p == ROOT or p.is_relative_to(ROOT) for p in paths):
        raise ValueError('Use fresh destinations outside the source repository.')
    if len(set(paths)) != len(paths) or any(p.exists() for p in paths):
        raise ValueError('Every destination must be new and distinct; existing work is never replaced.')
    if archive.is_relative_to(out) or (receipt is not None and paths[2].is_relative_to(out)):
        raise ValueError('The ZIP and receipt must be outside the dossier directory.')
    return out, archive, paths[2] if receipt is not None else None


def navigation(dossier, audit):
    c, revision = dossier.config, dossier.source.revision
    map_path = lambda n: archived_name('snapshots/rc2/' + RC2 + '/' + n)
    intro = f'''# VALIRIS Realization Engine {c['version']} · Expediente reducido de cierre

**Dossier de lectura y comprobación focal. No es una distribución operativa, una instalación ni el expediente completo de desarrollo.** Las pruebas se reproducen desde un checkout del commit fuente **{revision}**. RC1 permanece fijada en **{c['baselineCommit']}**.

## Entradas

| Documento original exacto | Contenido |
|---|---|
| [Informe al propietario]({map_path('REPORT.md')}) | Resultado, decisiones y pendientes. |
| [Cinco resoluciones]({map_path('resolutions.json')}) | Registro individual de MAT-01, MAT-02, TI-01, TI-02 e IH-02. |
| [Verificación]({map_path('verification.json')}) | Evidencias canónicas y relación con fuentes. |
| [Preservación]({map_path('preservation.json')}) | Patrimonio y archivos modificados. |
| [Recorrido de cierre original]({map_path('CLOSURE.md')}) | Preguntas discriminantes del cierre. |
| [Reproducir](REPRODUCE.md) | Preparar checkout y ejecutar pruebas focales. |
| [Índice de fuentes y evidencias](CONTENTS.md) | Todos los miembros, sus funciones y rutas originales. |
| [Manifiesto de integridad]({MANIFEST}) | Commit, SHA-256, blobs Git, selección y exclusiones. |
| [Control del constructor](BUILD-CHECKS.json) | Correspondencia de fuentes y resultados, sin ejecutar de nuevo las aplicaciones. |

Los documentos Markdown de origen se conservan **byte a byte** con sufijo `.md.txt`. Sus rutas internas son citas del contexto completo; no se ofrecen como navegación local. El manifiesto declara la ruta original y la ruta de cada copia. Sólo esta navegación generada es Markdown activo, y todos sus destinos están incluidos. Los JSON originales también conservan rutas de su ejecución histórica; esas cadenas no afirman que el paquete contenga cada artefacto mencionado.

## Evidencia incluida

Se incluyen los resultados canónicos de 18 escenarios de persistencia, 32 grupos de regresión, cinco contracasos de recuperación, 53 aserciones de cabecera, 23 escenarios de instrumentos y diez comprobaciones del fallo de lanzamiento. Las 166 comprobaciones de IH-02 son documentales: formulaciones, hashes, rutas y anclas; la pertinencia semántica se explica en la lectura del constructor. Ninguna de estas cifras representa una auditoría independiente nueva.

La selección M3 contiene {audit['selected_members']} originales exactos y cuatro capturas pertinentes. El constructor comprobó el ZIP completo con SHA-256 `{audit['archive_sha256']}` y los 443 miembros del registro de integridad antes de seleccionar. El ZIP y sus partes **no** están en este dossier: permanecen en el commit fuente y el expediente de desarrollo. La integridad del subconjunto se puede comprobar aquí; para comprobar el ZIP completo se necesita aquella fuente.

Los resultados anteriores de RC1 y M3 están identificados como históricos. La igualdad de bytes de las fuentes finales se comprueba por separado. EX-01 pertenece a LINTERNA independiente; no se incorpora esa aplicación ni la variante independiente de Claros. OBS-01, TI-04 y las reservas audiovisuales conservan su estatuto. Activación nativa, eficacia comparativa y recepción humana no se acreditan por este paquete.

## Integridad local

```bash
python3 verify_closure.py --root .
python3 verify_closure.py --root . --zip /ruta/al/expediente.zip
```

El manifiesto no puede autenticarse a sí mismo: su hash y el del ZIP se entregan en el recibo externo. El verificador local comprueba bytes, inventario, modos, blobs y navegación; no convierte la conservación de un informe en nueva ejecución de sus pruebas.
'''
    reproduce = f'''# Reproducir desde el commit fuente

Este dossier es una selección de lectura. Sus snapshots no constituyen una raíz autónoma de ejecución. Usar un checkout nuevo del commit fuente conserva las dependencias, rutas de conocimiento y objetos Git de RC1 requeridos por los instrumentos. No sobrescribir una carpeta con trabajo.

```bash
git clone --no-checkout {c['repository']} valiris-closure-source
git -C valiris-closure-source checkout --detach {c['baselineCommit']}
git -C valiris-closure-source bundle verify /ruta/VALIRIS_Realization_Engine_0.1.0-rc.2.bundle
git -C valiris-closure-source fetch /ruta/VALIRIS_Realization_Engine_0.1.0-rc.2.bundle refs/heads/realization/rc2-audit-resolution:refs/remotes/rc2/closure
git -C valiris-closure-source checkout --detach {revision}
git -C valiris-closure-source rev-parse HEAD
python3 verify_closure.py --root . --checkout /ruta/valiris-closure-source
```

El clon completo aporta la base RC1. El bundle entregado incorpora los commits locales de fuentes y recibos, que pueden no estar publicados; verificarlo e importarlo permite abrir C1 sin presuponer su presencia en GitHub. Si ya se dispone de un clon completo con RC1, usarlo en un contexto de trabajo nuevo y empezar por la verificación del bundle. El checkout final se fija al hash C1 mostrado, aunque la referencia importada apunte al commit posterior de recibos. La URL no afirma publicación de RC2. Desde `valiris-closure-source/realization-engine/mission-02`, instalar las dependencias fijadas cuando el entorno lo permita y configurar un Chromium autorizado:

```bash
npm ci --ignore-scripts --no-audit --no-fund
export BROWSER_EXECUTABLE=/ruta/autorizada/chromium
node resolution-rc2/persistence/verify.cjs --baseline
node resolution-rc2/persistence/verify.cjs
node resolution-rc2/persistence-regression/verify.cjs
node resolution-rc2/persistence-regression/verify-recovery-ui.cjs
node resolution-rc2/header/verify-header.cjs before
node resolution-rc2/header/verify-header.cjs after
python3 resolution-rc2/knowledge/verify_knowledge.py
node cases/pulso/verify-reconstruction.cjs cierre-pulso-nuevo
node resolution-rc2/instruments/verify-instruments.cjs /ruta/nueva/matriz-instrumentos
```

El nombre de salida de PULSO y todos los destinos deben ser nuevos. Los runners de Claros crean su propia carpeta nueva. Las comprobaciones IH-02 no abren navegador. La matriz de instrumentos tiene dos controles históricos que presuponen el antiguo `/tmp/chromium`; esa condición pertenece al control RC1, no a los runners corregidos. Si no está disponible, los resultados de ese control deben declararse no ejecutados; el cotejo TI-02 siguiente no necesita navegador real. Pillow es necesario para los probes de píxeles. La versión y las alternativas de resolución están en el [documento original de instrumentos]({map_path('instruments/README.md')}).

## Repetir el hook exacto del auditor sin transportar todo M3

Desde la carpeta del dossier, materializar sólo sus originales seleccionados en un destino nuevo. Se restauran los nombres `.md` porque el script original calcula sus hashes, no para crear una distribución navegable de M3:

```bash
python3 verify_closure.py --root . --materialize-audit /ruta/nueva/auditoria-seleccionada
```

Desde el checkout de `mission-02`:

```bash
python3 resolution-rc2/instruments/replay-auditor-launch.py \\
  --audit /ruta/nueva/auditoria-seleccionada/VALIRIS_M3 \\
  --out /ruta/nueva/replay-ti
```

Esa selección contiene los originales que requiere el replay. El script utiliza los objetos Git exactos de RC1 y el mismo hook de rechazo. Es una inyección de dependencia, no un crash físico. Los scripts originales de observación material también están conservados, pero su contexto integral, rutas y dependencias se consultan en M3 completo; los runners focales de RC2 explicitan las condiciones que reproducen.

## Juicio de cierre

Revisar el [recorrido original de cierre]({map_path('CLOSURE.md')}) y los [registros de resolución]({map_path('resolutions.json')}). Comparar semánticamente los destinos de RE-O07 y RE-M06, además de ejecutar sus checks. La comprobación de hashes no acredita acceso nativo, eficacia comparativa, otros motores, dispositivo físico ni lectura con tecnologías de asistencia.
'''
    lines = ['# Índice de originales y observaciones', '', 'Cada enlace abre un miembro incluido. Los documentos de origen son copias exactas de lectura; el manifiesto conserva su identidad.', '', '| Copia incluida | Fuente original | Papel |', '|---|---|---|']
    for target, entry in sorted(dossier.files.items()):
        original = entry.get('source_path') or entry.get('archive_entry') or target
        lines.append(f"| [{target}]({target}) | `{original}` | {', '.join(entry['roles'])} |")
    dossier.generated('README.md', intro.encode())
    dossier.generated('REPRODUCE.md', reproduce.encode())
    dossier.generated('CONTENTS.md', ('\n'.join(lines) + '\n').encode())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-commit', help='Exact frozen source commit C1; mandatory for a build.')
    parser.add_argument('--plan', action='store_true', help='Inspect selection only; without commit the plan is explicitly unfrozen.')
    parser.add_argument('--check-audit', action='store_true', help='Also recheck original archive and selected members during a plan; writes no package.')
    parser.add_argument('--out', type=Path)
    parser.add_argument('--zip', dest='archive', type=Path)
    parser.add_argument('--receipt', type=Path, help='Optional new external receipt, never included in the ZIP.')
    args = parser.parse_args(argv)
    if not args.plan and not args.source_commit:
        parser.error('A final build requires --source-commit. Use --plan for the unfinished working tree.')
    source = Repository(args.source_commit)
    dossier = Dossier(source)
    if source.revision:
        subprocess.run(['git', 'merge-base', '--is-ancestor', dossier.config['baselineCommit'], source.revision], cwd=ROOT, check=True)
        for name, local in [(SELF, Path(__file__)), (RC2 + '/distribution/verify_closure.py', HERE / 'verify_closure.py')]:
            if source.read(name)[0] != local.read_bytes():
                raise ValueError('Run the builder and verifier whose bytes belong to the requested source commit: ' + name)
    dossier.collect()
    audit = dossier.audit_selection() if args.check_audit or not args.plan else {'selected_members': len(dossier.config['auditMembers']), 'archive_sha256': dossier.config['auditArchiveSha256'], 'checked_in_this_plan': False}
    failed = [x['name'] for x in dossier.checks if not x['passed']]
    groups = collections.Counter(entry['roles'][0] for entry in dossier.files.values())
    plan = {'profile': dossier.config['profile'], 'source_commit': source.revision, 'unfrozen_working_tree': source.revision is None,
            'selected_files': len(dossier.files), 'selected_bytes_before_generated_navigation': sum(len(x['data']) for x in dossier.files.values()),
            'missing_required_sources': sorted(set(dossier.missing)), 'failed_evidence_gates': failed,
            'selection_groups': dict(groups), 'audit': audit, 'omissions': dossier.config['omissions'],
            'status': 'READY' if not dossier.missing and not failed else 'INCOMPLETE'}
    if args.plan:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return 0 if plan['status'] == 'READY' else 1
    if dossier.missing or failed:
        raise ValueError('Incomplete closure evidence selection: ' + json.dumps(plan, ensure_ascii=False))
    out, archive, receipt = check_outputs(args.out, args.archive, args.receipt)
    dossier.generated('BUILD-CHECKS.json', encode_json({'status': 'PASS', 'source_commit': source.revision, 'checks': dossier.checks, 'audit': audit,
        'scope': 'Recorded results and exact sources were checked. No application or intellectual audit was rerun by the packager.'}), 'generated-build-checks')
    checker = source.read(RC2 + '/distribution/verify_closure.py')[0]
    dossier.generated('verify_closure.py', checker, 'standalone-integrity-verifier')
    navigation(dossier, audit)
    manifest = {'schemaVersion': 1, 'profile': dossier.config['profile'], 'version': dossier.config['version'],
                'source_commit': source.revision, 'baseline_commit': dossier.config['baselineCommit'], 'repository': dossier.config['repository'],
                'complete_runtime_distribution': False, 'complete_development_dossier': False,
                'audit': audit, 'omissions': dossier.config['omissions'], 'files': []}
    for target, item in sorted(dossier.files.items()):
        manifest['files'].append({'path': target, 'bytes': len(item['data']), 'sha256': sha(item['data']), **{k: v for k, v in item.items() if k != 'data'}})
    manifest_bytes = encode_json(manifest)
    out.mkdir(parents=True, exist_ok=False)
    for name, item in dossier.files.items():
        p = out / name; p.parent.mkdir(parents=True, exist_ok=True)
        with p.open('xb') as stream:
            stream.write(item['data'])
        p.chmod(int(item['mode'], 8) & 0o777)
    with (out / MANIFEST).open('xb') as stream:
        stream.write(manifest_bytes)
    # Validate exactly what is about to be archived, including the generated navigation.
    from verify_closure import verify
    checked = verify(out)
    if checked['status'] != 'PASS':
        raise ValueError('Dossier validation failed: ' + json.dumps(checked, ensure_ascii=False))
    epoch = int(subprocess.check_output(['git', 'show', '-s', '--format=%ct', source.revision], cwd=ROOT, text=True))
    timestamp = dt.datetime.fromtimestamp(epoch, dt.timezone.utc)
    zipdate = (max(1980, min(timestamp.year, 2107)), timestamp.month, timestamp.day, timestamp.hour, timestamp.minute, timestamp.second)
    archive.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
        for name in sorted([*dossier.files, MANIFEST]):
            info = zipfile.ZipInfo(name, zipdate); info.create_system = 3; info.compress_type = zipfile.ZIP_DEFLATED
            mode = int(dossier.files[name]['mode'], 8) & 0o777 if name in dossier.files else 0o644
            info.external_attr = (stat.S_IFREG | mode) << 16
            bundle.writestr(info, (out / name).read_bytes())
    checked = verify(out, archive=archive)
    if checked['status'] != 'PASS':
        raise ValueError('ZIP validation failed: ' + json.dumps(checked, ensure_ascii=False))
    result = {'schemaVersion': 1, 'profile': dossier.config['profile'], 'status': 'PASS', 'source_commit': source.revision,
              'out': str(out), 'archive': str(archive), 'archive_bytes': archive.stat().st_size, 'archive_sha256': sha(archive.read_bytes()),
              'manifest_sha256': sha(manifest_bytes), 'files': len(dossier.files) + 1,
              'uncompressed_bytes': sum(len(x['data']) for x in dossier.files.values()) + len(manifest_bytes), 'verification': checked,
              'built_at': dt.datetime.now(dt.timezone.utc).isoformat()}
    if receipt:
        receipt.parent.mkdir(parents=True, exist_ok=True)
        with receipt.open('xb') as stream:
            stream.write(encode_json(result))
    print(json.dumps({**{k: v for k, v in result.items() if k != 'verification'},
                      'verification': {k: v for k, v in checked.items() if k != 'checks'}}, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except Exception as error:
        print(json.dumps({'status': 'FAIL', 'error': type(error).__name__, 'message': str(error),
                          'scope': 'No successful closure package is claimed; any new partial output is left for inspection.'}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(1)

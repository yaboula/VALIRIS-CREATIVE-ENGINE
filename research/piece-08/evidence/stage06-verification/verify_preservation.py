#!/usr/bin/env python3
"""Verify the bounded stage06 preservation claims using only Python stdlib and Git.

Run from any directory after cloning the repository with its audited commit:
    python research/piece-08/evidence/stage06-verification/verify_preservation.py

This compares the current working tree with the fixed audit baseline. It does not
fetch the network, modify corpus files, repeat the intellectual audit, or certify
semantic coverage or usability. New evidence/report files are listed separately;
the modification allowlist applies to the 220 files already in the audit baseline.
Only the selected JSON output is written. Exit status is nonzero on any failure.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


BASELINE = "2e79471417775433cb6a2e09d4653fe6c0dfa5e7"
P08 = "research/piece-08/"
ALLOWED_BASE_MODIFICATIONS = {
    "README.md",
    P08 + "37-integral-traceability.md",
    P08 + "consolidated/creative/accion-continuidad.md",
    P08 + "consolidated/creative/lenguaje-composicion.md",
    P08 + "consolidated/creative/representaciones-razonamiento.md",
    P08 + "consolidated/realization/01-material-form-and-identity.md",
    P08 + "consolidated/realization/02-time-sound-and-expressive-development.md",
    P08 + "consolidated/realization/03-operations-state-and-continuity.md",
    P08 + "consolidated/realization/04-representations-and-computation.md",
    P08 + "evidence/37-non-k-coverage.csv",
    P08 + "evidence/37-non-k-coverage.json",
    P08 + "evidence/37-origin-traceability.csv",
    P08 + "evidence/37-origin-traceability.json",
    P08 + "evidence/37-unit-manifest.json",
}
ORIGINALS = {
    "VALIRIS_P08_Auditoria_Independiente_Etapa06.pdf": {
        "sha256": "9707fb3e1af3655062af9a052e5709c049b34e29070959f92fa84340ef31ea2b",
        "bytes": 335411,
        "git_blob_sha": "28f28557bc246470ee336c04aee22b421160a4b2",
    },
    "VALIRIS_P08_Evidencias_Auditoria.json": {
        "sha256": "8af22ea8276b2d32fa727ff2621ca6f44e273159876f3e94373eb50042a66c7a",
        "bytes": 5671072,
        "git_blob_sha": "02b11f72d60ea73ea526e605ea8c2e7e08c3096d",
    },
    "VALIRIS_P08_Registro_Completo.html": {
        "sha256": "02e38f6539f83a5d85cb450c610c685e4d2d5e660bd016649dd70ab2c9fd029e",
        "bytes": 4335671,
        "git_blob_sha": "53fbc7f11c8a783ace6477fdc280d3c5650e2179",
    },
}
MANDATE_PATH = P08 + "40-stage06-resolution-mandate.md"
MANDATE_SHA256 = "467d18ff12b5bbd31c944360588e49a2ecb4bfa14ce0f53d78a5095ab083d2c8"
H06_REPLACEMENTS = (
    {
        "path": P08 + "consolidated/creative/lenguaje-composicion.md",
        "unit": "CE-A06",
        "anchor": "ce-a06",
        "before": "C sostenida es fundamental respecto de C–E–G y quinta respecto de F–A–C.",
        "after": "Un do natural mantenido (C) es fundamental respecto de C–E–G y quinta respecto de F–A–C.",
    },
    {
        "path": P08 + "consolidated/realization/02-time-sound-and-expressive-development.md",
        "unit": "RE-T03",
        "anchor": "re-t03",
        "before": "Una nota C sostenida sobre C–E–G y sobre F–A–C ocupa relaciones armónicas diferentes.",
        "after": "Un do natural mantenido (C) sobre C–E–G y sobre F–A–C ocupa relaciones armónicas diferentes.",
    },
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def git(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.PIPE)


def headings(data: bytes) -> list[str]:
    return re.findall(r"^#{1,6} .+$", data.decode("utf-8"), re.M)


def anchors(data: bytes) -> list[str]:
    return re.findall(r'<a\s+id="([^"]+)"', data.decode("utf-8"))


def unit_section(text: str, anchor: str) -> str:
    marker = f'<a id="{anchor}"></a>'
    if marker not in text:
        return ""
    return text.split(marker, 1)[1].split('<a id="', 1)[0]


def verify(repo: Path) -> dict:
    report = {
        "schema": "valiris.stage06.preservation-verification.v1",
        "baseline_commit": BASELINE,
        "checked_head": git(repo, "rev-parse", "HEAD").decode().strip(),
        "executed_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Preservación y regresiones documentales focales de etapa06; no auditoría integral ni prueba semántica, remota o de uso.",
        "comparison": "Archivos de trabajo actuales contra bytes recuperados mediante git show del commit auditado. Las adiciones de informes/evidencia no son modificaciones de archivos base.",
        "allowed_base_modifications": sorted(ALLOWED_BASE_MODIFICATIONS),
        "checks": [],
        "errors": [],
    }

    def check(name: str, ok: bool, **details) -> None:
        report["checks"].append({"id": name, "passed": bool(ok), **details})
        if not ok:
            report["errors"].append(name)

    tree = git(repo, "ls-tree", "-r", "-z", BASELINE)
    entries = []
    for raw in tree.split(b"\0"):
        if not raw:
            continue
        metadata, raw_path = raw.split(b"\t", 1)
        mode, kind, oid = metadata.decode().split()
        entries.append({"path": raw_path.decode("utf-8"), "mode": mode, "type": kind, "blob": oid})
    check("baseline_has_220_regular_files", len(entries) == 220 and all(e["type"] == "blob" and e["mode"] == "100644" for e in entries), count=len(entries))
    baseline = {}
    current = {}
    file_records = []
    for entry in entries:
        path = entry["path"]
        old = git(repo, "show", BASELINE + ":" + path)
        baseline[path] = old
        file_path = repo / path
        present_regular = file_path.is_file() and not file_path.is_symlink()
        now = file_path.read_bytes() if present_regular else None
        if now is not None:
            current[path] = now
        file_records.append({
            "path": path,
            "baseline_blob": entry["blob"],
            "baseline_blob_validated": blob_sha(old) == entry["blob"],
            "present_regular_file": present_regular,
            "baseline_sha256": sha256(old),
            "current_sha256": sha256(now) if now is not None else None,
            "unchanged": now == old,
        })
    report["baseline_files"] = file_records
    missing = [r["path"] for r in file_records if not r["present_regular_file"]]
    modified = [r["path"] for r in file_records if r["present_regular_file"] and not r["unchanged"]]
    unexpected = sorted(set(modified) - ALLOWED_BASE_MODIFICATIONS)
    check("all_baseline_files_present", not missing, missing=missing, present=len(current), expected=220)
    check("baseline_blobs_match_git_tree", all(r["baseline_blob_validated"] for r in file_records))
    check("only_authorized_base_files_modified", not unexpected, modified=modified, unexpected=unexpected, unchanged=sum(r["unchanged"] for r in file_records))

    contracts = [
        "research/piece-01/11-p01-operational-closure.md",
        *[f"research/piece-{i:02d}/06-p{i:02d}-operational-closure.md" for i in range(2, 8)],
    ]
    protected = {
        "P01_P07_all_files": [p for p in baseline if re.match(r"research/piece-0[1-7]/", p)],
        "seven_operational_contracts": contracts,
        "31_source_dossiers": [p for p in baseline if re.match(P08 + r"analyses/S\d{3}.*\.md$", p)],
        "8_complementary_dossiers": [p for p in baseline if re.match(P08 + r"complementary/C\d{3}.*\.md$", p)],
        "checkpoint39_and_its_evidence": [p for p in baseline if p == P08 + "39-stage06-checkpoint.md" or p.startswith(P08 + "evidence/39-")],
        "suspended_monolithic_skill": ["creative-engine/SKILL.md"],
    }
    protected_records = {}
    for group, paths in protected.items():
        changed = [p for p in paths if p not in baseline or current.get(p) != baseline[p]]
        protected_records[group] = {"paths": paths, "count": len(paths), "changed_or_missing": changed}
        expected_count = {"seven_operational_contracts": 7, "31_source_dossiers": 31, "8_complementary_dossiers": 8}.get(group)
        check("protected_" + group, not changed and bool(paths) and (expected_count is None or len(paths) == expected_count), count=len(paths), expected_count=expected_count, changed_or_missing=changed)
    report["protected_groups"] = protected_records

    shape_records = []
    before_units = []
    after_units = []
    for path, old in baseline.items():
        if not (path.startswith(P08 + "consolidated/") and path.endswith(".md")):
            continue
        now = current.get(path)
        same = now is not None and headings(old) == headings(now) and anchors(old) == anchors(now)
        shape_records.append({"path": path, "headings_and_anchors_unchanged": same})
        before_units.extend((path, x) for x in anchors(old) if re.fullmatch(r"(?:ce|re)-[a-z]\d{2}", x))
        if now is not None:
            after_units.extend((path, x) for x in anchors(now) if re.fullmatch(r"(?:ce|re)-[a-z]\d{2}", x))
    report["consolidated_structure"] = shape_records
    ce = [x for _, x in after_units if x.startswith("ce-")]
    re_units = [x for _, x in after_units if x.startswith("re-")]
    check("consolidated_headings_and_anchors_preserved", all(x["headings_and_anchors_unchanged"] for x in shape_records), files=len(shape_records))
    check("95_unit_identities_and_paths_preserved", before_units == after_units and len(ce) == len(set(ce)) == 53 and len(re_units) == len(set(re_units)) == 42, creative=len(ce), realization=len(re_units))
    for path, prefix, count in [(P08 + "35-intellectual-enrichments.md", "EN", 8), (P08 + "36-consolidation-decisions.md", "DC", 30)]:
        old_ids = re.findall(r"^#{1,6} (" + prefix + r"\d{2})\b", baseline[path].decode(), re.M)
        now_ids = re.findall(r"^#{1,6} (" + prefix + r"\d{2})\b", current.get(path, b"").decode(), re.M)
        check(prefix + "_identities_and_original_bytes_preserved", old_ids == now_ids and len(now_ids) == count and current.get(path) == baseline[path], ids=now_ids, count=count)

    audit_dir = P08 + "audit/stage06-independent/"
    manifest = json.loads((repo / (audit_dir + "manifest.json")).read_text(encoding="utf-8"))
    manifest_entries = {x["file"]: x for x in manifest["files"]}
    check("audit_manifest_identity", set(manifest_entries) == set(ORIGINALS) and manifest.get("audit_commit") == BASELINE and manifest.get("original_verdict") == "FAVORABLE CONDICIONADO", original_verdict=manifest.get("original_verdict"))
    originals_results = []
    for filename, expected in ORIGINALS.items():
        path = audit_dir + "originals/" + filename
        data = (repo / path).read_bytes()
        actual = {"sha256": sha256(data), "bytes": len(data), "git_blob_sha": blob_sha(data)}
        item = manifest_entries.get(filename, {})
        matches = actual == expected and all(item.get(k) == v for k, v in expected.items()) and item.get("repository_path") == path and item.get("original_bytes_preserved") is True
        originals_results.append({"path": path, "actual": actual, "matches_fixed_original_and_manifest": matches})
    report["independent_audit_originals"] = originals_results
    check("three_independent_audit_originals_preserved", all(r["matches_fixed_original_and_manifest"] for r in originals_results), count=len(originals_results))
    mandate_hash = sha256((repo / MANDATE_PATH).read_bytes())
    check("original_resolution_mandate_preserved", mandate_hash == MANDATE_SHA256, path=MANDATE_PATH, sha256=mandate_hash, expected_sha256=MANDATE_SHA256)

    interaction_record_path = P08 + "evidence/stage06-recovery/prior-local-work/interaction-resolution.json"
    interaction_record = json.loads((repo / interaction_record_path).read_text(encoding="utf-8"))
    interaction_matches = []
    for item in interaction_record.get("edited_files", []):
        path = item["path"]
        data = current.get(path)
        interaction_matches.append({"path": path, "matches_recovered_version": data is not None and sha256(data) == item["after_sha256"]})
    check("H01_H02_recovered_versions_preserved", len(interaction_matches) == 5 and all(x["matches_recovered_version"] for x in interaction_matches), record_path=interaction_record_path, files=interaction_matches)

    h06_results = []
    for replacement in H06_REPLACEMENTS:
        path = replacement["path"]
        old = baseline[path].decode("utf-8")
        now = current.get(path, b"").decode("utf-8")
        expected_text = old.replace(replacement["before"], replacement["after"], 1)
        section_before = unit_section(old, replacement["anchor"])
        section_after = unit_section(now, replacement["anchor"])
        exact = old.count(replacement["before"]) == 1 and now == expected_text and replacement["before"] in section_before and replacement["after"] in section_after
        h06_results.append({"path": path, "unit": replacement["unit"], "only_planned_substitution": exact, "before": replacement["before"], "after": replacement["after"]})
    report["H06_editorial_substitutions"] = h06_results
    check("H06_only_two_planned_substitutions", len(h06_results) == 2 and all(r["only_planned_substitution"] for r in h06_results))
    source_path = P08 + "analyses/S025-music-composition.md"
    source = current.get(source_path, b"")
    check("H06_original_S025_preserved_with_historical_wording", source == baseline[source_path] and b"C sostenida" in source and sha256(source) == "e43e41f3fea4d8e15933a51ccac37278b3f20b6b39ab27b0defeb78a4b428bd5", path=source_path, sha256=sha256(source))
    trace = json.loads((repo / (P08 + "evidence/37-origin-traceability.json")).read_text(encoding="utf-8"))
    rows = [r for r in trace["formulations"] if r.get("origin_id") == "S025-K02"]
    resolution = rows[0].get("semantic_conservation", {}).get("current_resolution", {}) if len(rows) == 1 else {}
    h06_note = resolution.get("note", "")
    csv_rows = list(csv.DictReader(io.StringIO((repo / (P08 + "evidence/37-origin-traceability.csv")).read_text(encoding="utf-8"))))
    csv_row = [r for r in csv_rows if r.get("origin_id") == "S025-K02"]
    check("H06_clarification_present_in_JSON_and_CSV", resolution.get("finding") == "H06" and set(resolution.get("checked_destinations", [])) == {"CE-A06", "RE-T03"} and "do natural mantenido (C)" in h06_note and "original permanece intacto" in h06_note and len(csv_row) == 1 and h06_note in csv_row[0].values(), origin_id="S025-K02", clarification=h06_note)
    record_path = P08 + "evidence/stage06-recovery/prior-local-work/art-resolution/H06-resolution.json"
    record = json.loads((repo / record_path).read_text(encoding="utf-8"))
    check("H06_recovered_resolution_record_is_concordant", record.get("audit_commit") == BASELINE and record.get("finding") == "H06" and len(record.get("corrections", [])) == 2 and "do natural mantenido (C)" in record.get("historical_clarification", "") and all(x.get("unchanged_bytes") is True for x in record.get("sources_recovered", [])), path=record_path)

    paths = git(repo, "ls-files", "--cached", "--others", "--exclude-standard", "-z").decode("utf-8").split("\0")
    report["new_paths_reported_separately"] = sorted(set(filter(None, paths)) - set(baseline))
    report["limits"] = [
        "Coincidencia de bytes, anclas y sustituciones acotadas no demuestra suficiencia intelectual general.",
        "Las relaciones, notas y CSV completos se verifican por verify_traceability.py; aquí sólo se comprueba la presencia focal de la aclaración H06.",
        "No hay comprobación de GitHub remoto, Lucid, ejecución musical, accesibilidad operativa ni eficacia cognitiva.",
        "El dictamen independiente original no se modifica ni se convierte en aprobación final de P08.",
    ]
    report["passed"] = not report["errors"]
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[4])
    parser.add_argument("--output", type=Path, help="Defaults to preservation-check.json alongside this script")
    args = parser.parse_args()
    output = args.output or Path(__file__).resolve().with_name("preservation-check.json")
    try:
        result = verify(args.repo.resolve())
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        result = {"schema": "valiris.stage06.preservation-verification.v1", "baseline_commit": BASELINE, "passed": False, "errors": [{"type": type(exc).__name__, "message": str(exc)}], "scope": "Verificación incompleta; error de lectura o estructura. No interpretar como preservación comprobada."}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"passed": result["passed"], "checks": len(result.get("checks", [])), "errors": result.get("errors", []), "output": str(output)}, ensure_ascii=False))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())

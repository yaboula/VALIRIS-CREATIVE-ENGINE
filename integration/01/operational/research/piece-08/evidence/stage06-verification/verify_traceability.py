#!/usr/bin/env python3
"""Verify stage-06 traceability against the immutable audited Git version.

Run with Python 3 from any directory. Requires a Git checkout containing the
audited commit; uses only the standard library and local files. The output is a
documentary verification, not a new semantic audit or a judgment of sufficiency.
No corpus file is edited. Only the requested JSON report is written.
"""

from __future__ import annotations

import argparse
import collections
import csv
import datetime
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


AUDITED_COMMIT = "2e79471417775433cb6a2e09d4653fe6c0dfa5e7"
PREFIX = "research/piece-08/"
EVIDENCE = PREFIX + "evidence/"
AUDIT_PATH = PREFIX + "audit/stage06-independent/originals/VALIRIS_P08_Evidencias_Auditoria.json"
DOCUMENTS = [PREFIX + "37-integral-traceability.md", PREFIX + "audit/stage06-independent/README.md"]
ALLOWED_ROW_CHANGES = {
    "destinations", "realization_ids", "destination_interpretation",
    "integration_status", "additional_source_paths",
}


def git_blob(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def json_pointer(value, pointer: str):
    if not pointer.startswith("/"):
        raise ValueError("JSON Pointer must start with /")
    for token in pointer[1:].split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def destination_key(value):
    return (value.get("id"), value["path"], value.get("anchor"), value.get("data_locator"))


def csv_rows(text: str, key: str):
    rows = list(csv.DictReader(io.StringIO(text, newline="")))
    return rows, {row[key]: row for row in rows}


class Verification:
    def __init__(self, repo: Path):
        self.repo = repo.resolve()
        self.results = collections.defaultdict(lambda: {"checked": 0, "passed": 0, "failed": 0})
        self.errors = []
        self.counts = collections.Counter()
        self.added_destinations = []
        self.inputs = {}
        self._current_cache = {}
        self._baseline_cache = {}

    def check(self, name: str, condition: bool, subject: str, detail: str = ""):
        result = self.results[name]
        result["checked"] += 1
        result["passed" if condition else "failed"] += 1
        if not condition:
            self.errors.append({"check": name, "subject": subject, "detail": detail})

    def path(self, relative: str) -> Path:
        path = (self.repo / relative).resolve()
        if not path.is_relative_to(self.repo):
            raise ValueError("Path outside repository: " + relative)
        return path

    def current(self, relative: str) -> bytes:
        if relative not in self._current_cache:
            data = self.path(relative).read_bytes()
            self._current_cache[relative] = data
            self.inputs[relative] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "git_blob_sha": git_blob(data)}
        return self._current_cache[relative]

    def baseline(self, relative: str) -> bytes:
        if relative not in self._baseline_cache:
            self._baseline_cache[relative] = subprocess.check_output(
                ["git", "show", AUDITED_COMMIT + ":" + relative], cwd=self.repo, stderr=subprocess.PIPE
            )
        return self._baseline_cache[relative]

    def current_json(self, relative: str):
        return json.loads(self.current(relative))

    def baseline_json(self, relative: str):
        return json.loads(self.baseline(relative))

    def verify_destination(self, row_id: str, destination: dict):
        subject = row_id + ": " + destination["path"]
        path = self.path(destination["path"])
        self.check("destination_paths", path.is_file(), subject)
        self.counts["destinations"] += 1
        if not path.is_file():
            return
        if destination.get("anchor"):
            anchor = destination["anchor"]
            text = self.current(destination["path"]).decode("utf-8")
            self.check("destination_anchors", bool(re.search(r'<a\s+id=[\"\x27]' + re.escape(anchor) + r'[\"\x27]', text)), subject + "#" + anchor)
        if destination.get("data_locator"):
            locator = destination["data_locator"]
            match = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*)\[([A-Za-z_][A-Za-z0-9_]*)=([^\[\]]+)\]", locator)
            self.check("data_locator_syntax", match is not None, subject + ": " + locator, "Unsupported locator syntax is a failure, not an implicit pass.")
            if match:
                group, field, value = match.groups()
                data = self.current_json(destination["path"])
                records = data.get(group)
                self.check("data_locator_collection", isinstance(records, list), subject + ": " + locator)
                if isinstance(records, list):
                    matches = [record for record in records if isinstance(record, dict) and record.get(field) == value]
                    self.check("data_locator_unique_match", len(matches) == 1, subject + ": " + locator)
                    self.counts["data_locators_resolved"] += int(len(matches) == 1)

    def verify(self):
        audit = self.current_json(AUDIT_PATH)
        self.check("audit_commit", audit["audit_commit"] == AUDITED_COMMIT, AUDIT_PATH)
        manifest_path = EVIDENCE + "37-unit-manifest.json"
        manifest = self.current_json(manifest_path)
        old_manifest = self.baseline_json(manifest_path)
        units = {unit["id"]: unit for unit in manifest["units"]}
        old_units = {unit["id"]: unit for unit in old_manifest["units"]}
        all_current_rows = {}
        current_origins = []
        legends = []

        for group, filename, list_key, id_key, count_key in [
            ("origins", "37-origin-traceability", "formulations", "origin_id", "original_K"),
            ("non_k", "37-non-k-coverage", "records", "control_id", "non_K_controls"),
        ]:
            path = EVIDENCE + filename + ".json"
            old, new = self.baseline_json(path), self.current_json(path)
            old_rows = {row[id_key]: row for row in old[list_key]}
            new_rows = {row[id_key]: row for row in new[list_key]}
            audit_rows = {row["id"]: row for row in audit["records"][group]}
            self.check("identity_sets", set(old_rows) == set(new_rows) == set(audit_rows), filename)
            self.check("unique_ids", len(new_rows) == len(new[list_key]), filename)
            self.check("audit_identity_counts", len(new_rows) == audit["counts"][count_key], filename)
            self.counts[group] = len(new_rows)
            self.check("historical_base", old["base_commit"] == new["base_commit"], filename)
            legend = new["semantic_conservation_legend"]
            legends.append(legend)
            self.check("legend_audit_identity", legend["audited_commit"] == AUDITED_COMMIT and legend["audit_archive_path"] == AUDIT_PATH and legend["audit_archive_sha256"] == hashlib.sha256(self.current(AUDIT_PATH)).hexdigest(), filename)
            valid_forms = set(legend["forms"])
            _, old_csv = csv_rows(self.baseline(EVIDENCE + filename + ".csv").decode("utf-8"), id_key)
            csv_list, new_csv = csv_rows(self.current(EVIDENCE + filename + ".csv").decode("utf-8"), id_key)
            self.check("csv_identity_sets", set(new_csv) == set(new_rows) and len(csv_list) == len(new_csv), filename)

            for row_id, row in new_rows.items():
                previous = old_rows[row_id]
                independent = audit_rows[row_id]
                all_current_rows[row_id] = row
                self.counts["rows"] += 1
                self.check("auditor_original_record_deep_equality", previous == independent["original_record"], row_id)
                for key, value in previous.items():
                    if key not in ALLOWED_ROW_CHANGES:
                        self.check("original_fields_preserved", row.get(key) == value, row_id + ": " + key)
                for key in ["additional_source_paths", "realization_ids"]:
                    if key in previous:
                        self.check("original_lists_preserved", set(previous[key]).issubset(row.get(key, [])), row_id + ": " + key)

                conservation = row["semantic_conservation"]
                basis = conservation["audit_basis"]
                reviews = independent["audit_reviews"]
                self.check("one_primary_audit_review", len(reviews) == 1, row_id)
                review = reviews[0]
                record = review["record"]
                self.check("audit_record_pointers", json_pointer(audit, basis["record_pointer"]) == record, row_id)
                label = record.get("status") or record.get("assessment") or record.get("audit_status")
                note = record.get("comentario") or record.get("reason") or record.get("audit_note") or record.get("judgment")
                self.check("audit_attribution_exact", basis["front"] == review["front"] and basis["category"] == label and basis["note"] == note and basis["artifact_id"] == review["artifact_id"], row_id)
                forms = conservation["forms"]
                self.check("conservation_forms", bool(forms) and set(forms).issubset(valid_forms) and len(forms) == len(set(forms)), row_id)
                self.check("conservation_scope", isinstance(conservation.get("scope"), str) and bool(conservation["scope"].strip()), row_id)
                crosschecks = [json_pointer(audit, pointer) for pointer in conservation.get("audit_crosscheck_pointers", [])]
                self.check("audit_crosschecks_exact", crosschecks == independent["crosschecks"], row_id)
                self.counts["audit_crosschecks"] += len(crosschecks)
                resolution = conservation.get("current_resolution", {})
                if resolution:
                    self.counts["localized_resolutions"] += 1
                    self.check("resolution_fields", bool(resolution.get("finding")) and bool(resolution.get("kind")) and bool(resolution.get("note")), row_id)
                    for unit_id in resolution.get("checked_destinations", []):
                        self.check("resolution_unit_references", unit_id in units, row_id + ": " + unit_id)
                    for source_path in resolution.get("checked_source_paths", []):
                        self.check("resolution_source_references", source_path in row.get("additional_source_paths", []) and self.path(source_path).is_file(), row_id + ": " + source_path)

                source_path = self.path(row["source_path"])
                self.check("source_paths", source_path.is_file(), row_id)
                if source_path.is_file():
                    self.check("source_blob_identity", git_blob(self.current(row["source_path"])) == row["source_blob_sha"], row_id)
                for additional in row.get("additional_source_locators", []):
                    additional_path = additional["path"]
                    self.check("additional_source_membership", additional_path in row.get("additional_source_paths", []), row_id + ": " + additional_path)
                    self.check("additional_source_paths", self.path(additional_path).is_file(), row_id + ": " + additional_path)
                    if self.path(additional_path).is_file():
                        body = self.current(additional_path)
                        self.check("additional_source_blob_identity", git_blob(body) == additional["source_blob_sha"], row_id + ": " + additional_path)
                        self.check("additional_source_text_locators", additional["text_locator"] in body.decode("utf-8"), row_id + ": " + additional_path)

                previous_destinations = {destination_key(d): d for d in previous["destinations"]}
                destinations = {destination_key(d): d for d in row["destinations"]}
                self.check("previous_destinations_preserved", set(previous_destinations).issubset(destinations), row_id)
                self.check("unique_destinations", len(destinations) == len(row["destinations"]), row_id)
                self.counts["previous_destinations"] += len(previous_destinations)
                for key in destinations.keys() - previous_destinations.keys():
                    self.added_destinations.append({"row_id": row_id, "destination": destinations[key]})
                for destination in row["destinations"]:
                    self.verify_destination(row_id, destination)

                flat = new_csv[row_id]
                for key, value in old_csv[row_id].items():
                    if key != "destinations":
                        self.check("original_csv_fields_preserved", flat.get(key) == value, row_id + ": " + key)
                expected_csv = {
                    "destinations": "; ".join(d.get("id", "") + " | " + d["path"] + ("#" + d["anchor"] if d.get("anchor") else "") + " | " + d.get("role", "") for d in row["destinations"]),
                    "additional_source_paths": "; ".join(row.get("additional_source_paths", [])),
                    "conservation_forms": "; ".join(forms),
                    "conservation_scope": conservation["scope"],
                    "audit_front": basis["front"],
                    "audit_category": basis["category"],
                    "audit_review_pointer": AUDIT_PATH + "#" + basis["record_pointer"],
                    "audit_note": basis["note"],
                    "audit_crosscheck_pointers": "; ".join(conservation.get("audit_crosscheck_pointers", [])),
                    "resolution_finding": resolution.get("finding", ""),
                    "resolution_note": resolution.get("note", ""),
                    "destination_semantic_roles": "; ".join(d.get("id", "") + ": " + d["semantic_role"] for d in row["destinations"] if d.get("semantic_role")),
                }
                for key, value in expected_csv.items():
                    self.check("csv_json_correspondence", flat.get(key) == value, row_id + ": " + key)

            if group == "origins":
                current_origins = new[list_key]
            else:
                former_uniform = [row for row in old[list_key] if row.get("integration_status") == "Desarrollo consolidado en destinos Creative, Realization o registro de procedencia; verificación de referencias completada en etapa05."]
                for previous in former_uniform:
                    self.check("uniform_historical_status_replaced", new_rows[previous[id_key]].get("integration_status") != previous["integration_status"], previous[id_key])
                self.counts["historical_uniform_art_statuses_replaced"] = len(former_uniform)

        self.check("consistent_conservation_legend", legends[0] == legends[1], "origin/non-K matrices")
        self.counts["added_destinations"] = len(self.added_destinations)
        self.check("manifest_identity_set", set(units) == set(old_units) and len(units) == len(manifest["units"]), manifest_path)
        self.check("material_locators_preserved", manifest["material_locators"] == old_manifest["material_locators"], manifest_path)
        self.counts["units"] = len(units)
        self.counts["material_locators"] = len(manifest["material_locators"])
        for unit_id, unit in units.items():
            for key in ["id", "title", "origins", "path", "anchor"]:
                self.check("manifest_original_fields", unit.get(key) == old_units[unit_id].get(key), unit_id + ": " + key)
            self.check("manifest_current_blob_hashes", git_blob(self.current(unit["path"])) == unit["source_blob_sha_consolidated"], unit_id)
            reverse_origins = sorted(row["origin_id"] for row in current_origins if unit_id in {d.get("id") for d in row["destinations"]})
            self.check("manifest_reverse_origin_ids", unit["origin_ids"] == reverse_origins, unit_id)
        self.verify_document_links()

    def verify_document_links(self):
        for relative in DOCUMENTS:
            text = self.current(relative).decode("utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", text):
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc:
                    self.counts["external_links_not_retested"] += 1
                    continue
                path = (self.path(relative).parent / unquote(parsed.path)).resolve() if parsed.path else self.path(relative)
                in_repo = path.is_relative_to(self.repo)
                self.check("document_link_scope", in_repo, relative + ": " + target)
                self.check("document_link_paths", in_repo and path.is_file(), relative + ": " + target)
                self.counts["document_local_links"] += 1
                if in_repo and path.is_file() and parsed.fragment:
                    content = self.current(str(path.relative_to(self.repo))).decode("utf-8")
                    anchor = unquote(parsed.fragment)
                    self.check("document_link_anchors", bool(re.search(r'<a\s+id=[\"\x27]' + re.escape(anchor) + r'[\"\x27]', content)), relative + ": " + target)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, help="Git repository root; inferred from the script location when omitted.")
    parser.add_argument("--output", type=Path, help="JSON report path; default: traceability-check.json next to this script.")
    args = parser.parse_args()
    script = Path(__file__).resolve()
    repo = args.repo.resolve() if args.repo else Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=script.parent, text=True).strip())
    verifier = Verification(repo)
    try:
        verifier.verify()
    except Exception as error:
        verifier.check("verification_completed", False, "execution", type(error).__name__ + ": " + str(error))
    else:
        verifier.check("verification_completed", True, "execution")
    totals = {key: sum(result[key] for result in verifier.results.values()) for key in ["checked", "passed", "failed"]}
    status = "PASS" if totals["checked"] > 0 and totals["failed"] == 0 and not verifier.errors else "FAIL"
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip()
    report = {
        "schema": "valiris-stage06-traceability-check-v1",
        "status": status,
        "scope": "Comprobación documental reproducible de trazabilidad corregida; no nueva auditoría semántica, prueba de eficacia ni cierre de P08.",
        "audited_commit": AUDITED_COMMIT,
        "worktree_head_at_execution": head,
        "executed_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "script": {"path": str(script.relative_to(repo)) if script.is_relative_to(repo) else script.name, "sha256": hashlib.sha256(script.read_bytes()).hexdigest()},
        "counts": dict(verifier.counts),
        "check_totals": totals,
        "checks": dict(verifier.results),
        "added_destinations": sorted(verifier.added_destinations, key=lambda value: (value["row_id"], value["destination"]["path"], value["destination"].get("anchor", ""))),
        "inputs": dict(sorted(verifier.inputs.items())),
        "errors": verifier.errors,
        "limits": [
            "Las categorías y notas históricas se comprueban por igualdad con el archivo independiente; sus argumentos no se reauditan semánticamente por código.",
            "La existencia de una ruta, ancla o localizador JSON no demuestra que su contenido tenga igual desarrollo en todos los destinos.",
            "Los localizadores JSON encontrados se resuelven como colección[campo=valor] y requieren coincidencia única; una sintaxis no soportada falla.",
            "Se comprueban enlaces locales del documento 37 y del índice del archivo independiente; no se prueba navegación web, autenticación ni estado vivo de Lucid.",
            "Los recuentos describen identidades y relaciones documentales; no son puntuaciones de calidad ni cantidades de capacidades independientes.",
        ],
    }
    output = args.output.resolve() if args.output else script.with_name("traceability-check.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": status, "counts": report["counts"], "check_totals": totals, "errors": verifier.errors}, ensure_ascii=False))
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())

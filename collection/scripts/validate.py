#!/usr/bin/env python3
"""Verify structure, access, source preservation, and auditable correspondence.

This program makes no claim about creative quality, usability, or independence.
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path
from common import ROOT, anchors, check_target, frontmatter, generated_orientation, markdown_targets, read_json, sha256, write_json


def verify(root: Path, require_exposure=True, require_coverage=True):
    root = root.resolve()
    manifest = read_json(root / "collection/manifest.json")
    errors = []
    baseline = read_json(root / manifest["source_baseline"])
    preserved = []
    for entry in baseline["files"]:
        p = root / entry["path"]
        if not p.is_file() or sha256(p) != entry["sha256"]:
            errors.append({"kind": "source_changed_or_missing", "path": entry["path"]})
        else:
            preserved.append(entry["path"])
    skill_results = []
    paths = []
    for s in manifest["specializations"]:
        folder = root / s["path"]
        main = folder / "SKILL.md"
        try:
            fm = frontmatter(main)
            name, desc = fm.get("name"), fm.get("description")
            if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64 or name != folder.name or name != s["name"]:
                raise ValueError("Invalid name or mismatch with canonical directory")
            if not isinstance(desc, str) or not 1 <= len(desc) <= 1024:
                raise ValueError("Description must be a nonempty string, at most 1024 characters")
            if set(fm) != {"name", "description"}:
                raise ValueError("Unexpected frontmatter fields in this portable core")
            content = main.read_text()
            if "TODO" in content or "/workspace/scratch/" in content:
                raise ValueError("Placeholder or transient path in operative skill")
            for resource in ["references/constitution.md", "references/questions.md", "agents/openai.yaml"]:
                if not (folder / resource).is_file():
                    raise ValueError("Missing resource " + resource)
            skill_results.append({"id": s["id"], "name": name, "words": len(content.split()), "lines": len(content.splitlines()), "description_characters": len(desc), "sha256": sha256(main)})
        except Exception as exc:
            errors.append({"kind": "skill_structure", "path": str(main.relative_to(root)), "error": str(exc)})
        paths.extend(folder.rglob("*.md"))
    paths.extend((root / "collection/shared").glob("*.md"))
    for p in paths:
        for target in markdown_targets(p.read_text(encoding="utf-8")):
            problem = check_target(p, target, root)
            if problem:
                errors.append({"kind": "operative_reference", **problem})
    documentation = [p for p in (root / "collection").rglob("*.md") if p not in paths and not any(part in {".build", "__pycache__"} for part in p.parts)]
    if (root / "COLLECTION.md").is_file():
        documentation.append(root / "COLLECTION.md")
    documentation_links = 0
    for p in documentation:
        for target in markdown_targets(p.read_text(encoding="utf-8")):
            documentation_links += 1
            if problem := check_target(p, target, root):
                errors.append({"kind": "documentation_reference", **problem})
    inventory = read_json(root / "collection/evidence/knowledge-inventory.json")
    units = {u["id"] for u in inventory["units"]}
    enrichments = {e["id"] for e in inventory["enrichments"]}
    actual_units = set()
    for p in (root / "research/piece-08/consolidated/creative").glob("*.md"):
        actual_units.update(re.findall(r"^##\s+(CE-[FAJ]\d{2})\s", p.read_text(), re.M))
    if len(units) != 53 or units != actual_units:
        errors.append({"kind": "knowledge_inventory", "registered": sorted(units), "actual": sorted(actual_units)})
    for u in inventory["units"]:
        problem = check_target(root / "_index.md", u["source"], root)
        if problem:
            errors.append({"kind": "unit_source", **problem})
    corpus_paths = list((root / "research/piece-08/consolidated/creative").glob("*.md"))
    corpus_paths += [root / "research/piece-08/35-intellectual-enrichments.md"]
    corpus_paths += list((root / "research/piece-08/analyses").glob("*.md"))
    corpus_paths += list((root / "research/piece-08/complementary").glob("*.md"))
    inherited_links = []
    for p in corpus_paths:
        for target in markdown_targets(p.read_text()):
            problem = check_target(p, target, root)
            if problem:
                inherited_links.append(problem)
    # Historical defects are reported separately: changing a canonical source to
    # make a validator green would invalidate preservation. They are never hidden.
    realization = set()
    for p in (root / "research/piece-08/consolidated/realization").glob("*.md"):
        realization.update(re.findall(r"^##\s+(RE-[A-Z]\d{2})\s", p.read_text(), re.M))
    if len(realization) != 42:
        errors.append({"kind": "realization_inventory", "count": len(realization)})
    adaptation = read_json(root / "architecture/deliberation-02/evidence/contracts-adaptation.json")
    clauses = {}
    quote_count = 0
    for contract in adaptation["contracts"]:
        original = (root / contract["source"]["path"]).read_text()
        for row in contract["clause_mappings"]:
            clauses[row["id"]] = contract["id"]
            for quote in row["source_clauses"]:
                quote_count += 1
                if quote["text"] not in original:
                    errors.append({"kind": "historical_quote_mismatch", "id": row["id"]})
    coverage = {}
    contract_coverage = {}
    if require_coverage:
        for s in manifest["specializations"]:
            path = root / f"collection/evidence/coverage-{s['id'].lower()}.json"
            if not path.is_file():
                errors.append({"kind": "missing_coverage", "specialization": s["id"]})
                continue
            data = read_json(path)
            for item in data.get("units", []):
                uid = item["id"]
                if uid not in units | enrichments | {"ATLAS"}:
                    errors.append({"kind": "unknown_coverage_unit", "id": uid})
                coverage.setdefault(uid, []).append({"specialization": s["id"], **item})
                for field in ["source", "skill_section", "constitution_section", "question_section"]:
                    value = item.get(field)
                    values = value if isinstance(value, list) else [value]
                    for target in values:
                        if not target:
                            errors.append({"kind": "missing_coverage_location", "id": uid, "specialization": s["id"], "field": field})
                        elif problem := check_target(root / "_index.md", target, root):
                            errors.append({"kind": "coverage_location", "id": uid, "specialization": s["id"], "field": field, **problem})
                for field in ["contribution", "preserved_limits", "adaptation"]:
                    if not item.get(field):
                        errors.append({"kind": "coverage_content", "id": uid, "specialization": s["id"], "field": field})
            for row in data.get("contracts", []):
                cid = row["id"]
                contract_coverage[cid] = {"specialization": s["id"], **row}
                if clauses.get(cid) != s["id"]:
                    errors.append({"kind": "wrong_contract_owner", "id": cid})
                if problem := check_target(root / "_index.md", row["implementation"], root):
                    errors.append({"kind": "contract_location", "id": cid, **problem})
                if not row.get("transformation"):
                    errors.append({"kind": "contract_transformation_missing", "id": cid})
        for missing in sorted((units | enrichments | {"ATLAS"}) - set(coverage)):
            errors.append({"kind": "unmapped_knowledge", "id": missing})
        for missing in sorted(set(clauses) - set(contract_coverage)):
            errors.append({"kind": "unmapped_contract_clause", "id": missing})
    distribution_files_checked = 0
    distributed_markdown_checked = 0
    if require_exposure:
        if not (root / "AGENTS.md").is_file() or (root / "AGENTS.md").read_text() != generated_orientation(root):
            errors.append({"kind": "orientation_not_exposed_or_stale"})
        for s in manifest["specializations"]:
            canonical = root / s["path"] / "SKILL.md"
            exposed = root / ".agents/skills" / s["name"] / "SKILL.md"
            if not exposed.is_file() or sha256(exposed) != sha256(canonical):
                errors.append({"kind": "skill_exposure", "specialization": s["id"]})
        distribution = root / "DISTRIBUTION.json"
        if distribution.exists():
            for item in read_json(distribution)["files"]:
                distribution_files_checked += 1
                p = root / item["path"]
                if not p.is_file() or sha256(p) != item["sha256"]:
                    errors.append({"kind": "distribution_hash", "path": item["path"]})
            for p in (root / ".agents").rglob("*.md"):
                distributed_markdown_checked += 1
                for target in markdown_targets(p.read_text()):
                    if problem := check_target(p, target, root):
                        errors.append({"kind": "distributed_reference", **problem})
    trace_path = root / "research/piece-08/evidence/37-origin-traceability.csv"
    with trace_path.open(newline="", encoding="utf-8") as f:
        trace_count = sum(1 for _ in csv.DictReader(f))
    historical_origins = read_json(root / "research/piece-08/evidence/37-origin-traceability.json")["formulations"]
    historical_controls = read_json(root / "research/piece-08/evidence/37-non-k-coverage.json")["records"]
    historical_relations = sum(len(row.get("destinations", [])) for row in historical_origins + historical_controls)
    report = {"scope": "structural, documentary access and source identity; not creative efficacy", "passed": not errors, "errors": errors, "historical_files_preserved": len(preserved), "historical_files_expected": len(baseline["files"]), "skills": skill_results, "operative_markdown_files_checked": len(paths), "creative_units": len(actual_units), "enrichments": len(enrichments), "realization_units_preserved": len(realization), "source_dossiers": len(list((root / 'research/piece-08/analyses').glob('*.md'))), "complementary_dossiers": len(list((root / 'research/piece-08/complementary').glob('*.md'))), "historical_formulations": trace_count, "historical_additional_controls": len(historical_controls), "historical_traceability_relations": historical_relations, "contract_rows": len(clauses), "exact_contract_quotes": quote_count, "mapped_knowledge_items": len(coverage), "mapped_contract_rows": len(contract_coverage), "inherited_reference_issues": inherited_links, "coverage_is_not_quality_proof": True}
    report.update({"exposure_checked": require_exposure, "coverage_checked": require_coverage, "documentation_markdown_files_checked": len(documentation), "documentation_links_checked": documentation_links, "distribution_files_checked": distribution_files_checked, "distributed_markdown_files_checked": distributed_markdown_checked})
    correspondence = {"status": "implementation correspondence, internally authored", "source_baseline": baseline["base_commit"], "knowledge": coverage, "contracts": contract_coverage, "scope_note": "Locations and substantive adaptation notes support an independent review; counts do not measure intellectual depth or efficacy."}
    return report, correspondence


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--correspondence", type=Path)
    parser.add_argument("--without-exposure", action="store_true")
    parser.add_argument("--without-coverage", action="store_true")
    args = parser.parse_args()
    report, correspondence = verify(args.root, not args.without_exposure, not args.without_coverage)
    if args.report:
        write_json(args.report, report)
    if args.correspondence:
        write_json(args.correspondence, correspondence)
    print({k: v for k, v in report.items() if k not in {"skills", "inherited_reference_issues"}})
    print({"inherited_reference_issues": len(report["inherited_reference_issues"])})
    raise SystemExit(0 if report["passed"] else 1)

#!/usr/bin/env python3
"""Reproduce H05 structural comparisons from preserved Lucid readbacks.

No network, third-party packages, rendering claim, or intellectual-sufficiency
claim. --phase before checks the recovered baseline; after/reload additionally
check the explicit change ledger and persisted second readback.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parent
REPO = HERE.parents[3]
CHECKS: list[dict] = []


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(name: str, ok: bool, **details):
    CHECKS.append({"check": name, "passed": bool(ok), **details})


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(doc: str, phase: str):
    raw = load(HERE / "raw" / f"{doc}-{phase}-row-data.json")
    items = raw["items"]
    by_id = {r["Id"]: {"id": r["Id"], "text": r["Text"],
                         "parentId": r.get("ParentId") or None} for r in items}
    check(f"{doc}/{phase}: complete collection", raw["itemCount"] == len(items),
          reported=raw["itemCount"], recovered=len(items))
    check(f"{doc}/{phase}: unique row IDs", len(items) == len(by_id))
    missing = sorted({r["parentId"] for r in by_id.values()
                      if r["parentId"] is not None and r["parentId"] not in by_id})
    roots = [r["id"] for r in by_id.values() if r["parentId"] is None]
    cycles = []
    for key in by_id:
        seen, current = set(), key
        while current is not None and current in by_id:
            if current in seen:
                cycles.append(key)
                break
            seen.add(current)
            current = by_id[current]["parentId"]
    check(f"{doc}/{phase}: one complete tree", len(roots) == 1 and not missing and not cycles,
          roots=roots, missing_parents=missing, cycle_entries=cycles)
    return by_id


def semantic_atlas_baseline():
    raw = load(HERE / "raw" / "atlas-before-semantic.json")["mindMaps"]
    check("atlas/before: one map in semantic page", len(raw) == 1)
    m = raw[0]
    return [{"canvasId": n["id"], "rowId": json.loads(n["collectionPrimaryKey"]),
             "text": n["label"], "childrenIds": n.get("childrenIds", []),
             "link": n.get("properties", {}).get("Link"),
             "note": n.get("properties", {}).get("Note"),
             "bounds": n.get("properties", {}).get("BoundingBox")}
            for n in [m["rootNode"], *m["nodes"]]]


def readback(doc: str, phase: str, row_data: dict):
    path = HERE / "raw" / f"{doc}-{phase}-full-readback.json"
    nodes = (load(path)["nodes"] if path.exists() else semantic_atlas_baseline())
    cross = {n["canvasId"]: n["rowId"] for n in nodes}
    by_row = {n["rowId"]: n for n in nodes}
    parents, unknown, repeated_parents = {}, [], []
    for n in nodes:
        for child in n["childrenIds"]:
            if child not in cross:
                unknown.append(child)
                continue
            if child in parents:
                repeated_parents.append(child)
            parents[child] = n["rowId"]
    mismatches = []
    for key, n in by_row.items():
        r = row_data.get(key)
        observed = {"id": key, "text": n["text"], "parentId": parents.get(n["canvasId"])}
        if r != observed:
            mismatches.append({"id": key, "row": r, "canvas": observed})
    check(f"{doc}/{phase}: full canvas/row identity crosswalk",
          len(cross) == len(nodes) == len(by_row) == len(row_data)
          and set(by_row) == set(row_data),
          canvas_nodes=len(nodes), row_nodes=len(row_data))
    check(f"{doc}/{phase}: literal text and parent equality", not mismatches
          and not unknown and not repeated_parents, differences=mismatches,
          unknown_children=unknown, repeated_parent_assignments=repeated_parents)
    return {key: {**row_data[key], "canvasId": n["canvasId"],
                  "link": n.get("link"), "inline_links": n.get("inline_links")}
            for key, n in by_row.items() if key in row_data}


def atlas_spec_check(actual: dict, expected_changes=None):
    spec = load(EVIDENCE / "34-intellectual-map-specification.json")["nodes"]
    expected = {n["id"]: {"id": n["id"], "text": n["text"],
                           "parentId": n.get("parentId") or None} for n in spec}
    if expected_changes:
        for n in expected_changes.get("atlas", []):
            if "after_text" in n:
                expected[n["row_id"]]["text"] = n["after_text"]
    differences = [key for key in sorted(set(actual) | set(expected))
                   if actual.get(key) != expected.get(key)]
    check("atlas: exact specification IDs, labels and parents", not differences,
          changed_or_missing_ids=differences)
    ce = sorted(k for k in actual if re.fullmatch(r"CE-[FJA]\d{2}", k))
    re_ids = sorted(k for k in actual if re.fullmatch(r"RE-[MTOCAE]\d{2}", k))
    en = sorted(k for k in actual if re.fullmatch(r"EN\d{2}", k))
    units = load(EVIDENCE / "37-unit-manifest.json")["units"]
    label_mismatch = [u["id"] for u in units
                      if actual.get(u["id"], {}).get("text") != u["id"] + " · " + u["title"]]
    missing_locators = []
    for unit in units:
        file = REPO / unit["path"]
        if not file.exists() or ('id="' + unit["anchor"] + '"') not in file.read_text(encoding="utf-8"):
            missing_locators.append(unit["id"])
    check("atlas: 53 CE, 42 RE, 8 EN and 151 total", (len(ce), len(re_ids), len(en), len(actual)) == (53, 42, 8, 151),
          creative=len(ce), realization=len(re_ids), enrichments=len(en), total=len(actual))
    check("atlas: all 95 unit labels match corpus manifest", not label_mismatch,
          mismatched_unit_labels=label_mismatch)
    check("atlas: all 95 unit paths and anchors exist", not missing_locators,
          missing_unit_locators=missing_locators)


def tree_nodes(doc: str, phase: str):
    raw = load(HERE / "raw" / f"{doc}-{phase}-authoritative-tree.json")
    if "nodes" in raw:
        return {x["id"]: x for x in raw["nodes"]}
    result = {}
    def walk(n, parent=None):
        result[n["id"]] = {"id": n["id"], "text": n["text"], "parentId": parent,
                            "collapsed": n["collapsed"], "side": n.get("side"), "color": n.get("color")}
        for child in n["children"]:
            walk(child, n["id"])
    walk(raw["map"]["root"])
    return result


def compare_trees(doc: str, phase: str, expected_changes: dict):
    original, actual = tree_nodes(doc, "before"), tree_nodes(doc, phase)
    permitted = {n["canvas_id"]: n for n in expected_changes.get(doc, [])}
    mismatches = []
    for key in sorted(set(original) | set(actual)):
        a, b = original.get(key), actual.get(key)
        if a is None or b is None:
            mismatches.append(key)
            continue
        if a.get("parentId") != b.get("parentId") or a.get("collapsed") != b.get("collapsed"):
            mismatches.append(key)
        if b.get("text") != permitted.get(key, {}).get("after_text", a.get("text")):
            mismatches.append(key)
    check(f"{doc}/{phase}: all node identities, parents, collapse and allowed texts preserved",
          not mismatches, mismatch_ids=sorted(set(mismatches)),
          collapsed_before=sum(n.get("collapsed", False) for n in original.values()),
          collapsed_after=sum(n.get("collapsed", False) for n in actual.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=["before", "after", "reload"], default="before")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    phase = args.phase
    baselines = {}
    for doc in ("general", "atlas"):
        row_data = rows(doc, "before")
        baselines[doc] = readback(doc, "before", row_data)
        if doc == "atlas":
            atlas_spec_check(row_data)
        else:
            check("general/before: 315 rows", len(row_data) == 315)
    fragments = load(HERE / "raw" / "atlas-before-fetch-fragments.json")
    assembled = "".join(f["text_fragment"] for f in fragments)
    offsets, offset = [], 0
    for f in fragments:
        offsets.append(f["pagination"]["fragment"]["offset"] == offset)
        offset += len(f["text_fragment"])
    check("atlas/before: paginated fetch complete and coherent",
          all(offsets) and not fragments[-1]["pagination"]["has_more"]
          and fragments[-1]["pagination"]["complete"]
          and len({f["pagination"]["snapshot"] for f in fragments}) == 1
          and len(assembled) == fragments[0]["pagination"]["fragment"]["total_length"]
          and json.loads(assembled) == load(HERE / "raw" / "atlas-before-semantic.json"),
          fragments=len(fragments), characters=len(assembled), snapshot=fragments[0]["pagination"]["snapshot"])
    restore = load(HERE / "raw" / "general-before-full-readback.json")
    check("general/before: temporary expansion fully restored",
          restore["treeExactlyRestored"] and restore["rowsExactlyRestored"]
          and len(restore["collapsedIdsRestored"]) == 9,
          restored_collapses=len(restore["collapsedIdsRestored"]))
    if phase != "before":
        changes = load(HERE / "expected-changes.json")
        for doc in ("general", "atlas"):
            actual_rows = rows(doc, phase)
            actual = readback(doc, phase, actual_rows)
            expected = {k: dict(v) for k, v in baselines[doc].items()}
            for change in changes[doc]:
                item = expected[change["row_id"]]
                check(f"{doc}: change targets recovered text", item["text"] == change["before_text"], row_id=change["row_id"])
                if "after_text" in change:
                    item["text"] = change["after_text"]
                if "after_link" in change:
                    item["link"] = change["after_link"]
            keys = ("id", "text", "parentId", "canvasId", "link")
            difference = [k for k in sorted(set(actual) | set(expected))
                          if {f: actual.get(k, {}).get(f) for f in keys}
                          != {f: expected.get(k, {}).get(f) for f in keys}]
            check(f"{doc}/{phase}: only authorized text/link differences", not difference,
                  unexpected_difference_ids=difference)
            compare_trees(doc, phase, changes)
            if doc == "atlas":
                atlas_spec_check(actual_rows, changes)
            if phase == "reload":
                previous = readback(doc, "after", rows(doc, "after"))
                check(f"{doc}: second readback matches published content and links", actual == previous)
            baseline_links = {k: v["link"] for k, v in baselines[doc].items() if v["link"]}
            observed_links = {k: v["link"] for k, v in actual.items() if v["link"]}
            check(f"{doc}/{phase}: reciprocal map link preserved",
                  observed_links.get("ElMRqXrZBZCi" if doc == "general" else "general-map")
                  == baseline_links.get("ElMRqXrZBZCi" if doc == "general" else "general-map"))
    result = {"finding": "H05", "phase": phase, "passed": all(c["passed"] for c in CHECKS),
              "checks": CHECKS,
              "limits": ["Offline evidence comparison; no claim that live Lucid remains unchanged after these snapshots.",
                         "Counts, hashes and graph checks do not establish intellectual sufficiency or visual legibility.",
                         "Actual visual inspection and functional navigation are recorded separately.",
                         "Baseline links cover block Link properties. Final readbacks additionally preserve inline hyperlink inventories."],
              "input_sha256": {str(p.relative_to(HERE)): digest(p) for p in sorted((HERE / "raw").glob("*.json"))}}
    output = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())

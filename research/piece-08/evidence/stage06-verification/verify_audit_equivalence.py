#!/usr/bin/env python3
"""Check the preserved HTML's archive-data against the original audit JSON.

Uses Python stdlib only. Reads the two fixed original files and writes only the
JSON report. Does not execute JavaScript, render HTML, or reinterpret the audit.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


ORIGINALS = "research/piece-08/audit/stage06-independent/originals/"
FILES = {
    "VALIRIS_P08_Registro_Completo.html": "02e38f6539f83a5d85cb450c610c685e4d2d5e660bd016649dd70ab2c9fd029e",
    "VALIRIS_P08_Evidencias_Auditoria.json": "8af22ea8276b2d32fa727ff2621ca6f44e273159876f3e94373eb50042a66c7a",
}
AUDITED_COMMIT = "2e79471417775433cb6a2e09d4653fe6c0dfa5e7"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    script = Path(__file__).resolve()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=script.parents[4])
    parser.add_argument("--output", type=Path, default=script.with_name("audit-equivalence-check.json"))
    args = parser.parse_args()
    repo = args.repo.resolve()
    report = {
        "schema": "valiris-stage06-audit-equivalence-check-v1",
        "audited_commit": AUDITED_COMMIT,
        "executed_at_utc": datetime.now(timezone.utc).isoformat(),
        "script": {"path": str(script.relative_to(repo)) if script.is_relative_to(repo) else script.name, "sha256": sha256(script.read_bytes())},
        "method": [
            "Read original HTML and JSON bytes; verify both fixed SHA-256 identities.",
            "Extract the unique script element whose id is archive-data, without executing HTML or JavaScript.",
            "Parse both JSON values and compare their Python objects and their sorted canonical JSON serializations.",
            "Record all outcomes from the comparisons; any mismatch or parse/read error produces FAIL and a nonzero exit status.",
        ],
        "inputs": {}, "checks": [], "errors": [],
        "limits": [
            "Equality of stored data does not re-audit the independent judgments or convert them into a new verdict.",
            "No rendering, user interaction, remote retrieval or source beyond the two preserved original files is examined.",
        ],
    }

    def check(name, passed):
        report["checks"].append({"id": name, "passed": bool(passed)})
        if not passed:
            report["errors"].append(name)

    try:
        report["worktree_head_at_execution"] = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True, stderr=subprocess.PIPE).strip()
        raw = {}
        for filename, expected in FILES.items():
            relative = ORIGINALS + filename
            data = (repo / relative).read_bytes()
            raw[filename] = data
            actual = sha256(data)
            report["inputs"][relative] = {"bytes": len(data), "sha256": actual, "expected_sha256": expected}
            check(filename + ": fixed original SHA-256", actual == expected)
        html = raw["VALIRIS_P08_Registro_Completo.html"].decode("utf-8")
        matches = re.findall(r'<script\b[^>]*\bid\s*=\s*[\"\x27]archive-data[\"\x27][^>]*>([\s\S]*?)</script\s*>', html, re.I)
        check("exactly_one_archive_data_element", len(matches) == 1)
        if len(matches) != 1:
            raise ValueError("Expected exactly one archive-data script element")
        embedded = json.loads(matches[0])
        original = json.loads(raw["VALIRIS_P08_Evidencias_Auditoria.json"])
        canonical = lambda value: json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
        left, right = canonical(embedded), canonical(original)
        check("deep_object_equality", embedded == original)
        check("canonical_json_equality", left == right)
        check("fixed_audit_commit_in_both", embedded.get("audit_commit") == original.get("audit_commit") == AUDITED_COMMIT)
        report["comparison"] = {"embedded_json_source_bytes": len(matches[0].encode("utf-8")), "embedded_json_source_sha256": sha256(matches[0].encode("utf-8")), "embedded_canonical_sha256": sha256(left), "original_canonical_sha256": sha256(right)}
    except Exception as error:
        report["errors"].append({"type": type(error).__name__, "message": str(error)})
    report["status"] = "PASS" if report["checks"] and not report["errors"] and all(item["passed"] for item in report["checks"]) else "FAIL"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "checks": len(report["checks"]), "errors": report["errors"]}, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())

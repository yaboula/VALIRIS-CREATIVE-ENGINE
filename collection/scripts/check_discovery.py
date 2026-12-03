#!/usr/bin/env python3
"""Observe native Codex skill discovery without requesting a model turn.

Only VALIRIS entries are retained. The rest of the user's skill catalogue is
neither printed nor persisted in the public evidence.
"""
from __future__ import annotations

import argparse
import json
import os
import selectors
import subprocess
import time
from pathlib import Path
from common import ROOT, read_json, write_json


def observe(root: Path, timeout=30, sqlite_dir: Path | None = None):
    root = root.resolve()
    version = subprocess.check_output(["codex", "--version"], text=True).strip()
    command = ["codex"]
    if sqlite_dir is not None:
        sqlite_dir = sqlite_dir.resolve()
        sqlite_dir.mkdir(parents=True, exist_ok=True)
        command.extend(["-c", "sqlite_home=" + json.dumps(str(sqlite_dir))])
    command.append("app-server")
    process = subprocess.Popen(command, cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, bufsize=0)
    selector = selectors.DefaultSelector()
    selector.register(process.stdout, selectors.EVENT_READ, "stdout")
    selector.register(process.stderr, selectors.EVENT_READ, "stderr")
    buffer = b""
    stderr_bytes = 0
    def send(obj):
        process.stdin.write((json.dumps(obj) + "\n").encode())
        process.stdin.flush()
    def response(identifier):
        nonlocal buffer, stderr_bytes
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            while b"\n" in buffer:
                line, buffer = buffer.split(b"\n", 1)
                try:
                    obj = json.loads(line)
                except (ValueError, UnicodeDecodeError):
                    continue
                if obj.get("id") == identifier:
                    return obj
            if process.poll() is not None:
                raise RuntimeError(f"App Server exited before response {identifier}: {process.returncode}")
            for key, _ in selector.select(min(0.5, max(0, deadline - time.monotonic()))):
                chunk = os.read(key.fileobj.fileno(), 65536)
                if not chunk:
                    selector.unregister(key.fileobj)
                elif key.data == "stdout":
                    buffer += chunk
                else:
                    stderr_bytes += len(chunk)
        raise TimeoutError(f"No response for {identifier} in {timeout}s")
    try:
        send({"id": 1, "method": "initialize", "params": {"clientInfo": {"name": "valiris_verification", "title": "VALIRIS verification", "version": "0.1.0"}}})
        initialized = response(1)
        if "error" in initialized:
            raise RuntimeError(str(initialized["error"]))
        send({"method": "initialized", "params": {}})
        send({"id": 2, "method": "skills/list", "params": {"cwds": [str(root)], "forceReload": True}})
        result = response(2)
        if "error" in result:
            raise RuntimeError(str(result["error"]))
        discovered = []
        relevant_errors = []
        unrelated_error_count = 0
        for cwd in result.get("result", {}).get("data", []):
            for skill in cwd.get("skills", []):
                if skill.get("name", "").startswith("valiris-"):
                    row = dict(skill)
                    for key in ["path", "skillPath"]:
                        if key in row:
                            row[key] = str(row[key]).replace(str(root), "<collection-root>")
                    discovered.append(row)
            for error in cwd.get("errors", []):
                if "valiris-" in str(error):
                    relevant_errors.append(str(error).replace(str(root), "<collection-root>"))
                else:
                    unrelated_error_count += 1
        expected = {s["name"] for s in read_json(root / "collection/manifest.json")["specializations"]}
        seen = {s["name"] for s in discovered if s.get("enabled", True)}
        return {"surface": "Codex App Server skills/list, native discovery without model inference", "codex_version": version, "expected": sorted(expected), "discovered": discovered, "missing": sorted(expected - seen), "duplicate_names": sorted(n for n in expected if sum(x['name'] == n for x in discovered) > 1), "collection_errors": relevant_errors, "other_host_error_count": unrelated_error_count, "stderr_byte_count_not_published": stderr_bytes, "passed": expected <= seen and not relevant_errors and len(discovered) == 7, "model_execution": False, "personal_configuration_modified": False, "catalogue_filtered_to_collection": True, "sqlite_state_location": "explicit task directory via documented sqlite_home" if sqlite_dir else "host default"}
    finally:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)
        selector.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--sqlite-dir", type=Path, help="Optional writable runtime-state directory; does not change personal configuration")
    args = parser.parse_args()
    try:
        report = observe(args.root, sqlite_dir=args.sqlite_dir)
    except Exception as exc:
        report = {"surface": "Codex App Server skills/list", "passed": False, "failure": str(exc), "model_execution": False, "personal_configuration_modified": False}
    write_json(args.report, report)
    print({k: v for k, v in report.items() if k != "discovered"})
    raise SystemExit(0 if report["passed"] else 1)

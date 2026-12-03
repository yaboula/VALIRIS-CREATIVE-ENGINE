#!/usr/bin/env python3
"""Build a complete portable workspace; individual skill folders are not a bundle."""
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path
from common import ROOT, read_json, sha256, write_json
from expose import expose


def build(output: Path, root: Path = ROOT):
    output = output.resolve()
    source_root = root.resolve()
    if output == source_root or output in source_root.parents or source_root in output.parents:
        raise ValueError("Output must be outside the source repository and cannot be its ancestor.")
    if output.exists() and any(output.iterdir()):
        raise FileExistsError("Output must be absent or empty; no existing work is overwritten.")
    base = read_json(root / "collection/evidence/source-baseline.json")
    paths = {entry["path"] for entry in base["files"]}
    # Only the canonical collection is exported. Temporary tests and caches do
    # not become product dependencies. Historical files are exact, inert copies.
    for p in (root / "collection").rglob("*"):
        if p.is_file() and not any(part in {".build", "__pycache__"} for part in p.relative_to(root / "collection").parts) and p.suffix != ".pyc":
            paths.add(p.relative_to(root).as_posix())
    for extra in ["COLLECTION.md"]:
        if (root / extra).is_file():
            paths.add(extra)
    output.mkdir(parents=True, exist_ok=True)
    files = []
    for name in sorted(paths):
        source = root / name
        dest = output / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)
        files.append({"path": name, "source": name, "sha256": sha256(dest)})
    exposure = expose(output, materialize=True)
    for path in sorted((output / ".agents").rglob("*")):
        if path.is_file():
            rel = path.relative_to(output).as_posix()
            source = rel.replace(".agents/skills/", "collection/skills/", 1).replace(".agents/shared/", "collection/shared/", 1)
            files.append({"path": rel, "source": source, "sha256": sha256(path), "adaptation": "byte-identical generated copy"})
    files.append({"path": "AGENTS.md", "source": "collection/shared/orientation.md", "sha256": sha256(output / "AGENTS.md"), "adaptation": "relative links rebased; body preserved"})
    current = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=root, text=True).strip())
    manifest = {"kind": "complete-workspace", "version": read_json(root / "collection/manifest.json")["version"], "historical_base": base["base_commit"], "observed_git_head": current, "source_worktree_dirty": dirty, "files": files, "exposure": exposure, "no_personal_installation": True, "individual_folders_are_not_self_contained": True}
    write_json(output / "DISTRIBUTION.json", manifest)
    return {"output": str(output), "files": len(files), "historical_files": len(base["files"]), "bytes": sum((output / e["path"]).stat().st_size for e in files), **exposure}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    print(build(args.out))

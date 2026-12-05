#!/usr/bin/env python3
"""Expose the canonical collection to Codex without a personal installation."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
from common import ROOT, frontmatter, generated_orientation, read_json


def expose(root: Path, materialize=False):
    import shutil
    manifest = read_json(root / "collection/manifest.json")
    for skill in manifest["specializations"]:
        source = root / skill["path"]
        data = frontmatter(source / "SKILL.md")
        if data.get("name") != skill["name"] or "TODO" in (source / "SKILL.md").read_text():
            raise ValueError(f"Incomplete skill: {source}")
    agents = root / "AGENTS.md"
    generated = generated_orientation(root)
    if agents.exists() and not agents.read_text().startswith("<!-- Generado desde collection/shared/orientation.md;"):
        raise FileExistsError("Existing AGENTS.md is not managed by this collection; refusing to overwrite it.")
    target_root = root / ".agents/skills"
    target_root.mkdir(parents=True, exist_ok=True)
    for skill in manifest["specializations"]:
        source = root / skill["path"]
        dest = target_root / skill["name"]
        if materialize:
            if dest.exists() or dest.is_symlink():
                raise FileExistsError(f"Refusing to overwrite {dest}")
            shutil.copytree(source, dest)
        else:
            relative = os.path.relpath(source, dest.parent)
            if dest.is_symlink() and os.readlink(dest) == relative:
                continue
            if dest.exists() or dest.is_symlink():
                raise FileExistsError(f"Refusing to overwrite {dest}")
            dest.symlink_to(relative, target_is_directory=True)
    if materialize:
        shutil.copytree(root / "collection/shared", root / ".agents/shared")
    agents.write_text(generated, encoding="utf-8")
    return {"skills": len(manifest["specializations"]), "orientation_bytes": len(generated.encode()), "materialized": materialize}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    print(expose(args.root.resolve()))

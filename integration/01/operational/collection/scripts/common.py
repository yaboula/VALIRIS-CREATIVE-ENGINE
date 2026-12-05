"""Small, deterministic helpers for packaging and auditing the VALIRIS collection."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frontmatter(path: Path) -> dict:
    # Authoring uses YAML. This audit deliberately uses its parser rather than
    # treating a colon in prose or a folded description as an ad-hoc format.
    try:
        import yaml
    except ImportError as exc:
        raise RuntimeError("Structural verification requires PyYAML; runtime use does not.") from exc
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not match:
        raise ValueError(f"Missing YAML frontmatter: {path}")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError(f"Frontmatter must be a mapping: {path}")
    return data


def heading_slug(heading: str) -> str:
    heading = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"<[^>]+>", "", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")


def anchors(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    result = set(re.findall(r"\bid=[\"']([^\"']+)[\"']", text))
    seen = {}
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", text, re.M):
        base = heading_slug(heading)
        count = seen.get(base, 0)
        result.add(base if count == 0 else f"{base}-{count}")
        seen[base] = count + 1
    return result


def markdown_targets(text: str):
    # Local paths in this collection contain no literal parentheses. External
    # URLs are classified before resolution; their availability is not inferred.
    for match in re.finditer(r"\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", text):
        yield match.group(1).strip("<>")
    for match in re.finditer(r"^\[[^]]+\]:\s*(\S+)", text, re.M):
        yield match.group(1).strip("<>")


def check_target(source: Path, target: str, root: Path):
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc:
        return None
    dest = (source.parent / unquote(parsed.path)).resolve() if parsed.path else source.resolve()
    try:
        relative = dest.relative_to(root.resolve())
    except ValueError:
        return {"source": str(source.relative_to(root)), "target": target, "reason": "outside root"}
    if not dest.exists():
        return {"source": str(source.relative_to(root)), "target": target, "reason": "missing path"}
    if parsed.fragment and dest.suffix.lower() == ".md" and unquote(parsed.fragment) not in anchors(dest):
        return {"source": str(source.relative_to(root)), "target": target, "reason": "missing anchor", "resolved": str(relative)}
    return None


def generated_orientation(root: Path) -> str:
    path = root / "collection/shared/orientation.md"
    text = path.read_text(encoding="utf-8")
    def replace(match):
        target = match.group(1)
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc:
            return match.group(0)
        dest = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path.resolve()
        relative = dest.relative_to(root.resolve()).as_posix()
        if parsed.fragment:
            relative += "#" + parsed.fragment
        return "](" + relative + ")"
    text = re.sub(r"\]\(([^\s)]+)\)", replace, text)
    return ("<!-- Generado desde collection/shared/orientation.md; editar la fuente y regenerar. -->\n"
            "<!-- Orientación de proyecto; las instrucciones del encargo conservan su autoridad. -->\n\n" + text)

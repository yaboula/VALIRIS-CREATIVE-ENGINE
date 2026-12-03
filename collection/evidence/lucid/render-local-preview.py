#!/usr/bin/env python3
"""Render the prepared specification locally, without any Lucid operation.

These are local PNG/SVG representations, never Lucid exports. The renderer uses
the restricted rectangles, straight connectors and title/body text authored in
build-specification.py. Pillow and a local DejaVu Sans font render the PNGs.
"""
from __future__ import annotations

import hashlib
import html
import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
SPEC = OUT / "collection-map-standard-import.json"
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
FONT = Path("/usr/share/fonts/truetype/dejavu")
spec = json.loads(SPEC.read_text())
page_files = {p["id"]: f"page-{i}-local.svg" for i, p in enumerate(spec["pages"], 1)}


def svg_tag(tag):
    return "{" + NS + "}" + tag


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(str(FONT / name), round(size))


def plain(text):
    return html.unescape(re.sub("<[^>]+>", "", text))


def normalize(text):
    return " ".join(text.split())


def wrap(text, face, width):
    lines, row = [], ""
    for word in text.split():
        candidate = row + (" " if row else "") + word
        if row and face.getlength(candidate) > width:
            lines.append(row)
            row = word
        else:
            row = candidate
    lines.append(row)
    return lines


def text_runs(shape):
    content = shape["text"]
    body_size = float(re.search(r'<p style="font-size:([\d.]+)px', content)[1])
    title_match = re.search(r'<span style="font-size:([\d.]+)px"><b>(.*?)</b></span>', content)
    title_size, title = float(title_match[1]), plain(title_match[2])
    after = content[title_match.end():]
    after = re.sub(r"</p>$", "", after).removeprefix("<br>")
    bodies = [plain(line) for line in after.split("<br>")] if after else []
    box = shape["boundingBox"]
    title_face, body_face = font(title_size, True), font(body_size)
    width = box["w"] - 48
    runs = [(t, title_size, True) for t in wrap(title, title_face, width)]
    runs += [(t, body_size, False) for part in bodies for t in wrap(part, body_face, width)]
    return runs


def endpoint(ep, shapes):
    assert ep["type"] == "shapeEndpoint"
    box = shapes[ep["shapeId"]]["boundingBox"]
    rel = ep["position"]
    return (box["x"] + box["w"] * rel["x"], box["y"] + box["h"] * rel["y"])


reports = []
for index, page in enumerate(spec["pages"], 1):
    shapes = {s["id"]: s for s in page["shapes"]}
    width = math.ceil(max(s["boundingBox"]["x"] + s["boundingBox"]["w"] for s in shapes.values()) + 60)
    height = math.ceil(max(s["boundingBox"]["y"] + s["boundingBox"]["h"] for s in shapes.values()) + 60)
    svg = ET.Element(svg_tag("svg"), {"width": str(width), "height": str(height), "viewBox": f"0 0 {width} {height}"})
    ET.SubElement(svg, svg_tag("title")).text = "Representación local — " + page["title"]
    ET.SubElement(svg, svg_tag("desc")).text = "Generada localmente desde la especificación preparada. No es exportación de Lucid; la creación remota fue rechazada por revisión automática."
    ET.SubElement(svg, svg_tag("rect"), {"x": "0", "y": "0", "width": str(width), "height": str(height), "fill": "#FFFFFF"})
    png = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(png)
    for line in page["lines"]:
        assert line["lineType"] == "straight"
        a, b = endpoint(line["endpoint1"], shapes), endpoint(line["endpoint2"], shapes)
        color, thickness = line["stroke"]["color"], line["stroke"]["width"]
        draw.line([a, b], fill=color, width=round(thickness))
        ET.SubElement(svg, svg_tag("line"), {"id": line["id"], "x1": str(a[0]), "y1": str(a[1]), "x2": str(b[0]), "y2": str(b[1]), "stroke": color, "stroke-width": str(thickness)})
        if line["endpoint2"]["style"] == "arrow":
            angle = math.atan2(b[1] - a[1], b[0] - a[0])
            back = (b[0] - 17 * math.cos(angle), b[1] - 17 * math.sin(angle))
            side = (-7 * math.sin(angle), 7 * math.cos(angle))
            points = [b, (back[0] + side[0], back[1] + side[1]), (back[0] - side[0], back[1] - side[1])]
            draw.polygon(points, fill=color)
            ET.SubElement(svg, svg_tag("polygon"), {"points": " ".join(f"{x},{y}" for x, y in points), "fill": color})
    expected_text = {}
    fit_issues = []
    actions = []
    for shape in page["shapes"]:
        assert shape["type"] == "rectangle"
        box, style = shape["boundingBox"], shape["style"]
        x, y, w, h = (box[k] for k in ("x", "y", "w", "h"))
        parent = svg
        if shape.get("actions"):
            action = shape["actions"][0]
            target = action["url"] if action["type"] == "url" else page_files[action["pageId"]]
            parent = ET.SubElement(svg, svg_tag("a"), {"href": target})
            actions.append({"shape_id": shape["id"], "target": target})
        group = ET.SubElement(parent, svg_tag("g"), {"id": shape["id"]})
        if shape.get("note"):
            ET.SubElement(group, svg_tag("desc")).text = shape["note"]
        fill, stroke, color = style["fill"]["color"], style["stroke"]["color"], style["textColor"]
        thickness = style["stroke"]["width"]
        draw.rectangle((x, y, x + w, y + h), fill=fill, outline=stroke, width=round(thickness))
        ET.SubElement(group, svg_tag("rect"), {"x": str(x), "y": str(y), "width": str(w), "height": str(h), "fill": fill, "stroke": stroke, "stroke-width": str(thickness)})
        runs = text_runs(shape)
        total_height = sum(size * 1.28 for _, size, _ in runs)
        if total_height > h - 24:
            fit_issues.append({"shape_id": shape["id"], "text_height": total_height, "box_height": h})
        top = y + (h - total_height) / 2
        for text, size, bold in runs:
            face = font(size, bold)
            ascent, descent = face.getmetrics()
            baseline = top + (size * 1.28 - ascent - descent) / 2 + ascent
            left = x + (w - face.getlength(text)) / 2
            draw.text((left, baseline), text, font=face, fill=color, anchor="ls")
            node = ET.SubElement(group, svg_tag("text"), {"x": str(x + w / 2), "y": str(baseline), "text-anchor": "middle", "font-family": "DejaVu Sans", "font-size": str(size), "font-weight": "bold" if bold else "normal", "fill": color})
            node.text = text
            top += size * 1.28
        expected_text[shape["id"]] = normalize(plain(shape["text"].replace("<br>", " ").replace("</span>", "</span> ")))
    svg_path, png_path = OUT / f"page-{index}-local.svg", OUT / f"page-{index}-local.png"
    ET.ElementTree(svg).write(svg_path, encoding="utf-8", xml_declaration=True)
    png.save(png_path)
    reloaded = ET.parse(svg_path)
    actual_text = {}
    for group in reloaded.findall(".//" + svg_tag("g")):
        actual_text[group.attrib["id"]] = normalize(" ".join(n.text or "" for n in group.findall(svg_tag("text"))))
    mismatches = [sid for sid, value in expected_text.items() if actual_text.get(sid) != value]
    assert not fit_issues, fit_issues
    assert not mismatches, mismatches
    reports.append({"page": index, "title": page["title"], "source_page_id": page["id"], "width": width, "height": height,
                    "shapes": len(shapes), "connectors": len(page["lines"]), "actions": actions,
                    "text_readback_mismatches": mismatches, "text_fit_issues": fit_issues,
                    "svg": svg_path.name, "png": png_path.name, "svg_sha256": digest(svg_path), "png_sha256": digest(png_path)})
report = {"kind": "local-specification-to-svg-readback", "source": SPEC.name, "source_sha256": digest(SPEC),
          "lucid_document_created": False, "lucid_export": False,
          "limits": "Local geometry and text comparison. Does not verify Lucid rendering, native navigation, permissions, model execution or creative efficacy.", "pages": reports}
(OUT / "local-readback.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"pages": len(reports), "text_readback_mismatches": 0, "text_fit_issues": 0,
                  "dimensions": [[p["width"], p["height"]] for p in reports]}, ensure_ascii=False))

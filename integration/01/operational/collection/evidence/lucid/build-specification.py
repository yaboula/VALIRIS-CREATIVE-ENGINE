#!/usr/bin/env python3
"""Reproduce the three-page map's submitted Standard Import specification.

This builds a local specification only. It never calls Lucid or changes sharing.
The canvas separates conceptual relationships from file exposure and evidence.
"""
from __future__ import annotations

import html
import json
import math
from pathlib import Path

OUT = Path(__file__).parent
ROOT = OUT.parents[2]
GITHUB = "https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE"
BLOB = GITHUB + "/blob/main/"
TREE = GITHUB + "/tree/main/"
INK = "#24364A"
LINE = "#8293A4"
BLUE = "#EAF1F8"
GREEN = "#E6F2EE"
LILAC = "#F0EAF7"
AMBER = "#FFF6E5"
PAPER = "#F7F9FC"


def block(pid, sid, x, y, w, h, title, body="", fill=PAPER,
          border="#CAD4DF", title_px=30, body_px=23, url=None,
          goto=None, note=None, color=INK):
    text = (f'<p style="font-size:{body_px}px;text-align:center;'
            f'font-family:Arial;color:{color}">'
            f'<span style="font-size:{title_px}px"><b>{html.escape(title)}</b></span>')
    if body:
        text += "<br>" + "<br>".join(html.escape(line) for line in body.split("\n"))
    text += "</p>"
    item = {
        "id": f"{pid}-{sid}", "type": "rectangle",
        "boundingBox": {"x": x, "y": y, "w": w, "h": h},
        "text": text,
        "style": {"fill": {"type": "color", "color": fill},
                  "stroke": {"color": border, "width": 2, "style": "solid"},
                  "textColor": color},
    }
    if url:
        item["actions"] = [{"type": "url", "url": url, "newWindow": True}]
    if goto:
        item["actions"] = [{"type": "gotoPage", "pageId": goto}]
    if note:
        item["note"] = note
    return item


def connector(pid, sid, a, b, arrow=False, pa=None, pb=None):
    """Use explicit relative endpoints so validation models the visible path."""
    ba, bb = a["boundingBox"], b["boundingBox"]
    if pa is None:
        ca = (ba["x"] + ba["w"] / 2, ba["y"] + ba["h"] / 2)
        cb = (bb["x"] + bb["w"] / 2, bb["y"] + bb["h"] / 2)
        dx, dy = cb[0] - ca[0], cb[1] - ca[1]
        ta = min(ba["w"] / (2 * abs(dx)) if dx else float("inf"),
                 ba["h"] / (2 * abs(dy)) if dy else float("inf"))
        tb = min(bb["w"] / (2 * abs(dx)) if dx else float("inf"),
                 bb["h"] / (2 * abs(dy)) if dy else float("inf"))
        pa = {"x": 0.5 + ta * dx / ba["w"], "y": 0.5 + ta * dy / ba["h"]}
        pb = {"x": 0.5 - tb * dx / bb["w"], "y": 0.5 - tb * dy / bb["h"]}
    return {
        "id": f"{pid}-{sid}", "lineType": "straight",
        "endpoint1": {"type": "shapeEndpoint", "style": "none", "shapeId": a["id"], "position": pa},
        "endpoint2": {"type": "shapeEndpoint", "style": "arrow" if arrow else "none", "shapeId": b["id"], "position": pb},
        "stroke": {"color": LINE, "width": 2, "style": "solid"},
    }


def header(pid, title, subtitle):
    return block(pid, "title", 80, 40, 2370, 150, title, subtitle,
                 fill="#FFFFFF", border="#FFFFFF", title_px=42, body_px=25)


manifest = json.loads((ROOT / "collection/manifest.json").read_text())
assert manifest["version"] == "0.1.0-rc.1"
assert len(manifest["specializations"]) == 7
for skill in manifest["specializations"]:
    for name in ("SKILL.md", "references/constitution.md", "references/questions.md"):
        text = (ROOT / skill["path"] / name).read_text()
        assert "[TODO" not in text and len(text.strip()) > 100

pages = []

# Page 1: the central object is a shared possibility, never an eighth role.
p = "responsibilities"
shapes = [header(p, "VALIRIS · Siete responsabilidades, origen libre",
                 "Representación local · Candidata 0.1.0-rc.1 · Un agente")]
center = block(p, "possibility", 900, 820, 600, 240,
               "POSIBILIDAD COMPARTIDA",
               "Una relación todavía en formación\npuede cambiar por cualquier juicio.\nEl agente mantiene la continuidad.",
               fill="#263D52", border="#263D52", color="#FFFFFF", title_px=30,
               note="Objeto del trabajo compartido, no rol, router ni autoridad adicional. Las relaciones dibujadas son contribuciones intelectuales, no invocaciones automáticas.")
shapes.append(center)
roles = [
    ("P07", "Dirección artística", "Materia, carácter\ny relaciones sensibles", LILAC),
    ("P05", "Conceptos de interacción", "Intención, acción\ny posibilidades de continuar", BLUE),
    ("P02", "Soluciones funcionales", "Transformaciones que\nproducen capacidad", GREEN),
    ("P03", "Arquitectura de la experiencia", "Ámbitos, perspectivas\ny momentos relacionados", BLUE),
    ("P04", "Experiencia del usuario", "Agencia, esfuerzo\ny significado vivido", LILAC),
    ("P01", "Concepto creativo", "Qué merece existir\ny qué sostiene su valor", GREEN),
    ("P06", "Conceptos de interfaz", "Representaciones para\npercibir y pensar", BLUE),
]
lines = []
for i, (rid, title, body, fill) in enumerate(roles):
    angle = math.radians(-90 + 360 * i / 7)
    x = round(1200 + 900 * math.cos(angle) - 240, 2)
    y = round(940 + 580 * math.sin(angle) - 95, 2)
    source = next(s for s in manifest["specializations"] if s["id"] == rid)
    node = block(p, rid.lower(), x, y, 480, 190, f"{rid} · {title}", body,
                 fill=fill, title_px=29, body_px=24,
                 url=BLOB + source["path"] + "/SKILL.md",
                 note="Paquete editorial construido. Puede iniciar una concepción y contribuir a otra. El identificador conserva la responsabilidad histórica; no expresa orden de ejecución.")
    shapes.append(node)
    lines.append(connector(p, "relation-" + rid.lower(), center, node))
shapes.extend([
    block(p, "principle", 80, 1760, 1130, 210, "Contribuciones recíprocas",
          "La lectura y el juicio son selectivos.\nNo hay secuencia, ronda de siete ni dueño exclusivo del origen.\nLas líneas representan relaciones; no llamadas automáticas.",
          fill=PAPER, title_px=28, body_px=23,
          url=BLOB + "collection/shared/orientation.md"),
    block(p, "knowledge-link", 1330, 1760, 480, 210, "Patrimonio y operación",
          "A/B/C/D · fuentes\nexposición y entrega", goto="knowledge", fill=GREEN, title_px=29),
    block(p, "continuity-link", 1930, 1760, 480, 210, "Continuidad y evidencia",
          "Autoridad · suficiencia\nfrontera y comprobaciones", goto="continuity", fill=BLUE, title_px=29),
])
pages.append({"id": p, "title": "Responsabilidades y posibilidad compartida", "shapes": shapes, "lines": lines})

# Page 2: four proximities are a field of selective access, not learning stages.
p = "knowledge"
shapes = [header(p, "Patrimonio próximo, fuente única y entrega íntegra",
                 "Representación local · Proximidades de lectura y entrega íntegra")]
A = block(p, "a", 80, 320, 520, 250, "A · Constitución próxima",
          "SKILL.md incorpora mecanismos.\nconstitution.md desarrolla\nejemplos, condiciones y límites.", fill=LILAC,
          url=TREE + "collection/skills")
B = block(p, "b", 720, 320, 520, 250, "B · Preguntas y relaciones",
          "questions.md abre posibilidades.\ninterdisciplinary.md relaciona\ncontribuciones entre juicios.", fill=BLUE, title_px=26, body_px=22,
          url=BLOB + "collection/shared/interdisciplinary.md")
C = block(p, "c", 80, 790, 520, 250, "C · Patrimonio común",
          "53 unidades Creative · 13 capítulos\n8 enriquecimientos y atlas.\nÍndice de acceso íntegro.", fill=GREEN,
          url=BLOB + "collection/shared/knowledge-index.md")
D = block(p, "d", 720, 790, 520, 250, "D · Profundización contextual",
          "31 expedientes y 8 complementarios.\nFuentes y materiales con\nprocedencia y límites de observación.", fill=AMBER, title_px=26, body_px=22,
          url=TREE + "research/piece-08")
source = block(p, "source", 1630, 320, 700, 250, "Fuente editorial canónica",
               "collection/ y patrimonio histórico\nFuentes y evidencia versionadas en GitHub.\nmanifest.json identifica la candidata.",
               fill="#263D52", border="#263D52", color="#FFFFFF", title_px=28,
               url=BLOB + "collection/manifest.json")
exposure = block(p, "exposure", 1370, 870, 480, 280, "Exposición en el repo",
                 "AGENTS.md: orientación común\n.agents/skills: siete enlaces\nAdaptación generada por expose.py",
                 fill=BLUE, title_px=26, body_px=22,
                 url=BLOB + "AGENTS.md",
                 note="Se observó AGENTS.md generado y siete enlaces existentes en .agents/skills. Su presencia física no se presenta como descubrimiento nativo validado. Evidencia vigente: " + BLOB + "collection/evidence/native-discovery.json")
distribution = block(p, "distribution", 1970, 870, 480, 280, "Entrega completa",
                     "build.py: proyecto íntegro\nArchivos físicos + DISTRIBUTION.json\nCorrespondencia y hashes",
                     fill=GREEN, title_px=26, body_px=22,
                     url=BLOB + "collection/scripts/build.py",
                     note="El generador está construido. El estado de la generación y comprobación del artefacto corresponde al expediente de verificación. Las carpetas individuales no son paquetes autónomos.")
shapes.extend([A, B, C, D, source, exposure, distribution,
    block(p, "reading", 80, 1300, 1160, 230, "Acceso selectivo con profundidad",
          "El agente abre lo que la posibilidad necesita.\nLeer una fuente no equivale a ejercer su juicio ni a adoptar una decisión.\nLos enlaces conservan acceso; no cargan recursos por sí solos.",
          fill=PAPER, title_px=29, body_px=24,
          url=BLOB + "collection/shared/knowledge-index.md"),
    block(p, "bundle", 1370, 1370, 1080, 230, "La colección completa es la unidad de entrega",
          "Repositorio completo o espacio de trabajo generado.\nLos paquetes aislados requieren recursos comunes y patrimonio.\nEl núcleo intelectual conserva portabilidad.",
          fill=AMBER, title_px=29, body_px=24,
          url=BLOB + "collection/docs/02-integration-decisions.md"),
])
lines = [connector(p, "ab", A, B), connector(p, "ac", A, C),
         connector(p, "bd", B, D), connector(p, "cd", C, D),
         connector(p, "source-exposure", source, exposure, arrow=True),
         connector(p, "source-distribution", source, distribution, arrow=True)]
pages.append({"id": p, "title": "Patrimonio, exposición y distribución", "shapes": shapes, "lines": lines})

# Page 3: distinguish dimensions of context and classes of verification.
p = "continuity"
shapes = [header(p, "Continuar, juzgar y transferir con alcance explícito",
                 "Representación local · Estado técnico consultable en el registro enlazado")]
authority = block(p, "authority", 80, 320, 330, 220, "Autoridad",
                  "Quién decide, para qué ámbito\ny con qué libertad de cambio.", fill=LILAC, title_px=26, body_px=23)
foundation = block(p, "foundation", 480, 320, 330, 220, "Fundamento",
                   "Qué sostiene una afirmación:\nfuente, observación o hipótesis.", fill=BLUE, title_px=26, body_px=23)
maturity = block(p, "maturity", 880, 320, 330, 220, "Madurez",
                 "Qué desarrollo tiene:\nexploración, concepción o realización.", fill=GREEN, title_px=26, body_px=23)
context = block(p, "context", 80, 760, 1130, 250, "Contexto creativo vivo",
                "Visión, relaciones, decisiones, alternativas y materiales.\nLectura y actualización explícitas para continuar.\nLa alternativa no sustituye la dirección vigente.",
                fill="#263D52", border="#263D52", color="#FFFFFF", title_px=30, body_px=24,
                url=BLOB + "collection/shared/context.md")
sufficiency = block(p, "sufficiency", 80, 1200, 520, 300, "Suficiencia situada",
                    "Un encargo parcial puede concluir\nsin activar todas las responsabilidades.\nUna visión global sostiene\nlas relaciones de su promesa.",
                    fill=BLUE, title_px=26, body_px=23,
                    url=BLOB + "collection/shared/orientation.md")
boundary = block(p, "boundary", 690, 1200, 520, 300, "Frontera de transferencia",
                 "Creative concibe y estudia material.\nRealization recibe la visión y sus límites.\n42 unidades se conservan aparte.",
                 fill=GREEN, title_px=26, body_px=23,
                 url=BLOB + "research/piece-08/consolidated/realization/00-index.md")
shapes.extend([authority, foundation, maturity, context, sufficiency, boundary,
    block(p, "scope", 80, 1700, 1130, 180, "Límites estratégicos conservados",
          "Creative Behavior y la antigua skill monolítica permanecen suspendidos.\nSin memoria automática, invocación mutua ni octava autoridad.",
          fill=AMBER, title_px=29, body_px=24,
          url=BLOB + "collection/manifest.json")])
evidence = [
    ("documentary", 1400, 320, "Documental", "Fuentes y adaptaciones localizadas.\nCobertura y límites registrados.\nEl recuento no acredita calidad.", GREEN, TREE + "collection/evidence"),
    ("structural", 1980, 320, "Estructural", "Estructura y correspondencia comprobadas.\nMetadatos, rutas y anclas.\nVer evidencia enlazada.", GREEN, TREE + "collection/evidence"),
    ("technical", 1400, 740, "Técnica · bloqueada", "Inicio falla; proxy: Operation not permitted.\nSin cambios de permisos.", AMBER, BLOB + "collection/evidence/native-discovery.json"),
    ("conceptual", 1980, 740, "Ejercicio conceptual", "Concepciones hipotéticas.\nNo son observaciones de personas.\nConsultar condiciones y alcance.", BLUE, BLOB + "collection/docs/02-integration-decisions.md"),
    ("execution", 1400, 1160, "Ejecución efectiva", "Ejercicios de lectura y concepción conservados.\nAcceso explícito; no Codex nativo.", BLUE, BLOB + "collection/evidence/exercises/README.md"),
    ("qualitative", 1980, 1160, "Observación cualitativa", "Revisión interna documentada.\nAlcance y límites en el informe.", BLUE, BLOB + "collection/docs/05-verification-report.md"),
]
for sid, x, y, title, body, fill, url in evidence:
    shapes.append(block(p, sid, x, y, 480, 250, title, body, fill=fill,
                        title_px=26, body_px=22, url=url))
shapes.append(block(p, "experimental", 1400, 1600, 1060, 280, "Evidencia experimental y aceptación",
                    "No se declara superioridad creativa demostrada.\nLa revisión propia no es validación independiente.\nAuditoría crítica y aceptación definitiva permanecen futuras.\nLa reserva H05 de P08 no se da por resuelta.",
                    fill=AMBER, title_px=31, body_px=24,
                    url=BLOB + "collection/manifest.json"))
lines = [connector(p, "authority-context", authority, context),
         connector(p, "foundation-context", foundation, context),
         connector(p, "maturity-context", maturity, context)]
pages.append({"id": p, "title": "Continuidad, frontera y clases de evidencia", "shapes": shapes, "lines": lines})

spec = {"version": 1, "pages": pages}
(OUT / "collection-map-standard-import.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"pages": len(pages), "shapes": [len(p["shapes"]) for p in pages],
                  "lines": [len(p["lines"]) for p in pages]}, ensure_ascii=False))

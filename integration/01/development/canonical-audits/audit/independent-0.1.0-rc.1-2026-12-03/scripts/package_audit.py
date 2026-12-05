#!/usr/bin/env python3
"""Package the final audit, own evidence and experiments, excluding runtime state."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "deliverables" / "VALIRIS_expediente_auditoria.zip"
PREFIX = "VALIRIS_auditoria_0.1.0-rc.1"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    payload: dict[str, bytes] = {}
    for folder in ("analysts", "evidence", "experiments", "scripts", "sources"):
        for path in sorted((BASE / folder).rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                payload[path.relative_to(BASE).as_posix()] = path.read_bytes()

    for path in sorted((BASE / "technical").glob("*.json")):
        payload[path.relative_to(BASE).as_posix()] = path.read_bytes()

    review = BASE / "technical" / "deliverable-review"
    for name in ("checks.json", "html-checks.json", "full-report-text.txt", "visual-review-final.json"):
        path = review / name
        if path.exists():
            payload[path.relative_to(BASE).as_posix()] = path.read_bytes()
    for path in sorted(review.glob("contact-*.png")):
        payload[path.relative_to(BASE).as_posix()] = path.read_bytes()

    for name in ("portable-f9-a", "portable-f9-b", "portable-final"):
        path = BASE / "technical" / name / "DISTRIBUTION.json"
        payload[f"technical/distribution-manifests/{name}.json"] = path.read_bytes()

    for name in ("VALIRIS_auditoria_integral.pdf", "VALIRIS_registro_auditoria.html", "VALIRIS_auditoria_integral.json"):
        payload[f"deliverables/{name}"] = (BASE / "deliverables" / name).read_bytes()

    payload["LEEME.txt"] = """VALIRIS — Creative Engine 0.1.0-rc.1
AUDITORÍA CRÍTICA INDEPENDIENTE · 3 de diciembre de 2026

DICTAMEN
FAVORABLE CON RESERVAS NO BLOQUEANTES.
Alcance: suficiencia intelectual, integridad documental y preparación/uso mediante
lectura explícita de archivos. La aceptación definitiva corresponde al propietario.
Funcionamiento nativo: no concluyente por bloqueo anterior a la inicialización.
Eficacia creativa comparativa: no demostrada.

LECTURA
1. deliverables/VALIRIS_auditoria_integral.pdf: informe completo de 93 páginas,
   dictámenes, hallazgos, registros, cobertura y originales de ensayos nuevos.
2. deliverables/VALIRIS_registro_auditoria.html: registro autónomo consultable;
   abrir localmente en un navegador. Incluye búsquedas, filtros y evidencia desplegable.
3. deliverables/VALIRIS_auditoria_integral.json: datos completos estructurados,
   evaluaciones originales y normalizadas, localizadores y comprobaciones.

CONTENIDO DEL EXPEDIENTE
- evidence/: síntesis, localizadores, cobertura, identidad y registro de lecturas.
- analysts/: evaluaciones independientes y suplementos por destino.
- experiments/: consignas, envoltorios, respuestas originales, recursos declarados,
  evaluación ciega, clave de identidades, contexto realmente transferido y estudio
  SVG de N03 con su representación PNG observada.
- technical/: resultados de comprobaciones y tres manifiestos de distribución.
- technical/deliverable-review/: controles de los entregables y hojas de contacto
  de todas las páginas del PDF final. El HTML se comprobó estructuralmente y mediante
  la ejecución de su JavaScript en un DOM mínimo; no se verificó en navegador.
- scripts/: código utilizado para leer, contrastar, ensamblar, verificar y empaquetar.
- sources/: mandato de auditoría proporcionado por el propietario.
- MANIFIESTO_SHA256.json: tamaño y SHA-256 de cada miembro, salvo el propio manifiesto.

IDENTIDAD Y REPRODUCCIÓN
Repositorio: https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE
Candidata: 051a01726708b41572b0d70864e7a079ac48a73c
La identidad completa y las demás revisiones figuran en evidence/audit-object.json.
Los enlaces a fuentes del informe fijan una revisión de Git; su consulta requiere
acceso al repositorio. El expediente conserva el trabajo propio de auditoría y no
duplica el repositorio completo. Los programas se entregan como evidencia del
método utilizado: antes de reejecutarlos, revisar sus rutas locales y dependencias.
Una reproducción nueva debe emplear copias aisladas y conservar las fuentes.
Los resultados creativos originales no se regeneran determinísticamente; los
parámetros internos no observables y la atribución de lecturas están declarados.

Se distinguen lectura, verificación de identidad, acceso contextual, incorporación
sustantiva, hipótesis y observación. Cinco ejecuciones creativas nuevas corresponden
a N01 con/sin VALIRIS, N02, N03 y N04; la evaluación ciega es una tarea adicional.
No se modificaron las fuentes auditadas, GitHub, Lucid ni la colección candidata.
""".encode("utf-8")

    manifest = {
        "schema": "valiris-independent-audit-package/v1",
        "candidate": "051a01726708b41572b0d70864e7a079ac48a73c",
        "date": "2026-12-03",
        "entries": [
            {"path": name, "bytes": len(data), "sha256": sha256(data)}
            for name, data in sorted(payload.items())
        ],
        "excluded": [
            "source clones and complete exported copies",
            "native state, logs and authentication/runtime data",
            "intermediate page images except final contact sheets",
            "checkpoint archive and temporary browser fixtures",
        ],
    }
    payload["MANIFIESTO_SHA256.json"] = json.dumps(manifest, ensure_ascii=False, indent=2).encode("utf-8")

    with ZipFile(OUT, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(payload.items()):
            info = ZipInfo(f"{PREFIX}/{name}", (2026, 12, 3, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)

    with ZipFile(OUT) as archive:
        assert archive.testzip() is None
        for entry in manifest["entries"]:
            data = archive.read(f"{PREFIX}/{entry['path']}")
            assert len(data) == entry["bytes"]
            assert sha256(data) == entry["sha256"]
        assert len(archive.namelist()) == len(payload)

    result = {
        "path": str(OUT), "bytes": OUT.stat().st_size,
        "sha256": sha256(OUT.read_bytes()), "members": len(payload),
        "manifest_entries": len(manifest["entries"]),
        "crc_and_all_entry_hashes_verified": True,
        "deliverables": [
            {"name": p.name, "bytes": p.stat().st_size, "sha256": sha256(p.read_bytes())}
            for p in sorted((BASE / "deliverables").iterdir()) if p.is_file()
        ],
    }
    (review / "package-checks.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

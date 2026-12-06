#!/usr/bin/env python3
"""Ensambla el reporte SOTA final a partir de los bloques del assembler."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/thony70807/investigacion_burbuja_ia")
SLUG = "burbuja-ia-2026-12-06"
CACHE = ROOT / ".sota-cache" / SLUG
BLOCKS = Path(sys.argv[1]) if len(sys.argv) > 1 else CACHE / "assembler-blocks.md"
OUT = ROOT / "sota" / f"sota-{SLUG}.md"
CONVERTER = Path("/home/thony70807/.opencode/skills/opencode-skill-manager/skills/sota/tools/convert-citations.py")

DIMS = [
    ("D1", "Arquitectura financiera de la apuesta", "dimension-D1-financiacion.md"),
    ("D2", "Concentración y puntos únicos de fallo", "dimension-D2-concentracion.md"),
    ("D3", "Transmisión al ahorro y a los no bancos", "dimension-D3-ahorro.md"),
    ("D4", "Amplificadores geoeconómicos y de gobernanza", "dimension-D4-geoeconomia.md"),
    ("D5", "Escenarios de reversión y contraevidencia", "dimension-D5-reversion.md"),
]

raw = BLOCKS.read_text(encoding="utf-8")

def block(name):
    m = re.search(rf"<{name}>(.*?)</{name}>", raw, re.S)
    if not m:
        raise SystemExit(f"Falta bloque <{name}>")
    return m.group(1).strip()

intro, matrix, references, citation_map = (block(n) for n in ("intro", "matrix", "references", "citation_map"))
(CACHE / "citation-map.tsv").write_text(citation_map + "\n", encoding="utf-8")

r = subprocess.run(
    ["python3", str(CONVERTER), "--cache-dir", str(CACHE), "--citation-map", str(CACHE / "citation-map.tsv")],
    capture_output=True, text=True,
)
print("convert-citations:", r.returncode)
if r.stdout.strip():
    print(r.stdout.strip()[:2000])
if r.stderr.strip():
    print("STDERR:", r.stderr.strip()[:2000])

def strip_fm(text):
    if text.startswith("---\n"):
        parts = text.split("\n---\n", 1)
        return parts[1].strip() if len(parts) == 2 else text
    return text.strip()

sections = []
for i, (did, name, fname) in enumerate(DIMS, 1):
    body = strip_fm((CACHE / fname).read_text(encoding="utf-8"))
    sections.append(f"## {i}. {did} — {name}\n\n{body}")

words = sum(len(" ".join(s.split()).split(" ")) for s in sections)
fm = f"""---
type: sota-report
slug: {SLUG}
generated_at: 2026-12-06T05:30:00-04:00
topic: "Burbuja de la IA: sistema financiero, ahorro y concentración geoeconómica"
language: es
corpus_dir: /home/thony70807/investigacion_burbuja_ia/sources
corpus_pages_n: 8
dimensions:
  - D1: Arquitectura financiera de la apuesta
  - D2: Concentración y puntos únicos de fallo
  - D3: Transmisión al ahorro y a los no bancos
  - D4: Amplificadores geoeconómicos y de gobernanza
  - D5: Escenarios de reversión y contraevidencia
phases_executed: [0, 1, 2]
phase1_failures: []
phase2_failures: false
output_destination: {OUT}
---

# Estado del arte — Burbuja de la IA: sistema financiero, ahorro y concentración geoeconómica

## Introducción

{intro}

{chr(10).join(sections)}

## Matriz comparativa

{matrix}

## Notas y Referencias

{references}
"""
OUT.write_text(fm, encoding="utf-8")
print(f"Wrote {OUT} ({words} palabras en secciones).")

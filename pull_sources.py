#!/usr/bin/env python3
"""Archiva fuentes primarias con markitdown + frontmatter de procedencia."""
import subprocess
from datetime import datetime, timezone
from pathlib import Path

OUT = Path("/home/thony70807/investigacion_burbuja_ia/sources")
OUT.mkdir(parents=True, exist_ok=True)
FETCHED = datetime.now(timezone.utc).isoformat(timespec="seconds")

SOURCES = [
    ("2024-10-15-imf-ai-markets-blog", "Artificial Intelligence Can Make Markets More Efficient-and More Volatile",
     "https://www.imf.org/en/blogs/articles/2024/10/15/artificial-intelligence-can-make-markets-more-efficient-and-more-volatile",
     "blog", "2024-10-15", "IMF"),
    ("2024-10-22-imf-gfsr-octubre-2024", "Global Financial Stability Report, October 2024 - Uncertainty, Artificial Intelligence, and Financial Stability",
     "https://www.imf.org/en/publications/gfsr/issues/2024/10/22/global-financial-stability-report-october-2024/index.md",
     "report", "2024-10-22", "IMF"),
    ("2025-10-14-imf-gfsr-octubre-2025", "Global Financial Stability Report, October 2025 - Shifting Ground beneath the Calm",
     "https://www.imf.org/en/publications/gfsr/issues/2025/10/14/global-financial-stability-report-october-2025/index.md",
     "report", "2025-10-14", "IMF"),
    ("2026-06-28-bis-aer-2026", "BIS Annual Economic Report 2026",
     "https://www.bis.org/publications/aer-2026", "report", "2026-06-28", "BIS"),
    ("2026-11-18-ecb-fsr-noviembre-2026", "Financial Stability Review, November 2026",
     "https://www.ecb.europa.eu/press/financial-stability-publications/fsr/html/ecb.fsr202611~e03b919d36.en.html",
     "report", "2026-11-18", "ECB"),
    ("2026-10-15-fsb-ai-sound-practices", "Sound Practices for Responsible Adoption of AI: Final report",
     "https://www.fsb.org/uploads/P151026-1.pdf", "report", "2026-10-15", "FSB"),
    ("2025-10-10-fsb-ai-monitoring", "Monitoring Adoption of Artificial Intelligence and Related Vulnerabilities in the Financial Sector",
     "https://www.fsb.org/2025/10/monitoring-adoption-of-artificial-intelligence-and-related-vulnerabilities-in-the-financial-sector/",
     "report", "2025-10-10", "FSB"),
    ("2025-04-10-iea-energy-and-ai", "Energy and AI",
     "https://www.iea.org/files/de9dea13-b07d-42c5-a398-d1b3ae17d866/EnergyandAI.pdf",
     "report", "2025-04-10", "IEA"),
]

for slug, title, url, stype, published, author in SOURCES:
    dest = OUT / f"{slug}.md"
    if dest.exists():
        print(f"SKIP (existe): {dest.name}")
        continue
    print(f"PULL: {slug} ...", flush=True)
    try:
        r = subprocess.run(["markitdown", url], capture_output=True, timeout=300)
    except subprocess.TimeoutExpired:
        print(f"  TIMEOUT: {slug}")
        continue
    if r.returncode != 0:
        print(f"  ERROR {r.returncode}: {r.stderr.decode('utf-8', 'ignore')[:300]}")
        continue
    body = r.stdout.decode("utf-8", "ignore").strip()
    if len(body) < 500:
        print(f"  BODY SOSPECHOSAMENTE CORTO ({len(body)} bytes): {slug}")
        continue
    fm = (
        "---\n"
        "type: source\n"
        f"source_type: {stype}\n"
        f"url: {url}\n"
        f"title: \"{title}\"\n"
        f"author: {author}\n"
        f"published_date: {published}\n"
        f"fetched_at: {FETCHED}\n"
        "fetcher: markitdown\n"
        "---\n\n"
    )
    dest.write_text(fm + body + "\n", encoding="utf-8")
    print(f"  OK: {dest.name} ({dest.stat().st_size} bytes, cuerpo {len(body)})")

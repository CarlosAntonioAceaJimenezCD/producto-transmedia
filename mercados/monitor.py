#!/usr/bin/env python3
"""Monitor de mercado para el caso 'burbuja de IA'. Datos públicos de FRED.

Uso: python3 monitor.py [YYYY-MM-DD]
No es asesoramiento financiero: es material descriptivo para un trabajo académico.
"""
import csv
import datetime as dt
import io
import statistics
import subprocess
import sys
from pathlib import Path

OUT = Path("/home/thony70807/investigacion_burbuja_ia/mercados")
OUT.mkdir(parents=True, exist_ok=True)
ASOF = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()

SERIES = {
    "SP500": "S&P 500",
    "NASDAQCOM": "Nasdaq Composite (proxy tecnológico)",
    "VIXCLS": "VIX",
    "DGS10": "Bono US 10 años (%)",
    "BAMLC0A0CM": "Spread IG corporativo (%)",
    "BAMLH0A0HYM2": "Spread HY corporativo (%)",
}

def fetch(sid):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}"
    r = subprocess.run(["curl", "-sL", url], capture_output=True, text=True, timeout=60)
    rows = []
    for row in csv.DictReader(io.StringIO(r.stdout)):
        date = row.get("observation_date", "")
        val = row.get(sid, "")
        if not date or val in ("", ".", None):
            continue
        try:
            rows.append((dt.date.fromisoformat(date), float(val)))
        except ValueError:
            continue
    return rows

data = {sid: fetch(sid) for sid in SERIES}

def series(sid):
    return [(d, v) for d, v in data[sid] if d <= dt.date.fromisoformat(ASOF)]

def ret(sid, days):
    s = series(sid)
    if len(s) <= days:
        return None
    return (s[-1][1] / s[-1 - days][1] - 1) * 100

def ytd(sid):
    s = series(sid)
    year = dt.date.fromisoformat(ASOF).year
    prev = [x for x in s if x[0].year < year]
    if not prev or not s:
        return None
    return (s[-1][1] / prev[-1][1] - 1) * 100

def drawdown(sid, days=63):
    s = series(sid)[-days:]
    peak = s[0][1]
    worst = 0.0
    for _, v in s:
        peak = max(peak, v)
        worst = min(worst, v / peak - 1)
    return worst * 100

def corr(a, b, days=63):
    sa, sb = series(a)[-days:], series(b)[-days:]
    dates = {d for d, _ in sa} & {d for d, _ in sb}
    xa, xb = [], []
    da, db = dict(sa), dict(sb)
    for i, d in enumerate(sorted(dates)):
        if i >= 1:
            xa.append(da[d] / prev_a - 1)
            xb.append(db[d] / prev_b - 1)
        prev_a, prev_b = da[d], db[d]
    if len(xa) < 10:
        return None
    ma, mb = statistics.mean(xa), statistics.mean(xb)
    num = sum((x - ma) * (y - mb) for x, y in zip(xa, xb))
    den = (sum((x - ma) ** 2 for x in xa) * sum((y - mb) ** 2 for y in xb)) ** 0.5
    return num / den if den else None

def latest(sid):
    s = series(sid)
    return s[-1] if s else (None, None)

def biggest_move(sid, days=30):
    s = series(sid)[-days - 1:]
    moves = [(abs(s[i][1] / s[i - 1][1] - 1) * 100, s[i][0], (s[i][1] / s[i - 1][1] - 1) * 100)
             for i in range(1, len(s))]
    return max(moves) if moves else None

lines = [f"# Monitor de mercado — burbuja de IA (datos hasta {ASOF})",
         "",
         "> Datos: FRED (St. Louis Fed), series públicas. Valores de cierre. "
         "Uso académico/descriptivo; **no es asesoramiento financiero**.",
         "",
         "## Últimos valores",
         "",
         "| Serie | Último dato | Valor | 1 día | 5 días | 21 días | YTD | Máx. caída 63d |",
         "|---|---|---:|---:|---:|---:|---:|---:|"]

def fmt(x, pct=True):
    if x is None:
        return "—"
    return f"{x:+.2f}%" if pct else f"{x:.2f}"

for sid, name in SERIES.items():
    d, v = latest(sid)
    is_pct = sid in ("DGS10", "BAMLC0A0CM", "BAMLH0A0HYM2", "VIXCLS")
    lines.append(f"| {name} ({sid}) | {d} | {v:.2f} | " +
                 "|".join(fmt(ret(sid, n), not is_pct) for n in (1, 5, 21)) +
                 f" | {fmt(ytd(sid), not is_pct)} | {fmt(drawdown(sid))} |")

sp, nq = series("SP500"), series("NASDAQCOM")
ratio = [(d, n / s) for (d, s), (_, n) in zip(sp, nq) if d == d]
common = {d for d, _ in sp} & {d for d, _ in nq}
ratio = [(d, dict(nq)[d] / dict(sp)[d]) for d in sorted(common)]
r_now = ratio[-1][1]
r_21 = ratio[-22][1] if len(ratio) > 22 else None
r_ytd = None
year = dt.date.fromisoformat(ASOF).year
prev_ratio = [x for x in ratio if x[0].year < year]
if prev_ratio:
    r_ytd = (r_now / prev_ratio[-1][1] - 1) * 100

vix_now, vix_mean = latest("VIXCLS")[1], statistics.mean(v for _, v in series("VIXCLS")[-63:])
ig_now, ig_mean = latest("BAMLC0A0CM")[1], statistics.mean(v for _, v in series("BAMLC0A0CM")[-63:])
hy_now, hy_mean = latest("BAMLH0A0HYM2")[1], statistics.mean(v for _, v in series("BAMLH0A0HYM2")[-63:])
bm_sp, bm_nq = biggest_move("SP500"), biggest_move("NASDAQCOM")

lines += [
    "",
    "## Señales",
    "",
    f"- **Ratio Nasdaq/S&P 500**: {r_now:.3f} "
    f"(variación 21 días: {fmt((r_now / r_21 - 1) * 100) if r_21 else '—'}; "
    f"YTD: {fmt(r_ytd)}). Mide el rendimiento relativo del complejo tecnológico.",
    f"- **VIX**: {vix_now:.2f} frente a media de 63 días {vix_mean:.2f}.",
    f"- **Spread IG**: {ig_now:.2f} % frente a media {ig_mean:.2f} %; "
    f"**spread HY**: {hy_now:.2f} % frente a media {hy_mean:.2f} %.",
    f"- **Mayor movimiento diario en 30 días** — S&P 500: {fmt(bm_sp[2])} el {bm_sp[1]}; "
    f"Nasdaq: {fmt(bm_nq[2])} el {bm_nq[1]}.",
    f"- **Correlación diaria Nasdaq–S&P 500 (63 días)**: {corr('NASDAQCOM', 'SP500'):.2f}.",
    "",
    "## Lectura acotada",
    "",
    "Estas series permiten contrastar el relato con precios. Una caída del ratio Nasdaq/S&P "
    "indica que el mercado descuenta peor el complejo tecnológico que el conjunto. La subida "
    "del VIX y de los spreads indicaría estrés y menor apetito por riesgo de crédito. "
    "Un descenso del 10 años abarata el descuento de flujos futuros, pero si sube por "
    "inflación o deuda soberana encarece la financiación de la inversión en IA.",
    "",
    "Los datos no identifican causas por sí solos: cualquier atribución a noticias de IA "
    "debe verificarse con fuentes periodísticas citadas por separado.",
]

md = "\n".join(lines) + "\n"
(OUT / f"market-monitor-{ASOF}.md").write_text(md, encoding="utf-8")
(OUT / f"market-data-{ASOF}.csv").write_text(
    "serie,fecha,valor\n" + "\n".join(
        f"{sid},{d},{v}" for sid in SERIES for d, v in series(sid)
    ) + "\n", encoding="utf-8")
print(md)
print(f"\nWrote {OUT / f'market-monitor-{ASOF}.md'}")

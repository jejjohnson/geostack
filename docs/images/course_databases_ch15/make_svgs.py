# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the indexes figure of databases chapter 15, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch15/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows indexes-light.svg or indexes-dark.svg to match the theme. The values are the
chapter's build output: best-of-three EXPLAIN ANALYZE times on PostgreSQL 16.
"""

from __future__ import annotations

import html
import math
from pathlib import Path


PALETTES = {
    "light": dict(
        text="#1d2b33",
        muted="#5b6b74",
        line="#d5dde1",
        surface="#ffffff",
        describe="#2f4b5d",
        describe_band="#e2e9ee",
        data="#9c6318",
        data_band="#f3e8d6",
        fit="#74569f",
        fit_band="#ece6f4",
        physics="#23796d",
        physics_band="#ddeeea",
        flag="#b4442f",
        flag_band="#f6e2dd",
    ),
    "dark": dict(
        text="#e3eaee",
        muted="#94a4ac",
        line="#2a363d",
        surface="#172026",
        describe="#7ea2b9",
        describe_band="#19252d",
        data="#d79f50",
        data_band="#2f2618",
        fit="#ae92d9",
        fit_band="#231d2e",
        physics="#55b9aa",
        physics_band="#142d29",
        flag="#e07a62",
        flag_band="#33201b",
    ),
}
STYLE = """
text {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; fill: {text}; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.q {{ font-size: 12px; font-weight: 650; }}
.grid {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.tick {{ font-size: 10px; fill: {muted}; }}
.lab {{ font-size: 11px; fill: {muted}; }}
.val {{ font-size: 11px; font-weight: 650; fill: {text}; }}
.none {{ fill: {flag}; }}
.good {{ fill: {physics}; }}
.weak {{ fill: {data}; }}
.rule {{ stroke: {line}; stroke-width: 1; }}
"""

STEM = "indexes"
# question, [(label, ms, kind)]; kind: none | good | weak
GROUPS = [
    (
        "One station since June",
        [
            ("no index", 194.0, "none"),
            ("B-tree (station_id, date) · 313 MB", 0.63, "good"),
            ("B-tree (date, station_id)", 14.0, "weak"),
            ("covering, INCLUDE (tmax)", 0.14, "good"),
        ],
    ),
    (
        "One week, all stations",
        [
            ("no index", 193.0, "none"),
            ("BRIN (date) · 33 kB", 2.6, "good"),
            ("B-tree (date) · 77 MB", 0.70, "good"),
            ("BRIN on a shuffled copy", 194.0, "weak"),
        ],
    ),
    (
        "Suspect rows of 2024",
        [
            ("no partial index", 18.0, "none"),
            ("partial, WHERE flag = 'suspect' · 221 kB", 0.07, "good"),
        ],
    ),
    (
        "Hotspots in a box",
        [
            ("no index", 53.0, "none"),
            ("GiST (p) · 133 MB", 2.2, "good"),
        ],
    ),
    (
        "Three nearest hotspots",
        [
            ("no index", 173.0, "none"),
            ("GiST (p)", 0.04, "good"),
        ],
    ),
]
W = 860
LX, X0, X1 = 24, 330, 800
LO, HI = -2, 3  # 0.01 ms to 1,000 ms
BAR, GAP = 15, 5


def bx(ms):
    return X0 + (math.log10(ms) - LO) / (HI - LO) * (X1 - X0)


def fmt(ms):
    return f"{ms:,.0f} ms" if ms >= 10 else f"{ms:g} ms"


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">9,935,200 READINGS · 2,000,000 HOTSPOTS · POSTGRESQL 16 · LOG SCALE</text>'
)
add(
    '<text class="title" x="16" y="42">The right index buys two to three orders of magnitude</text>'
)
add(
    '<text class="sub" x="16" y="60">Best of three EXPLAIN ANALYZE runs; red is no index, green the index that fits, amber one that does not.</text>'
)
y = 92
top = y
rows = []
for q, bars in GROUPS:
    add(f'<text class="q" x="{LX}" y="{y + 11}">{html.escape(q)}</text>')
    y += 20
    for label, ms, kind in bars:
        rows.append((y, label, ms, kind))
        y += BAR + GAP
    y += 10
bottom = y
for e in range(LO, HI + 1):
    x = bx(10**e)
    add(f'<line class="grid" x1="{x:.1f}" x2="{x:.1f}" y1="{top}" y2="{bottom - 6}"/>')
    label = f"{10**e:g} ms" if e < 3 else "1,000 ms"
    add(
        f'<text class="tick" x="{x:.1f}" y="{bottom + 8}" text-anchor="middle">{label}</text>'
    )
for y0, label, ms, kind in rows:
    add(
        f'<text class="lab" x="{X0 - 10}" y="{y0 + 11}" text-anchor="end">{html.escape(label)}</text>'
    )
    add(
        f'<rect class="{kind}" x="{X0}" y="{y0}" width="{bx(ms) - X0:.1f}" height="{BAR}" rx="2"/>'
    )
    add(f'<text class="val" x="{bx(ms) + 6:.1f}" y="{y0 + 11}">{fmt(ms)}</text>')
H = bottom + 22
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Query times with and without indexes on a log scale for five questions on the archive.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

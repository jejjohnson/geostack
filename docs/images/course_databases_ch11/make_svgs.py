# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the plan figure of databases chapter 11, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch11/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows plan-light.svg or plan-dark.svg to match the theme. The values are the chapter's
build output: DuckDB's plan for the Andalucía question with its estimated rows, and the
largest intermediates and times of the two orders written in pandas.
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
.head {{ font-size: 11px; font-weight: 650; fill: {muted}; letter-spacing: 0.04em; }}
.node {{ fill: {surface}; stroke: {describe}; stroke-width: 1.4; }}
.scan {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.4; }}
.op {{ font-size: 12px; font-weight: 650; fill: {describe}; }}
.det {{ font-size: 10.5px; fill: {text}; }}
.filt {{ font-size: 10.5px; font-weight: 650; fill: {physics}; }}
.est {{ font-size: 10px; fill: {muted}; }}
.edge {{ stroke: {muted}; stroke-width: 1.3; fill: none; }}
.tick {{ font-size: 10px; fill: {muted}; }}
.grid {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.bad {{ fill: {flag}; }}
.good {{ fill: {physics}; }}
.lbad {{ font-size: 11.5px; font-weight: 650; fill: {flag}; }}
.lgood {{ font-size: 11.5px; font-weight: 650; fill: {physics}; }}
.legend {{ font-size: 11px; fill: {muted}; }}
.sep {{ stroke: {line}; stroke-width: 1; }}
"""

STEM = "plan"
W, H = 920, 440
NW, NH = 196, 62
# (key, x centre, y top, operator, detail, filter, estimated rows, is a scan)
NODES = [
    (
        "top",
        250,
        92,
        "HASH JOIN",
        "station_id = station_id",
        "date in [start, stop]",
        "~288,940",
        False,
    ),
    (
        "obs",
        116,
        214,
        "SCAN tmax",
        "station_id, date, tmax",
        "tmax > 44.0",
        "~1,987,040",
        True,
    ),
    ("mid", 380, 214, "HASH JOIN", "station_id = station_id", "", "~168", False),
    ("ev", 270, 336, "SCAN events", "station_id, start, stop", "", "~1,172", True),
    (
        "st",
        490,
        336,
        "SCAN stations",
        "station_id",
        "comunidad = 'Andalucía'",
        "~115",
        True,
    ),
]
EDGES = [("obs", "top"), ("mid", "top"), ("ev", "mid"), ("st", "mid")]


def esc(s):
    return html.escape(s, quote=True)


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">STATIONS ABOVE 44 °C IN ANDALUCÍA DURING A HEATWAVE · 9,935,200 OBSERVATIONS</text>'
)
add(
    '<text class="title" x="16" y="42">The planner filters first; pandas does what it is told</text>'
)
add(
    '<text class="sub" x="16" y="60">Read the plan from the leaves up: each box is an operator, with the rows the planner expects out of it.</text>'
)
add(
    '<text class="head" x="26" y="84">DUCKDB · ONE PLAN FOR BOTH ORDERS · 121 ROWS · ~38 MS</text>'
)
pos = {k: (x, y) for k, x, y, *_ in NODES}
for child, parent in EDGES:
    cx, cy = pos[child]
    px, py = pos[parent]
    mid_y = (cy + py + NH) / 2
    add(f'<path class="edge" d="M{cx},{cy} V{mid_y:.1f} H{px} V{py + NH}"/>')
for _key, x, y, op, det, filt, est, scan in NODES:
    add(
        f'<rect class="{"scan" if scan else "node"}" x="{x - NW / 2}" y="{y}" width="{NW}" height="{NH}" rx="6"/>'
    )
    add(f'<text class="op" x="{x - NW / 2 + 10}" y="{y + 17}">{esc(op)}</text>')
    add(
        f'<text class="est" x="{x + NW / 2 - 10}" y="{y + 17}" text-anchor="end">{est}</text>'
    )
    add(f'<text class="det" x="{x - NW / 2 + 10}" y="{y + 34}">{esc(det)}</text>')
    if filt and scan:
        add(
            f'<text class="filt" x="{x - NW / 2 + 10}" y="{y + 51}">filter: {esc(filt)}</text>'
        )
    elif filt:
        add(f'<text class="det" x="{x - NW / 2 + 10}" y="{y + 51}">{esc(filt)}</text>')
add(f'<line class="sep" x1="606" x2="606" y1="76" y2="{H - 20}"/>')

# pandas: the largest intermediate of each written order, on a log scale
add('<text class="head" x="626" y="84">PANDAS · THE ORDER WRITTEN IS THE PLAN</text>')
BX0, BX1 = 626, 896
LO, HI = 2, 8


def bx(n):
    return BX0 + (math.log10(n) - LO) / (HI - LO) * (BX1 - BX0)


for e in range(LO, HI + 1, 2):
    add(
        f'<line class="grid" x1="{bx(10**e):.1f}" x2="{bx(10**e):.1f}" y1="120" y2="330"/>'
    )
    add(
        f'<text class="tick" x="{bx(10**e):.1f}" y="346" text-anchor="middle">10<tspan dy="-4" font-size="8">{e}</tspan></text>'
    )
add(
    f'<text class="tick" x="{BX0}" y="362">largest intermediate, rows (log scale)</text>'
)
ROWS = [
    ("joined first, as written", 14_555_068, "4.3 s", "bad", "lbad", 150),
    ("filtered first, by hand", 10_044, "101 ms", "good", "lgood", 250),
]
for label, n, t, cls, lcls, y in ROWS:
    add(f'<text class="{lcls}" x="{BX0}" y="{y - 8}">{esc(label)} · {t}</text>')
    add(
        f'<rect class="{cls}" x="{BX0}" y="{y}" width="{bx(n) - BX0:.1f}" height="22" rx="3"/>'
    )
    add(
        f'<text class="legend" x="{BX0}" y="{y + 38}">{n:,} rows before the date filter</text>'
    )
add(
    f'<text class="legend" x="{BX0}" y="400">Both return the same 121 rows; the planner</text>'
)
add(
    f'<text class="legend" x="{BX0}" y="415">would have rewritten the first into the second.</text>'
)
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="DuckDB plan for the Andalucía question with filters pushed into the scans and estimated rows per operator, beside the largest intermediates of the two pandas orders: 14.6 million rows joined first in 4.3 seconds, 10 thousand filtered first in 101 milliseconds.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

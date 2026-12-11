# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the search figure of databases chapter 23, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch23/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows search-light.svg or search-dark.svg to match the theme. The record is item S177 of
the build's illustrative catalogue; the timings are the build's three searches.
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
.head {{ font-size: 11px; font-weight: 650; fill: {describe}; letter-spacing: 0.04em; }}
.card {{ fill: {surface}; stroke: {describe}; stroke-width: 1.4; }}
.mono {{ font-size: 10.5px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; fill: {text}; }}
.key {{ font-size: 10.5px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; fill: {fit}; }}
.q {{ font-size: 12px; font-weight: 650; }}
.lab {{ font-size: 11px; fill: {muted}; }}
.val {{ font-size: 11px; font-weight: 650; fill: {text}; }}
.slow {{ fill: {flag}; }}
.mid {{ fill: {data}; }}
.fast {{ fill: {physics}; }}
.grid {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.tick {{ font-size: 10px; fill: {muted}; }}
.rule {{ stroke: {line}; stroke-width: 1; }}
"""

STEM = "search"
W, H = 900, 560
CARDS = [
    (
        "STAC ITEM · JSON",
        [
            ("{", ""),
            ('  "id": ', '"S177",'),
            ('  "collection": ', '"es-tmax-stations",'),
            ('  "geometry": ', '{"type": "Point",'),
            ("     ", '"coordinates": [-5.855, 37.520]},'),
            ('  "properties": ', "{"),
            ('    "start_datetime": ', '"1991-01-01T00:00:00Z",'),
            ('    "end_datetime": ', '"2024-12-31T00:00:00Z",'),
            ('    "elevation_m": ', "565.9},"),
            ('  "assets": ', '{"data": {"href":'),
            ("     ", '"s3://…/station=177.parquet"}}'),
            ("}", ""),
        ],
    ),
    (
        "STAC-GEOPARQUET · ONE ROW",
        [
            ("id ", "S177"),
            ("collection ", "es-tmax-stations"),
            ("bbox.xmin ", "-5.855"),
            ("bbox.ymin ", "37.520"),
            ("bbox.xmax ", "-5.855"),
            ("bbox.ymax ", "37.520"),
            ("start_datetime ", "1991-01-01 00:00 UTC"),
            ("end_datetime ", "2024-12-31 00:00 UTC"),
            ("elevation_m ", "565.9"),
            ("geometry ", "POINT (WKB)"),
            ("assets ", "struct<data: href, …>"),
        ],
    ),
    (
        "POSTGRESQL · ONE ROW",
        [
            ("id ", "'S177'"),
            ("collection ", "'es-tmax-stations'"),
            ("footprint ", "box (-5.855,37.520),"),
            ("", "    (-5.855,37.520)"),
            ("valid ", "tstzrange [1991-01-01,"),
            ("", "    2024-12-31] UTC"),
            ("properties ", "jsonb"),
            ("assets ", "jsonb"),
            ("", ""),
            ("INDEX ", "gist (footprint, valid)"),
        ],
    ),
]
XS = [16, 326, 614]
WS = [300, 276, 270]

out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">STATIONS AND GRIDS AS STAC · 1,616 ITEMS · SEARCH: SEVILLA, JULY 2022</text>'
)
add(
    '<text class="title" x="16" y="42">One record, three encodings, one search against each</text>'
)
add(
    '<text class="sub" x="16" y="60">The JSON item is for exchange; the Parquet and database rows lay the same fields out for searching.</text>'
)
for (head, lines), x, w in zip(CARDS, XS, WS, strict=True):
    add(f'<text class="head" x="{x}" y="88">{head}</text>')
    add(f'<rect class="card" x="{x}" y="96" width="{w}" height="232" rx="6"/>')
    for i, (k, v) in enumerate(lines):
        y = 118 + i * 17.5
        add(
            f'<text x="{x + 10}" y="{y}" xml:space="preserve"><tspan class="key">{html.escape(k)}</tspan><tspan class="mono">{html.escape(v)}</tspan></text>'
        )

# the three searches, log scale
add('<line class="rule" x1="16" x2="884" y1="352" y2="352"/>')
add(
    '<text class="q" x="16" y="378">The same search, three ways: found 5 items each (3 stations, 2 July grids)</text>'
)
LX, BX0, BX1 = 16, 300, 820
LO, HI = -1, 3  # 0.1 ms to 1,000 ms


def bx(ms):
    return BX0 + (math.log10(ms) - LO) / (HI - LO) * (BX1 - BX0)


ROWS = [
    ("walk the static catalogue", "opened 1,616 JSON files", 400.0, "slow"),
    (
        "one stac-geoparquet file (120 kB)",
        "DuckDB on bbox and time columns",
        4.0,
        "mid",
    ),
    (
        "PostgreSQL, GiST on footprint and time",
        "with times written in UTC",
        0.129,
        "fast",
    ),
]
for e in range(LO, HI + 1):
    add(
        f'<line class="grid" x1="{bx(10**e):.1f}" x2="{bx(10**e):.1f}" y1="392" y2="520"/>'
    )
    lab = f"{10**e:g} ms" if e < 3 else "1,000 ms"
    add(
        f'<text class="tick" x="{bx(10**e):.1f}" y="536" text-anchor="middle">{lab}</text>'
    )
for i, (name, note, ms, cls) in enumerate(ROWS):
    y = 400 + i * 40
    add(f'<text class="val" x="{LX}" y="{y + 12}">{html.escape(name)}</text>')
    add(f'<text class="lab" x="{LX}" y="{y + 27}">{html.escape(note)}</text>')
    add(
        f'<rect class="{cls}" x="{BX0}" y="{y + 2}" width="{bx(ms) - BX0:.1f}" height="18" rx="2"/>'
    )
    t = "0.4 s" if ms >= 100 else ("0.1 ms" if ms < 1 else f"{ms:g} ms")
    add(f'<text class="val" x="{bx(ms) + 6:.1f}" y="{y + 15}">{t}</text>')
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Station S177 as a STAC JSON item, a stac-geoparquet row and a PostgreSQL row, and the same search run three ways with its timings.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

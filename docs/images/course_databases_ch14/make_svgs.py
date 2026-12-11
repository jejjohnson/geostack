# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the layout figure of databases chapter 14, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch14/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows layout-light.svg or layout-dark.svg to match the theme. The sizes and timings are
the chapter's build output on 20,454,400 illustrative readings.
"""

from __future__ import annotations

import html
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
.page {{ fill: {surface}; stroke: {line}; stroke-width: 1.4; }}
.pread {{ fill: {surface}; stroke: {flag}; stroke-width: 2; }}
.cread {{ fill: {physics_band}; stroke: {physics}; stroke-width: 2; }}
.cskip {{ fill: {surface}; stroke: {line}; stroke-width: 1.4; stroke-dasharray: 4 3; }}
.cell {{ font-size: 10.5px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; fill: {muted}; }}
.hot {{ font-size: 10.5px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-weight: 700; fill: {physics}; }}
.plabel {{ font-size: 10px; fill: {muted}; }}
.note {{ font-size: 11px; fill: {muted}; }}
.nbad {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
.ngood {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
.th {{ font-size: 10.5px; font-weight: 650; fill: {muted}; }}
.td {{ font-size: 12px; }}
.tdb {{ font-size: 12px; font-weight: 650; }}
.rule {{ stroke: {line}; stroke-width: 1; }}
"""

STEM = "layout"
ROWS = [
    ("S416", "2022-07-13", "2020", "31.4"),
    ("S416", "2022-07-14", "2020", "30.9"),
    ("S417", "2022-07-13", "2020", "28.6"),
    ("S417", "2022-07-14", "2020", "27.8"),
    ("S417", "2022-07-15", "2020", "29.1"),
    ("S417", "2022-07-16", "2020", "30.2"),
]
COLS = ["station_id", "date", "decade", "tmax"]
HOT = {2, 3}
# engine, layout, file MB, decade means ms, one reading by key
ENGINES = [
    ("SQLite", "rows", "726", "4,385 ms", "3.4 µs"),
    ("DuckDB", "columns", "53", "58 ms", "0.74 ms"),
    ("Parquet (via DuckDB)", "columns", "106", "70 ms", "3 ms"),
]
W, H = 900, 520


def esc(s):
    return html.escape(s, quote=True)


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">20,454,400 READINGS · SELECT decade, avg(tmax) … GROUP BY decade</text>'
)
add(
    '<text class="title" x="16" y="42">A row store reads whole rows; a column store reads the columns asked for</text>'
)
add(
    '<text class="sub" x="16" y="60">The query needs two of four columns. Pages the query must read are outlined in colour.</text>'
)

# row store: two pages, three rows each
add('<text class="head" x="24" y="92">ROW STORE · SQLITE</text>')
for p in range(2):
    y0 = 104 + p * 104
    add(f'<rect class="pread" x="24" y="{y0}" width="380" height="92" rx="6"/>')
    add(
        f'<text class="plabel" x="392" y="{y0 + 14}" text-anchor="end">page {p + 1}</text>'
    )
    for r in range(3):
        row = ROWS[p * 3 + r]
        y = y0 + 34 + r * 22
        xs = [40, 108, 208, 268]
        for c, v in enumerate(row):
            add(
                f'<text class="{"hot" if c in HOT else "cell"}" x="{xs[c]}" y="{y}">{esc(v)}</text>'
            )
add('<text class="nbad" x="24" y="330">every page read for two columns</text>')
add('<text class="note" x="24" y="346">rows parsed one at a time</text>')

# column store: one page per column
add('<text class="head" x="460" y="92">COLUMN STORE · DUCKDB, PARQUET</text>')
for c, name in enumerate(COLS):
    x0 = 460 + c * 106
    cls = "cread" if c in HOT else "cskip"
    add(f'<rect class="{cls}" x="{x0}" y="104" width="96" height="196" rx="6"/>')
    add(
        f'<text class="plabel" x="{x0 + 48}" y="120" text-anchor="middle">{esc(name)}</text>'
    )
    for r, row in enumerate(ROWS):
        add(
            f'<text class="{"hot" if c in HOT else "cell"}" x="{x0 + 48}" y="{146 + r * 24}" text-anchor="middle">{esc(row[c])}</text>'
        )
add('<text class="ngood" x="460" y="330">two column pages read, two skipped</text>')
add(
    '<text class="note" x="460" y="346">values of one type, in vectors, compressed</text>'
)

# measured table
add('<line class="rule" x1="24" x2="876" y1="374" y2="374"/>')
cols_x = [24, 230, 360, 500, 680]
heads = ["engine", "layout", "file", "decade means", "one reading by key"]
for x, h in zip(cols_x, heads, strict=True):
    add(f'<text class="th" x="{x}" y="396">{h.upper()}</text>')
for i, (eng, lay, mb, scan, look) in enumerate(ENGINES):
    y = 424 + i * 26
    add(f'<text class="tdb" x="{cols_x[0]}" y="{y}">{esc(eng)}</text>')
    add(f'<text class="td" x="{cols_x[1]}" y="{y}">{lay}</text>')
    add(f'<text class="td" x="{cols_x[2]}" y="{y}">{mb} MB</text>')
    add(
        f'<text class="{"nbad" if i == 0 else "ngood"}" x="{cols_x[3]}" y="{y}">{scan}</text>'
    )
    add(
        f'<text class="{"ngood" if i == 0 else "td"}" x="{cols_x[4]}" y="{y}">{look}</text>'
    )
add(
    '<text class="note" x="24" y="508">The CSV the rows came from was 530 MB. Timings: best of three, warm cache, one machine.</text>'
)
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Row store pages holding whole readings against column store pages holding one column each, with the build sizes and timings for SQLite, DuckDB and Parquet.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

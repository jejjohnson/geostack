# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the ladder figure of databases chapter 0, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch0/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows ladder-light.svg or ladder-dark.svg to match the theme. The numbers beside the lower
rungs are the chapter's build output.
"""

from __future__ import annotations

from html import escape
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
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.rung {{ fill: {surface}; stroke: {line}; stroke-width: 1.2; }}
.bar-data {{ fill: {data}; }} .bar-describe {{ fill: {describe}; }} .bar-fit {{ fill: {fit}; }} .bar-physics {{ fill: {physics}; }} .bar-muted {{ fill: {muted}; }}
.rname {{ font-size: 13px; font-weight: 650; }}
.rtools {{ font-size: 11px; fill: {muted}; }}
.radds {{ font-size: 11px; }}
.climb {{ font-size: 10.5px; font-style: italic; fill: {describe}; }}
.rail {{ stroke: {line}; stroke-width: 3; }}
.note {{ fill: {physics_band}; stroke: {physics}; stroke-width: 1.1; }}
.ntext {{ font-size: 10.5px; fill: {physics}; font-weight: 600; }}
.nmuted {{ font-size: 10.5px; fill: {muted}; }}
"""

STEM = "ladder"
RUNGS = [  # bottom to top
    ("muted", "Files", "CSV, GeoJSON, GeoParquet", "how data arrives and leaves", None),
    (
        "data",
        "Dataframes",
        "pandas, GeoPandas",
        "a table in one program's memory",
        "a question across many files",
    ),
    (
        "describe",
        "Embedded SQL",
        "DuckDB, SQLite",
        "declarative queries, types, transactions; one writer",
        "more data than memory; a second script writing",
    ),
    (
        "fit",
        "Server SQL",
        "PostgreSQL with PostGIS",
        "many concurrent writers, roles, always on",
        "people editing rows at the same time",
    ),
    (
        "physics",
        "Lakehouse tables",
        "Parquet + a table format on object storage",
        "very large, versioned, shared, no server",
        "terabytes read by many machines",
    ),
]
NOTES = {
    0: ("10 CSVs 2.0 MB", "one Parquet file 0.45 MB"),
    1: ("a Python loop: 71 ms", "the same three answers"),
    2: ("a query: 10 ms", "two writers: 400 of 400 (CSV: 200)"),
}
W = 780
out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">THE TOOLBOX LADDER · CLIMB ONE RUNG WHEN A FAILURE ASKS FOR IT</text>'
)
add('<text class="title" x="16" y="42">From files to lakehouse tables</text>')
add(
    '<text class="sub" x="16" y="60">Each rung adds something the one below cannot do; the italic line is the reason to climb to it.</text>'
)
RH, GAP, X, RW = 62, 12, 40, 470
top = 84
add(
    f'<line class="rail" x1="{X - 12}" x2="{X - 12}" y1="{top}" y2="{top + 5 * RH + 4 * GAP}"/>'
)
add(
    f'<line class="rail" x1="{X + RW + 12}" x2="{X + RW + 12}" y1="{top}" y2="{top + 5 * RH + 4 * GAP}"/>'
)
for k, (bar, name, tools, adds, climb) in enumerate(RUNGS):
    y = top + (4 - k) * (RH + GAP)
    add(f'<rect class="rung" x="{X}" y="{y}" width="{RW}" height="{RH}" rx="8"/>')
    add(f'<rect class="bar-{bar}" x="{X}" y="{y}" width="6" height="{RH}" rx="3"/>')
    add(f'<text class="rname" x="{X + 18}" y="{y + 20}">{escape(name)}</text>')
    add(f'<text class="rtools" x="{X + 150}" y="{y + 20}">{escape(tools)}</text>')
    add(f'<text class="radds" x="{X + 18}" y="{y + 38}">{escape(adds)}</text>')
    if climb:
        add(
            f'<text class="climb" x="{X + 18}" y="{y + 54}">climb when: {escape(climb)}</text>'
        )
    if k in NOTES:
        a, b = NOTES[k]
        nx = X + RW + 30
        add(
            f'<rect class="note" x="{nx}" y="{y + 8}" width="{W - nx - 16}" height="{RH - 16}" rx="6"/>'
        )
        add(f'<text class="ntext" x="{nx + 10}" y="{y + 27}">{escape(a)}</text>')
        add(f'<text class="nmuted" x="{nx + 10}" y="{y + 43}">{escape(b)}</text>')
H = top + 5 * RH + 4 * GAP + 16
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="The toolbox ladder from files at the bottom through dataframes, embedded SQL and server SQL to lakehouse tables at the top, with what each adds and when to climb, and numbers from the build beside the lower rungs.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

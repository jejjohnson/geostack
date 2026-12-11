# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the ladder-of-constraints figure of databases chapter 19, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch19/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows ladder-light.svg or ladder-dark.svg to match the theme.
Every outcome is the chapter's build output, except where a rung says where it was run.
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
        physics="#23796d",
        physics_band="#ddeeea",
        data="#9c6318",
        data_band="#f3e8d6",
        fit="#74569f",
        fit_band="#ece6f4",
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
        physics="#55b9aa",
        physics_band="#142d29",
        data="#d79f50",
        data_band="#2f2618",
        fit="#ae92d9",
        fit_band="#231d2e",
        flag="#e07a62",
        flag_band="#33201b",
    ),
}
STYLE = """
text {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; fill: {text}; }}
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.rail {{ stroke: {describe}; stroke-width: 3; stroke-linecap: round; }}
.rung {{ stroke: {describe}; stroke-width: 3; stroke-linecap: round; }}
.num {{ fill: {describe}; }}
.numtext {{ font-size: 11px; font-weight: 700; fill: {surface}; }}
.card {{ fill: {surface}; stroke: {line}; stroke-width: 1.2; }}
.sees {{ font-size: 9.5px; font-weight: 600; letter-spacing: 0.07em; fill: {describe}; }}
.name {{ font-size: 13.5px; font-weight: 650; }}
.sql {{ font-size: 11px; fill: {muted}; }}
.where {{ font-size: 10.5px; font-style: italic; fill: {muted}; }}
.chip-refused {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.1; }}
.chip-accepted {{ fill: {physics_band}; stroke: {physics}; stroke-width: 1.1; }}
.chip-kept {{ fill: {fit_band}; stroke: {fit}; stroke-width: 1.1; }}
.chiptext-refused {{ font-size: 10px; font-weight: 700; fill: {flag}; }}
.chiptext-accepted {{ font-size: 10px; font-weight: 700; fill: {physics}; }}
.chiptext-kept {{ font-size: 10px; font-weight: 700; fill: {fit}; }}
.what {{ font-size: 11.5px; }}
.arrow {{ stroke: {muted}; stroke-width: 1.4; fill: none; }}
.arrowhead {{ fill: {muted}; }}
.axislab {{ font-size: 10.5px; font-style: italic; fill: {muted}; }}
"""

# top rung first: (sees, name, sql, outcomes [(verdict, what)], where)
RUNGS = [
    (
        "RANGES OVER TIME",
        "exclusion constraint",
        "EXCLUDE USING gist (station_key WITH =, valid WITH &&)",
        [("refused", "a site overlapping the station's current one")],
        "run in chapter 18",
    ),
    (
        "ANOTHER TABLE",
        "foreign key",
        "station_key REFERENCES archive.station",
        [("refused", "a reading for a station that does not exist")],
        "the rule; not exercised in the build",
    ),
    (
        "A SUBSET OF ROWS",
        "partial unique index",
        "UNIQUE (station_key, date) WHERE is_primary",
        [
            ("refused", "a second primary series, from ECA&D"),
            ("accepted", "any number of non-primary ones"),
        ],
        "",
    ),
    (
        "OTHER ROWS",
        "unique, NULLs equal",
        "UNIQUE NULLS NOT DISTINCT (station_key, date, provider, height_m)",
        [
            ("accepted", "an ECA&D row with no height"),
            ("refused", "the same row again"),
        ],
        "",
    ),
    (
        "ONE ROW",
        "check across columns",
        "CHECK (tmax >= tmin) NOT VALID",
        [
            ("refused", "a new row at 20 / 25 °C"),
            ("kept", "the 1963 row at 18.0 / 21.0 °C, verdict suspect"),
        ],
        "",
    ),
    (
        "ONE VALUE",
        "check on a value",
        "CHECK (tmax BETWEEN -30 AND 50)",
        [
            ("refused", "\u2212999, a sentinel for missing"),
            ("accepted", "NULL: a CHECK lets NULL through"),
        ],
        "",
    ),
]

W = 780
RH, GAP, TOP = 96, 10, 78
H = TOP + len(RUNGS) * (RH + GAP) + 24
out: list[str] = []
add = out.append
add(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="The ladder of constraints on the station readings, from a check on one value at the bottom to an exclusion constraint '
    'over time ranges at the top, each with what the build tried and whether the database refused or accepted it.">'
)
add(
    '<text class="kicker" x="16" y="22">THE LADDER OF CONSTRAINTS · EACH RUNG SEES MORE OF THE DATA</text>'
)
add(
    '<text class="title" x="16" y="42">Rules at the door of qc.obs_daily, and what the build tried at each</text>'
)
add(
    '<text class="sub" x="16" y="60">A constraint holds for every writer; the higher the rung, the more rows it has to look at to decide.</text>'
)

rail_l, rail_r = 30, 58
y_first = TOP
y_last = TOP + (len(RUNGS) - 1) * (RH + GAP) + RH
add(
    f'<line class="rail" x1="{rail_l}" x2="{rail_l}" y1="{y_first + 6}" y2="{y_last - 6}"/>'
)
add(
    f'<line class="rail" x1="{rail_r}" x2="{rail_r}" y1="{y_first + 6}" y2="{y_last - 6}"/>'
)

cx0, cx1 = 78, W - 16
for i, (sees, name, sql, outcomes, where) in enumerate(RUNGS):
    y = TOP + i * (RH + GAP)
    cy = y + RH / 2
    n = len(RUNGS) - i
    add(f'<line class="rung" x1="{rail_l}" x2="{rail_r}" y1="{cy}" y2="{cy}"/>')
    add(f'<circle class="num" cx="{(rail_l + rail_r) / 2}" cy="{cy}" r="10"/>')
    add(
        f'<text class="numtext" x="{(rail_l + rail_r) / 2}" y="{cy + 4}" text-anchor="middle">{n}</text>'
    )
    add(
        f'<rect class="card" x="{cx0}" y="{y}" width="{cx1 - cx0}" height="{RH}" rx="8"/>'
    )
    add(f'<text class="sees" x="{cx0 + 12}" y="{y + 18}">SEES {escape(sees)}</text>')
    add(f'<text class="name" x="{cx0 + 12}" y="{y + 37}">{escape(name)}</text>')
    add(f'<text class="sql mono" x="{cx0 + 12}" y="{y + 56}">{escape(sql)}</text>')
    if where:
        add(
            f'<text class="where" x="{cx1 - 12}" y="{y + 18}" text-anchor="end">{escape(where)}</text>'
        )
    ox, oy = cx0 + 12, y + 80
    for verdict, what in outcomes:
        label = {"refused": "REFUSED", "accepted": "ACCEPTED", "kept": "KEPT"}[verdict]
        cw = 66
        add(
            f'<rect class="chip-{verdict}" x="{ox}" y="{oy - 11}" width="{cw}" height="16" rx="8"/>'
        )
        add(
            f'<text class="chiptext-{verdict}" x="{ox + cw / 2}" y="{oy + 1}" text-anchor="middle">{label}</text>'
        )
        add(f'<text class="what" x="{ox + cw + 8}" y="{oy + 1}">{escape(what)}</text>')
        ox += cw + 8 + len(what) * 6.2 + 26

add("</svg>")

body = "\n".join(out[1:])
here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"ladder-{name}.svg").write_text(out[0] + "\n" + style + "\n" + body + "\n")

# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the moved-station figure of databases chapter 7, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch7/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows move-light.svg or move-dark.svg to match the theme. The values are the chapter's
build output: illustrative station 0000, annual mean Tmax reduced to sea level, joined
to the site valid at each date and to the current site only.
"""

from __future__ import annotations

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
.axis {{ stroke: {line}; stroke-width: 1.2; }}
.grid {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.tick {{ font-size: 10px; fill: {muted}; }}
.legend {{ font-size: 11px; fill: {muted}; }}
.ok {{ fill: none; stroke: {physics}; stroke-width: 2.2; }}
.bad {{ fill: none; stroke: {flag}; stroke-width: 2.2; }}
.okd {{ fill: {physics}; }}
.badd {{ fill: {flag}; }}
.okt {{ stroke: {physics}; stroke-width: 1.3; stroke-dasharray: 6 4; }}
.badt {{ stroke: {flag}; stroke-width: 1.3; stroke-dasharray: 6 4; }}
.lok {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
.lbad {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
.before {{ fill: {flag_band}; }}
.move {{ stroke: {describe}; stroke-width: 1.4; }}
.lmove {{ font-size: 11px; font-weight: 650; fill: {describe}; }}
"""

STEM = "move"
YEARS = list(range(1991, 2024 + 1))
OK = [
    31.83,
    32.09,
    31.97,
    32.05,
    31.97,
    31.93,
    32.23,
    32.16,
    32.23,
    32.16,
    32.15,
    32.22,
    32.09,
    32.33,
    32.66,
    32.49,
    32.32,
    32.37,
    32.73,
    32.74,
    32.57,
    32.72,
    32.73,
    32.68,
    32.66,
    32.74,
    32.84,
    33.11,
    32.68,
    32.92,
    33.04,
    32.98,
    32.94,
    33.06,
]
BAD = [
    30.27,
    30.53,
    30.41,
    30.49,
    30.41,
    30.37,
    30.67,
    30.6,
    30.67,
    30.6,
    30.59,
    30.66,
    30.53,
    30.77,
    31.1,
    30.93,
    30.76,
    30.81,
    31.17,
    31.18,
    31.01,
    31.16,
    31.42,
    32.68,
    32.66,
    32.74,
    32.84,
    33.11,
    32.68,
    32.92,
    33.04,
    32.98,
    32.94,
    33.06,
]
MOVE, FROM_M, TO_M = 2013, 931, 691
W = 780
X0, X1, Y0, Y1 = 60, 560, 84, 330
LO, HI = 29.5, 34.0
n = len(YEARS)


def tx(year):
    return X0 + (year - YEARS[0]) / (YEARS[-1] - YEARS[0]) * (X1 - X0)


def ty(v):
    return Y1 - (v - LO) / (HI - LO) * (Y1 - Y0)


def fit(values):
    xm = sum(YEARS) / n
    ym = sum(values) / n
    slope = sum((x - xm) * (v - ym) for x, v in zip(YEARS, values, strict=True))
    slope /= sum((x - xm) ** 2 for x in YEARS)
    return slope, ym - slope * xm


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">STATION 0000 · ANNUAL MEAN TMAX REDUCED TO SEA LEVEL</text>'
)
add(
    '<text class="title" x="16" y="42">A move the join forgot becomes a warming trend</text>'
)
add(
    f'<text class="sub" x="16" y="60">The station moved from {FROM_M} m to {TO_M} m in November {MOVE}; the current site gives every earlier reading the wrong elevation.</text>'
)
add(
    f'<rect class="before" x="{X0}" y="{Y0}" width="{tx(MOVE + 0.84) - X0:.1f}" height="{Y1 - Y0}"/>'
)
for v in range(30, 35):
    add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{ty(v):.1f}" y2="{ty(v):.1f}"/>')
    add(
        f'<text class="tick" x="{X0 - 8}" y="{ty(v) + 3.5:.1f}" text-anchor="end">{v} °C</text>'
    )
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/>')
for yr in (1991, 2000, 2010, 2024):
    add(
        f'<text class="tick" x="{tx(yr):.1f}" y="{Y1 + 14}" text-anchor="middle">{yr}</text>'
    )
xm = tx(MOVE + 0.84)
add(f'<line class="move" x1="{xm:.1f}" x2="{xm:.1f}" y1="{Y0}" y2="{Y1}"/>')
add(
    f'<text class="lmove" x="{xm - 6:.1f}" y="{Y0 + 14}" text-anchor="end">the move</text>'
)
add(
    f'<text class="legend" x="{xm - 6:.1f}" y="{Y0 + 28}" text-anchor="end">readings before it get {TO_M} m</text>'
)
for cls, values in (("bad", BAD), ("ok", OK)):
    slope, icpt = fit(values)
    add(
        f'<line class="{cls}t" x1="{X0}" x2="{X1}" y1="{ty(icpt + slope * YEARS[0]):.1f}" y2="{ty(icpt + slope * YEARS[-1]):.1f}"/>'
    )
    pts = " ".join(
        f"{tx(x):.1f},{ty(v):.1f}" for x, v in zip(YEARS, values, strict=True)
    )
    add(f'<polyline class="{cls}" points="{pts}"/>')
    for x, v in zip(YEARS, values, strict=True):
        add(f'<circle class="{cls}d" cx="{tx(x):.1f}" cy="{ty(v):.1f}" r="2.4"/>')
lx = X1 + 22
s_ok, _ = fit(OK)
s_bad, _ = fit(BAD)
add(
    f'<text class="lok" x="{lx}" y="{ty(OK[-1]) - 22:.1f}">site valid at each date</text>'
)
add(
    f'<text class="legend" x="{lx}" y="{ty(OK[-1]) - 8:.1f}">trend {s_ok * 10:+.2f} °C per decade</text>'
)
add(f'<text class="lbad" x="{lx}" y="{ty(BAD[0]) - 4:.1f}">current site only</text>')
add(
    f'<text class="legend" x="{lx}" y="{ty(BAD[0]) + 11:.1f}">trend {s_bad * 10:+.2f} °C per decade</text>'
)
add(
    f'<text class="legend" x="{lx}" y="{ty(BAD[0]) + 26:.1f}">earlier years {(OK[0] - BAD[0]):.2f} °C too cool</text>'
)
H = Y1 + 28
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Annual mean sea-level-reduced Tmax at station 0000 from 1991 to 2024, joined to the site valid at each date and to the current site only; the second is about 1.6 degrees cooler before the 2013 move, so its trend is far steeper.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

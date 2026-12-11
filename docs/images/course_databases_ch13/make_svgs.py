# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the window-frames figure of databases chapter 13, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch13/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows frames-light.svg or frames-dark.svg to match the theme. The data is the chapter's
illustrative Sevilla series, generated with the same seed and order as its build.
"""

from __future__ import annotations

import datetime as dt
import math
import random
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
        flag="#b4442f",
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
        flag="#e07a62",
    ),
}
STYLE = """
text {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; fill: {text}; }}
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.grid {{ stroke: {line}; stroke-width: 1; }}
.axis {{ stroke: {muted}; stroke-width: 1.2; }}
.ticklab {{ font-size: 11px; fill: {muted}; }}
.dot {{ fill: {muted}; opacity: 0.55; }}
.cum {{ fill: none; stroke: {describe}; stroke-width: 2.2; }}
.roll {{ fill: none; stroke: {data}; stroke-width: 2.6; }}
.end-cum {{ fill: {describe}; }}
.end-roll {{ fill: {data}; }}
.lab-cum {{ font-size: 11.5px; font-weight: 650; fill: {describe}; }}
.lab-roll {{ font-size: 11.5px; font-weight: 650; fill: {data}; }}
.bar-cum {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.2; }}
.bar-roll {{ fill: {data_band}; stroke: {data}; stroke-width: 1.2; }}
.sql {{ font-size: 10.5px; }}
.sql-cum {{ fill: {describe}; }}
.sql-roll {{ fill: {data}; }}
.gap {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
.gapline {{ stroke: {flag}; stroke-width: 1.4; }}
.legend {{ font-size: 11px; fill: {muted}; }}
"""

# --- the chapter's Sevilla series: same seed and order as the build ------------------
rng = random.Random(13)
daily: dict[int, float] = {}
for year in range(1951, 2026):
    d = dt.date(year, 6, 1)
    while d <= dt.date(year, 8, 31):
        k = (d - dt.date(year, 6, 1)).days
        t = round(
            34.5
            + 4.0 * math.sin(math.pi * k / 92)
            + 0.03 * (year - 1951)
            + rng.gauss(0, 1.4),
            1,
        )
        t = {
            dt.date(2022, 7, 13): 46.1,
            dt.date(2025, 7, 2): 45.2,
            dt.date(2025, 8, 11): 46.6,
        }.get(d, t)
        daily[year] = max(daily.get(year, -99.0), t)
        d += dt.timedelta(1)
years = sorted(daily)
txx = [daily[y] for y in years]
cum = [sum(txx[: i + 1]) / (i + 1) for i in range(len(txx))]
roll = [
    sum(txx[max(0, i - 29) : i + 1]) / len(txx[max(0, i - 29) : i + 1])
    for i in range(len(txx))
]

W, H = 780, 470
X0, X1 = 60, 590
Y0, Y1 = 92, 300  # top and bottom of the plot
T0, T1 = 39.0, 47.0


def x_of(year: float) -> float:
    return X0 + (X1 - X0) * (year - 1951) / (2025 - 1951)


def y_of(t: float) -> float:
    return Y1 - (Y1 - Y0) * (t - T0) / (T1 - T0)


out: list[str] = []
add = out.append
add(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    "aria-label=\"Sevilla's annual maximum temperature, 1951 to 2025, as dots, with two lines: the average over the default window frame, "
    "which runs from 1951 to each year and reaches 42.53 °C in 2025, and the average over the last 30 rows, which reaches 43.20 °C. "
    'Below, the years each frame reads for 2025.">'
)
add(
    '<text class="kicker" x="16" y="22">WINDOW FRAMES · SEVILLA, ANNUAL MAXIMUM TXx</text>'
)
add(
    '<text class="title" x="16" y="42">The same avg(txx), two frames, two answers</text>'
)
add(
    '<text class="sub" x="16" y="60">With ORDER BY and no frame, the window runs from the first row to the current one: a running mean, not a 30-year one.</text>'
)

for t in range(39, 48):
    y = y_of(t)
    add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{y:.1f}" y2="{y:.1f}"/>')
    if t % 2 == 1:
        add(
            f'<text class="ticklab" x="{X0 - 8}" y="{y + 4:.1f}" text-anchor="end">{t} °C</text>'
        )
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/>')
for yr in (1951, 1960, 1970, 1980, 1990, 2000, 2010, 2020, 2025):
    add(
        f'<text class="ticklab" x="{x_of(yr):.1f}" y="{Y1 + 16}" text-anchor="middle">{yr}</text>'
    )
for y, t in zip(years, txx, strict=True):
    add(f'<circle class="dot" cx="{x_of(y):.1f}" cy="{y_of(t):.1f}" r="2.6"/>')


def path(ys, values):
    return "M" + " L".join(
        f"{x_of(y):.1f},{y_of(v):.1f}" for y, v in zip(ys, values, strict=True)
    )


add(f'<path class="cum" d="{path(years, cum)}"/>')
# the rolling mean starts once 30 years exist
add(f'<path class="roll" d="{path(years[29:], roll[29:])}"/>')
xe = x_of(2025)
add(f'<circle class="end-cum" cx="{xe:.1f}" cy="{y_of(cum[-1]):.1f}" r="3.5"/>')
add(f'<circle class="end-roll" cx="{xe:.1f}" cy="{y_of(roll[-1]):.1f}" r="3.5"/>')
add(
    f'<text class="lab-roll" x="{xe + 10:.1f}" y="{y_of(roll[-1]) - 2:.1f}">last 30 rows · {roll[-1]:.2f} °C</text>'
)
add(
    f'<text class="lab-cum" x="{xe + 10:.1f}" y="{y_of(cum[-1]) + 12:.1f}">default frame · {cum[-1]:.2f} °C</text>'
)
gy0, gy1 = y_of(roll[-1]), y_of(cum[-1])
add(
    f'<line class="gapline" x1="{xe + 4:.1f}" x2="{xe + 4:.1f}" y1="{gy0 + 4:.1f}" y2="{gy1 - 4:.1f}"/>'
)
add(
    f'<text class="gap" x="{xe - 6:.1f}" y="{(gy0 + gy1) / 2 + 30:.1f}" text-anchor="end">{roll[-1] - cum[-1]:.2f} °C apart</text>'
)

# frames for 2025, as bars under the axis
by = Y1 + 44
for i, (cls, a, b, sql) in enumerate(
    (
        (
            "cum",
            1951,
            2025,
            "avg(txx) OVER (ORDER BY year)   ⇒ RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW: 1951\u20132025, 75 rows",
        ),
        (
            "roll",
            1996,
            2025,
            "avg(txx) OVER (ORDER BY year ROWS BETWEEN 29 PRECEDING AND CURRENT ROW): 1996\u20132025, 30 rows",
        ),
    )
):
    y = by + i * 46
    add(
        f'<rect class="bar-{cls}" x="{x_of(a) - 3:.1f}" y="{y}" width="{x_of(b) - x_of(a) + 6:.1f}" height="14" rx="4"/>'
    )
    add(
        f'<text class="sql mono sql-{cls}" x="{X0}" y="{y + 30}">{sql.replace("&", "&amp;").replace("⇒", "→")}</text>'
    )
add(
    f'<text class="legend" x="{X0}" y="{H - 10}">Dots: each summer\'s maximum (illustrative series). The frame each line uses for 2025 is the bar under it.</text>'
)
add("</svg>")

body = "\n".join(out[1:])
here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"frames-{name}.svg").write_text(out[0] + "\n" + style + "\n" + body + "\n")
print(f"2025: default {cum[-1]:.2f}, rolling {roll[-1]:.2f}")

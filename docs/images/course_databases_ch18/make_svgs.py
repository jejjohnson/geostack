# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the two-clocks figure of databases chapter 18, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch18/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows two_clocks-light.svg or two_clocks-dark.svg to match the theme.
The numbers are the chapter's build output (illustrative readings).
"""

from __future__ import annotations

from datetime import date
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
    ),
}
STYLE = """
text {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; fill: {text}; }}
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
.panel {{ fill: none; stroke: {line}; stroke-width: 1.2; }}
.title {{ font-size: 15px; font-weight: 650; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.axis {{ stroke: {muted}; stroke-width: 1.2; }}
.tick {{ stroke: {muted}; stroke-width: 1; }}
.ticklab {{ font-size: 11px; fill: {muted}; }}
.bar-site {{ fill: {physics_band}; stroke: {physics}; stroke-width: 1.4; }}
.bar-raw {{ fill: {data_band}; stroke: {data}; stroke-width: 1.4; }}
.bar-homog {{ fill: {fit_band}; stroke: {fit}; stroke-width: 1.4; }}
.barname {{ font-size: 12.5px; font-weight: 650; }}
.barnote {{ font-size: 11px; fill: {muted}; }}
.open {{ fill: none; stroke-width: 1.4; }}
.open-site {{ stroke: {physics}; }}
.open-homog {{ stroke: {fit}; }}
.probe {{ stroke: {describe}; stroke-width: 1.6; stroke-dasharray: 4 3; }}
.probe-dot {{ fill: {describe}; }}
.probelab {{ font-size: 11.5px; font-weight: 600; fill: {describe}; }}
.probeans {{ font-size: 11px; fill: {describe}; }}
.event {{ stroke: {flag}; stroke-width: 1.6; }}
.eventlab {{ font-size: 11.5px; font-weight: 600; fill: {flag}; }}
.link {{ fill: none; stroke: {flag}; stroke-width: 1.2; stroke-dasharray: 2 3; }}
.arrowhead {{ fill: {flag}; }}
.result {{ font-size: 12px; font-weight: 700; }}
.jul {{ fill: {flag}; opacity: 0.85; }}
.jullab {{ font-size: 11px; font-weight: 600; fill: {flag}; }}
.julline {{ stroke: {flag}; stroke-width: 1; fill: none; }}
.result-raw {{ fill: {data}; }}
.result-homog {{ fill: {fit}; }}
"""

W, H = 780, 544
out: list[str] = []
add = out.append
add(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Two clocks. Above, valid time: the station stood at one site from 1950 to June 1998 and at another since. '
    "Below, recorded time for the July 1997 readings: raw values were believed from 2025 until the homogenisation of 1 March 2026, "
    'homogenised values since. The 2025 release reads the raw values and counts 10 days at or above 35 °C; read today, the count is 5.">'
)


def scale(d0: date, d1: date, x0: float, x1: float):
    span = (d1 - d0).days

    def f(d: date) -> float:
        return x0 + (x1 - x0) * (d - d0).days / span

    return f


X0, X1 = 40, 740

# ---------------------------------------------------------------- panel A: valid time
ay = 16
add(f'<rect class="panel" x="16" y="{ay}" width="{W - 32}" height="200" rx="10"/>')
add(
    f'<text class="kicker" x="32" y="{ay + 24}">VALID TIME · WHEN A FACT WAS TRUE IN THE WORLD</text>'
)
add(f'<text class="title" x="32" y="{ay + 44}">Where station 8416Y stood</text>')
add(
    f'<text class="sub" x="32" y="{ay + 62}">archive.station_site: one row per site, with valid daterange; the exclusion constraint forbids overlaps</text>'
)
va = scale(date(1950, 1, 1), date(2027, 1, 1), X0, X1)
by = ay + 96
s1, s2, now = va(date(1950, 1, 1)), va(date(1998, 6, 1)), va(date(2026, 12, 11))
add(
    f'<rect class="bar-site" x="{s1}" y="{by}" width="{s2 - s1 - 2}" height="40" rx="6"/>'
)
add(
    f'<text class="barname" x="{s1 + 10}" y="{by + 17}">site 1 · 39.480° N, 0.366° W, 11 m</text>'
)
add(
    f'<text class="barnote mono" x="{s1 + 10}" y="{by + 32}">valid [1950-01-01, 1998-06-01)</text>'
)
add(
    f'<rect class="bar-site" x="{s2 + 2}" y="{by}" width="{now - s2 - 2}" height="40" rx="6"/>'
)
add(f'<path class="open open-site" d="M{now + 2},{by + 12} l10,8 l-10,8"/>')
add(
    f'<text class="barname" x="{s2 + 10}" y="{by + 17}">site 2 · 39.481° N, 0.341° W</text>'
)
add(
    f'<text class="barnote mono" x="{s2 + 10}" y="{by + 32}">valid [1998-06-01, )</text>'
)
j0, j1 = va(date(1997, 7, 1)), va(date(1997, 8, 1))
add(
    f'<rect class="jul" x="{j0 - 1.5}" y="{by - 3}" width="{j1 - j0 + 3}" height="46" rx="1.5"/>'
)
add(f'<path class="julline" d="M{(j0 + j1) / 2},{by + 44} L{j1 + 10},{by + 54}"/>')
add(
    f'<text class="jullab" x="{j1 + 14}" y="{by + 58}">July 1997, the days the report counts</text>'
)
axy = by + 70
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{axy}" y2="{axy}"/>')
for yr in (1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020):
    x = va(date(yr, 1, 1))
    add(f'<line class="tick" x1="{x}" x2="{x}" y1="{axy}" y2="{axy + 5}"/>')
    add(
        f'<text class="ticklab" x="{x}" y="{axy + 18}" text-anchor="middle">{yr}</text>'
    )
px = va(date(1995, 7, 12))
add(f'<line class="probe" x1="{px}" x2="{px}" y1="{by - 14}" y2="{axy}"/>')
add(f'<circle class="probe-dot" cx="{px}" cy="{by - 14}" r="3.5"/>')
add(
    f'<text class="probelab" x="{px - 8}" y="{by - 18}" text-anchor="end">valid @&gt; 1995-07-12</text>'
)
add(
    f'<text class="probeans" x="{px - 8}" y="{by - 4}" text-anchor="end">→ site 1, one answer</text>'
)

# ---------------------------------------------------------------- panel B: recorded time
bY = ay + 214
add(f'<rect class="panel" x="16" y="{bY}" width="{W - 32}" height="284" rx="10"/>')
add(
    f'<text class="kicker" x="32" y="{bY + 24}">RECORDED TIME · WHEN THE ARCHIVE BELIEVED IT</text>'
)
add(
    f'<text class="title" x="32" y="{bY + 44}">What the archive said about July 1997 at 8416Y</text>'
)
add(
    f'<text class="sub" x="32" y="{bY + 62}">archive.tmax_history: each version carries recorded tstzrange; a correction closes one range and opens the next</text>'
)
rt = scale(date(2025, 1, 1), date(2027, 3, 1), X0, X1)
ry = bY + 112
c, t_rel, t_now = rt(date(2026, 3, 1)), rt(date(2025, 12, 31)), rt(date(2026, 12, 11))
r0 = rt(date(2025, 1, 1))
add(
    f'<rect class="bar-raw" x="{r0}" y="{ry}" width="{c - r0 - 2}" height="46" rx="6"/>'
)
add(
    f'<text class="barname" x="{r0 + 10}" y="{ry + 19}">version raw · mean 33.45 °C</text>'
)
add(
    f'<text class="barnote mono" x="{r0 + 10}" y="{ry + 36}">recorded [2025-01-01, 2026-03-01)</text>'
)
end = rt(date(2027, 2, 1))
add(
    f'<rect class="bar-homog" x="{c + 2}" y="{ry}" width="{end - c - 2}" height="46" rx="6"/>'
)
add(f'<path class="open open-homog" d="M{end + 2},{ry + 15} l10,8 l-10,8"/>')
add(
    f'<text class="barname" x="{c + 10}" y="{ry + 19}">version homog-2026 · mean 32.85 °C</text>'
)
add(
    f'<text class="barnote mono" x="{c + 10}" y="{ry + 36}">recorded [2026-03-01, )</text>'
)
# the correction
add(f'<line class="event" x1="{c}" x2="{c}" y1="{ry - 30}" y2="{ry + 62}"/>')
add(
    f'<text class="eventlab" x="{c + 6}" y="{ry - 18}">1 Mar 2026 · site 1 found 0.6 °C warm: T_max − 0.6 °C</text>'
)
add(
    f'<text class="barnote" x="{c + 6}" y="{ry - 5}">close raw, open homog-2026, in one transaction</text>'
)
# axis
axy2 = ry + 82
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{axy2}" y2="{axy2}"/>')
for y, m, lab in (
    (2025, 1, "Jan 2025"),
    (2025, 7, "Jul 2025"),
    (2026, 1, "Jan 2026"),
    (2026, 7, "Jul 2026"),
    (2027, 1, "Jan 2027"),
):
    x = rt(date(y, m, 1))
    add(f'<line class="tick" x1="{x}" x2="{x}" y1="{axy2}" y2="{axy2 + 5}"/>')
    add(
        f'<text class="ticklab" x="{x}" y="{axy2 + 18}" text-anchor="middle">{lab}</text>'
    )
# the two reads
for x, lab, ans, cls in (
    (
        t_rel,
        "heat-report-2025 · as_of 2025-12-31",
        "reads raw → 10 days ≥ 35 °C",
        "result-raw",
    ),
    (
        t_now,
        "read today · 2026-12-11",
        "reads homog-2026 → 5 days ≥ 35 °C",
        "result-homog",
    ),
):
    add(f'<line class="probe" x1="{x}" x2="{x}" y1="{ry - 4}" y2="{axy2}"/>')
    add(f'<line class="probe" x1="{x}" x2="{x}" y1="{axy2 + 23}" y2="{axy2 + 30}"/>')
    add(f'<circle class="probe-dot" cx="{x}" cy="{axy2 + 30}" r="3.5"/>')
    anchor, dx = ("end", -8) if x > W / 2 + 120 else ("end", -8)
    add(
        f'<text class="probelab" x="{x + dx}" y="{axy2 + 44}" text-anchor="{anchor}">{lab}</text>'
    )
    add(
        f'<text class="result {cls}" x="{x + dx}" y="{axy2 + 60}" text-anchor="{anchor}">{ans}</text>'
    )

add("</svg>")

body = "\n".join(out[1:])
here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"two_clocks-{name}.svg").write_text(
        out[0] + "\n" + style + "\n" + body + "\n"
    )

# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the means figure of databases chapter 9, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch9/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows means-light.svg or means-dark.svg to match the theme. The values are the chapter's
build output: heatwave days per station in summer 2022 for five illustrative comunidades.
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
.bar {{ fill: {data_band}; stroke: {data}; stroke-width: 1.4; }}
.name {{ font-size: 11px; font-weight: 650; fill: {data}; }}
.pool {{ stroke: {physics}; stroke-width: 2.2; }}
.mom {{ stroke: {flag}; stroke-width: 2.2; stroke-dasharray: 7 4; }}
.lpool {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
.lmom {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
"""

STEM = "means"
# comunidad, stations, mean heatwave days per station (summer 2022)
ROWS = [
    ("Andalucía", 198, 22.3),
    ("Extremadura", 49, 15.5),
    ("Castilla-|La Mancha", 114, 12.0),
    ("Comunitat|Valenciana", 49, 7.6),
    ("Galicia", 101, 1.7),
]
POOLED, MEAN_OF_MEANS = 13.85, 11.80
W = 780
X0, X1, Y0, Y1 = 60, 590, 84, 330
HI = 25.0
GAP = 4
total = sum(n for _, n, _ in ROWS)
scale = (X1 - X0 - GAP * (len(ROWS) - 1)) / total


def ty(v):
    return Y1 - v / HI * (Y1 - Y0)


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">HEATWAVE DAYS PER STATION · SUMMER 2022 · 511 STATIONS</text>'
)
add(
    '<text class="title" x="16" y="42">A mean of means counts comunidades, not stations</text>'
)
add(
    '<text class="sub" x="16" y="60">Each bar is as wide as its number of stations; the national mean weighs the bars by area.</text>'
)
for v in range(0, 26, 5):
    add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{ty(v):.1f}" y2="{ty(v):.1f}"/>')
    add(
        f'<text class="tick" x="{X0 - 8}" y="{ty(v) + 3.5:.1f}" text-anchor="end">{v} d</text>'
    )
x = X0
for name, n, mean in ROWS:
    w = n * scale
    add(
        f'<rect class="bar" x="{x:.1f}" y="{ty(mean):.1f}" width="{w:.1f}" height="{Y1 - ty(mean):.1f}" rx="2"/>'
    )
    cx = x + w / 2
    lines = name.split("|") + [""] * (2 - len(name.split("|")))
    for k, part in enumerate(lines):
        add(
            f'<text class="name" x="{cx:.1f}" y="{Y1 + 16 + 13 * k}" text-anchor="middle">{part}</text>'
        )
    add(
        f'<text class="legend" x="{cx:.1f}" y="{Y1 + 46}" text-anchor="middle">{n} stations</text>'
    )
    add(
        f'<text class="legend" x="{cx:.1f}" y="{Y1 + 60}" text-anchor="middle">{mean:.1f} d each</text>'
    )
    x += w + GAP
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/>')
add(
    f'<line class="pool" x1="{X0}" x2="{X1}" y1="{ty(POOLED):.1f}" y2="{ty(POOLED):.1f}"/>'
)
add(
    f'<line class="mom" x1="{X0}" x2="{X1}" y1="{ty(MEAN_OF_MEANS):.1f}" y2="{ty(MEAN_OF_MEANS):.1f}"/>'
)
lx = X1 + 22
add(
    f'<text class="lpool" x="{lx}" y="{ty(POOLED) - 4:.1f}">pooled: {POOLED:.2f} d</text>'
)
add(
    f'<text class="legend" x="{lx}" y="{ty(POOLED) + 11:.1f}">one vote per station</text>'
)
add(
    f'<text class="lmom" x="{lx}" y="{ty(MEAN_OF_MEANS) + 14:.1f}">mean of means: {MEAN_OF_MEANS:.2f} d</text>'
)
add(
    f'<text class="legend" x="{lx}" y="{ty(MEAN_OF_MEANS) + 29:.1f}">one vote per comunidad</text>'
)
H = Y1 + 72
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Heatwave days per station for five comunidades as bars as wide as their station counts, with the pooled mean at 13.85 days and the mean of comunidad means at 11.80.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

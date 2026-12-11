# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the July figure of databases chapter 4, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch4/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows july-light.svg or july-dark.svg to match the theme. The values are the chapter's
build output: station S042, July 2022, its 12 hottest days lost by the logger.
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
.bar {{ fill: {data}; }}
.lost {{ fill: none; stroke: {flag}; stroke-width: 1.3; stroke-dasharray: 3 2; }}
.mfull {{ stroke: {physics}; stroke-width: 2; }}
.mgap {{ stroke: {flag}; stroke-width: 2; stroke-dasharray: 6 3; }}
.lfull {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
.lgap {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
"""

STEM = "july"
TMAX = [
    31.5,
    30.7,
    32.9,
    31.1,
    26.1,
    29.5,
    33.3,
    25.6,
    36.1,
    31.9,
    27.0,
    32.4,
    33.0,
    28.7,
    30.7,
    29.2,
    30.7,
    30.8,
    27.9,
    36.2,
    34.2,
    31.5,
    34.2,
    31.2,
    25.6,
    32.7,
    29.2,
    31.3,
    29.9,
    33.0,
    27.8,
]
LOST = [
    False,
    False,
    True,
    False,
    False,
    False,
    True,
    False,
    True,
    True,
    False,
    True,
    True,
    False,
    False,
    False,
    False,
    False,
    False,
    True,
    True,
    False,
    True,
    False,
    False,
    True,
    False,
    False,
    False,
    True,
    False,
]
W = 780
X0, X1, Y0, Y1 = 60, 590, 84, 330
LO, HI = 22.0, 38.0
n = len(TMAX)
bw = (X1 - X0) / n


def ty(v):
    return Y1 - (v - LO) / (HI - LO) * (Y1 - Y0)


full = sum(TMAX) / n
kept = [v for v, m in zip(TMAX, LOST, strict=True) if not m]
gap = sum(kept) / len(kept)
out: list[str] = []
add = out.append
add('<text class="kicker" x="16" y="22">STATION S042 · JULY 2022 · DAILY TMAX</text>')
add('<text class="title" x="16" y="42">A mean is about the days that are there</text>')
add(
    f'<text class="sub" x="16" y="60">The logger lost the {n - len(kept)} hottest days; the mean of the other {len(kept)} is {full - gap:.1f} °C too cool.</text>'
)
for v in range(int(LO), int(HI) + 1, 4):
    add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{ty(v):.1f}" y2="{ty(v):.1f}"/>')
    add(
        f'<text class="tick" x="{X0 - 8}" y="{ty(v) + 3.5:.1f}" text-anchor="end">{v} °C</text>'
    )
for i, (v, m) in enumerate(zip(TMAX, LOST, strict=True)):
    x = X0 + i * bw + 1.5
    add(
        f'<rect class="{"lost" if m else "bar"}" x="{x:.1f}" y="{ty(v):.1f}" width="{bw - 3:.1f}" height="{Y1 - ty(v):.1f}" rx="1.5"/>'
    )
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/>')
for d in (1, 8, 15, 22, 29):
    add(
        f'<text class="tick" x="{X0 + (d - 0.5) * bw:.1f}" y="{Y1 + 14}" text-anchor="middle">{d} Jul</text>'
    )
add(
    f'<line class="mfull" x1="{X0}" x2="{X1}" y1="{ty(full):.1f}" y2="{ty(full):.1f}"/>'
)
add(f'<line class="mgap" x1="{X0}" x2="{X1}" y1="{ty(gap):.1f}" y2="{ty(gap):.1f}"/>')
lx = X1 + 22
add(
    f'<text class="lfull" x="{lx}" y="{ty(full) - 4:.1f}">all 31 days: {full:.2f} °C</text>'
)
add(f'<text class="legend" x="{lx}" y="{ty(full) + 11:.1f}">what happened</text>')
add(
    f'<text class="lgap" x="{lx}" y="{ty(gap) + 12:.1f}">{len(kept)} kept: {gap:.2f} °C</text>'
)
add(
    f'<text class="legend" x="{lx}" y="{ty(gap) + 27:.1f}">coverage {len(kept) / n:.2f}, as reported</text>'
)
add(f'<rect class="bar" x="{lx}" y="{Y1 - 40}" width="12" height="12" rx="1.5"/>')
add(f'<text class="legend" x="{lx + 18}" y="{Y1 - 30}">recorded day</text>')
add(f'<rect class="lost" x="{lx}" y="{Y1 - 20}" width="12" height="12" rx="1.5"/>')
add(f'<text class="legend" x="{lx + 18}" y="{Y1 - 10}">lost by the logger</text>')
H = Y1 + 28
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Daily Tmax at S042 in July 2022, with the 12 hottest days drawn as lost, and the means over all 31 days and over the 20 kept days.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the skill figure of databases chapter 6, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch6/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows skill-light.svg or skill-dark.svg to match the theme. The scores are the chapter's
build output: 92 runs, 10 members, 50 stations, summer 2022.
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
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.axis {{ stroke: {line}; stroke-width: 1.2; }}
.grid {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.tick {{ font-size: 10px; fill: {muted}; }}
.legend {{ font-size: 11px; fill: {muted}; }}
.member {{ stroke: {describe}; stroke-width: 2.2; fill: none; }}
.mean {{ stroke: {physics}; stroke-width: 2.2; fill: none; }}
.spread {{ stroke: {data}; stroke-width: 2.2; fill: none; stroke-dasharray: 5 3; }}
.wrong {{ stroke: {flag}; stroke-width: 2.2; fill: none; stroke-dasharray: 2 3; }}
.d-member {{ fill: {describe}; }} .d-mean {{ fill: {physics}; }} .d-spread {{ fill: {data}; }} .d-wrong {{ fill: {flag}; }}
.lab {{ font-size: 11px; font-weight: 650; }}
.l-member {{ fill: {describe}; }} .l-mean {{ fill: {physics}; }} .l-spread {{ fill: {data}; }} .l-wrong {{ fill: {flag}; }}
"""

STEM = "skill"
SERIES = {
    "wrong": [1.89, 2.21, 2.64, 3.08, 3.44, 3.93, 4.33, 4.77, 5.2, 5.61],
    "member": [1.1, 1.52, 1.98, 2.42, 2.84, 3.31, 3.79, 4.24, 4.62, 5.15],
    "mean": [0.92, 1.25, 1.64, 2.0, 2.33, 2.72, 3.13, 3.51, 3.78, 4.25],
    "spread": [0.61, 0.88, 1.14, 1.4, 1.66, 1.93, 2.2, 2.45, 2.73, 2.98],
}
LABELS = {
    "wrong": ("joined on run date", "the opening mistake"),
    "member": ("member RMSE", "each member alone"),
    "mean": ("ensemble-mean RMSE", "the best single guess"),
    "spread": ("ensemble spread", "how unsure it says it is"),
}
W = 780
X0, X1, Y0, Y1 = 60, 560, 84, 334
HI = 6.0


def tx(lead):
    return X0 + (lead - 1) / 9 * (X1 - X0)


def ty(v):
    return Y1 - v / HI * (Y1 - Y0)


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">A SUMMER OF ENSEMBLE FORECASTS · TMAX AT 50 STATIONS · BY LEAD</text>'
)
add(
    '<text class="title" x="16" y="42">Verify by valid time, lead by lead, as an ensemble</text>'
)
add(
    '<text class="sub" x="16" y="60">Error against lead in days. The spread below the ensemble mean\'s error says the ensemble is too confident.</text>'
)
for v in range(0, 7):
    add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{ty(v):.1f}" y2="{ty(v):.1f}"/>')
    add(
        f'<text class="tick" x="{X0 - 8}" y="{ty(v) + 3.5:.1f}" text-anchor="end">{v} °C</text>'
    )
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/>')
for lead in range(1, 11):
    add(
        f'<text class="tick" x="{tx(lead):.1f}" y="{Y1 + 14}" text-anchor="middle">{lead} d</text>'
    )
for k, vals in SERIES.items():
    pts = " ".join(f"{tx(i + 1):.1f},{ty(v):.1f}" for i, v in enumerate(vals))
    add(f'<polyline class="{k}" points="{pts}"/>')
    for i, v in enumerate(vals):
        add(f'<circle class="d-{k}" cx="{tx(i + 1):.1f}" cy="{ty(v):.1f}" r="2.6"/>')
for n_, k in enumerate(("wrong", "member", "mean", "spread")):
    y = Y0 + 20 + n_ * 46
    a, b = LABELS[k]
    add(f'<line class="{k}" x1="{X1 + 24}" x2="{X1 + 48}" y1="{y - 4}" y2="{y - 4}"/>')
    add(f'<text class="lab l-{k}" x="{X1 + 56}" y="{y}">{escape(a)}</text>')
    add(f'<text class="legend" x="{X1 + 56}" y="{y + 15}">{escape(b)}</text>')
H = Y1 + 28
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Forecast error against lead time for member RMSE, ensemble-mean RMSE, ensemble spread and the wrong join on run date.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

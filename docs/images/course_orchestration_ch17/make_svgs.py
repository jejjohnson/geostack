# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the health figure of orchestration chapter 17, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_orchestration_ch17/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows health-light.svg or health-dark.svg to match the theme. The series are the chapter's
build output: the health view over 60 illustrative days from 1 September 2026.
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
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.ptitle {{ font-size: 13px; font-weight: 650; }}
.axis {{ stroke: {line}; stroke-width: 1.2; }}
.grid {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.tick {{ font-size: 10px; fill: {muted}; }}
.fail {{ stroke: {flag}; stroke-width: 2; fill: none; }}
.cov {{ stroke: {physics}; stroke-width: 2; fill: none; }}
.outage {{ fill: {flag_band}; }}
.otext {{ font-size: 10.5px; font-weight: 650; fill: {flag}; }}
.mark {{ fill: {describe}; }}
.mtext {{ font-size: 10.5px; fill: {describe}; font-weight: 650; }}
.green {{ font-size: 10.5px; font-weight: 650; fill: {physics}; }}
"""

STEM = "health"
FAILURE_RATE = [
    0.0,
    0.043,
    0.0,
    0.045,
    0.074,
    0.0,
    0.0,
    0.0,
    0.0,
    0.031,
    0.0,
    0.0,
    0.0,
    0.0,
    0.033,
    0.0,
    0.0,
    0.0,
    0.0,
    0.19,
    0.0,
    0.125,
    0.083,
    0.029,
    0.0,
    0.056,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.087,
    0.0,
    0.077,
    0.026,
    0.0,
    0.029,
    0.0,
    0.0,
    0.0,
    0.0,
    0.3,
    0.5,
    0.0,
    0.0,
    0.0,
    0.0,
    0.045,
    0.0,
    0.0,
    0.062,
    0.0,
    0.0,
    0.037,
    0.0,
    0.0,
    0.0,
]
COVERAGE = [
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    0.0,
    0.0,
    0.0,
    0.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
    1.0,
]
ALERTS = [(30, "coverage_low", 1), (45, "failures_high", 0)]
W = 780
X0, X1 = 64, 750
N = len(COVERAGE)


def tx(d):
    return X0 + d / (N - 1) * (X1 - X0)


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">THE PLUME WATCH · 60 DAYS FROM 1 SEPTEMBER 2026 · ONE VIEW</text>'
)
add(
    '<text class="title" x="16" y="42">Nothing failed, and nothing was processed</text>'
)
add(
    '<text class="sub" x="16" y="60">Failure rate counts what the pipeline did; coverage compares it with what the catalogue says was there.</text>'
)
PH = 120
for p, (series, title, cls, ymax) in enumerate(
    ((FAILURE_RATE, "Failure rate", "fail", 0.5), (COVERAGE, "Coverage", "cov", 1.0))
):
    top = 92 + p * (PH + 58)
    base = top + PH
    add(
        f'<rect class="outage" x="{tx(29.5):.1f}" y="{top}" width="{tx(33.5) - tx(29.5):.1f}" height="{PH}"/>'
    )
    add(f'<text class="ptitle" x="16" y="{top - 8}">{title}</text>')
    for v in (0, ymax / 2, ymax):
        y = base - v / ymax * PH
        add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{y:.1f}" y2="{y:.1f}"/>')
        add(
            f'<text class="tick" x="{X0 - 8}" y="{y + 3.5:.1f}" text-anchor="end">{v:g}</text>'
        )
    pts = " ".join(
        f"{tx(d):.1f},{base - min(v, ymax) / ymax * PH:.1f}"
        for d, v in enumerate(series)
    )
    add(f'<polyline class="{cls}" points="{pts}"/>')
    add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{base}" y2="{base}"/>')
    for d, lab in (
        (0, "1 Sep"),
        (14, "15 Sep"),
        (30, "1 Oct"),
        (44, "15 Oct"),
        (59, "30 Oct"),
    ):
        add(
            f'<text class="tick" x="{tx(d):.1f}" y="{base + 14}" text-anchor="middle">{lab}</text>'
        )
    if p == 0:
        add(
            f'<text class="green" x="{tx(31.5):.1f}" y="{base - 8}" text-anchor="middle">0 failures</text>'
        )
    else:
        add(
            f'<text class="otext" x="{tx(31.5):.1f}" y="{base - 8}" text-anchor="middle">0 processed</text>'
        )
    for d, name, panel in ALERTS:
        if panel == p:
            y = top - 18
            add(f'<path class="mark" d="M{tx(d):.1f},{y + 10} l-5,-9 l10,0 z"/>')
            add(
                f'<text class="mtext" x="{tx(d) + 8:.1f}" y="{y + 8}">{name} fires</text>'
            )
H = 92 + 2 * (PH + 58) - 20
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Failure rate and coverage of the plume watch over 60 days. From 1 to 4 October the failure rate is 0 and coverage is 0. '
    'The failure rate spikes on 15 and 16 October. Alerts fire on coverage on 1 October and on failures on 16 October.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

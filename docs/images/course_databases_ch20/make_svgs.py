# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the range-request figure of databases chapter 20, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch20/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows range-light.svg or range-dark.svg to match the theme. The values are the chapter's
build output: range requests and bytes fetched for one July window over Andalucia.
"""

from __future__ import annotations

import math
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
.atitle {{ font-size: 11px; fill: {muted}; }}
.blocks {{ fill: {physics}; }}
.maps {{ fill: {data}; }}
.lblocks {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
.lmaps {{ font-size: 11px; font-weight: 650; fill: {data}; }}
.lab {{ font-size: 10.5px; fill: {text}; }}
.window {{ stroke: {flag}; stroke-width: 1.6; stroke-dasharray: 6 4; }}
.lwin {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
.file {{ stroke: {muted}; stroke-width: 1.2; stroke-dasharray: 2 3; }}
.pair {{ stroke: {line}; stroke-width: 1.4; fill: none; }}
"""

STEM = "range"
# layout, client cache, range requests, MB fetched
POINTS = [
    ("blocks", "default 50 MB", 7, 32.6),
    ("blocks", "1 MB blocks", 7, 7.5),
    ("blocks", "no cache", 28, 1.2),
    ("maps", "default 50 MB", 8, 36.7),
    ("maps", "1 MB blocks", 25, 25.2),
    ("maps", "no cache", 56, 11.2),
]
WINDOW_MB, FILE_MB = 0.417, 134.9
W, H = 760, 470
X0, X1, Y0, Y1 = 80, 560, 84, 410
XMAX = 60
LO, HI = -1, 3  # 0.1 MB to 1,000 MB


def tx(n):
    return X0 + n / XMAX * (X1 - X0)


def ty(mb):
    return Y1 - (math.log10(mb) - LO) / (HI - LO) * (Y1 - Y0)


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">ONE JULY WINDOW OVER ANDALUC\u00cdA FROM A 135 MB YEARLY FILE IN A BUCKET</text>'
)
add(
    '<text class="title" x="16" y="42">Chunks set the floor on bytes; the cache trades bytes for requests</text>'
)
add(
    '<text class="sub" x="16" y="60">Range requests sent against megabytes fetched, for two chunk layouts and three client caches.</text>'
)
for e in range(LO, HI + 1):
    v = 10**e
    add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{ty(v):.1f}" y2="{ty(v):.1f}"/>')
    lab = f"{v:g} MB" if v < 1000 else "1,000 MB"
    add(
        f'<text class="tick" x="{X0 - 8}" y="{ty(v) + 3.5:.1f}" text-anchor="end">{lab}</text>'
    )
for n in range(0, XMAX + 1, 10):
    add(f'<line class="grid" x1="{tx(n):.1f}" x2="{tx(n):.1f}" y1="{Y0}" y2="{Y1}"/>')
    add(
        f'<text class="tick" x="{tx(n):.1f}" y="{Y1 + 15}" text-anchor="middle">{n}</text>'
    )
add(
    f'<text class="atitle" x="{(X0 + X1) / 2}" y="{Y1 + 34}" text-anchor="middle">range requests</text>'
)
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/>')
add(
    f'<line class="window" x1="{X0}" x2="{X1}" y1="{ty(WINDOW_MB):.1f}" y2="{ty(WINDOW_MB):.1f}"/>'
)
add(
    f'<text class="lwin" x="{X1 - 4}" y="{ty(WINDOW_MB) - 6:.1f}" text-anchor="end">the window itself: 417 kB</text>'
)
add(
    f'<line class="file" x1="{X0}" x2="{X1}" y1="{ty(FILE_MB):.1f}" y2="{ty(FILE_MB):.1f}"/>'
)
add(
    f'<text class="atitle" x="{X1 - 4}" y="{ty(FILE_MB) - 6:.1f}" text-anchor="end">the whole file: 135 MB</text>'
)
for layout in ("blocks", "maps"):
    pts = [p for p in POINTS if p[0] == layout]
    add(
        '<polyline class="pair" points="'
        + " ".join(f"{tx(n):.1f},{ty(mb):.1f}" for _, _, n, mb in pts)
        + '"/>'
    )
OFFS = {
    ("blocks", "default 50 MB"): (10, 14),
    ("blocks", "1 MB blocks"): (10, 4),
    ("blocks", "no cache"): (10, 4),
    ("maps", "default 50 MB"): (10, -8),
    ("maps", "1 MB blocks"): (10, -6),
    ("maps", "no cache"): (-10, -10),
}
for layout, cache, n, mb in POINTS:
    add(f'<circle class="{layout}" cx="{tx(n):.1f}" cy="{ty(mb):.1f}" r="5"/>')
    dx, dy = OFFS[(layout, cache)]
    anchor = "end" if dx < 0 else "start"
    add(
        f'<text class="lab" x="{tx(n) + dx:.1f}" y="{ty(mb) + dy:.1f}" text-anchor="{anchor}">{cache}: {mb:g} MB</text>'
    )
lx = X1 + 24
add(f'<circle class="blocks" cx="{lx + 5}" cy="140" r="5"/>')
add(
    f'<text class="lblocks" x="{lx + 16}" y="144">chunks of 31 d \u00d7 95 \u00d7 130</text>'
)
add(f'<text class="atitle" x="{lx + 16}" y="159">a month by a region</text>')
add(f'<circle class="maps" cx="{lx + 5}" cy="190" r="5"/>')
add(
    f'<text class="lmaps" x="{lx + 16}" y="194">chunks of 1 d \u00d7 380 \u00d7 650</text>'
)
add(f'<text class="atitle" x="{lx + 16}" y="209">one map of Europe a day</text>')
add(f'<text class="atitle" x="{lx}" y="250">Each request pays the round</text>')
add(f'<text class="atitle" x="{lx}" y="265">trip; each byte, the bandwidth.</text>')
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Range requests against megabytes fetched for one window, for two chunk layouts and three client caches.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

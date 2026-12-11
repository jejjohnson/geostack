# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the jitter figure of orchestration chapter 15, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_orchestration_ch15/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows jitter-light.svg or jitter-dark.svg to match the theme. The counts are the chapter's
build output: 200 tasks rate-limited at t = 0, three retries each, 100 ms bins.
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
.muted {{ fill: {muted}; }}
.ptitle {{ font-size: 13px; font-weight: 650; }}
.psub {{ font-size: 11px; fill: {muted}; }}
.axis {{ stroke: {line}; stroke-width: 1.2; }}
.grid {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.tick {{ font-size: 10px; fill: {muted}; }}
.bar0 {{ fill: {flag}; }}
.bar1 {{ fill: {physics}; }}
.note0 {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
.note1 {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
"""

STEM = "jitter"
NO_JITTER = [
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    200,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    200,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    200,
    0,
    0,
    0,
]
FULL_JITTER = [
    22,
    17,
    23,
    17,
    26,
    32,
    27,
    25,
    28,
    31,
    9,
    11,
    14,
    12,
    14,
    10,
    19,
    10,
    17,
    10,
    13,
    11,
    13,
    14,
    7,
    10,
    6,
    5,
    10,
    6,
    6,
    4,
    3,
    9,
    7,
    7,
    7,
    6,
    6,
    3,
    5,
    3,
    8,
    3,
    3,
    5,
    6,
    2,
    4,
    5,
    1,
    6,
    3,
    2,
    6,
    3,
    1,
    1,
    0,
    1,
    2,
    2,
    0,
    1,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
]
W = 780
X0, X1 = 70, 750
BIN = 0.1
T_MAX = 7.5
out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">200 TASKS HIT A RATE LIMIT AT t = 0 · THREE RETRIES EACH</text>'
)
add(
    '<text class="title" x="16" y="42">Backoff moves the stampede; jitter breaks it up</text>'
)
add(
    '<text class="sub" x="16" y="60">Retries per 100 ms window. Backoff waits 1 s, 2 s, 4 s; full jitter draws each wait uniformly between zero and that.</text>'
)


def tx(t):
    return X0 + t / T_MAX * (X1 - X0)


PH = 150
for p, (hist, title, sub, cls, note) in enumerate(
    (
        (
            NO_JITTER,
            "Exponential backoff",
            "wait = 2ᵏ⁻¹ s",
            "bar0",
            "200 retries in one window, three times",
        ),
        (
            FULL_JITTER,
            "Backoff with full jitter",
            "wait ~ U(0, 2ᵏ⁻¹) s",
            "bar1",
            "62 windows used; at most 32 in one",
        ),
    )
):
    top = 84 + p * (PH + 52)
    base = top + PH
    add(f'<text class="ptitle" x="16" y="{top + 4}">{escape(title)}</text>')
    add(f'<text class="psub mono" x="16" y="{top + 20}">{escape(sub)}</text>')
    add(
        f'<text class="note{p}" x="{X1}" y="{top + 4}" text-anchor="end">{escape(note)}</text>'
    )
    for v in (0, 50, 100, 150, 200):
        y = base - v / 200 * (PH - 30)
        add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{y}" y2="{y}"/>')
        add(
            f'<text class="tick" x="{X0 - 8}" y="{y + 3.5}" text-anchor="end">{v}</text>'
        )
    bw = (X1 - X0) / (T_MAX / BIN)
    for i, n in enumerate(hist):
        if n:
            h = n / 200 * (PH - 30)
            add(
                f'<rect class="{cls}" x="{tx(i * BIN) + 0.5:.1f}" y="{base - h:.1f}" width="{max(bw - 1, 1.5):.1f}" height="{h:.1f}"/>'
            )
    add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{base}" y2="{base}"/>')
    for s in range(0, 8):
        add(
            f'<text class="tick" x="{tx(s)}" y="{base + 14}" text-anchor="middle">{s} s</text>'
        )
H = 84 + 2 * (PH + 52) - 10
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Retries per 100 ms window for 200 tasks rate-limited at time zero. With exponential backoff, three spikes of 200 at 1, 3 and 7 seconds. '
    'With full jitter, the retries spread over 62 windows, at most 32 in one.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

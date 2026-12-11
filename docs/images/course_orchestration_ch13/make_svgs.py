# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the reruns figure of orchestration chapter 13, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_orchestration_ch13/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows reruns-light.svg or reruns-dark.svg to match the theme. The counts are the chapter's
build output (73 scenes, four cached steps).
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
.colh {{ font-size: 11.5px; font-weight: 650; }}
.rowh {{ font-size: 12px; font-weight: 650; }}
.rows {{ font-size: 10.5px; fill: {muted}; }}
.hit {{ fill: {surface}; stroke: {line}; stroke-width: 1.1; }}
.miss {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.2; }}
.all {{ fill: {describe}; }}
.stale {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.3; stroke-dasharray: 4 2; }}
.nt {{ font-size: 13px; font-weight: 700; }}
.nt-hit {{ fill: {muted}; font-weight: 500; }} .nt-miss {{ fill: {describe}; }} .nt-all {{ fill: {surface}; }} .nt-stale {{ fill: {flag}; }}
.ok {{ font-size: 11.5px; font-weight: 650; fill: {physics}; }}
.bad {{ font-size: 11.5px; font-weight: 650; fill: {flag}; }}
.arrow {{ stroke: {muted}; stroke-width: 1.2; fill: none; }}
.ah {{ fill: {muted}; }}
.legend {{ font-size: 10.5px; fill: {muted}; }}
"""

STEM = "reruns"
STEPS = ["cloud mask", "background stats", "matched filter", "threshold"]
ROWS = [
    ("Run again", "fresh instances, same store", [0, 0, 0, 0], None, "all 292 hits"),
    ("τ 0.05 → 0.04", "threshold parameter", [0, 0, 0, 73], None, "correct"),
    (
        "Cloud 0.4 → 0.5",
        "keyed on the input's bytes",
        [73, 48, 48, 48],
        None,
        "correct; 25 clear scenes cut off",
    ),
    ("A new scene", "the 74th of the year", [1, 1, 1, 1], None, "correct"),
    (
        "Cloud 0.4 → 0.5",
        "keyed by scene id",
        [73, 0, 0, 0],
        [False, True, True, True],
        "48 of 73 stale",
    ),
]
W = 780
X0, CW, CH, GAP = 196, 92, 40, 8
out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">THE BASIN STUDY · 73 SCENES · FOUR CACHED STEPS</text>'
)
add('<text class="title" x="16" y="42">What reran, step by step</text>')
add(
    '<text class="sub" x="16" y="60">Calls that missed the cache, of 73 per step; a change reruns its own step and what is downstream of an output it changed.</text>'
)
top = 96
for j, s in enumerate(STEPS):
    x = X0 + j * (CW + GAP)
    add(
        f'<text class="colh" x="{x + CW / 2}" y="{top - 12}" text-anchor="middle">{escape(s)}</text>'
    )
for i, (name, sub, counts, stale, verdict) in enumerate(ROWS):
    y = top + i * (CH + 12)
    add(f'<text class="rowh" x="16" y="{y + 17}">{escape(name)}</text>')
    add(f'<text class="rows" x="16" y="{y + 32}">{escape(sub)}</text>')
    for j, n in enumerate(counts):
        x = X0 + j * (CW + GAP)
        if stale and stale[j]:
            cls, tcls, lab = "stale", "nt-stale", "0 · stale"
        elif n == 0:
            cls, tcls, lab = "hit", "nt-hit", "0"
        elif n == 73:
            cls, tcls, lab = "all", "nt-all", "73"
        else:
            cls, tcls, lab = "miss", "nt-miss", str(n)
        add(f'<rect class="{cls}" x="{x}" y="{y}" width="{CW}" height="{CH}" rx="6"/>')
        add(
            f'<text class="nt {tcls}" x="{x + CW / 2}" y="{y + 25}" text-anchor="middle">{lab}</text>'
        )
    vx = X0 + 4 * (CW + GAP) + 6
    cls = "bad" if stale else "ok"
    mark = "✕ " if stale else "✓ "
    words = verdict.split("; ")
    add(
        f'<text class="{cls}" x="{vx}" y="{y + (17 if len(words) > 1 else 25)}">{mark}{escape(words[0])}</text>'
    )
    if len(words) > 1:
        add(
            f'<text class="legend" x="{vx + 14}" y="{y + 32}">{escape(words[1])}</text>'
        )
H = top + len(ROWS) * (CH + 12) + 28
ly = H - 18
for k, (cls, lab) in enumerate(
    (
        ("all", "every call reran"),
        ("miss", "some reran"),
        ("hit", "all hits"),
        ("stale", "hit, but the answer is old"),
    )
):
    lx = 16 + k * 150
    add(f'<rect class="{cls}" x="{lx}" y="{ly - 10}" width="18" height="12" rx="3"/>')
    add(f'<text class="legend" x="{lx + 24}" y="{ly}">{lab}</text>')
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="What reran for five changes to 73 scenes across four cached steps. Run again: 0 everywhere. Threshold change: only the threshold, 73. '
    'Cloud change keyed on bytes: 73, 48, 48, 48, correct. New scene: 1 each. Cloud change keyed by scene id: 73 then hits, 48 stale results.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

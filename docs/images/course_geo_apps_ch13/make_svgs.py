# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the timeline figure of geo-apps chapter 13, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_geo_apps_ch13/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows timeline-light.svg or timeline-dark.svg to match the theme. The outcomes are the
chapter's build output (one detection, two validators, 10:05 and 10:07).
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
.ptitle {{ font-size: 13.5px; font-weight: 650; }}
.psub {{ font-size: 11px; fill: {muted}; }}
.panel {{ fill: none; stroke: {line}; stroke-width: 1.2; }}
.lane {{ stroke: {line}; stroke-width: 1.5; }}
.who {{ font-size: 12px; font-weight: 650; }}
.who-l {{ fill: {describe}; }} .who-t {{ fill: {fit}; }} .who-r {{ fill: {data}; }}
.tick {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.tlab {{ font-size: 10px; fill: {muted}; }}
.seg-pred {{ fill: {data_band}; stroke: {data}; stroke-width: 1.1; }}
.seg-good {{ fill: {physics_band}; stroke: {physics}; stroke-width: 1.3; }}
.seg-bad {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.3; }}
.segt {{ font-size: 11px; font-weight: 650; }}
.segt-pred {{ fill: {data}; }} .segt-good {{ fill: {physics}; }} .segt-bad {{ fill: {flag}; }}
.dot-l {{ fill: {describe}; }} .dot-t {{ fill: {fit}; }}
.m-l {{ stroke: {describe}; stroke-width: 1.5; fill: none; }}
.m-t {{ stroke: {fit}; stroke-width: 1.5; fill: none; }}
.m-x {{ stroke: {flag}; stroke-width: 1.5; fill: none; stroke-dasharray: 4 3; }}
.h-l {{ fill: {describe}; }} .h-t {{ fill: {fit}; }} .h-x {{ fill: {flag}; }}
.lab {{ font-size: 10.5px; }}
.lab-l {{ fill: {describe}; }} .lab-t {{ fill: {fit}; }} .lab-x {{ fill: {flag}; font-weight: 650; }}
.alert {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.1; }}
.alertt {{ font-size: 10px; font-weight: 650; fill: {flag}; }}
.foot {{ font-size: 11px; fill: {muted}; }}
.footbad {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
.footgood {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
"""

W = 780
X0, X1 = 150, 730


def tx(minutes):
    return X0 + minutes / 8 * (X1 - X0)


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">DETECTION 4129 · 5 DECEMBER 2026 · TIME RUNS RIGHT</text>'
)
add(
    '<text class="title" x="16" y="42">Two validators, one plume, two minutes apart</text>'
)
add(
    '<text class="sub" x="16" y="60">Lucía confirms at 10:05; Tom, who opened it at 10:00 and never saw her verdict, rejects at 10:07.</text>'
)


def arrow(x, y1, y2, cls):
    add(f'<path class="m-{cls}" d="M{x},{y1} L{x},{y2}"/>')
    d = 1 if y2 > y1 else -1
    add(f'<path class="h-{cls}" d="M{x},{y2} l-4,{-d * 7} l8,0 z"/>')


PH = 274
for p, (title, sub) in enumerate(
    (
        ("Last write wins", "the old review app writes the status"),
        ("A guarded write", "geoapps: WHERE status = 'predicted', and labels are rows"),
    )
):
    top = 78 + p * (PH + 14)
    add(
        f'<rect class="panel" x="16" y="{top}" width="{W - 32}" height="{PH}" rx="10"/>'
    )
    add(f'<text class="ptitle" x="30" y="{top + 24}">{escape(title)}</text>')
    add(f'<text class="psub" x="30" y="{top + 40}">{escape(sub)}</text>')
    yl, yr, yt = top + 96, top + 146, top + 196
    for m in range(0, 9):
        x = tx(m)
        add(f'<line class="tick" x1="{x}" x2="{x}" y1="{top + 72}" y2="{yt + 14}"/>')
        if m in (0, 5, 7, 8) or m % 2 == 0:
            add(
                f'<text class="tlab" x="{x}" y="{top + 66}" text-anchor="middle">10:0{m}</text>'
            )
    for y, cls, name in ((yl, "l", "Lucía"), (yr, "r", "detection"), (yt, "t", "Tom")):
        add(f'<text class="who who-{cls}" x="30" y="{y + 4}">{name}</text>')
        if cls != "r":
            add(f'<line class="lane" x1="{X0}" x2="{X1}" y1="{y}" y2="{y}"/>')
    # opens at 10:00
    for y, cls in ((yl, "l"), (yt, "t")):
        add(f'<circle class="dot-{cls}" cx="{tx(0)}" cy="{y}" r="4.5"/>')
    add(
        f'<text class="lab lab-l" x="{tx(0) + 9}" y="{yl - 8}">opens it, sees predicted</text>'
    )
    add(
        f'<text class="lab lab-t" x="{tx(0) + 9}" y="{yt + 18}">opens it, sees predicted</text>'
    )
    # row segments
    segs = [(0, 5, "pred", "predicted")]
    if p == 0:
        segs += [(5, 7, "good", "validated"), (7, 8, "bad", "rejected")]
    else:
        segs += [(5, 8, "good", "validated")]
    for a, b, cls, lab in segs:
        add(
            f'<rect class="seg-{cls}" x="{tx(a)}" y="{yr - 12}" width="{tx(b) - tx(a)}" height="24" rx="5"/>'
        )
        add(
            f'<text class="segt segt-{cls}" x="{(tx(a) + tx(b)) / 2}" y="{yr + 4}" text-anchor="middle">{lab}</text>'
        )
    # Lucía confirms at 10:05
    x5 = tx(5)
    add(f'<circle class="dot-l" cx="{x5}" cy="{yl}" r="4.5"/>')
    arrow(x5, yl + 5, yr - 14, "l")
    add(
        f'<text class="lab lab-l" x="{x5 - 8}" y="{yl - 8}" text-anchor="end">confirm</text>'
    )
    add(
        f'<rect class="alert" x="{x5 + 8}" y="{yl - 20}" width="74" height="18" rx="4"/>'
    )
    add(
        f'<text class="alertt" x="{x5 + 45}" y="{yl - 7.5}" text-anchor="middle">alert sent</text>'
    )
    if p == 1:
        add(
            f'<text class="mono lab-l" x="{x5 + 8}" y="{yl + 17}">+ label: confirm, kc|7f3a</text>'
        )
    # Tom at 10:07
    x7 = tx(7)
    add(f'<circle class="dot-t" cx="{x7}" cy="{yt}" r="4.5"/>')
    if p == 0:
        arrow(x7, yt - 5, yr + 14, "t")
        add(
            f'<text class="lab lab-t" x="{x7 - 8}" y="{yt + 18}" text-anchor="end">reject</text>'
        )
        add(
            f'<text class="footbad" x="30" y="{top + PH - 14}">The row says rejected, the alert says confirmed, and no row records that Lucía confirmed it.</text>'
        )
    else:
        add(f'<path class="m-x" d="M{x7 - 5},{yt - 5} L{x7 - 5},{yr + 30}"/>')
        add(
            f'<text class="lab lab-x" x="{x7 - 5}" y="{yr + 27}" text-anchor="middle">✕</text>'
        )
        arrow(x7 + 7, yr + 14, yt - 5, "t")
        add(
            f'<text class="lab lab-t" x="{x7 - 14}" y="{yt + 18}" text-anchor="end">reject → 0 rows updated</text>'
        )
        add(
            f'<text class="lab lab-x" x="{x7 + 14}" y="{yt + 34}" text-anchor="end">409: already validated, by kc|7f3a at 10:05</text>'
        )
        add(
            f'<text class="footgood" x="30" y="{top + PH - 14}">One label, the status Lucía set, and Tom sees her verdict before he decides anything.</text>'
        )
H = 78 + 2 * PH + 14 + 16
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Two timelines from 10:00 to 10:08 for detection 4129. Top, last write wins: Lucía confirms at 10:05 and an alert is sent, '
    "Tom rejects at 10:07 and the row ends rejected with no record of the confirmation. Bottom, a guarded write: Lucía confirms at 10:05, "
    "adding a label and validating the row; Tom's reject at 10:07 updates 0 rows and gets a 409 naming her verdict.\">"
)
here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"timeline-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the heatwave-events figure of databases chapter 8, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch8/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows events-light.svg or events-dark.svg to match the theme. The hot runs are the
chapter's illustrative data, the same list its build loads.
"""

from __future__ import annotations

import datetime as dt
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
        flag="#b4442f",
        cool="#e8ecee",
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
        flag="#e07a62",
        cool="#222c32",
    ),
}
STYLE = """
text {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; fill: {text}; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.st {{ font-size: 13px; font-weight: 650; }}
.stsub {{ font-size: 10.5px; fill: {muted}; }}
.day {{ fill: {cool}; }}
.hot {{ fill: {data}; }}
.lane {{ font-size: 10px; font-weight: 600; letter-spacing: 0.05em; fill: {muted}; }}
.ev1 {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.2; }}
.ev2 {{ fill: {fit_band}; stroke: {fit}; stroke-width: 1.2; }}
.dropped {{ fill: none; stroke: {describe}; stroke-width: 1.2; stroke-dasharray: 3 2; }}
.evtext {{ font-size: 9.5px; font-weight: 700; }}
.ev1text {{ fill: {describe}; }}
.ev2text {{ fill: {fit}; }}
.rej {{ stroke: {flag}; stroke-width: 1.8; }}
.rejtext {{ font-size: 10px; font-weight: 700; fill: {flag}; }}
.month {{ font-size: 10.5px; fill: {muted}; }}
.monthline {{ stroke: {line}; stroke-width: 1; }}
.legend {{ font-size: 11px; fill: {muted}; }}
"""

STATIONS = [
    ("8416Y", "Valencia", 34.0),
    ("3195", "Madrid, Retiro", 36.5),
    ("5783", "Sevilla, San Pablo", 40.0),
]
RUNS = [
    ("8416Y", "2022-06-12", 2),
    ("8416Y", "2022-07-10", 5),
    ("8416Y", "2022-07-24", 3),
    ("8416Y", "2022-08-13", 4),
    ("8416Y", "2022-08-25", 2),
    ("3195", "2022-06-14", 4),
    ("3195", "2022-07-09", 9),
    ("3195", "2022-07-30", 2),
    ("3195", "2022-08-10", 3),
    ("5783", "2022-06-13", 6),
    ("5783", "2022-07-08", 3),
    ("5783", "2022-07-21", 4),
    ("5783", "2022-08-02", 3),
    ("5783", "2022-08-19", 5),
]
REJECTED = ("5783", "2022-06-13")
DAY0 = dt.date(2022, 6, 1)
NDAYS = 92

W = 780
X0, CW = 150, 6.6  # first cell's x and the width per day
out: list[str] = []
add = out.append


def x_of(day: dt.date) -> float:
    return X0 + (day - DAY0).days * CW


BLOCK = 96
H = 92 + len(STATIONS) * BLOCK + 40
add(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Summer 2022 at three stations, one cell per day, hot days filled. Under each station, the events of definition v1 '
    "(at least two hot days) and v2 (at least three): v1 finds 14 events and v2 finds 11; the three two-day runs v1 counted are dashed "
    "under v2, and Sevilla's June event is rejected by an analyst as a sensor fault.\">"
)
add(
    '<text class="kicker" x="16" y="22">GAPS AND ISLANDS · ONE CELL PER DAY, JUNE TO AUGUST 2022</text>'
)
add(
    '<text class="title" x="16" y="42">Hot days, and the events two definitions make of them</text>'
)
add(
    '<text class="sub" x="16" y="60">A hot day is above the station\'s 95th percentile; an event is a run of hot days at least as long as the definition asks.</text>'
)

# months
top = 76
for m, name in ((6, "June"), (7, "July"), (8, "August")):
    x = x_of(dt.date(2022, m, 1))
    add(f'<line class="monthline" x1="{x - 1}" x2="{x - 1}" y1="{top}" y2="{H - 46}"/>')
    add(f'<text class="month" x="{x + 2}" y="{top + 10}">{name}</text>')

hot = {
    (s, dt.date.fromisoformat(d) + dt.timedelta(k))
    for s, d, n in RUNS
    for k in range(n)
}
for i, (code, name, p95) in enumerate(STATIONS):
    y = top + 22 + i * BLOCK
    add(f'<text class="st" x="16" y="{y + 11}">{escape(name)}</text>')
    add(f'<text class="stsub" x="16" y="{y + 25}">{code} · p₉₅ {p95:.1f} °C</text>')
    for k in range(NDAYS):
        d = DAY0 + dt.timedelta(k)
        cls = "hot" if (code, d) in hot else "day"
        add(
            f'<rect class="{cls}" x="{x_of(d):.1f}" y="{y}" width="{CW - 1.2:.1f}" height="16" rx="1.2"/>'
        )
    # lanes
    for j, (lane, min_days) in enumerate((("v1 · ≥ 2 days", 2), ("v2 · ≥ 3 days", 3))):
        ly = y + 26 + j * 22
        add(
            f'<text class="lane" x="{X0 - 8}" y="{ly + 11}" text-anchor="end">{lane}</text>'
        )
        for s, d0, n in RUNS:
            if s != code:
                continue
            start = dt.date.fromisoformat(d0)
            xa, xb = x_of(start), x_of(start + dt.timedelta(n)) - 1.2
            if n < min_days:
                add(
                    f'<rect class="dropped" x="{xa:.1f}" y="{ly + 1}" width="{xb - xa:.1f}" height="14" rx="3"/>'
                )
                continue
            cls = "ev1" if min_days == 2 else "ev2"
            add(
                f'<rect class="{cls}" x="{xa:.1f}" y="{ly + 1}" width="{xb - xa:.1f}" height="14" rx="3"/>'
            )
            add(
                f'<text class="evtext {cls}text" x="{(xa + xb) / 2:.1f}" y="{ly + 11.5}" text-anchor="middle">{n}</text>'
            )
            if min_days == 3 and (s, d0) == REJECTED:
                add(
                    f'<line class="rej" x1="{xa - 2:.1f}" x2="{xb + 2:.1f}" y1="{ly + 15}" y2="{ly + 1}"/>'
                )
                add(
                    f'<text class="rejtext" x="{xb + 6:.1f}" y="{ly + 11.5}">rejected: sensor fault</text>'
                )

# legend
ly = H - 22
add(
    f'<rect class="hot" x="16" y="{ly - 9}" width="10" height="12" rx="1.2"/><text class="legend" x="31" y="{ly + 1}">hot day</text>'
)
add(
    f'<rect class="ev1" x="96" y="{ly - 10}" width="22" height="14" rx="3"/><text class="legend" x="124" y="{ly + 1}">event, v1 (number: days)</text>'
)
add(
    f'<rect class="ev2" x="290" y="{ly - 10}" width="22" height="14" rx="3"/><text class="legend" x="318" y="{ly + 1}">event, v2</text>'
)
add(
    f'<rect class="dropped" x="396" y="{ly - 10}" width="22" height="14" rx="3"/><text class="legend" x="424" y="{ly + 1}">a v1 event too short for v2</text>'
)
add(f'<text class="legend" x="610" y="{ly + 1}">v1: 14 events · v2: 11</text>')
add("</svg>")

body = "\n".join(out[1:])
here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"events-{name}.svg").write_text(out[0] + "\n" + style + "\n" + body + "\n")

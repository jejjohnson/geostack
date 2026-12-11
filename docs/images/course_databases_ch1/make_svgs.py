# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the joins figure of databases chapter 1, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch1/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows joins-light.svg or joins-dark.svg to match the theme. The rows are a small
illustration of the joins the chapter runs on 9.5 million rows.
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
.ptitle {{ font-size: 12.5px; font-weight: 650; }}
.psub {{ font-size: 10.5px; fill: {muted}; }}
.cell {{ fill: {surface}; stroke: {line}; stroke-width: 1; }}
.hdr {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1; }}
.null {{ fill: {surface}; stroke: {line}; stroke-width: 1; stroke-dasharray: 3 2; }}
.dup {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.2; }}
.ct {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; }}
.ht {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; font-weight: 700; fill: {describe}; }}
.nt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; fill: {muted}; font-style: italic; }}
.dt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; fill: {flag}; font-weight: 700; }}
.count {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
.countbad {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
"""

STEM = "joins"
W = 780
out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">STATIONS S AND THEIR AUGUST ROWS A · FOUR JOINS AND A FAN-OUT</text>'
)
add('<text class="title" x="16" y="42">What each join returns, row by row</text>')
add(
    '<text class="sub" x="16" y="60">S: S001, S017, S233 · A: two August rows for S001, none for S017 or S233.</text>'
)
CW = 72


def table(x, y, cols, rows, title, sub, count, bad=False):
    add(f'<text class="ptitle" x="{x}" y="{y}">{escape(title)}</text>')
    add(f'<text class="psub" x="{x}" y="{y + 15}">{escape(sub)}</text>')
    y0 = y + 24
    for j, c in enumerate(cols):
        add(f'<rect class="hdr" x="{x + j * CW}" y="{y0}" width="{CW}" height="20"/>')
        add(f'<text class="ht" x="{x + j * CW + 6}" y="{y0 + 14}">{escape(c)}</text>')
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            cls, tcls = ("cell", "ct")
            if v is None:
                cls, tcls, v = "null", "nt", "NULL"
            elif isinstance(v, str) and v.startswith("!"):
                cls, tcls, v = "dup", "dt", v[1:]
            add(
                f'<rect class="{cls}" x="{x + j * CW}" y="{y0 + 20 + i * 20}" width="{CW}" height="20"/>'
            )
            add(
                f'<text class="{tcls}" x="{x + j * CW + 6}" y="{y0 + 34 + i * 20}">{escape(v)}</text>'
            )
    add(
        f'<text class="{"countbad" if bad else "count"}" x="{x}" y="{y0 + 40 + len(rows) * 20}">{escape(count)}</text>'
    )


table(
    16,
    88,
    ["station", "date"],
    [["S001", "08-03"], ["S001", "08-21"]],
    "Inner join  S ⋈ A",
    "one row per match",
    "2 rows",
)
table(
    176,
    88,
    ["station", "date"],
    [["S001", "08-03"], ["S001", "08-21"], ["S017", None], ["S233", None]],
    "Left join  S ⟕ A",
    "all stations; NULL if none",
    "4 rows",
)
table(
    336,
    88,
    ["station"],
    [["S001"]],
    "Semi-join  S ⋉ A",
    "matched, each once",
    "1 row",
)
table(
    456,
    88,
    ["station"],
    [["S017"], ["S233"]],
    "Anti-join  S ▷ A",
    "stations with no match",
    "2 rows: the silent ones",
)
table(
    16,
    268,
    ["province", "region"],
    [
        ["Sevilla", "Andalucía"],
        ["!Valencia", "!C. Valenc."],
        ["!Valencia", "!Comunitat"],
    ],
    "A lookup with a key twice",
    "the region table after a renaming",
    "Valencia appears twice",
    True,
)
table(
    200,
    268,
    ["station", "province", "region"],
    [
        ["S002", "Valencia", "C. Valenc."],
        ["S002", "Valencia", "Comunitat"],
        ["S009", "Sevilla", "Andalucía"],
    ],
    "Stations ⋈ lookup",
    "every Valencia row comes out twice",
    "2022 station-days: 280,260 → 306,531",
    True,
)
H = 268 + 24 + 20 + 3 * 20 + 54
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Inner, left, semi and anti joins of three stations with their August rows, and a lookup table with Valencia twice whose join doubles every Valencia row.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

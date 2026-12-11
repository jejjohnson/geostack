# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the pruning figure of databases chapter 22, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch22/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows prune-light.svg or prune-dark.svg to match the theme. The values are the chapter's
build output: files opened, requests and bytes for three ways of reading the table.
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
.q {{ font-size: 12px; font-weight: 650; }}
.code {{ font-size: 10.5px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; fill: {muted}; }}
.skip {{ fill: {surface}; stroke: {line}; stroke-width: 1.2; }}
.foot {{ fill: {data_band}; stroke: {data}; stroke-width: 1.2; }}
.read {{ fill: {physics}; stroke: {physics}; stroke-width: 1.2; }}
.tiny {{ fill: {flag_band}; stroke: {flag}; stroke-width: 0.6; }}
.yr {{ font-size: 9px; fill: {muted}; }}
.good {{ font-size: 11.5px; font-weight: 650; fill: {physics}; }}
.meh {{ font-size: 11.5px; font-weight: 650; fill: {data}; }}
.bad {{ font-size: 11.5px; font-weight: 650; fill: {flag}; }}
.note {{ font-size: 11px; fill: {muted}; }}
.rule {{ stroke: {line}; stroke-width: 1; }}
"""

STEM = "prune"
W, H = 900, 520
YEARS = list(range(1991, 2025))
BW, GAP, X0 = 20, 4, 40

out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">9,935,200 READINGS AS 34 YEARLY GEOPARQUET FILES (15 MB) IN A BUCKET</text>'
)
add(
    '<text class="title" x="16" y="42">A query that names the partition opens one file; small files multiply everything</text>'
)
add(
    '<text class="sub" x="16" y="60">Each box is a file. Filled: data fetched; outlined in amber: only its footer read; empty: never opened.</text>'
)


def row(y, kinds):
    for i, (yr, k) in enumerate(zip(YEARS, kinds, strict=True)):
        x = X0 + i * (BW + GAP)
        add(f'<rect class="{k}" x="{x}" y="{y}" width="{BW}" height="30" rx="2"/>')
        if yr % 5 == 0 or yr in (1991, 2022):
            add(
                f'<text class="yr" x="{x + BW / 2}" y="{y + 44}" text-anchor="middle">{yr}</text>'
            )


y = 92
add(
    f'<text class="q" x="{X0}" y="{y}">Summer 2022, filtered on the partition column</text>'
)
add(
    f'<text class="code" x="{X0}" y="{y + 16}">WHERE year = 2022 AND date BETWEEN \'2022-06-01\' AND \'2022-08-31\'</text>'
)
row(y + 26, ["read" if yr == 2022 else "skip" for yr in YEARS])
add(
    f'<text class="good" x="{X0}" y="{y + 92}">1 of 34 files opened · 2 range requests · 0.5 MB · 0.04 s</text>'
)

y = 222
add(f'<text class="q" x="{X0}" y="{y}">The same summer, filtered on date only</text>')
add(
    f'<text class="code" x="{X0}" y="{y + 16}">WHERE date BETWEEN \'2022-06-01\' AND \'2022-08-31\'</text>'
)
row(y + 26, ["read" if yr == 2022 else "foot" for yr in YEARS])
add(
    f'<text class="meh" x="{X0}" y="{y + 92}">34 of 34 files opened for their statistics · 34 range requests · 2.6 MB · 0.30 s</text>'
)

y = 352
add(f'<text class="q" x="{X0}" y="{y}">The year 2022 written as 365 daily files</text>')
add(
    f'<text class="code" x="{X0}" y="{y + 16}">tmax_daily/date=2022-01-01/part-0.parquet … date=2022-12-31/…</text>'
)
for d in range(365):
    x = X0 + (d % 73) * 11
    yy = y + 26 + (d // 73) * 8
    add(f'<rect class="tiny" x="{x}" y="{yy}" width="9" height="6" rx="1"/>')
add(
    f'<text class="bad" x="{X0}" y="{y + 92}">370 LIST to discover · 365 GET to read · 2.7 MB · 3.4 s</text>'
)
add(
    f'<text class="note" x="{X0}" y="{y + 110}">against 1 GET and 0.02 s for the same year read from its one yearly file</text>'
)
add(f'<line class="rule" x1="{X0}" x2="{W - 24}" y1="{H - 34}" y2="{H - 34}"/>')
add(
    f'<text class="note" x="{X0}" y="{H - 14}">Local S3 API on the build machine: request counts and bytes are exact; a cloud region adds tens of milliseconds per request.</text>'
)
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Thirty-four yearly files and what three ways of reading the table open, with requests and bytes.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

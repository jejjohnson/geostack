# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the commits figure of databases chapter 21, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch21/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows commits-light.svg or commits-dark.svg to match the theme. The values are the
chapter's build output: a July reprocessing (+0.8 degC) on plain Zarr and on Icechunk.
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
.head {{ font-size: 11px; font-weight: 650; fill: {muted}; letter-spacing: 0.04em; }}
.old {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.2; }}
.new {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.4; }}
.cl {{ font-size: 10.5px; fill: {text}; }}
.step {{ font-size: 10.5px; font-weight: 650; fill: {muted}; }}
.reader {{ fill: none; stroke: {flag}; stroke-width: 2; stroke-dasharray: 5 3; }}
.lread {{ font-size: 11px; font-weight: 650; fill: {flag}; }}
.note {{ font-size: 11px; fill: {muted}; }}
.snap {{ fill: {surface}; stroke: {describe}; stroke-width: 1.6; }}
.snapnew {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.8; }}
.edge {{ stroke: {describe}; stroke-width: 1.4; }}
.lab {{ font-size: 10px; fill: {muted}; }}
.tag {{ fill: {physics_band}; stroke: {physics}; stroke-width: 1.4; }}
.ltag {{ font-size: 10.5px; font-weight: 650; fill: {physics}; }}
.branch {{ fill: {describe}; }}
.lbranch {{ font-size: 10.5px; font-weight: 650; fill: {surface}; }}
.session {{ fill: none; stroke: {flag}; stroke-width: 1.4; stroke-dasharray: 4 3; }}
.lsess {{ font-size: 10.5px; fill: {flag}; }}
.good {{ font-size: 11px; font-weight: 650; fill: {physics}; }}
.rule {{ stroke: {line}; stroke-width: 1; }}
"""

STEM = "commits"
W, H = 900, 560

out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">ERA5-LAND-LIKE TMAX, 2022 · JULY REPROCESSED BY +0.8 °C</text>'
)
add(
    '<text class="title" x="16" y="42">Plain Zarr changes in place; Icechunk writes new chunks and moves one pointer</text>'
)
add(
    '<text class="sub" x="16" y="60">The chunks of July, drawn as a northern and a southern pair, and what a reader sees at each moment.</text>'
)

# --- plain Zarr: three moments
add('<text class="head" x="24" y="92">PLAIN ZARR</text>')
moments = [
    ("before", (False, False)),
    ("writer halfway", (True, False)),
    ("after", (True, True)),
]
for k, (lab, (north, south)) in enumerate(moments):
    x0 = 60 + k * 270
    add(f'<text class="step" x="{x0}" y="114">{lab}</text>')
    for r, (row, new) in enumerate((("north", north), ("south", south))):
        for c in range(2):
            add(
                f'<rect class="{"new" if new else "old"}" x="{x0 + c * 62}" y="{124 + r * 40}" width="58" height="36" rx="3"/>'
            )
        add(
            f'<text class="cl" x="{x0 + 132}" y="{147 + r * 40}">{row} {"+0.8" if new else "+0.0"}</text>'
        )
    if k == 1:
        add(
            f'<rect class="reader" x="{x0 - 8}" y="104" width="214" height="112" rx="6"/>'
        )
add(
    '<text class="lread" x="306" y="234">a reader here sees a seam along 40° N: July mean +0.40</text>'
)
add('<line class="rule" x1="24" x2="876" y1="256" y2="256"/>')

# --- Icechunk
add('<text class="head" x="24" y="284">ICECHUNK</text>')
months = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
y = 340
xs = [60 + i * 50 for i in range(12)]
add(f'<line class="edge" x1="{xs[0]}" x2="{xs[-1] + 110}" y1="{y}" y2="{y}"/>')
for x, m in zip(xs, months, strict=True):
    add(f'<circle class="snap" cx="{x}" cy="{y}" r="11"/>')
    add(f'<text class="lab" x="{x}" y="{y + 3.5}" text-anchor="middle">{m}</text>')
add(f'<text class="lab" x="{xs[0]}" y="{y + 30}">twelve monthly commits on main</text>')
# tag on December
add(
    f'<rect class="tag" x="{xs[-1] - 62}" y="{y - 52}" width="124" height="22" rx="11"/>'
)
add(
    f'<text class="ltag" x="{xs[-1]}" y="{y - 37}" text-anchor="middle">v2022-as-released</text>'
)
add(f'<line class="edge" x1="{xs[-1]}" x2="{xs[-1]}" y1="{y - 30}" y2="{y - 11}"/>')
# reprocessing commit
xr_ = xs[-1] + 110
add(f'<circle class="snapnew" cx="{xr_}" cy="{y}" r="13"/>')
add(f'<text class="lab" x="{xr_}" y="{y + 3.5}" text-anchor="middle">Jul*</text>')
add(
    f'<rect class="session" x="{xr_ - 100}" y="{y + 22}" width="184" height="58" rx="6"/>'
)
add(f'<text class="lsess" x="{xr_ - 90}" y="{y + 40}">session: write July</text>')
add(f'<text class="lsess" x="{xr_ - 90}" y="{y + 56}">writer sees +0.80</text>')
add(f'<text class="lsess" x="{xr_ - 90}" y="{y + 72}">commit = one new snapshot</text>')
add(
    f'<rect class="branch" x="{xr_ - 22}" y="{y - 52}" width="44" height="22" rx="11"/>'
)
add(f'<text class="lbranch" x="{xr_}" y="{y - 37}" text-anchor="middle">main</text>')
add(f'<line class="edge" x1="{xr_}" x2="{xr_}" y1="{y - 30}" y2="{y - 13}"/>')
# readers
ry = 460
add(
    f'<text class="good" x="60" y="{ry}">reader on main during the session: +0.00 (nothing visible until commit)</text>'
)
add(
    f'<text class="good" x="60" y="{ry + 20}">reader on main after the commit: +0.80 everywhere</text>'
)
add(
    f'<text class="good" x="60" y="{ry + 40}">reader on the tag v2022-as-released: +0.00, as cited before the reprocessing</text>'
)
add(
    f'<text class="note" x="60" y="{ry + 70}">Old chunks stay until their snapshots are expired; the tag is never expired.</text>'
)
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="A July reprocessing on plain Zarr, with a reader seeing half the chunks updated, and on Icechunk, with monthly commits, a tag, a session and one new snapshot.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

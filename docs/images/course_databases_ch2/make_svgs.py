# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the entity-relationship star of databases chapter 2, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch2/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows er_star-light.svg or er_star-dark.svg to match the theme (.gs-only-light, .gs-only-dark).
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
        fit="#74569f",
        fit_band="#ece6f4",
        data="#9c6318",
        data_band="#f3e8d6",
    ),
    "dark": dict(
        text="#e3eaee",
        muted="#94a4ac",
        line="#2a363d",
        surface="#172026",
        describe="#7ea2b9",
        describe_band="#19252d",
        fit="#ae92d9",
        fit_band="#231d2e",
        data="#d79f50",
        data_band="#2f2618",
    ),
}
STYLE = """
text {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
.gs-co-er-body {{ fill: {surface}; stroke: {line}; stroke-width: 1.4; }}
.gs-co-er-dim .gs-co-er-head {{ fill: {describe_band}; }}
.gs-co-er-fact .gs-co-er-body {{ stroke: {data}; stroke-width: 2; }}
.gs-co-er-fact .gs-co-er-head {{ fill: {data_band}; }}
.gs-co-er-planned .gs-co-er-body {{ stroke: {muted}; stroke-dasharray: 5 4; fill: none; }}
.gs-co-er-planned .gs-co-er-head {{ fill: none; }}
.gs-co-er-planned text {{ opacity: 0.75; }}
.gs-co-er-name {{ font-size: 15px; font-weight: 650; fill: {text}; }}
.gs-co-er-tag {{ font-size: 9.5px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.gs-co-er-fact .gs-co-er-tag {{ fill: {data}; }}
.gs-co-er-col {{ font-size: 12px; fill: {text}; }}
.gs-co-er-colkey {{ font-weight: 700; }}
.gs-co-er-type {{ font-size: 10.5px; fill: {muted}; }}
.gs-co-er-rule {{ stroke: {line}; stroke-width: 1; }}
.gs-co-er-badgetext {{ font-size: 9px; font-weight: 700; letter-spacing: 0.04em; }}
rect.gs-co-er-pk {{ fill: {data}; stroke: {data}; stroke-width: 1.2; }}
text.gs-co-er-pk {{ fill: {surface}; }}
rect.gs-co-er-fk {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.2; }}
text.gs-co-er-fk {{ fill: {describe}; }}
rect.gs-co-er-nk {{ fill: {fit_band}; stroke: {fit}; stroke-width: 1.2; }}
text.gs-co-er-nk {{ fill: {fit}; }}
.gs-co-er-edge, .gs-co-er-end {{ fill: none; stroke: {muted}; stroke-width: 1.4; }}
.gs-co-er-label {{ font-size: 11px; font-style: italic; fill: {muted}; }}
.gs-co-er-legend {{ font-size: 11.5px; fill: {muted}; }}
"""

W, H = 780, 470
HEAD, ROW, PAD = 40, 24, 8

# name, role, x, y, width, columns: (column, type, badges)
TABLES = {
    "province": (
        "dimension",
        16,
        16,
        214,
        [
            ("province_id", "INTEGER", ["PK"]),
            ("name", "VARCHAR", []),
            ("comunidad", "VARCHAR", []),
        ],
    ),
    "station": (
        "dimension",
        283,
        16,
        214,
        [
            ("station_key", "INTEGER", ["PK"]),
            ("provider_id", "VARCHAR", ["FK", "NK"]),
            ("indicativo", "VARCHAR", ["NK"]),
            ("name", "VARCHAR", []),
            ("province_id", "INTEGER", ["FK"]),
        ],
    ),
    "provider": (
        "dimension",
        550,
        16,
        214,
        [
            ("provider_id", "VARCHAR", ["PK"]),
            ("name", "VARCHAR", []),
            ("licence", "VARCHAR", []),
        ],
    ),
    "variable": (
        "dimension",
        16,
        246,
        214,
        [
            ("variable_id", "VARCHAR", ["PK"]),
            ("unit", "VARCHAR", []),
            ("description", "VARCHAR", []),
        ],
    ),
    "obs": (
        "fact",
        283,
        222,
        214,
        [
            ("station_key", "INTEGER", ["PK", "FK"]),
            ("date", "DATE", ["PK"]),
            ("variable_id", "VARCHAR", ["PK", "FK"]),
            ("value", "DOUBLE", []),
            ("flag", "VARCHAR", []),
        ],
    ),
    "date": (
        "planned",
        550,
        246,
        214,
        [
            ("date", "DATE", ["PK"]),
            ("month", "INTEGER", []),
            ("summer", "INTEGER", []),
        ],
    ),
}


def row_y(table, i):
    _, _, y, _, _ = TABLES[table]
    return y + HEAD + i * ROW + ROW / 2


def height(table):
    return HEAD + len(TABLES[table][4]) * ROW + PAD


out: list[str] = []
add = out.append
add(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Entity-relationship diagram of the station archive star schema: the obs fact table '
    'in the middle references station, variable and date; station references province and provider">'
)


# ---- edges first, so cards draw over their ends --------------------------------
def crow(x, y, d):
    """Crow's foot (many) touching a card edge at (x, y); d = +1 card to the right, -1 to the left."""
    t = x - d * 12
    return (
        f'<path class="gs-co-er-end" d="M{t},{y} L{x},{y - 6} M{t},{y} L{x},{y} M{t},{y} L{x},{y + 6}"/>'
        f'<path class="gs-co-er-end" d="M{x - d * 16},{y - 6} L{x - d * 16},{y + 6}"/>'
    )


def one(x, y, d):
    """Bar (exactly one) near a card edge at (x, y)."""
    return (
        f'<path class="gs-co-er-end" d="M{x - d * 8},{y - 6} L{x - d * 8},{y + 6}"/>'
        f'<path class="gs-co-er-end" d="M{x - d * 13},{y - 6} L{x - d * 13},{y + 6}"/>'
    )


def hedge(x_many, y_many, x_one, y_one, d_many, label):
    """Orthogonal edge from a foreign-key row (many end) to a key row (one end)."""
    xm = (x_many + x_one) / 2
    add(f'<path class="gs-co-er-edge" d="M{x_many},{y_many} H{xm} V{y_one} H{x_one}"/>')
    add(crow(x_many, y_many, d_many))
    add(one(x_one, y_one, -d_many))
    add(
        f'<text class="gs-co-er-label" x="{xm}" y="{min(y_many, y_one) - 6}" text-anchor="middle">{label}</text>'
    )


# station.province_id → province.province_id
hedge(283, row_y("station", 4), 230, row_y("province", 0), +1, "in")
# station.provider_id → provider.provider_id
hedge(497, row_y("station", 1), 550, row_y("provider", 0), -1, "from")
# obs.variable_id → variable.variable_id
hedge(283, row_y("obs", 2), 230, row_y("variable", 0), +1, "of")
# obs.date → date.date (straight)
hedge(497, row_y("obs", 1), 550, row_y("date", 0), -1, "on")


# obs.station_key → station.station_key: straight down from the station into the fact card
def crowv(x, y, d):
    """Crow's foot on a vertical edge touching a card at (x, y); d = +1 card below, -1 above."""
    t = y - d * 12
    return (
        f'<path class="gs-co-er-end" d="M{x},{t} L{x - 6},{y} M{x},{t} L{x},{y} M{x},{t} L{x + 6},{y}"/>'
        f'<path class="gs-co-er-end" d="M{x - 6},{y - d * 16} L{x + 6},{y - d * 16}"/>'
    )


def onev(x, y, d):
    return (
        f'<path class="gs-co-er-end" d="M{x - 6},{y - d * 8} L{x + 6},{y - d * 8}"/>'
        f'<path class="gs-co-er-end" d="M{x - 6},{y - d * 13} L{x + 6},{y - d * 13}"/>'
    )


xc = 283 + 214 / 2
y_top = TABLES["obs"][2]
y_bot = 16 + height("station")
add(f'<path class="gs-co-er-edge" d="M{xc},{y_bot} V{y_top}"/>')
add(crowv(xc, y_top, +1))
add(onev(xc, y_bot, -1))
add(
    f'<text class="gs-co-er-label" x="{xc + 10}" y="{(y_top + y_bot) / 2 + 4}">at</text>'
)

# ---- cards ------------------------------------------------------------------
BADGE = {"PK": "gs-co-er-pk", "FK": "gs-co-er-fk", "NK": "gs-co-er-nk"}
for name, (role, x, y, w, cols) in TABLES.items():
    h = height(name)
    cls = {
        "fact": "gs-co-er-fact",
        "dimension": "gs-co-er-dim",
        "planned": "gs-co-er-planned",
    }[role]
    add(f'<g class="gs-co-er-card {cls}">')
    add(
        f'<rect class="gs-co-er-body" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>'
    )
    add(
        f'<path class="gs-co-er-head" d="M{x},{y + 8} a8,8 0 0 1 8,-8 h{w - 16} a8,8 0 0 1 8,8 v{HEAD - 8} h{-w} z"/>'
    )
    add(f'<text class="gs-co-er-name" x="{x + 12}" y="{y + 26}">{name}</text>')
    tag = {"fact": "FACT", "dimension": "DIMENSION", "planned": "NOT BUILT HERE"}[role]
    add(
        f'<text class="gs-co-er-tag" x="{x + w - 12}" y="{y + 25}" text-anchor="end">{tag}</text>'
    )
    for i, (col, typ, badges) in enumerate(cols):
        cy = y + HEAD + i * ROW + ROW / 2
        if i:
            add(
                f'<line class="gs-co-er-rule" x1="{x + 8}" x2="{x + w - 8}" y1="{cy - ROW / 2}" y2="{cy - ROW / 2}"/>'
            )
        key = " gs-co-er-colkey" if "PK" in badges else ""
        add(
            f'<text class="gs-co-er-col mono{key}" x="{x + 12}" y="{cy + 4}">{col}</text>'
        )
        bx = x + w - 12
        for b in reversed(badges):
            add(
                f'<rect class="gs-co-er-badge {BADGE[b]}" x="{bx - 22}" y="{cy - 7}" width="22" height="14" rx="3"/>'
            )
            add(
                f'<text class="gs-co-er-badgetext {BADGE[b]}" x="{bx - 11}" y="{cy + 3.5}" text-anchor="middle">{b}</text>'
            )
            bx -= 26
        add(
            f'<text class="gs-co-er-type mono" x="{bx - 4}" y="{cy + 4}" text-anchor="end">{typ}</text>'
        )
    add("</g>")

# ---- legend -----------------------------------------------------------------
ly = 418
items = [
    ("PK", "gs-co-er-pk", "primary key"),
    ("FK", "gs-co-er-fk", "foreign key"),
    ("NK", "gs-co-er-nk", "natural key (unique)"),
]
x = 16
for b, c, text in items:
    add(
        f'<rect class="gs-co-er-badge {c}" x="{x}" y="{ly - 7}" width="22" height="14" rx="3"/>'
    )
    add(
        f'<text class="gs-co-er-badgetext {c}" x="{x + 11}" y="{ly + 3.5}" text-anchor="middle">{b}</text>'
    )
    add(f'<text class="gs-co-er-legend" x="{x + 28}" y="{ly + 4}">{text}</text>')
    x += 28 + len(text) * 6.6 + 22
add(f'<path class="gs-co-er-edge" d="M{x},{ly} H{x + 34}"/>')
add(crow(x, ly, -1))
add(one(x + 34, ly, +1))
add(
    f'<text class="gs-co-er-legend" x="{x + 44}" y="{ly + 4}">many rows at the crow\'s foot, one at the bars</text>'
)
add(
    f'<text class="gs-co-er-legend" x="16" y="{ly + 30}">Each edge runs from a foreign-key row to the key it references; read it as "obs at station", "station in province".</text>'
)
add("</svg>")

body = "\n".join(out[1:])
here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"er_star-{name}.svg").write_text(
        out[0] + "\n" + style + "\n" + body + "\n"
    )

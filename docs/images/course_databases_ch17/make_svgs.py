# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the lost-update figure of databases chapter 17, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_databases_ch17/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows lost_update-light.svg or lost_update-dark.svg to match the theme. The values are
the chapter's build output (two loaders adding 1 and 92 to a counter of 100).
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
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.ptitle {{ font-size: 13.5px; font-weight: 650; }}
.panel {{ fill: none; stroke: {line}; stroke-width: 1.2; }}
.head-a {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.2; }}
.head-b {{ fill: {fit_band}; stroke: {fit}; stroke-width: 1.2; }}
.head-row {{ fill: {data_band}; stroke: {data}; stroke-width: 1.2; }}
.headtext {{ font-size: 11.5px; font-weight: 650; }}
.life {{ stroke: {line}; stroke-width: 2; }}
.msg-a {{ stroke: {describe}; stroke-width: 1.4; fill: none; }}
.msg-b {{ stroke: {fit}; stroke-width: 1.4; fill: none; }}
.ah-a {{ fill: {describe}; }}
.ah-b {{ fill: {fit}; }}
.lab {{ font-size: 10.5px; }}
.lab-a {{ fill: {describe}; }}
.lab-b {{ fill: {fit}; }}
.val {{ fill: {surface}; stroke: {data}; stroke-width: 1.2; }}
.valtext {{ font-size: 11.5px; font-weight: 700; fill: {data}; }}
.bad {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.4; }}
.badtext {{ font-size: 11.5px; font-weight: 700; fill: {flag}; }}
.good {{ fill: {physics_band}; stroke: {physics}; stroke-width: 1.4; }}
.goodtext {{ font-size: 11.5px; font-weight: 700; fill: {physics}; }}
.wait {{ fill: {fit_band}; stroke: {fit}; stroke-width: 1; stroke-dasharray: 3 2; }}
.waittext {{ font-size: 10px; font-style: italic; fill: {fit}; }}
.lock {{ fill: none; stroke: {describe}; stroke-width: 1.4; }}
.note {{ font-size: 11px; fill: {muted}; }}
"""

W, H = 780, 520
out: list[str] = []
add = out.append
add(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Two sequence diagrams. Left, under read committed with a plain read: loader A and loader B both read 100, A writes 101, '
    "B writes 192, and A's update is lost. Right, with SELECT FOR UPDATE: A reads 100 and holds the row, B waits until A commits 101, "
    'then reads 101 and writes 193.">'
)
add('<text class="kicker" x="16" y="22">TWO LOADERS, ONE ROW · TIME RUNS DOWN</text>')
add(
    '<text class="title" x="16" y="42">A lost update, and the lock that prevents it</text>'
)
add(
    '<text class="sub" x="16" y="60">Loader A adds 1 day to Sevilla\'s count of loaded days, loader B adds 92; the count starts at 100.</text>'
)

PW, PX = 366, (16, 398)
TOP = 78


def arrow(x1, y1, x2, y2, who):
    add(f'<path class="msg-{who}" d="M{x1},{y1} L{x2},{y2}"/>')
    d = 1 if x2 > x1 else -1
    add(f'<path class="ah-{who}" d="M{x2},{y2} l{-d * 7},-4 l0,8 z"/>')


def value(x, y, v, cls="val", tcls="valtext"):
    add(
        f'<rect class="{cls}" x="{x - 26}" y="{y - 11}" width="52" height="20" rx="5"/>'
    )
    add(f'<text class="{tcls}" x="{x}" y="{y + 3.5}" text-anchor="middle">{v}</text>')


for p, (title, sub) in enumerate(
    (
        ("Read, compute, write", "read committed, plain SELECT"),
        ("Read with a lock first", "SELECT … FOR UPDATE"),
    )
):
    x0 = PX[p]
    add(
        f'<rect class="panel" x="{x0}" y="{TOP}" width="{PW}" height="{H - TOP - 16}" rx="10"/>'
    )
    add(f'<text class="ptitle" x="{x0 + 14}" y="{TOP + 24}">{escape(title)}</text>')
    add(f'<text class="note mono" x="{x0 + 14}" y="{TOP + 41}">{escape(sub)}</text>')
    xa, xr, xb = x0 + 60, x0 + PW / 2, x0 + PW - 60
    hy = TOP + 58
    for x, cls, lab in (
        (xa, "head-a", "loader A"),
        (xr, "head-row", "the row"),
        (xb, "head-b", "loader B"),
    ):
        add(
            f'<rect class="{cls}" x="{x - 40}" y="{hy}" width="80" height="24" rx="6"/>'
        )
        add(
            f'<text class="headtext" x="{x}" y="{hy + 16}" text-anchor="middle">{lab}</text>'
        )
        add(f'<line class="life" x1="{x}" x2="{x}" y1="{hy + 24}" y2="{H - 88}"/>')
    y = hy + 52
    value(xr, y, "100")
    if p == 0:
        steps = [
            ("a", "read → 100", "read"),
            ("b", "read → 100", "read"),
            ("a", "write 100 + 1", "write", "101"),
            ("b", "write 100 + 92", "write", "192"),
        ]
    else:
        steps = [
            ("a", "read 100, lock", "read"),
            ("b", "read: waits", "wait"),
            ("a", "write 101, commit", "write", "101"),
            ("b", "→ 101", "read"),
            ("b", "write 101 + 92", "write", "193"),
        ]
    y += 34
    for st in steps:
        who, lab, kind = st[0], st[1], st[2]
        xw = xa if who == "a" else xb
        if kind == "read":
            arrow(
                xr + (26 if who == "b" else -26),
                y,
                xw + (-4 if who == "a" else 4),
                y,
                who,
            )
            lx = (xr - 36 + xw) / 2 if who == "a" else (xr + 36 + xw) / 2
            add(
                f'<text class="lab lab-{who}" x="{lx}" y="{y - 6}" text-anchor="middle">{escape(lab)}</text>'
            )
            if p == 1 and who == "a":
                add(
                    f'<rect class="lock" x="{xr - 30}" y="{y - 12}" width="60" height="{132}" rx="7"/>'
                )
                add(
                    f'<text class="lab lab-a" x="{xr - 36}" y="{y + 44}" text-anchor="end">A holds the lock</text>'
                )
            y += 40
        elif kind == "wait":
            add(
                f'<rect class="wait" x="{xb - 9}" y="{y - 12}" width="18" height="62" rx="4"/>'
            )
            arrow(xb - 6, y, xr + 32, y, "b")
            add(
                f'<text class="lab lab-b" x="{(xr + xb) / 2 + 4}" y="{y - 6}" text-anchor="middle">{escape(lab)}</text>'
            )
            add(f'<text class="waittext" x="{xb + 14}" y="{y + 20}">blocked</text>')
            y += 40
        else:
            arrow(
                xw + (4 if who == "a" else -4),
                y,
                xr + (-26 if who == "a" else 26),
                y,
                who,
            )
            lx = (xr - 36 + xw) / 2 if who == "a" else (xr + 36 + xw) / 2
            add(
                f'<text class="lab lab-{who}" x="{lx}" y="{y - 6}" text-anchor="middle">{escape(lab)}</text>'
            )
            y += 26
            final = st is steps[-1]
            if final and p == 0:
                value(xr, y, st[3], "bad", "badtext")
            elif final:
                value(xr, y, st[3], "good", "goodtext")
            else:
                value(xr, y, st[3])
            y += 32
    if p == 0:
        add(
            f'<text class="badtext" x="{xr}" y="{y + 6}" text-anchor="middle">192: A\'s +1 is lost</text>'
        )
        add(
            f'<text class="note" x="{xr}" y="{y + 24}" text-anchor="middle">both read 100 before either wrote</text>'
        )
    else:
        add(
            f'<text class="goodtext" x="{xr}" y="{y + 6}" text-anchor="middle">193: both updates kept</text>'
        )
        add(
            f'<text class="note" x="{xr}" y="{y + 24}" text-anchor="middle">B waited 1.0 s in the build, until A committed</text>'
        )
add("</svg>")

body = "\n".join(out[1:])
here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"lost_update-{name}.svg").write_text(
        out[0] + "\n" + style + "\n" + body + "\n"
    )

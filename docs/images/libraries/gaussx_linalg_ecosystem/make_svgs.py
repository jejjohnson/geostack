"""Write the gaussx-linalg dependency figure as light and dark SVGs.

The layout follows argminax's ecosystem figure: gaussx-linalg at the top, the
stack repositories whose library code imports it below in their layers, and what
it builds on underneath. Each card names the areas of gaussx-linalg (the rows of
the README's module table) that the repository's library code uses on ``main``,
read from its ``from gaussx_linalg import`` lines and ``gaussx_linalg.<name>``
attributes, with tests, docs, notebooks and scripts left out. The edges match
``docs/api/dependency_graph.md``; gridax is drawn dashed because it imports
gaussx-linalg only through its ``jax`` extra. ``_icon.svg`` is gaussx-linalg's
icon, ``docs/assets/icon-linalg.svg`` in gaussx. Re-run after editing the data below,
from the repo root::

    uv run --no-project --with loguru --with cyclopts \\
        python docs/images/libraries/gaussx_linalg_ecosystem/make_svgs.py
"""

from __future__ import annotations

import re
from html import escape
from pathlib import Path

from cyclopts import App
from loguru import logger


HERE = Path(__file__).resolve().parent
app = App(help="Write the gaussx-linalg dependency figure as light and dark SVGs.")

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# the areas, in the order of the README's module table; "front door" also holds
# the known-values solves (lift_known_values, solve_with_known_values)
OPS, PRIM, HELP, STRAT = "operators", "primitives", "helpers", "strategies"
PRECOND, DOOR, SPARSE, BUILD = "preconditioners", "front door", "sparse", "builders"
ORDER = [OPS, PRIM, HELP, STRAT, PRECOND, DOOR, SPARSE, BUILD]

# (layer, columns, [(package, what it is, areas it uses, extra)])
LAYERS = [
    (
        "GeoModels",
        1,
        [
            ("plumax", "plume models", {OPS, HELP}, None),
            ("radtrax", "radiative transfer", {OPS, PRIM, HELP, STRAT}, None),
            ("sesmax", "-core, -ocean, -param", {STRAT, DOOR}, None),
        ],
    ),
    (
        "GeoML",
        2,
        [
            (
                "pyrox",
                "-gauss, -gp, -lgm, -nn, -ssm",
                {OPS, PRIM, HELP, STRAT, PRECOND, SPARSE, BUILD},
                None,
            ),
            (
                "kernellib",
                "kernels and their solves",
                {OPS, PRIM, HELP, STRAT, PRECOND, BUILD},
                None,
            ),
            ("filterax", "ensemble, Kalman filters", {OPS, PRIM, HELP, STRAT}, None),
            ("vardax", "variational assimilation", {OPS, PRIM, HELP, STRAT}, None),
            ("gauss_flows", "-models: flows and filters", {OPS, PRIM}, None),
            ("manipy", "manifold learning", {OPS, PRIM}, None),
        ],
    ),
    (
        "GeoNumerics",
        1,
        [
            (
                "argminax",
                "minima and their Hessians",
                {OPS, PRIM, HELP, STRAT, DOOR},
                None,
            ),
            ("spectraldiffx", "spectral solvers", {OPS, PRIM, HELP}, None),
            ("gridax", "C-grid operators", {OPS, STRAT, DOOR}, "jax"),
        ],
    ),
]
BASE = [
    "gaussx-sketch",
    "lineax",
    "matfree",
    "JAX · Equinox",
    "einx · jaxtyping",
    "NumPy · SciPy",
]

THEMES = {
    "light": {
        "accent": "#4338CA",
        "fill": "#EEF2FF",
        "card": "#FFFFFF",
        "line": "#CBD5E1",
        "dash": "#94A3B8",
        "ink": "#1F2937",
        "muted": "#6B7280",
        "box": ("#F9FAFB", "#E5E7EB"),
        "uses": "#334155",
        "base": ("#F3F4F6", "#D1D5DB"),
    },
    "dark": {
        "accent": "#A5B4FC",
        "fill": "#1E1B4B",
        "card": "#111827",
        "line": "#374151",
        "dash": "#64748B",
        "ink": "#E5E7EB",
        "muted": "#9CA3AF",
        "box": ("#0F172A", "#1F2937"),
        "uses": "#CBD5E1",
        "base": ("#1F2937", "#374151"),
    },
}

WIDTH, MARGIN, BOX_GAP, PAD = 1040, 20, 16, 16
CARD_W, CARD_H, GAP = 216, 118, 12
LIB_X, LIB_Y, LIB_W, LIB_H = 252, 18, 540, 80
JOIN_Y = 126
BOX_Y = 150
BOX_H = 46 + 3 * CARD_H + 2 * GAP + PAD
WRAP = 30  # characters of the area line that fit a card


def text(
    x: float,
    y: float,
    body: str,
    size: float,
    fill: str,
    *,
    font: str = SANS,
    bold: bool = False,
    anchor: str = "start",
) -> str:
    weight = ' font-weight="700"' if bold else ""
    return (
        f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-family="{font}" '
        f'font-size="{size}"{weight} fill="{fill}">{escape(body)}</text>'
    )


def icon(x: float, y: float, size: float, theme: str) -> str:
    """gaussx-linalg's icon, with its gradient id made unique per theme."""
    src = (HERE / "_icon.svg").read_text()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", src, re.S)
    assert inner is not None
    body = re.sub(r"<title>.*?</title>", "", inner.group(1), flags=re.S)
    (gid,) = re.findall(r'linearGradient id="([^"]+)"', body)
    body = body.replace(gid, f"gxl-{theme}").strip()
    return (
        f'<svg x="{x:g}" y="{y:g}" width="{size:g}" height="{size:g}" '
        f'viewBox="0 0 128 128">{body}</svg>'
    )


def wrap(areas: set[str]) -> list[str]:
    """The areas in table order, joined with middots and wrapped to the card."""
    lines: list[str] = []
    for area in (a for a in ORDER if a in areas):
        if lines and len(lines[-1]) + 3 + len(area) <= WRAP:
            lines[-1] += " · " + area
        else:
            lines.append(area)
    return lines


def card(
    name: str, what: str, areas: set[str], extra: str | None, x: float, y: float, t
) -> str:
    dash = ' stroke-dasharray="6 4"' if extra else ""
    stroke = t["dash"] if extra else t["accent"]
    out = [
        f'<rect x="{x:g}" y="{y:g}" width="{CARD_W}" height="{CARD_H}" rx="10" '
        f'fill="{t["card"]}" stroke="{stroke}" stroke-width="1.5"{dash}/>',
        text(x + 14, y + 23, name, 14, t["ink"], font=MONO, bold=True),
        text(x + 14, y + 41, what, 11.5, t["muted"]),
    ]
    if extra:
        out.append(
            text(
                x + CARD_W - 12,
                y + 23,
                f"extra: {extra}",
                11.5,
                t["muted"],
                anchor="end",
            )
        )
    ly = y + 63
    for line in wrap(areas):
        out.append(text(x + 14, ly, line, 10.5, t["uses"], font=MONO))
        ly += 15
    return "".join(out)


def build(theme: str) -> str:
    t = THEMES[theme]
    users = sum(len(p) for *_, p in LAYERS)
    out = [
        f'<defs><marker id="la-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t["accent"]}"/></marker></defs>',
        # gaussx-linalg
        f'<rect x="{LIB_X}" y="{LIB_Y}" width="{LIB_W}" height="{LIB_H}" rx="14" '
        f'fill="{t["fill"]}" stroke="{t["accent"]}" stroke-width="2"/>',
        icon(LIB_X + 16, LIB_Y + 16, 48, theme),
        text(
            LIB_X + 78, LIB_Y + 34, "gaussx-linalg", 21, t["ink"], font=MONO, bold=True
        ),
        text(
            LIB_X + 78,
            LIB_Y + 58,
            "structured linear algebra: operators, primitives, strategies",
            13,
            t["muted"],
        ),
        text(
            LIB_X + LIB_W - 18,
            LIB_Y + 34,
            "173 public names",
            12.5,
            t["accent"],
            bold=True,
            anchor="end",
        ),
    ]
    targets = [LIB_X + 130, LIB_X + LIB_W / 2, LIB_X + LIB_W - 130]
    box_x = MARGIN
    fill, stroke = t["box"]
    for (layer, cols, packages), target in zip(LAYERS, targets, strict=True):
        box_w = 2 * PAD + cols * CARD_W + (cols - 1) * GAP
        out.append(
            f'<rect x="{box_x}" y="{BOX_Y}" width="{box_w}" height="{BOX_H}" '
            f'rx="14" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            + text(box_x + PAD + 2, BOX_Y + 27, layer, 15, t["ink"], bold=True)
        )
        mid = box_x + box_w / 2
        out.append(
            f'<path d="M{mid:g} {BOX_Y} L{mid:g} {JOIN_Y} L{target:g} {JOIN_Y} '
            f'L{target:g} {LIB_Y + LIB_H + 3}" fill="none" stroke="{t["accent"]}" '
            f'stroke-width="2" marker-end="url(#la-{theme})"/>'
        )
        for i, (name, what, areas, extra) in enumerate(packages):
            col, row = i % cols, i // cols
            x = box_x + PAD + col * (CARD_W + GAP)
            y = BOX_Y + 42 + row * (CARD_H + GAP)
            out.append(card(name, what, areas, extra, x, y, t))
        box_x += box_w + BOX_GAP
    # what gaussx-linalg builds on
    by = BOX_Y + BOX_H + 20
    bfill, bstroke = t["base"]
    names = " · ".join(
        f'<tspan font-weight="700" fill="{t["ink"]}">{escape(n)}</tspan>' for n in BASE
    )
    out.append(
        f'<rect x="{MARGIN}" y="{by}" width="{WIDTH - 2 * MARGIN}" height="40" '
        f'rx="10" fill="{bfill}" stroke="{bstroke}"/>'
        f'<text x="{WIDTH / 2:g}" y="{by + 25.5}" text-anchor="middle" '
        f'font-family="{SANS}" font-size="14" fill="{t["muted"]}">'
        f"gaussx-linalg builds on: {names}</text>"
    )
    # legend
    ly = by + 66
    out.append(
        f'<rect x="{MARGIN + 20}" y="{ly - 12}" width="26" height="16" rx="4" '
        f'fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>'
        + text(
            MARGIN + 54,
            ly + 1,
            "imports gaussx-linalg; below its name, the areas its library code uses",
            12.5,
            t["muted"],
        )
        + f'<rect x="{MARGIN + 560}" y="{ly - 12}" width="26" height="16" rx="4" '
        f'fill="none" stroke="{t["dash"]}" stroke-width="1.5" '
        'stroke-dasharray="6 4"/>'
        + text(MARGIN + 594, ly + 1, "only through an optional extra", 12.5, t["muted"])
    )
    height = ly + 22
    label = (
        f"The {users} stack repositories whose library code imports gaussx-linalg: "
        "plumax, radtrax and sesmax in GeoModels; pyrox, kernellib, filterax, "
        "vardax, gauss_flows and manipy in GeoML; argminax, spectraldiffx, and "
        "gridax through its jax extra, in GeoNumerics. Each card names the areas "
        "it uses. gaussx-linalg builds on gaussx-sketch, lineax, matfree, JAX, "
        "Equinox, einx, jaxtyping, NumPy and SciPy."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(label)}">\n'
        "<title>Who imports gaussx-linalg</title>\n" + "\n".join(out) + "\n</svg>\n"
    )


@app.default
def main() -> None:
    """Write ``gaussx_linalg_ecosystem-light.svg`` and ``-dark.svg``."""
    for theme in THEMES:
        path = HERE / f"gaussx_linalg_ecosystem-{theme}.svg"
        path.write_text(build(theme))
        logger.info("wrote {}", path.name)


if __name__ == "__main__":
    app()

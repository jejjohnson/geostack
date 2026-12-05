"""Write the gaussx-sketch dependency figure as light and dark SVGs.

The layout follows argminax's ecosystem figure: gaussx-sketch at the top, the
packages that import it below, and what it builds on underneath. gaussx-linalg
imports it inside the gaussx workspace; radtrax, kernellib and argminax import
it directly. Each card lists the gaussx-sketch names its library code uses on
``main`` (tests, docs, notebooks and scripts left out) and what for. The edges
match ``docs/api/dependency_graph.md``. ``_icon.svg`` is gaussx-sketch's
icon, ``docs/assets/icon-sketch.svg`` in gaussx. Re-run after editing the data below,
from the repo root::

    uv run --no-project --with loguru --with cyclopts \\
        python docs/images/libraries/gaussx_sketch_ecosystem/make_svgs.py
"""

from __future__ import annotations

import re
from html import escape
from pathlib import Path

from cyclopts import App
from loguru import logger


HERE = Path(__file__).resolve().parent
app = App(help="Write the gaussx-sketch dependency figure as light and dark SVGs.")

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# (box title, [(package, what it is, names it uses, what for)]), left to right
BOXES = [
    (
        "gaussx workspace",
        [
            (
                "gaussx-linalg",
                "operators and their solves",
                [
                    "nystrom_factors",
                    "rp_cholesky",
                    "randomized_eigh",
                    "randomized_svd",
                    "GaussianSketch · SRHTSketch",
                    "SparseSignSketch",
                ],
                ["preconditioners, eig, svd,", "sketch-and-solve LSMR"],
            )
        ],
    ),
    (
        "GeoNumerics",
        [
            (
                "argminax",
                "minima and their Hessians",
                ["randomized_eigh"],
                ["the low-rank curvature", "of a matrix-free Hessian"],
            )
        ],
    ),
    (
        "GeoModels",
        [
            (
                "radtrax",
                "radiative transfer",
                ["randomized_svd"],
                ["the matched-filter and", "3D-Var backgrounds"],
            )
        ],
    ),
    (
        "GeoML",
        [
            (
                "kernellib",
                "kernels and their solves",
                ["randomized_eigh", "rp_cholesky", "hadamard_transform"],
                ["kernel PCA, landmarks", "and Fastfood features"],
            )
        ],
    ),
]
# edges between dependents, drawn grey: (from, to)
BUILDS_ON = [("radtrax", "argminax")]
NOTES = ["gaussx-infer reaches gaussx-sketch only through gaussx-linalg."]
BASE = ["JAX", "Equinox", "lineax", "einx", "jaxtyping"]

THEMES = {
    "light": {
        "accent": "#0F766E",
        "fill": "#F0FDFA",
        "card": "#FFFFFF",
        "ink": "#1F2937",
        "muted": "#6B7280",
        "box": ("#F9FAFB", "#E5E7EB"),
        "grey": "#9CA3AF",
        "uses": "#334155",
        "base": ("#F3F4F6", "#D1D5DB"),
    },
    "dark": {
        "accent": "#5EEAD4",
        "fill": "#042F2E",
        "card": "#111827",
        "ink": "#E5E7EB",
        "muted": "#9CA3AF",
        "box": ("#0F172A", "#1F2937"),
        "grey": "#6B7280",
        "uses": "#CBD5E1",
        "base": ("#1F2937", "#374151"),
    },
}

WIDTH, MARGIN, BOX_GAP, PAD = 960, 20, 16, 14
BOX_W = (WIDTH - 2 * MARGIN - 3 * BOX_GAP) / 4
CARD_W = BOX_W - 2 * PAD
CARD_H = 192
LIB_X, LIB_Y, LIB_W, LIB_H = 220, 18, 520, 78
JOIN_Y = 124
BOX_Y = 148
BOX_H = 42 + CARD_H + PAD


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
    """gaussx-sketch's icon, with its gradient id made unique per theme."""
    src = (HERE / "_icon.svg").read_text()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", src, re.S)
    assert inner is not None
    body = re.sub(r"<title>.*?</title>", "", inner.group(1), flags=re.S)
    (gid,) = re.findall(r'linearGradient id="([^"]+)"', body)
    body = body.replace(gid, f"gxs-{theme}").strip()
    return (
        f'<svg x="{x:g}" y="{y:g}" width="{size:g}" height="{size:g}" '
        f'viewBox="0 0 128 128">{body}</svg>'
    )


def card(package: tuple, x: float, y: float, t: dict) -> str:
    name, what, uses, used_for = package
    out = [
        f'<rect x="{x:g}" y="{y:g}" width="{CARD_W:g}" height="{CARD_H}" rx="10" '
        f'fill="{t["card"]}" stroke="{t["accent"]}" stroke-width="1.5"/>',
        text(x + 12, y + 23, name, 14, t["ink"], font=MONO, bold=True),
        text(x + 12, y + 41, what, 11.5, t["muted"]),
    ]
    ly = y + 63
    for line in uses:
        out.append(text(x + 12, ly, line, 10.5, t["uses"], font=MONO))
        ly += 15
    ly = y + CARD_H - 14 - 15 * (len(used_for) - 1)
    for line in used_for:
        out.append(text(x + 12, ly, line, 11.5, t["muted"]))
        ly += 15
    return "".join(out)


def build(theme: str) -> str:
    t = THEMES[theme]
    out = [
        f'<defs><marker id="sa-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t["accent"]}"/></marker>'
        f'<marker id="sh-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t["grey"]}"/></marker></defs>',
        # gaussx-sketch
        f'<rect x="{LIB_X}" y="{LIB_Y}" width="{LIB_W}" height="{LIB_H}" rx="14" '
        f'fill="{t["fill"]}" stroke="{t["accent"]}" stroke-width="2"/>',
        icon(LIB_X + 16, LIB_Y + 15, 48, theme),
        text(
            LIB_X + 78, LIB_Y + 34, "gaussx-sketch", 21, t["ink"], font=MONO, bold=True
        ),
        text(
            LIB_X + 78,
            LIB_Y + 57,
            "random sketches and randomized factorisations",
            13,
            t["muted"],
        ),
        text(
            LIB_X + LIB_W - 18,
            LIB_Y + 34,
            "17 public names",
            12.5,
            t["accent"],
            bold=True,
            anchor="end",
        ),
    ]
    fill, stroke = t["box"]
    targets = [LIB_X + 70 + i * (LIB_W - 140) / 3 for i in range(4)]
    cards = {}
    for i, ((title, packages), target) in enumerate(zip(BOXES, targets, strict=True)):
        bx = MARGIN + i * (BOX_W + BOX_GAP)
        out.append(
            f'<rect x="{bx:g}" y="{BOX_Y}" width="{BOX_W:g}" height="{BOX_H}" '
            f'rx="14" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            + text(bx + PAD + 2, BOX_Y + 26, title, 14, t["ink"], bold=True)
        )
        mid = bx + BOX_W / 2
        out.append(
            f'<path d="M{mid:g} {BOX_Y} L{mid:g} {JOIN_Y} L{target:g} {JOIN_Y} '
            f'L{target:g} {LIB_Y + LIB_H + 3}" fill="none" stroke="{t["accent"]}" '
            f'stroke-width="2" marker-end="url(#sa-{theme})"/>'
        )
        for package in packages:
            x, y = bx + PAD, BOX_Y + 38
            out.append(card(package, x, y, t))
            cards[package[0]] = (x, y)
    for src, dst in BUILDS_ON:
        (sx, sy), (dx, _) = cards[src], cards[dst]
        ymid = sy + 30
        out.append(
            f'<path d="M{sx - 2:g} {ymid:g} L{dx + CARD_W + 3:g} {ymid:g}" '
            f'fill="none" stroke="{t["grey"]}" stroke-width="1.6" '
            f'marker-end="url(#sh-{theme})"/>'
        )
    # the note under the boxes
    ny = BOX_Y + BOX_H + 18
    for note in NOTES:
        out.append(text(MARGIN + 4, ny, note, 11.5, t["muted"]))
    # what gaussx-sketch builds on
    by = ny + 18
    bfill, bstroke = t["base"]
    names = " · ".join(
        f'<tspan font-weight="700" fill="{t["ink"]}">{escape(n)}</tspan>' for n in BASE
    )
    out.append(
        f'<rect x="{MARGIN}" y="{by}" width="{WIDTH - 2 * MARGIN}" height="40" '
        f'rx="10" fill="{bfill}" stroke="{bstroke}"/>'
        f'<text x="{WIDTH / 2:g}" y="{by + 25.5}" text-anchor="middle" '
        f'font-family="{SANS}" font-size="14" fill="{t["muted"]}">'
        f"gaussx-sketch builds on: {names}</text>"
    )
    # legend
    ly = by + 66
    out.append(
        f'<rect x="{MARGIN + 20}" y="{ly - 12}" width="26" height="16" rx="4" '
        f'fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>'
        + text(
            MARGIN + 54,
            ly + 1,
            "imports gaussx-sketch: the names it uses, then what for",
            12.5,
            t["muted"],
        )
        + f'<path d="M{MARGIN + 520} {ly - 4} L{MARGIN + 554} {ly - 4}" '
        f'stroke="{t["grey"]}" stroke-width="1.6" marker-end="url(#sh-{theme})"/>'
        + text(MARGIN + 562, ly + 1, "builds on", 12.5, t["muted"])
    )
    height = ly + 22
    label = (
        "Packages that import gaussx-sketch: gaussx-linalg in the gaussx workspace "
        "(gaussx-infer only through it), argminax in GeoNumerics, radtrax in "
        "GeoModels and kernellib in GeoML; radtrax also builds on argminax. "
        "gaussx-sketch builds on JAX, Equinox, lineax, einx and jaxtyping."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(label)}">\n'
        "<title>Who imports gaussx-sketch</title>\n" + "\n".join(out) + "\n</svg>\n"
    )


@app.default
def main() -> None:
    """Write ``gaussx_sketch_ecosystem-light.svg`` and ``-dark.svg``."""
    for theme in THEMES:
        path = HERE / f"gaussx_sketch_ecosystem-{theme}.svg"
        path.write_text(build(theme))
        logger.info("wrote {}", path.name)


if __name__ == "__main__":
    app()

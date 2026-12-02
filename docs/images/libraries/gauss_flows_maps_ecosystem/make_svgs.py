"""Write the gauss-flows-maps dependency figure as light and dark SVGs.

The layout follows argminax's ecosystem figure: gauss-flows-maps at the top, the
packages that use it below in their stack layers, and what it builds on
underneath. The solid edges are geostack's dependency graph
(``docs/api/dependency_graph.md``) and gauss-flows-models's own import of the
package; the modules on each card are its ``from gauss_flows_maps… import`` lines
on ``main``. Two users are dashed because they have no import edge: argminax uses
the package only in its test dependencies (it takes any map through a
``Protocol``), and sesmax-core declares it but uses it only in its docs and
tests. ``_icon-maps.svg`` is gauss_flows's ``docs/assets/icon-maps.svg``,
copied unchanged. Re-run after editing the data below, from the repo root::

    uv run --no-project --with loguru --with cyclopts \\
        python docs/images/libraries/gauss_flows_maps_ecosystem/make_svgs.py
"""

from __future__ import annotations

import re
from html import escape
from pathlib import Path

from cyclopts import App
from loguru import logger


HERE = Path(__file__).resolve().parent
app = App(help="Write the gauss-flows-maps dependency figure as light and dark SVGs.")

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# (layer, caption, box width, card width, card gap,
#  [(package, what it is, modules it uses (one line each), dashed)])
LAYERS = [
    (
        "Core",
        "tier 1, beside it",
        200,
        164,
        0,
        [
            (
                "argminax",
                "optimisation",
                ("tests only; takes", "a map by Protocol"),
                True,
            )
        ],
    ),
    (
        "GeoML",
        "layers, flows, networks",
        520,
        156,
        20,
        [
            (
                "gauss-flows-models",
                "flows and densities",
                ("bijections", "surjections · sphere", "conditioning · reparam"),
                False,
            ),
            ("geonnax", "neural fields", ("conditioning",), False),
            ("pyrox-nn", "Bayesian networks", ("conditioning", "reparam"), False),
        ],
    ),
    (
        "GeoModels",
        "",
        200,
        164,
        0,
        [
            (
                "sesmax-core",
                "Earth-system core",
                ("declared; reparam", "in docs and tests"),
                True,
            )
        ],
    ),
]
# edges between dependents, drawn grey: (from, to)
BUILDS_ON = [("pyrox-nn", "geonnax")]
BASE = ["flowjax", "equinox", "paramax", "optimistix", "lineax", "einx", "functax"]

THEMES = {
    "light": {
        "accent": "#0F766E",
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
        "card": "#111827",
        "ink": "#E5E7EB",
        "muted": "#9CA3AF",
        "box": ("#0F172A", "#1F2937"),
        "grey": "#6B7280",
        "uses": "#CBD5E1",
        "base": ("#1F2937", "#374151"),
    },
}

WIDTH = 1000
TOP_X, TOP_W = 280, 440
BOX_Y, BOX_H, CARD_H = 140, 176, 104


def icon(x: float, y: float, theme: str) -> str:
    """gauss-flows-maps's icon at 48 px, with its gradient id made unique."""
    src = (HERE / "_icon-maps.svg").read_text()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", src, re.S)
    assert inner is not None
    body = re.sub(r"<title>.*?</title>", "", inner.group(1), flags=re.S)
    (gid,) = re.findall(r'linearGradient id="([^"]+)"', body)
    body = body.replace(gid, f"gfm-{theme}").strip()
    return (
        f'<svg x="{x}" y="{y}" width="48" height="48" viewBox="0 0 128 128">'
        f"{body}</svg>"
    )


def build(theme: str) -> str:
    t = THEMES[theme]
    out = [
        f'<defs><marker id="eh-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t["grey"]}"/></marker>'
        f'<marker id="ea-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        f'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t["accent"]}"/></marker></defs>',
        f'<rect x="{TOP_X}" y="18" width="{TOP_W}" height="74" rx="14" '
        f'fill="{t["card"]}" stroke="{t["accent"]}" stroke-width="2"/>',
        icon(TOP_X + 16, 31, theme),
        f'<text x="{TOP_X + 78}" y="52" font-family="{SANS}" font-size="22" '
        f'font-weight="700" fill="{t["ink"]}">gauss-flows-maps</text>',
        f'<text x="{TOP_X + 78}" y="74" font-family="{SANS}" font-size="13" '
        f'fill="{t["muted"]}">invertible and conditioned maps · Core, tier 1</text>',
    ]
    centres = {}
    box_x = 20
    targets = [TOP_X + 60, TOP_X + TOP_W / 2, TOP_X + TOP_W - 60]
    for (layer, caption, box_w, card_w, gap, packages), target in zip(
        LAYERS, targets, strict=True
    ):
        fill, stroke = t["box"]
        out.append(
            f'<rect x="{box_x}" y="{BOX_Y}" width="{box_w}" height="{BOX_H}" rx="14" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<text x="{box_x + 18}" y="{BOX_Y + 26}" font-family="{SANS}" '
            f'font-size="15" font-weight="700" fill="{t["ink"]}">{layer}</text>'
            f'<text x="{box_x + box_w - 18}" y="{BOX_Y + 26}" text-anchor="end" '
            f'font-family="{SANS}" font-size="12.5" fill="{t["muted"]}">'
            f"{caption}</text>"
        )
        # the layer's arrow up to gauss-flows-maps, dashed when no card imports it
        dashed_layer = all(p[3] for p in packages)
        colour = t["grey"] if dashed_layer else t["accent"]
        marker = f"eh-{theme}" if dashed_layer else f"ea-{theme}"
        dash = ' stroke-dasharray="6 4"' if dashed_layer else ""
        mid = box_x + box_w / 2
        out.append(
            f'<path d="M{mid} {BOX_Y} L{mid} 116 L{target} 116 L{target} 95" '
            f'fill="none" stroke="{colour}" stroke-width="2.2"{dash} '
            f'marker-end="url(#{marker})"/>'
        )
        x = box_x + (box_w - len(packages) * card_w - (len(packages) - 1) * gap) / 2
        for name, what, uses, dashed in packages:
            y = BOX_Y + 48
            dash = ' stroke-dasharray="6 4"' if dashed else ""
            stroke = t["grey"] if dashed else t["accent"]
            out.append(
                f'<rect x="{x}" y="{y}" width="{card_w}" height="{CARD_H}" rx="10" '
                f'fill="{t["card"]}" stroke="{stroke}" stroke-width="1.6"{dash}/>'
                f'<text x="{x + card_w / 2}" y="{y + 23}" text-anchor="middle" '
                f'font-family="{MONO}" font-size="13" font-weight="700" '
                f'fill="{t["ink"]}">{escape(name)}</text>'
                f'<text x="{x + card_w / 2}" y="{y + 41}" text-anchor="middle" '
                f'font-family="{SANS}" font-size="12" fill="{t["muted"]}">'
                f"{escape(what)}</text>"
            )
            font = SANS if dashed else MONO
            size = 11.5 if dashed else 11
            colour = t["muted"] if dashed else t["uses"]
            for i, line in enumerate(uses):
                out.append(
                    f'<text x="{x + card_w / 2}" y="{y + 61 + 15 * i}" '
                    f'text-anchor="middle" font-family="{font}" font-size="{size}" '
                    f'fill="{colour}">{escape(line)}</text>'
                )
            centres[name] = (x, y, card_w)
            x += card_w + gap
        box_x += box_w + 20
    for src, dst in BUILDS_ON:
        (sx, sy, _), (dx, _, dw) = centres[src], centres[dst]
        ymid = sy + CARD_H / 2
        out.append(
            f'<path d="M{sx - 2} {ymid} L{dx + dw + 3} {ymid}" fill="none" '
            f'stroke="{t["grey"]}" stroke-width="1.6" marker-end="url(#eh-{theme})"/>'
        )
    # what gauss-flows-maps builds on
    by = BOX_Y + BOX_H + 22
    fill, stroke = t["base"]
    names = " · ".join(
        f'<tspan font-weight="700" fill="{t["ink"]}">{escape(n)}</tspan>' for n in BASE
    )
    out.append(
        f'<rect x="20" y="{by}" width="{WIDTH - 40}" height="40" rx="10" '
        f'fill="{fill}" stroke="{stroke}"/>'
        f'<text x="{WIDTH / 2}" y="{by + 25.5}" text-anchor="middle" '
        f'font-family="{SANS}" font-size="14" fill="{t["muted"]}">'
        f"gauss-flows-maps builds on: {names}</text>"
    )
    # legend
    ly = by + 66
    out.append(
        f'<rect x="40" y="{ly - 12}" width="26" height="16" rx="4" fill="none" '
        f'stroke="{t["accent"]}" stroke-width="1.6"/>'
        f'<text x="74" y="{ly + 1}" font-family="{SANS}" font-size="12.5" '
        f'fill="{t["muted"]}">imports gauss-flows-maps (the modules it uses below)'
        "</text>"
        f'<rect x="440" y="{ly - 12}" width="26" height="16" rx="4" fill="none" '
        f'stroke="{t["grey"]}" stroke-width="1.6" stroke-dasharray="6 4"/>'
        f'<text x="474" y="{ly + 1}" font-family="{SANS}" font-size="12.5" '
        f'fill="{t["muted"]}">no import edge: tests, docs or a declaration</text>'
        f'<path d="M790 {ly - 4} L824 {ly - 4}" stroke="{t["grey"]}" '
        f'stroke-width="1.6" marker-end="url(#eh-{theme})"/>'
        f'<text x="832" y="{ly + 1}" font-family="{SANS}" font-size="12.5" '
        f'fill="{t["muted"]}">builds on</text>'
    )
    height = ly + 22
    label = (
        "Packages that use gauss-flows-maps: gauss-flows-models, geonnax and "
        "pyrox-nn import it in GeoML; argminax uses it only in tests and "
        "sesmax-core declares it without importing it. gauss-flows-maps builds on "
        "flowjax, equinox, paramax, optimistix, lineax, einx and functax."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(label)}">\n'
        "<title>gauss-flows-maps and the packages that use it</title>\n"
        + "\n".join(out)
        + "\n</svg>\n"
    )


@app.default
def main() -> None:
    """Write ``gauss_flows_maps_ecosystem-light.svg`` and ``-dark.svg``."""
    for theme in THEMES:
        path = HERE / f"gauss_flows_maps_ecosystem-{theme}.svg"
        path.write_text(build(theme))
        logger.info("wrote {}", path.name)


if __name__ == "__main__":
    app()

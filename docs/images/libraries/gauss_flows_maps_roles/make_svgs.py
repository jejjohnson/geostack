"""Write gauss-flows-maps's role ladder as light and dark SVGs.

The rungs are those of geostack's ``docs/design/gauss_flows_layout.md`` (its rung
table): the package holds structures, primitives and a strategy, and the models
and algorithms above them live in gauss-flows-models. gauss_flows has no
skill-shelf page yet, so the names not in that table (the families of
bijections, ``Elementwise``, the abstract bases) are placed by the role-ladder
skill's test. Every chip is a name in a public module's ``__all__`` on
gauss_flows's ``main``, except the three methods every map carries, which the
design page places on the primitive rung. Re-run after editing the rows below,
from the repo root::

    uv run --no-project --with loguru --with cyclopts \\
        python docs/images/libraries/gauss_flows_maps_roles/make_svgs.py
"""

from __future__ import annotations

from html import escape
from pathlib import Path

from cyclopts import App
from loguru import logger


HERE = Path(__file__).resolve().parent
app = App(help="Write the gauss-flows-maps role ladder as light and dark SVGs.")

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# (badge, role, grammar, caption, groups, palette key); a group is (label, chips).
ROWS = [
    (
        "2",
        "strategy",
        "the adverb",
        "how to find a root: settings only",
        [("", ["Chandrupatla"])],
        "blue",
    ),
    (
        "1",
        "primitive",
        "the verb",
        "one call on a map, a readout, a condition or a point",
        [
            ("methods of every map", ["transform_and_log_det", "inverse", "parameter"]),
            ("monotone and conditioning", ["monotone_inverse", "zero_readout"]),
            (
                "time and control",
                ["pack_time_control", "unpack_time_control", "time_control_cond_shape"],
            ),
            ("sphere", ["expmap_sphere", "logmap_sphere", "tangent_basis"]),
        ],
        "teal",
    ),
    (
        "0",
        "structure",
        "the noun",
        "the maps themselves, each with its term of the log-likelihood",
        [
            (
                "couplings",
                [
                    "AffineCoupling",
                    "GINCoupling",
                    "RQSplineCoupling",
                    "CircularRQSplineCoupling",
                    "DeepSigmoidCoupling",
                    "MixtureGaussianCDFCoupling",
                    "ContinuousAffineCoupling",
                ],
            ),
            (
                "marginal and elementwise",
                [
                    "MixtureGaussianCDF",
                    "MixtureLogisticCDF",
                    "RQSplineMarginal",
                    "CircularRationalQuadraticSpline",
                    "HistogramCDF",
                    "InverseGaussCDF",
                    "Elementwise",
                ],
            ),
            (
                "linear and reshaping",
                [
                    "HouseholderRotation",
                    "OrthogonalRotation",
                    "FixedRotation",
                    "LULinearPermute",
                    "Invertible1x1Conv",
                    "Orthogonal1x1Conv",
                    "OrthogonalConvExponential",
                    "MatrixExponential",
                    "HaarWavelet",
                    "Squeeze",
                ],
            ),
            (
                "normalisation, periodic and classic",
                [
                    "ActNorm",
                    "ActNorm1D",
                    "BatchNorm",
                    "GeneralizedDivisiveNormalization",
                    "GeneralizedDivisiveNormalization1D",
                    "PeriodicShift",
                    "PeriodicWrap",
                    "PlanarFlow",
                    "SylvesterFlow",
                ],
            ),
            ("time gates", ["TimeFourier", "TimeIdentity", "TimeTanh"]),
            (
                "surjections and stochastic layers",
                [
                    "AbstractSurjection",
                    "AbstractStochastic",
                    "Slice",
                    "Augment",
                    "SimpleAbsSurjection",
                    "SimpleSortSurjection",
                    "SimpleMaxPoolSurjection2d",
                    "VAE",
                    "StochasticPermutation",
                ],
            ),
            (
                "conditioners",
                [
                    "Conditioner",
                    "AbstractConditioner",
                    "ConcatConditioner",
                    "AffineModulation",
                    "HyperLinear",
                ],
            ),
            (
                "reparametrisations",
                [
                    "AbstractReparametrisation",
                    "Reparametrised",
                    "Composed",
                    "CholeskyFactor",
                    "Simplex",
                ],
            ),
        ],
        "cyan",
    ),
]
# (title, caption, chips, the row it points at, dashed); setup is drawn solid.
SIDES = [
    (
        "optimistix",
        "the floor of the root finder: Chandrupatla is an optimistix root finder",
        ["optx.AbstractRootFinder", "optx.ImplicitAdjoint"],
        "strategy",
        True,
    ),
    (
        "setup",
        "builds a map's state from data, once, outside jit",
        ["MixtureGaussianCDF.from_data", "FixedRotation.from_data", "HistogramCDF.fit"],
        "structure",
        False,
    ),
    (
        "flowjax",
        "the floor of every bijection: each is a flowjax bijection on one event",
        ["AbstractBijection", "Coupling", "RationalQuadraticSpline"],
        "structure",
        True,
    ),
    (
        "paramax",
        "where the reparametrisations store their free leaves",
        ["paramax.Parameterize", "paramax.unwrap"],
        "structure",
        True,
    ),
]
NOTE = (
    "models and algorithms over these maps live in gauss-flows-models, geonnax "
    "and argminax"
)
BASE = ["JAX", "Equinox", "flowjax", "paramax", "optimistix", "lineax", "functax"]

THEMES = {
    "light": {
        "rows": {
            "blue": ("#EFF6FF", "#3B82F6", "#1D4ED8"),
            "teal": ("#F0FDFA", "#14B8A6", "#0F766E"),
            "cyan": ("#ECFEFF", "#06B6D4", "#0E7490"),
        },
        "chip": ("#FFFFFF", "#D1D5DB", "#1F2937"),
        "muted": "#6B7280",
        "ink": "#1F2937",
        "divider": "#CBD5E1",
        "base": ("#F3F4F6", "#D1D5DB"),
        "side": ("#F9FAFB", "#9CA3AF"),
        "setup": ("#FFFBEB", "#D97706"),
        "arrow": "#9CA3AF",
    },
    "dark": {
        "rows": {
            "blue": ("#0F1D33", "#3B82F6", "#93C5FD"),
            "teal": ("#042F2E", "#14B8A6", "#5EEAD4"),
            "cyan": ("#0B2429", "#0891B2", "#67E8F9"),
        },
        "chip": ("#111827", "#374151", "#E5E7EB"),
        "muted": "#9CA3AF",
        "ink": "#E5E7EB",
        "divider": "#374151",
        "base": ("#1F2937", "#374151"),
        "side": ("#111827", "#4B5563"),
        "setup": ("#2A1D06", "#F59E0B"),
        "arrow": "#6B7280",
    },
}

WIDTH = 1220
ROW_X, ROW_W, GAP, TOP = 20, 860, 10, 62
CHIP_X0, CHIP_X1 = 72.0, 866.0
SIDE_X, SIDE_W = 920, 280


def chip_width(label: str) -> float:
    """Width of a monospace chip at 12.5 px, as in gaussx's figure."""
    return 7.51 * len(label) + 19.5


def chip(x: float, y: float, label: str, t: dict) -> str:
    fill, stroke, ink = t["chip"]
    w = chip_width(label)
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="22" rx="6" '
        f'fill="{fill}" stroke="{stroke}"/>'
        f'<text x="{x + w / 2:.1f}" y="{y + 15:.1f}" text-anchor="middle" '
        f'font-family="{MONO}" font-size="12.5" fill="{ink}">{escape(label)}</text>'
    )


def text(x: float, y: float, body: str, size: float, fill: str, **kw: str) -> str:
    anchor = kw.get("anchor", "start")
    weight = ' font-weight="700"' if kw.get("bold") else ""
    font = kw.get("font", SANS)
    return (
        f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-family="{font}" '
        f'font-size="{size}"{weight} fill="{fill}">{escape(body)}</text>'
    )


def wrap(words: str, width: int) -> list[str]:
    """Split a caption into lines of about ``width`` characters."""
    lines, line = [], ""
    for w in words.split():
        if line and len(line) + len(w) + 1 > width:
            lines.append(line)
            line = w
        else:
            line = f"{line} {w}".strip()
    return [*lines, line]


def layout_groups(groups: list[tuple[str, list[str]]]) -> tuple[list, float]:
    """Place each group's label and chips; return the items and the height used."""
    items, dy = [], 0.0
    for i, (label, chips) in enumerate(groups):
        if i:
            items.append(("divider", dy + 6, ""))
            dy += 14
        if label:
            items.append(("label", dy + 12, label))
            dy += 18
        x, line = CHIP_X0, 0.0
        for name in chips:
            if x + chip_width(name) > CHIP_X1:
                x, line = CHIP_X0, line + 28
            items.append(("chip", dy + line, (x, name)))
            x += chip_width(name) + 8
        dy += line + 28
    return items, dy


def side_box(side: tuple, y: float, t: dict) -> tuple[str, float]:
    title, caption, chips, _, dashed = side
    lines = wrap(caption, 36)
    h = 60 + 16 * len(lines) + 28 * len(chips)
    fill, stroke = t["setup"] if not dashed else t["side"]
    dash = ' stroke-dasharray="6 5"' if dashed else ""
    out = [
        f'<rect x="{SIDE_X}" y="{y:.1f}" width="{SIDE_W}" height="{h:.1f}" rx="12" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"{dash}/>',
        text(SIDE_X + 16, y + 26, title, 14.5, t["ink"], font=MONO, bold="1"),
    ]
    for i, ln in enumerate(lines):
        out.append(text(SIDE_X + 16, y + 46 + 16 * i, ln, 12, t["muted"]))
    cy = y + 52 + 16 * len(lines)
    for name in chips:
        out.append(chip(SIDE_X + 16, cy, name, t))
        cy += 28
    return "".join(out), h


def build(theme: str) -> str:
    t = THEMES[theme]
    out = [
        f'<defs><marker id="ah-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t["arrow"]}"/></marker></defs>',
        text(ROW_X, 30, "gauss-flows-maps on the role ladder", 17, t["ink"], bold="1"),
        text(ROW_X, 50, NOTE, 12.5, t["muted"]),
    ]
    y = TOP
    rows_y: dict[str, tuple[float, float]] = {}
    for badge, role, grammar, caption, groups, key in ROWS:
        bg, stroke, ink = t["rows"][key]
        items, used = layout_groups(groups)
        height = 52 + used + 4
        rows_y[role] = (y, height)
        out.append(
            f'<rect x="{ROW_X}" y="{y}" width="{ROW_W}" height="{height}" rx="12" '
            f'fill="{bg}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<circle cx="49" cy="{y + 25}" r="13" fill="{stroke}"/>'
            f'<text x="49" y="{y + 30.5}" text-anchor="middle" font-family="{SANS}" '
            f'font-size="16" font-weight="700" fill="#FFFFFF">{badge}</text>'
            f'<text x="72" y="{y + 31}" font-family="{SANS}" font-size="16" '
            f'font-weight="700" fill="{ink}">{role}'
            f'<tspan font-size="13" font-weight="400" fill="{t["muted"]}"> · {grammar}'
            "</tspan></text>"
            + text(ROW_X + ROW_W - 16, y + 31, caption, 13, t["muted"], anchor="end")
        )
        top = y + 46
        for kind, dy, val in items:
            if kind == "divider":
                out.append(
                    f'<path d="M{CHIP_X0} {top + dy:.1f} L{CHIP_X1} {top + dy:.1f}" '
                    f'stroke="{t["divider"]}" stroke-width="1" stroke-dasharray="2 4"/>'
                )
            elif kind == "label":
                out.append(text(CHIP_X0, top + dy, val, 12, ink, bold="1"))
            else:
                x, name = val
                out.append(chip(x, top + dy, name, t))
        y += height + GAP
    base_y = y + 4
    fill, stroke = t["base"]
    names = " · ".join(
        f'<tspan font-weight="700" fill="{t["ink"]}">{escape(n)}</tspan>' for n in BASE
    )
    out.append(
        f'<rect x="{ROW_X}" y="{base_y}" width="{ROW_W}" height="40" rx="10" '
        f'fill="{fill}" stroke="{stroke}"/>'
        f'<text x="{ROW_X + ROW_W / 2}" y="{base_y + 25.5}" text-anchor="middle" '
        f'font-family="{SANS}" font-size="14" fill="{t["muted"]}">'
        f"built on: {names}</text>"
    )
    # the boxes beside the ladder, each next to the row it plugs into
    bottom = TOP
    for side in SIDES:
        row_y, row_h = rows_y[side[3]]
        _, h = side_box(side, 0, t)
        sy = max(row_y if side[3] == "structure" else row_y + row_h / 2 - h / 2, bottom)
        svg, h = side_box(side, sy, t)
        out.append(svg)
        mid = min(sy + h / 2, row_y + row_h - 20)
        out.append(
            f'<path d="M{SIDE_X - 4} {mid:.1f} L{ROW_X + ROW_W + 6} {mid:.1f}" '
            f'stroke="{t["arrow"]}" stroke-width="2" marker-end="url(#ah-{theme})"/>'
        )
        bottom = sy + h + 14
    height = max(base_y + 40, bottom) + 20
    label = (
        "gauss-flows-maps on the GeoStack role ladder: Chandrupatla, an optimistix "
        "root finder, as its one strategy; the methods every map carries, "
        "monotone_inverse, zero_readout and the time-and-control and sphere helpers "
        "as primitives; and the bijections, surjections, conditioners and "
        "reparametrisations as structures, on flowjax and paramax, with the "
        "data-driven constructors as setup."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" '
        f'height="{height:.0f}" viewBox="0 0 {WIDTH} {height:.0f}" role="img" '
        f'aria-label="{escape(label)}">\n'
        "<title>gauss-flows-maps on the role ladder</title>\n"
        + "\n".join(out)
        + "\n</svg>\n"
    )


@app.default
def main() -> None:
    """Write ``gauss_flows_maps_roles-light.svg`` and ``-dark.svg``."""
    for theme in THEMES:
        path = HERE / f"gauss_flows_maps_roles-{theme}.svg"
        path.write_text(build(theme))
        logger.info("wrote {}", path.name)


if __name__ == "__main__":
    app()

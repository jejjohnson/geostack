"""Write gaussx-infer's role ladder as light and dark SVGs.

The layout and palettes follow gaussx-linalg's ladder (``gaussx_linalg_roles/``),
so the gaussx packages' ladders read alike. gaussx-infer has 193 public names, too
many to list, so the ladder shows the main ones of each group and the geostack PR
lists the names left off. The rungs are those of geostack's
``docs/design/skill_tree_gaussx.md``: Gaussians, exponential-family forms,
likelihoods and SDE kernels as models, the quadrature integrators as strategies,
and the GP, state-space, expectation, natural-gradient and ensemble recipes as
algorithms. The structures and primitives are gaussx-linalg's, so those rungs are
dashed. The setup box holds the functions that build a model's state once, placed
by the role-ladder test. Re-run after editing the rows below, from the repo root::

    uv run --no-project --with loguru --with cyclopts \\
        python docs/images/libraries/gaussx_infer_roles/make_svgs.py
"""

from __future__ import annotations

from html import escape
from pathlib import Path

from cyclopts import App
from loguru import logger


HERE = Path(__file__).resolve().parent
app = App(help="Write the gaussx-infer role ladder as light and dark SVGs.")

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

# The rungs of the GeoStack role ladder (the role-ladder skill), top to bottom,
# with gaussx-infer's public names on each. Each row is (badge, role, grammar,
# caption, groups, palette key, borrowed), and each group is (label, chips): the
# label starts a new line and the chips wrap after it.
ROWS = [
    (
        "4",
        "algorithm",
        "the sentence",
        "a recipe that runs the update",
        [
            (
                "GPs",
                [
                    "kronecker_mll",
                    "collapsed_elbo",
                    "sparse_conditional",
                    "matheron_update",
                    "predict_variance",
                ],
            ),
            (
                "Kalman",
                [
                    "kalman_filter",
                    "rts_smoother",
                    "parallel_kalman_filter",
                    "sqrt_kalman_update",
                    "dare",
                ],
            ),
            (
                "nonlinear",
                [
                    "nonlinear_kalman_filter",
                    "sigma_point_kalman_update",
                    "cvi_update_sites",
                ],
            ),
            (
                "expectations",
                [
                    "expected_log_likelihood",
                    "statistical_linear_regression",
                    "ep_tilted_moments",
                ],
            ),
            (
                "natural steps",
                ["blr_full_update", "damped_natural_update", "newton_update"],
            ),
            (
                "ensembles",
                [
                    "enkf_analysis",
                    "etkf_analysis",
                    "localized_kalman_gain",
                    "eki_step",
                    "inflate_rtps",
                ],
            ),
        ],
        "pink",
        False,
    ),
    (
        "3",
        "model",
        "the noun phrase",
        "a distribution, and what it is evaluated with",
        [
            (
                "Gaussians",
                [
                    "GaussianPrior",
                    "GaussianMRF",
                    "BYM2GMRF",
                    "gaussian_log_prob",
                    "gaussian_kl",
                    "conditional",
                    "sample_mvn",
                ],
            ),
            (
                "exp. family",
                ["GaussianExpFam", "mean_cov_to_natural", "natural_to_mean_cov"],
            ),
            (
                "likelihoods",
                [
                    "GaussianLikelihood",
                    "StudentTLikelihood",
                    "BernoulliLikelihood",
                    "PoissonLikelihood",
                ],
            ),
            (
                "SDE kernels",
                ["MaternSDE", "PeriodicSDE", "QuasiPeriodicSDE", "SumSDE"],
            ),
        ],
        "violet",
        False,
    ),
    (
        "2",
        "strategy",
        "the adverb",
        "how to take an expectation",
        [
            (
                "integrators",
                [
                    "GaussHermiteIntegrator",
                    "UnscentedIntegrator",
                    "CubatureIntegrator",
                    "TaylorIntegrator",
                    "MonteCarloIntegrator",
                ],
            ),
        ],
        "blue",
        False,
    ),
    (
        "1",
        "primitive",
        "the verb",
        "none of gaussx-infer's own: gaussx-linalg's",
        [("", ["solve", "logdet", "cholesky", "sqrt", "inv_quad_logdet"])],
        "grey",
        True,
    ),
    (
        "0",
        "structure",
        "the noun",
        "none of gaussx-infer's own: gaussx-linalg's",
        [("", ["Kronecker", "LowRankUpdate", "BlockTriDiag", "SparseOperator"])],
        "grey",
        True,
    ),
]
# Boxes beside the ladder: (title, caption, chips, rung the arrow points at,
# where on that rung's height the box is centred).
SIDES = [
    (
        "matfree · optimistix",
        "Lanczos behind the LOVE variances, trace estimates behind the "
        "stochastic ones, and the Riccati fixed point of dare",
        ["matfree.decomp", "matfree.stochtrace", "optx.fixed_point"],
        "algorithm",
        0.5,
    ),
    (
        "setup",
        "builds a model's state once: a GP cache, a Laplace model, a discretised SDE",
        [
            "build_prediction_cache",
            "love_cache",
            "laplace_model",
            "discretize_mfd",
        ],
        "model",
        0.5,
    ),
]
BASE = [
    "JAX",
    "Equinox",
    "lineax",
    "gaussx-linalg",
    "matfree",
    "optimistix",
    "einx · jaxtyping",
    "NumPy",
]

THEMES = {
    "light": {
        "rows": {
            "amber": ("#FFFBEB", "#F59E0B", "#B45309"),
            "green": ("#F0FDF4", "#22C55E", "#15803D"),
            "pink": ("#FDF2F8", "#EC4899", "#BE185D"),
            "violet": ("#F5F3FF", "#8B5CF6", "#6D28D9"),
            "blue": ("#EFF6FF", "#3B82F6", "#1D4ED8"),
            "teal": ("#F0FDFA", "#14B8A6", "#0F766E"),
            "cyan": ("#ECFEFF", "#06B6D4", "#0E7490"),
            "grey": ("#F9FAFB", "#9CA3AF", "#4B5563"),
        },
        "chip": ("#FFFFFF", "#D1D5DB", "#1F2937"),
        "muted": "#6B7280",
        "ink": "#1F2937",
        "base": ("#F3F4F6", "#D1D5DB"),
        "side": ("#F9FAFB", "#9CA3AF"),
        "arrow": "#9CA3AF",
        "divider": 0.45,
    },
    "dark": {
        "rows": {
            "amber": ("#2A1D08", "#D97706", "#FCD34D"),
            "green": ("#0B2416", "#16A34A", "#86EFAC"),
            "pink": ("#2A1020", "#DB2777", "#F9A8D4"),
            "violet": ("#1E1636", "#7C3AED", "#C4B5FD"),
            "blue": ("#0F1D33", "#3B82F6", "#93C5FD"),
            "teal": ("#0A2421", "#0D9488", "#5EEAD4"),
            "cyan": ("#0B2429", "#0891B2", "#67E8F9"),
            "grey": ("#111827", "#4B5563", "#9CA3AF"),
        },
        "chip": ("#111827", "#374151", "#E5E7EB"),
        "muted": "#9CA3AF",
        "ink": "#E5E7EB",
        "base": ("#1F2937", "#374151"),
        "side": ("#111827", "#4B5563"),
        "arrow": "#6B7280",
        "divider": 0.75,
    },
}

ROW_X, ROW_W, GAP, TOP = 20, 650, 10, 20
LABEL_X, CHIP_X0, CHIP_X1 = 72.0, 180.0, 654.0
SIDE_X, SIDE_W = 690, 250
LINE = 28
GROUP_GAP = 14


def chip_width(label: str) -> float:
    """Width of a monospace chip at 12.5 px, as in gaussx's figure."""
    return 7.51 * len(label) + 19.5


def chip(x: float, y: float, label: str, t: dict) -> str:
    fill, stroke, ink = t["chip"]
    w = chip_width(label)
    return (
        f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="22" rx="6" '
        f'fill="{fill}" stroke="{stroke}"/>'
        f'<text x="{x + w / 2:.1f}" y="{y + 15}" text-anchor="middle" '
        f'font-family="{MONO}" font-size="12.5" fill="{ink}">{escape(label)}</text>'
    )


def wrap(text: str, width: int) -> list[str]:
    """Split ``text`` into lines of at most about ``width`` characters."""
    line, lines = "", []
    for word in text.split():
        if line and len(line) + len(word) + 1 > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return [*lines, line]


def lay_out(groups: list) -> tuple[list, list, list, float]:
    """Place each group's label and chips, with a divider between groups.

    Returns the labels and chips with their offsets below the first chip line,
    the offsets of the dotted dividers, and the height the groups take.
    """
    labels, placed, dividers, dy = [], [], [], 0.0
    for i, (label, chips) in enumerate(groups):
        if i:
            dividers.append(dy + GROUP_GAP / 2 - 4)
            dy += GROUP_GAP
        x0 = CHIP_X0 if label else LABEL_X
        if label:
            labels.append((dy, label))
        x = x0
        for name in chips:
            if x > x0 and x + chip_width(name) > CHIP_X1:
                x, dy = x0, dy + LINE
            placed.append((x, dy, name))
            x += chip_width(name) + 8
        dy += LINE
    return labels, placed, dividers, dy


def side_box(side: tuple, mid: float, t: dict, theme: str) -> tuple[list, float, float]:
    """Draw one dashed side box centred on ``mid``, with an arrow to the ladder."""
    title, caption, chips, _, _ = side
    lines = wrap(caption, 32)
    flow, x, row = [], SIDE_X + 16, 0
    for name in chips:
        if x > SIDE_X + 16 and x + chip_width(name) > SIDE_X + SIDE_W - 14:
            x, row = SIDE_X + 16, row + 1
        flow.append((x, row, name))
        x += chip_width(name) + 8
    height = 60 + 16 * len(lines) + LINE * (row + 1)
    top = mid - height / 2
    fill, stroke = t["side"]
    out = [
        f'<rect x="{SIDE_X}" y="{top}" width="{SIDE_W}" height="{height}" rx="12" '
        f'fill="{fill}" stroke="{stroke}" stroke-dasharray="6 5" stroke-width="1.5"/>'
        f'<text x="{SIDE_X + 16}" y="{top + 28}" font-family="{MONO}" font-size="13.5" '
        f'font-weight="700" fill="{t["ink"]}">{escape(title)}</text>'
    ]
    for i, ln in enumerate(lines):
        out.append(
            f'<text x="{SIDE_X + 16}" y="{top + 48 + 16 * i}" font-family="{SANS}" '
            f'font-size="12.5" fill="{t["muted"]}">{escape(ln)}</text>'
        )
    cy = top + 52 + 16 * len(lines)
    for x, row, name in flow:
        out.append(chip(x, cy + LINE * row, name, t))
    out.append(
        f'<path d="M{SIDE_X - 4} {mid} L{ROW_X + ROW_W + 6} {mid}" '
        f'stroke="{t["arrow"]}" stroke-width="2" marker-end="url(#ah-{theme})"/>'
    )
    return out, top, top + height


def build(theme: str) -> str:
    t = THEMES[theme]
    out = [
        f'<defs><marker id="ah-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t["arrow"]}"/></marker></defs>'
    ]
    y = TOP
    rows_y = {}
    for badge, role, grammar, caption, groups, key, borrowed in ROWS:
        bg, stroke, ink = t["rows"][key]
        labels, placed, dividers, used = lay_out(groups)
        height = 50 + used
        rows_y[role] = (y, height)
        dash = ' stroke-dasharray="6 5"' if borrowed else ""
        out.append(
            f'<rect x="{ROW_X}" y="{y}" width="{ROW_W}" height="{height}" rx="12" '
            f'fill="{bg}" stroke="{stroke}" stroke-width="1.5"{dash}/>'
            f'<circle cx="49" cy="{y + 25}" r="13" fill="{stroke}"/>'
            f'<text x="49" y="{y + 30.5}" text-anchor="middle" font-family="{SANS}" '
            f'font-size="16" font-weight="700" fill="#FFFFFF">{badge}</text>'
            f'<text x="72" y="{y + 31}" font-family="{SANS}" font-size="16" '
            f'font-weight="700" fill="{ink}">{role}'
            f'<tspan font-size="13" font-weight="400" fill="{t["muted"]}"> · {grammar}'
            "</tspan></text>"
            f'<text x="{CHIP_X1}" y="{y + 31}" text-anchor="end" font-family="{SANS}" '
            f'font-size="13" fill="{t["muted"]}">{escape(caption)}</text>'
        )
        for dy in dividers:
            out.append(
                f'<line x1="{LABEL_X}" y1="{y + 44 + dy}" x2="{CHIP_X1}" '
                f'y2="{y + 44 + dy}" stroke="{stroke}" stroke-opacity="{t["divider"]}" '
                'stroke-width="1" stroke-dasharray="2 4"/>'
            )
        for dy, label in labels:
            out.append(
                f'<text x="{LABEL_X}" y="{y + 44 + dy + 15}" '
                f'font-family="{SANS}" font-size="12.5" font-style="italic" '
                f'fill="{t["muted"]}">{escape(label)}</text>'
            )
        for cx, dy, name in placed:
            out.append(chip(cx, y + 44 + dy, name, t))
        y += height + GAP
    # the boxes beside the ladder, each centred on the rung it plugs into
    bottom = y
    for side in SIDES:
        row_y, row_h = rows_y[side[3]]
        drawn, _, end = side_box(side, row_y + row_h * side[4], t, theme)
        out.extend(drawn)
        bottom = max(bottom, end)
    # the "built on" strip, across the full width, wrapping its names
    base_y = bottom + 14
    base_w = SIDE_X + SIDE_W - ROW_X
    fill, stroke = t["base"]
    half = (len(BASE) + 1) // 2
    base_lines = [BASE[:half], BASE[half:]]
    base_h = 22 + 22 * len(base_lines)
    out.append(
        f'<rect x="{ROW_X}" y="{base_y}" width="{base_w}" height="{base_h}" rx="10" '
        f'fill="{fill}" stroke="{stroke}"/>'
    )
    for i, names in enumerate(base_lines):
        bold = " · ".join(
            f'<tspan font-weight="700" fill="{t["ink"]}">{escape(n)}</tspan>'
            for n in names
        )
        lead = "built on: " if i == 0 else ""
        out.append(
            f'<text x="{ROW_X + base_w / 2}" y="{base_y + 27 + 22 * i}" '
            f'text-anchor="middle" font-family="{SANS}" font-size="14" '
            f'fill="{t["muted"]}">{lead}{bold}</text>'
        )
    height = base_y + base_h + 20
    label = (
        "gaussx-infer on the GeoStack role ladder: GP, Kalman, nonlinear, "
        "expectation, natural-gradient and ensemble recipes as algorithms; "
        "Gaussians, exponential-family forms, likelihoods and SDE kernels as "
        "models; the quadrature integrators as strategies; and gaussx-linalg's "
        "primitives and structures, dashed, below. matfree and optimistix sit "
        "beside the algorithms and the setup functions beside the models."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height:.0f}" '
        f'viewBox="0 0 960 {height:.0f}" role="img" aria-label="{escape(label)}">\n'
        "<title>gaussx-infer on the role ladder</title>\n"
        + "\n".join(out)
        + "\n</svg>\n"
    )


@app.default
def main() -> None:
    """Write ``gaussx_infer_roles-light.svg`` and ``-dark.svg``."""
    for theme in THEMES:
        path = HERE / f"gaussx_infer_roles-{theme}.svg"
        path.write_text(build(theme))
        logger.info("wrote {}", path.name)


if __name__ == "__main__":
    app()

"""Write the gaussx workspace's dependency figure as light and dark SVGs.

The three packages of the gaussx workspace, the stack repositories whose library
code imports them, and what the packages build on. Each user card tags the gaussx
packages its library code imports on ``main`` (tests, docs, notebooks and scripts
left out), and names a few of the names it uses most; the edges match
``docs/api/dependency_graph.md``. gridax is drawn dashed because it imports
gaussx-linalg only through its ``jax`` extra. No stack library imports the thin
``gaussx`` package. ``_icon.svg`` is gaussx's ``docs/assets/icon.svg``, copied
unchanged. Re-run after editing the data below, from the repo root::

    uv run --no-project --with loguru --with cyclopts \\
        python docs/images/libraries/gaussx_workspace_ecosystem/make_svgs.py
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from html import escape
from pathlib import Path

from cyclopts import App
from loguru import logger


HERE = Path(__file__).resolve().parent
app = App(help="Write the gaussx workspace's dependency figure as two SVGs.")

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

KINDS = ("sketch", "linalg", "infer")


@dataclass(frozen=True)
class User:
    """One repository whose library code imports the workspace."""

    name: str
    what: str
    imports: frozenset[str]
    uses: tuple[str, str]
    extra: str | None = None


@dataclass(frozen=True)
class Member:
    """One of the workspace's three packages."""

    kind: str
    names: int
    areas: tuple[str, str]
    imports: str


SKETCH, LINALG, INFER = "sketch", "linalg", "infer"
LAYERS = [
    (
        "GeoModels",
        [
            User(
                "plumax",
                "plume models",
                frozenset({LINALG, INFER}),
                ("Kronecker · BlockDiag", "ensemble_covariance"),
            ),
            User(
                "radtrax",
                "radiative transfer",
                frozenset({SKETCH, LINALG, INFER}),
                ("LowRankUpdate · solve", "randomized_svd"),
            ),
            User(
                "sesmax",
                "-core, -ocean, -param",
                frozenset({LINALG, INFER}),
                ("CGSolver", "GaussianPrior"),
            ),
        ],
    ),
    (
        "GeoML",
        [
            User(
                "pyrox",
                "-gauss, -gp, -lgm, -nn, -ssm",
                frozenset({LINALG, INFER}),
                ("GaussianMRF · SDEKernel", "kalman_filter"),
            ),
            User(
                "filterax",
                "ensemble, Kalman filters",
                frozenset({LINALG, INFER}),
                ("etkf_analysis", "LowRankUpdate"),
            ),
            User(
                "kernellib",
                "kernels and their solves",
                frozenset({SKETCH, LINALG}),
                ("KroneckerSum", "rp_cholesky"),
            ),
            User(
                "vardax",
                "variational assimilation",
                frozenset({LINALG, INFER}),
                ("BlockDiag · Kronecker", "linear_gaussian_update"),
            ),
            User(
                "gauss_flows",
                "-models: flows and filters",
                frozenset({LINALG, INFER}),
                ("gaussian_entropy", "LowRankUpdate · trace"),
            ),
            User(
                "manipy",
                "manifold learning",
                frozenset({LINALG}),
                ("SparseOperator", "eigh_generalized"),
            ),
        ],
    ),
    (
        "GeoNumerics",
        [
            User(
                "argminax",
                "minima and their Hessians",
                frozenset({SKETCH, LINALG, INFER}),
                ("LowRankUpdate · solve", "laplace_model"),
            ),
            User(
                "integrix",
                "integrators, ODE filters",
                frozenset({INFER}),
                ("sqrt_kalman_update", "IntegratedWienerSDE"),
            ),
            User(
                "spectraldiffx",
                "spectral solvers",
                frozenset({LINALG}),
                ("DiagonalizedOperator", "kronecker_sum_solve"),
            ),
            User(
                "gridax",
                "C-grid operators",
                frozenset({LINALG}),
                ("MultigridPreconditioner", "MaskedOperator"),
                extra="jax",
            ),
        ],
    ),
]
MEMBERS = [
    Member(
        SKETCH,
        17,
        ("sketches · randomized factors", "pivoted Cholesky"),
        "imports neither of the others",
    ),
    Member(
        LINALG,
        173,
        ("operators · primitives · strategies", "preconditioners · builders · sparse"),
        "imports gaussx-sketch",
    ),
    Member(
        INFER,
        193,
        ("Gaussians · GPs · state space", "quadrature · ensembles · Laplace"),
        "imports gaussx-linalg",
    ),
]
BASE = [
    ("All three", "JAX · Equinox · lineax · jaxtyping · einx"),
    (
        "Added above gaussx-sketch",
        "matfree, NumPy, SciPy (linalg) · optimistix (infer)",
    ),
]

THEMES = {
    "light": {
        "sketch": "#0F766E",
        "linalg": "#4338CA",
        "infer": "#B45309",
        "sketch_fill": "#F0FDFA",
        "linalg_fill": "#EEF2FF",
        "infer_fill": "#FFFBEB",
        "card": "#FFFFFF",
        "line": "#CBD5E1",
        "dash": "#94A3B8",
        "ink": "#1F2937",
        "muted": "#6B7280",
        "box": ("#F9FAFB", "#E5E7EB"),
        "uses": "#334155",
        "off": "#E5E7EB",
        "base": ("#F3F4F6", "#D1D5DB"),
    },
    "dark": {
        "sketch": "#5EEAD4",
        "linalg": "#A5B4FC",
        "infer": "#FCD34D",
        "sketch_fill": "#042F2E",
        "linalg_fill": "#1E1B4B",
        "infer_fill": "#3B2405",
        "card": "#111827",
        "line": "#374151",
        "dash": "#64748B",
        "ink": "#E5E7EB",
        "muted": "#9CA3AF",
        "box": ("#0F172A", "#1F2937"),
        "uses": "#CBD5E1",
        "off": "#334155",
        "base": ("#1F2937", "#374151"),
    },
}

WIDTH = 1240
BOX_X, BOX_W = 16, 1208
COLS, CARD_W, CARD_H, GAP = 6, 186, 118, 12
LEFT = BOX_X + (BOX_W - COLS * CARD_W - (COLS - 1) * GAP) / 2
ROW_LABEL, ROW_GAP = 22, 14
TAG_W, TAG_H, TAG_GAP = 50, 18, 6
MEM_GAP = 44
MEM_W = (COLS * CARD_W + (COLS - 1) * GAP - 2 * MEM_GAP) / 3
MEM_H = 150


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
    """gaussx's icon, with its gradient id made unique per theme."""
    src = (HERE / "_icon.svg").read_text()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", src, re.S)
    assert inner is not None
    body = re.sub(r"<title>.*?</title>", "", inner.group(1), flags=re.S)
    (gid,) = re.findall(r'linearGradient id="([^"]+)"', body)
    body = body.replace(gid, f"gxw-{theme}").strip()
    return (
        f'<svg x="{x:g}" y="{y:g}" width="{size:g}" height="{size:g}" '
        f'viewBox="0 0 128 128">{body}</svg>'
    )


def tag(kind: str, x: float, y: float, on: bool, theme: str) -> str:
    """A package tag: filled in its colour when imported, a faint outline when not."""
    t = THEMES[theme]
    if on:
        fill, stroke, ink = t[f"{kind}_fill"], t[kind], t[kind]
    else:
        fill, stroke, ink = "none", t["off"], t["dash"]
    return (
        f'<rect x="{x:g}" y="{y:g}" width="{TAG_W}" height="{TAG_H}" rx="9" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
        + text(x + TAG_W / 2, y + 13, kind, 11, ink, bold=on, anchor="middle")
    )


def user_card(u: User, x: float, y: float, theme: str) -> str:
    t = THEMES[theme]
    dash = ' stroke-dasharray="6 4"' if u.extra else ""
    stroke = t["dash"] if u.extra else t["line"]
    out = [
        f'<rect x="{x:g}" y="{y:g}" width="{CARD_W}" height="{CARD_H}" rx="12" '
        f'fill="{t["card"]}" stroke="{stroke}" stroke-width="1.5"{dash}/>',
        text(x + 14, y + 24, u.name, 14.5, t["ink"], font=MONO, bold=True),
        text(x + 14, y + 42, u.what, 11.5, t["muted"]),
    ]
    if u.extra:
        out.append(
            text(
                x + CARD_W - 12,
                y + 24,
                f"extra: {u.extra}",
                11.5,
                t["muted"],
                anchor="end",
            )
        )
    for i, kind in enumerate(KINDS):
        out.append(
            tag(kind, x + 14 + i * (TAG_W + TAG_GAP), y + 52, kind in u.imports, theme)
        )
    ly = y + 90
    for line in u.uses:
        out.append(text(x + 14, ly, line, 11.5, t["uses"], font=MONO))
        ly += 17
    return "".join(out)


def member_card(m: Member, x: float, y: float, users: int, theme: str) -> str:
    t = THEMES[theme]
    k = m.kind
    out = [
        f'<rect x="{x:g}" y="{y:g}" width="{MEM_W:g}" height="{MEM_H}" rx="14" '
        f'fill="{t[k + "_fill"]}" stroke="{t[k]}" stroke-width="2"/>',
        text(x + 18, y + 32, f"gaussx-{k}", 17, t["ink"], font=MONO, bold=True),
        text(
            x + MEM_W - 18,
            y + 32,
            f"{m.names} public names",
            12.5,
            t[k],
            bold=True,
            anchor="end",
        ),
        text(x + 18, y + 54, m.imports, 12.5, t["muted"]),
    ]
    ly = y + 84
    for line in m.areas:
        out.append(text(x + 18, ly, line, 13, t["uses"]))
        ly += 19
    out.append(
        text(
            x + 18,
            y + MEM_H - 16,
            f"imported by {users} of the repositories above",
            12.5,
            t[k],
            bold=True,
        )
    )
    return "".join(out)


def arrow(x0: float, x1: float, y: float, kind: str, theme: str) -> str:
    t = THEMES[theme]
    return (
        f'<path d="M{x0:g} {y:g} L{x1:g} {y:g}" fill="none" stroke="{t[kind]}" '
        f'stroke-width="2" marker-end="url(#w-{kind}-{theme})"/>'
    )


def build(theme: str) -> str:
    t = THEMES[theme]
    fill, stroke = t["box"]
    markers = "".join(
        f'<marker id="w-{k}-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t[k]}"/></marker>'
        for k in KINDS
    )
    # the users, one row per layer
    top = 16
    rows_h = sum(ROW_LABEL + CARD_H + ROW_GAP for _ in LAYERS)
    users_h = 46 + rows_h + 4
    out = [
        f"<defs>{markers}</defs>",
        f'<rect x="{BOX_X}" y="{top}" width="{BOX_W}" height="{users_h}" rx="16" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>',
        text(
            BOX_X + 20,
            top + 31,
            "Who imports the gaussx packages",
            16,
            t["ink"],
            bold=True,
        ),
        text(
            BOX_X + BOX_W - 20,
            top + 31,
            "a filled tag: the repository's library code imports that package on main; "
            "dashed: only through an extra",
            12.5,
            t["muted"],
            anchor="end",
        ),
    ]
    y = top + 46
    counts = dict.fromkeys(KINDS, 0)
    for layer, users in LAYERS:
        out.append(text(LEFT, y + 14, layer, 12.5, t["muted"], bold=True))
        y += ROW_LABEL
        for i, u in enumerate(users):
            out.append(user_card(u, LEFT + i * (CARD_W + GAP), y, theme))
            for kind in u.imports:
                counts[kind] += 1
        y += CARD_H + ROW_GAP
    # the workspace: three packages in a chain
    wy = top + users_h + 16
    ws_h = 46 + MEM_H + 14 + 44 + 18
    out += [
        f'<rect x="{BOX_X}" y="{wy}" width="{BOX_W}" height="{ws_h}" rx="16" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>',
        icon(BOX_X + 18, wy + 12, 26, theme),
        text(BOX_X + 52, wy + 31, "The gaussx workspace", 16, t["ink"], bold=True),
        text(
            BOX_X + BOX_W - 20,
            wy + 31,
            "an arrow points at the package that is imported",
            12.5,
            t["muted"],
            anchor="end",
        ),
    ]
    my = wy + 46
    xs = [LEFT + i * (MEM_W + MEM_GAP) for i in range(3)]
    for m, x in zip(MEMBERS, xs, strict=True):
        out.append(member_card(m, x, my, counts[m.kind], theme))
    mid = my + MEM_H / 2
    out.append(arrow(xs[1], xs[0] + MEM_W + 3, mid, "linalg", theme))
    out.append(arrow(xs[2], xs[1] + MEM_W + 3, mid, "infer", theme))
    # the thin package that re-exports the three
    gy = my + MEM_H + 14
    gw = 3 * MEM_W + 2 * MEM_GAP
    out += [
        f'<rect x="{LEFT:g}" y="{gy}" width="{gw:g}" height="44" rx="12" '
        f'fill="none" stroke="{t["dash"]}" stroke-width="1.5" stroke-dasharray="6 4"/>',
        text(LEFT + 18, gy + 27, "gaussx", 14.5, t["ink"], font=MONO, bold=True),
        text(
            LEFT + 90,
            gy + 27,
            "re-exports every name of the three under import gaussx, for notebooks; "
            "no repository above imports it",
            12.5,
            t["muted"],
        ),
    ]
    # what the workspace builds on
    by = wy + ws_h + 16
    bfill, bstroke = t["base"]
    widths = [(BOX_W - 14) * 0.42, (BOX_W - 14) * 0.58]
    x = BOX_X
    for (head, names), w in zip(BASE, widths, strict=True):
        out.append(
            f'<rect x="{x:g}" y="{by}" width="{w:g}" height="58" rx="12" '
            f'fill="{bfill}" stroke="{bstroke}"/>'
            + text(x + 18, by + 24, head, 13.5, t["ink"], bold=True)
            + text(x + 18, by + 44, names, 13, t["muted"])
        )
        x += w + 14
    height = by + 58 + 16
    label = (
        "The three packages of the gaussx workspace and the thirteen stack "
        "repositories whose library code imports them. gaussx-sketch is imported "
        f"by {counts[SKETCH]}, gaussx-linalg by {counts[LINALG]} (gridax only "
        f"through an extra) and gaussx-infer by {counts[INFER]}. gaussx-infer imports "
        "gaussx-linalg, which imports gaussx-sketch; the thin gaussx package "
        "re-exports all three and no stack library imports it."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(label)}">\n'
        "<title>Who imports the gaussx workspace</title>\n"
        + "\n".join(out)
        + "\n</svg>\n"
    )


@app.default
def main() -> None:
    """Write ``gaussx_workspace_ecosystem-light.svg`` and ``-dark.svg``."""
    for theme in THEMES:
        path = HERE / f"gaussx_workspace_ecosystem-{theme}.svg"
        path.write_text(build(theme))
        logger.info("wrote {}", path.name)


if __name__ == "__main__":
    app()

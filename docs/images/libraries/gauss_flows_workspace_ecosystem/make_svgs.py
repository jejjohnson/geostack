"""Write the gauss_flows workspace's dependency figure as light and dark SVGs.

The two packages of the gauss_flows workspace, the libraries that import them and
what they build on. The edges are the ``import`` lines and ``dependencies`` on
each repository's ``main``, and match ``docs/api/dependency_graph.md``: geonnax
and pyrox-nn import gauss-flows-maps, and gauss-flows-models imports it too.
Two users are drawn dashed because they have no import edge in the graph:
sesmax-core declares gauss-flows-maps but only its docs and tests use it, and
pyrox-flows, pyrox-gp and pyrox-ssm still pin the single ``gauss-flows`` package
from before the split (their move is pyrox#598). ``_icon*.svg`` are gauss_flows's
``docs/assets/icon*.svg``, copied unchanged. Re-run after editing the data
below, from the repo root::

    uv run --no-project --with loguru --with cyclopts \\
        python docs/images/libraries/gauss_flows_workspace_ecosystem/make_svgs.py
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from html import escape
from pathlib import Path

from cyclopts import App
from loguru import logger


HERE = Path(__file__).resolve().parent
app = App(help="Write the gauss_flows workspace's dependency figure as two SVGs.")

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


@dataclass(frozen=True)
class User:
    """One card on top: a package that uses the workspace, and what it takes."""

    name: str
    what: str
    uses: tuple[str, ...]
    target: str
    dashed: bool = False


@dataclass(frozen=True)
class Member:
    """One of the workspace's two packages."""

    name: str
    icon: str
    layer: str
    modules: tuple[str, ...]
    imports: str


USERS = [
    User(
        "geonnax",
        "neural fields and layers",
        ("conditioning: AffineModulation,", "ConcatConditioner, HyperLinear"),
        "maps",
    ),
    User(
        "pyrox-nn",
        "Bayesian networks",
        ("the conditioners, and", "Reparametrised and Composed"),
        "maps",
    ),
    User(
        "sesmax-core",
        "Earth-system model core",
        ("declares it; Reparametrised", "appears only in docs and tests"),
        "maps",
        dashed=True,
    ),
    User(
        "pyrox, three packages",
        "pyrox-flows, -gp and -ssm",
        ("still pin gauss-flows 0.1.9,", "from before the split: pyrox#598"),
        "models",
        dashed=True,
    ),
]
MAPS = Member(
    "gauss-flows-maps",
    "-maps",
    "Core · tier 1",
    ("bijections · surjections · conditioning", "reparam · monotone · sphere"),
    "imports functax among the stack's libraries",
)
MODELS = Member(
    "gauss-flows-models",
    "-models",
    "GeoML · tier 0",
    ("flows · inference · distributions", "filters · info_theory"),
    "imports gauss-flows-maps and gaussx",
)
BASE = [
    ("Core", "functax (maps) · gaussx (models)"),
    (
        "Foundations",
        "JAX · Equinox · flowjax · paramax · optimistix · lineax · diffrax",
    ),
]

THEMES = {
    "light": {
        "maps": "#0F766E",
        "models": "#4338CA",
        "maps_fill": "#F0FDFA",
        "models_fill": "#EEF2FF",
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
        "maps": "#5EEAD4",
        "models": "#A5B4FC",
        "maps_fill": "#042F2E",
        "models_fill": "#1E1B4B",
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

WIDTH = 1000
BOX_X, BOX_Y, BOX_W, BOX_H = 16, 16, 968, 400
TOP_Y, TOP_H, TOP_W, GAP = 62, 112, 224, 14
LOW_Y, LOW_H = 248, 150
LEFT = BOX_X + (BOX_W - 4 * TOP_W - 3 * GAP) / 2
MAPS_X, MAPS_W = LEFT, 3 * TOP_W + 2 * GAP - 236
MODELS_X = LEFT + 3 * (TOP_W + GAP) - 120
MODELS_W = LEFT + 4 * TOP_W + 3 * GAP - MODELS_X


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


def icon(suffix: str, x: float, y: float, size: float, theme: str) -> str:
    """One package's icon, with its gradient id made unique."""
    src = (HERE / f"_icon{suffix}.svg").read_text()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", src, re.S)
    assert inner is not None
    body = re.sub(r"<title>.*?</title>", "", inner.group(1), flags=re.S)
    (gid,) = re.findall(r'linearGradient id="([^"]+)"', body)
    body = body.replace(gid, f"gfw{suffix}-{theme}").strip()
    return (
        f'<svg x="{x:g}" y="{y:g}" width="{size:g}" height="{size:g}" '
        f'viewBox="0 0 128 128">{body}</svg>'
    )


def user_card(u: User, x: float, theme: str) -> str:
    t = THEMES[theme]
    dash = ' stroke-dasharray="6 4"' if u.dashed else ""
    stroke = t["dash"] if u.dashed else t["line"]
    out = [
        f'<rect x="{x:g}" y="{TOP_Y}" width="{TOP_W}" height="{TOP_H}" rx="12" '
        f'fill="{t["card"]}" stroke="{stroke}" stroke-width="1.5"{dash}/>',
        text(x + 14, TOP_Y + 26, u.name, 14.5, t["ink"], font=MONO, bold=True),
        text(x + 14, TOP_Y + 45, u.what, 12.5, t["muted"]),
    ]
    ly = TOP_Y + 72
    colour = t["muted"] if u.dashed else t["uses"]
    for line in u.uses:
        out.append(text(x + 14, ly, line, 12, colour))
        ly += 18
    return "".join(out)


def member_card(m: Member, x: float, w: float, kind: str, theme: str) -> str:
    t = THEMES[theme]
    out = [
        f'<rect x="{x:g}" y="{LOW_Y}" width="{w:g}" height="{LOW_H}" rx="14" '
        f'fill="{t[kind + "_fill"]}" stroke="{t[kind]}" stroke-width="2"/>',
        icon(m.icon, x + 16, LOW_Y + 16, 56, theme),
        text(x + 86, LOW_Y + 38, m.name, 17, t["ink"], font=MONO, bold=True),
        text(x + 86, LOW_Y + 60, m.layer, 13, t[kind], bold=True),
    ]
    ly = LOW_Y + 92
    for line in m.modules:
        out.append(text(x + 18, ly, line, 13, t["uses"], font=MONO))
        ly += 19
    out.append(text(x + 18, ly + 6, m.imports, 12, t["muted"]))
    return "".join(out)


def arrow(d: str, kind: str, dashed: bool, theme: str) -> str:
    t = THEMES[theme]
    colour = t["dash"] if dashed else t[kind]
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    marker = f"w-{'dash' if dashed else kind}-{theme}"
    return (
        f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="2"{dash} '
        f'stroke-linejoin="round" marker-end="url(#{marker})"/>'
    )


def build(theme: str) -> str:
    t = THEMES[theme]
    fill, stroke = t["box"]
    markers = "".join(
        f'<marker id="w-{k}-{theme}" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{t[k]}"/></marker>'
        for k in ("maps", "models", "dash")
    )
    out = [
        f"<defs>{markers}</defs>",
        f'<rect x="{BOX_X}" y="{BOX_Y}" width="{BOX_W}" height="{BOX_H}" rx="16" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>',
        icon("", BOX_X + 18, BOX_Y + 12, 26, theme),
        text(
            BOX_X + 52, BOX_Y + 31, "The gauss_flows workspace", 16, t["ink"], bold=True
        ),
        text(
            BOX_X + BOX_W - 20,
            BOX_Y + 31,
            "an arrow points at the package that is imported; dashed: no import edge",
            12.5,
            t["muted"],
            anchor="end",
        ),
    ]
    xs = [LEFT + i * (TOP_W + GAP) for i in range(4)]
    for u, x in zip(USERS, xs, strict=True):
        cx = x + TOP_W / 2
        if u.target == "maps":
            end_x = min(cx, MAPS_X + MAPS_W - 30)
            d = (
                f"M{cx:g} {TOP_Y + TOP_H} L{cx:g} {TOP_Y + TOP_H + 26} "
                f"L{end_x:g} {TOP_Y + TOP_H + 26} L{end_x:g} {LOW_Y - 3}"
            )
        else:
            d = f"M{cx:g} {TOP_Y + TOP_H} L{cx:g} {LOW_Y - 3}"
        out.append(arrow(d, u.target, u.dashed, theme))
        out.append(user_card(u, x, theme))
    # gauss-flows-models imports gauss-flows-maps
    mid = LOW_Y + 26
    out.append(
        arrow(
            f"M{MODELS_X:g} {mid} L{MAPS_X + MAPS_W + 3:g} {mid}",
            "models",
            False,
            theme,
        )
    )
    out.append(member_card(MAPS, MAPS_X, MAPS_W, "maps", theme))
    out.append(member_card(MODELS, MODELS_X, MODELS_W, "models", theme))
    # what the workspace builds on
    by = BOX_Y + BOX_H + 16
    fill, stroke = t["base"]
    widths = [(BOX_W - 14) * 0.36, (BOX_W - 14) * 0.64]
    x = BOX_X
    for (head, names), w in zip(BASE, widths, strict=True):
        out.append(
            f'<rect x="{x:g}" y="{by}" width="{w:g}" height="58" rx="12" '
            f'fill="{fill}" stroke="{stroke}"/>'
            + text(x + 18, by + 24, head, 13.5, t["ink"], bold=True)
            + text(x + 18, by + 44, names, 13, t["muted"])
        )
        x += w + 14
    height = by + 58 + 16
    label = (
        "The two packages of the gauss_flows workspace and who imports them. "
        "geonnax and pyrox-nn import gauss-flows-maps, and gauss-flows-models "
        "imports it too; sesmax-core declares it without importing it, and "
        "pyrox-flows, pyrox-gp and pyrox-ssm still pin the package from before "
        "the split. gauss-flows-maps builds on functax, gauss-flows-models on gaussx."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(label)}">\n'
        "<title>The packages of the gauss_flows workspace</title>\n"
        + "\n".join(out)
        + "\n</svg>\n"
    )


@app.default
def main() -> None:
    """Write ``gauss_flows_workspace_ecosystem-light.svg`` and ``-dark.svg``."""
    for theme in THEMES:
        path = HERE / f"gauss_flows_workspace_ecosystem-{theme}.svg"
        path.write_text(build(theme))
        logger.info("wrote {}", path.name)


if __name__ == "__main__":
    app()

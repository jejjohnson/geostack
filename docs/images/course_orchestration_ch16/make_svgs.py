# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the provenance figure of orchestration chapter 16, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_orchestration_ch16/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows provenance-light.svg or provenance-dark.svg to match the theme. The identities are the chapter's
build output for the 14 October scene (shortened to 8 characters).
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
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 10.5px; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.muted {{ fill: {muted}; }}
.top {{ fill: {physics_band}; stroke: {physics}; stroke-width: 1.4; }}
.run {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.3; }}
.ing {{ fill: {surface}; stroke: {line}; stroke-width: 1.2; }}
.bar-data {{ fill: {data}; }} .bar-fit {{ fill: {fit}; }} .bar-describe {{ fill: {describe}; }} .bar-muted {{ fill: {muted}; }}
.bname {{ font-size: 12.5px; font-weight: 650; }}
.bsub {{ font-size: 10.5px; fill: {muted}; }}
.idt {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; fill: {describe}; }}
.check {{ font-size: 10.5px; fill: {physics}; }}
.edge {{ stroke: {muted}; stroke-width: 1.2; fill: none; }}
.group {{ fill: none; stroke: {line}; stroke-width: 1.2; stroke-dasharray: 5 3; }}
.glab {{ font-size: 10.5px; font-weight: 600; letter-spacing: 0.06em; fill: {muted}; }}
.tag {{ fill: {flag_band}; stroke: {flag}; stroke-width: 1.1; stroke-dasharray: 4 2; }}
.tagt {{ font-size: 10.5px; fill: {flag}; }}
.tagb {{ font-size: 10.5px; font-weight: 650; fill: {flag}; }}
"""

STEM = "provenance"
W = 780
out: list[str] = []
add = out.append
add('<text class="kicker" x="16" y="22">THE 14 OCTOBER PLUME · WALKED BACK</text>')
add('<text class="title" x="16" y="42">One number, six identities, six checks</text>')
add(
    '<text class="sub" x="16" y="60">Each identity is computed from content, so an audit can compute it again instead of trusting it.</text>'
)
# the plume and the run
add('<rect class="top" x="250" y="78" width="280" height="44" rx="8"/>')
add(
    '<text class="bname" x="390" y="97" text-anchor="middle">Plume · 115.44 kg/h · 434 px</text>'
)
add(
    '<text class="bsub" x="390" y="113" text-anchor="middle">S2B_MSIL1C_20261014T172529_T13SGR</text>'
)
add('<path class="edge" d="M390,122 L390,142"/>')
add('<rect class="run" x="250" y="142" width="280" height="40" rx="8"/>')
add('<text class="bname" x="390" y="161" text-anchor="middle">Run record</text>')
add(
    '<text class="bsub" x="390" y="175" text-anchor="middle">one row in the records database</text>'
)
ING = [
    ("data", "Data 𝒟ₛ", "array store snapshot", "8a952fe7", "open the snapshot"),
    (
        "fit",
        "Chain p_pre",
        "pipeline_hash",
        "87b2b176",
        "re-hash the stored definition",
    ),
    (
        "fit",
        "Model θ",
        "hash of the weights",
        "e00e5eb9",
        "registry re-hashes the bytes",
    ),
    (
        "fit",
        "Chain p_post",
        "pipeline_hash",
        "4cc37cf3",
        "re-hash the stored definition",
    ),
    (
        "describe",
        "Configuration κ",
        "hash of the composed config",
        "0b373c48",
        "re-hash the stored κ",
    ),
    (
        "muted",
        "Code, environment",
        "recorded versions",
        "numpy 2.5.5 · pipekit-ops 0.4.2",
        "compare with the lockfile",
    ),
]
BW, BH = 236, 78
add('<path class="edge" d="M390,182 L390,206"/>')
add(
    f'<rect class="group" x="8" y="206" width="{W - 16}" height="{2 * BH + 26 + 48}" rx="10"/>'
)
add(
    '<text class="glab" x="20" y="224">THE FIVE INGREDIENTS AND THE ENVIRONMENT, EACH BY AN IDENTITY</text>'
)
for i, (bar, name, sub, ident, check) in enumerate(ING):
    col, row = i % 3, i // 3
    x = 16 + col * (BW + 18)
    y = 236 + row * (BH + 26)
    cx = x + BW / 2
    add(f'<rect class="ing" x="{x}" y="{y}" width="{BW}" height="{BH}" rx="8"/>')
    add(f'<rect class="bar-{bar}" x="{x}" y="{y}" width="5" height="{BH}" rx="2.5"/>')
    add(f'<text class="bname" x="{x + 16}" y="{y + 20}">{escape(name)}</text>')
    add(f'<text class="bsub" x="{x + 16}" y="{y + 35}">{escape(sub)}</text>')
    add(f'<text class="idt" x="{x + 16}" y="{y + 52}">{escape(ident)}</text>')
    add(f'<text class="check" x="{x + 16}" y="{y + 68}">✓ {escape(check)}</text>')
# the tag that stood where the model's hash should be
gy = 206 + 2 * BH + 26 + 48 + 14
add(f'<rect class="tag" x="16" y="{gy}" width="{W - 32}" height="44" rx="7"/>')
add(
    f'<text class="tagb" x="28" y="{gy + 18}">Not an identity: the tag "production"</text>'
)
add(
    f'<text class="tagt" x="28" y="{gy + 34}">It named e00e5eb9 on 14 October and the retrained model from 3 November, so a rerun by tag gave +7.0 %.</text>'
)
H = gy + 60
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="The 14 October plume of 115.44 kg/h points to its run record, which points to six identities: the data snapshot, the pre chain hash, '
    'the model hash, the post chain hash, the configuration hash and the code versions, each with the check an audit runs. A note says the tag production moved on 3 November.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

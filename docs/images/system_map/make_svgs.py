# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the two drawn figures of the system map, as light and dark SVGs.

Run from the repo root: python docs/images/system_map/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the
page shows <name>-light.svg or <name>-dark.svg to match the theme. The figures are
the whole tree (geoknowledge, geobench, GeoStack and the five uses) and where
geoapps sits beside it.
"""

from __future__ import annotations

from pathlib import Path


HERE = Path(__file__).parent

PALETTES = {
    "light": dict(
        ink="#1b2328",
        muted="#5b6b74",
        surface="#ffffff",
        flag="#b4442f",
        kb="#2f4b5d",
        kb_band="#e2e9ee",
        bench="#74569f",
        bench_band="#ece6f4",
        stack="#23796d",
        stack_band="#ddeeea",
        res="#9c6318",
        res_band="#f3e8d6",
        use="#5d6a72",
        use_band="#e8ecee",
    ),
    "dark": dict(
        ink="#e4eaed",
        muted="#94a4ac",
        surface="#172026",
        flag="#e07a62",
        kb="#7ea2b9",
        kb_band="#19252d",
        bench="#ae92d9",
        bench_band="#231d2e",
        stack="#55b9aa",
        stack_band="#142d29",
        res="#d79f50",
        res_band="#2f2618",
        use="#a3b1b9",
        use_band="#191f23",
    ),
}

STYLE = """
text {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; fill: {ink}; }}
.bx rect {{ stroke-width: 2; }}
.bx .t {{ font-size: 17px; font-weight: 600; }}
.bx .s {{ font-size: 12.5px; fill: {muted}; }}
.c-kb rect {{ fill: {kb_band}; stroke: {kb}; }} .c-kb .t {{ fill: {kb}; }}
.c-bench rect {{ fill: {bench_band}; stroke: {bench}; }} .c-bench .t {{ fill: {bench}; }}
.c-stack rect {{ fill: {stack_band}; stroke: {stack}; }} .c-stack .t {{ fill: {stack}; }}
.c-res rect {{ fill: {res_band}; stroke: {res}; }} .c-res .t {{ fill: {res}; }}
.c-use rect {{ fill: {use_band}; stroke: {use}; }}
.bx rect.nb {{ stroke-dasharray: 5 4; fill: none; }}
.ln {{ fill: none; stroke: {muted}; stroke-width: 1.7; }}
.ln.res {{ stroke: {res}; }} .ln.flag {{ stroke: {flag}; }} .ln.bench {{ stroke: {bench}; }}
.ln.stack {{ stroke: {stack}; }} .ln.kb {{ stroke: {kb}; }}
.dash {{ stroke-dasharray: 6 5; }}
.lab {{ font-size: 12.5px; fill: {muted}; }}
.lab.res {{ fill: {res}; }} .lab.flag {{ fill: {flag}; }} .lab.bench {{ fill: {bench}; }}
.lab.stack {{ fill: {stack}; }} .lab.kb {{ fill: {kb}; }}
.ah {{ fill: {muted}; }} .ah.res {{ fill: {res}; }} .ah.flag {{ fill: {flag}; }}
.ah.bench {{ fill: {bench}; }} .ah.stack {{ fill: {stack}; }} .ah.kb {{ fill: {kb}; }}
"""

# Each figure: (name, viewBox, the claim it makes, its markup with classes the style colours).
FIGURES = [
    (
        "tree",
        "0 -28 1000 610",
        "Research proposes to geobench; geobench lets what passes into geoknowledge and sends failures back to research as gaps. geoknowledge gives GeoStack a spec and code sketch, GeoStack gives geobench code to run, and the entry links back to the code. Four uses (library, consulting, teaching, agents) read geoknowledge, and every question they cannot answer goes to research as a gap.",
        """<defs>
<marker id="a0" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah" d="M0,0L10,5L0,10z"/></marker>
<marker id="a1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah res" d="M0,0L10,5L0,10z"/></marker>
<marker id="a2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah flag" d="M0,0L10,5L0,10z"/></marker>
<marker id="a3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah bench" d="M0,0L10,5L0,10z"/></marker>
<marker id="a4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah stack" d="M0,0L10,5L0,10z"/></marker>
<marker id="a5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah kb" d="M0,0L10,5L0,10z"/></marker>
</defs>

<!-- regression loop on the bench -->
<path class="ln bench" d="M455,30 C455,-14 545,-14 545,28" marker-end="url(#a3)"/>
<text class="lab bench" x="500" y="-14" text-anchor="middle">re-runs when a pin moves</text>

<!-- top row boxes -->
<g class="bx c-res"><rect x="30" y="30" width="230" height="90" rx="10"/><text class="t" x="145" y="62" text-anchor="middle">research</text><text class="s" x="145" y="84" text-anchor="middle">find gaps, extend</text><text class="s" x="145" y="102" text-anchor="middle">the one use that writes</text></g>
<g class="bx c-bench"><rect x="385" y="30" width="230" height="90" rx="10"/><text class="t" x="500" y="62" text-anchor="middle">geobench</text><text class="s" x="500" y="84" text-anchor="middle">the gate: does it work</text><text class="s" x="500" y="102" text-anchor="middle">on a known truth?</text></g>
<g class="bx c-stack"><rect x="740" y="30" width="230" height="90" rx="10"/><text class="t" x="855" y="62" text-anchor="middle">GeoStack</text><text class="s" x="855" y="84" text-anchor="middle">how: the libraries</text><text class="s" x="855" y="102" text-anchor="middle">that run each method</text></g>

<!-- research to bench, bench back -->
<line class="ln res" x1="262" y1="62" x2="381" y2="62" marker-end="url(#a1)"/>
<text class="lab res" x="321" y="54" text-anchor="middle">proposes</text>
<line class="ln flag dash" x1="383" y1="96" x2="264" y2="96" marker-end="url(#a2)"/>
<text class="lab flag" x="323" y="114" text-anchor="middle">fails: still a gap</text>

<!-- stack to bench -->
<line class="ln stack" x1="738" y1="62" x2="619" y2="62" marker-end="url(#a4)"/>
<text class="lab stack" x="678" y="54" text-anchor="middle">code to run</text>

<!-- bench to kb -->
<line class="ln bench" x1="500" y1="122" x2="500" y2="236" marker-end="url(#a3)"/>
<text class="lab bench" x="510" y="172">passes: its metrics</text>
<text class="lab bench" x="510" y="188">become evidence</text>

<!-- kb box -->
<g class="bx c-kb"><rect x="320" y="240" width="360" height="104" rx="12"/><text class="t" x="500" y="276" text-anchor="middle" style="font-size:21px">geoknowledge</text><text class="s" x="500" y="300" text-anchor="middle">what &amp; why: methods, notation, questions</text><text class="s" x="500" y="319" text-anchor="middle">the single source</text></g>

<!-- kb to stack: spec, and link back -->
<line class="ln kb" x1="660" y1="240" x2="826" y2="124" marker-end="url(#a5)"/>
<text class="lab kb" x="742" y="168" text-anchor="end">spec + code sketch</text>
<line class="ln stack dash" x1="872" y1="124" x2="684" y2="300" marker-end="url(#a4)"/>
<text class="lab stack" x="800" y="246">entry links to</text>
<text class="lab stack" x="800" y="262">file · name · line</text>

<!-- read bus -->
<line class="ln" x1="500" y1="346" x2="500" y2="400"/>
<line class="ln" x1="128" y1="400" x2="872" y2="400"/>
<line class="ln" x1="128" y1="400" x2="128" y2="466" marker-end="url(#a0)"/>
<line class="ln" x1="374" y1="400" x2="374" y2="466" marker-end="url(#a0)"/>
<line class="ln" x1="626" y1="400" x2="626" y2="466" marker-end="url(#a0)"/>
<line class="ln" x1="872" y1="400" x2="872" y2="466" marker-end="url(#a0)"/>
<text class="lab" x="512" y="388">read</text>

<!-- uses -->
<g class="bx c-use"><rect x="20" y="470" width="216" height="90" rx="10"/><text class="t" x="128" y="502" text-anchor="middle">my library</text><text class="s" x="128" y="524" text-anchor="middle">look a method up,</text><text class="s" x="128" y="542" text-anchor="middle">get it back</text></g>
<g class="bx c-use"><rect x="266" y="470" width="216" height="90" rx="10"/><text class="t" x="374" y="502" text-anchor="middle">consulting</text><text class="s" x="374" y="524" text-anchor="middle">a client's question</text><text class="s" x="374" y="542" text-anchor="middle">turned into a plan</text></g>
<g class="bx c-use"><rect x="518" y="470" width="216" height="90" rx="10"/><text class="t" x="626" y="502" text-anchor="middle">teaching</text><text class="s" x="626" y="524" text-anchor="middle">courses, and tutoring</text><text class="s" x="626" y="542" text-anchor="middle">a student's equation</text></g>
<g class="bx c-use"><rect x="764" y="470" width="216" height="90" rx="10"/><text class="t" x="872" y="502" text-anchor="middle">agents</text><text class="s" x="872" y="524" text-anchor="middle">skills look letters</text><text class="s" x="872" y="542" text-anchor="middle">and methods up</text></g>

<!-- gaps back to research -->
<path class="ln res dash" d="M60,468 V124" marker-end="url(#a1)"/>
<text class="lab res" x="72" y="300">every question</text>
<text class="lab res" x="72" y="316">a use can't answer</text>
<text class="lab res" x="72" y="332">is a gap</text>""",
    ),
    (
        "geoapps",
        "0 0 1000 470",
        "geoknowledge's methane campaign defines geoapps' six apps; GeoStack runs inside geoapps only through steps; people give verdicts in the Labeller; frozen label sets could become real-truth scenarios for geobench, which is not built; dismissals and rejected detections are gaps for research.",
        """<defs>
<marker id="b0" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah" d="M0,0L10,5L0,10z"/></marker>
<marker id="b1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah res" d="M0,0L10,5L0,10z"/></marker>
<marker id="b3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah bench" d="M0,0L10,5L0,10z"/></marker>
<marker id="b4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah stack" d="M0,0L10,5L0,10z"/></marker>
<marker id="b5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah kb" d="M0,0L10,5L0,10z"/></marker>
</defs>
<g class="bx c-kb"><rect x="20" y="30" width="220" height="80" rx="10"/><text class="t" x="130" y="62" text-anchor="middle">geoknowledge</text><text class="s" x="130" y="84" text-anchor="middle">the methane campaign</text><text class="s" x="130" y="100" text-anchor="middle">and the geo-apps course</text></g>
<g class="bx c-stack"><rect x="390" y="10" width="220" height="80" rx="10"/><text class="t" x="500" y="42" text-anchor="middle">GeoStack</text><text class="s" x="500" y="64" text-anchor="middle">plumax.pipelines.EmitPlumes,</text><text class="s" x="500" y="80" text-anchor="middle">fit_persistence</text></g>
<g class="bx c-bench"><rect x="760" y="30" width="220" height="80" rx="10"/><text class="t" x="870" y="62" text-anchor="middle">geobench</text><text class="s" x="870" y="84" text-anchor="middle">the real-truth rung,</text><text class="s" x="870" y="100" text-anchor="middle">empty today</text></g>
<g class="bx c-res"><rect x="250" y="150" width="500" height="170" rx="12"/><text class="t" x="500" y="180" text-anchor="middle" style="font-size:20px">geoapps</text><text class="s" x="500" y="200" text-anchor="middle">one database · one writer · nothing predicted goes downstream</text></g>
<g class="bx c-use"><rect x="270" y="215" width="146" height="40" rx="7"/><text x="343" y="240" text-anchor="middle" style="font-size:13.5px">Explorer</text></g>
<g class="bx c-use"><rect x="427" y="215" width="146" height="40" rx="7"/><text x="500" y="240" text-anchor="middle" style="font-size:13.5px;font-weight:600">Labeller</text></g>
<g class="bx c-use"><rect x="584" y="215" width="146" height="40" rx="7"/><text x="657" y="240" text-anchor="middle" style="font-size:13.5px">Watchlist</text></g>
<g class="bx c-use"><rect x="270" y="264" width="146" height="40" rx="7"/><text x="343" y="289" text-anchor="middle" style="font-size:13.5px">Attribution</text></g>
<g class="bx c-use"><rect x="427" y="264" width="146" height="40" rx="7" class="nb"/><text x="500" y="289" text-anchor="middle" style="font-size:13.5px">Model lab</text></g>
<g class="bx c-use"><rect x="584" y="264" width="146" height="40" rx="7" class="nb"/><text x="657" y="289" text-anchor="middle" style="font-size:13.5px">Research</text></g>
<line class="ln kb" x1="200" y1="112" x2="300" y2="148" marker-end="url(#b5)"/>
<text class="lab kb" x="252" y="106">defines</text><text class="lab kb" x="252" y="121">the six phases</text>
<line class="ln stack" x1="500" y1="92" x2="500" y2="148" marker-end="url(#b4)"/>
<text class="lab stack" x="510" y="124">only through steps, never the API</text>
<line class="ln bench dash" x1="700" y1="148" x2="800" y2="112" marker-end="url(#b3)"/>
<text class="lab bench" x="770" y="140">frozen label sets</text>
<text class="lab bench" x="770" y="156">as truth (not built)</text>
<g class="bx c-use"><rect x="400" y="390" width="200" height="60" rx="10"/><text class="t" x="500" y="418" text-anchor="middle">people</text><text class="s" x="500" y="438" text-anchor="middle">analysts, outreach team</text></g>
<line class="ln" x1="490" y1="388" x2="490" y2="322" marker-end="url(#b0)"/>
<text class="lab" x="480" y="360" text-anchor="end">confirm or reject</text>
<line class="ln" x1="510" y1="324" x2="510" y2="386" marker-end="url(#b0)"/>
<text class="lab" x="520" y="360">alerts, maps, who is behind a source</text>
<path class="ln res dash" d="M250,300 C150,330 110,250 110,114" marker-end="url(#b1)"/>
<text class="lab res" x="28" y="250">rejected plumes,</text>
<text class="lab res" x="28" y="266">dismissed alerts:</text>
<text class="lab res" x="28" y="282">gaps for research</text>""",
    ),
]


def write(name: str, view_box: str, claim: str, markup: str, theme: str) -> Path:
    """Write one figure in one theme, with its background, and return its path."""
    x, y, width, height = view_box.split()
    style = STYLE.format(**PALETTES[theme])
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view_box}" role="img" aria-label="{claim}">\n'
        f"<style>{style}</style>\n"
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{PALETTES[theme]["surface"]}"/>\n'
        f"{markup}\n</svg>\n"
    )
    path = HERE / f"{name}-{theme}.svg"
    path.write_text(svg, encoding="utf-8")
    return path


def main() -> None:
    """Write every figure in both themes."""
    for name, view_box, claim, markup in FIGURES:
        for theme in PALETTES:
            write(name, view_box, claim, markup, theme)


if __name__ == "__main__":
    main()

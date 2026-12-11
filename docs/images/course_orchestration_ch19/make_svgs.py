# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the resume figure of orchestration chapter 19, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_orchestration_ch19/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows resume-light.svg or resume-dark.svg to match the theme. The losses are the chapter's
build output, steps 250 to 399 of three 600-step runs stopped at step 300.
"""

from __future__ import annotations

import math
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
.ptitle {{ font-size: 13px; font-weight: 650; }}
.axis {{ stroke: {line}; stroke-width: 1.2; }}
.grid {{ stroke: {line}; stroke-width: 1; stroke-dasharray: 2 3; }}
.tick {{ font-size: 10px; fill: {muted}; }}
.full {{ stroke: {describe}; stroke-width: 4; fill: none; opacity: 0.45; }}
.res {{ stroke: {physics}; stroke-width: 1.6; fill: none; }}
.fresh {{ stroke: {flag}; stroke-width: 1.6; fill: none; }}
.stop {{ stroke: {muted}; stroke-width: 1.2; stroke-dasharray: 4 3; }}
.lab {{ font-size: 11px; font-weight: 650; }}
.l-full {{ fill: {describe}; }} .l-res {{ fill: {physics}; }} .l-fresh {{ fill: {flag}; }}
"""

STEM = "resume"
STEPS = list(range(250, 400))
UNINTERRUPTED = [
    0.000453,
    0.00129,
    0.00123,
    0.000961,
    0.00208,
    0.000299,
    0.00126,
    0.00135,
    0.00229,
    0.000926,
    0.00103,
    0.000663,
    0.00356,
    0.000402,
    0.00209,
    0.00218,
    0.000778,
    0.00387,
    0.000571,
    0.000307,
    0.00105,
    0.000697,
    0.00125,
    0.00107,
    0.000799,
    0.00172,
    0.000853,
    0.00196,
    0.000865,
    0.000905,
    0.000796,
    0.000507,
    0.000974,
    0.000547,
    0.000764,
    0.000873,
    0.000768,
    0.000557,
    0.000977,
    0.00121,
    0.000784,
    0.00184,
    0.000935,
    0.00079,
    0.00188,
    0.00127,
    0.000749,
    0.000466,
    0.000819,
    0.00145,
    0.000806,
    0.000503,
    0.000863,
    0.00075,
    0.000718,
    0.00035,
    0.00142,
    0.000479,
    0.000358,
    0.00137,
    0.000699,
    0.000437,
    0.000731,
    0.00108,
    0.000881,
    0.000719,
    0.00191,
    0.000518,
    0.00078,
    0.000956,
    0.000642,
    0.000715,
    0.000447,
    0.000872,
    0.000631,
    0.00192,
    0.00113,
    0.000976,
    0.000946,
    0.000321,
    0.000645,
    0.000953,
    0.000819,
    0.000936,
    0.000305,
    0.000703,
    0.000957,
    0.000936,
    0.000652,
    0.000325,
    0.000436,
    0.000801,
    0.000305,
    0.000305,
    0.000528,
    0.000896,
    0.000504,
    0.000557,
    0.000554,
    0.000814,
    0.000923,
    0.000632,
    0.000305,
    0.00137,
    0.000983,
    0.000361,
    0.000414,
    0.000683,
    0.000871,
    0.000397,
    0.000867,
    0.000908,
    0.000281,
    0.000508,
    0.00028,
    0.000309,
    0.000589,
    0.000499,
    0.000377,
    0.000686,
    0.000356,
    0.000301,
    0.000561,
    0.00102,
    0.000481,
    0.000449,
    0.000986,
    0.000846,
    0.000578,
    0.00034,
    0.000556,
    0.000451,
    0.000226,
    0.000762,
    0.00114,
    0.000496,
    0.000304,
    0.000385,
    0.000951,
    0.000313,
    0.000938,
    0.000818,
    0.000264,
    0.000214,
    0.000506,
    0.000662,
    0.00027,
    0.000178,
    0.00025,
    0.000424,
]
FULL_CHECKPOINT = [
    0.000453,
    0.00129,
    0.00123,
    0.000961,
    0.00208,
    0.000299,
    0.00126,
    0.00135,
    0.00229,
    0.000926,
    0.00103,
    0.000663,
    0.00356,
    0.000402,
    0.00209,
    0.00218,
    0.000778,
    0.00387,
    0.000571,
    0.000307,
    0.00105,
    0.000697,
    0.00125,
    0.00107,
    0.000799,
    0.00172,
    0.000853,
    0.00196,
    0.000865,
    0.000905,
    0.000796,
    0.000507,
    0.000974,
    0.000547,
    0.000764,
    0.000873,
    0.000768,
    0.000557,
    0.000977,
    0.00121,
    0.000784,
    0.00184,
    0.000935,
    0.00079,
    0.00188,
    0.00127,
    0.000749,
    0.000466,
    0.000819,
    0.00145,
    0.000806,
    0.000503,
    0.000863,
    0.00075,
    0.000718,
    0.00035,
    0.00142,
    0.000479,
    0.000358,
    0.00137,
    0.000699,
    0.000437,
    0.000731,
    0.00108,
    0.000881,
    0.000719,
    0.00191,
    0.000518,
    0.00078,
    0.000956,
    0.000642,
    0.000715,
    0.000447,
    0.000872,
    0.000631,
    0.00192,
    0.00113,
    0.000976,
    0.000946,
    0.000321,
    0.000645,
    0.000953,
    0.000819,
    0.000936,
    0.000305,
    0.000703,
    0.000957,
    0.000936,
    0.000652,
    0.000325,
    0.000436,
    0.000801,
    0.000305,
    0.000305,
    0.000528,
    0.000896,
    0.000504,
    0.000557,
    0.000554,
    0.000814,
    0.000923,
    0.000632,
    0.000305,
    0.00137,
    0.000983,
    0.000361,
    0.000414,
    0.000683,
    0.000871,
    0.000397,
    0.000867,
    0.000908,
    0.000281,
    0.000508,
    0.00028,
    0.000309,
    0.000589,
    0.000499,
    0.000377,
    0.000686,
    0.000356,
    0.000301,
    0.000561,
    0.00102,
    0.000481,
    0.000449,
    0.000986,
    0.000846,
    0.000578,
    0.00034,
    0.000556,
    0.000451,
    0.000226,
    0.000762,
    0.00114,
    0.000496,
    0.000304,
    0.000385,
    0.000951,
    0.000313,
    0.000938,
    0.000818,
    0.000264,
    0.000214,
    0.000506,
    0.000662,
    0.00027,
    0.000178,
    0.00025,
    0.000424,
]
FRESH_OPTIMISER = [
    0.000453,
    0.00129,
    0.00123,
    0.000961,
    0.00208,
    0.000299,
    0.00126,
    0.00135,
    0.00229,
    0.000926,
    0.00103,
    0.000663,
    0.00356,
    0.000402,
    0.00209,
    0.00218,
    0.000778,
    0.00387,
    0.000571,
    0.000307,
    0.00105,
    0.000697,
    0.00125,
    0.00107,
    0.000799,
    0.00172,
    0.000853,
    0.00196,
    0.000865,
    0.000905,
    0.000796,
    0.000507,
    0.000974,
    0.000547,
    0.000764,
    0.000873,
    0.000768,
    0.000557,
    0.000977,
    0.00121,
    0.000784,
    0.00184,
    0.000935,
    0.00079,
    0.00188,
    0.00127,
    0.000749,
    0.000466,
    0.000819,
    0.00145,
    0.000806,
    0.000637,
    0.000549,
    0.00141,
    0.00198,
    0.000588,
    0.002,
    0.00877,
    0.00133,
    0.00444,
    0.00776,
    0.035,
    0.000971,
    0.0118,
    0.0276,
    0.0152,
    0.0117,
    0.0299,
    0.0667,
    0.00851,
    0.00776,
    0.0178,
    0.0615,
    0.0456,
    0.0404,
    0.00557,
    0.0418,
    0.22,
    0.0582,
    0.0877,
    0.0106,
    0.0161,
    0.00489,
    0.0083,
    0.000858,
    0.125,
    0.0176,
    0.108,
    0.000589,
    0.00329,
    0.00585,
    0.00919,
    0.0187,
    0.0205,
    0.00146,
    0.0044,
    0.0913,
    0.00195,
    0.0135,
    0.0996,
    0.0705,
    0.00379,
    0.229,
    0.0161,
    0.000905,
    0.0287,
    0.0391,
    0.00712,
    0.00907,
    0.0382,
    0.00504,
    0.053,
    0.0343,
    0.0867,
    0.17,
    0.0447,
    0.00155,
    0.0242,
    0.0233,
    0.0658,
    0.00243,
    0.00504,
    0.00303,
    0.0279,
    0.000974,
    0.00981,
    0.0309,
    0.0668,
    0.000428,
    0.0233,
    0.00136,
    0.121,
    0.00197,
    0.00181,
    0.0025,
    0.0337,
    0.0017,
    0.0072,
    0.0884,
    0.000368,
    0.0775,
    0.00325,
    0.00293,
    0.000249,
    0.0577,
    0.00179,
    0.0181,
    0.0017,
    0.00538,
    0.00656,
]
W = 780
X0, X1, Y0, Y1 = 70, 560, 92, 352
LO, HI = -4.0, -1.0  # log10 loss


def tx(s):
    return X0 + (s - 250) / 149 * (X1 - X0)


def ty(v):
    return Y1 - (math.log10(max(v, 1e-4)) - LO) / (HI - LO) * (Y1 - Y0)


out: list[str] = []
add = out.append
add(
    '<text class="kicker" x="16" y="22">THREE RUNS, STOPPED AT STEP 300 · TRAINING LOSS, 5-STEP MEAN, LOG SCALE</text>'
)
add(
    '<text class="title" x="16" y="42">A checkpoint without the optimiser is a restart</text>'
)
add(
    '<text class="sub" x="16" y="60">Resumed with weights, optimiser state, step and data position, the run continues exactly; with a fresh optimiser, the loss jumps.</text>'
)
for e in (-4, -3, -2, -1):
    y = ty(10.0**e)
    add(f'<line class="grid" x1="{X0}" x2="{X1}" y1="{y:.1f}" y2="{y:.1f}"/>')
    add(
        f'<text class="tick" x="{X0 - 8}" y="{y + 3.5:.1f}" text-anchor="end">10{["⁻⁴", "⁻³", "⁻²", "⁻¹"][e + 4]}</text>'
    )
add(f'<line class="stop" x1="{tx(300):.1f}" x2="{tx(300):.1f}" y1="{Y0}" y2="{Y1}"/>')
add(f'<text class="tick" x="{tx(300) + 6:.1f}" y="{Y0 + 10}">stop and resume</text>')


def smooth(series, k=5):
    # a centred moving average over k steps, so the curves can be read
    half = k // 2
    out_ = []
    for i in range(len(series)):
        window = series[max(0, i - half) : i + half + 1]
        out_.append(sum(window) / len(window))
    return out_


for series, cls in (
    (UNINTERRUPTED, "full"),
    (FULL_CHECKPOINT, "res"),
    (FRESH_OPTIMISER, "fresh"),
):
    series = smooth(series)
    pts = " ".join(
        f"{tx(s):.1f},{ty(v):.1f}" for s, v in zip(STEPS, series, strict=True)
    )
    add(f'<polyline class="{cls}" points="{pts}"/>')
add(f'<line class="axis" x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/>')
for s in (250, 300, 350, 399):
    add(
        f'<text class="tick" x="{tx(s):.1f}" y="{Y1 + 14}" text-anchor="middle">step {s + (1 if s == 399 else 0)}</text>'
    )
for i, (cls, lab, sub) in enumerate(
    (
        ("full", "uninterrupted", "600 steps, no stop"),
        ("res", "full checkpoint", "bitwise equal at step 600"),
        ("fresh", "fresh optimiser", "15 times the loss, steps 301-320"),
    )
):
    y = Y0 + 30 + i * 44
    add(
        f'<line class="{cls}" x1="{X1 + 22}" x2="{X1 + 44}" y1="{y - 4}" y2="{y - 4}"/>'
    )
    add(f'<text class="lab l-{cls}" x="{X1 + 52}" y="{y}">{lab}</text>')
    add(f'<text class="tick" x="{X1 + 52}" y="{y + 14}">{escape(sub)}</text>')
H = Y1 + 30
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="Training loss from step 250 to 400 on a log scale, averaged over 5 steps. The uninterrupted run and the run resumed from a full checkpoint overlap exactly. '
    'The run resumed with a fresh optimiser jumps at step 300 by about an order of magnitude.">'
)

here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"{STEM}-{name}.svg").write_text(
        head + "\n" + style + "\n" + "\n".join(out) + "\n</svg>\n"
    )

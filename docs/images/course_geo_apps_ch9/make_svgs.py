# ruff: noqa: E501  (the long lines are SVG markup; splitting them would hide the drawing)
"""Write the request-path figure of geo-apps chapter 9, built, as light and dark SVGs.

Run from anywhere: python docs/images/course_geo_apps_ch9/make_svgs.py
The colours are the tokens of docs/assets/geostack.css (light and html.dark); the page
shows request-light.svg or request-dark.svg to match the theme. The checks and the
refusals are the ones the chapter's build ran.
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
.mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 11px; white-space: pre; }}
.keys {{ stroke: {muted}; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none; }}
.kicker {{ font-size: 10px; font-weight: 600; letter-spacing: 0.08em; fill: {muted}; }}
.title {{ font-size: 15px; font-weight: 650; }}
.sub {{ font-size: 12px; fill: {muted}; }}
.bname {{ font-size: 13.5px; font-weight: 650; }}
.bsub {{ font-size: 11px; fill: {muted}; }}
.line {{ font-size: 11.5px; }}
.tick {{ font-size: 11.5px; font-weight: 700; fill: {physics}; }}
.band-data {{ fill: {data_band}; stroke: {data}; stroke-width: 1.2; }}
.band-describe {{ fill: {describe_band}; stroke: {describe}; stroke-width: 1.2; }}
.band-fit {{ fill: {fit_band}; stroke: {fit}; stroke-width: 1.2; }}
.band-physics {{ fill: {physics_band}; stroke: {physics}; stroke-width: 1.4; }}
.bar-data {{ fill: {data}; }} .bar-describe {{ fill: {describe}; }} .bar-fit {{ fill: {fit}; }} .bar-physics {{ fill: {physics}; }}
.refuse {{ fill: {surface}; stroke: {flag}; stroke-width: 1.1; stroke-dasharray: 4 2; }}
.rhead {{ font-size: 10px; font-weight: 650; letter-spacing: 0.06em; fill: {flag}; }}
.rtext {{ font-size: 11px; fill: {flag}; }}
.side {{ fill: {surface}; stroke: {line}; stroke-width: 1.1; }}
.stext {{ font-size: 11px; fill: {muted}; }}
.conn {{ stroke: {muted}; stroke-width: 1.4; fill: none; }}
.connhead {{ fill: {muted}; }}
.clab {{ font-size: 11px; fill: {muted}; }}
"""

BANDS = [
    dict(
        cls="data",
        name="Identity provider",
        sub="Keycloak, Entra ID, …",
        lines=[
            ("line", "checks Lucía's password and second factor"),
            ("line", "signs a token with its private key:"),
            ("mono", "{ sub: kc|7f3a, roles: [viewer, validator],"),
            ("mono", "  aud: geoapps, iss: …/realms/geoapps, exp: +5 min }"),
        ],
        side=("publishes its public keys", "at a fixed address (JWKS)"),
    ),
    dict(
        cls="describe",
        name="geoapps API",
        sub="FastAPI, PyJWT",
        lines=[
            ("tick", "signature, with the public key the kid names"),
            ("tick", "algorithm ∈ {RS256}"),
            ("tick", "aud = geoapps · iss = our provider · now < exp"),
            ("tick", "validator ∈ roles"),
        ],
        refuse=("401  no token, or a bad one", "403  a good token, no role"),
    ),
    dict(
        cls="fit",
        name="PostgreSQL",
        sub="one transaction",
        lines=[
            ("mono", "SET LOCAL app.actor = 'kc|7f3a';"),
            ("mono", "SET LOCAL ROLE validator;"),
            ("mono", "INSERT INTO review.label (detection_id, verdict) …"),
            ("tick", "column grants · row-level security policies"),
        ],
        refuse=("permission denied", "or: violates row-level security"),
    ),
    dict(
        cls="physics",
        name="The row",
        sub="review.label",
        lines=[
            ("mono", "detection 4127 · verdict confirm · analyst kc|7f3a"),
            ("line", "analyst filled by DEFAULT audit.actor(), never by the client"),
        ],
    ),
]
CONNECTORS = [
    "the browser sends  Authorization: Bearer <token>  with  POST /api/detections/4127/verdict",
    "a pooled connection, logged in as geoapps_api (NOINHERIT: no rights of its own)",
    "COMMIT, and SET LOCAL ends with the transaction",
]

W = 780
LX, MX, RX, RW = 16, 196, 570, 180
out: list[str] = []
add = out.append
add('<text class="kicker" x="16" y="22">ONE VERDICT · FROM SIGN-IN TO THE ROW</text>')
add(
    '<text class="title" x="16" y="42">Who signed this verdict, checked three times</text>'
)
add(
    '<text class="sub" x="16" y="60">Each layer refuses on its own, so a client that skips the API still meets the database\'s checks.</text>'
)
y = 78
for i, b in enumerate(BANDS):
    h = 40 + 18 * len(b["lines"])
    add(
        f'<rect class="band-{b["cls"]}" x="{LX}" y="{y}" width="{W - 32}" height="{h}" rx="9"/>'
    )
    add(
        f'<rect class="bar-{b["cls"]}" x="{LX}" y="{y}" width="6" height="{h}" rx="3"/>'
    )
    add(f'<text class="bname" x="{LX + 18}" y="{y + 26}">{escape(b["name"])}</text>')
    add(f'<text class="bsub" x="{LX + 18}" y="{y + 43}">{escape(b["sub"])}</text>')
    ly = y + 26
    for kind, t in b["lines"]:
        if kind == "tick":
            add(f'<text class="tick" x="{MX}" y="{ly}">✓</text>')
            add(f'<text class="line" x="{MX + 16}" y="{ly}">{escape(t)}</text>')
        else:
            add(
                f'<text class="{kind}" x="{MX}" y="{ly}" xml:space="preserve">{escape(t)}</text>'
            )
        ly += 18
    box = b.get("refuse") or b.get("side")
    if box:
        cls, tcls = ("refuse", "rtext") if "refuse" in b else ("side", "stext")
        bh = 58
        by = y + (h - bh) / 2
        add(
            f'<rect class="{cls}" x="{RX}" y="{by}" width="{RW}" height="{bh}" rx="7"/>'
        )
        if "refuse" in b:
            add(f'<text class="rhead" x="{RX + 12}" y="{by + 17}">REFUSES WITH</text>')
            add(
                f'<text class="{tcls}" x="{RX + 12}" y="{by + 33}">{escape(box[0])}</text>'
            )
            add(
                f'<text class="{tcls}" x="{RX + 12}" y="{by + 49}">{escape(box[1])}</text>'
            )
        else:
            add(
                f'<text class="{tcls}" x="{RX + 12}" y="{by + 25}">{escape(box[0])}</text>'
            )
            add(
                f'<text class="{tcls}" x="{RX + 12}" y="{by + 41}">{escape(box[1])}</text>'
            )
            kx = RX + RW / 2
            add(f'<path class="keys" d="M{kx},{by + bh} L{kx},{y + h + 34}"/>')
            add(f'<path class="connhead" d="M{kx},{y + h + 38} l-5,-8 l10,0 z"/>')
            add(
                f'<text class="clab" x="{kx - 10}" y="{y + h + 23}" text-anchor="end">keys, cached</text>'
            )
    y += h
    if i < len(CONNECTORS):
        x = LX + 40
        add(f'<path class="conn" d="M{x},{y} L{x},{y + 34}"/>')
        add(f'<path class="connhead" d="M{x},{y + 38} l-5,-8 l10,0 z"/>')
        add(
            f'<text class="clab" x="{x + 14}" y="{y + 23}">{escape(CONNECTORS[i])}</text>'
        )
        y += 38
H = y + 16
head = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
    'aria-label="One verdict request through geoapps: the identity provider signs a token for Lucía; the API checks its signature, '
    "algorithm, audience, issuer, expiry and the validator role, refusing with 401 or 403; PostgreSQL sets the actor and role locally "
    'and checks column grants and row-level security, refusing with permission denied; the label row records analyst kc|7f3a from the database default.">'
)
body = "\n".join(out)
here = Path(__file__).parent
for name, palette in PALETTES.items():
    style = "<style>" + STYLE.format(**palette) + "</style>"
    (here / f"request-{name}.svg").write_text(
        head + "\n" + style + "\n" + body + "\n</svg>\n"
    )

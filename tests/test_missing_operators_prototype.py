"""The numerics table of the missing-operators design page matches its prototype.

`docs/design/prototypes/missing_operators.py` prints every measurement in §5 of
`docs/design/missing_operators.md`. This test reruns it and checks each value
against the prototype's printed output, and each value the page prints in plain
decimals against the page itself, so a change to either shows up here.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PROTOTYPE = ROOT / "docs" / "design" / "prototypes" / "missing_operators.py"
PAGE = ROOT / "docs" / "design" / "missing_operators.md"

# Values at the level of rounding error vary with the platform's BLAS, so they
# are checked against a bound rather than the digits the page prints.
ROUNDING = 1e-14

pytestmark = pytest.mark.prototype


@pytest.fixture(scope="module")
def output() -> str:
    result = subprocess.run(
        [sys.executable, str(PROTOTYPE)],
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )
    return result.stdout


@pytest.fixture(scope="module")
def table() -> str:
    text = PAGE.read_text()
    start = text.index("## 5 Background numerics")
    return text[start : text.index("**What follows from it.**", start)]


def number(output: str, pattern: str) -> float:
    match = re.search(pattern, output)
    assert match, f"no line matches {pattern!r}"
    return float(match.group(1))


def numbers(output: str, pattern: str) -> list[float]:
    match = re.search(pattern, output)
    assert match, f"no line matches {pattern!r}"
    return [float(g) for g in match.groups()]


def test_filter_asymmetry(output: str, table: str) -> None:
    for mode in ["reflect", "wrap", "constant"]:
        assert number(output, rf"{mode}: \|\|B - B\^T\|\| / \|\|B\|\| = (\S+)") == 0.0
    mirror = number(output, r"mirror: \|\|B - B\^T\|\| / \|\|B\|\| = (\S+)")
    nearest = number(output, r"nearest: \|\|B - B\^T\|\| / \|\|B\|\| = (\S+)")
    masked = number(output, r"\|\|B_m - B_m\^T\|\| / \|\|B_m\|\| = (\S+)")
    assert f"mirror {mirror:.3f}; nearest {nearest:.2f}" in table
    assert f"| {masked:.2f} |" in table
    for mode in ["nearest", "mirror"]:
        share = number(output, rf"{mode}, B r used .* edge cells per side (\S+)")
        assert share == 1.0


def test_scatter_adjoint_is_exact(output: str) -> None:
    for mode in ["reflect", "wrap"]:
        rel = number(output, rf"{mode}: scatter adjoint dot test rel = (\S+)")
        assert rel < ROUNDING
    assert number(output, r"masked normalised convolution, dot test rel = (\S+)") < (
        ROUNDING
    )


def test_grid_transfer(output: str, table: str) -> None:
    assert number(output, r"c = 1 vs c = 1/2: max diff (\S+)") < ROUNDING
    full, half = numbers(
        output, r"interior values: c = 1 gives (\S+), c = 1/2 gives (\S+)"
    )
    assert (full, half) == (2.0, 1.0)
    assert "| 2 and 1 |" in table
    rows = re.findall(
        r"conservative (\d):1 restriction in 2-D, mass error (\S+); "
        r"constant restricts to (\S+); with 2\^\(-D\) P\^T to (\S+)",
        output,
    )
    assert [int(k) for k, *_ in rows] == [2, 3]
    for _, mass, const, _ in rows:
        assert float(mass) < ROUNDING
        assert float(const) == 1.0
    assert float(rows[1][3]) == 9 / 4
    assert "for both; 1 for both" in table
    assert "at k = 3 gives 9/4)" in table
    exact, weighted, halved = numbers(
        output,
        r"nonuniform conservative restriction: fine integral (\S+); "
        r"M_H\^-1 P\^T M_h gives (\S+); \(1/2\) P\^T gives (\S+)",
    )
    assert exact == weighted == 1.0
    assert halved == 1.5
    assert "P\u1d40 M\\_h: 1; \u00bd P\u1d40: 1.5 |" in table


def test_transect_flux(output: str, table: str) -> None:
    aligned = re.findall(
        r"(\d+) m: trace flux / Q = (\S+); one-pixel strip / Q = (\S+); sigma_y", output
    )
    traces = ", ".join(f"{float(t):.4f}" for _, t, _ in aligned)
    assert f"trace with a 400-node line rule: {traces};" in table
    assert {float(s) for _, _, s in aligned} == {1.0}
    oblique = re.findall(
        r"(\d+) m: trace flux / Q = (\S+); one-pixel strip / Q = (\S+)$", output, re.M
    )
    assert [float(t) for _, t, _ in oblique] == [1.0, 1.0]
    strips = ", ".join(f"{float(s):.3f}" for _, _, s in oblique)
    assert f"one-pixel strip: {strips} |" in table


def test_quadrature_method(output: str) -> None:
    rows = re.findall(
        r"N = +(\d+): Gauss-Legendre err (\S+); trapezoid err (\S+)", output
    )
    errors = {int(n): (float(gl), float(tr)) for n, gl, tr in rows}
    # The page's values to one significant figure.
    page = {4: (4e-5, 4e-3), 8: (5e-12, 8e-4), 16: (None, 2e-4)}
    for n, (gl, tr) in page.items():
        if gl is not None:
            assert gl / 1.5 < errors[n][0] < gl * 1.5
        assert tr / 1.5 < errors[n][1] < tr * 1.5
    assert errors[16][0] < ROUNDING
    assert number(output, r"max \|u - 1.5 x\| at nodes = (\S+)") < ROUNDING
    assert number(output, r"vs closed form: max err (\S+)") < ROUNDING


def test_spectral_response(output: str, table: str) -> None:
    narrow = int(number(output, r"EMIT-like: .* nonzeros (\d+) of"))
    broad = int(number(output, r"B12-like: .* nonzeros (\d+) of"))
    assert f"(FWHM 16 cm⁻¹): {narrow:,}" in table
    assert broad == 100_000
    for row_sum in re.findall(r"row sum (\S+)", output):
        assert float(row_sum) == pytest.approx(1.0, abs=1e-12)


def test_thinning(output: str, table: str) -> None:
    simulated, product = numbers(
        output, r"detected fraction (\S+) .*; schedule x cloud x E\[P_d\] = (\S+)"
    )
    detected, events = numbers(output, r"\((\d+) of (\d+) events\)")
    assert f"simulated {simulated:.4f} ({detected:.0f} of {events:,.0f})" in table
    expectation = "\N{MATHEMATICAL DOUBLE-STRUCK CAPITAL E}\\[P\\_d\\]"
    assert f"{expectation} = {product:.4f}" in table
    rate_ratio, mass_ratio = numbers(
        output, r"true mean rate (\S+); .* mass seen / mass emitted (\S+)"
    )
    assert f"| {rate_ratio:.2f}; {mass_ratio:.3f} |" in table


def test_duty_cycle(output: str, table: str) -> None:
    simulated, closed, poisson = numbers(
        output,
        r"on-off simulated (\S+); MMPP closed form (\S+); "
        r"Poisson with the same mean rate (\S+)",
    )
    # 20,000 Bernoulli trials at p ≈ 0.355 have a standard error of 0.0034;
    # four of them bound the simulation's distance from the closed form.
    assert abs(simulated - closed) < 4 * (closed * (1 - closed) / 20_000) ** 0.5
    assert (
        f"simulated {simulated:.3f}; MMPP closed form of §4.9 {closed:.3f}; "
        f"Poisson with the same mean rate {poisson:.3f}"
    ) in table

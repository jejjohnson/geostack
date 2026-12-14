# ruff: noqa: RUF001
"""The numerics table of the SAR geocoding design page matches its prototype.

`docs/design/prototypes/sar_geocoding.py` prints every measurement in §5 of
`docs/design/sar_geocoding.md`. This test reruns it and checks that each value
the page quotes is what the prototype prints, and that the metrics file the
`sar_geocoding_prototype` DVC stage committed is what it writes now, so a
change to any of the three shows up.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PROTOTYPE = ROOT / "docs" / "design" / "prototypes" / "sar_geocoding.py"
PAGE = ROOT / "docs" / "design" / "sar_geocoding.md"
METRICS = ROOT / "results" / "metrics" / "sar_geocoding.json"

# (text the prototype prints, text the page's §5 table prints)
PAIRS = [
    ("chord position error: 102 m", "| 102 m |"),
    ("hermite position error: 0.00025 m", "| 0.25 mm |"),
    ("lagrange8 position error: below 1e-08 m", "| below 10 nm (float64 round-off) |"),
    ("hermite velocity error: 7.7e-05 m/s", "7.7 × 10⁻⁵ m s⁻¹"),
    ("lagrange8 velocity error: below 1e-10 m/s", "below 10⁻¹⁰ m s⁻¹ (round-off)"),
    ("incidence range of targets: 32.5 to 46.7 deg", "from 32.5° to 46.7°"),
    ("exact iterations: 1 to 4", "| 1 to 4 |"),
    ("approx iterations: 1 to 12", "| 1 to 12 |"),
    ("bisection iterations: 38 to 38", "| 38 |"),
    ("max |t_newton - t_bisection|: 2.9e-10 s", "| 2.9 × 10⁻¹⁰ s |"),
    ("slant 39.6 m, ground 73.8 m = 7.4 GRD pixels", "39.6 m; 73.8 m = 7.4 GRD pixels"),
    ("slant 32.3 m, ground 44.4 m = 4.4 GRD pixels", "32.3 m; 44.4 m = 4.4 GRD pixels"),
    ("azimuth 0.015 ms", "0.015 ms of azimuth time"),
    ("dr/dh implicit -0.771896, finite difference -0.771896", "−0.771896 both"),
    ("relative gap 3e-08", "relative gap 3 × 10⁻⁸"),
    ("dt/dh implicit 3.161e-07 s/m, finite difference 3.161e-07", "3.161 × 10⁻⁷"),
    ("active layover 13.2%, passive 14.8%, shadow 0.0%", "13.2 %, 14.8 %, 0 %"),
    ("active layover 5.6%, passive 5.6%, shadow 0.0%", "5.6 %, 5.6 %, 0 %"),
    ("active layover 18.3%, passive 24.3%, shadow 21.8%", "18.3 %, 24.3 %, 21.8 %"),
    ("flat bins: max |error| 0.05 dB", "within 0.05 dB"),
    ("from -8.1 to 2.9 dB", "−8.1 to +2.9 dB"),
    ("from 10.2 to 15.2 dB", "+10.2 to +15.2 dB"),
]


pytestmark = pytest.mark.prototype


@pytest.fixture(scope="module")
def run(tmp_path_factory: pytest.TempPathFactory) -> tuple[str, Path]:
    """What the prototype prints, and the metrics file it writes, from one run."""
    fresh = tmp_path_factory.mktemp("prototype") / "sar_geocoding.json"
    result = subprocess.run(
        [sys.executable, str(PROTOTYPE), str(fresh)],
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )
    return result.stdout, fresh


@pytest.fixture(scope="module")
def output(run: tuple[str, Path]) -> str:
    return run[0]


@pytest.fixture(scope="module")
def table() -> str:
    text = PAGE.read_text()
    start = text.index("## 5 Background numerics")
    return text[start : text.index("**What follows from it.**", start)]


@pytest.mark.parametrize(("printed", "quoted"), PAIRS)
def test_page_quotes_prototype(
    output: str, table: str, printed: str, quoted: str
) -> None:
    assert printed in output
    assert quoted in table


def test_slope_rule_agrees_everywhere(output: str) -> None:
    assert output.count("slope rule agrees on 100.0%") == 4


def test_committed_metrics_match_prototype(run: tuple[str, Path]) -> None:
    assert json.loads(METRICS.read_text()) == json.loads(run[1].read_text())

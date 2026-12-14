"""Test tiers: what each marker means and when a marked test is skipped.

Unmarked tests check the scripts on small inputs written in the test; they
need no submodule and run in seconds. ``pins`` tests check this repository
against the libraries at their submodule pins, and skip when the submodules
are not checked out. ``prototype`` tests rerun a design page's prototype; a
design page is a record of a decision, often of code that has since merged
upstream, so they run only when asked for with ``--prototypes`` (``make
test-prototypes``), never in CI.
"""

from __future__ import annotations

from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
HAVE_SUBMODULES = (ROOT / "references/geostack/pipekit/pyproject.toml").exists()


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--prototypes",
        action="store_true",
        help="also run the design pages' prototype tests (off in CI)",
    )


def pytest_collection_modifyitems(
    config: pytest.Config, items: list[pytest.Item]
) -> None:
    no_pins = pytest.mark.skip(reason="the submodules are not checked out")
    no_prototypes = pytest.mark.skip(reason="a design prototype: run with --prototypes")
    run_prototypes = config.getoption("--prototypes")
    for item in items:
        if item.get_closest_marker("pins") and not HAVE_SUBMODULES:
            item.add_marker(no_pins)
        if item.get_closest_marker("prototype") and not run_prototypes:
            item.add_marker(no_prototypes)

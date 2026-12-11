"""Test tiers: what each marker means and when a marked test is skipped.

Unmarked tests check the scripts on small inputs written in the test; they
need no submodule and run in seconds. ``pins`` tests check this repository
against the libraries at their submodule pins, and skip when the submodules
are not checked out. ``prototype`` tests rerun a design page's prototype.
"""

from __future__ import annotations

from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
HAVE_SUBMODULES = (ROOT / "references/geostack/pipekit/pyproject.toml").exists()


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    if HAVE_SUBMODULES:
        return
    skip = pytest.mark.skip(reason="the submodules are not checked out")
    for item in items:
        if item.get_closest_marker("pins"):
            item.add_marker(skip)

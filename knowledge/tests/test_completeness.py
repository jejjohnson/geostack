"""Every strategy carries what the browser's first three progress bars count."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from geokb._src import entries


ROOT = Path(__file__).resolve().parent.parent / "kb"
# The macros of the site's maths block (myst.yml), and spacing it bans.
MACROS = ("vect", "gvect", "mat", "gmat", "op")
BANNED = ("\\,", "\;", "\\!", "\\quad", "\\qquad", "\\cdots", "\\operatorname", "\\big")


@pytest.fixture(scope="module")
def strategies() -> list[dict]:
    return entries.by_part(entries.load(ROOT), "strategy")


def test_every_strategy_says_what_its_name_hides(strategies):
    assert [s["id"] for s in strategies if not s.get("hides")] == []


def test_every_strategy_has_an_equation(strategies):
    assert [s["id"] for s in strategies if not s["notations"].get("tex")] == []


def test_every_strategy_has_a_line_of_code(strategies):
    missing = [s["id"] for s in strategies if not set(s["notations"]) - {"tex"}]
    assert missing == []


def test_equations_use_the_site_macros_and_no_banned_spacing(strategies):
    problems = []
    for strategy in strategies:
        for equation in strategy["notations"]["tex"]:
            # Bold is written with a macro, so the kind of each symbol is explicit.
            if re.search(r"\\(mathbf|boldsymbol|bm)\{", equation):
                problems.append((strategy["id"], "bold without a macro"))
            for banned in BANNED:
                if re.search(re.escape(banned) + r"(?![A-Za-z])", equation):
                    problems.append((strategy["id"], banned))
            used = set(re.findall(r"\\(vect|gvect|mat|gmat|op)\{", equation))
            assert used <= set(MACROS)
    assert problems == []

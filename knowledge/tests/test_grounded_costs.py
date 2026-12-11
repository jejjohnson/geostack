"""The claims that decide between methods are grounded: cited, derived, measured, a code
default or honestly data-dependent; the rest are on a list that only shrinks."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml

from geokb._src import entries, evidence, selection, validate


ROOT = Path(__file__).resolve().parent.parent
LIST = Path(__file__).with_name("ungrounded_claims.yaml")
UNGROUNDED = ("illustrative", "not said")


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT / "kb")


def _contested(knowledge_base) -> set[str]:
    """Strategies two or more of which a clause admits, or rules out only on cost."""
    found = set()
    for sentence in entries.by_part(knowledge_base, "sentence"):
        on_platforms = selection.select_on_platforms(knowledge_base, sentence)
        for verdicts, _ in on_platforms.values():
            for clauses in verdicts.values():
                for judged in clauses.values():
                    live = [
                        verdict.strategy
                        for verdict in judged
                        if verdict.verdict in ("admitted", "infeasible")
                    ]
                    if len(live) >= 2:
                        found.update(live)
    return found


def test_the_ungrounded_claims_of_contested_strategies_are_the_known_ones(
    knowledge_base,
):
    ungrounded = {
        f"{name}.{criterion}"
        for name in _contested(knowledge_base)
        for criterion, cost in knowledge_base[name]["costs"].items()
        if cost.get("basis", "not said") in UNGROUNDED
    }
    known = set(yaml.safe_load(LIST.read_text())["ungrounded"])
    # new ones must be grounded; grounded ones must leave the list
    assert ungrounded - known == set()
    assert known - ungrounded == set()


def test_measured_claims_fit_their_files(knowledge_base):
    copies = evidence.load(ROOT / "evidence")
    measured = evidence.measured_costs(knowledge_base)
    # the first batch: nine times and fifteen memories
    assert len(measured) == 24
    assert evidence.check(knowledge_base, copies) == []


def test_a_constant_that_is_not_the_fit_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["radix_sort"]["costs"]["time"]["expr"] = "8*n"
    copies = evidence.load(ROOT / "evidence")
    problems = evidence.check(changed, copies)
    assert any(
        line.startswith("radix_sort: measured time: states 8") for line in problems
    )


def test_a_form_that_does_not_hold_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    cost = changed["radix_sort"]["costs"]["time"]
    # n log₂ n bends away from what a radix sort costs over the timed sizes
    cost["form"] = "n**2"
    cost["expr"] = "1*(n**2)"
    copies = evidence.load(ROOT / "evidence")
    problems = evidence.check(changed, copies)
    assert any("spreads" in line for line in problems if line.startswith("radix_sort"))


def test_a_measured_cost_carries_its_form_source_file_and_notation(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    del changed["radix_sort"]["costs"]["time"]["source"]
    changed["sort_by_key"]["costs"]["memory"]["notation"] = "fortran"
    problems = validate.validate(changed)
    assert "radix_sort: a measured cost time needs 'source'" in problems
    assert any("'fortran' notation" in line for line in problems)


def test_a_measured_accuracy_needs_a_review(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["radix_sort"]["costs"]["accuracy"] = {
        "expr": "0.0*n",
        "basis": "measured",
        "form": "n",
        "source": "a bench run",
        "evidence": "geobench/costs/first_batch.json",
        "notation": "numpy",
    }
    problems = validate.validate(changed)
    assert any("needs 'reviewed'" in line for line in problems)


def test_a_measured_cost_is_a_constant_times_its_form(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["radix_sort"]["costs"]["time"]["expr"] = "13.6*n + 1"
    problems = validate.validate(changed)
    assert any("not a constant times its form" in line for line in problems)


def test_a_cited_cost_names_its_source(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["sort_by_key"]["costs"]["time"]["basis"] = "cited"
    problems = validate.validate(changed)
    assert "sort_by_key: a cited cost time needs 'source'" in problems

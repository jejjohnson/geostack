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
    # the first batch: thirteen times (four of two terms) and fifteen memories; the
    # second batch: thirteen memories
    assert len(measured) == 41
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
    assert any("not a positive constant times each term" in line for line in problems)


def test_a_cost_of_two_terms_fits_both_constants(knowledge_base):
    copies = evidence.load(ROOT / "evidence")
    metrics = copies["geobench/costs/first_batch.json"]["metrics"]
    constants, spread = evidence.fit(
        metrics, "cholesky_solve", ["1", "n**3"], "operations"
    )
    # the committed claim, 20300 + 0.014*(n**3), within the 0.5 % of the check
    assert constants == pytest.approx((20300, 0.014), rel=0.005)
    assert spread < evidence.MAX_SPREAD
    # without the fixed cost the same file does not hold n³
    _, alone = evidence.fit(metrics, "cholesky_solve", "n**3", "operations")
    assert alone > evidence.MAX_SPREAD


def test_a_wrong_constant_of_two_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["cholesky_solve"]["costs"]["time"]["expr"] = "5000 + 0.014*(n**3)"
    problems = evidence.check(changed, evidence.load(ROOT / "evidence"))
    assert any(
        line.startswith("cholesky_solve: measured time: states 5000 for 1")
        for line in problems
    )


def test_a_term_the_fit_does_not_need_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    cost = changed["sort_by_key"]["costs"]["time"]
    # a sort costs more per comparison as n grows, which no fixed cost lessens
    cost.update(
        basis="measured",
        form=["1", "n*log2(n)"],
        expr="1 + 4.28*(n*log2(n))",
        source="Knuth (1998)",
        evidence="geobench/costs/first_batch.json",
        notation="numpy",
    )
    problems = evidence.check(changed, evidence.load(ROOT / "evidence"))
    assert "sort_by_key: measured time: the fit does not need the term 1" in problems


def test_two_terms_need_two_more_timed_sizes(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    cost = changed["radix_sort"]["costs"]["time"]
    # radix sort was timed at three sizes, one too few for two terms
    cost["form"] = ["1", "n"]
    cost["expr"] = "1 + 13.6*n"
    problems = evidence.check(changed, evidence.load(ROOT / "evidence"))
    assert any("2 terms need 4 timed sizes" in line for line in problems)


@pytest.mark.parametrize(
    ("expr", "form"),
    [
        ("0.0164*(n**3) + 23300", ["1", "n**3"]),
        ("23300*1 + 0.0164*(n**3)", ["1", "n**3"]),
        ("-1 + 0.0164*(n**3)", ["1", "n**3"]),
        ("1 + 2*n + 3*(n**2)", ["1", "n", "n**2"]),
    ],
)
def test_a_cost_of_two_terms_is_written_as_its_form(knowledge_base, expr, form):
    changed = copy.deepcopy(knowledge_base)
    cost = changed["cholesky_solve"]["costs"]["time"]
    cost["expr"], cost["form"] = expr, form
    problems = validate.validate(changed)
    name = "cholesky_solve: measured cost time"
    assert any(line.startswith(name) for line in problems)


def test_a_cited_cost_names_its_source(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["sort_by_key"]["costs"]["time"]["basis"] = "cited"
    problems = validate.validate(changed)
    assert "sort_by_key: a cited cost time needs 'source'" in problems

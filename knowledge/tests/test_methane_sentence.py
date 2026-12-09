"""The methane sentence end to end: entries are consistent, selection decides, the bench
agrees."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _parse(sentence: entries.Entry, name: str) -> entries.Entry:
    return next(parse for parse in sentence["parses"] if parse["id"] == name)


def test_knowledge_base_is_consistent(knowledge_base):
    assert validate.validate(knowledge_base) == []


def test_a_step_without_an_entry_is_refused(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["ime_flux"]["steps"] = ["masked_sum", "measure_the_plume"]
    problems = validate.validate(changed)
    assert any("'measure_the_plume' is not a strategy entry" in p for p in problems)


def test_three_clause_parse_fails_the_join_check(knowledge_base):
    sentence = knowledge_base["estimate_methane_flux"]
    parse = _parse(sentence, "retrieve_mask_quantify")
    problems = validate.check_parse(knowledge_base, sentence, parse)
    assert len(problems) == 1
    assert "ppm m" in problems[0]
    assert "kg m-2" in problems[0]


def test_every_strategy_gets_the_expected_verdict(knowledge_base):
    sentence = knowledge_base["estimate_methane_flux"]
    parse = _parse(sentence, "retrieve_convert_mask_quantify")
    verdicts, _ = selection.select_parse(knowledge_base, sentence, parse)
    found = {v.strategy: v.verdict for clause in verdicts.values() for v in clause}
    assert found == {
        "matched_filter": "admitted",
        "iterative_least_squares": "infeasible",
        "band_ratio_index": "wrong_answer",
        "linear_amplitude_fit": "unbound",
        "scale_by_constant": "admitted",
        "threshold_mask": "admitted",
        "learned_segmentation": "undetermined",
        # a general word added for the heatwave sentence is offered here too
        "exceeds_reference": "unbound",
        "ime_flux": "admitted",
        "steady_mass_balance": "unbound",
        "cross_sectional_flux": "admitted",
    }


def test_best_plan_meets_the_sentence_budgets(knowledge_base):
    sentence = knowledge_base["estimate_methane_flux"]
    parse = _parse(sentence, "retrieve_convert_mask_quantify")
    _, plans = selection.select_parse(knowledge_base, sentence, parse, "declared")
    best = plans[0]
    assert best.feasible
    assert best.basis == "declared"
    assert best.strategies[-1] == "cross_sectional_flux"
    # ε = √(0.10² + 0.03² + 0² + 0.20² + 0.10²), the last term from the wind
    assert best.accuracy == pytest.approx(0.2468, abs=1e-4)


def test_a_measured_chain_overrules_what_its_steps_declare(knowledge_base):
    # The bench ran both chains on this sentence, wind exact: its worst error over
    # the seeds is ε_chain (0.2057 and 0.1779 in the evidence files).
    # ε = √(ε_chain² + 0.10²), the second term from the wind the sentence declares.
    sentence = knowledge_base["estimate_methane_flux"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    by_flux = {plan.strategies[-1]: plan for plan in plans}
    assert {plan.basis for plan in plans} == {"measured"}
    for flux, plan in by_flux.items():
        (record,) = knowledge_base[flux]["measured_by"]
        chain_error = max(abs(bound) for bound in record["relative_error"])
        expected = (chain_error**2 + 0.10**2) ** 0.5
        assert plan.accuracy == pytest.approx(expected, abs=1e-9)
    assert by_flux["ime_flux"].accuracy == pytest.approx(0.2287, abs=1e-4)
    assert by_flux["cross_sectional_flux"].accuracy == pytest.approx(0.2041, abs=1e-4)
    assert all(plan.feasible for plan in plans)


def test_a_measurement_counts_only_for_its_own_chain_and_sentence(knowledge_base):
    sentence = knowledge_base["estimate_methane_flux"]
    chain = ("matched_filter", "scale_by_constant", "threshold_mask", "ime_flux")
    assert selection.measurement(knowledge_base, sentence, chain) is not None
    # another mask in the chain: the bench never ran it
    other = ("matched_filter", "scale_by_constant", "learned_segmentation", "ime_flux")
    assert selection.measurement(knowledge_base, sentence, other) is None
    # the same chain asked of another sentence
    elsewhere = knowledge_base["detect_methane_plume"]
    assert selection.measurement(knowledge_base, elsewhere, chain) is None


def test_the_code_default_error_rules_out_the_mass_enhancement(knowledge_base):
    # plumax reports ±50 % for IMEEstimate; with that declared, the chain is over 25 %.
    sentence = knowledge_base["estimate_methane_flux"]
    _, plans = selection.select_sentence(knowledge_base, sentence, "declared")
    by_flux = {plan.strategies[-1]: plan for plan in plans}
    assert not by_flux["ime_flux"].feasible
    assert by_flux["ime_flux"].accuracy == pytest.approx(0.5205, abs=1e-4)


def test_uncertain_wind_leaves_no_feasible_plan(knowledge_base):
    # Every clause still admits a strategy; only the chain breaks the budget.
    sentence = copy.deepcopy(knowledge_base["estimate_methane_flux"])
    sentence["given"]["wind_estimate"]["relative_uncertainty"] = 0.30
    parse = _parse(sentence, "retrieve_convert_mask_quantify")
    verdicts, plans = selection.select_parse(knowledge_base, sentence, parse)
    admitted = [
        any(v.verdict == "admitted" for v in clause) for clause in verdicts.values()
    ]
    assert all(admitted)
    assert not any(plan.feasible for plan in plans)


def test_a_sentence_can_name_its_own_error_rule(knowledge_base):
    # Worst case: errors add linearly, 0.10 + 0.03 + 0 + 0.20 + 0.10.
    sentence = copy.deepcopy(knowledge_base["estimate_methane_flux"])
    sentence["compose"] = {"accuracy": "add"}
    parse = _parse(sentence, "retrieve_convert_mask_quantify")
    _, plans = selection.select_parse(knowledge_base, sentence, parse, "declared")
    plan = next(p for p in plans if p.strategies[-1] == "cross_sectional_flux")
    assert plan.accuracy == pytest.approx(0.43, abs=1e-9)
    assert not plan.feasible


def test_the_flux_methods_read_the_wind_as_two_parts(knowledge_base):
    """The clause is given the wind whole; each method binds its speed and direction."""
    bindings = knowledge_base["quantify_flux"]["bindings"]
    for strategy in ("ime_flux", "cross_sectional_flux"):
        inputs = bindings[strategy]["inputs"]
        assert inputs["wind_speed"] == "wind_estimate.speed"
        assert inputs["wind_direction"] == "wind_estimate.direction"
        assert "wind_direction" in knowledge_base[strategy]["contract"]["inputs"]


def test_the_conversion_error_belongs_to_the_factor(knowledge_base):
    """Multiplying is exact; the 3 % is the air density's, stated by the binding."""
    assert knowledge_base["scale_by_constant"]["costs"]["accuracy"]["expr"] == "0.0"
    sentence = knowledge_base["estimate_methane_flux"]
    column = knowledge_base["convert_column_units"]
    verdict = selection.select_clause(knowledge_base, sentence, column)[0]
    assert verdict.accuracy == pytest.approx(0.03)
    ranking = knowledge_base["rank_facilities_by_unreported_methane"]
    yearly = knowledge_base["convert_rate_to_annual"]
    verdict = selection.select_clause(knowledge_base, ranking, yearly)[0]
    assert verdict.accuracy == 0.0

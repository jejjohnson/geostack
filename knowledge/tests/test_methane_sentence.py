"""The methane sentence end to end: entries are consistent, selection decides, the bench
agrees."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, evidence, selection, validate


KNOWLEDGE = Path(__file__).resolve().parent.parent
ROOT = KNOWLEDGE / "kb"
BENCH = evidence.load(KNOWLEDGE / "evidence")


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
        # dimensionless groups, the modelling course's, and the change of time
        # scale, the geospatial course's, also convert units
        "nondimensionalise": "wrong_answer",
        "time_scale_conversion": "wrong_answer",
        "threshold_mask": "admitted",
        "learned_segmentation": "undetermined",
        # a general word added for the heatwave sentence is offered here too
        "exceeds_reference": "unbound",
        "ime_flux": "admitted",
        "steady_mass_balance": "unbound",
        "cross_sectional_flux": "admitted",
        # words of later sentences, offered for the same verbs and ruled out by
        # the answer they give: a grid of emissions, a probability per cell (the
        # factorisation that was offered here now has the narrower verb decompose)
        "analytical_bayesian_inversion": "wrong_answer",
        "split_based_mixture": "wrong_answer",
        "global_mixture": "wrong_answer",
        # the geoid's subtraction, offered for the same narrower verb
        "geoid_height_correction": "wrong_answer",
    }


def test_best_plan_meets_the_sentence_budgets(knowledge_base):
    sentence = knowledge_base["estimate_methane_flux"]
    parse = _parse(sentence, "retrieve_convert_mask_quantify")
    _, plans = selection.select_parse(knowledge_base, sentence, parse)
    best = plans[0]
    assert best.feasible
    assert best.strategies[-1] == "cross_sectional_flux"
    # ε = √(0.10² + 0.03² + 0² + 0.20² + 0.10²), the last term from the wind
    assert best.accuracy == pytest.approx(0.2468, abs=1e-4)


def test_the_bench_adds_caveats_and_changes_no_cost(knowledge_base):
    # Decision 2: plans are ranked on what the entries declare; what the bench
    # found in its simulated world is attached to the plan, labelled with the world.
    sentence = knowledge_base["estimate_methane_flux"]
    _, declared = selection.select_sentence(knowledge_base, sentence)
    _, with_bench = selection.select_sentence(knowledge_base, sentence, BENCH)
    assert [p.accuracy for p in with_bench] == [p.accuracy for p in declared]
    assert [p.strategies for p in with_bench] == [p.strategies for p in declared]
    assert all(plan.caveats == () for plan in declared)
    by_flux = {plan.strategies[-1]: plan for plan in with_bench}
    assert by_flux["ime_flux"].caveats == (
        "bench, permian_point_source_v1 (referee rung): "
        "relative error -0.21 to -0.13 over 8 seeds",
    )
    assert (
        by_flux["cross_sectional_flux"]
        .caveats[0]
        .startswith("bench, permian_point_source_v1 (referee rung): relative error")
    )


def test_a_caveat_counts_only_for_its_own_chain_and_sentence(knowledge_base):
    sentence = knowledge_base["estimate_methane_flux"]
    chain = ("matched_filter", "scale_by_constant", "threshold_mask", "ime_flux")
    assert selection.caveats(knowledge_base, sentence, chain, BENCH) != ()
    # another mask in the chain: the bench never ran it
    other = ("matched_filter", "scale_by_constant", "learned_segmentation", "ime_flux")
    assert selection.caveats(knowledge_base, sentence, other, BENCH) == ()
    # the same chain asked of another sentence
    elsewhere = knowledge_base["detect_methane_plume"]
    assert selection.caveats(knowledge_base, elsewhere, chain, BENCH) == ()


def test_the_code_default_error_rules_out_the_mass_enhancement(knowledge_base):
    # plumax reports ±50 % for IMEEstimate; with that declared, the chain is over 25 %,
    # and the bench's smaller error in one simulated world does not overrule it.
    sentence = knowledge_base["estimate_methane_flux"]
    _, plans = selection.select_sentence(knowledge_base, sentence, BENCH)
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
    _, plans = selection.select_parse(knowledge_base, sentence, parse)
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

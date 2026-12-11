"""The content gaps the course batches left, closed: the operators course's chapters 0,
12 and 15, and the last seeds of the numerical methods, scientific ML and modelling
courses, each bound by a sentence."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
PLANS = {
    "how_ill_posed_are_the_unit_plumes": ("singular_value_decomposition",),
    "how_ill_conditioned_is_the_background": ("eigen_decomposition",),
    "forecast_an_ensemble_with_a_neural_operator": ("fourier_neural_operator",),
    "tune_an_analysis_by_its_hypergradient": ("implicit_differentiation",),
    "red_noise_records_at_a_buoy": ("euler_maruyama_step",),
    "probability_of_a_record_summer": ("importance_sampling",),
    "intervals_around_a_learned_map": ("split_conformal_interval",),
    "close_a_gulf_stream_heat_budget": ("budget_residual",),
    "dimensionless_numbers_of_the_gulf_stream": ("nondimensionalise",),
    "is_the_twin_error_only_noise": ("twin_experiment", "residual_structure_test"),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _verdicts(knowledge_base, sentence, clause) -> dict[str, str]:
    judged = selection.select_clause(knowledge_base, sentence, knowledge_base[clause])
    return {verdict.strategy: verdict.verdict for verdict in judged}


def _feasible(plans) -> list[tuple[str, ...]]:
    return [plan.strategies for plan in plans if plan.feasible]


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert _feasible(plans)[0] == PLANS[name]


def test_the_symmetric_eigensolver_needs_a_symmetric_matrix(knowledge_base):
    plumes = _verdicts(
        knowledge_base,
        knowledge_base["how_ill_posed_are_the_unit_plumes"],
        "spectrum_of_unit_plumes",
    )
    assert plumes["eigen_decomposition"] == "wrong_answer"
    covariance = _verdicts(
        knowledge_base,
        knowledge_base["how_ill_conditioned_is_the_background"],
        "spectrum_of_background_covariance",
    )
    # both admitted for the covariance: 4 n³ / 3 against 4 m n²
    assert covariance["eigen_decomposition"] == "admitted"
    assert covariance["singular_value_decomposition"] == "admitted"


def test_without_a_trained_operator_only_a_cluster_can_step_the_ensemble(
    knowledge_base,
):
    sentence = copy.deepcopy(
        knowledge_base["forecast_an_ensemble_with_a_neural_operator"]
    )
    sentence["declares"]["trained_model_available"] = False
    found = selection.select_on_platforms(knowledge_base, sentence)
    # a thousand runs of 288 four-stage steps: four hours on one node
    assert _feasible(found["workstation_16gb"][1]) == []
    # the members are independent, so the stepping spreads over 32 nodes
    assert _feasible(found["cluster_32_nodes"][1])[0] == ("runge_kutta_step",)


def test_a_minimiser_stopped_early_needs_the_unrolled_gradient(knowledge_base):
    sentence = knowledge_base["tune_an_analysis_by_its_hypergradient"]
    found = _verdicts(knowledge_base, sentence, "hypergradient_of_the_analysis")
    # 500 iterates of ten million cells: 40 GB
    assert found["unrolled_differentiation"] == "infeasible"
    changed = copy.deepcopy(sentence)
    changed["declares"]["converged_to_optimum"] = False
    found = _verdicts(knowledge_base, changed, "hypergradient_of_the_analysis")
    assert found["implicit_differentiation"] == "wrong_answer"
    changed["sizes"]["N"] = 100000
    clause = copy.deepcopy(knowledge_base["hypergradient_of_the_analysis"])
    for binding in clause["bindings"].values():
        binding["sizes"]["N"] = 100000
    judged = selection.select_clause(knowledge_base, changed, clause)
    found = {verdict.strategy: verdict.verdict for verdict in judged}
    # on a hundred thousand cells the iterates fit
    assert found["unrolled_differentiation"] == "admitted"


def test_a_plain_average_misses_a_rare_event(knowledge_base):
    sentence = knowledge_base["probability_of_a_record_summer"]
    found = _verdicts(knowledge_base, sentence, "estimate_record_probability")
    assert found["monte_carlo_estimate"] == "wrong_answer"


def test_conformal_intervals_need_exchangeable_errors(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["intervals_around_a_learned_map"])
    sentence["declares"]["exchangeable"] = False
    found = _verdicts(knowledge_base, sentence, "conformal_interval_per_cell")
    assert found["split_conformal_interval"] == "wrong_answer"


def test_the_courses_last_seeds_are_bound(knowledge_base):
    bound = (
        "eigen_decomposition",
        "euler_maruyama_step",
        "importance_sampling",
        "split_conformal_interval",
        "budget_residual",
        "nondimensionalise",
        "residual_structure_test",
    )
    assert [name for name in bound if knowledge_base[name].get("status")] == []

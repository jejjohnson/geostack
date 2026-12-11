"""The sentences taken from the numerical methods and scientific ML courses, whose
running example is the Gulf Stream: a quasi-geostrophic model stepped, verified and
assimilated, and a learned map validated and scored."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
# Each sentence, and the plan selection chooses for it.
PLANS = {
    "step_qg_model_ten_days": ("runge_kutta_step",),
    "mix_a_column_for_a_month": ("implicit_euler_step",),
    "advect_sst_with_long_steps": ("semi_lagrangian_advection",),
    "tracer_gradient_spectrally": ("spectral_derivative",),
    "argo_profile_at_every_metre": ("cubic_spline_interpolation",),
    "sla_variogram_along_track": ("empirical_variogram",),
    "virtual_drifters_in_the_gulf_stream": ("particle_advection",),
    "verify_qg_order_of_accuracy": ("grid_convergence_test",),
    "twin_experiment_for_mapping": ("twin_experiment",),
    "update_todays_sea_level_map": ("kalman_update",),
    "rank_qg_parameter_sensitivity": ("variance_based_sensitivity",),
    "validate_a_learned_map_on_unseen_regions": ("blocked_cross_validation",),
    "score_an_ssh_ensemble_forecast": ("continuous_ranked_probability_score",),
    "fit_a_background_model_by_minibatches": ("stochastic_gradient_descent",),
    "decide_which_detections_to_notify": ("expected_loss_decision",),
    "fit_many_stations_together": ("variational_inference",),
    "decide_heat_warnings": ("expected_loss_decision",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _verdicts(knowledge_base, sentence, clause) -> dict[str, str]:
    judged = selection.select_clause(knowledge_base, sentence, knowledge_base[clause])
    return {verdict.strategy: verdict.verdict for verdict in judged}


def _best(knowledge_base, sentence) -> tuple[str, ...]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return plans[0].strategies


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert plans[0].feasible
    assert plans[0].strategies == PLANS[name]


def test_the_seeds_these_sentences_bind_left_the_seeds(knowledge_base):
    bound = (
        "explicit_euler_step",
        "runge_kutta_step",
        "implicit_euler_step",
        "semi_lagrangian_advection",
        "spectral_derivative",
        "cubic_spline_interpolation",
        "empirical_variogram",
        "particle_advection",
        "grid_convergence_test",
        "twin_experiment",
        "kalman_update",
        "variance_based_sensitivity",
        "blocked_cross_validation",
        "continuous_ranked_probability_score",
        "stochastic_gradient_descent",
        "expected_loss_decision",
        "variational_inference",
    )
    assert [name for name in bound if knowledge_base[name].get("status")] == []
    # each keeps the course that teaches it
    assert all(knowledge_base[name].get("courses") for name in bound)


def test_inside_the_limit_the_order_of_the_scheme_decides(knowledge_base):
    sentence = knowledge_base["step_qg_model_ten_days"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    by_strategy = {plan.strategies: plan for plan in plans}
    # error h = 0.05 for both first-order schemes, h⁴ for the fourth-order one
    assert not by_strategy[("explicit_euler_step",)].feasible
    assert not by_strategy[("implicit_euler_step",)].feasible
    assert by_strategy[("runge_kutta_step",)].accuracy == pytest.approx(0.05**4)
    changed = copy.deepcopy(sentence)
    changed["budgets"]["relative_tolerance"] = 0.1
    # a loose tolerance lets the cheapest step through
    assert _best(knowledge_base, changed) == ("explicit_euler_step",)


def test_past_the_limit_only_the_stable_steps_are_admitted(knowledge_base):
    column = _verdicts(
        knowledge_base,
        knowledge_base["mix_a_column_for_a_month"],
        "mix_column_a_month",
    )
    assert column["explicit_euler_step"] == "wrong_answer"
    assert column["runge_kutta_step"] == "wrong_answer"
    assert column["implicit_euler_step"] == "admitted"
    sst = _verdicts(
        knowledge_base,
        knowledge_base["advect_sst_with_long_steps"],
        "advect_sst_ten_days",
    )
    # both stable: 40 T P for the departure points against 30 K T N for the solves
    assert sst["semi_lagrangian_advection"] == "admitted"
    assert sst["implicit_euler_step"] == "admitted"
    assert sst["runge_kutta_step"] == "wrong_answer"


def test_a_spectral_derivative_needs_a_periodic_domain(knowledge_base):
    sentence = knowledge_base["tracer_gradient_spectrally"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    by_strategy = {plan.strategies: plan for plan in plans}
    # q²/6 = 0.107 for a wave of eight cells, over the 5 % tolerance
    assert not by_strategy[("finite_difference_derivative",)].feasible
    changed = copy.deepcopy(sentence)
    changed["declares"]["periodic_domain"] = False
    found = _verdicts(knowledge_base, changed, "tracer_gradient_on_periodic_channel")
    assert found["spectral_derivative"] == "wrong_answer"
    _, plans = selection.select_sentence(knowledge_base, changed)
    assert not plans[0].feasible


def test_the_variogram_holds_every_pair(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["sla_variogram_along_track"])
    sentence["sizes"]["n"] = 100000
    # n² pairs: 10¹⁰ numbers on a 16 GB workstation
    found = _verdicts(knowledge_base, sentence, "sla_variogram")
    assert found["empirical_variogram"] == "infeasible"


def test_the_exact_update_is_cheaper_and_needs_a_linear_problem(knowledge_base):
    sentence = knowledge_base["update_todays_sea_level_map"]
    found = _verdicts(knowledge_base, sentence, "update_sla_with_todays_tracks")
    # M³ + N M² against the variational analysis and its 30 probes of the variance
    assert found["kalman_update"] == "admitted"
    assert found["variational_assimilation_laplace"] == "admitted"
    changed = copy.deepcopy(sentence)
    changed["declares"]["linear_regime"] = False
    assert _best(knowledge_base, changed) == ("variational_assimilation_laplace",)


def test_more_samples_than_memory_need_minibatches(knowledge_base):
    sentence = knowledge_base["fit_a_background_model_by_minibatches"]
    found = _verdicts(knowledge_base, sentence, "fit_background_model")
    assert found["ordinary_least_squares"] == "infeasible"
    changed = copy.deepcopy(sentence)
    changed["sizes"]["n"] = 1.0e6
    # a million soundings: 2 n p² is three seconds against the minibatches' eighty
    assert _best(knowledge_base, changed) == ("ordinary_least_squares",)


def test_an_approximate_posterior_when_sampling_takes_days(knowledge_base):
    sentence = knowledge_base["fit_many_stations_together"]
    found = _verdicts(knowledge_base, sentence, "fit_hierarchical_gev")
    assert found["posterior_sampling"] == "infeasible"
    assert found["variational_inference"] == "admitted"
    changed = copy.deepcopy(sentence)
    changed["question"]["requirement"] = "calibrated_interval"
    clause = copy.deepcopy(knowledge_base["fit_hierarchical_gev"])
    clause["question"]["requirement"] = "calibrated_interval"
    judged = selection.select_clause(knowledge_base, changed, clause)
    found = {verdict.strategy: verdict.verdict for verdict in judged}
    # the closest member of a family is not a calibrated interval
    assert found["variational_inference"] == "wrong_answer"


def test_verification_and_twins_answer_different_questions(knowledge_base):
    order = _verdicts(
        knowledge_base,
        knowledge_base["verify_qg_order_of_accuracy"],
        "check_qg_order",
    )
    twin = _verdicts(
        knowledge_base,
        knowledge_base["twin_experiment_for_mapping"],
        "run_mapping_twin",
    )
    assert order == {
        "grid_convergence_test": "admitted",
        "twin_experiment": "wrong_answer",
    }
    assert twin == {
        "twin_experiment": "admitted",
        "grid_convergence_test": "wrong_answer",
    }


def test_a_proper_score_and_blocks_are_their_own_answers(knowledge_base):
    scored = _verdicts(
        knowledge_base,
        knowledge_base["score_an_ssh_ensemble_forecast"],
        "score_ssh_ensemble",
    )
    assert scored["mse_skill_score"] == "wrong_answer"
    blocked = _verdicts(
        knowledge_base,
        knowledge_base["validate_a_learned_map_on_unseen_regions"],
        "score_mapper_on_unseen_regions",
    )
    assert blocked["random_holdout"] == "wrong_answer"


def test_one_decision_rule_serves_methane_and_heat(knowledge_base):
    users = {
        clause["id"]
        for clause in entries.by_part(knowledge_base, "clause")
        if "expected_loss_decision" in clause.get("bindings", {})
    }
    assert users == {"choose_notifications", "choose_heat_warnings"}

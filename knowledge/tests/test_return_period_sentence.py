"""The return period sentence: two readings, and methods the declarations rule out."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, reuse, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
SENTENCE = "estimate_heat_return_period"
FIT = "fit_annual_maxima"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _best_plans(knowledge_base, sentence) -> dict[str, tuple[str, ...]]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    best: dict[str, tuple[str, ...]] = {}
    for plan in plans:
        if plan.feasible:
            best.setdefault(plan.parse, plan.strategies)
    return best


def test_both_readings_pass_the_join_check(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []


def test_each_reading_has_one_feasible_plan(knowledge_base):
    best = _best_plans(knowledge_base, knowledge_base[SENTENCE])
    assert best == {
        "block_maxima": ("sample_maximum", "posterior_sampling", "gev_return_period"),
        "peaks_over_threshold": (
            "empirical_quantile",
            "exceeds_reference",
            "runs_declustering",
            "posterior_sampling",
            "gpd_poisson_return_period",
        ),
    }


def test_three_fitting_methods_are_ruled_out_each_for_its_own_reason(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    verdicts = selection.select_clause(knowledge_base, sentence, knowledge_base[FIT])
    found = {
        verdict.strategy: (verdict.verdict, verdict.reason) for verdict in verdicts
    }
    assert found["posterior_sampling"][0] == "admitted"
    # a large-sample error formula, and 40 values for four parameters
    assert found["maximum_likelihood"][0] == "wrong_answer"
    assert "asymptotic_regime" in found["maximum_likelihood"][1]
    # resampling treats the years as interchangeable, and the record warms
    assert found["bootstrap_interval"][0] == "wrong_answer"
    assert "stationary" in found["bootstrap_interval"][1]
    # no interval at all
    assert found["l_moments_fit"][0] == "wrong_answer"
    assert "best_estimate" in found["l_moments_fit"][1]


def test_a_long_record_admits_maximum_likelihood_and_it_is_faster(knowledge_base):
    sentence = copy.deepcopy(knowledge_base[SENTENCE])
    sentence["declares"]["asymptotic_regime"] = True
    best = _best_plans(knowledge_base, sentence)
    assert best["block_maxima"][1] == "maximum_likelihood"


def test_a_record_without_a_trend_admits_the_bootstrap(knowledge_base):
    sentence = copy.deepcopy(knowledge_base[SENTENCE])
    sentence["declares"]["stationary"] = True
    verdicts = selection.select_clause(knowledge_base, sentence, knowledge_base[FIT])
    admitted = {v.strategy for v in verdicts if v.verdict == "admitted"}
    assert admitted == {"posterior_sampling", "bootstrap_interval"}


def test_a_reading_cannot_be_read_with_the_other_readings_formula(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    clause = knowledge_base["read_block_return_period"]
    verdicts = selection.select_clause(knowledge_base, sentence, clause)
    found = {verdict.strategy: verdict.verdict for verdict in verdicts}
    assert found == {
        "gev_return_period": "admitted",
        # not bound here, so not applied to the draws: one answer, no interval
        "gpd_poisson_return_period": "wrong_answer",
        # the attribution sentence's ratio, likewise one answer when not lifted
        "gev_probability_ratio": "wrong_answer",
        # a factorisation, offered under the core verb transformation
        "singular_value_decomposition": "wrong_answer",
    }


def test_the_threshold_reading_reuses_two_methods_of_the_heatwave_sentence(
    knowledge_base,
):
    heatwaves = reuse.reached(knowledge_base, knowledge_base["find_heatwave_events"])
    periods = reuse.reached(knowledge_base, knowledge_base[SENTENCE])
    assert {"empirical_quantile", "exceeds_reference"} <= heatwaves & periods


def test_a_fit_takes_two_steps_from_the_assimilation(knowledge_base):
    fit_steps = knowledge_base["maximum_likelihood"]["steps"]
    assert "descent_update" in fit_steps
    assert "descent_update" in knowledge_base["variational_assimilation"]["steps"]
    assert "laplace_covariance" in fit_steps
    with_errors = knowledge_base["variational_assimilation_laplace"]["steps"]
    assert "laplace_covariance" in with_errors
    rows = {row.sentence: row for row in reuse.reuse(knowledge_base)}
    # The third is the resampling, which the sea level trend also loops over, and the
    # fourth the threshold mark, which the eddy sentence uses.
    assert rows[SENTENCE].shared_strategies == 4


def test_the_annual_maxima_carry_their_years_along(knowledge_base):
    binding = knowledge_base["take_annual_maximum"]["bindings"]["sample_maximum"]
    contract = knowledge_base["sample_maximum"]["contract"]
    maximum = validate.bound_dims(contract["outputs"]["maximum"]["dims"], binding)
    assert maximum == ["year"]
    assert binding["passes"] == {"annual_maxima.covariate": "year_index"}


def test_a_point_method_applied_to_every_draw_answers_with_a_distribution(
    knowledge_base,
):
    sentence = knowledge_base[SENTENCE]
    clause = knowledge_base["read_block_return_period"]
    moods = knowledge_base["gev_return_period"]["satisfies"]
    assert [(mood["question"], mood["requirement"]) for mood in moods] == [
        ("point_value", "best_estimate")
    ]
    assert clause["question"]["requirement"] == "calibrated_interval"
    lifted = selection.select_clause(knowledge_base, sentence, clause)[0]
    assert (lifted.strategy, lifted.verdict) == ("gev_return_period", "admitted")
    # without the draws it is one answer, and the clause asked for an interval
    unlifted = copy.deepcopy(clause)
    del unlifted["bindings"]["gev_return_period"]["lifted_over"]
    alone = selection.select_clause(knowledge_base, sentence, unlifted)
    assert {verdict.verdict for verdict in alone} == {"wrong_answer"}


def test_the_draws_multiply_the_cost(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    clause = knowledge_base["read_block_return_period"]
    verdict = selection.select_clause(knowledge_base, sentence, clause)[0]
    # seconds = draws · 100 p / (flops per second)
    assert verdict.time_seconds == pytest.approx(4000 * 100 * 4 / 1.0e9)


def test_the_level_asked_is_the_same_for_every_draw(knowledge_base):
    def per_draw(changed):
        changed["reference_level"]["dims"] = ["epoch"]

    changed = copy.deepcopy(knowledge_base)
    per_draw(changed)
    problems = validate.validate(changed)
    assert any("level dims differ from reference_level" in p for p in problems)
    assert validate.validate(knowledge_base) == []

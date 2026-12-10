"""The methane sentences about a year of overpasses and a basin: the detection curve,
the annual emissions it corrects, the watchlist, and the basin inversion."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
SENTENCES = (
    "estimate_detection_probability",
    "estimate_annual_emissions_from_overpasses",
    "group_detections_into_sources",
    "invert_basin_emissions",
)


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _best(knowledge_base, sentence) -> tuple[str, ...]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    feasible = [plan for plan in plans if plan.feasible]
    return feasible[0].strategies


def _verdicts(knowledge_base, sentence, clause) -> dict[str, str]:
    judged = selection.select_clause(knowledge_base, sentence, knowledge_base[clause])
    return {verdict.strategy: verdict.verdict for verdict in judged}


@pytest.mark.parametrize("name", SENTENCES)
def test_every_parse_passes_the_join_check(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []


def test_the_detection_curve_is_a_logistic_fit_on_rate_over_wind(knowledge_base):
    sentence = knowledge_base["estimate_detection_probability"]
    assert _best(knowledge_base, sentence) == (
        "elementwise_ratio",
        "logistic_regression",
    )


def test_bins_need_a_well_sampled_year(knowledge_base):
    sentence = knowledge_base["estimate_detection_probability"]
    found = _verdicts(knowledge_base, sentence, "fit_detection_curve")
    assert found["binned_detection_fraction"] == "wrong_answer"
    changed = copy.deepcopy(sentence)
    changed["declares"]["well_sampled"] = True
    found = _verdicts(knowledge_base, changed, "fit_detection_curve")
    assert found["binned_detection_fraction"] == "admitted"


def test_the_curve_one_sentence_fits_is_what_the_next_is_given(knowledge_base):
    fit = knowledge_base["fit_detection_curve"]
    annual = knowledge_base["estimate_annual_emissions_from_overpasses"]
    assert fit["output"] in annual["given"]


def test_annual_emissions_need_the_curve_to_have_an_interval(knowledge_base):
    sentence = knowledge_base["estimate_annual_emissions_from_overpasses"]
    found = _verdicts(knowledge_base, sentence, "estimate_mean_emission_rate")
    assert found["thinned_marked_point_process"] == "admitted"
    # persistence times the mean rate seen: one number, and no allowance for misses
    assert found["persistence_weighted_mean"] == "wrong_answer"
    changed = copy.deepcopy(sentence)
    del changed["declares"]["detection_probability_known"]
    found = _verdicts(knowledge_base, changed, "estimate_mean_emission_rate")
    assert found["thinned_marked_point_process"] == "undetermined"


def test_the_watchlist_groups_then_places_then_keeps_the_new(knowledge_base):
    sentence = knowledge_base["group_detections_into_sources"]
    assert _best(knowledge_base, sentence) == (
        "density_clustering",
        "sample_mean",
        "distance_anti_join",
    )
    # the course's density clustering left the seeds when the watchlist bound it
    assert knowledge_base["density_clustering"].get("status") is None
    assert knowledge_base["density_clustering"]["verb"] == "cluster"


def test_the_anti_join_states_a_latency(knowledge_base):
    costs = knowledge_base["distance_anti_join"]["costs"]
    assert knowledge_base["latency"]["part"] == "criterion"
    assert "latency" in costs


def test_the_inversion_reuses_the_column_maps_selection(knowledge_base):
    sentence = knowledge_base["invert_basin_emissions"]
    best = _best(knowledge_base, sentence)
    assert best == (
        "flag_predicate",
        "perturbation_jacobian",
        "analytical_bayesian_inversion",
    )
    assert sentence["parses"][0]["clauses"][0] == "select_valid_soundings"


def test_the_inversion_needs_a_linear_response(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["invert_basin_emissions"])
    sentence["declares"]["linear_regime"] = False
    found = _verdicts(knowledge_base, sentence, "invert_emissions_analytically")
    assert found["analytical_bayesian_inversion"] == "wrong_answer"


def test_the_jacobian_is_most_of_the_inversions_time(knowledge_base):
    # time = E · R / (flops per second) = 1000 · 10⁹ / 10⁹ for the Jacobian, against
    # (M E² + E³) / 10⁹ = 61 s for the inversion
    sentence = knowledge_base["invert_basin_emissions"]
    verdicts, _ = selection.select_sentence(knowledge_base, sentence)
    clauses = verdicts["select_jacobian_invert"]
    jacobian = clauses["build_transport_jacobian"][0]
    inversion = clauses["invert_emissions_analytically"][0]
    assert jacobian.time_seconds == pytest.approx(1000.0, rel=1e-12)
    assert inversion.time_seconds == pytest.approx(61.0, rel=1e-12)

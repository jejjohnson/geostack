"""The attribution and flood sentences, and the three sentences of the labelling and
review apps (geoapps)."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import costs, entries, reuse, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
SENTENCES = (
    "attribute_heatwave_to_warming",
    "map_flood_extent",
    "compare_two_detectors",
    "measure_labeller_agreement",
    "choose_scenes_to_label",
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


def test_attribution_fits_as_the_return_period_does(knowledge_base):
    sentence = knowledge_base["attribute_heatwave_to_warming"]
    assert _best(knowledge_base, sentence) == (
        "posterior_sampling",
        "gev_probability_ratio",
    )
    found = _verdicts(knowledge_base, sentence, "fit_maxima_against_warming")
    # the same three ruled out for the same reasons: 70 maxima, and a warming record
    assert found["maximum_likelihood"] == "wrong_answer"
    assert found["bootstrap_interval"] == "wrong_answer"
    periods = reuse.reached(
        knowledge_base, knowledge_base["estimate_heat_return_period"]
    )
    ratio = reuse.reached(knowledge_base, sentence)
    assert {"posterior_sampling", "gev_fit"} <= periods & ratio


def test_the_ratio_compares_a_climate_never_observed(knowledge_base):
    assert "counterfactual" in knowledge_base["gev_probability_ratio"]["requires"]


def test_a_rare_flood_needs_tiles_that_hold_both_classes(knowledge_base):
    sentence = knowledge_base["map_flood_extent"]
    assert _best(knowledge_base, sentence) == (
        "elementwise_difference",
        "split_based_mixture",
    )
    changed = copy.deepcopy(sentence)
    changed["declares"]["bimodal_histogram"] = True
    found = _verdicts(knowledge_base, changed, "classify_flooded_cells")
    assert found["global_mixture"] == "admitted"


def test_detectors_scored_on_the_same_scenes_are_compared_in_pairs(knowledge_base):
    sentence = knowledge_base["compare_two_detectors"]
    assert _best(knowledge_base, sentence) == ("mcnemar_test",)
    changed = copy.deepcopy(sentence)
    changed["declares"]["paired_samples"] = False
    found = _verdicts(knowledge_base, changed, "compare_detectors_on_same_scenes")
    assert found["two_proportion_z_test"] == "admitted"


def test_agreement_beyond_chance_rules_out_the_raw_share(knowledge_base):
    sentence = knowledge_base["measure_labeller_agreement"]
    assert _best(knowledge_base, sentence) == ("cohens_kappa",)
    found = _verdicts(knowledge_base, sentence, "score_labeller_agreement")
    assert found["percent_agreement"] == "wrong_answer"


def test_choosing_what_to_label_costs_a_persons_time(knowledge_base):
    sentence = knowledge_base["choose_scenes_to_label"]
    assert _best(knowledge_base, sentence) == ("uncertainty_sampling",)
    effort = knowledge_base["uncertainty_sampling"]["costs"]["human_effort"]
    assert knowledge_base["human_effort"]["part"] == "criterion"
    # 200 scenes at 2.4 minutes each: 8 hours, the sentence's day of one labeller
    assert costs.evaluate(effort["expr"], {"k": 200}) == pytest.approx(8.0)
    assert "sampling_bias" in knowledge_base["uncertainty_sampling"]["requires"]


def test_the_geoapps_sentences_are_their_own_application(knowledge_base):
    for name in SENTENCES[2:]:
        assert entries.application(knowledge_base[name]) == "geoapps"
    assert entries.application(knowledge_base["map_flood_extent"]) == "floods"

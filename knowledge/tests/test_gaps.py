"""The gaps the course batches left, closed: sentences asked on more than one platform,
reductions apart from integrals, every general verb used twice, a rival for the
expected-loss decision, and the rivals the pages name judged."""

from __future__ import annotations

import copy
from collections import defaultdict
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _best(plans) -> tuple[str, ...]:
    return next(plan for plan in plans if plan.feasible).strategies


def test_a_cluster_gives_the_exact_count_the_memory_it_needs(knowledge_base):
    found = selection.select_on_platforms(
        knowledge_base, knowledge_base["count_sources_seen"]
    )
    # 480 GB on one workstation; 15 GB a node when the count spreads over 32 nodes
    assert _best(found["workstation_16gb"][1]) == ("count_distinct_sketch",)
    assert _best(found["cluster_32_nodes"][1]) == ("exact_distinct_count",)


def test_a_method_that_cannot_spread_uses_one_node(knowledge_base):
    found = selection.select_on_platforms(
        knowledge_base, knowledge_base["fit_a_background_model_by_minibatches"]
    )
    verdicts = found["cluster_32_nodes"][0]["fit"]["fit_background_model"]
    by_strategy = {verdict.strategy: verdict for verdict in verdicts}
    # least squares holds n p numbers in one solve: 640 GB against a node's 64
    assert by_strategy["ordinary_least_squares"].verdict == "infeasible"
    workstation = found["workstation_16gb"][0]["fit"]["fit_background_model"]
    minibatches = [
        v for v in workstation if v.strategy == "stochastic_gradient_descent"
    ]
    # nor does a chain of minibatch steps spread: the same time on both
    assert by_strategy["stochastic_gradient_descent"].time_seconds == pytest.approx(
        minibatches[0].time_seconds
    )


def test_on_a_cluster_backward_runs_fit_the_day(knowledge_base):
    found = selection.select_on_platforms(
        knowledge_base, knowledge_base["footprints_for_a_year_at_four_towers"]
    )
    plans = found["cluster_32_nodes"][1]
    feasible = {plan.strategies for plan in plans if plan.feasible}
    assert ("backward_footprint",) in feasible
    # the emulator is still the fastest
    assert _best(plans) == ("footprint_emulator",)


def test_a_sentence_names_only_platforms(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["count_sources_seen"]["also_on"] = ["sample_mean"]
    problems = validate.validate(changed)
    assert any("unknown platform 'sample_mean'" in p for p in problems)


def test_an_integral_is_not_offered_the_reductions(knowledge_base):
    sentence = knowledge_base["column_from_a_profile"]
    clause = knowledge_base["integrate_profile_to_column"]
    judged = {
        v.strategy for v in selection.select_clause(knowledge_base, sentence, clause)
    }
    assert {"prefix_sum", "sample_mean", "count_distinct_sketch"}.isdisjoint(judged)
    assert "trapezoid_integration" in judged


def test_every_general_verb_is_used_by_two_sentences(knowledge_base):
    used = defaultdict(set)
    for sentence in entries.by_part(knowledge_base, "sentence"):
        for parse in sentence["parses"]:
            for name, _ in entries.flatten(parse):
                used[knowledge_base[name]["verb"]].add(sentence["id"])
    general = [
        verb["id"]
        for verb in entries.by_part(knowledge_base, "verb")
        if verb["layer"] == "general"
    ]
    assert [verb for verb in general if len(used[verb]) < 2] == []


def test_a_threshold_of_one_half_needs_symmetric_losses(knowledge_base):
    sentence = knowledge_base["decide_which_detections_to_notify"]
    clause = knowledge_base["choose_notifications"]
    judged = selection.select_clause(knowledge_base, sentence, clause)
    found = {verdict.strategy: verdict.verdict for verdict in judged}
    assert found["fixed_threshold_decision"] == "wrong_answer"
    changed = copy.deepcopy(sentence)
    changed["declares"]["losses_symmetric"] = True
    _, plans = selection.select_sentence(knowledge_base, changed)
    # n comparisons against n k products
    assert _best(plans) == ("fixed_threshold_decision",)


@pytest.mark.parametrize(
    ("sentence", "clause", "rival"),
    [
        ("attach_wind_to_detections", "attach_wind_steps", "hash_lookup"),
        ("attach_wind_to_detections", "attach_wind_steps", "sort_merge_join"),
        ("plan_tomorrows_tasking", "assign_slots_to_sites", "max_flow"),
        ("list_upstream_facilities", "list_upstream_by_hops", "dijkstra_shortest_path"),
        (
            "find_facilities_near_soundings",
            "find_facilities_within_radius",
            "kd_tree_search",
        ),
    ],
)
def test_the_rivals_the_pages_name_are_judged(knowledge_base, sentence, clause, rival):
    judged = selection.select_clause(
        knowledge_base, knowledge_base[sentence], knowledge_base[clause]
    )
    found = {verdict.strategy: verdict.verdict for verdict in judged}
    assert found[rival] == "wrong_answer"
    assert not knowledge_base[rival].get("status")


def test_the_flood_areas_need_a_radius_when_six_days_apart(knowledge_base):
    sentence = knowledge_base["follow_flooded_areas"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert _best(plans) == ("nearest_centroid_tracking",)
    changed = copy.deepcopy(sentence)
    changed["declares"]["well_sampled"] = True
    _, plans = selection.select_sentence(knowledge_base, changed)
    # overlap is cheaper when the areas overlap from one acquisition to the next
    assert _best(plans) == ("overlap_tracking",)


def test_the_heat_content_chains_the_spline_into_the_integral(knowledge_base):
    sentence = knowledge_base["heat_content_of_a_profile"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert _best(plans) == ("cubic_spline_interpolation", "trapezoid_integration")

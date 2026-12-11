"""The sentences taken from the courses' tables of contents: algorithms, data
structures, databases, orchestration and geospatial, each binding seeds they teach."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
# Each sentence, and the plan selection chooses for it.
PLANS = {
    "attach_wind_to_detections": ("as_of_join",),
    "find_facilities_near_soundings": ("ball_tree_radius_query",),
    "list_upstream_facilities": ("breadth_first_search",),
    "group_facilities_into_networks": ("union_find",),
    "plan_tomorrows_tasking": ("min_cost_flow",),
    "count_sources_seen": ("count_distinct_sketch",),
    "propagate_wind_error_to_flux": ("monte_carlo_propagation",),
    "find_maintenance_at_detection": ("interval_tree_query",),
    "deduplicate_delivered_detections": ("deduplicate_by_key",),
    "average_basin_column_over_a_decade": ("distributed_mean",),
    "smooth_buoy_temperature": ("running_window_by_prefix_sums",),
    "rolling_maximum_temperature": ("window_aggregate",),
    "find_new_offered_scenes": ("bloom_filter_membership",),
    "rerun_after_an_input_changes": ("incremental_recompute", "topological_sort"),
    "heights_above_the_geoid": ("geoid_height_correction",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _verdicts(knowledge_base, sentence, clause) -> dict[str, str]:
    judged = selection.select_clause(knowledge_base, sentence, knowledge_base[clause])
    return {verdict.strategy: verdict.verdict for verdict in judged}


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
        "as_of_join",
        "breadth_first_search",
        "depth_first_search",
        "grid_index_search",
        "union_find",
        "min_cost_flow",
        "count_distinct_sketch",
        "linear_error_propagation",
        "monte_carlo_estimate",
        "prefix_sum",
        "window_aggregate",
        "bloom_filter_membership",
        "interval_tree_query",
        "deduplicate_by_key",
        "topological_sort",
        "incremental_recompute",
        "map_reduce",
        "geoid_height_correction",
    )
    assert [name for name in bound if knowledge_base[name].get("status")] == []
    # each keeps the course that teaches it
    assert all(knowledge_base[name].get("courses") for name in bound)


def test_a_grid_index_needs_points_spread_evenly(knowledge_base):
    sentence = knowledge_base["find_facilities_near_soundings"]
    found = _verdicts(knowledge_base, sentence, "find_facilities_within_radius")
    assert found["grid_index_search"] == "wrong_answer"
    changed = copy.deepcopy(sentence)
    changed["declares"]["evenly_spread"] = True
    _, plans = selection.select_sentence(knowledge_base, changed)
    # spread evenly, the grid is cheaper than the tree: 2 n + 30 m against 20 n + 60 m
    assert plans[0].strategies == ("grid_index_search",)


def test_a_walk_by_hops_is_breadth_first(knowledge_base):
    sentence = knowledge_base["list_upstream_facilities"]
    found = _verdicts(knowledge_base, sentence, "list_upstream_by_hops")
    assert found["breadth_first_search"] == "admitted"
    assert found["depth_first_search"] == "wrong_answer"


def test_memory_rules_out_the_exact_methods(knowledge_base):
    cases = {
        "count_sources_seen": ("count_distinct_sources", "exact_distinct_count"),
        "find_new_offered_scenes": (
            "check_offers_against_archive",
            "exact_membership",
        ),
        "average_basin_column_over_a_decade": ("average_decade_xch4", "sample_mean"),
    }
    for name, (clause, exact) in cases.items():
        found = _verdicts(knowledge_base, knowledge_base[name], clause)
        assert found[exact] == "infeasible", name


def test_the_sketch_meets_the_counts_tolerance(knowledge_base):
    _, plans = selection.select_sentence(
        knowledge_base, knowledge_base["count_sources_seen"]
    )
    # HyperLogLog's 1.04 / √m with m = 4096 registers
    assert plans[0].accuracy == pytest.approx(0.0163)


def test_a_curved_function_needs_sampling(knowledge_base):
    sentence = knowledge_base["propagate_wind_error_to_flux"]
    found = _verdicts(knowledge_base, sentence, "propagate_wind_error")
    assert found["linear_error_propagation"] == "wrong_answer"
    changed = copy.deepcopy(sentence)
    changed["declares"]["linear_regime"] = True
    found = _verdicts(knowledge_base, changed, "propagate_wind_error")
    assert found["linear_error_propagation"] == "admitted"


def test_running_totals_serve_a_mean_and_not_a_maximum(knowledge_base):
    mean = _verdicts(
        knowledge_base,
        knowledge_base["smooth_buoy_temperature"],
        "running_mean_31_days",
    )
    maximum = _verdicts(
        knowledge_base,
        knowledge_base["rolling_maximum_temperature"],
        "rolling_seven_day_max",
    )
    assert mean["running_window_by_prefix_sums"] == "admitted"
    assert maximum["running_window_by_prefix_sums"] == "wrong_answer"
    assert maximum["window_aggregate"] == "admitted"


def test_a_window_that_holds_a_moment_is_not_the_latest_before_it(knowledge_base):
    sentence = knowledge_base["find_maintenance_at_detection"]
    found = _verdicts(knowledge_base, sentence, "find_maintenance_covering_detections")
    assert found["interval_tree_query"] == "admitted"
    assert found["as_of_join"] == "wrong_answer"

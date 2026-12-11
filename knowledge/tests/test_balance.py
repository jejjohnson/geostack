"""The balancing batch: methods first written for methane, put to work on floods,
extremes, the ocean, the catalogue and geoapps; where the other application's
declarations differ, the other method wins."""

from __future__ import annotations

import copy
from collections import defaultdict
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate
from geokb._src.reuse import application, reached


ROOT = Path(__file__).resolve().parent.parent / "kb"
PLANS = {
    "mask_a_flood_with_a_threshold": ("threshold_mask",),
    "river_systems_of_a_basin": ("union_find",),
    "reaches_below_a_dam": ("breadth_first_search",),
    "when_the_river_began_to_rise": ("cusum_change_point",),
    "typical_summer_maximum_despite_glitches": ("median_and_mad",),
    "heatwave_chance_by_soil_moisture": ("binned_detection_fraction",),
    "uncertainty_of_return_levels": ("monte_carlo_propagation",),
    "drought_at_each_heatwave_onset": ("as_of_join",),
    "patterns_of_european_summers": ("principal_components",),
    "argo_floats_near_crossovers": ("grid_index_search",),
    "mean_of_a_forty_year_sst_archive": ("distributed_mean",),
    "smooth_an_sst_map": ("fft_convolution",),
    "ensemble_covariance_of_a_column": ("shrinkage_covariance",),
    "send_gliders_to_eddies": ("min_cost_flow",),
    "latest_granule_of_each_scene": ("deduplicate_by_key",),
    "count_scenes_across_missions": ("count_distinct_sketch",),
    "scenes_far_from_labelled_sites": ("distance_anti_join",),
    "next_zoom_level_of_a_mosaic": ("pyramid_downsample",),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _best(knowledge_base, sentence) -> tuple[str, ...]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return next(plan for plan in plans if plan.feasible).strategies


def _apps(knowledge_base) -> dict[str, set[str]]:
    found = defaultdict(set)
    for sentence in entries.by_part(knowledge_base, "sentence"):
        for name in reached(knowledge_base, sentence):
            found[name].add(application(sentence))
    return found


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    assert application(sentence) != "methane"
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert _best(knowledge_base, sentence) == PLANS[name]


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_plan_was_first_written_for_methane(knowledge_base, name):
    apps = _apps(knowledge_base)
    assert "methane" in apps[PLANS[name][0]]


def test_where_the_declarations_differ_the_other_method_wins(knowledge_base):
    # methane's facilities crowd, so a ball tree; floats are even, so a grid
    assert _best(knowledge_base, knowledge_base["find_facilities_near_soundings"]) == (
        "ball_tree_radius_query",
    )
    # methane's 300 overpasses are too few to bin; 20 000 days are not
    assert _best(
        knowledge_base, knowledge_base["heatwave_chance_by_soil_moisture"]
    ) == ("binned_detection_fraction",)
    sentence = copy.deepcopy(knowledge_base["heatwave_chance_by_soil_moisture"])
    sentence["declares"]["well_sampled"] = False
    assert _best(knowledge_base, sentence) == ("logistic_regression",)


def test_the_cluster_counts_the_scenes_exactly(knowledge_base):
    found = selection.select_on_platforms(
        knowledge_base, knowledge_base["count_scenes_across_missions"]
    )
    feasible = [p.strategies for p in found["cluster_32_nodes"][1] if p.feasible]
    # 1.2 TB for the exact set, 37.5 GB a node over 32
    assert feasible[0] == ("exact_distinct_count",)


def test_a_record_free_of_glitches_takes_the_running_mean(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["typical_summer_maximum_despite_glitches"])
    sentence["declares"]["free_of_outliers"] = True
    # 3 n against the 40 n of the median and MAD
    assert _best(knowledge_base, sentence) == ("running_statistics",)


def test_fewer_strategies_serve_methane_alone(knowledge_base):
    apps = _apps(knowledge_base)
    general = [
        entry["id"]
        for entry in entries.by_part(knowledge_base, "strategy")
        if entry["layer"] == "general" and not entry.get("status")
    ]
    only_methane = [name for name in general if apps[name] == {"methane"}]
    shared = [name for name in general if len(apps[name]) >= 2]
    # 65 served methane alone and 26 two applications before the batch
    assert len(only_methane) < 40
    assert len(shared) > 50

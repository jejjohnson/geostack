"""The last seeds: the sentences that bind the remaining methods of the algorithms,
data structures, geospatial, visualisation, orchestration, engineering, maths and geo
apps courses, after which no strategy is a seed."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
PLANS = {
    "soundings_in_utm_metres": ("map_projection",),
    "plume_pixels_on_the_map": ("affine_georeference",),
    "parallax_of_an_oblique_scene": ("terrain_parallax_correction",),
    "solar_zenith_of_soundings": ("solar_position",),
    "benchmarks_in_itrf": ("datum_shift",),
    "gnss_motion_by_a_tide_gauge": ("geodetic_to_ecef", "ecef_to_enu"),
    "altimeter_times_on_tai": ("time_scale_conversion",),
    "drifters_from_their_eddy_centres": ("geodesic_distance",),
    "model_heights_at_the_tracks": ("sparse_matvec",),
    "contours_of_the_gulf_stream": ("marching_squares_contours",),
    "gauge_hours_for_altimeter_passes": ("binary_search",),
    "follow_a_buoy_as_days_arrive": ("exponential_smoothing",),
    "percentile_of_european_daily_maxima": ("quickselect",),
    "climate_regions_of_stations": ("k_means",),
    "align_2022_with_2003": ("dynamic_time_warping",),
    "count_summer_maxima_by_bin": ("histogram",),
    "test_the_red_noise_generator": ("standard_error_bound_test",),
    "despeckle_a_basin_mosaic": (
        "split_into_patches",
        "median_filter",
        "stitch_patches",
    ),
    "clean_a_basin_flood_mask": (
        "split_into_patches",
        "morphological_opening",
        "stitch_patches",
    ),
    "how_far_from_the_flood": ("distance_transform",),
    "hillshade_under_the_flood_map": ("hillshade",),
    "colour_a_column_for_the_viewer": ("colour_mapping",),
    "serve_the_most_urgent_scene": ("heap_select",),
    "audit_sample_of_scenes": ("reservoir_sampling",),
    "reuse_pipeline_results": ("content_addressed_cache",),
    "store_a_label_mask_as_runs": ("run_length_encoding",),
    "order_an_archive_along_a_curve": ("space_filling_key", "radix_sort"),
}


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _best(knowledge_base, sentence) -> tuple[str, ...]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return next(plan for plan in plans if plan.feasible).strategies


@pytest.mark.parametrize("name", sorted(PLANS))
def test_each_sentence_joins_and_selects_its_plan(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    assert _best(knowledge_base, sentence) == PLANS[name]


def test_no_strategy_is_a_seed_any_more(knowledge_base):
    strategies = entries.by_part(knowledge_base, "strategy")
    assert [entry["id"] for entry in strategies if entry.get("status")] == []


def test_integer_keys_sort_digit_by_digit(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["order_an_archive_along_a_curve"])
    # 8 n against 20 n for a comparison sort
    assert _best(knowledge_base, sentence)[-1] == "radix_sort"
    sentence["declares"]["integer_keys"] = False
    assert _best(knowledge_base, sentence)[-1] == "sort_by_key"


def test_a_few_queries_in_a_sorted_record_are_searched(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["gauge_hours_for_altimeter_passes"])
    # 20 m for 50 passes against 20 (m + n) for the join over 262 800 hours
    assert _best(knowledge_base, sentence) == ("binary_search",)
    sentence["declares"]["sorted_input"] = False
    assert _best(knowledge_base, sentence) == ("as_of_join",)


def test_one_patch_at_a_time_is_what_fits(knowledge_base):
    sentence = knowledge_base["despeckle_a_basin_mosaic"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    # one patch of 1.7·10⁷ cells in memory, 600 times round
    assert plans[0].memory_bytes < 1.0e9
    clause = copy.deepcopy(knowledge_base["despeckle_each_patch"])
    clause["bindings"]["median_filter"]["sizes"]["patch"] = 600
    judged = selection.select_clause(knowledge_base, sentence, clause)
    found = {verdict.strategy: verdict.verdict for verdict in judged}
    # all 600 patches held at once: 166 GB
    assert found["median_filter"] == "infeasible"

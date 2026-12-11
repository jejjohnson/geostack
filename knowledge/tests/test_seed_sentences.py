"""The four sentences that use methods seeded from the courses."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
# Each sentence with the one chain it selects.
PLANS = {
    "find_emission_change": ("median_and_mad", "cusum_change_point"),
    "find_dominant_tides": (
        "ordinary_least_squares",
        "group_by_aggregate",
        "top_k_selection",
    ),
    "estimate_sea_level_trend": ("group_by_aggregate", "residual_block_bootstrap"),
    "find_scenes_over_site": ("pruned_scan", "r_tree_search", "sort_by_key"),
}
PROMOTED = (
    "running_statistics",
    "cusum_change_point",
    "linear_interpolation",
    "periodogram",
    "group_by_aggregate",
    "ordinary_least_squares",
    "index_range_scan",
    "r_tree_search",
    "range_pruning",
)


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _problems(knowledge_base, change) -> list[str]:
    changed = copy.deepcopy(knowledge_base)
    change(changed)
    return validate.validate(changed)


@pytest.mark.parametrize("name", sorted(PLANS))
def test_the_parse_passes_and_one_plan_is_feasible(knowledge_base, name):
    sentence = knowledge_base[name]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert [plan.strategies for plan in plans if plan.feasible] == [PLANS[name]]


@pytest.mark.parametrize("name", PROMOTED)
def test_a_bound_seed_is_a_strategy_that_keeps_its_courses(knowledge_base, name):
    strategy = knowledge_base[name]
    assert "status" not in strategy
    assert strategy["courses"]
    assert name in validate.bound_strategies(knowledge_base)


def test_marking_a_bound_method_as_a_seed_again_is_reported(knowledge_base):
    def mark(changed):
        changed["periodogram"]["status"] = entries.SEED

    problems = _problems(knowledge_base, mark)
    assert "periodogram: a clause uses it, so it is no longer a seed" in problems


def test_a_seed_is_no_rival_until_a_clause_binds_it(knowledge_base):
    # The cubic spline was a seed with the contract of the straight line; the Argo
    # profile bound it, so it is judged here now. Every seed is bound now, so a
    # filtering method made a seed again shows that a seed is not judged.
    sentence = knowledge_base["find_dominant_tides"]
    clause = knowledge_base["fill_gauge_gaps"]
    verdicts = selection.select_clause(knowledge_base, sentence, clause)
    judged = {verdict.strategy for verdict in verdicts}
    assert "linear_interpolation" in judged
    assert "cubic_spline_interpolation" in judged
    changed = copy.deepcopy(knowledge_base)
    changed["exact_membership"]["status"] = "seed"
    sentence = changed["find_new_offered_scenes"]
    clause = changed["check_offers_against_archive"]
    verdicts = selection.select_clause(changed, sentence, clause)
    judged = {verdict.strategy for verdict in verdicts}
    assert "bloom_filter_membership" in judged
    assert "exact_membership" not in judged


def test_the_variance_of_a_rate_is_the_square_of_the_whole_unit(knowledge_base):
    # (kg h-1)2, where filling the symbol in place would read kg h-12.
    units = entries.noun_attribute(knowledge_base, "baseline_flux.variance", "units")
    assert units == "(kg h-1)2"

    def unparenthesise(changed):
        changed["baseline_flux_variance"]["declares"]["units"] = "kg h-12"

    problems = _problems(knowledge_base, unparenthesise)
    assert any("variance units differ from baseline_flux" in p for p in problems)


def test_the_change_is_judged_against_the_reference_year(knowledge_base):
    # The mean and the variance the detector reads are the ones the first clause wrote.
    first = knowledge_base["estimate_baseline_flux"]["bindings"]["running_statistics"]
    second = knowledge_base["detect_flux_change"]["bindings"]["cusum_change_point"]
    assert first["outputs"]["mean"] == second["inputs"]["mean"]
    assert first["outputs"]["variance"] == second["inputs"]["variance"]

    def drop_reference(changed):
        del changed["detect_flux_change"]["bindings"]["cusum_change_point"]["inputs"][
            "variance"
        ]

    problems = _problems(knowledge_base, drop_reference)
    assert any("inputs do not match the contract" in p for p in problems)


def test_a_gauge_reading_and_an_hour_are_different_dims(knowledge_base):
    def same_dim(changed):
        binding = changed["fill_gauge_gaps"]["bindings"]["linear_interpolation"]
        binding["dims"] = {"element": ["time"], "query": ["time"]}

    problems = _problems(knowledge_base, same_dim)
    assert any("positions dims differ from gauge_record.times" in p for p in problems)


def test_the_spectrum_is_in_squared_metres_and_ranked_by_it(knowledge_base):
    spectrum = knowledge_base["estimate_sea_level_spectrum"]["bindings"]["periodogram"]
    ranking = knowledge_base["rank_tide_frequencies"]["bindings"]["top_k_selection"]
    assert spectrum["outputs"]["power"] == ranking["inputs"]["keys"]
    assert ranking["units"]["value"] == "m2"
    # 30-day segments: longer than the 14.8 days two semidiurnal tides take to beat.
    assert spectrum["settings"]["segment_length"] > 14.8 * 24


def _tide_plans(knowledge_base, well_sampled):
    changed = copy.deepcopy(knowledge_base)
    sentence = changed["find_dominant_tides"]
    sentence["declares"]["well_sampled"] = well_sampled
    return selection.select_sentence(changed, sentence)


def _filling(verdicts):
    judged = verdicts["fill_then_spectrum_then_rank"]["fill_gauge_gaps"]
    return next(v for v in judged if v.strategy == "linear_interpolation")


def test_the_gaps_decide_between_the_two_readings(knowledge_base):
    # Gaps of days: a straight line across one holds no tide, so only the fit is left.
    verdicts, plans = _tide_plans(knowledge_base, False)
    filling = _filling(verdicts)
    assert filling.verdict == "wrong_answer"
    assert filling.reason == "needs well_sampled = True; declared False"
    assert {plan.parse for plan in plans} == {"fit_listed_tides_then_rank"}


def test_with_short_gaps_both_readings_are_feasible_and_the_spectrum_is_faster(
    knowledge_base,
):
    _, plans = _tide_plans(knowledge_base, True)
    assert [plan.feasible for plan in plans] == [True, True]
    assert [plan.parse for plan in plans] == [
        "fill_then_spectrum_then_rank",
        "fit_listed_tides_then_rank",
    ]
    # Neither error is declared, so time alone orders them.
    assert [plan.accuracy for plan in plans] == [None, None]


def test_gaps_of_unknown_length_leave_the_filling_undetermined(knowledge_base):
    verdicts, plans = _tide_plans(knowledge_base, "unknown")
    assert _filling(verdicts).verdict == "undetermined"
    assert {plan.parse for plan in plans} == {"fit_listed_tides_then_rank"}


def test_one_grouping_serves_a_mean_per_month_and_an_amplitude_per_tide(
    knowledge_base,
):
    monthly = knowledge_base["average_sea_level_by_month"]["bindings"]
    pairs = knowledge_base["combine_harmonic_pairs"]["bindings"]
    assert monthly["group_by_aggregate"]["settings"] == {"reduction": "mean"}
    assert pairs["group_by_aggregate"]["settings"] == {"reduction": "root_sum_square"}
    # Two columns of the basis for each tide.
    sizes = pairs["group_by_aggregate"]["sizes"]
    assert sizes["n"] == 2 * sizes["G"]


def test_the_fit_reads_the_readings_as_they_are(knowledge_base):
    binding = knowledge_base["fit_tidal_harmonics"]["bindings"]
    assert binding["ordinary_least_squares"]["dims"] == {"sample": ["reading"]}
    assert "hourly_times" not in knowledge_base["fit_tidal_harmonics"]["given"]


def _trend_plans(knowledge_base, independent_errors):
    changed = copy.deepcopy(knowledge_base)
    sentence = changed["estimate_sea_level_trend"]
    sentence["declares"]["independent_errors"] = independent_errors
    return selection.select_sentence(changed, sentence)


def test_misfits_that_are_alike_rule_out_the_textbook_error(knowledge_base):
    verdicts, plans = _trend_plans(knowledge_base, False)
    judged = verdicts["monthly_means_then_fit"]["fit_sea_level_trend"]
    found = {verdict.strategy: verdict.verdict for verdict in judged}
    assert found == {
        "residual_block_bootstrap": "admitted",
        "ordinary_least_squares": "wrong_answer",
        # the detection curves of the methane sentences: a probability, not a trend
        "logistic_regression": "wrong_answer",
        "binned_detection_fraction": "wrong_answer",
        # the methane background's minibatches: a misfit, without an interval
        "stochastic_gradient_descent": "wrong_answer",
    }
    assert [plan.strategies[-1] for plan in plans] == ["residual_block_bootstrap"]


def test_with_independent_misfits_the_plain_fit_is_enough_and_faster(knowledge_base):
    verdicts, plans = _trend_plans(knowledge_base, True)
    assert [plan.feasible for plan in plans] == [True, True]
    assert [plan.strategies[-1] for plan in plans] == [
        "ordinary_least_squares",
        "residual_block_bootstrap",
    ]
    judged = verdicts["monthly_means_then_fit"]["fit_sea_level_trend"]
    seconds = {verdict.strategy: verdict.time_seconds for verdict in judged}
    # time = B · 2 n p² against 2 n p²: the loop costs B = 1,000 fits.
    loop, fit = seconds["residual_block_bootstrap"], seconds["ordinary_least_squares"]
    assert loop == pytest.approx(1000 * fit)


def test_the_block_bootstrap_is_a_loop_around_the_plain_fit(knowledge_base):
    loop = knowledge_base["residual_block_bootstrap"]
    assert loop["steps"] == ["ordinary_least_squares", "resample_with_replacement"]
    binding = knowledge_base["fit_sea_level_trend"]["bindings"][loop["id"]]
    # A run has to be much shorter than the record for there to be runs to draw.
    assert binding["sizes"]["n"] >= 10 * binding["settings"]["block_length"]


def test_a_fit_is_judged_only_where_a_fit_is_asked_for(knowledge_base):
    # Its verb is `regress`, so it is no rival for a map or for a spectrum.
    sentence = knowledge_base["map_sea_surface_height"]
    verdicts, _ = selection.select_sentence(knowledge_base, sentence)
    mapped = {verdict.strategy for verdict in verdicts["interpolate"]["map_sla"]}
    assert "ordinary_least_squares" not in mapped
    assert "linear_interpolation" in mapped


def test_the_fit_reads_one_row_of_the_basis_per_month(knowledge_base):
    def by_hour(changed):
        changed["trend_basis"]["dims"] = ["time", "feature"]

    problems = _problems(knowledge_base, by_hour)
    assert any("features dims differ from trend_basis" in p for p in problems)


def test_keeping_rows_gives_the_catalogue_back(knowledge_base):
    # As the selection of altimeter tracks does: the dim keeps its name.
    for name in ("keep_scenes_in_month", "keep_scenes_over_site"):
        clause = knowledge_base[name]
        assert clause["input"] == clause["output"] == "scene_catalogue"


def test_the_box_search_needs_the_box_it_is_asked_about(knowledge_base):
    def forget_site(changed):
        changed["find_scenes_over_site"]["given"].pop("site_box")

    problems = _problems(knowledge_base, forget_site)
    assert any("is given site_box, not supplied" in p for p in problems)


def test_a_scan_of_the_index_costs_what_it_returns(knowledge_base):
    seconds = _month_seconds(knowledge_base, True)
    # seconds = (20 + 2 H) / (flops per second): the two million rows do not enter
    assert seconds["index_range_scan"] == pytest.approx((20 + 2 * 28000) / 1.0e9)
    # With no index, the bounds of 200 pieces and the rows of three are read.
    assert seconds["pruned_scan"] == pytest.approx((2 * 200 + 2 * 30000) / 1.0e9)


def _month_seconds(knowledge_base, indexed):
    changed = copy.deepcopy(knowledge_base)
    sentence = changed["find_scenes_over_site"]
    sentence["declares"]["indexed_on_key"] = indexed
    judged = selection.select_clause(changed, sentence, changed["keep_scenes_in_month"])
    return {v.strategy: v.time_seconds for v in judged if v.verdict == "admitted"}


def test_files_with_no_index_are_read_by_the_bounds_of_their_pieces(knowledge_base):
    assert set(_month_seconds(knowledge_base, False)) == {"pruned_scan"}
    assert set(_month_seconds(knowledge_base, True)) == {
        "index_range_scan",
        "pruned_scan",
    }
    # The pruning is a step of the scan, so it is used and no longer a seed.
    assert knowledge_base["pruned_scan"]["steps"] == ["range_pruning"]


def _baseline_methods(knowledge_base, free_of_outliers):
    changed = copy.deepcopy(knowledge_base)
    sentence = changed["find_emission_change"]
    sentence["declares"]["free_of_outliers"] = free_of_outliers
    _, plans = selection.select_sentence(changed, sentence)
    return [plan.strategies[0] for plan in plans if plan.feasible]


def test_rare_large_releases_rule_out_the_mean_as_the_usual_rate(knowledge_base):
    assert _baseline_methods(knowledge_base, False) == ["median_and_mad"]
    # With none, both will do, and the mean is cheaper: 3 n against 40 n operations.
    assert _baseline_methods(knowledge_base, True) == [
        "running_statistics",
        "median_and_mad",
    ]


def test_either_baseline_writes_what_the_detector_reads(knowledge_base):
    bindings = knowledge_base["estimate_baseline_flux"]["bindings"]
    assert bindings["median_and_mad"]["outputs"] == {
        "centre": "baseline_flux.mean",
        "variance": "baseline_flux.variance",
    }
    assert (
        bindings["running_statistics"]["outputs"]["variance"]
        == (bindings["median_and_mad"]["outputs"]["variance"])
    )


def test_the_catalogue_is_an_application_of_its_own(knowledge_base):
    assert entries.application(knowledge_base["find_scenes_over_site"]) == "catalogue"
    assert entries.application(knowledge_base["scene_catalogue"]) == "catalogue"

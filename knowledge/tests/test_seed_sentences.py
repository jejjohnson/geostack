"""The four sentences that use methods seeded from the courses."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
# Each sentence with the one chain it selects.
PLANS = {
    "find_emission_change": ("running_statistics", "cusum_change_point"),
    "find_dominant_tides": ("linear_interpolation", "periodogram", "top_k_selection"),
    "estimate_sea_level_trend": ("group_by_aggregate", "ordinary_least_squares"),
    "find_scenes_over_site": ("index_range_scan", "r_tree_search", "sort_by_key"),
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
    assert validate.check_parse(knowledge_base, sentence, sentence["parses"][0]) == []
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
    # The cubic spline has the contract of the straight line, and is still a seed.
    sentence = knowledge_base["find_dominant_tides"]
    clause = knowledge_base["fill_gauge_gaps"]
    verdicts = selection.select_clause(knowledge_base, sentence, clause)
    judged = {verdict.strategy for verdict in verdicts}
    assert "linear_interpolation" in judged
    assert "cubic_spline_interpolation" not in judged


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
    sentence = knowledge_base["find_scenes_over_site"]
    clause = knowledge_base["keep_scenes_in_month"]
    verdict = selection.select_clause(knowledge_base, sentence, clause)[0]
    # seconds = (20 + 2 H) / (flops per second): the two million rows do not enter
    assert verdict.time_seconds == pytest.approx((20 + 2 * 28000) / 1.0e9)


def test_the_catalogue_is_an_application_of_its_own(knowledge_base):
    assert entries.application(knowledge_base["find_scenes_over_site"]) == "catalogue"
    assert entries.application(knowledge_base["scene_catalogue"]) == "catalogue"

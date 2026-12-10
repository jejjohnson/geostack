"""The heatwave sentence: time in the nouns, groups the data defines, a table."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, reuse, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
SENTENCE = "find_heatwave_events"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _problems(knowledge_base, change) -> list[str]:
    changed = copy.deepcopy(knowledge_base)
    change(changed)
    return validate.validate(changed)


def test_the_parse_passes_and_one_plan_is_feasible(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    assert validate.check_parse(knowledge_base, sentence, sentence["parses"][0]) == []
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert [plan.strategies for plan in plans if plan.feasible] == [
        (
            "empirical_quantile",
            "exceeds_reference",
            "minimum_run_length",
            "connected_components",
            "region_summary",
        )
    ]


def test_a_group_repeats_its_clauses_once_per_group(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    repeats = dict(entries.flatten(sentence["parses"][0]))
    assert repeats["estimate_heat_threshold"] == repeats["mark_hot_days"] == "G"
    assert repeats["summarise_heatwave"] == "E"
    assert repeats["join_into_heatwaves"] is None
    clause = knowledge_base["estimate_heat_threshold"]
    once = selection.select_clause(knowledge_base, sentence, clause)[0]
    grouped = selection.select_clause(knowledge_base, sentence, clause, "G")[0]
    # time = G · 20 n / (flops per second)
    assert grouped.time_seconds == pytest.approx(
        sentence["sizes"]["G"] * once.time_seconds
    )


def test_a_dim_symbol_must_be_bound(knowledge_base):
    def unbind(changed):
        del changed["join_into_heatwaves"]["bindings"]["connected_components"]["dims"]

    problems = _problems(knowledge_base, unbind)
    assert any("above has a dim left unbound" in problem for problem in problems)


def test_an_element_that_is_a_cell_alone_does_not_fit_a_field_over_time(knowledge_base):
    def flatten_time(changed):
        binding = changed["join_into_heatwaves"]["bindings"]["connected_components"]
        binding["dims"] = {"element": ["cell"]}

    problems = _problems(knowledge_base, flatten_time)
    assert any("above dims differ from heat_spell_mask" in p for p in problems)


def test_a_grouped_binding_needs_its_group_in_the_parse(knowledge_base):
    def ungroup(changed):
        parse = changed[SENTENCE]["parses"][0]
        parse["clauses"][3] = "summarise_heatwave"

    problems = _problems(knowledge_base, ungroup)
    assert any("groups by event, and the parse by None" in p for p in problems)


def test_a_group_key_must_be_a_noun_the_clause_reads(knowledge_base):
    def drop_calendar(changed):
        changed["estimate_heat_threshold"]["given"] = []

    problems = _problems(knowledge_base, drop_calendar)
    assert any(
        "groups by calendar_day, which the clause does not read" in p for p in problems
    )


def test_one_value_per_group_gains_the_group_dim(knowledge_base):
    clause = knowledge_base["estimate_heat_threshold"]
    binding = clause["bindings"]["empirical_quantile"]
    contract = knowledge_base["empirical_quantile"]["contract"]
    values = validate.bound_dims(contract["inputs"]["values"]["dims"], binding)
    quantile = validate.bound_dims(contract["outputs"]["quantile"]["dims"], binding)
    assert values == ["time", "cell"]
    assert quantile == ["calendar_day", "cell"]


def test_the_join_is_the_step_plume_detection_already_used(knowledge_base):
    rows = {row.sentence: row for row in reuse.reuse(knowledge_base)}
    # The join, and since the eddy sentence the mark and the summary as well: the
    # ocean tracks eddies with the heatwave's three general steps.
    assert rows[SENTENCE].shared_strategies == 3
    eddies = reuse.reached(knowledge_base, knowledge_base["track_ocean_eddies"])
    assert {"connected_components", "exceeds_reference", "region_summary"} <= eddies
    assert "connected_components" in knowledge_base["connected_excess_test"]["steps"]
    assert "connected_components" in knowledge_base["threshold_mask"]["steps"]


def test_the_earlier_sentences_select_as_before(knowledge_base):
    # The methane flux has chosen the cross-section since selection stopped
    # letting the bench's numbers overrule the declared ones (decision 2).
    best = {}
    for name in ("estimate_methane_flux", "map_sea_surface_height"):
        _, plans = selection.select_sentence(knowledge_base, knowledge_base[name])
        best[name] = plans[0].strategies
    assert best["estimate_methane_flux"][-1] == "cross_sectional_flux"
    assert best["map_sea_surface_height"] == (
        "flag_predicate",
        "local_optimal_interpolation",
    )


def test_lifting_over_cells_multiplies_the_cost(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    clause = knowledge_base["keep_persistent_heat"]
    verdict = selection.select_clause(knowledge_base, sentence, clause)[0]
    # seconds = cells · 3 n / (flops per second),  n = the days of the record
    assert verdict.time_seconds == pytest.approx(10000 * 3 * 14610 / 1.0e9)


def test_a_lifted_dim_needs_a_size(knowledge_base):
    def forget(changed):
        del changed[SENTENCE]["sizes"]["cell"]

    problems = _problems(knowledge_base, forget)
    assert any("lifts over cell, which has no size" in p for p in problems)


def test_the_table_of_heatwaves_is_four_columns_with_their_own_units(knowledge_base):
    table = knowledge_base["heatwave_events"]
    units = {
        part: entries.noun_attribute(knowledge_base, noun, "units")
        for part, noun in table["parts"].items()
    }
    assert units == {"start": "1", "duration": "1", "extent": "1", "peak": "K"}
    assert "record_table" not in knowledge_base

"""The facility ranking sentence: records in place of fields, matching and ordering."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, reuse, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
SENTENCE = "rank_facilities_by_unreported_methane"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _feasible(knowledge_base, sentence) -> list[tuple[str, ...]]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return [plan.strategies for plan in plans if plan.feasible]


def test_the_parse_passes_and_one_plan_is_feasible(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    assert validate.check_parse(knowledge_base, sentence, sentence["parses"][0]) == []
    assert _feasible(knowledge_base, sentence) == [
        (
            "upwind_weighted_match",
            "sample_mean",
            "scale_by_constant",
            "elementwise_difference",
            "sort_by_key",
        )
    ]


def test_a_dense_basin_rules_out_the_closest_facility(knowledge_base):
    sentence = knowledge_base[SENTENCE]
    clause = knowledge_base["attribute_plumes"]
    verdicts = selection.select_clause(knowledge_base, sentence, clause)
    found = {
        verdict.strategy: (verdict.verdict, verdict.reason) for verdict in verdicts
    }
    assert found["upwind_weighted_match"][0] == "admitted"
    assert found["nearest_neighbour_match"][0] == "wrong_answer"
    assert "sources_well_separated" in found["nearest_neighbour_match"][1]
    assert found["containment_join"][0] == "wrong_answer"
    assert "footprints_available" in found["containment_join"][1]


def test_well_separated_facilities_admit_the_closest_and_it_is_faster(knowledge_base):
    sentence = copy.deepcopy(knowledge_base[SENTENCE])
    sentence["declares"]["sources_well_separated"] = True
    assert _feasible(knowledge_base, sentence)[0][0] == "nearest_neighbour_match"


def test_without_a_wind_direction_nothing_can_attribute(knowledge_base):
    sentence = copy.deepcopy(knowledge_base[SENTENCE])
    sentence["declares"]["wind_direction_known"] = False
    assert _feasible(knowledge_base, sentence) == []


def test_the_group_key_is_a_column_of_the_table(knowledge_base):
    binding = knowledge_base["average_detected_rate"]["bindings"]["sample_mean"]
    assert binding["grouped"]["by"] == "attributed_plumes.facility"
    contract = knowledge_base["sample_mean"]["contract"]
    mean = validate.bound_dims(contract["outputs"]["mean"]["dims"], binding)
    assert mean == ["facility"]

    def wrong_key(changed):
        grouped = changed["average_detected_rate"]["bindings"]["sample_mean"]["grouped"]
        grouped["by"] = "facility_register.reported"

    changed = copy.deepcopy(knowledge_base)
    wrong_key(changed)
    problems = validate.validate(changed)
    assert any("which the clause does not read" in problem for problem in problems)


def test_a_column_keeps_its_own_units(knowledge_base):
    register = knowledge_base["facility_register"]
    units = {
        part: entries.noun_attribute(knowledge_base, noun, "units")
        for part, noun in register["parts"].items()
    }
    assert units == {"locations": "m", "reported": "t yr-1"}


def test_the_unit_conversion_is_the_one_the_flux_sentence_uses(knowledge_base):
    flux = reuse.reached(knowledge_base, knowledge_base["estimate_methane_flux"])
    ranking = reuse.reached(knowledge_base, knowledge_base[SENTENCE])
    assert "scale_by_constant" in flux & ranking
    # its dims are a symbol now, and each clause says what an element is
    bindings = {
        clause: knowledge_base[clause]["bindings"]["scale_by_constant"]["dims"]
        for clause in ("convert_column_units", "convert_rate_to_annual")
    }
    assert bindings == {
        "convert_column_units": {"element": ["cell"]},
        "convert_rate_to_annual": {"element": ["facility"]},
    }


def test_matching_and_ordering_are_used_by_a_clause_at_last(knowledge_base):
    used = {
        entries.core_verb(knowledge_base, clause["verb"])
        for clause in entries.by_part(knowledge_base, "clause")
    }
    assert {"matching", "ordering"} <= used

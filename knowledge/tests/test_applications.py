"""Applications share words through the general layer, and reuse can be counted."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, reuse, selection, validate
from geokb._src.bench import mapping


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_every_domain_entry_is_filed_under_an_application_or_shared(knowledge_base):
    filed = {
        entries.application(entry)
        for entry in knowledge_base.values()
        if entry["layer"] == "domain"
    }
    assert filed == {"methane", "ocean", None}


def test_one_application_may_not_build_on_another(knowledge_base):
    # A methane clause that takes the ocean's noun as its input.
    changed = copy.deepcopy(knowledge_base)
    changed["map_xch4"]["given"] = ["sla_field"]
    problems = validate.validate(changed)
    assert any("map_xch4 (methane) builds on sla_field" in p for p in problems)


def test_the_column_map_selects_what_the_sea_level_map_selects(knowledge_base):
    # Same question of another field: the same general method is the one feasible plan.
    plans = {}
    for name in ("map_methane_column", "map_sea_surface_height"):
        _, found = selection.select_sentence(knowledge_base, knowledge_base[name])
        feasible = [plan for plan in found if plan.feasible]
        plans[name] = feasible[0].strategies
    assert plans["map_methane_column"] == plans["map_sea_surface_height"]
    assert plans["map_methane_column"][-1] == "local_optimal_interpolation"


def test_the_column_map_added_no_strategy(knowledge_base):
    # Every general strategy it reaches was already reached by the ocean sentence.
    rows = {row.sentence: row for row in reuse.reuse(knowledge_base)}
    row = rows["map_methane_column"]
    assert row.general_strategies > 0
    assert row.shared_strategies == row.general_strategies
    # What it brought is its own nouns and clauses, all filed under methane.
    assert row.only_here == row.own


def test_the_earlier_methane_sentences_share_almost_nothing_with_the_ocean(
    knowledge_base,
):
    # The one shared step is the observation operator, inside the iterative retrieval.
    rows = {row.sentence: row for row in reuse.reuse(knowledge_base)}
    assert rows["estimate_methane_flux"].shared_strategies == 1
    assert rows["detect_methane_plume"].shared_strategies == 1


def test_every_variant_of_the_column_map_behaves_as_expected(knowledge_base):
    scenario = knowledge_base["basin_xch4_field_v1"]
    for outcome in mapping.run_scenario(knowledge_base, scenario):
        assert outcome.as_expected, outcome.variant

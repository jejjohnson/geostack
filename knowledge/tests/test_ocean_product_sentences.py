"""The ocean sentences that start from a map: currents, eddies, gap filling and a
forecast."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"
SENTENCES = (
    "derive_geostrophic_currents",
    "track_ocean_eddies",
    "fill_cloud_gaps_sst",
    "forecast_sea_level_anomaly",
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


def test_the_currents_start_from_the_sea_level_map(knowledge_base):
    clause = knowledge_base["derive_currents_from_sla"]
    assert clause["input"] == knowledge_base["map_sla"]["output"]


def test_f_plane_geostrophy_needs_to_be_away_from_the_equator(knowledge_base):
    sentence = knowledge_base["derive_geostrophic_currents"]
    assert _best(knowledge_base, sentence) == ("f_plane_geostrophy",)
    changed = copy.deepcopy(sentence)
    changed["declares"]["away_from_equator"] = False
    found = _verdicts(knowledge_base, changed, "derive_currents_from_sla")
    assert found["f_plane_geostrophy"] == "wrong_answer"
    assert found["blended_beta_plane_geostrophy"] == "admitted"


def test_geostrophy_is_a_difference_scaled_by_a_balance(knowledge_base):
    for name in ("f_plane_geostrophy", "blended_beta_plane_geostrophy"):
        strategy = knowledge_base[name]
        assert strategy["verb"] == "differentiate"
        assert strategy["steps"] == ["finite_difference_derivative"]
    assert knowledge_base["finite_difference_derivative"].get("status") is None


def test_eddies_are_tracked_by_overlap_when_daily_maps_see_them_overlap(knowledge_base):
    sentence = knowledge_base["track_ocean_eddies"]
    assert _best(knowledge_base, sentence) == (
        "exceeds_reference",
        "connected_components",
        "overlap_tracking",
        "region_summary",
    )
    changed = copy.deepcopy(sentence)
    changed["declares"]["well_sampled"] = False
    found = _verdicts(knowledge_base, changed, "link_eddies_in_time")
    assert found["nearest_centroid_tracking"] == "admitted"
    assert found["overlap_tracking"] == "wrong_answer"


def test_cloud_gaps_are_scored_on_cloud_shapes(knowledge_base):
    sentence = knowledge_base["fill_cloud_gaps_sst"]
    assert _best(knowledge_base, sentence) == (
        "eof_reconstruction",
        "cloud_shaped_holdout",
    )
    found = _verdicts(knowledge_base, sentence, "estimate_gap_error")
    assert found["random_holdout"] == "wrong_answer"
    changed = copy.deepcopy(sentence)
    changed["declares"]["missing_at_random"] = True
    found = _verdicts(knowledge_base, changed, "estimate_gap_error")
    assert found["random_holdout"] == "admitted"


def test_the_forecast_is_judged_against_persistence(knowledge_base):
    sentence = knowledge_base["forecast_sea_level_anomaly"]
    assert _best(knowledge_base, sentence) == (
        "linear_inverse_model",
        "mse_skill_score",
    )
    skill = knowledge_base["mse_skill_score"]
    assert "persistence_forecast" in skill["steps"]
    # persistence is a reference, not an answer: it offers no mood of its own
    assert not knowledge_base["persistence_forecast"].get("satisfies")


def test_the_forecast_is_the_first_sentence_to_use_the_verb(knowledge_base):
    using = [
        clause["id"]
        for clause in entries.by_part(knowledge_base, "clause")
        if clause["verb"] == "forecast"
    ]
    # the operators course's splitting step came later, for a plume an hour on, and
    # the numerical methods course's steppers and drifters after it
    assert sorted(using) == [
        "advance_plume_an_hour",
        "advect_sst_ten_days",
        "forecast_sla_ten_days",
        "mix_column_a_month",
        "step_qg_ten_days",
        "track_virtual_drifters",
    ]

"""The sea level mapping sentence: two readings, a "for each", and calibrated errors."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_both_parses_pass_the_join_check(knowledge_base):
    sentence = knowledge_base["map_sea_surface_height"]
    for parse in sentence["parses"]:
        assert validate.check_parse(knowledge_base, sentence, parse) == []


def test_interpolate_parse_gets_the_expected_verdicts(knowledge_base):
    sentence = knowledge_base["map_sea_surface_height"]
    verdicts, _ = selection.select_sentence(knowledge_base, sentence)
    found = {v.strategy: v.verdict for v in verdicts["interpolate"]["map_sla"]}
    assert found == {
        "local_optimal_interpolation": "admitted",
        "optimal_interpolation": "infeasible",
        "inverse_distance_weighting": "wrong_answer",
        "learned_interpolator": "undetermined",
        # The straight line of the tides sentence maps too, and gives no error.
        "linear_interpolation": "wrong_answer",
        # The gap filling of the sea surface temperature sentence fills a stack of
        # images, and gives no error either.
        "eof_reconstruction": "wrong_answer",
        # The Argo profile's spline, smooth through every value, gives no error.
        "cubic_spline_interpolation": "wrong_answer",
    }


def test_for_each_multiplies_time_by_the_count(knowledge_base):
    # time = S · M_satellite / (flops per second) = 4 · 5000 / 10⁹
    sentence = knowledge_base["map_sea_surface_height"]
    verdicts, _ = selection.select_sentence(knowledge_base, sentence)
    filtering = verdicts["interpolate"]["select_valid_tracks"][0]
    assert filtering.time_seconds == pytest.approx(2.0e-5, rel=1e-12)


def test_asking_for_errors_rules_out_plain_assimilation(knowledge_base):
    sentence = knowledge_base["map_sea_surface_height"]
    verdicts, plans = selection.select_sentence(knowledge_base, sentence)
    found = {v.strategy: v.verdict for v in verdicts["assimilate"]["assimilate_sla"]}
    assert found["variational_assimilation"] == "wrong_answer"
    assert {plan.parse for plan in plans} == {"interpolate"}
    assert plans[0].accuracy is None


def test_asking_for_a_best_estimate_admits_assimilation(knowledge_base):
    # The same reading, asked a different question: no error bars.
    changed = copy.deepcopy(knowledge_base)
    asked = {"kind": "point_value", "requirement": "best_estimate_per_cell"}
    changed["assimilate_sla"]["question"] = asked
    changed["map_sea_surface_height"]["question"].update(asked)
    sentence = changed["map_sea_surface_height"]
    parse = next(p for p in sentence["parses"] if p["id"] == "assimilate")
    verdicts, plans = selection.select_parse(changed, sentence, parse)
    found = {v.strategy: v.verdict for v in verdicts["assimilate_sla"]}
    assert found["variational_assimilation"] == "admitted"
    # time = 2 K T F N / 10⁹ = 2 · 50 · 240 · 1000 · 40000 / 10⁹ = 960 s
    assert plans[0].time_seconds == pytest.approx(960.0, rel=1e-6)
    assert plans[0].feasible


def test_narrower_verbs_keep_candidates_apart(knowledge_base):
    # retrieve and assimilate are both Inversion, and are not offered for each other.
    assert not entries.verb_matches(knowledge_base, "assimilate", "retrieve")
    assert entries.verb_matches(knowledge_base, "assimilate", "assimilate")
    # A verb stated at the core level covers every verb that narrows it.
    assert entries.verb_matches(knowledge_base, "assimilate", "inversion")
    assert not entries.verb_matches(knowledge_base, "assimilate", "estimation")


def test_matched_filter_is_translated_into_two_steps(knowledge_base):
    matched_filter = knowledge_base["matched_filter"]
    steps = [knowledge_base[step] for step in matched_filter["steps"]]
    assert [step["verb"] for step in steps] == ["estimate_statistics", "retrieve"]
    assert all(step["rung"] == "primitive" for step in steps)


def test_named_methods_point_at_their_steps(knowledge_base):
    # Every step of a translated method is an entry of its own.
    for name in ("matched_filter", "ime_flux", "variational_assimilation"):
        method = knowledge_base[name]
        assert method["hides"]
        for step in method["steps"]:
            assert knowledge_base[step]["part"] == "strategy", (name, step)


def test_both_flux_methods_share_their_last_step(knowledge_base):
    last_steps = {
        knowledge_base[name]["steps"][-1]
        for name in ("ime_flux", "cross_sectional_flux")
    }
    assert last_steps == {"steady_mass_balance"}


def test_every_strategy_has_a_link_or_a_recorded_search(knowledge_base):
    links = entries.by_part(knowledge_base, "implementation")
    covered = {link["strategy"] for link in links}
    strategies = {entry["id"] for entry in entries.by_part(knowledge_base, "strategy")}
    assert strategies - covered == set()


def test_assimilation_with_errors_exists_and_is_too_costly_here(knowledge_base):
    # Not a gap in the library: the method is there, and over this budget.
    sentence = knowledge_base["map_sea_surface_height"]
    verdicts, _ = selection.select_sentence(knowledge_base, sentence)
    found = {v.strategy: v.verdict for v in verdicts["assimilate"]["assimilate_sla"]}
    assert found["variational_assimilation_laplace"] == "infeasible"

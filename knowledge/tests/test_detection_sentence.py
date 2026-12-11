"""The detection sentence end to end: a yes-or-no answer, scored as a rate."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _parse(sentence: entries.Entry, name: str) -> entries.Entry:
    return next(parse for parse in sentence["parses"] if parse["id"] == name)


def test_flux_reading_is_rejected_twice_over(knowledge_base):
    sentence = knowledge_base["detect_methane_plume"]
    parse = _parse(sentence, "quantify_then_report")
    problems = validate.check_parse(knowledge_base, sentence, parse)
    assert len(problems) == 2
    assert any("wind_estimate, not supplied" in problem for problem in problems)
    assert any("does not answer the sentence" in problem for problem in problems)


def test_every_strategy_gets_the_expected_verdict(knowledge_base):
    sentence = knowledge_base["detect_methane_plume"]
    parse = _parse(sentence, "retrieve_detect")
    verdicts, _ = selection.select_parse(knowledge_base, sentence, parse)
    found = {v.strategy: v.verdict for v in verdicts["detect_plume"]}
    assert found == {
        "peak_exceedance_test": "admitted",
        "connected_excess_test": "admitted",
        "learned_scene_classifier": "undetermined",
        # A change in a series over time, not a signal in one scene.
        "cusum_change_point": "wrong_answer",
        # Tests of a difference between two detectors, not of a signal in a scene.
        "mcnemar_test": "wrong_answer",
        "two_proportion_z_test": "wrong_answer",
        # the modelling course's test that a residual is not noise, and the
        # engineering course's test of random code: each a yes or no
        "residual_structure_test": "wrong_answer",
        "standard_error_bound_test": "wrong_answer",
    }


def test_selection_cannot_rank_the_tests_by_accuracy(knowledge_base):
    # Both plans are feasible with an error "to be measured"; only time orders them.
    sentence = knowledge_base["detect_methane_plume"]
    _, plans = selection.select_sentence(knowledge_base, sentence)
    assert [plan.feasible for plan in plans] == [True, True]
    assert [plan.accuracy for plan in plans] == [None, None]
    assert plans[0].strategies[-1] == "peak_exceedance_test"

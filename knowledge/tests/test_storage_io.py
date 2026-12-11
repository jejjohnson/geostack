"""Storage, requests, latency and human effort: the resources selection now budgets
besides time, memory and accuracy, and the sentences whose choice turns on them."""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from geokb._src import entries, selection, validate


ROOT = Path(__file__).resolve().parent.parent / "kb"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def _plans(knowledge_base, sentence) -> list[selection.Plan]:
    _, plans = selection.select_sentence(knowledge_base, sentence)
    return plans


def _verdicts(knowledge_base, sentence) -> dict[str, selection.Verdict]:
    verdicts, _ = selection.select_sentence(knowledge_base, sentence)
    return {
        verdict.strategy: verdict
        for clauses in verdicts.values()
        for found in clauses.values()
        for verdict in found
    }


def test_the_four_criteria_are_budgeted(knowledge_base):
    names = [criterion["id"] for criterion in selection.budgeted(knowledge_base)]
    assert names == ["human_effort", "io", "latency", "storage"]


def test_a_small_mask_is_kept_as_runs(knowledge_base):
    sentence = knowledge_base["store_a_label_mask_as_runs"]
    best = _plans(knowledge_base, sentence)[0]
    # r = 1000 runs of 16 bytes against n/8 = 125 000 bytes of bits
    assert best.strategies == ("run_length_encoding",)
    assert best.resources["storage"] == pytest.approx(1.6e4)
    found = _verdicts(knowledge_base, sentence)
    assert found["bit_packed_mask"].verdict == "infeasible"
    assert "storage" in found["bit_packed_mask"].reason


def test_without_a_storage_budget_the_faster_bits_win(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["store_a_label_mask_as_runs"])
    del sentence["budgets"]["storage_bytes"]
    # n against 3 n
    assert _plans(knowledge_base, sentence)[0].strategies == ("bit_packed_mask",)


def test_speckle_rules_the_runs_out(knowledge_base):
    sentence = knowledge_base["keep_a_speckled_flood_mask"]
    assert _plans(knowledge_base, sentence)[0].strategies == ("bit_packed_mask",)
    found = _verdicts(knowledge_base, sentence)
    # 5·10⁶ runs of 16 bytes: 80 MB against 20 MB
    assert found["run_length_encoding"].resources["storage"] == pytest.approx(8.0e7)
    assert found["run_length_encoding"].verdict == "infeasible"


def test_a_cleaned_flood_mask_is_kept_as_runs(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    clause = changed["encode_scene_flood_mask"]
    clause["bindings"]["run_length_encoding"]["sizes"]["r"] = 1.0e5
    sentence = changed["keep_a_speckled_flood_mask"]
    sentence["budgets"]["storage_bytes"] = 2.0e6
    # 1.6 MB of runs fit; 12.5 MB of bits do not
    assert _plans(changed, sentence)[0].strategies == ("run_length_encoding",)


def test_the_cache_wins_on_a_local_disk_and_loses_on_object_storage(knowledge_base):
    sentence = knowledge_base["reuse_pipeline_results"]
    found = selection.select_on_platforms(knowledge_base, sentence)
    workstation = found["workstation_16gb"][1][0]
    cluster = found["cluster_32_nodes"][1][0]
    # 10⁴ lookups at 0.1 ms against 10⁴ steps of 0.01 s
    assert workstation.strategies == ("content_addressed_cache",)
    assert workstation.time_seconds == pytest.approx(1.001)
    # 10⁴ lookups at 50 ms over 32 workers against the same steps over 32
    assert cluster.strategies == ("recompute_on_request",)
    assert cluster.time_seconds == pytest.approx(3.125)


def test_it_is_the_requests_that_turn_the_cache_down(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["workstation_16gb"]["seconds_per_request"] = 0.05
    sentence = changed["reuse_pipeline_results"]
    # 500 s of lookups on one worker against 100 s of steps
    assert _plans(changed, sentence)[0].strategies == ("recompute_on_request",)


def test_a_smaller_store_rules_the_cache_out(knowledge_base):
    sentence = copy.deepcopy(knowledge_base["reuse_pipeline_results"])
    sentence["budgets"]["storage_bytes"] = 1.0e9
    best = _plans(knowledge_base, sentence)[0]
    # 10⁴ results of 1 MB: 10 GB
    assert best.strategies == ("recompute_on_request",)


def test_latency_counts_the_run_time_of_a_step_that_declares_no_wait(knowledge_base):
    sentence = knowledge_base["group_detections_into_sources"]
    best = _plans(knowledge_base, sentence)[0]
    # the anti-join's declared 1 s, plus the run time of the two steps before it
    assert best.resources["latency"] > 1.0
    assert best.resources["latency"] < 1.0 + best.time_seconds
    tighter = copy.deepcopy(sentence)
    tighter["budgets"]["latency_seconds"] = 0.5
    # the anti-join alone waits longer, so the chain has no plan
    found = _verdicts(knowledge_base, tighter)
    assert found["distance_anti_join"].verdict == "infeasible"
    assert "latency" in found["distance_anti_join"].reason
    assert _plans(knowledge_base, tighter) == []


def test_human_effort_is_held_to_its_budget(knowledge_base):
    sentence = knowledge_base["choose_scenes_to_label"]
    # 200 scenes at 25 an hour
    assert _plans(knowledge_base, sentence)[0].resources["human_effort"] == 8.0
    tighter = copy.deepcopy(sentence)
    tighter["budgets"]["human_effort_hours"] = 4
    found = _verdicts(knowledge_base, tighter)
    assert found["uncertainty_sampling"].verdict == "infeasible"


def test_a_cost_that_depends_on_the_data_never_rules_a_plan_out(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["run_length_encoding"]["costs"]["storage"]["expr"] = "data_dependent"
    sentence = changed["keep_a_speckled_flood_mask"]
    found = _verdicts(changed, sentence)
    assert found["run_length_encoding"].verdict == "admitted"
    assert found["run_length_encoding"].resources["storage"] is None
    plans = {plan.strategies: plan for plan in _plans(changed, sentence)}
    assert plans[("run_length_encoding",)].resources["storage"] is None


def test_a_budget_no_criterion_names_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["keep_a_speckled_flood_mask"]["budgets"]["disk_bytes"] = 1
    problems = validate.validate(changed)
    assert any("'disk_bytes' names no criterion" in line for line in problems)


def test_a_budgeted_criterion_says_what_silence_counts(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    del changed["storage"]["undeclared"]
    problems = validate.validate(changed)
    assert any(line.startswith("storage: say whether") for line in problems)

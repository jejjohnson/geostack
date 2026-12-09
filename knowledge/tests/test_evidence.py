"""Measured numbers come from the bench's metrics files, never from a hand copy."""

from __future__ import annotations

import copy
import json
import subprocess
from pathlib import Path

import pytest

from geokb._src import entries, evidence
from geokb._src.errors import EntryError


KNOWLEDGE = Path(__file__).resolve().parent.parent
ROOT = KNOWLEDGE / "kb"
EVIDENCE = KNOWLEDGE / "evidence"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(ROOT)


def test_every_record_holds_what_its_evidence_file_holds(knowledge_base):
    assert evidence.check(knowledge_base, evidence.load(EVIDENCE)) == []


def test_every_measurement_names_its_evidence(knowledge_base):
    # No measured number in the knowledge base is typed by hand.
    missing = [
        strategy["id"]
        for strategy in entries.by_part(knowledge_base, "strategy")
        for record in strategy.get("measured_by", [])
        if "evidence" not in record
    ]
    assert missing == []


def test_every_copy_names_the_bench_commit_it_came_from():
    for name, found in evidence.load(EVIDENCE).items():
        source = found["source"]
        assert source["repo"] == "jejjohnson/geobench", name
        assert len(source["commit"]) == 40, name
        # geobench/<scenario>.json, or geobench/geostack/<scenario>.json
        assert source["path"] == "results/metrics/kb/" + name.removeprefix("geobench/")


def test_every_run_names_its_evidence(knowledge_base):
    # A link counts as run only when the bench wrote the run down.
    missing = [
        link["id"]
        for link in entries.by_part(knowledge_base, "implementation")
        if link["status"] == "run" and "evidence" not in link["ran"]
    ]
    assert missing == []


def _run(knowledge_base, link_id):
    (link,) = [
        link
        for link in entries.by_part(knowledge_base, "implementation")
        if link["id"] == link_id
    ]
    return link


def test_a_run_that_disagrees_with_its_file_is_reported(knowledge_base):
    found = evidence.load(EVIDENCE)
    changed = copy.deepcopy(knowledge_base)
    _run(changed, "plumax.ime_flux")["ran"]["relative_error"] = [-0.16, -0.15]
    problems = evidence.check(changed, found)
    assert problems == [
        "plumax.ime_flux: relative_error is [-0.16, -0.15], "
        "the evidence says [-0.2118, -0.1463]"
    ]


def test_a_run_must_cite_the_scenario_it_ran(knowledge_base):
    found = evidence.load(EVIDENCE)
    changed = copy.deepcopy(knowledge_base)
    link = _run(changed, "kernellib.matern")
    link["ran"]["evidence"] = "geobench/geostack/basin_xch4_field_v1.json"
    assert evidence.check(changed, found) == [
        "kernellib.matern: ran gulf_stream_like_field_v1, "
        "its evidence is geobench/geostack/basin_xch4_field_v1.json"
    ]


def test_a_run_with_a_variant_not_as_expected_is_reported(knowledge_base):
    found = copy.deepcopy(evidence.load(EVIDENCE))
    found["geobench/geostack/gulf_stream_like_field_v1.json"]["metrics"][
        "as_expected"
    ] -= 1
    problems = evidence.check(knowledge_base, found)
    assert "kernellib.matern: not every variant in " in problems[-1]


def test_a_record_that_disagrees_with_its_file_is_reported(knowledge_base):
    found = evidence.load(EVIDENCE)
    changed = copy.deepcopy(knowledge_base)
    changed["ime_flux"]["measured_by"][0]["relative_error"] = [-0.21, -0.13]
    problems = evidence.check(changed, found)
    assert problems == [
        "ime_flux: relative_error is [-0.21, -0.13], "
        "the evidence says [-0.2057, -0.1344]"
    ]


def test_detection_fields_come_from_the_curve_and_the_empty_scenes():
    metrics = {
        "measure.t.detection_rate.25": 0.11,
        "measure.t.detection_rate.30": 0.3,
        "measure.t.scenes": 100.0,
        "measure.t.false_alarm_rate": 0.01,
        "measure.t.false_alarm_scenes": 200.0,
    }
    record = {"plan": ["matched_filter", "t"], "detection_rate": {}}
    assert evidence.measured_fields(record, metrics) == {
        "scenes": 100,
        "detection_rate": {25: 0.11, 30: 0.3},
        "false_alarms": "2 of 200 empty scenes",
    }


def test_a_file_without_the_strategy_is_an_error():
    with pytest.raises(EntryError, match=r"no measure\.f\.relative_error"):
        evidence.measured_fields({"plan": ["f"], "relative_error": None}, {})


def test_fill_changes_only_the_record_lines(tmp_path):
    path = tmp_path / "strategies.yaml"
    before = [
        "- id: a",
        "  measured_by:",
        "    - scenario: s",
        "      relative_error: [0.0, 0.0]",
        "      seeds: 1",
        "  costs: {}",
        "- id: b",
        "  measured_by: []",
    ]
    path.write_text("\n".join(before) + "\n")
    evidence.fill(path, "a", {"relative_error": [-0.2, -0.1], "seeds": 8})
    after = list(before)
    after[3] = "      relative_error: [-0.2, -0.1]"
    after[4] = "      seeds: 8"
    assert path.read_text() == "\n".join(after) + "\n"
    with pytest.raises(EntryError, match="one measured_by record"):
        evidence.fill(path, "b", {"seeds": 8})


def _git(folder: Path, *arguments: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(folder), *arguments], capture_output=True, text=True
    )
    return done.stdout.strip()


def test_fill_writes_a_run_record(tmp_path):
    path = tmp_path / "links.yaml"
    path.write_text(
        "- id: a.flux\n"
        "  status: run\n"
        "  ran:\n"
        "    scenario: s\n"
        "    relative_error: null\n"
        "    seeds: null\n"
        "  symbols:\n"
        "    - {path: p.py, name: f, line: 1}\n"
    )
    fields = {"relative_error": [-0.2, -0.1], "seeds": 8}
    evidence.fill(path, "a.flux", fields, record="ran")
    text = path.read_text()
    assert "    relative_error: [-0.2, -0.1]\n    seeds: 8\n" in text
    assert text.endswith("    - {path: p.py, name: f, line: 1}\n")


def test_only_committed_metrics_are_copied(tmp_path):
    bench = tmp_path / "geobench"
    metrics = bench / "results" / "metrics" / "kb"
    metrics.mkdir(parents=True)
    (metrics / "s.json").write_text(json.dumps({"variants": 1.0}))
    (metrics / "geostack").mkdir()
    (metrics / "geostack" / "s.json").write_text(json.dumps({"variants": 3.0}))
    _git(bench, "init", "-q")
    _git(bench, "-c", "user.name=t", "-c", "user.email=t@t", "add", ".")
    _git(bench, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "m")
    nested, copy = evidence.copy_metrics(bench, tmp_path / "out")
    # a run of another backend keeps its folder
    assert nested == tmp_path / "out" / "geostack" / "s.json"
    assert json.loads(nested.read_text())["source"]["path"].endswith("geostack/s.json")
    written = json.loads(copy.read_text())
    assert written["source"]["commit"] == _git(bench, "rev-parse", "HEAD")
    assert written["metrics"] == {"variants": 1.0}
    # a file changed since the commit names no commit that holds it
    (metrics / "s.json").write_text(json.dumps({"variants": 2.0}))
    with pytest.raises(EntryError, match="differs from the commit"):
        evidence.copy_metrics(bench, tmp_path / "out")

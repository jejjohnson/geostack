"""The Lexicon is built from the entries and holds all of them, as four books."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from geokb._src import browse, entries


REPOSITORY = Path(__file__).resolve().parent.parent
COURSES = REPOSITORY.parent / "docs" / "courses"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


@pytest.fixture(scope="module")
def data(knowledge_base) -> dict:
    return browse.browser_data(knowledge_base, COURSES)


def test_every_entry_is_in_the_data(knowledge_base, data):
    assert set(data["entries"]) == set(knowledge_base)
    assert data["progress"]["entries"] == len(knowledge_base)


def test_references_run_both_ways(data):
    for name, record in data["entries"].items():
        for target in record["points_at"]:
            if target != name:
                assert name in data["entries"][target]["pointed_at_by"], (name, target)


def test_coverage_counts_what_the_entries_carry(knowledge_base, data):
    strategies = entries.by_part(knowledge_base, "strategy")
    hides = data["progress"]["coverage"][0]
    assert hides["label"] == "Say what the name hides"
    assert hides["of"] == len(strategies)
    assert hides["have"] == sum(1 for strategy in strategies if strategy.get("hides"))
    assert hides["have"] + len(hides["missing"]) == hides["of"]


def test_a_sentence_carries_its_verdicts_and_plans(data):
    parse = data["entries"]["estimate_methane_flux"]["parses"][0]
    first = parse["clauses"][0]
    assert first["id"] == "retrieve_column"
    assert {"strategy": "matched_filter", "verdict": "admitted", "reason": ""} in (
        first["verdicts"]
    )
    assert any(plan["feasible"] for plan in parse["plans"])


def test_a_chapter_teaches_a_strategy_and_its_steps(data):
    if not COURSES.is_dir():
        pytest.skip("the course pages are not in this checkout")
    taught = data["entries"]["matched_filter"]["taught_in"]
    assert [chapter["page"] for chapter in taught] == ["course_operators_ch1"]
    assert data["entries"]["sample_mean_covariance"]["taught_in"] == taught


def test_no_courses_teach_nothing(tmp_path):
    assert browse.taught_in(tmp_path / "absent") == {}


def test_the_page_holds_the_data_once(knowledge_base, data):
    page = browse.browser_page(knowledge_base, COURSES)
    assert browse.DATA_MARK not in page
    start = page.index("const DATA = ") + len("const DATA = ")
    end = page.index(";\nconst E = DATA.entries")
    # "</" is written "<\/" so that no entry can close the script element
    assert "</" not in page[start:end]
    assert json.loads(page[start:end]) == json.loads(json.dumps(data))


def test_the_dictionary_board_counts_the_language_only(data):
    # the bench's runs and measurements are claims in the encyclopedia, not bars here
    labels = [line["label"] for line in data["progress"]["coverage"]]
    assert not any(
        "run" in label.lower() or "measured" in label.lower() for label in labels
    )
    assert labels[-1] == "Are attested: used by a sentence or taught"


def test_a_strategy_is_attested_by_the_sentences_that_use_it(data):
    # matched_filter is bound by a clause of both methane sentences
    attested = data["entries"]["matched_filter"]["attested_by"]
    assert {"detect_methane_plume", "estimate_methane_flux"} <= set(attested)


def test_every_declared_cost_is_a_claim_with_its_source(knowledge_base, data):
    declared = [
        (strategy["id"], axis)
        for strategy in entries.by_part(knowledge_base, "strategy")
        for axis in strategy.get("costs", {})
    ]
    found = [
        (c["about"], c["criterion"]) for c in data["claims"] if c["source"] != "bench"
    ]
    assert sorted(found) == sorted(declared)
    bench = [claim for claim in data["claims"] if claim["source"] == "bench"]
    assert bench and all(claim["scenario"] for claim in bench)


def test_the_grammar_counts_what_the_literature_exercises(knowledge_base, data):
    verbs = {verb["id"]: verb for verb in data["grammar"]["verbs"]}
    assert set(verbs) == {v["id"] for v in entries.by_part(knowledge_base, "verb")}
    # a narrower verb hangs under the verb it narrows
    assert "retrieve" in verbs["inversion"]["narrower"]
    exercised = {line["label"]: line for line in data["grammar"]["exercised"]}
    used = exercised["Verbs a sentence uses"]
    # retrieve is used by the methane sentences, and so is the core verb it narrows
    assert "retrieve" not in used["missing"]
    assert "inversion" not in used["missing"]


def test_the_links_are_counted_by_status(knowledge_base):
    record = browse.progress(knowledge_base, {})
    links = entries.by_part(knowledge_base, "implementation")
    # the readings of the sentences once took this name over
    assert sum(record["links"]["status"].values()) == len(links)
    assert set(record["links"]["status"]) <= {"read", "run", "not_found"}

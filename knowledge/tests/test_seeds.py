"""Seeds: methods a course teaches before any sentence uses them."""

from __future__ import annotations

import copy
import re
from pathlib import Path

import pytest

from geokb._src import entries, validate


REPOSITORY = Path(__file__).resolve().parent.parent
COURSES = REPOSITORY.parent / "docs" / "courses"


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def seeds(knowledge_base):
    strategies = entries.by_part(knowledge_base, "strategy")
    return [entry for entry in strategies if entry.get("status") == "seed"]


def test_every_seed_carries_what_a_method_page_needs(knowledge_base):
    # Every seed was bound by 11 Dec 2026; the check holds for any a course adds.
    for entry in seeds(knowledge_base):
        assert entry.get("hides"), entry["id"]
        assert entry.get("courses"), entry["id"]
        assert entry.get("scales"), entry["id"]
        assert entry["contract"]["inputs"] and entry["contract"]["outputs"], entry["id"]
        code = [name for name in entry.get("notations", {}) if name != "tex"]
        assert code, entry["id"]


def test_no_seed_is_bound_by_a_clause(knowledge_base):
    used = validate.bound_strategies(knowledge_base)
    assert not [entry["id"] for entry in seeds(knowledge_base) if entry["id"] in used]


def test_a_bound_seed_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["sort_by_key"]["status"] = "seed"
    changed["sort_by_key"]["courses"] = [
        {"name": "algorithms", "chapter": 4, "family": "ordering_and_selection"}
    ]
    problems = validate.validate(changed)
    assert "sort_by_key: a clause uses it, so it is no longer a seed" in problems


def test_a_seed_without_a_course_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["quickselect"]["status"] = "seed"
    del changed["quickselect"]["courses"]
    problems = validate.validate(changed)
    assert "quickselect: a seed must name the course that teaches it" in problems


def test_an_unknown_course_or_scale_is_reported(knowledge_base):
    changed = copy.deepcopy(knowledge_base)
    changed["quickselect"]["courses"][0]["name"] = "cookery"
    changed["quickselect"]["scales"] = ["in_orbit"]
    problems = validate.validate(changed)
    assert "quickselect: unknown course 'cookery'" in problems
    assert "quickselect: unknown scale 'in_orbit'" in problems


def test_every_course_chapter_a_strategy_names_exists(knowledge_base):
    if not COURSES.is_dir():
        pytest.skip("the course pages are not in this checkout")
    for entry in entries.by_part(knowledge_base, "strategy"):
        for course in entry.get("courses", []):
            page = (COURSES / f"course_{course['name']}.md").read_text(encoding="utf-8")
            heading = re.search(
                rf"^### {course['chapter']} · (.+)$", page, re.MULTILINE
            )
            assert heading, (entry["id"], course)
            # the family is the chapter's subject, written as an identifier
            words = re.findall(r"[a-z]+", heading.group(1).lower())
            family = course["family"].split("_")
            assert family[0] in words, (entry["id"], course, heading.group(1))

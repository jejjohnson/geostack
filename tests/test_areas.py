"""The map from test files to the paths they read, which CI selects tests by."""

from __future__ import annotations

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("areas", ROOT / "tests" / "areas.py")
assert _spec is not None and _spec.loader is not None
areas = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(areas)

TESTS = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "tests").glob("test_*.py"))


def test_every_test_file_has_an_area_or_never_runs_in_ci() -> None:
    def never(t: str) -> bool:
        return any(areas.fnmatch(t, p) for p in areas.NEVER)

    assert [t for t in TESTS if t not in areas.AREAS and not never(t)] == []
    assert [t for t in areas.AREAS if t not in TESTS] == []


def test_a_docs_page_selects_nothing() -> None:
    assert areas.select(["docs/courses/index.md", "myst.yml"], TESTS) == []


def test_a_script_selects_the_tests_that_read_it() -> None:
    selected = areas.select(["scripts/skill_tree.py"], TESTS)
    assert selected == ["tests/test_skill_tree.py"]


def test_a_submodule_selects_every_check_over_the_stack() -> None:
    assert areas.select(["references/numerics/gaussx"], TESTS) == [
        "tests/test_capabilities.py",
        "tests/test_ci_conformance.py",
        "tests/test_cross_library_bases.py",
        "tests/test_dependency_graph.py",
        "tests/test_skill_shelf.py",
        "tests/test_skill_tree.py",
    ]


def test_a_changed_test_file_selects_itself_and_a_prototype_never_runs() -> None:
    changed = ["tests/test_readonly_guard.py", "tests/test_sar_geocoding_prototype.py"]
    assert areas.select(changed, TESTS) == ["tests/test_readonly_guard.py"]


def test_the_environment_selects_everything() -> None:
    assert areas.select(["docs/index.md", "pixi.lock"], TESTS) is None

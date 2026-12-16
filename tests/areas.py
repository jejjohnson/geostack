"""Which test files a change can break: the paths each one reads.

CI runs, on a pull request, only the test files whose area the PR changes
(``.github/workflows/ci.yml``, its ``Scope`` job). A path in ``EVERYTHING``
changes how every test runs, so it selects them all; a test file that is not
in ``AREAS`` always runs, so a new one is never silently left out. A pattern
is an ``fnmatch`` pattern on a repository-relative path, where ``*`` also
crosses ``/``. A test that reads a new path adds it to its area here.

The design prototypes (``test_*_prototype.py``) are in ``NEVER``: they never
run in CI (``tests/conftest.py``).
"""

from __future__ import annotations

from collections.abc import Iterable
from fnmatch import fnmatch


EVERYTHING = (
    "tests/conftest.py",
    "tests/areas.py",
    "pyproject.toml",
    "pixi.toml",
    "pixi.lock",
    ".github/workflows/ci.yml",
)

# every check over the whole stack reads the submodules and the graph script
_STACK = ("references/*", ".gitmodules", "scripts/dependency_graph.py")

AREAS: dict[str, tuple[str, ...]] = {
    # this map's own test runs when the map changes, which is in EVERYTHING
    "tests/test_areas.py": (),
    "tests/test_capabilities.py": (
        "references/*",
        ".gitmodules",
        "scripts/capabilities.py",
        "docs/api/capabilities*.md",
    ),
    "tests/test_ci_conformance.py": (
        "references/*",
        ".gitmodules",
        "Makefile",
        "AGENTS.md",
        "CLAUDE.md",
        ".claude/*",
        ".github/copilot-instructions.md",
        ".github/instructions/*",
        "plugins/*",
    ),
    "tests/test_stack_nightly.py": ("scripts/stack_nightly.py",),
    "tests/test_cross_library_bases.py": ("references/*", ".gitmodules"),
    "tests/test_dependency_graph.py": (
        *_STACK,
        "scripts/templates/test_dependency_rules.py.tmpl",
        "README.md",
        "docs/api/dependency_graph.md",
        "docs/images/overview/*",
    ),
    "tests/test_skill_shelf.py": (
        *_STACK,
        "scripts/skill_shelf.py",
        "docs/design/skill_tree_*.md",
    ),
    "tests/test_skill_tree.py": (
        *_STACK,
        "scripts/skill_shelf.py",
        "scripts/skill_tree.py",
        "scripts/templates/skill_shelf.py",
        "plugins/*",
        "skill_tree/*",
        ".claude-plugin/*",
    ),
    "tests/test_shelf_check.py": ("scripts/templates/skill_shelf.py",),
    "tests/test_readonly_guard.py": (".claude/hooks/*", ".claude/settings.json"),
    "tests/test_repo_tutorials_scripts.py": (
        "plugins/geostack/skills/repo-tutorials/*",
    ),
    "tests/test_style_math_scripts.py": ("plugins/geostack/skills/style-math/*",),
    "tests/test_synthetic_ch4.py": ("notebooks/geomodels/synthetic_ch4.py",),
}


#: test files CI never selects (they skip there anyway)
NEVER = ("tests/test_*_prototype.py",)


def select(changed: Iterable[str], tests: Iterable[str]) -> list[str] | None:
    """The test files of ``tests`` that ``changed`` can break; None for all.

    ``changed`` and ``tests`` are repository-relative paths. A test file runs
    when it changed itself, when a changed path is in its area, or when it has
    no area in ``AREAS``; a test file in ``NEVER`` does not run.
    """
    changed = list(changed)
    if any(fnmatch(path, p) for path in changed for p in EVERYTHING):
        return None
    out = []
    for test in sorted(tests):
        if any(fnmatch(test, p) for p in NEVER):
            continue
        area = AREAS.get(test)
        if (
            area is None
            or test in changed
            or any(fnmatch(path, p) for path in changed for p in area)
        ):
            out.append(test)
    return out

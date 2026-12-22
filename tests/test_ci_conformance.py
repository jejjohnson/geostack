"""Every library follows the testing standard (`docs/design/testing_strategy.md`).

Each rule that a file can show is checked on the library at its submodule pin.
A library that does not follow a rule yet is in ``KNOWN`` with the rules it
breaks; the test fails on a new break, and on an entry that no longer applies,
so the list only shrinks.

The workflows and scripts of the standard are copies of pypackage_template's.
``STANDARD`` is their digest there: a new version of the template is a new
digest here, and the libraries that still carry the old one enter ``KNOWN``.
While a version is tried in one library first, both digests pass.
"""

from __future__ import annotations

import configparser
import hashlib
import re
import tomllib
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest


ROOT = Path(__file__).resolve().parents[1]
#: spaceml-org's library, outside the standard
NOT_OURS = {"georeader"}

SYNCED = (
    ".github/actions/run-tier/action.yml",
    ".github/scripts/ci.py",
    ".github/scripts/ci_paths.py",
    ".github/scripts/ci_tiers.py",
    ".github/workflows/ci.yml",
    ".github/workflows/full-tests.yml",
    ".github/workflows/stack-top.yml",
)
STANDARD = {
    "162eed311110551a152c27a9585e5bae5295fba65e60d70f388c6fcb38708ddd",
    # with the proof tier, tried in gridax first (decision 7); when the files go to
    # every library, the digest above goes
    "4942cd925202e9a81c032d039f61b185e2a5e9f939226f00dc7893200c0643f1",
}

TIERS = {"docs", "slow", "integration", "validation"}
OTHER_TIER_NAMES = {"fast", "unit", "oracle", "statistical", "nightly"}
COMMANDS = {
    *("test", "test-docs", "test-extended", "test-all"),
    *("install", "lint", "format", "format-check", "typecheck", "docs", "docs-serve"),
}
#: the names that the pixi tasks of a repository without a package share with them
SHARED = {"test", "lint", "format", "format-check", "typecheck", "docs", "docs-serve"}
#: what Claude Code, Copilot and Codex read
AGENT_FILES = (
    *("AGENTS.md", "CLAUDE.md", ".github/copilot-instructions.md"),
    *(".github/instructions/*.md", ".claude/**/*.md", "plugins/**/*.md"),
)
#: the rules of the template's ruff configuration; a library may add to them
RUFF = {"E", "F", "I", "UP", "B", "SIM", "RUF"}
#: what only a developer installs, so no extra of a published package lists it
DEVELOPER_TOOLS = {
    *("pytest", "pytest-cov", "pytest-xdist", "ruff", "ty", "mypy", "pre-commit"),
    *("poethepoet", "nbstripout", "jupyterlab", "zensical", "mkdocs", "mkdocstrings"),
}
DOCS_FILES = (
    "docs/myst.yml",
    "mkdocs.yml",  # read by Zensical
    "scripts/build_docs.py",
    ".github/workflows/docs.yml",
    ".github/workflows/pages.yml",
)
#: the two libraries where macOS has found a failure that Ubuntu did not (V4)
MACOS = {"vardax", "gridax"}

#: library → the rules it breaks today
KNOWN: dict[str, set[str]] = {
    # geotoolz at 77168bd, a commit that no release tag contains
    "radtrax": {"P1"},
}


def _libraries() -> dict[str, Path]:
    modules = configparser.ConfigParser()
    modules.read(ROOT / ".gitmodules")
    paths = [ROOT / modules[section]["path"] for section in modules.sections()]
    return {path.name: path for path in paths if path.name not in NOT_OURS}


def _pytest_options(pyproject: dict[str, Any]) -> dict[str, Any]:
    return pyproject.get("tool", {}).get("pytest", {}).get("ini_options", {})


def _marker_names(options: dict[str, Any]) -> set[str]:
    return {re.split(r"[:(]", marker)[0].strip() for marker in options["markers"]}


def _stack_pins(pyproject: dict[str, Any], text: str) -> Iterator[tuple[str, str]]:
    """Every (package, ref) this file pins to a repository of ours; "" for no ref."""
    sources = pyproject.get("tool", {}).get("uv", {}).get("sources", {})
    for package, source in sources.items():
        for entry in source if isinstance(source, list) else [source]:
            if "github.com/jejjohnson/" in entry.get("git", ""):
                yield package, entry.get("tag") or entry.get("rev") or ""
    url = r'"([\w.-]+)[^"@\n]*@ git\+https://github\.com/jejjohnson/[\w-]+(?:\.git)?'
    for package, ref in re.findall(url + r'(?:@([^"#\s]+))?', text):
        yield package, ref


def _names(requirements: list[Any]) -> set[str]:
    """The packages a list of requirements names, without their versions."""
    return {
        re.split(r"[\s\[<>=!~;@]", item, maxsplit=1)[0].lower()
        for item in requirements
        if isinstance(item, str)
    }


def _make_commands(repository: Path) -> list[str]:
    """The places where an agent file tells its reader to run ``make``."""
    command = re.compile(rf"(?:^|`)\s*make ({'|'.join(sorted(COMMANDS))})\b", re.M)
    return [
        f"{file.relative_to(repository)}: make {name}"
        for pattern in AGENT_FILES
        for file in sorted(repository.glob(pattern))
        for name in command.findall(file.read_text(encoding="utf-8"))
    ]


def _broken_packaging_rules(
    library: Path, configs: dict[Path, dict[str, Any]]
) -> Iterator[str]:
    """The packaging and docs rules (B1 to B6) that ``library`` breaks."""
    root = configs[library / "pyproject.toml"]
    # the root of a workspace holds no code of its own
    packages = [file for file in configs if file.parent != library] or list(configs)
    for file in packages:
        sources = [init.parent for init in file.parent.glob("src/*/__init__.py")]
        if not sources or not all((src / "py.typed").is_file() for src in sources):
            yield "B1"
        extras = configs[file]["project"].get("optional-dependencies", {})
        if any(_names(needs) & DEVELOPER_TOOLS for needs in extras.values()):
            yield "B2"

    tasks = root.get("tool", {}).get("poe", {}).get("tasks", {})
    if (
        (library / "Makefile").exists()
        or not tasks.keys() >= COMMANDS
        or _make_commands(library)
    ):
        yield "B3"

    lint = root.get("tool", {}).get("ruff", {}).get("lint", {})
    if not {*lint.get("select", []), *lint.get("extend-select", [])} >= RUFF:
        yield "B4"
    if not (library / ".github/workflows/typecheck.yml").is_file():
        yield "B5"

    groups = [
        *(needs for c in configs.values() for needs in _groups(c).values()),
        *root.get("project", {}).get("optional-dependencies", {}).values(),
    ]
    tools = set().union(*map(_names, groups))
    workflows = "".join(
        file.read_text(encoding="utf-8")
        for file in (library / ".github/workflows").glob("*.y*ml")
    )
    if (
        not all((library / name).is_file() for name in DOCS_FILES)
        or not tools >= {"zensical", "mkdocstrings"}
        or tools & {"mkdocs", "mkdocs-material", "mkdocs-jupyter"}
        or "gh-deploy" in workflows
        or "gh-pages" in workflows
    ):
        yield "B6"


def _groups(pyproject: dict[str, Any]) -> dict[str, list[Any]]:
    return pyproject.get("dependency-groups", {})


def _broken_rules(library: Path) -> Iterator[str]:
    """The rules of the testing strategy that ``library`` breaks."""
    root_text = (library / "pyproject.toml").read_text(encoding="utf-8")
    root = tomllib.loads(root_text)
    configs = {library / "pyproject.toml": root}
    for file in sorted(library.glob("packages/*/pyproject.toml")):
        configs[file] = tomllib.loads(file.read_text(encoding="utf-8"))
    ci = root.get("tool", {}).get("geostack", {}).get("ci", {})

    # the pytest configurations that the lanes of ci.yml run with
    folders = {lane.get("directory", ".") for lane in ci.get("lanes", [{}])}
    options = [
        _pytest_options(configs[library / f / "pyproject.toml"]) for f in folders
    ]
    for option in options:
        markers = _marker_names(option) if "markers" in option else set()
        if not markers >= TIERS:
            yield "T1"
        if (library / "tests/proofs").is_dir() and "proof" not in markers:
            yield "T8"
        if markers & OTHER_TIER_NAMES:
            yield "T6"
        strict = option.get("strict_markers") or "--strict-markers" in option.get(
            "addopts", ""
        )
        if not strict:
            yield "T5"

    digest = hashlib.sha256()
    for name in SYNCED:
        file = library / name
        digest.update(file.read_bytes() if file.is_file() else b"")
    if digest.hexdigest() not in STANDARD:
        yield "C1"  # and with it T3, R1, R9, S1 to S4 and C3
    if (library / ".github/scripts/stack-position.sh").exists():
        yield "S2"

    yield from _broken_packaging_rules(library, configs)

    workflows = [
        file.read_text(encoding="utf-8")
        for file in sorted((library / ".github/workflows").glob("*.y*ml"))
        if f".github/workflows/{file.name}" not in SYNCED
    ]
    if bool(ci.get("macos")) != (library.name in MACOS) or any(
        "macos-" in text for text in workflows
    ):
        yield "V4"

    floors = [
        c["project"]["requires-python"] for c in configs.values() if "project" in c
    ]
    if not all(re.match(r">=\s*3\.12\b", floor) for floor in floors):
        yield "V1"

    for file, config in configs.items():
        for _, ref in _stack_pins(config, file.read_text(encoding="utf-8")):
            if not ref or re.fullmatch(r"[0-9a-f]{7,40}", ref) or ref == "main":
                yield "P1"
    if not (library / "uv.lock").is_file():
        yield "P2"


@pytest.mark.pins
@pytest.mark.parametrize("name", sorted(_libraries()))
def test_library_follows_the_testing_strategy(name: str) -> None:
    broken = set(_broken_rules(_libraries()[name]))
    known = KNOWN.get(name, set())
    assert not broken - known, (
        f"{name} breaks {sorted(broken - known)} of docs/design/testing_strategy.md"
    )
    assert not known - broken, (
        f"{name} follows {sorted(known - broken)} now: remove them from KNOWN"
    )


def test_this_repository_runs_every_task_through_pixi() -> None:
    """Rule B3 where the packages come from conda-forge: pixi, and no second runner."""
    pixi = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    tasks = set(pixi["tasks"]).union(
        *(f.get("tasks", {}) for f in pixi["feature"].values())
    )
    assert tasks >= SHARED, f"pixi.toml has no task {sorted(SHARED - tasks)}"
    assert not (ROOT / "Makefile").exists()
    assert "poe" not in tomllib.loads((ROOT / "pyproject.toml").read_text())["tool"]
    assert _make_commands(ROOT) == []


def test_known_names_only_our_libraries() -> None:
    assert KNOWN.keys() <= _libraries().keys()

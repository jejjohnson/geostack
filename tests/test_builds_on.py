"""Each repository's ``builds-on`` skill, its node in the skill tree.

``scripts/builds_on.py`` writes one skill per repository that names its
parents (the edges no other edge already reaches), the cards of ancestors it
imports directly, the root standards and its children. These tests build a
small tree in a temporary directory, then check the gates at the pins. They
read files only.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "builds_on.py"
HAVE_SUBMODULES = (ROOT / "references/geostack/pipekit/pyproject.toml").exists()

_spec = importlib.util.spec_from_file_location("builds_on", SCRIPT)
assert _spec is not None and _spec.loader is not None
bo = importlib.util.module_from_spec(_spec)
sys.modules["builds_on"] = bo
_spec.loader.exec_module(bo)
st = bo.st

CARD = "- **Provides.** {name}."
SHELF = """
[skills.front]

[units.core]
title = "Core"
rungs = "⓪"
skill = "front"

[units.extra]
title = "Extra"
rungs = "①"
skill = "front"
"""
URLS = {r: f"o/{r}" for r in ("base", "mid", "top", "bare")}


def _plugin(path: Path, name: str, skills: list[str]) -> None:
    (path / "plugins" / name / ".claude-plugin").mkdir(parents=True)
    for skill in skills:
        folder = path / "plugins" / name / "skills" / skill
        folder.mkdir(parents=True)
        text = f"---\nname: {skill}\ndescription: Use {name}.\n---\n\n# Skill\n"
        (folder / "SKILL.md").write_text(text, encoding="utf-8")


@pytest.fixture
def tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """base (a shelf) ← mid ← top, and top → base directly; bare has no plugin."""
    monkeypatch.setattr(st, "CARDS", tmp_path / "held")
    (tmp_path / "held").mkdir()
    standards = tmp_path / "standards"
    for name in ("style-python", "review"):
        folder = standards / name
        folder.mkdir(parents=True)
        text = f"---\nname: {name}\ndescription: The {name} rule. More.\n---\n"
        (folder / "SKILL.md").write_text(text, encoding="utf-8")
    monkeypatch.setattr(bo, "ROOT_SKILLS", standards)
    monkeypatch.setattr(bo, "layer_title", lambda repo: None)
    for repo in ("base", "mid", "top", "bare"):
        (tmp_path / repo).mkdir()
    _plugin(tmp_path / "base", "base", ["front"])
    cards = tmp_path / "base" / "plugins" / "base" / "tree" / "cards"
    cards.mkdir(parents=True)
    (cards.parent / "shelf.toml").write_text(SHELF, encoding="utf-8")
    for unit in ("core", "extra"):
        (cards / f"{unit}.md").write_text(CARD.format(name=unit), encoding="utf-8")
    _plugin(tmp_path / "mid", "mid", ["use-mid"])
    (tmp_path / "held" / "mid.md").write_text(CARD.format(name="mid"), "utf-8")
    (tmp_path / "held" / "bare.md").write_text(CARD.format(name="bare"), "utf-8")
    nodes = {r: st.read_node(r, tmp_path / r) for r in ("bare", "base", "mid", "top")}
    edges = {
        "bare": (),
        "base": (),
        "mid": (st.Edge("base", "base", ("core",)),),
        "top": (
            st.Edge("base", "base", ("core", "extra")),
            st.Edge("bare", "extra"),
            st.Edge("mid", "import"),
        ),
    }
    return st.Tree(nodes, edges)


def test_parents_are_the_edges_no_other_edge_reaches(tree) -> None:
    assert [e.parent for e in bo.parents(tree, "top")] == ["bare", "mid"]
    assert [e.parent for e in bo.footnotes(tree, "top")] == ["base"]
    assert [e.parent for e in bo.parents(tree, "mid")] == ["base"]


def test_children_are_one_generation_below(tree) -> None:
    # top reaches base through mid, so base's only child is mid
    assert bo.children(tree, "base") == ["mid"]
    assert bo.children(tree, "mid") == ["top"]


def test_a_base_node_has_the_standards_as_its_parents(tree) -> None:
    text = bo.render(tree, "base", URLS)
    assert "imports nothing else in the stack" in text
    assert "- `style-python`: The style-python rule." in text
    assert "- `review`: The review rule." in text
    assert "## The top of the tree" not in text
    assert "One generation below (pointers, not skills to load): mid." in text


def test_a_parent_brings_its_card_and_where_to_read_further(tree) -> None:
    text = bo.render(tree, "mid", URLS)
    assert "### base · base dependency · 1 of 2 units" in text
    assert "- **Provides.** core." in text
    assert "- **Provides.** extra." not in text
    assert "HEAD/plugins/base/skills/front/SKILL.md" in text
    assert "o/base/HEAD/.claude/skills/builds-on/SKILL.md" in text
    assert "## The top of the tree" in text


def test_an_ancestor_imported_directly_is_a_footnote_with_its_cards(tree) -> None:
    text = bo.render(tree, "top", URLS)
    parents, notes = text.split("## Also imported directly")
    assert "### base" not in parents
    assert "### base · base dependency · 2 of 2 units" in notes
    assert "- **Provides.** extra." in notes


def test_a_parent_with_no_skill_points_at_its_rules(tree) -> None:
    text = bo.render(tree, "top", URLS)
    assert "### bare · extra · no skill yet" in text
    rules = "https://raw.githubusercontent.com/o/bare/HEAD/AGENTS.md"
    assert f"- No use skill yet; its rules: <{rules}>" in text


def test_the_node_is_a_skill_named_builds_on(tree) -> None:
    text = bo.render(tree, "top", URLS)
    assert text.startswith("---\nname: builds-on\ndescription: top's node")
    assert bo.MARK in text
    assert 0 < st.description_length(text) <= st.DESCRIPTION_MAX_CHARS


def test_bo1_holds_a_repo_to_its_node_only_once_it_carries_one(tree) -> None:
    assert bo.violations(tree, URLS) == []
    path = tree.nodes["mid"].path / bo.SKILL_PATH
    path.parent.mkdir(parents=True)
    path.write_text(bo.render(tree, "mid", URLS), encoding="utf-8")
    assert bo.violations(tree, URLS) == []
    path.write_text("stale\n", encoding="utf-8")
    assert [v.split(":")[0] for v in bo.violations(tree, URLS)] == ["BO-1 stale"]


def test_a_second_plugin_in_a_repository_is_reported(tree) -> None:
    _plugin(tree.nodes["mid"].path, "zz-mid-extra", ["use-extra"])
    found = bo.extra_plugins(tree)
    assert len(found) == 1
    assert "mid ships 2 plugins; the tree reads mid and skips zz-mid-extra" in found[0]


@pytest.mark.skipif(not HAVE_SUBMODULES, reason="the submodules are not checked out")
def test_every_node_at_the_pins_passes_its_gates() -> None:
    tree = st.build()
    assert bo.violations(tree, st.sources()) == [], "python scripts/builds_on.py"

"""Pages are written from the entries, and the pages on disk are up to date."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, render


REPOSITORY = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def test_every_strategy_has_a_page(knowledge_base):
    strategies = entries.by_part(knowledge_base, "strategy")
    pages = render.pages(knowledge_base)
    assert len(pages) == len(strategies) + 1


def test_page_says_what_the_entries_say(knowledge_base):
    page = render.strategy_page(knowledge_base, "ime_flux")
    assert "Also called: integrated mass enhancement, IME." in page
    assert "[`steady_mass_balance`](steady_mass_balance.md)" in page
    assert "| accuracy | `0.5` | code default |" in page
    assert "It is in the plan selection chose." in page
    assert "src/plumax/geo/_src/plume.py#L802" in page


def test_a_step_page_says_it_answers_nothing_alone(knowledge_base):
    page = render.strategy_page(knowledge_base, "masked_sum")
    assert "Nothing on its own" in page
    assert "A step of [`ime_flux`](ime_flux.md)." in page


def test_only_strategies_have_pages(knowledge_base):
    with pytest.raises(ValueError, match="not a strategy"):
        render.strategy_page(knowledge_base, "quantify_flux")


def test_pages_on_disk_are_up_to_date(knowledge_base):
    # Fails when an entry changed and `python -m geokb render` was not run.
    directory = REPOSITORY / "pages" / "strategies"
    for file_name, text in render.pages(knowledge_base).items():
        assert (directory / file_name).read_text(encoding="utf-8") == text, file_name

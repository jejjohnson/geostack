"""Pages are written from the entries, and the pages on disk are up to date."""

from __future__ import annotations

from pathlib import Path

import pytest

from geokb._src import entries, evidence, render


REPOSITORY = Path(__file__).resolve().parent.parent
BENCH = evidence.load(REPOSITORY / "evidence")


@pytest.fixture(scope="module")
def knowledge_base() -> entries.KnowledgeBase:
    return entries.load(REPOSITORY / "kb")


def test_every_strategy_has_a_page(knowledge_base):
    strategies = entries.by_part(knowledge_base, "strategy")
    pages = render.pages(knowledge_base)
    assert len(pages) == len(strategies) + 1


def test_page_says_what_the_entries_say(knowledge_base):
    page = render.strategy_page(knowledge_base, "ime_flux", BENCH)
    assert "Also called: integrated mass enhancement, IME." in page
    assert "[`steady_mass_balance`](steady_mass_balance.md)" in page
    assert "| accuracy | `0.5` | code default |" in page
    # the declared ±50 % rules it out; the bench's smaller error is a caveat
    assert "No plan with it is feasible" in page
    assert "relative error -0.21 to -0.13 over 8 seeds" in page
    assert "| `permian_point_source_v1` | referee |" in page
    assert "src/plumax/geo/_src/plume.py#L802" in page
    chosen = render.strategy_page(knowledge_base, "cross_sectional_flux", BENCH)
    assert "It is in the plan selection chose." in chosen


def test_a_page_without_the_mirror_still_names_the_file(knowledge_base):
    page = render.strategy_page(knowledge_base, "ime_flux")
    assert "file not copied here" in page
    assert "`evidence/geobench/permian_point_source_v1.json`" in page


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
    for file_name, text in render.pages(knowledge_base, BENCH).items():
        assert (directory / file_name).read_text(encoding="utf-8") == text, file_name


def test_course_fragments_on_disk_are_up_to_date(knowledge_base):
    """What a course page includes is what the entries say today."""
    directory = REPOSITORY.parent / "docs" / "courses" / "shared" / "kb"
    fragments = sorted(directory.glob("*.md"))
    assert fragments, "no fragment found: run python -m geokb fragment <strategy>"
    for path in fragments:
        expected = render.strategy_fragment(knowledge_base, path.stem)
        assert path.read_text(encoding="utf-8") == expected, path.name


def test_a_fragment_shows_what_every_step_hides_and_where_it_is_coded(knowledge_base):
    fragment = render.strategy_fragment(knowledge_base, "matched_filter")
    assert fragment.startswith(render.FRAGMENT_NOTE)
    assert "**`linear_amplitude_fit`.** That the signature is one vector" in fragment
    assert "**1. `sample_mean_covariance`** (`estimate_statistics`)." in fragment
    assert "**`linear_amplitude_fit`**, run in radtrax: [`apply_image`]" in fragment
    # each equation is its own display block, in the site's macros
    assert "$$\n\\gmat{\\Sigma}_y \\vect{w} = \\vect{t}\n$$" in fragment
    assert "\\quad" not in fragment


def test_a_fragment_has_no_table_and_no_list(knowledge_base):
    """Long text in a table or a list item does not fit a phone; it is paragraphs."""
    fragment = render.strategy_fragment(knowledge_base, "matched_filter")
    assert "| --- |" not in fragment
    assert not [line for line in fragment.splitlines() if line.startswith("- ")]

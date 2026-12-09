"""Command line: ``python -m geokb validate | select | render | browse | reuse``."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Literal

import cyclopts
from loguru import logger

from geokb._src import (
    browse as browsing,
    entries,
    render as rendering,
    reuse as reusing,
    selection,
    validate as validation,
)


app = cyclopts.App(help="Check and exercise the knowledge base under kb/.")
DEFAULT_ROOT = Path(__file__).resolve().parent.parent / "kb"


@app.command
def validate(root: Path = DEFAULT_ROOT) -> None:
    """Check references, layers, bindings and the joins of every stored parse."""
    knowledge_base = entries.load(root)
    problems = validation.validate(knowledge_base)
    for problem in problems:
        logger.error(problem)
    if problems:
        sys.exit(1)
    logger.info(f"{len(knowledge_base)} entries, no problems")


@app.command
def select(
    sentence: str | None = None,
    root: Path = DEFAULT_ROOT,
    evidence: Literal["measured", "declared"] = "measured",
) -> None:
    """Show every verdict for every parse of a sentence, then the plans of all parses.

    Without a sentence, every sentence in the knowledge base is selected. A chain
    the bench has run on the sentence is costed with what was measured;
    ``--evidence declared`` uses only what the entries declare.
    """
    knowledge_base = entries.load(root)
    sentences = entries.by_part(knowledge_base, "sentence")
    chosen = [entry for entry in sentences if sentence in (None, entry["id"])]
    for entry in chosen:
        logger.info(f"sentence {entry['id']}")
        verdicts, plans = selection.select_sentence(knowledge_base, entry, evidence)
        for parse, clauses in verdicts.items():
            for clause, clause_verdicts in clauses.items():
                logger.info(f"  parse {parse}, clause {clause}")
                for verdict in clause_verdicts:
                    line = f"{verdict.strategy}: {verdict.verdict} {verdict.reason}"
                    logger.info(f"    {line}")
        for plan in plans:
            state = "feasible" if plan.feasible else f"rejected ({plan.reason})"
            chain = " → ".join(plan.strategies)
            error = "to be measured"
            if plan.accuracy is not None:
                error = f"{plan.accuracy:.2f}"
            costs = f"{plan.time_seconds:.0f} s, error {error} ({plan.basis})"
            if plan.note:
                costs = f"{plan.time_seconds:.0f} s, measured: {plan.note}"
            logger.info(f"  plan [{plan.parse}] {chain}: {state}; {costs}")


@app.command
def render(out: Path = DEFAULT_ROOT.parent / "pages" / "strategies") -> None:
    """Write one Markdown page per strategy, and an index, from the entries."""
    knowledge_base = entries.load(DEFAULT_ROOT)
    written = rendering.write_pages(knowledge_base, out)
    logger.info(f"{len(written)} pages under {out}")


FRAGMENTS = DEFAULT_ROOT.parent.parent / "docs" / "courses" / "shared" / "kb"


@app.command
def fragment(*names: str, out: Path = FRAGMENTS) -> None:
    """Write MyST fragments of strategies, for course pages to include.

    Without a name, every fragment already under ``out`` is written again.
    """
    knowledge_base = entries.load(DEFAULT_ROOT)
    chosen = names or tuple(sorted(path.stem for path in out.glob("*.md")))
    for name in chosen:
        path = rendering.write_fragment(knowledge_base, name, out)
        logger.info(f"{path}")


COURSES = DEFAULT_ROOT.parent.parent / "docs" / "courses"


@app.command
def browse(
    out: Path = DEFAULT_ROOT.parent / "_build" / "browser.html",
    courses: Path = COURSES,
) -> None:
    """Write one HTML page to browse the entries and see how complete they are.

    The page is not committed: it is written under ``_build`` and holds the
    entries as they are when the command runs.
    """
    knowledge_base = entries.load(DEFAULT_ROOT)
    path = browsing.write_browser(knowledge_base, courses, out)
    logger.info(f"{path}")


@app.command
def reuse(root: Path = DEFAULT_ROOT) -> None:
    """Say, for each sentence, how much of what it reaches was already general."""
    knowledge_base = entries.load(root)
    for row in reusing.reuse(knowledge_base):
        logger.info(f"{row.sentence}: {row.summary}")


if __name__ == "__main__":
    app()

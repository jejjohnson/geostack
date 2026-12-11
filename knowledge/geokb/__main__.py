"""Command line: ``python -m geokb`` with a command (``validate``, ``select``, …)."""

from __future__ import annotations

import sys
from pathlib import Path

import cyclopts
from loguru import logger

from geokb._src import (
    browse as browsing,
    entries,
    evidence as evidencing,
    render as rendering,
    reuse as reusing,
    selection,
    validate as validation,
)


app = cyclopts.App(help="Check and exercise the knowledge base under kb/.")
DEFAULT_ROOT = Path(__file__).resolve().parent.parent / "kb"
DEFAULT_EVIDENCE = Path(__file__).resolve().parent.parent / "evidence"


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
    evidence: Path = DEFAULT_EVIDENCE,
) -> None:
    """Show every verdict for every parse of a sentence, then the plans of all parses.

    Without a sentence, every sentence in the knowledge base is selected. Plans are
    costed with what the entries declare; what the bench found for a plan, read
    from the copies under ``evidence/``, is printed under it as a caveat.
    """
    knowledge_base = entries.load(root)
    bench = evidencing.load(evidence)
    sentences = entries.by_part(knowledge_base, "sentence")
    chosen = [entry for entry in sentences if sentence in (None, entry["id"])]
    for entry in chosen:
        logger.info(f"sentence {entry['id']}")
        verdicts, plans = selection.select_sentence(knowledge_base, entry, bench)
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
            costs = f"{plan.time_seconds:.0f} s, declared error {error}"
            # the other resources the sentence budgets, in their criteria's units
            for criterion in selection.budgeted(knowledge_base):
                key = criterion["budget"]["key"]
                spent = plan.resources.get(criterion["id"])
                if key in entry["budgets"] and spent is not None:
                    costs += f", {criterion['id']} {spent:.3g} {criterion['unit']}"
            logger.info(f"  plan [{plan.parse}] {chain}: {state}; {costs}")
            for caveat in plan.caveats:
                logger.info(f"    caveat: {caveat}")
        # The same sentence on the other platforms it is asked on: the chosen plan.
        elsewhere = selection.select_on_platforms(knowledge_base, entry, bench)
        for platform, (_, platform_plans) in list(elsewhere.items())[1:]:
            feasible = [plan for plan in platform_plans if plan.feasible]
            chosen = " → ".join(feasible[0].strategies) if feasible else "no plan"
            logger.info(f"  on {platform}: {chosen}")


@app.command
def render(out: Path = DEFAULT_ROOT.parent / "pages" / "strategies") -> None:
    """Write one Markdown page per strategy, and an index, from the entries."""
    knowledge_base = entries.load(DEFAULT_ROOT)
    bench = evidencing.load(DEFAULT_EVIDENCE)
    written = rendering.write_pages(knowledge_base, out, bench)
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
LEXICON = DEFAULT_ROOT.parent.parent / "docs" / "design" / "pages" / "lexicon.html"


@app.command
def lexicon(out: Path = LEXICON, courses: Path = COURSES) -> None:
    """Write the Lexicon: one HTML page of the dictionary, encyclopedia, grammar
    and literature, with a progress board for each.

    The page is written where the docs link to it, and the docs build writes it
    again each time; it is not committed. The same entries give the same bytes.
    """
    knowledge_base = entries.load(DEFAULT_ROOT)
    bench = evidencing.load(DEFAULT_EVIDENCE)
    path = browsing.write_lexicon(knowledge_base, courses, out, bench)
    logger.info(f"{path}")


@app.command
def reuse(root: Path = DEFAULT_ROOT) -> None:
    """Say, for each sentence, how much of what it reaches was already general."""
    knowledge_base = entries.load(root)
    for row in reusing.reuse(knowledge_base):
        logger.info(f"{row.sentence}: {row.summary}")


@app.command(name="evidence")
def evidence_(
    geobench: Path | None = None,
    root: Path = DEFAULT_ROOT,
    evidence: Path = DEFAULT_EVIDENCE,
) -> None:
    """Copy the bench's metrics, then check every ``exercised_in`` pointer against them.

    With ``--geobench <checkout>``, every metrics file committed there is copied to
    ``evidence/geobench/`` with the commit it came from. Then every pointer, on a
    strategy or an implementation link, must name a realism rung and a copy that
    holds what it claims was run. The entries hold no numbers, so nothing is
    written into them.
    """
    if geobench is not None:
        for path in evidencing.copy_metrics(geobench, evidence / "geobench"):
            logger.info(f"copied {path.relative_to(evidence)}")
    found = evidencing.load(evidence)
    problems = evidencing.check(entries.load(root), found)
    for problem in problems:
        logger.error(problem)
    if problems:
        sys.exit(1)
    logger.info(f"{len(found)} evidence files, every pointer resolves")


if __name__ == "__main__":
    app()

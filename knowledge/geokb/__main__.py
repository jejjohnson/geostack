"""Command line: ``python -m geokb validate | select | bench``."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Literal

import cyclopts
from loguru import logger

from geokb._src import (
    entries,
    render as rendering,
    reuse as reusing,
    selection,
    validate as validation,
)
from geokb._src.bench import detection, mapping, methane


app = cyclopts.App(help="Check and exercise the knowledge base under kb/.")
DEFAULT_ROOT = Path(__file__).resolve().parent.parent / "kb"
RUNNERS = {
    "detection": detection.run_scenario,
    "methane": methane.run_scenario,
    "mapping": mapping.run_scenario,
}


def _geostack_argument(runner: str) -> object | None:
    """What a runner takes to run its steps with the linked GeoStack code."""
    if runner == "methane":
        from geokb._src.bench.methane_geostack import GEOSTACK_STEPS

        return GEOSTACK_STEPS
    if runner == "mapping":
        from geokb._src.bench.mapping_geostack import local_optimal_interpolation

        return local_optimal_interpolation
    return None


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
def bench(
    scenario: str | None = None,
    root: Path = DEFAULT_ROOT,
    backend: Literal["numpy", "geostack"] = "numpy",
) -> None:
    """Run every variant of a scenario and compare with what it expects.

    Without a scenario, every scenario in the knowledge base is run. With
    ``--backend geostack`` the steps that are linked to GeoStack code are run by
    that code (needs the ``geostack`` extra); scenarios without such steps are
    skipped.
    """
    knowledge_base = entries.load(root)
    scenarios = entries.by_part(knowledge_base, "scenario")
    chosen = [entry for entry in scenarios if scenario in (None, entry["id"])]
    surprises = 0
    for entry in chosen:
        arguments = [knowledge_base, entry]
        if backend == "geostack":
            swapped = _geostack_argument(entry["runner"])
            if swapped is None:
                logger.info(f"scenario {entry['id']}: no geostack steps, skipped")
                continue
            arguments.append(swapped)
        logger.info(f"scenario {entry['id']} ({backend})")
        for outcome in RUNNERS[entry["runner"]](*arguments):
            result = "pass" if outcome.passed else "fail"
            note = "" if outcome.as_expected else "  ← not as expected"
            verdict = f"{result} (expected {outcome.expect})"
            logger.info(f"  {outcome.variant}: {verdict}; {outcome.summary}{note}")
            surprises += not outcome.as_expected
    if surprises:
        sys.exit(1)


@app.command
def render(out: Path = DEFAULT_ROOT.parent / "pages" / "strategies") -> None:
    """Write one Markdown page per strategy, and an index, from the entries."""
    knowledge_base = entries.load(DEFAULT_ROOT)
    written = rendering.write_pages(knowledge_base, out)
    logger.info(f"{len(written)} pages under {out}")


@app.command
def reuse(root: Path = DEFAULT_ROOT) -> None:
    """Say, for each sentence, how much of what it reaches was already general."""
    knowledge_base = entries.load(root)
    for row in reusing.reuse(knowledge_base):
        logger.info(f"{row.sentence}: {row.summary}")


if __name__ == "__main__":
    app()

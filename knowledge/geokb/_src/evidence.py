"""Where the bench exercised a method, and what it found there.

The bench (jejjohnson/geobench) writes one metrics file per scenario, and one per
scenario it runs with the GeoStack backend (under ``geostack/``). A copy of each,
with the commit it came from, lives in ``knowledge/evidence/geobench/``: a mirror
of the bench's files, not an entry. An entry points at a file with an
``exercised_in`` record (the scenario, its realism and the file) and holds none of
its numbers. Whoever shows the record, selection's caveats, a strategy's page or
the Lexicon's encyclopedia, reads the numbers from the file, labelled with the
scenario and its realism.
"""

from __future__ import annotations

import ast
import json
import statistics
import subprocess
from pathlib import Path

from geokb._src import costs
from geokb._src.entries import Entry, KnowledgeBase, by_part
from geokb._src.errors import EntryError


BENCH = "jejjohnson/geobench"
METRICS = Path("results") / "metrics" / "kb"
# Rounding of a number the bench found, when it is shown: enough to tell two runs apart.
DIGITS = 4
# The rungs of realism a bench result can sit on, lowest first.
REALISM = ("referee", "independent_model", "real_truth")


def _git(checkout: Path, *arguments: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(checkout), *arguments],
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout.strip()


def copy_metrics(geobench: str | Path, out: str | Path) -> list[Path]:
    """Copy every metrics file of a geobench checkout, with its commit.

    Only files committed and unchanged at the checkout's ``HEAD`` are copied, so
    the commit a copy names holds exactly that file.

    Args:
        geobench: A geobench checkout.
        out: The folder of the copies, ``knowledge/evidence/geobench``.

    Returns:
        The copies written.

    Raises:
        EntryError: If the checkout has no metrics files, or one of them is not
            committed as it is.
    """
    geobench = Path(geobench)
    files = sorted((geobench / METRICS).rglob("*.json"))
    if not files:
        raise EntryError(f"no metrics files under {geobench / METRICS}")
    commit = _git(geobench, "rev-parse", "HEAD")
    written = []
    for path in files:
        relative = path.relative_to(geobench).as_posix()
        if _git(geobench, "status", "--porcelain", "--", relative):
            raise EntryError(f"{relative} differs from the commit {commit[:7]}")
        copy = {
            "source": {"repo": BENCH, "commit": commit, "path": relative},
            "metrics": json.loads(path.read_text()),
        }
        target = Path(out) / path.relative_to(geobench / METRICS)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(copy, indent=2) + "\n")
        written.append(target)
    return written


def load(folder: str | Path) -> dict[str, Entry]:
    """The copies under ``folder``, keyed by their path from the evidence root.

    Args:
        folder: ``knowledge/evidence``.

    Returns:
        ``{"geobench/<scenario>.json": {"source": …, "metrics": …}}``.
    """
    folder = Path(folder)
    return {
        path.relative_to(folder).as_posix(): json.loads(path.read_text())
        for path in sorted(folder.rglob("*.json"))
    }


def found(strategy: str, metrics: dict[str, float]) -> dict[str, object]:
    """What a metrics file says of one strategy, the last of the plan it ran.

    A flux run holds the baseline's relative error over seeds; a detection run its
    detection rate per source rate and its false alarms. A file that measured
    nothing of the strategy says nothing of it.

    Args:
        strategy: The strategy, the last step of the plan the bench ran.
        metrics: The metrics of one file.

    Returns:
        The numbers, rounded to ``DIGITS``, or an empty dict.

    Examples:
        >>> metrics = {
        ...     "measure.f.relative_error.min": -0.20571,
        ...     "measure.f.relative_error.max": -0.13444,
        ...     "measure.f.relative_error.count": 8.0,
        ... }
        >>> found("f", metrics)
        {'relative_error': [-0.2057, -0.1344], 'seeds': 8}
        >>> found("g", metrics)
        {}
    """
    prefix = f"measure.{strategy}."
    key = prefix + "relative_error"
    if key + ".min" in metrics:
        low = round(metrics[key + ".min"], DIGITS)
        high = round(metrics[key + ".max"], DIGITS)
        return {"relative_error": [low, high], "seeds": int(metrics[key + ".count"])}
    key = prefix + "detection_rate."
    rates = {
        int(float(name[len(key) :])): round(value, DIGITS)
        for name, value in metrics.items()
        if name.startswith(key)
    }
    if not rates:
        return {}
    empty = int(metrics[prefix + "false_alarm_scenes"])
    alarms = round(metrics[prefix + "false_alarm_rate"] * empty)
    return {
        "scenes": int(metrics[prefix + "scenes"]),
        "detection_rate": dict(sorted(rates.items())),
        "false_alarms": f"{alarms} of {empty} empty scenes",
    }


def summary(numbers: dict[str, object], units: str = "kg h⁻¹") -> str:
    """One line for what the bench found, as a caveat or a claim reads it.

    Examples:
        >>> summary({"relative_error": [-0.2057, -0.1344], "seeds": 8})
        'relative error -0.21 to -0.13 over 8 seeds'
        >>> summary({"detection_rate": {40: 0.46, 50: 0.89, 60: 1.0}})
        'sees 90% of sources from 60 kg h⁻¹'
        >>> summary({})
        'every variant as expected'
    """
    if "relative_error" in numbers:
        low, high = numbers["relative_error"]
        return f"relative error {low:.2f} to {high:.2f} over {numbers['seeds']} seeds"
    if "detection_rate" in numbers:
        for rate, detected in sorted(numbers["detection_rate"].items()):
            if detected >= 0.9:
                return f"sees 90% of sources from {rate} {units}"
        return "never sees 90% of sources in the measured range"
    return "every variant as expected"


def reading(
    pointer: Entry, strategy: str, copies: dict[str, Entry]
) -> dict[str, object] | None:
    """What the file a pointer names says of a strategy, or ``None`` without it."""
    copy = copies.get(pointer["evidence"])
    if copy is None:
        return None
    return found(strategy, copy["metrics"])


def pointers(knowledge_base: KnowledgeBase) -> list[tuple[Entry, Entry]]:
    """Every ``exercised_in`` record, with the strategy or link that holds it."""
    holders = by_part(knowledge_base, "strategy") + by_part(
        knowledge_base, "implementation"
    )
    return [
        (holder, pointer)
        for holder in holders
        for pointer in holder.get("exercised_in", [])
    ]


# A fitted constant holds only if the form describes the measurements: the largest
# ratio cost / f(n) over the sizes may be at most this many times the smallest.
MAX_SPREAD = 2.0
# What a measured criterion is read from in a cost file.
QUANTITY = {"time": "operations", "memory": "numbers"}


def fit(
    metrics: dict[str, float], strategy: str, form: str, quantity: str
) -> tuple[float, float] | None:
    """The constant c of a cost c·f(n) and the spread of the fit, from a cost file.

    c = median_k (q_k / f(n_k)) over the sizes k the bench timed, for q the
    ``quantity`` (``operations`` or ``numbers``); the spread is the largest of
    those ratios over the smallest.

    Args:
        metrics: The metrics of one cost file.
        strategy: The strategy timed.
        form: f, a cost expression in the size symbols the file records.
        quantity: ``operations`` for time, ``numbers`` for memory.

    Returns:
        (c, spread), or ``None`` if the file did not time the strategy.

    Examples:
        >>> metrics = {
        ...     "f.size0.n": 10.0, "f.size0.operations": 20.0,
        ...     "f.size1.n": 20.0, "f.size1.operations": 60.0,
        ... }
        >>> fit(metrics, "f", "n", "operations")
        (2.5, 1.5)
        >>> fit(metrics, "g", "n", "operations") is None
        True
    """
    ratios = []
    index = 0
    while f"{strategy}.size{index}.{quantity}" in metrics:
        prefix = f"{strategy}.size{index}."
        sizes = {
            name[len(prefix) :]: value
            for name, value in metrics.items()
            if name.startswith(prefix)
        }
        ratios.append(sizes[quantity] / costs.evaluate(form, sizes))
        index += 1
    if not ratios:
        return None
    return statistics.median(ratios), max(ratios) / min(ratios)


def measured_costs(knowledge_base: KnowledgeBase) -> list[tuple[Entry, str, Entry]]:
    """Every cost a strategy states as measured: (strategy, criterion, cost)."""
    return [
        (strategy, criterion, cost)
        for strategy in by_part(knowledge_base, "strategy")
        for criterion, cost in strategy.get("costs", {}).items()
        if cost.get("basis") == "measured"
    ]


def _check_measured(
    knowledge_base: KnowledgeBase, copies: dict[str, Entry]
) -> list[str]:
    """A measured cost's constant is the fit of its form to its file, which holds."""
    problems = []
    for strategy, criterion, cost in measured_costs(knowledge_base):
        name = f"{strategy['id']}: measured {criterion}"
        copy = copies.get(cost["evidence"])
        if copy is None:
            problems.append(f"{name}: no evidence file {cost['evidence']}")
            continue
        fitted = fit(copy["metrics"], strategy["id"], cost["form"], QUANTITY[criterion])
        if fitted is None:
            problems.append(f"{name}: {cost['evidence']} did not time it")
            continue
        constant, spread = fitted
        if spread > MAX_SPREAD:
            problems.append(
                f"{name}: the form {cost['form']} spreads {spread:.2f} over the "
                f"timed sizes, more than {MAX_SPREAD}"
            )
        expression = ast.parse(str(cost["expr"]), mode="eval").body
        stated = expression.left.value
        if abs(stated - constant) > 0.005 * constant:
            problems.append(
                f"{name}: states {stated:g}, and its file fits {constant:.3g}"
            )
    return problems


def check(knowledge_base: KnowledgeBase, copies: dict[str, Entry]) -> list[str]:
    """Every pointer names a file that is there, of its scenario, at a known rung.

    A pointer of a strategy names the plan it ran, and its file must hold a
    measurement of that plan's last strategy. A pointer of a code link names a file
    in which every variant behaved as expected, or the link did not run as claimed.
    A measured cost's constant must be the fit of its form to its file, and the form
    must hold there (``fit``).

    Args:
        knowledge_base: The entries.
        copies: The mirror, from ``load``.

    Returns:
        One line per pointer that is wrong.
    """
    problems = []
    for holder, pointer in pointers(knowledge_base):
        name = holder["id"]
        target = pointer.get("evidence")
        if pointer.get("realism") not in REALISM:
            problems.append(f"{name}: realism {pointer.get('realism')!r} is not a rung")
        if target not in copies:
            problems.append(f"{name}: no evidence file {target}")
            continue
        scenario = pointer.get("scenario")
        if Path(target).stem != scenario:
            problems.append(
                f"{name}: exercised in {scenario}, its evidence is {target}"
            )
            continue
        metrics = copies[target]["metrics"]
        if holder["part"] == "implementation":
            if metrics["as_expected"] != metrics["variants"]:
                problems.append(
                    f"{name}: not every variant in {target} behaved as expected"
                )
        elif not found(pointer["plan"][-1], metrics):
            problems.append(
                f"{name}: {target} holds no measurement of {pointer['plan'][-1]}"
            )
    return problems + _check_measured(knowledge_base, copies)

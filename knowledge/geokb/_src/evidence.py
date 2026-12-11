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
# A form has one or two terms, and the bench timed at least this many sizes more
# than it has terms, so that the spread still tests the form once it is fitted.
MAX_TERMS = 2
SPARE_SIZES = 2


def terms_of(form: str | list[str]) -> list[str]:
    """The terms of a measured form: a string is one term, a list one per entry.

    Examples:
        >>> terms_of("nl + nr")
        ['nl + nr']
        >>> terms_of(["1", "n**3"])
        ['1', 'n**3']
    """
    return [form] if isinstance(form, str) else list(form)


def timed_sizes(
    metrics: dict[str, float], strategy: str, quantity: str
) -> list[dict[str, float]]:
    """The sizes a cost file timed a strategy at, each with what it recorded there."""
    timed = []
    index = 0
    while f"{strategy}.size{index}.{quantity}" in metrics:
        prefix = f"{strategy}.size{index}."
        timed.append(
            {
                name[len(prefix) :]: value
                for name, value in metrics.items()
                if name.startswith(prefix)
            }
        )
        index += 1
    return timed


def _spread_at(
    shape: float, measured: list[float], first: list[float], last: list[float]
) -> list[float]:
    # r_k = q_k / (t g(n_k) + f(n_k))
    return [
        quantity / (shape * low + high)
        for quantity, low, high in zip(measured, first, last, strict=True)
    ]


def _best_shape(measured: list[float], first: list[float], last: list[float]) -> float:
    """The ratio t = c₁ / c₂ ≥ 0 under which q ≈ c₁ g + c₂ f spreads least.

    Each log ratio log q_k − log(t g_k + f_k) is monotone in t, and so is the
    difference of any two, so the largest over the smallest is least at t = 0 or
    where two ratios are equal: t = (q_j f_i − q_i f_j) / (q_i g_j − q_j g_i).
    """
    shapes = [0.0]
    for i in range(len(measured)):
        for j in range(i + 1, len(measured)):
            denominator = measured[i] * first[j] - measured[j] * first[i]
            if denominator == 0:
                continue
            shape = (measured[j] * last[i] - measured[i] * last[j]) / denominator
            if shape > 0:
                shapes.append(shape)

    def spread(shape: float) -> float:
        ratios = _spread_at(shape, measured, first, last)
        return max(ratios) / min(ratios)

    return min(shapes, key=spread)


def fit(
    metrics: dict[str, float],
    strategy: str,
    form: str | list[str],
    quantity: str,
) -> tuple[tuple[float, ...], float] | None:
    """The constants of a cost c₁ g(n) + c₂ f(n), and the spread of the fit.

    With one term f, c = median_k (q_k / f(n_k)) over the sizes k the bench timed,
    for q the ``quantity`` (``operations`` or ``numbers``), and the spread is the
    largest of those ratios over the smallest. With two terms, the ratio
    t = c₁ / c₂ is the one under which that spread is least (``_best_shape``), and
    c₂ = median_k (q_k / (t g(n_k) + f(n_k))). A term the fit does not need gets
    the constant 0.

    Args:
        metrics: The metrics of one cost file.
        strategy: The strategy timed.
        form: f, or [g, f], cost expressions in the size symbols the file records.
        quantity: ``operations`` for time, ``numbers`` for memory.

    Returns:
        (constants, spread), one constant per term, or ``None`` if the file did not
        time the strategy.

    Examples:
        >>> metrics = {
        ...     "f.size0.n": 10.0, "f.size0.operations": 20.0,
        ...     "f.size1.n": 20.0, "f.size1.operations": 60.0,
        ... }
        >>> fit(metrics, "f", "n", "operations")
        ((2.5,), 1.5)
        >>> fit(metrics, "g", "n", "operations") is None
        True

        A fixed cost of 100 and 2 per element, measured exactly:

        >>> exact = {f"h.size{k}.n": n for k, n in enumerate([10.0, 100.0, 1000.0])}
        >>> exact |= {f"h.size{k}.operations": 100 + 2 * n for k, n in enumerate(
        ...     [10.0, 100.0, 1000.0])}
        >>> fit(exact, "h", ["1", "n"], "operations")
        ((100.0, 2.0), 1.0)
    """
    terms = terms_of(form)
    timed = timed_sizes(metrics, strategy, quantity)
    if not timed:
        return None
    measured = [sizes[quantity] for sizes in timed]
    last = [costs.evaluate(terms[-1], sizes) for sizes in timed]
    first = [0.0] * len(timed)
    if len(terms) == 2:
        first = [costs.evaluate(terms[0], sizes) for sizes in timed]
    shape = _best_shape(measured, first, last) if len(terms) == 2 else 0.0
    ratios = _spread_at(shape, measured, first, last)
    # c₂ = median_k q_k / (t g_k + f_k)
    constant = statistics.median(ratios)
    spread = max(ratios) / min(ratios)
    if len(terms) == 2:
        return (shape * constant, constant), spread
    return (constant,), spread


def stated_constants(expr: str) -> list[float]:
    """The constants of a measured cost, one per term, as its ``expr`` states them.

    Examples:
        >>> stated_constants("13.6*n")
        [13.6]
        >>> stated_constants("23300 + 0.0164*(n**3)")
        [23300, 0.0164]
    """
    expression = ast.parse(str(expr), mode="eval").body
    parts = []
    while isinstance(expression, ast.BinOp) and isinstance(expression.op, ast.Add):
        parts.insert(0, expression.right)
        expression = expression.left
    parts.insert(0, expression)
    return [
        part.value if isinstance(part, ast.Constant) else part.left.value
        for part in parts
    ]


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
        quantity = QUANTITY[criterion]
        fitted = fit(copy["metrics"], strategy["id"], cost["form"], quantity)
        if fitted is None:
            problems.append(f"{name}: {cost['evidence']} did not time it")
            continue
        terms = terms_of(cost["form"])
        timed = len(timed_sizes(copy["metrics"], strategy["id"], quantity))
        if timed < len(terms) + SPARE_SIZES:
            problems.append(
                f"{name}: {len(terms)} terms need {len(terms) + SPARE_SIZES} timed "
                f"sizes, and {cost['evidence']} has {timed}"
            )
        constants, spread = fitted
        if spread > MAX_SPREAD:
            problems.append(
                f"{name}: the form {cost['form']} spreads {spread:.2f} over the "
                f"timed sizes, more than {MAX_SPREAD}"
            )
        for term, stated, constant in zip(
            terms, stated_constants(cost["expr"]), constants, strict=True
        ):
            if constant == 0:
                problems.append(f"{name}: the fit does not need the term {term}")
            elif abs(stated - constant) > 0.005 * constant:
                problems.append(
                    f"{name}: states {stated:g} for {term}, and its file fits "
                    f"{constant:.3g}"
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

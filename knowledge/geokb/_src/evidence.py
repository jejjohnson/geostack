"""Measurements the bench wrote, copied from geobench with the commit they came from.

The bench (jejjohnson/geobench) writes one metrics file per scenario, and one per
scenario it runs with the GeoStack backend (under ``geostack/``). A copy of each
lives in ``knowledge/evidence/geobench/``. A ``measured_by`` record that names it
with ``evidence`` holds the numbers the file holds, and so does the ``ran`` record
of an implementation link; nothing in such a record is typed by hand.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from geokb._src.entries import Entry, KnowledgeBase, by_part
from geokb._src.errors import EntryError


BENCH = "jejjohnson/geobench"
METRICS = Path("results") / "metrics" / "kb"
# Rounding of a measured number in an entry: enough to tell two runs apart.
DIGITS = 4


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


def measured_fields(record: Entry, metrics: dict[str, float]) -> dict[str, object]:
    """The numbers a ``measured_by`` record holds, read from its metrics file.

    The record measures the last strategy of its plan; a flux record holds the
    baseline's relative error over seeds, a detection record its detection rate
    per source rate and its false alarms.

    Args:
        record: One ``measured_by`` record.
        metrics: The metrics of the file it names.

    Returns:
        The fields and their values, rounded to ``DIGITS``.

    Raises:
        EntryError: If the file holds no measurement of that strategy.

    Examples:
        >>> metrics = {
        ...     "measure.f.relative_error.min": -0.20571,
        ...     "measure.f.relative_error.max": -0.13444,
        ...     "measure.f.relative_error.count": 8.0,
        ... }
        >>> measured_fields({"plan": ["a", "f"], "relative_error": None}, metrics)
        {'relative_error': [-0.2057, -0.1344], 'seeds': 8}
    """
    strategy = record["plan"][-1]
    prefix = f"measure.{strategy}."
    if "relative_error" in record:
        key = prefix + "relative_error"
        if key + ".min" not in metrics:
            raise EntryError(f"the evidence holds no {key}")
        low = round(metrics[key + ".min"], DIGITS)
        high = round(metrics[key + ".max"], DIGITS)
        return {"relative_error": [low, high], "seeds": int(metrics[key + ".count"])}
    if "detection_rate" in record:
        key = prefix + "detection_rate."
        rates = {
            int(float(name[len(key) :])): round(value, DIGITS)
            for name, value in metrics.items()
            if name.startswith(key)
        }
        if not rates:
            raise EntryError(f"the evidence holds no {key}*")
        empty = int(metrics[prefix + "false_alarm_scenes"])
        alarms = round(metrics[prefix + "false_alarm_rate"] * empty)
        return {
            "scenes": int(metrics[prefix + "scenes"]),
            "detection_rate": dict(sorted(rates.items())),
            "false_alarms": f"{alarms} of {empty} empty scenes",
        }
    raise EntryError(f"no measured quantity this module reads in {record}")


def ran_fields(link: Entry, metrics: dict[str, float]) -> dict[str, object]:
    """The numbers a link's ``ran`` record holds, read from its metrics file.

    Only a run that measured the link's strategy holds numbers: the relative error
    of the baseline over seeds, as a flux ``measured_by`` record does.

    Args:
        link: One implementation link with a ``ran`` record.
        metrics: The metrics of the file it names.

    Returns:
        The fields and their values, rounded to ``DIGITS``; empty for a run that
        measured nothing.
    """
    ran = link["ran"]
    if "relative_error" not in ran:
        return {}
    return measured_fields({"plan": [link["strategy"]], **ran}, metrics)


def _check_run(link: Entry, found: dict[str, Entry]) -> list[str]:
    ran = link["ran"]
    name = ran["evidence"]
    if name not in found:
        return [f"{link['id']}: no evidence file {name}"]
    metrics = found[name]["metrics"]
    if Path(name).stem != ran["scenario"]:
        return [f"{link['id']}: ran {ran['scenario']}, its evidence is {name}"]
    if metrics["as_expected"] != metrics["variants"]:
        return [f"{link['id']}: not every variant in {name} behaved as expected"]
    try:
        expected = ran_fields(link, metrics)
    except EntryError as error:
        return [f"{link['id']}: {error}"]
    return [
        f"{link['id']}: {field} is {ran.get(field)!r}, the evidence says {value!r}"
        for field, value in expected.items()
        if ran.get(field) != value
    ]


def check(knowledge_base: KnowledgeBase, found: dict[str, Entry]) -> list[str]:
    """Every record that names evidence holds what its file holds.

    A ``measured_by`` record holds the numbers its file holds. A ``ran`` record
    names the file of the scenario it ran, in which every variant behaved as
    expected, and holds the numbers it measured.

    Args:
        knowledge_base: The entries.
        found: The copies, from ``load``.

    Returns:
        One line per record that names a missing file or disagrees with it.
    """
    problems = []
    for link in by_part(knowledge_base, "implementation"):
        if "evidence" in link.get("ran", {}):
            problems += _check_run(link, found)
    for strategy in by_part(knowledge_base, "strategy"):
        for record in strategy.get("measured_by", []):
            name = record.get("evidence")
            if name is None:
                continue
            if name not in found:
                problems.append(f"{strategy['id']}: no evidence file {name}")
                continue
            try:
                expected = measured_fields(record, found[name]["metrics"])
            except EntryError as error:
                problems.append(f"{strategy['id']}: {error}")
                continue
            for field, value in expected.items():
                if record.get(field) != value:
                    problems.append(
                        f"{strategy['id']}: {field} is {record.get(field)!r}, "
                        f"the evidence says {value!r}"
                    )
    return problems


def _flow(value: object) -> str:
    if isinstance(value, dict):
        return (
            "{"
            + ", ".join(f"{key}: {_flow(item)}" for key, item in value.items())
            + "}"
        )
    if isinstance(value, list):
        return "[" + ", ".join(_flow(item) for item in value) + "]"
    if isinstance(value, str):
        return json.dumps(value)
    return repr(value)


def fill(
    path: str | Path,
    strategy: str,
    fields: dict[str, object],
    record: str = "measured_by",
) -> None:
    """Write measured numbers into one strategy's record, keeping the file's text.

    Each field is a line ``      <field>: <value>`` of the strategy's single
    ``measured_by`` record, or ``    <field>: <value>`` of an implementation
    link's ``ran`` record, which must exist; nothing else in the file changes.

    Args:
        path: The YAML file that holds the strategy or the link.
        strategy: Its id.
        fields: From ``measured_fields`` or ``ran_fields``.
        record: ``measured_by``, or ``ran`` for a link.

    Raises:
        EntryError: If the strategy is not in the file, has more than one record,
            or its record lacks one of the fields.
    """
    path = Path(path)
    blocks = re.split(r"\n(?=- id: )", path.read_text())
    for index, block in enumerate(blocks):
        if not block.startswith(f"- id: {strategy}\n"):
            continue
        indent = " " * 6 if record == "measured_by" else " " * 4
        start = "\n    - scenario: " if record == "measured_by" else "\n  ran:\n"
        if block.count(start) != 1:
            raise EntryError(f"{strategy}: fill handles one {record} record")
        for field, value in fields.items():
            line = re.compile(rf"^{indent}{field}: .*$", re.MULTILINE)
            if len(line.findall(block)) != 1:
                raise EntryError(f"{strategy}: its record has no line for {field}")
            replacement = f"{indent}{field}: {_flow(value)}"
            block = line.sub(lambda _, text=replacement: text, block)
        blocks[index] = block
        path.write_text("\n".join(blocks))
        return
    raise EntryError(f"{strategy} is not in {path}")

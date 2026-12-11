"""Pages for people, written from the entries: one Markdown page per strategy.

A page holds nothing that is not in the knowledge base. Its text is the entry's
own fields, the entries it points to, the entries that point to it, what
selection decides for it in each sentence, and what the bench found where an
entry points at a run, read from the mirror of the bench's metrics. Editing a
page by hand is never right: edit the entry and render again.
"""

from __future__ import annotations

import re
from pathlib import Path

from geokb._src import evidence, selection
from geokb._src.entries import (
    Entry,
    KnowledgeBase,
    by_part,
    core_verb,
    flatten,
    statements,
)


# The criteria a strategy page lists, in this order, when the strategy declares them.
CRITERIA = ("time", "memory", "accuracy", "storage", "io", "latency", "human_effort")


def _sentences(text: str) -> str:
    """One sentence per line, the house rule for Markdown."""
    joined = " ".join(str(text).split())
    return re.sub(r"(?<=[.!?]) (?=[A-Z])", "\n", joined)


def _table(header: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + " --- |" * len(header)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def _link(name: str) -> str:
    return f"[`{name}`]({name}.md)"


def _dims(spec: Entry) -> str:
    dims = spec.get("dims", [])
    return "(" + ", ".join(dims) + ")" if dims else "scalar"


def _contract(strategy: Entry) -> str:
    rows = []
    for role, key in (("input", "inputs"), ("output", "outputs")):
        for name, spec in strategy["contract"].get(key, {}).items():
            rows.append([role, f"`{name}`", _dims(spec), f"`{spec['units']}`"])
    return _table(["", "Name", "Shape", "Units"], rows)


def _steps(knowledge_base: KnowledgeBase, strategy: Entry) -> str:
    rows = []
    for position, name in enumerate(strategy["steps"], start=1):
        step = knowledge_base.get(name)
        if step is None:
            # a plain label: the step is named and has no entry of its own
            rows.append([str(position), f"`{name}`", "", "No entry yet."])
            continue
        summary = " ".join(str(step.get("summary", "")).split())
        rows.append([str(position), _link(name), f"`{step['verb']}`", summary])
    return _table(["", "Step", "Verb", "What it does"], rows)


def _moods(strategy: Entry) -> str:
    rows = []
    for mood in strategy["satisfies"]:
        needs = ", ".join(
            f"`{key}` = {value}" for key, value in mood.get("preconditions", {}).items()
        )
        rows.append(
            [f"`{mood['question']}`", f"`{mood['requirement']}`", needs or "none"]
        )
    return _table(["Question", "Requirement", "Needs the sentence to declare"], rows)


def _costs(strategy: Entry) -> str:
    rows = []
    for criterion in CRITERIA:
        cost = strategy["costs"].get(criterion)
        if cost is None:
            continue
        basis = str(cost.get("basis", "")).replace("_", " ")
        # where a grounded number comes from, so a reader can check it
        if cost.get("basis") == "measured":
            basis = f"measured, `{cost['notation']}` notation, in `{cost['evidence']}`"
        elif cost.get("basis") in ("cited", "derived"):
            basis = f"{basis}: {cost.get('source') or cost.get('derivation')}"
        rows.append([criterion, f"`{cost['expr']}`", basis])
    return _table(["Criterion", "Declared", "Basis"], rows)


def _detection_rates(scenario: str, numbers: dict[str, object]) -> str:
    rates = numbers["detection_rate"]
    header = ["Source rate (kg h⁻¹)", *[str(rate) for rate in rates]]
    shares = [f"{share:.0%}" for share in rates.values()]
    table = _table(header, [["Scenes detected", *shares]])
    note = (
        f"On `{scenario}`, {numbers['scenes']} scenes per rate; "
        f"false alarms in {numbers['false_alarms']}."
    )
    return table + "\n\n" + note


def _exercised(strategy: Entry, bench: dict[str, Entry]) -> list[str]:
    """Where the bench ran the strategy and what it found, read from the mirror."""
    rows, curves = [], []
    for pointer in strategy["exercised_in"]:
        numbers = evidence.reading(pointer, strategy["id"], bench)
        found = "file not copied here" if numbers is None else evidence.summary(numbers)
        plan = " → ".join(pointer["plan"])
        rows.append(
            [
                f"`{pointer['scenario']}`",
                pointer["realism"].replace("_", " "),
                plan,
                found,
                f"`evidence/{pointer['evidence']}`",
            ]
        )
        if numbers and "detection_rate" in numbers:
            curves.append(_detection_rates(pointer["scenario"], numbers))
    header = ["Scenario", "Realism", "Plan", "What the bench found", "Evidence"]
    lines = [
        "## Where the bench exercised it",
        "",
        "Caveats, not costs: selection ranks plans on the declared numbers above, "
        "and each finding holds for the world its scenario built.",
        "",
        _table(header, rows),
        "",
    ]
    for curve in curves:
        lines += [curve, ""]
    return lines


def _uses(knowledge_base: KnowledgeBase, name: str) -> list[str]:
    """One line per sentence that can reach the strategy, with selection's decision."""
    lines = []
    for sentence in by_part(knowledge_base, "sentence"):
        verdicts, plans = selection.select_sentence(knowledge_base, sentence)
        feasible = [plan for plan in plans if plan.feasible]
        best = feasible[0] if feasible else None
        for parse in sentence["parses"]:
            if parse["status"] != "accepted":
                continue
            for clause, _ in flatten(parse):
                found = [
                    verdict
                    for verdict in verdicts[parse["id"]][clause]
                    if verdict.strategy == name
                ]
                if not found:
                    continue
                verdict = found[0]
                line = (
                    f"- `{sentence['id']}`, clause `{clause}`: "
                    f"{verdict.verdict.replace('_', ' ')}"
                )
                if verdict.reason:
                    line += f" ({verdict.reason})"
                line += "."
                with_it = [plan for plan in plans if name in plan.strategies]
                if with_it and best is not None and name in best.strategies:
                    line += " It is in the plan selection chose."
                elif with_it and any(plan.feasible for plan in with_it):
                    line += " A feasible plan uses it, but a faster one was chosen."
                elif with_it:
                    line += f" No plan with it is feasible: {with_it[0].reason}."
                line += _elsewhere(knowledge_base, sentence, name)
                lines.append(line)
    return lines


def _elsewhere(knowledge_base: KnowledgeBase, sentence: Entry, name: str) -> str:
    """A clause naming the other platforms a sentence is asked on where the
    strategy's place in the chosen plan changes."""
    found = selection.select_on_platforms(knowledge_base, sentence)
    chosen = {}
    for platform, (_, plans) in found.items():
        feasible = [plan for plan in plans if plan.feasible]
        chosen[platform] = bool(feasible) and name in feasible[0].strategies
    own = chosen.pop(sentence["platform"])
    differ = [platform for platform, used in chosen.items() if used != own]
    text = ""
    for platform in differ:
        state = "is" if chosen[platform] else "is not"
        text += f" On `{platform}` it {state} in the plan selection chose."
    return text


def _implementations(knowledge_base: KnowledgeBase, name: str) -> list[str]:
    blocks = []
    for link in by_part(knowledge_base, "implementation"):
        if link.get("strategy") != name:
            continue
        if link["status"] == "not_found":
            searched = _sentences(link["searched"])
            blocks.append("Searched for and not found.\nSearched: " + searched)
            continue
        header = f"**{link['repo']}** ({link['stack_layer']}), {link['status']}"
        lines = [header + "."]
        base = f"https://github.com/{link['repo']}/blob/{link['commit']}"
        for symbol in link.get("symbols", []):
            url = f"{base}/{symbol['path']}#L{symbol['line']}"
            lines.append(f"- [`{symbol['name']}`]({url}) in `{symbol['path']}`")
        for pointer in link.get("exercised_in", []):
            lines.append("")
            lines.append(
                f"Run by the bench on `{pointer['scenario']}` "
                f"({pointer['realism'].replace('_', ' ')} rung), calling "
                f"{pointer['called']}; what it found is in "
                f"`evidence/{pointer['evidence']}`."
            )
        if link.get("differs"):
            lines.append("")
            lines.append("How the code differs from this entry:")
            lines.append(_sentences(link["differs"]))
        blocks.append("\n".join(lines))
    return blocks


def strategy_page(
    knowledge_base: KnowledgeBase, name: str, bench: dict[str, Entry] | None = None
) -> str:
    """Markdown page of one strategy.

    Args:
        knowledge_base: All entries.
        name: Id of the strategy.
        bench: The mirror of the bench's metrics, from ``evidence.load``; what a
            pointer's file holds is shown only when its copy is here.

    Returns:
        The page, ending in a newline.

    Raises:
        KeyError: If there is no entry of that name.
        ValueError: If the entry is not a strategy.
    """
    strategy = knowledge_base[name]
    if strategy["part"] != "strategy":
        raise ValueError(f"{name} is a {strategy['part']}, not a strategy")
    verb = strategy["verb"]
    core = core_verb(knowledge_base, verb)
    verb_text = f"`{verb}`" if core == verb else f"`{verb}`, a kind of `{core}`"
    parts = [f"# {name}", ""]
    if strategy.get("aliases"):
        parts += ["Also called: " + ", ".join(strategy["aliases"]) + ".", ""]
    if strategy.get("courses"):
        taught = ", ".join(
            f"{course['name'].replace('_', ' ')} (chapter {course['chapter']})"
            for course in strategy["courses"]
        )
        parts += [f"Taught in: {taught}.", ""]
    if strategy.get("status") == "seed":
        parts += ["A seed: a course teaches it, and no sentence uses it yet.", ""]
    if strategy.get("scales"):
        scales = ", ".join(scale.replace("_", " ") for scale in strategy["scales"])
        parts += [f"Lives: {scales}.", ""]
    parts += [
        f"Verb: {verb_text}.",
        f"Rung: {strategy['rung']}.",
        f"Layer: {strategy['layer']}.",
        "",
        _sentences(strategy["summary"]),
        "",
    ]
    if strategy.get("hides"):
        parts += ["## What the name hides", "", _sentences(strategy["hides"]), ""]
    if strategy.get("steps"):
        connective = strategy.get("connective", "then")
        parts += [
            "## Steps",
            "",
            f"The name stands for these steps, joined by `{connective}`.",
            "",
            _steps(knowledge_base, strategy),
            "",
        ]
    if strategy.get("math"):
        parts += ["## In maths", "", "```text", strategy["math"], "```", ""]
    parts += ["## Contract", ""]
    if strategy.get("contract"):
        parts += [_contract(strategy), ""]
    else:
        parts += ["Not written yet: the entry names the step and nothing more.", ""]
    settings = strategy.get("settings") or {}
    if settings:
        listed = ", ".join(f"`{key}` = `{value}`" for key, value in settings.items())
        parts += [f"Settings: {listed}.", ""]
    if strategy.get("satisfies"):
        parts += ["## What it can answer", "", _moods(strategy), ""]
    else:
        parts += [
            "## What it can answer",
            "",
            "Nothing on its own: it is a step inside other methods.",
            "",
        ]
    if strategy.get("costs"):
        parts += ["## Costs", "", _costs(strategy), ""]
    if strategy.get("exercised_in"):
        parts += _exercised(strategy, bench or {})
    inside = [
        other["id"]
        for other in by_part(knowledge_base, "strategy")
        if name in other.get("steps", [])
    ]
    uses = _uses(knowledge_base, name)
    if inside or uses:
        parts += ["## Where it is used", ""]
    if inside:
        parts += ["A step of " + ", ".join(_link(other) for other in inside) + ".", ""]
    if uses:
        parts += [*uses, ""]
    implementations = _implementations(knowledge_base, name)
    if implementations:
        parts += ["## In GeoStack", ""]
        for block in implementations:
            parts += [block, ""]
    notations = strategy.get("notations") or {}
    if notations:
        parts += ["## Other notations", ""]
        for language, code in notations.items():
            parts += [f"```{language}", *code_lines(language, code), "```", ""]
    if strategy.get("requires"):
        parts += ["## Principles it rests on", ""]
        for principle in strategy["requires"]:
            statement = knowledge_base[principle]["statement"]
            parts.append(f"- `{principle}`: {statement}")
        parts.append("")
    if strategy.get("sources"):
        parts += ["## Sources", ""]
        parts += [f"- {source}" for source in strategy["sources"]]
        parts.append("")
    return "\n".join(parts).rstrip("\n") + "\n"


FRAGMENT_NOTE = (
    "<!-- Generated by `python -m geokb fragment`. Edit the entries, not this file. -->"
)


# Languages whose statements end in a semicolon of their own.
ONE_LINE = ("sql", "sql_rollup")


def code_lines(language: str, code: object) -> list[str]:
    """A notation as the lines to show: one equation, or one statement, per line."""
    if isinstance(code, list):
        return [str(line) for line in code]
    if language in ONE_LINE:
        return [str(code).rstrip()]
    return statements(str(code))


def _equations(strategy: Entry, indent: str = "") -> list[str]:
    """The strategy's TeX notation, one display equation per item."""
    lines: list[str] = []
    for equation in strategy.get("notations", {}).get("tex", []):
        lines += [f"{indent}$$", f"{indent}{equation}", f"{indent}$$", ""]
    return lines


def _code_items(knowledge_base: KnowledgeBase, name: str) -> list[str]:
    """Paragraphs for each link from a strategy to code, led by the bold name."""
    items = []
    for link in by_part(knowledge_base, "implementation"):
        if link.get("strategy") != name:
            continue
        if link["status"] == "not_found":
            items += [f"**`{name}`**: searched for in the stack, and not found.", ""]
            continue
        base = f"https://github.com/{link['repo']}/blob/{link['commit']}"
        names = ", ".join(
            f"[`{symbol['name']}`]({base}/{symbol['path']}#L{symbol['line']})"
            for symbol in link.get("symbols", [])
        )
        library = link["repo"].rpartition("/")[2]
        items += [f"**`{name}`**, {link['status']} in {library}: {names}.", ""]
        differs = " ".join(str(link.get("differs", "")).split())
        if differs:
            items += [f"How the code differs: {differs}", ""]
    return items


def strategy_fragment(knowledge_base: KnowledgeBase, name: str) -> str:
    """A MyST fragment of one strategy, for a course page to include.

    It holds what a chapter should not keep by hand: what the name stands for and
    hides, its steps with their maths, and where the stack implements each.
    Equations come from the ``tex`` notation, written with the site's macros.

    Args:
        knowledge_base: All entries.
        name: Id of the strategy.

    Returns:
        The fragment, ending in a newline.

    Raises:
        KeyError: If there is no entry of that name.
        ValueError: If the entry is not a strategy.
    """
    strategy = knowledge_base[name]
    if strategy["part"] != "strategy":
        raise ValueError(f"{name} is a {strategy['part']}, not a strategy")
    core = core_verb(knowledge_base, strategy["verb"])
    verb = f"`{strategy['verb']}`"
    if core != strategy["verb"]:
        verb += f", a kind of {core}"
    members = [knowledge_base[step] for step in strategy.get("steps", [])]
    lines = [
        FRAGMENT_NOTE,
        "",
        f"**`{name}`** · verb {verb} · {strategy['rung']} · {strategy['layer']} layer",
        "",
        _sentences(strategy["summary"]),
        "",
    ]
    hidden = [strategy, *members]
    if any("hides" in entry for entry in hidden):
        lines += ["**What the names hide**", ""]
        for entry in hidden:
            if "hides" in entry:
                text = " ".join(str(entry["hides"]).split())
                lines += [f"**`{entry['id']}`.** {text}", ""]
    if members:
        joined = strategy.get("connective", "then")
        lines += [f"**Its steps, joined by `{joined}`**", ""]
        for number, step in enumerate(members, start=1):
            summary = " ".join(str(step.get("summary", "")).split())
            lead = f"**{number}. `{step['id']}`** (`{step['verb']}`)."
            lines += [f"{lead} {summary}", ""]
            lines += _equations(step)
    else:
        lines += _equations(strategy)
    code = [
        item for entry in hidden for item in _code_items(knowledge_base, entry["id"])
    ]
    if code:
        lines += ["**Where the stack implements it**", "", *code]
    return "\n".join(lines).rstrip("\n") + "\n"


def write_fragment(knowledge_base: KnowledgeBase, name: str, directory: Path) -> Path:
    """Write one strategy's fragment as ``<name>.md``, through a temporary file."""
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{name}.md"
    temporary = path.with_suffix(".md.tmp")
    temporary.write_text(strategy_fragment(knowledge_base, name), encoding="utf-8")
    temporary.replace(path)
    return path


def index_page(knowledge_base: KnowledgeBase) -> str:
    """Markdown index of every strategy page, grouped by core verb."""
    groups: dict[str, list[Entry]] = {}
    for strategy in by_part(knowledge_base, "strategy"):
        core = core_verb(knowledge_base, strategy["verb"])
        groups.setdefault(core, []).append(strategy)
    parts = [
        "# Strategies",
        "",
        "Every page here is written from the entries by `python -m geokb render`.",
        "",
    ]
    for core in sorted(groups):
        parts += [f"## {core}", ""]
        rows = []
        for strategy in sorted(groups[core], key=lambda entry: entry["id"]):
            summary = " ".join(str(strategy.get("summary", "")).split())
            rows.append([_link(strategy["id"]), strategy["rung"], summary])
        parts += [_table(["Strategy", "Rung", "What it does"], rows), ""]
    return "\n".join(parts).rstrip("\n") + "\n"


def pages(
    knowledge_base: KnowledgeBase, bench: dict[str, Entry] | None = None
) -> dict[str, str]:
    """Every page by file name: one per strategy, and the index as ``README.md``."""
    out = {"README.md": index_page(knowledge_base)}
    for strategy in by_part(knowledge_base, "strategy"):
        name = strategy["id"]
        out[f"{name}.md"] = strategy_page(knowledge_base, name, bench)
    return out


def write_pages(
    knowledge_base: KnowledgeBase,
    directory: Path,
    bench: dict[str, Entry] | None = None,
) -> list[Path]:
    """Write every page under ``directory``, each through a temporary file.

    Returns:
        The paths written.
    """
    directory.mkdir(parents=True, exist_ok=True)
    written = []
    for file_name, text in pages(knowledge_base, bench).items():
        path = directory / file_name
        temporary = path.with_suffix(".md.tmp")
        temporary.write_text(text, encoding="utf-8")
        temporary.replace(path)
        written.append(path)
    return written

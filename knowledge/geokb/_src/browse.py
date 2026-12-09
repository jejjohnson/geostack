"""One page to browse the knowledge base and see how far it has come."""

from __future__ import annotations

import dataclasses
import json
import re
from pathlib import Path
from typing import Any

from geokb._src import selection
from geokb._src.entries import (
    Entry,
    KnowledgeBase,
    application,
    by_part,
    core_verb,
    flatten,
)
from geokb._src.render import code_lines
from geokb._src.validate import bound_strategies, references


TEMPLATE = Path(__file__).with_name("browser.html")
DATA_MARK = "/*DATA*/"
# The parts a reader meets as plain vocabulary, in the order the page lists them.
WORDS = ("verb", "noun", "property", "concept", "answer", "axis", "connective")
INCLUDE = re.compile(r"\{include\}\s+shared/kb/([a-z0-9_]+)\.md")
SHORT_TITLE = re.compile(r'^short_title:\s*"?(.*?)"?\s*$', re.MULTILINE)


def _text(entry: Entry) -> str:
    """The one line that says what an entry is, whatever its part calls it."""
    for key in ("summary", "intent", "statement", "text"):
        if entry.get(key):
            return " ".join(str(entry[key]).split())
    return ""


def _plain(value: Any) -> Any:
    """A value as JSON can hold it, with the whitespace of folded text collapsed."""
    if isinstance(value, str):
        return " ".join(value.split())
    if isinstance(value, dict):
        return {str(key): _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return value


def _links(knowledge_base: KnowledgeBase, name: str) -> list[dict[str, Any]]:
    """The code links of one strategy, each symbol with its address."""
    links = []
    for link in by_part(knowledge_base, "implementation"):
        if link.get("strategy") != name:
            continue
        item: dict[str, Any] = {"id": link["id"], "status": link["status"]}
        if "repo" in link:
            base = f"https://github.com/{link['repo']}/blob/{link['commit']}"
            item["library"] = link["repo"].rpartition("/")[2]
            item["symbols"] = [
                {
                    "name": symbol["name"],
                    "url": f"{base}/{symbol['path']}#L{symbol['line']}",
                }
                for symbol in link.get("symbols", [])
            ]
        for key in ("differs", "searched", "ran", "stack_layer"):
            if key in link:
                item[key] = _plain(link[key])
        links.append(item)
    return links


def taught_in(docs: Path) -> dict[str, list[dict[str, str]]]:
    """Which course pages include the generated block of which strategy.

    Args:
        docs: The ``docs/courses`` directory; a missing one teaches nothing.

    Returns:
        For each strategy id, the pages that include its block, as file stem and
        short title.
    """
    taught: dict[str, list[dict[str, str]]] = {}
    if not docs.is_dir():
        return taught
    for page in sorted(docs.glob("*.md")):
        source = page.read_text(encoding="utf-8")
        title = SHORT_TITLE.search(source)
        chapter = {"page": page.stem, "title": title.group(1) if title else page.stem}
        for name in INCLUDE.findall(source):
            taught.setdefault(name, []).append(chapter)
    return taught


def _sentence(knowledge_base: KnowledgeBase, sentence: Entry) -> dict[str, Any]:
    """A sentence with its parses, the verdict on every method, and its plans."""
    verdicts, plans = selection.select_sentence(knowledge_base, sentence, "measured")
    parses = []
    for parse in sentence["parses"]:
        judged = verdicts.get(parse["id"], {})
        clauses = [
            {
                "id": clause,
                "repeat": repeat,
                "verdicts": [
                    {
                        "strategy": verdict.strategy,
                        "verdict": verdict.verdict,
                        "reason": verdict.reason,
                    }
                    for verdict in judged.get(clause, [])
                ],
            }
            for clause, repeat in flatten(parse)
        ]
        parses.append(
            {
                "id": parse["id"],
                "status": parse.get("status", ""),
                "clauses": clauses,
                "plans": [
                    dataclasses.asdict(plan)
                    for plan in plans
                    if plan.parse == parse["id"]
                ],
            }
        )
    return {"parses": parses}


def _share(entries: list[Entry], test) -> dict[str, Any]:
    """How many entries pass a test, and which do not."""
    missing = sorted(entry["id"] for entry in entries if not test(entry))
    return {"have": len(entries) - len(missing), "of": len(entries), "missing": missing}


def progress(knowledge_base: KnowledgeBase, taught: dict[str, Any]) -> dict[str, Any]:
    """Counts and coverage of the knowledge base, with what is missing by name.

    Args:
        knowledge_base: All entries.
        taught: The result of :func:`taught_in`.

    Returns:
        ``counts`` by part and layer, ``coverage`` of the strategies (one record per
        thing a strategy can carry), ``links`` by status and by library, the
        ``applications`` with their sentences, the number of ``seeds`` and the
        strategies per ``courses``.

    Examples:
        >>> strategy = {"id": "a", "part": "strategy", "layer": "general", "hides": "x"}
        >>> record = progress({"a": strategy}, {})
        >>> record["coverage"][0]["label"], record["coverage"][0]["have"]
        ('Say what the name hides', 1)
    """
    counts: dict[str, dict[str, int]] = {}
    for entry in knowledge_base.values():
        row = counts.setdefault(entry["part"], {})
        row[entry["layer"]] = row.get(entry["layer"], 0) + 1
    strategies = by_part(knowledge_base, "strategy")
    links = by_part(knowledge_base, "implementation")
    linked = {link["strategy"]: link["status"] for link in links}
    found = {link["strategy"] for link in links if link["status"] != "not_found"}
    used = bound_strategies(knowledge_base)
    # A run counts when the bench wrote it down: a record that names its evidence.
    run = {
        link["strategy"]
        for link in links
        if link["status"] == "run" and link.get("ran", {}).get("evidence")
    }
    tests = [
        ("Say what the name hides", lambda entry: bool(entry.get("hides"))),
        ("Have an equation to show", lambda entry: "tex" in entry.get("notations", {})),
        (
            "Have a line of code",
            lambda entry: bool(set(entry.get("notations", {})) - {"tex"}),
        ),
        ("Were looked for in the stack", lambda entry: entry["id"] in linked),
        ("Are linked to code in the stack", lambda entry: entry["id"] in found),
        ("Were run through that code", lambda entry: entry["id"] in run),
        (
            "Have a measured result",
            lambda entry: any("evidence" in r for r in entry.get("measured_by", [])),
        ),
        ("Are used by a sentence", lambda entry: entry["id"] in used),
        ("Are taught in a built chapter", lambda entry: entry["id"] in taught),
    ]
    coverage = [{"label": label, **_share(strategies, test)} for label, test in tests]
    status: dict[str, int] = {}
    library: dict[str, int] = {}
    for link in links:
        status[link["status"]] = status.get(link["status"], 0) + 1
        name = link.get("repo", "nowhere").rpartition("/")[2]
        library[name] = library.get(name, 0) + 1
    applications: dict[str, list[str]] = {}
    for sentence in by_part(knowledge_base, "sentence"):
        applications.setdefault(application(sentence) or "general", []).append(
            sentence["id"]
        )
    courses: dict[str, int] = {}
    for strategy in strategies:
        names = {course["name"] for course in strategy.get("courses", [])}
        for name in names or {"none yet"}:
            courses[name] = courses.get(name, 0) + 1
    seeds = sum(1 for strategy in strategies if strategy.get("status") == "seed")
    return {
        "entries": len(knowledge_base),
        "seeds": seeds,
        "courses": courses,
        "counts": counts,
        "coverage": coverage,
        "links": {"status": status, "library": library},
        "applications": applications,
    }


def browser_data(knowledge_base: KnowledgeBase, docs: Path) -> dict[str, Any]:
    """Everything the page shows, as one JSON-ready record.

    Args:
        knowledge_base: All entries.
        docs: The ``docs/courses`` directory, read for which chapters teach what.

    Returns:
        ``entries`` keyed by id (each with its fields, its one-line ``text``, its
        ``application``, the ids it points at and the ids that point at it) and
        ``progress``.
    """
    taught = taught_in(docs)
    # a block shows the steps of its strategy too, so a chapter teaches those as well
    for name, chapters in list(taught.items()):
        for step in knowledge_base.get(name, {}).get("steps", []):
            known = taught.setdefault(step, [])
            known += [chapter for chapter in chapters if chapter not in known]
    pointed: dict[str, list[str]] = {}
    for entry in knowledge_base.values():
        for name in references(entry):
            if name in knowledge_base and name != entry["id"]:
                pointed.setdefault(name, []).append(entry["id"])
    records: dict[str, Any] = {}
    for name in sorted(knowledge_base):
        entry = knowledge_base[name]
        record = {key: _plain(value) for key, value in entry.items() if key != "_file"}
        record["file"] = entry["_file"]
        record["text"] = _text(entry)
        record["application"] = application(entry)
        record["points_at"] = sorted(
            {name_ for name_ in references(entry) if name_ in knowledge_base}
        )
        record["pointed_at_by"] = sorted(set(pointed.get(name, [])))
        if entry["part"] == "strategy":
            # code is shown one statement per line; equations stay a list
            record["notations"] = {
                language: code if language == "tex" else code_lines(language, code)
                for language, code in entry.get("notations", {}).items()
            }
            record["core_verb"] = core_verb(knowledge_base, entry["verb"])
            record["links"] = _links(knowledge_base, name)
            record["taught_in"] = taught.get(name, [])
        if entry["part"] == "sentence":
            record.update(_sentence(knowledge_base, entry))
        records[name] = record
    return {"entries": records, "progress": progress(knowledge_base, taught)}


def browser_page(knowledge_base: KnowledgeBase, docs: Path) -> str:
    """The page: the template with the data written into it.

    Args:
        knowledge_base: All entries.
        docs: The ``docs/courses`` directory.

    Returns:
        One self-contained HTML document.
    """
    data = json.dumps(browser_data(knowledge_base, docs), ensure_ascii=False)
    # "</" inside a script element would end it early
    data = data.replace("</", "<\\/")
    template = TEMPLATE.read_text(encoding="utf-8")
    return template.replace(DATA_MARK, data, 1)


def write_browser(knowledge_base: KnowledgeBase, docs: Path, path: Path) -> Path:
    """Write the page, through a temporary file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(browser_page(knowledge_base, docs), encoding="utf-8")
    temporary.replace(path)
    return path

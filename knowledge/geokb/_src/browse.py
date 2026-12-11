"""The Lexicon: one page that shows the knowledge base as its four books.

The dictionary (every word and method), the encyclopedia (every claim about a
method, with its source), the grammar (how words combine, and what the
literature exercises) and the literature (the sentences, with their parses),
with one progress board per book.
"""

from __future__ import annotations

import dataclasses
import json
import re
from pathlib import Path
from typing import Any

from geokb._src import evidence, selection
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


TEMPLATE = Path(__file__).with_name("lexicon.html")
DATA_MARK = "/*DATA*/"
# The parts a reader meets as plain vocabulary, in the order the page lists them.
WORDS = ("verb", "noun", "property", "question", "connective", "criterion", "principle")
INCLUDE = re.compile(r"\{include\}\s+shared/kb/([a-z0-9_]+)\.md")
SHORT_TITLE = re.compile(r'^short_title:\s*"?(.*?)"?\s*$', re.MULTILINE)
# The parts of speech: how concepts combine, as the grammar view introduces them.
PARTS = {
    "verb": "what is done: the action a clause performs",
    "noun": "what is computed on: data, with its parts",
    "property": "a condition that holds of data, which a method may need",
    "clause": "one verb with its nouns: what it acts on and what it produces",
    "connective": "how clauses join: one after another, or once per element",
    "question": "the kind of reply a sentence asks for: yes or no, how many, how much",
}
# The other parts are not grammar; each belongs with the book named here.
NOT_GRAMMAR = {
    "criterion": ("encyclopedia", "what a method is judged on: time, memory, accuracy"),
    "principle": ("encyclopedia", "a statement true of the world that explains why"),
    "platform": ("literature", "where a sentence is asked: memory, speed, notations"),
}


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
        for key in ("differs", "searched", "exercised_in", "stack_layer"):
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


def _sentence(
    knowledge_base: KnowledgeBase, sentence: Entry, bench: dict[str, Entry]
) -> dict[str, Any]:
    """A sentence with its parses, the verdict on every method, and its plans."""
    verdicts, plans = selection.select_sentence(knowledge_base, sentence, bench)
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


def attestations(knowledge_base: KnowledgeBase) -> dict[str, list[str]]:
    """The sentences that use each strategy: the literature that attests it.

    A sentence uses a strategy when one of its clauses binds it, or binds a
    strategy that has it as a step.

    Args:
        knowledge_base: All entries.

    Returns:
        For each strategy id a sentence uses, the ids of those sentences.

    Examples:
        >>> sentence = {"id": "s", "part": "sentence", "parses": [{"clauses": ["c"]}]}
        >>> clause = {"id": "c", "part": "clause", "bindings": {"a": {}}}
        >>> method = {"id": "a", "part": "strategy", "steps": ["b"]}
        >>> step = {"id": "b", "part": "strategy"}
        >>> attestations({"s": sentence, "c": clause, "a": method, "b": step})
        {'a': ['s'], 'b': ['s']}
    """
    found: dict[str, list[str]] = {}
    for sentence in by_part(knowledge_base, "sentence"):
        pending = [
            name
            for parse in sentence["parses"]
            for clause, _ in flatten(parse)
            for name in knowledge_base.get(clause, {}).get("bindings", {})
        ]
        seen: set[str] = set()
        while pending:
            name = pending.pop()
            if name in seen:
                continue
            seen.add(name)
            pending += knowledge_base.get(name, {}).get("steps", [])
        for name in sorted(seen):
            found.setdefault(name, []).append(sentence["id"])
    return found


def grammar(knowledge_base: KnowledgeBase) -> dict[str, Any]:
    """How the words combine, and which of them the literature exercises.

    Args:
        knowledge_base: All entries.

    Returns:
        ``parts`` (each part of speech with what it is and how many entries it
        has), ``other_parts`` (the parts that are not grammar, with their
        book), ``verbs`` (the verb tree: each verb with the verbs it narrows to,
        the strategies that carry it out, and the nouns its clauses take and
        give), ``properties`` (each with the strategies whose preconditions
        need it and the sentences that declare it) and ``exercised`` (one bar
        per kind of word: how many some sentence uses).
    """
    sentences = by_part(knowledge_base, "sentence")
    clauses_used = {
        clause
        for sentence in sentences
        for parse in sentence["parses"]
        for clause, _ in flatten(parse)
    }
    verbs_used: set[str] = set()
    nouns_used: set[str] = set()
    for name in clauses_used:
        clause = knowledge_base[name]
        verb = clause["verb"]
        # a narrower verb exercises the verbs it narrows, up to its core verb
        while verb:
            verbs_used.add(verb)
            verb = knowledge_base[verb].get("is")
        nouns_used |= {clause["input"], clause["output"], *clause.get("given", [])}
    declared = {
        key: [s["id"] for s in sentences if key in s.get("declares", {})]
        for key in (p["id"] for p in by_part(knowledge_base, "property"))
    }
    needed: dict[str, list[str]] = {}
    for strategy in by_part(knowledge_base, "strategy"):
        for mood in strategy.get("satisfies", []):
            for key in mood.get("preconditions", {}):
                if strategy["id"] not in needed.get(key, []):
                    needed.setdefault(key, []).append(strategy["id"])
    strategies_of: dict[str, list[str]] = {}
    for strategy in by_part(knowledge_base, "strategy"):
        strategies_of.setdefault(strategy.get("verb", ""), []).append(strategy["id"])
    verbs = []
    for verb in by_part(knowledge_base, "verb"):
        takes = sorted(
            {
                (knowledge_base[c]["input"], knowledge_base[c]["output"])
                for c in clauses_used
                if knowledge_base[c]["verb"] == verb["id"]
            }
        )
        verbs.append(
            {
                "id": verb["id"],
                "intent": _text(verb),
                "is": verb.get("is"),
                "narrower": sorted(
                    v["id"]
                    for v in by_part(knowledge_base, "verb")
                    if v.get("is") == verb["id"]
                ),
                "strategies": sorted(strategies_of.get(verb["id"], [])),
                "takes": [list(pair) for pair in takes],
            }
        )
    properties = [
        {
            "id": prop["id"],
            "summary": _text(prop),
            "needed_by": sorted(needed.get(prop["id"], [])),
            "declared_by": declared[prop["id"]],
        }
        for prop in by_part(knowledge_base, "property")
    ]
    words_of = {
        "verb": (by_part(knowledge_base, "verb"), verbs_used),
        "noun": (by_part(knowledge_base, "noun"), nouns_used),
        "property": (
            by_part(knowledge_base, "property"),
            {key for key, ids in declared.items() if ids},
        ),
    }
    labels = {
        "verb": "Verbs a sentence uses",
        "noun": "Nouns a sentence uses",
        "property": "Properties a sentence declares",
    }
    exercised = [
        {"label": labels[part], **_share(words, lambda e, used=used: e["id"] in used)}
        for part, (words, used) in words_of.items()
    ]
    counts: dict[str, int] = {}
    for entry in knowledge_base.values():
        counts[entry["part"]] = counts.get(entry["part"], 0) + 1
    parts = [
        {"part": part, "what": what, "count": counts.get(part, 0)}
        for part, what in PARTS.items()
    ]
    other_parts = [
        {"part": part, "book": book, "what": what, "count": counts.get(part, 0)}
        for part, (book, what) in NOT_GRAMMAR.items()
    ]
    return {
        "parts": parts,
        "other_parts": other_parts,
        "verbs": verbs,
        "properties": properties,
        "exercised": exercised,
    }


def claims(
    knowledge_base: KnowledgeBase, bench: dict[str, Entry] | None = None
) -> list[dict[str, Any]]:
    """Every claim the knowledge base holds about a method: the encyclopedia.

    A claim says something is true of a method in the world: what it costs in
    time or memory, how accurate it is, how it behaved when the bench ran it.
    Each carries its source, so a reader can tell a declared guess from a
    measurement in one simulated world. The entries hold no bench numbers: an
    ``exercised_in`` pointer names the file, and the numbers are read from its
    copy in the mirror.

    Args:
        knowledge_base: All entries.
        bench: The mirror of the bench's metrics, from ``evidence.load``.

    Returns:
        One record per claim: ``about`` (the strategy), ``criterion``, ``value``,
        ``source`` (the basis of a declared cost, or ``bench``) and, for the
        bench, the ``scenario``, its ``realism`` and the ``evidence`` file.
    """
    copies = bench or {}
    found = []
    for strategy in by_part(knowledge_base, "strategy"):
        for criterion, cost in strategy.get("costs", {}).items():
            found.append(
                {
                    "about": strategy["id"],
                    "criterion": criterion,
                    "value": cost["expr"],
                    "source": cost.get("basis") or "not said",
                }
            )
    for holder, pointer in evidence.pointers(knowledge_base):
        copy = copies.get(pointer["evidence"])
        if holder["part"] == "strategy":
            about = holder["id"]
            numbers = evidence.reading(pointer, about, copies)
            criterion = "accuracy"
            if numbers and "detection_rate" in numbers:
                criterion = "detection"
            value: Any = numbers or {"result": "file not copied here"}
        else:
            about = holder["strategy"]
            criterion = "behaviour of the linked code"
            result = "file not copied here"
            if copy is not None:
                metrics = copy["metrics"]
                expected = metrics["as_expected"] == metrics["variants"]
                result = "every variant as expected" if expected else "not as expected"
            value = {"called": pointer["called"], "result": result}
        found.append(
            {
                "about": about,
                "criterion": criterion,
                "value": value,
                "source": "bench",
                "scenario": pointer["scenario"],
                "realism": pointer["realism"],
                "evidence": pointer["evidence"],
            }
        )
    return [_plain(claim) for claim in found]


def progress(
    knowledge_base: KnowledgeBase,
    taught: dict[str, Any],
    bench: dict[str, Entry] | None = None,
) -> dict[str, Any]:
    """Counts and coverage of the knowledge base, with what is missing by name.

    Args:
        knowledge_base: All entries.
        taught: The result of :func:`taught_in`.
        bench: The mirror of the bench's metrics, for the encyclopedia's board.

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
    # The dictionary's bars count what the language covers; the bench's runs and
    # measurements are claims, counted on the encyclopedia's board.
    tests = [
        ("Say what the name hides", lambda entry: bool(entry.get("hides"))),
        ("Have an equation to show", lambda entry: "tex" in entry.get("notations", {})),
        (
            "Have a line of code",
            lambda entry: bool(set(entry.get("notations", {})) - {"tex"}),
        ),
        ("Were looked for in the stack", lambda entry: entry["id"] in linked),
        ("Are linked to code in the stack", lambda entry: entry["id"] in found),
        ("Are used by a sentence", lambda entry: entry["id"] in used),
        ("Are taught in a built chapter", lambda entry: entry["id"] in taught),
        (
            "Are attested: used by a sentence or taught",
            lambda entry: entry["id"] in used or entry["id"] in taught,
        ),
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
    readings: dict[str, int] = {}
    for sentence in by_part(knowledge_base, "sentence"):
        for parse in sentence["parses"]:
            reading = parse.get("status") or "not said"
            readings[reading] = readings.get(reading, 0) + 1
    chapters: dict[str, dict[str, Any]] = {}
    for name, pages in taught.items():
        for page in pages:
            chapter = chapters.setdefault(page["page"], {**page, "teaches": []})
            chapter["teaches"].append(name)
    by_source: dict[str, int] = {}
    by_criterion: dict[str, int] = {}
    for claim in claims(knowledge_base, bench):
        by_source[claim["source"]] = by_source.get(claim["source"], 0) + 1
        by_criterion[claim["criterion"]] = by_criterion.get(claim["criterion"], 0) + 1
    return {
        "entries": len(knowledge_base),
        "seeds": seeds,
        "courses": courses,
        "counts": counts,
        "coverage": coverage,
        "links": {"status": status, "library": library},
        "applications": applications,
        "literature": {
            "readings": readings,
            "chapters": sorted(chapters.values(), key=lambda chapter: chapter["page"]),
        },
        "grammar": grammar(knowledge_base)["exercised"],
        "encyclopedia": {"by_source": by_source, "by_criterion": by_criterion},
    }


def browser_data(
    knowledge_base: KnowledgeBase,
    docs: Path,
    bench: dict[str, Entry] | None = None,
) -> dict[str, Any]:
    """Everything the page shows, as one JSON-ready record.

    Args:
        knowledge_base: All entries.
        docs: The ``docs/courses`` directory, read for which chapters teach what.
        bench: The mirror of the bench's metrics, from ``evidence.load``.

    Returns:
        ``entries`` keyed by id (each with its fields, its one-line ``text``, its
        ``application``, the ids it points at and the ids that point at it; a
        strategy also with the sentences that attest it), the ``grammar``, the
        ``claims`` and ``progress``.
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
    attested = attestations(knowledge_base)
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
            record["attested_by"] = attested.get(name, [])
        if entry["part"] == "sentence":
            record.update(_sentence(knowledge_base, entry, bench or {}))
        records[name] = record
    return {
        "entries": records,
        "grammar": grammar(knowledge_base),
        "claims": claims(knowledge_base, bench),
        "progress": progress(knowledge_base, taught, bench),
    }


def browser_page(
    knowledge_base: KnowledgeBase,
    docs: Path,
    bench: dict[str, Entry] | None = None,
) -> str:
    """The page: the template with the data written into it.

    Args:
        knowledge_base: All entries.
        docs: The ``docs/courses`` directory.
        bench: The mirror of the bench's metrics, from ``evidence.load``.

    Returns:
        One self-contained HTML document.
    """
    data = json.dumps(browser_data(knowledge_base, docs, bench), ensure_ascii=False)
    # "</" inside a script element would end it early
    data = data.replace("</", "<\\/")
    template = TEMPLATE.read_text(encoding="utf-8")
    return template.replace(DATA_MARK, data, 1)


def write_lexicon(
    knowledge_base: KnowledgeBase,
    docs: Path,
    path: Path,
    bench: dict[str, Entry] | None = None,
) -> Path:
    """Write the page, through a temporary file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(browser_page(knowledge_base, docs, bench), encoding="utf-8")
    temporary.replace(path)
    return path

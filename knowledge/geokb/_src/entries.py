"""Loading the knowledge base: every YAML file under ``kb/`` becomes entries keyed by
id."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from geokb._src.errors import EntryError


Entry = dict[str, Any]
KnowledgeBase = dict[str, Entry]

LAYERS = ("core", "general", "domain", "implementation")
# The status of a strategy that a course teaches and no clause has bound.
SEED = "seed"


def load(root: Path) -> KnowledgeBase:
    """Read every entry under ``root`` into one mapping.

    A file holds either one entry or a list of entries.
    Each entry remembers the file it came from under the key ``_file``.

    Args:
        root: Directory that holds the YAML files, searched recursively.

    Returns:
        Entries keyed by their ``id``.

    Raises:
        EntryError: If an entry has no ``id`` or two entries share one.
    """
    knowledge_base: KnowledgeBase = {}
    for path in sorted(root.rglob("*.yaml")):
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
        entries = document if isinstance(document, list) else [document]
        for entry in entries:
            if "id" not in entry:
                raise EntryError(f"{path}: entry without an id")
            if entry["id"] in knowledge_base:
                raise EntryError(f"{path}: duplicate id {entry['id']!r}")
            entry["_file"] = str(path.relative_to(root))
            knowledge_base[entry["id"]] = entry
    return knowledge_base


def by_part(knowledge_base: KnowledgeBase, part: str) -> list[Entry]:
    """Return the entries of one part of speech, in id order."""
    entries = [entry for entry in knowledge_base.values() if entry.get("part") == part]
    return sorted(entries, key=lambda entry: entry["id"])


def flatten(parse: Entry) -> list[tuple[str, str | None]]:
    """List the clauses of a parse in order, each with the size symbol it repeats over.

    A parse item is a clause id, or a ``for_each`` phrase holding its own clauses:
    ``{for_each: satellite, count: S, clauses: [select_valid_tracks]}``.

    Returns:
        Pairs of clause id and repeat symbol; the symbol is ``None`` for a clause
        that runs once.

    Examples:
        >>> phrase = {"for_each": "satellite", "count": "S", "clauses": ["a"]}
        >>> flatten({"clauses": [phrase, "b"]})
        [('a', 'S'), ('b', None)]
    """
    flat: list[tuple[str, str | None]] = []
    for item in parse["clauses"]:
        if isinstance(item, str):
            flat.append((item, None))
        else:
            flat += [(name, item["count"]) for name in item["clauses"]]
    return flat


def application(entry: Entry) -> str | None:
    """The application a domain entry belongs to, read from the folder it is filed in.

    ``domain/<field>/<application>/…`` gives the application; an entry filed directly
    under ``domain/<field>/`` is shared by the field's applications, and an entry of
    another layer belongs to none.

    Examples:
        >>> application({"_file": "domain/geoscience/methane/nouns.yaml"})
        'methane'
        >>> application({"_file": "domain/geoscience/nouns.yaml"}) is None
        True
        >>> application({"_file": "general/verbs.yaml"}) is None
        True
    """
    folders = Path(entry["_file"]).parts[:-1]
    if len(folders) >= 3 and folders[0] == "domain":
        return folders[2]
    return None


def core_verb(knowledge_base: KnowledgeBase, verb: str) -> str:
    """Return the core verb a verb narrows, or the verb itself if it is a core verb."""
    entry = knowledge_base[verb]
    while "is" in entry:
        entry = knowledge_base[entry["is"]]
    return entry["id"]


def verb_matches(knowledge_base: KnowledgeBase, asked: str, offered: str) -> bool:
    """Whether a strategy's verb can serve a clause's verb.

    Two narrower verbs match only when they are the same word: a method for
    ``retrieve`` is not offered for ``assimilate``, though both are Inversion.
    A verb stated at the core level matches every verb that narrows it.

    Args:
        asked: The clause's verb.
        offered: The strategy's verb.
    """
    if asked == offered:
        return True
    is_core = "is" not in knowledge_base[asked] or "is" not in knowledge_base[offered]
    same_core = core_verb(knowledge_base, asked) == core_verb(knowledge_base, offered)
    return is_core and same_core


def resolve_noun(knowledge_base: KnowledgeBase, reference: str) -> Entry:
    """Follow a noun reference, including a dotted part such as ``plume.mask``.

    Raises:
        EntryError: If the noun or the named part does not exist.
    """
    name, _, part = reference.partition(".")
    noun = knowledge_base.get(name)
    if noun is None or noun.get("part") != "noun":
        raise EntryError(f"unknown noun {reference!r}")
    if not part:
        return noun
    parts = noun.get("parts", {})
    if part not in parts:
        raise EntryError(f"noun {name!r} has no part {part!r}")
    return resolve_noun(knowledge_base, parts[part])


def noun_attribute(knowledge_base: KnowledgeBase, reference: str, key: str) -> Any:
    """Look up ``dims``, ``kind`` or a declared property along a noun's ``is`` chain.

    A compound noun (one with ``parts``) answers with the value of its ``main`` part.

    Returns:
        The first value found, or ``None`` when no noun in the chain states it.
    """
    noun = resolve_noun(knowledge_base, reference)
    while noun is not None:
        if key in noun:
            return noun[key]
        if key in noun.get("declares", {}):
            return noun["declares"][key]
        if "main" in noun:
            noun = knowledge_base.get(noun["parts"][noun["main"]])
        elif "is" in noun:
            noun = knowledge_base.get(noun["is"])
        else:
            noun = None
    return None


def statements(code: str) -> list[str]:
    """Split a line of code into its statements, one per line.

    A notation is stored as one line, with ``;`` between statements. A semicolon
    inside quotes or brackets, or after a ``#``, is part of a statement and is left
    alone.

    Examples:
        >>> statements("a = f(x); b = a.sum()")
        ['a = f(x)', 'b = a.sum()']
        >>> statements("s = 'a; b'; t = g([1; 2])")
        ["s = 'a; b'", 't = g([1; 2])']
        >>> statements("np.cumsum(values)")
        ['np.cumsum(values)']
        >>> statements("a = 1  # the sample's size; not a statement")
        ["a = 1  # the sample's size; not a statement"]
    """
    lines, current, depth, quote = [], "", 0, ""
    for position, character in enumerate(code):
        if character == "#" and not quote:
            # the rest of the line is a comment
            current += code[position:]
            break
        if quote:
            quote = "" if character == quote else quote
        elif character in "'\"":
            quote = character
        elif character in "([{":
            depth += 1
        elif character in ")]}":
            depth -= 1
        if character == ";" and not quote and depth == 0:
            lines.append(current.strip())
            current = ""
        else:
            current += character
    lines.append(current.strip())
    return [line for line in lines if line]

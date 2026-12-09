"""How much of the knowledge base a sentence reuses, and how much it had to bring.

A sentence reaches entries: its clauses, their nouns and verbs, the strategies
bound to them and the steps those stand for, the concepts they rest on. Sorting
what it reaches by where it is filed says whether the general layer is doing
its job: a new application should reach mostly words that were already there.
"""

from __future__ import annotations

import dataclasses

from geokb._src.entries import Entry, KnowledgeBase, application, by_part
from geokb._src.validate import references


@dataclasses.dataclass(frozen=True)
class Reuse:
    """What one sentence reaches, counted by where the entries are filed.

    Args:
        sentence: Id of the sentence.
        application: The application the sentence is filed under.
        core: Entries of the core layer it reaches.
        general: Entries of the general layer it reaches.
        shared: Domain entries it reaches that are filed for the whole field.
        own: Domain entries it reaches that are filed under its application.
        only_here: Entries no other sentence reaches: what this sentence added.
        general_strategies: General strategies it reaches.
        shared_strategies: Those of them that a sentence of another application
            reaches too.
    """

    sentence: str
    application: str | None
    core: int
    general: int
    shared: int
    own: int
    only_here: int
    general_strategies: int
    shared_strategies: int

    @property
    def reached(self) -> int:
        """Number of entries the sentence reaches."""
        return self.core + self.general + self.shared + self.own

    @property
    def summary(self) -> str:
        """One line for a report."""
        return (
            f"reaches {self.reached}: {self.core} core, {self.general} general, "
            f"{self.shared} shared, {self.own} of {self.application}; "
            f"{self.only_here} reached by no other sentence; "
            f"{self.shared_strategies} of {self.general_strategies} general "
            f"strategies also serve another application"
        )


def reached(knowledge_base: KnowledgeBase, sentence: Entry) -> set[str]:
    """Ids of every entry a sentence reaches through its accepted parses.

    A rejected parse is left out: its clauses are what the sentence does not use.
    A binding's noun may name a part, ``plume.mask``; the noun is what is reached.
    """
    accepted = [p for p in sentence["parses"] if p["status"] == "accepted"]
    start = {**sentence, "parses": accepted}
    found: set[str] = set()
    pending = references(start)
    while pending:
        name = pending.pop().split(".")[0]
        if name in found or name not in knowledge_base:
            continue
        found.add(name)
        entry = knowledge_base[name]
        pending += references(entry)
        for binding in entry.get("bindings", {}).values():
            pending += list(binding.get("inputs", {}).values())
            pending += list(binding.get("outputs", {}).values())
    return found


def reuse(knowledge_base: KnowledgeBase) -> list[Reuse]:
    """The reuse of every sentence, in id order."""
    sentences = by_part(knowledge_base, "sentence")
    reaches = {s["id"]: reached(knowledge_base, s) for s in sentences}
    report = []
    for sentence in sentences:
        own_application = application(sentence)
        mine = reaches[sentence["id"]]
        others = set().union(
            *(found for name, found in reaches.items() if name != sentence["id"])
        )
        elsewhere = set().union(
            *(
                reaches[other["id"]]
                for other in sentences
                if application(other) != own_application
            )
        )
        counts = {"core": 0, "general": 0, "shared": 0, "own": 0}
        general_strategies = set()
        for name in mine:
            entry = knowledge_base[name]
            if entry["layer"] == "domain":
                filed = application(entry)
                counts["shared" if filed is None else "own"] += 1
            else:
                counts[entry["layer"]] += 1
            if entry["layer"] == "general" and entry["part"] == "strategy":
                general_strategies.add(name)
        report.append(
            Reuse(
                sentence["id"],
                own_application,
                counts["core"],
                counts["general"],
                counts["shared"],
                counts["own"],
                len(mine - others),
                len(general_strategies),
                len(general_strategies & elsewhere),
            )
        )
    return report

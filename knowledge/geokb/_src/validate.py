"""Checking the knowledge base: references, layers, bindings and the joins of every
parse."""

from __future__ import annotations

import ast
import itertools
import re

from geokb._src import costs
from geokb._src.entries import (
    LAYERS,
    SEED,
    Entry,
    KnowledgeBase,
    application,
    by_part,
    flatten,
    noun_attribute,
    resolve_noun,
    verb_matches,
)
from geokb._src.errors import KnowledgeBaseError


PARTS = (
    "verb",
    "question",
    "criterion",
    "noun",
    "property",
    "connective",
    "principle",
    "strategy",
    "clause",
    "sentence",
    "platform",
    "scenario",
    "implementation",
)
RUNGS = ("primitive", "algorithm", "model", "step", "recipe")
# The courses a strategy can say it is taught in, by the name of their page.
COURSES = (
    "algorithms",
    "data_structures",
    "databases",
    "engineering",
    "geo_apps",
    "geospatial",
    "maths",
    "modelling",
    "numerical_methods",
    "operators",
    "orchestration",
    "scientific_ml",
    "visualisation",
)
# Where one word can live: one entry serves every scale it names.
SCALES = ("in_memory", "at_rest", "distributed")


def validate(knowledge_base: KnowledgeBase) -> list[str]:
    """Check every entry and every stored parse.

    Algorithm:
        1. Every entry has a known layer and part.
        2. Every reference points at an existing entry in the same layer or a more
           general one.
        3. Every strategy names a core verb, core answers, known concepts and evaluable
           costs.
        4. Every binding matches its strategy's contract in names, dims and units.
        5. Every accepted parse passes the join check, and every rejected parse still
           fails it.
        6. A strategy marked as a seed names the course that teaches it, and is not
           bound by any clause.
        7. Every budget a sentence states is a criterion's, and every criterion a
           sentence may budget says what a step that declares no cost on it counts.

    Returns:
        One line per problem found. An empty list means the knowledge base is
        consistent.
    """
    problems: list[str] = []
    for entry in knowledge_base.values():
        problems += _check_fields(entry)
        problems += _check_references(knowledge_base, entry)
    for strategy in by_part(knowledge_base, "strategy"):
        problems += _check_strategy(knowledge_base, strategy)
    for link in by_part(knowledge_base, "implementation"):
        problems += _check_implementation(knowledge_base, link)
    for clause in by_part(knowledge_base, "clause"):
        problems += _check_bindings(knowledge_base, clause)
    for sentence in by_part(knowledge_base, "sentence"):
        problems += _check_sentence(knowledge_base, sentence)
    for criterion in by_part(knowledge_base, "criterion"):
        from_sentence = criterion.get("budget", {}).get("from") == "sentence"
        selected = criterion["id"] in ("time", "accuracy")
        silent = criterion.get("undeclared") not in ("zero", "time")
        if from_sentence and not selected and silent:
            problems.append(
                f"{criterion['id']}: say whether a step that declares no cost "
                "on it counts zero or its own time (undeclared)"
            )
    used = bound_strategies(knowledge_base)
    for strategy in by_part(knowledge_base, "strategy"):
        if strategy.get("status") == SEED and strategy["id"] in used:
            problems.append(
                f"{strategy['id']}: a clause uses it, so it is no longer a seed"
            )
    return problems


def bound_strategies(knowledge_base: KnowledgeBase) -> set[str]:
    """Ids of the strategies a clause binds, with the steps they stand for.

    Examples:
        >>> clause = {"id": "c", "part": "clause", "bindings": {"a": {}}}
        >>> method = {"id": "a", "part": "strategy", "steps": ["b"]}
        >>> step = {"id": "b", "part": "strategy"}
        >>> sorted(bound_strategies({"c": clause, "a": method, "b": step}))
        ['a', 'b']
    """
    pending = [
        name
        for clause in by_part(knowledge_base, "clause")
        for name in clause.get("bindings", {})
    ]
    used: set[str] = set()
    while pending:
        name = pending.pop()
        if name in used:
            continue
        used.add(name)
        pending += knowledge_base.get(name, {}).get("steps", [])
    return used


def check_parse(
    knowledge_base: KnowledgeBase, sentence: Entry, parse: Entry
) -> list[str]:
    """Check that the clauses of one parse fit together and answer the sentence.

    Algorithm:
        1. Residue check: the sentence's answer needs no fact the parse dropped.
        2. Join check: each clause's output noun is the next clause's input noun.
        3. A clause between two grid fields keeps the frame and the grid; one that
           regrids keeps the frame.
        4. Every ``given`` noun is supplied by the sentence.
        5. The last clause is asked for the sentence's answer.

    Returns:
        One line per problem found.
    """
    problems: list[str] = []
    where = f"{sentence['id']}/{parse['id']}"
    question = sentence["question"]
    dropped = set(question.get("needs", [])) & set(sentence.get("residue", []))
    if dropped:
        problems.append(f"{where}: the question needs dropped facts {sorted(dropped)}")
    clauses = [knowledge_base[name] for name, _ in flatten(parse)]
    for clause, following in itertools.pairwise(clauses):
        if clause["output"] != following["input"]:
            output_units = noun_attribute(knowledge_base, clause["output"], "units")
            input_units = noun_attribute(knowledge_base, following["input"], "units")
            problems.append(
                f"{where}: {clause['id']} outputs {clause['output']} ({output_units}) "
                f"but {following['id']} takes {following['input']} ({input_units})"
            )
    for clause in clauses:
        input_kind = noun_attribute(knowledge_base, clause["input"], "kind")
        output_kind = noun_attribute(knowledge_base, clause["output"], "kind")
        both_grids = input_kind == output_kind == "grid_field"
        # Putting a field on another grid is what regridding is for: it keeps the frame.
        kept = {"frame"} if clause["verb"] == "regrid" else {"frame", "grid"}
        keeps = kept <= set(clause.get("preserves", []))
        if both_grids and not keeps:
            missing = " and ".join(sorted(kept))
            problems.append(f"{where}: {clause['id']} does not keep the {missing}")
        for noun in clause.get("given", []):
            if noun not in sentence.get("given", {}):
                problems.append(
                    f"{where}: {clause['id']} is given {noun}, not supplied"
                )
    last = clauses[-1]["question"]
    asked = (question["kind"], question["requirement"])
    if (last["kind"], last["requirement"]) != asked:
        problems.append(f"{where}: the last clause does not answer the sentence")
    return problems


def _check_fields(entry: Entry) -> list[str]:
    problems = []
    if entry.get("layer") not in LAYERS:
        problems.append(f"{entry['id']}: unknown layer {entry.get('layer')!r}")
    if entry.get("part") not in PARTS:
        problems.append(f"{entry['id']}: unknown part {entry.get('part')!r}")
    if "rung" in entry and entry["rung"] not in RUNGS:
        problems.append(f"{entry['id']}: unknown rung {entry['rung']!r}")
    return problems


def references(entry: Entry) -> list[str]:
    """Ids of the entries one entry points at."""
    names = [entry.get("verb"), entry.get("is"), entry.get("kind")]
    names += list(entry.get("parts", {}).values())
    names += entry.get("requires", [])
    names += entry.get("steps", [])
    names += [mood["question"] for mood in entry.get("satisfies", [])]
    if entry.get("part") == "clause":
        names += [entry["input"], entry["output"], entry["question"]["kind"]]
        names += entry.get("given", [])
        names += list(entry.get("bindings", {}))
        grouped = [b.get("grouped", {}) for b in entry.get("bindings", {}).values()]
        names += [group["by"].partition(".")[0] for group in grouped if "by" in group]
    if entry.get("part") == "implementation":
        names.append(entry["strategy"])
    if entry.get("part") == "sentence":
        names += [name for parse in entry["parses"] for name, _ in flatten(parse)]
        names += list(entry.get("given", {}))
    if entry.get("part") == "scenario":
        names.append(entry["sentence"])
    return [name for name in names if name is not None]


def _check_references(knowledge_base: KnowledgeBase, entry: Entry) -> list[str]:
    problems = []
    for name in references(entry):
        target = knowledge_base.get(name)
        if target is None:
            problems.append(f"{entry['id']}: refers to unknown entry {name!r}")
            continue
        # A word may only build on its own layer or a more general one.
        if LAYERS.index(target["layer"]) > LAYERS.index(entry["layer"]):
            problems.append(
                f"{entry['id']} ({entry['layer']}) builds on {name} ({target['layer']})"
            )
        # Applications share words through the general layer, never directly.
        own, other = application(entry), application(target)
        if own is not None and other is not None and own != other:
            problems.append(
                f"{entry['id']} ({own}) builds on {name}, which belongs to {other}"
            )
    return problems


def _check_strategy(knowledge_base: KnowledgeBase, strategy: Entry) -> list[str]:
    problems = []
    name = strategy["id"]
    verb = knowledge_base.get(strategy.get("verb"), {})
    if verb.get("part") != "verb":
        problems.append(f"{name}: verb {strategy.get('verb')!r} is not a verb")
    for step in strategy.get("steps", []):
        # A named method is translated into steps, and every step is an entry.
        if knowledge_base.get(step, {}).get("part") != "strategy":
            problems.append(f"{name}: step {step!r} is not a strategy entry")
    for record in strategy.get("exercised_in", []):
        # A pointer only: the scenario lives with the bench, and its numbers in
        # the bench's file, never in the entry.
        exercised_for = knowledge_base.get(record.get("sentence"), {})
        if exercised_for.get("part") != "sentence":
            problems.append(f"{name}: a bench run must name its sentence")
        for step in record.get("plan", []):
            if knowledge_base.get(step, {}).get("part") != "strategy":
                problems.append(f"{name}: the plan the bench ran names {step!r}")
        if not record.get("plan"):
            problems.append(f"{name}: a bench run must name the plan it ran")
    status = strategy.get("status")
    if status is not None and status != SEED:
        problems.append(f"{name}: unknown status {status!r}")
    if status == SEED and not strategy.get("courses"):
        problems.append(f"{name}: a seed must name the course that teaches it")
    for course in strategy.get("courses", []):
        if course.get("name") not in COURSES:
            problems.append(f"{name}: unknown course {course.get('name')!r}")
        if not isinstance(course.get("chapter"), int) or not course.get("family"):
            problems.append(f"{name}: a course needs a chapter number and a family")
    for scale in strategy.get("scales", []):
        if scale not in SCALES:
            problems.append(f"{name}: unknown scale {scale!r}")
    if strategy.get("rung") not in ("primitive", "algorithm", "model"):
        problems.append(
            f"{name}: a strategy sits on rung primitive, algorithm or model"
        )
    for mood in strategy.get("satisfies", []):
        for key in mood.get("preconditions", {}):
            if knowledge_base.get(key, {}).get("part") != "property":
                problems.append(f"{name}: precondition {key!r} is not a known property")
    for criterion, cost in strategy.get("costs", {}).items():
        if knowledge_base.get(criterion, {}).get("part") != "criterion":
            problems.append(f"{name}: cost on unknown criterion {criterion!r}")
        problems += _check_basis(name, criterion, cost, strategy.get("notations", {}))
        if cost["expr"] == costs.DATA_DEPENDENT:
            continue
        try:
            costs.symbols(cost["expr"])
        except (SyntaxError, KnowledgeBaseError) as error:
            problems.append(f"{name}: cost {criterion} cannot be read ({error})")
    return problems


# What each basis of a cost must carry beside it, so a reader can check the number.
BASES = {
    "illustrative": (),
    "data_dependent": (),
    "code_default": (),
    "cited": ("source",),
    "derived": ("derivation",),
    "measured": ("form", "source", "evidence", "notation"),
}

# The criteria a measurement may set without review: what the code costs on a named
# machine is a fact about that code and machine; what it gets right is a claim about
# the world, and only a researcher's review turns a bench number into one (rule 3).
MEASURED_WITHOUT_REVIEW = ("time", "memory", "storage", "io")


def _check_basis(
    name: str, criterion: str, cost: Entry, strategy_notations: Entry
) -> list[str]:
    """A cost's basis is a known one and carries what lets a reader check it.

    A measured cost is ``c*(form)``, or ``c1*(g) + c2*(f)`` for a form of two terms
    ``[g, f]`` (a fixed cost is the term ``1``, written as ``c1`` alone): the terms
    are cited (``source``), and the constants are fitted to the evidence file, which
    timed the strategy's ``notation``, in operations of the machine that ran it,
    which the sentence's platform turns into seconds. ``python -m geokb evidence``
    checks the fit.
    """
    basis = cost.get("basis")
    if basis is None:
        return []
    if basis not in BASES:
        return [f"{name}: cost {criterion} has unknown basis {basis!r}"]
    problems = [
        f"{name}: a {basis} cost {criterion} needs {field!r}"
        for field in BASES[basis]
        if not cost.get(field)
    ]
    if basis != "measured" or problems:
        return problems
    if cost["notation"] not in strategy_notations:
        problems.append(
            f"{name}: measured cost {criterion} timed the {cost['notation']!r} "
            "notation, which the strategy does not have"
        )
    if criterion not in MEASURED_WITHOUT_REVIEW and not cost.get("reviewed"):
        problems.append(
            f"{name}: a measured {criterion} needs 'reviewed': a bench number becomes "
            "a claim about the world only through review"
        )
    terms = [cost["form"]] if isinstance(cost["form"], str) else list(cost["form"])
    if not 1 <= len(terms) <= 2:
        problems.append(
            f"{name}: measured cost {criterion} has {len(terms)} terms, not one or two"
        )
        return problems
    if not _is_sum_of_terms(str(cost["expr"]), terms):
        problems.append(
            f"{name}: measured cost {criterion} is not a positive constant times each "
            f"term of its form ({cost['expr']!r} against {cost['form']!r})"
        )
    return problems


def _is_sum_of_terms(expr: str, terms: list[str]) -> bool:
    """``expr`` is c₁·g + c₂·f for the terms [g, f], each cᵢ a positive number.

    The term ``1`` is written as its constant alone, a fixed cost.

    Examples:
        >>> _is_sum_of_terms("13.6*n", ["n"])
        True
        >>> _is_sum_of_terms("23300 + 0.0164*(n**3)", ["1", "n**3"])
        True
        >>> _is_sum_of_terms("0.0164*(n**3) + 23300", ["1", "n**3"])
        False
    """
    expression = ast.parse(expr, mode="eval").body
    parts = []
    while (
        len(parts) < len(terms) - 1
        and isinstance(expression, ast.BinOp)
        and isinstance(expression.op, ast.Add)
    ):
        parts.insert(0, expression.right)
        expression = expression.left
    parts.insert(0, expression)
    if len(parts) != len(terms):
        return False
    for part, term in zip(parts, terms, strict=True):
        written = ast.unparse(ast.parse(term, mode="eval").body)
        if written == "1":
            constant, rest = part, None
        elif isinstance(part, ast.BinOp) and isinstance(part.op, ast.Mult):
            constant, rest = part.left, ast.unparse(part.right)
        else:
            return False
        is_number = isinstance(constant, ast.Constant) and isinstance(
            constant.value, int | float
        )
        if not (is_number and constant.value > 0) or rest not in (None, written):
            return False
    return True


def _check_implementation(knowledge_base: KnowledgeBase, link: Entry) -> list[str]:
    problems = []
    name = link["id"]
    if knowledge_base.get(link["strategy"], {}).get("part") != "strategy":
        problems.append(f"{name}: {link['strategy']!r} is not a strategy")
    if link.get("status") == "not_found":
        if not link.get("searched"):
            problems.append(
                f"{name}: a link that was not found must say what was searched"
            )
        return problems
    for field in ("repo", "commit", "symbols"):
        if not link.get(field):
            problems.append(f"{name}: a link needs its {field}")
    if link.get("status") == "run" and not link.get("exercised_in"):
        problems.append(f"{name}: a link that ran must point at the bench run")
    return problems


def bound_dims(template: list[str], binding: Entry) -> list[str] | None:
    """The dims a noun must have to fill one argument of a contract.

    A contract may name a dim as a free symbol, ``"{element}"``, and a binding says
    what it stands for: ``dims: {element: [time, cell]}``. A binding may also apply
    the strategy independently along dims the contract does not mention
    (``lifted_over``), and inside groups of the elements along some dims
    (``grouped``). An argument that holds the grouped dims is one group's members;
    any other argument holds one value per group, so it gains the group dim.

    Returns:
        The dims, or ``None`` when the contract uses a symbol the binding leaves free.

    Examples:
        >>> bound_dims(["cell"], {})
        ['cell']
        >>> bound_dims(["{element}"], {"dims": {"element": ["time", "cell"]}})
        ['time', 'cell']
        >>> bound_dims(["{element}"], {}) is None
        True
        >>> grouped = {"dims": ["time"], "by": "calendar_day", "as": "calendar_day"}
        >>> binding = {"dims": {"sample": ["time"]}, "lifted_over": ["cell"]}
        >>> binding["grouped"] = grouped
        >>> bound_dims(["{sample}"], binding)
        ['time', 'cell']
        >>> bound_dims([], binding)
        ['calendar_day', 'cell']
    """
    symbols = binding.get("dims", {})
    full: list[str] = []
    for dim in template:
        is_symbol = dim.startswith("{") and dim.endswith("}")
        if is_symbol and dim[1:-1] not in symbols:
            return None
        full += symbols[dim[1:-1]] if is_symbol else [dim]
    lifted = binding.get("lifted_over", [])
    grouped = binding.get("grouped")
    if grouped is not None and not set(grouped["dims"]) <= set(full):
        return [grouped["as"], *full, *lifted]
    return [*full, *lifted]


def _accepted_dims(expected: list[str], binding: Entry, side: str) -> list[list[str]]:
    accepted = [sorted(expected)]
    lifted = binding.get("lifted_over", [])
    if side == "inputs" and lifted:
        held_fixed = list(expected)
        for dim in lifted:
            held_fixed.remove(dim)
        accepted.append(sorted(held_fixed))
    return accepted


def _bound_units(template: str, units: dict[str, str]) -> str:
    """Fill the unit symbols of a contract with what a binding says they are.

    A power written after a symbol applies to the whole unit, so a unit of more
    than one factor is put in parentheses there.

    Examples:
        >>> _bound_units("{value} / {length}", {"value": "K", "length": "m"})
        'K / m'
        >>> _bound_units("{value}2", {"value": "m"})
        'm2'
        >>> _bound_units("{value}2", {"value": "kg h-1"})
        '(kg h-1)2'
    """
    bound = template
    for symbol, value in units.items():
        placeholder = "{" + symbol + "}"
        if " " in value:
            # (kg h-1)2, not kg h-12: the power is of the whole unit
            bound = re.sub(re.escape(placeholder) + r"(?=\d)", f"({value})", bound)
        bound = bound.replace(placeholder, value)
    return bound


def _check_bindings(knowledge_base: KnowledgeBase, clause: Entry) -> list[str]:
    problems = []
    for strategy_name, binding in clause.get("bindings", {}).items():
        strategy = knowledge_base.get(strategy_name)
        if strategy is None:
            continue
        where = f"{clause['id']}/{strategy_name}"
        if not verb_matches(knowledge_base, clause["verb"], strategy["verb"]):
            problems.append(f"{where}: strategy verb differs from the clause verb")
        for side in ("inputs", "outputs"):
            contract = strategy["contract"][side]
            bound = binding.get(side, {})
            if set(contract) != set(bound):
                problems.append(f"{where}: {side} do not match the contract")
                continue
            for argument, noun in bound.items():
                dims = noun_attribute(knowledge_base, noun, "dims")
                expected = bound_dims(contract[argument]["dims"], binding)
                if expected is None:
                    problems.append(f"{where}: {argument} has a dim left unbound")
                # Dims are names, so their order carries nothing. An input may also
                # lack the lifted dims: it is then the same for every element there.
                elif sorted(dims) not in _accepted_dims(expected, binding, side):
                    problems.append(f"{where}: {argument} dims differ from {noun}")
                units = _bound_units(contract[argument]["units"], binding["units"])
                if units != noun_attribute(knowledge_base, noun, "units"):
                    problems.append(f"{where}: {argument} units differ from {noun}")
        key = binding.get("grouped", {}).get("by")
        for criterion, cost in binding.get("costs", {}).items():
            if knowledge_base.get(criterion, {}).get("part") != "criterion":
                problems.append(f"{where}: cost on unknown criterion {criterion!r}")
            elif cost["expr"] != costs.DATA_DEPENDENT:
                try:
                    costs.symbols(cost["expr"])
                except (SyntaxError, KnowledgeBaseError) as error:
                    problems.append(
                        f"{where}: cost {criterion} cannot be read ({error})"
                    )
        read = (clause["input"], *clause.get("given", []))
        # The key may be one part of a compound noun: `attributed_plumes.facility`.
        if key is not None and key.partition(".")[0] not in read:
            problems.append(f"{where}: groups by {key}, which the clause does not read")
        for target, source in binding.get("passes", {}).items():
            passed = resolve_noun(knowledge_base, target)["id"]
            if passed != resolve_noun(knowledge_base, source)["id"]:
                problems.append(f"{where}: {target} is not a {source}")
    return problems


def _check_groups(
    knowledge_base: KnowledgeBase, sentence: Entry, parse: Entry
) -> list[str]:
    """A binding groups its elements exactly when its clause sits in a ``group_by``."""
    problems = []
    where = f"{sentence['id']}/{parse['id']}"
    for item in parse["clauses"]:
        phrase = item if isinstance(item, dict) else {"clauses": [item]}
        asked = phrase.get("group_by")
        for name in phrase["clauses"]:
            for strategy, binding in knowledge_base[name].get("bindings", {}).items():
                found = binding.get("grouped", {}).get("as")
                if found != asked:
                    problems.append(
                        f"{where}: {name}/{strategy} groups by {found}, "
                        f"and the parse by {asked}"
                    )
    return problems


def _check_lifted_sizes(
    knowledge_base: KnowledgeBase, sentence: Entry, parse: Entry
) -> list[str]:
    """Every dim a binding lifts over has a size, since it multiplies the cost."""
    problems = []
    for name, _ in flatten(parse):
        for strategy, binding in knowledge_base[name].get("bindings", {}).items():
            sizes = {**sentence["sizes"], **binding.get("sizes", {})}
            for dim in binding.get("lifted_over", []):
                if dim not in sizes:
                    where = f"{sentence['id']}: {name}/{strategy}"
                    problems.append(f"{where} lifts over {dim}, which has no size")
    return problems


def _check_sentence(knowledge_base: KnowledgeBase, sentence: Entry) -> list[str]:
    problems = []
    # Platforms are where a sentence runs, not words it builds on, so they are
    # checked here and not with the references.
    for name in [sentence["platform"], *sentence.get("also_on", [])]:
        if knowledge_base.get(name, {}).get("part") != "platform":
            problems.append(f"{sentence['id']}: unknown platform {name!r}")
    for key in sentence.get("declares", {}):
        if knowledge_base.get(key, {}).get("part") != "property":
            problems.append(f"{sentence['id']}: declares unknown property {key!r}")
    # A budget is read through a criterion, so one no criterion names is never checked.
    budget_keys = {
        criterion["budget"]["key"]
        for criterion in by_part(knowledge_base, "criterion")
        if criterion.get("budget", {}).get("from") == "sentence"
    }
    for key in sentence.get("budgets", {}):
        if key not in budget_keys:
            problems.append(f"{sentence['id']}: budget {key!r} names no criterion")
    for parse in sentence["parses"]:
        for _, count in flatten(parse):
            if count is not None and count not in sentence["sizes"]:
                problems.append(f"{sentence['id']}: no size for repeat count {count!r}")
        problems += _check_groups(knowledge_base, sentence, parse)
        problems += _check_lifted_sizes(knowledge_base, sentence, parse)
        found = check_parse(knowledge_base, sentence, parse)
        if parse["status"] == "accepted":
            problems += found
        elif not found:
            problems.append(
                f"{sentence['id']}/{parse['id']}: rejected parse now passes"
            )
    return problems

# /// script
# dependencies = ["cyclopts", "loguru"]
# ///
"""Check the code cells of tutorial notebooks against the repo-tutorials standard.

The first two code cells (the Colab install and the imports) and cells labelled
as figures are skipped. For every other statement the script reads the block of
comments directly above it and reports:

- a call into the stack (a module matching ``--stack``, or a name imported from
  one) with no marker: ``# today (…)``, ``# user``, ``# proposed (…)``;
- a call to a function the notebook defines, or a function definition, with no
  ``# user``;
- an assignment with no jaxtyping annotation, unless its value is a literal, a
  container, a string or a constructed object (a CapWords call, optionally
  followed by ``.fit(…)``); a write into an element is exempt;
- a shape written as a comment (``# → (sample, state)``) instead of an annotation;
- a commented statement with no equation or description besides the marker;
- a dimension name outside the vocabulary and the notebook's ``# Shapes:`` headers;
- a cell over 15 code lines, a comment beside code, a single-letter name and a
  chained call that hides an intermediate result.

Each finding is logged on one line; the exit code is 1 if there is any.
"""

from __future__ import annotations

import ast
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import cyclopts
from loguru import logger


app = cyclopts.App(help=__doc__)

#: modules counted as the stack when ``--stack`` is not given
DEFAULT_STACK = r"gauss_flows\w*|pyrox\w*|gaussx\w*|kernellib|pipekit\w*|functax"
#: dimension names every tutorial may use: style-python's and the tutorial extras
VOCAB = frozenset(
    [
        "sample",
        "test",
        "member",
        "batch",
        "patch",
        "tile",
        "time",
        "cell",
        "obs",
        "channel",
        "var",
        "level",
        "inducing",
        "state",
        "latent",
        "param",
        "train",
        "held_out",
        "component",
        "bin",
        "knot",
        "quantile",
        "step",
        "epoch",
        "feature",
        "output",
        "input",
    ]
)
#: names the vocabulary replaces; a Shapes header cannot bring them back
SYNONYMS = frozenset(
    [
        "grid",
        "fine_grid",
        "latent_grid",
        "point",
        "points",
        "check",
        "check_point",
        "plot_point",
        "inside_point",
        "outside",
        "tau",
        "loop_level",
        "cdf_knot",
        "spline_knot",
        "mode_sample",
        "mixture_size",
        "random",
        "coord",
        "dim",
    ]
)
#: largest number of code lines in one cell
MAX_CODE_LINES = 15
#: methods whose chained call hides an array worth naming
HIDING_METHODS = (
    "transform|inverse_transform|log_prob|sample|transform_and_log_det|"
    "predict|condition"
)
JAXTYPING = frozenset({"Float", "Int", "Bool", "Shaped", "Real", "Complex"})

MARKER = re.compile(r"^# (today\*? \(|user$|proposed \(|not pinned \()")
SHAPE = re.compile(r"^# (→|\(.*\) →|\(.*\)$|event )")
DIMS_SUFFIX = re.compile(r"(, \([\w, ]+\))+$")
ANNOTATION_DIMS = re.compile(r"(?:Float|Int|Bool|Shaped)\[[\w.]+, \"([^\"]*)\"\]")
SHAPES_HEADER = re.compile(r"# Shapes:(.*)")
BARE_DECLARATION = re.compile(r"^\s*\w+: [^=]+$")
BESIDE = re.compile(r"[^\s#].*\s#\s")
IN_STRING = re.compile(r"[\"'][^\"']*#[^\"']*[\"']")


@dataclass(frozen=True)
class Finding:
    """One fault in one line of one code cell.

    Attributes:
        cell: Index of the cell among the notebook's code cells.
        line: Line number inside the cell, from 1.
        message: What is wrong.
        text: The offending line, stripped.
    """

    cell: int
    line: int
    message: str
    text: str

    def __str__(self) -> str:
        return f"cell {self.cell} line {self.line}: {self.message}: {self.text[:90]}"


def code_cells(notebook: dict) -> list[str]:
    """Return the source of each code cell of a notebook, in order."""
    return [
        "".join(cell["source"])
        for cell in notebook["cells"]
        if cell["cell_type"] == "code"
    ]


def imported_and_defined(
    cells: list[str], stack: re.Pattern[str]
) -> tuple[set[str], set[str]]:
    """Return the names imported from the stack and the functions defined."""
    from_stack: set[str] = set()
    defined: set[str] = set()
    for source in cells:
        try:
            tree = ast.parse(source)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module:
                if stack.match(node.module):
                    from_stack |= {a.asname or a.name for a in node.names}
            elif isinstance(node, ast.Import):
                from_stack |= {
                    a.asname or a.name for a in node.names if stack.match(a.name)
                }
            elif isinstance(node, ast.FunctionDef):
                defined.add(node.name)
    return from_stack, defined


def allowed_dims(cells: list[str], extra: frozenset[str]) -> set[str]:
    """Return the vocabulary plus every dimension a ``# Shapes:`` header declares."""
    allowed = set(VOCAB | extra)
    for source in cells:
        for header in SHAPES_HEADER.findall(source):
            for part in header.split(";"):
                word = re.match(r"\s*([a-z_]+)", part)
                if word and word.group(1) not in SYNONYMS:
                    allowed.add(word.group(1))
    return allowed


def comments_above(lines: list[str], lineno: int) -> list[str]:
    """Return the contiguous comments above a statement, skipping declarations."""
    index = lineno - 2
    while index >= 0 and BARE_DECLARATION.match(lines[index]):
        index -= 1
    block: list[str] = []
    while index >= 0 and lines[index].strip().startswith("#"):
        block.insert(0, lines[index].strip())
        index -= 1
    return [line for line in block if not line.startswith("# Shapes:")]


def call_name(call: ast.Call) -> str | None:
    """Return the called name, or the name of the object whose method is called."""
    owner = getattr(call.func, "value", None)
    return getattr(call.func, "id", None) or getattr(owner, "id", None)


def is_shape_comment(line: str) -> bool:
    """Whether a comment is a shape written as text."""
    return bool(SHAPE.match(DIMS_SUFFIX.sub("", line)))


def needs_no_annotation(value: ast.expr) -> bool:
    """Whether an assigned value is a literal, a container or a constructed object."""
    root = value
    while (
        isinstance(root, ast.Call)
        and isinstance(root.func, ast.Attribute)
        and root.func.attr == "fit"
    ):
        root = root.func.value
    if isinstance(root, ast.Call):
        name = getattr(root.func, "id", "") or getattr(root.func, "attr", "")
        if name[:1].isupper():
            return True
    literal = ast.Dict | ast.List | ast.Tuple | ast.Constant | ast.JoinedStr
    if isinstance(value, literal):
        return True
    return isinstance(value, ast.Call) and getattr(value.func, "id", "") in {
        "zip",
        "dict",
        "list",
    }


def lint_dims(index: int, source: str, allowed: set[str]) -> list[Finding]:
    """Report dimension names outside the vocabulary and the Shapes headers."""
    findings = []
    for number, line in enumerate(source.splitlines(), start=1):
        if line.lstrip().startswith("#"):
            continue
        for dims in ANNOTATION_DIMS.findall(line):
            for dim in dims.split():
                bare = dim.lstrip("*")
                if dim == "..." or bare.isdigit() or dim.startswith("*"):
                    continue
                if dim not in allowed:
                    message = (
                        f"dimension `{dim}` is not in the vocabulary or a Shapes header"
                    )
                    findings.append(Finding(index, number, message, line.strip()))
    return findings


def lint_statement(
    node: ast.stmt,
    lines: list[str],
    source: str,
    from_stack: set[str],
    defined: set[str],
    declared: set[str],
) -> list[str]:
    """Return the messages for one statement of a cell."""
    messages: list[str] = []
    block = comments_above(lines, node.lineno)
    has_marker = any(MARKER.match(line) for line in block)
    if isinstance(node, ast.FunctionDef):
        if not has_marker:
            messages.append("function definition without `# user`")
        if not any(not MARKER.match(line) for line in block):
            messages.append("no equation or description above")
        return messages
    is_call = isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)
    if is_call and getattr(node.value.func, "id", "") == "print":
        return messages
    names = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
    calls = {call_name(n) for n in ast.walk(node) if isinstance(n, ast.Call)}
    if names & from_stack and not has_marker:
        messages.append("stack call without a marker")
    if calls & defined and not has_marker:
        messages.append("notebook function without `# user`")
    if isinstance(node, ast.AnnAssign) and node.value is None:
        return messages
    if (
        isinstance(node, ast.Assign)
        and isinstance(node.value, ast.Subscript)
        and getattr(node.value.value, "id", "") in JAXTYPING
    ):
        return messages
    if any(is_shape_comment(line) for line in block):
        messages.append("shape comment instead of a jaxtyping annotation")
    if isinstance(node, ast.Assign | ast.AnnAssign):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        element_write = all(isinstance(t, ast.Subscript) for t in targets)
        if isinstance(node, ast.Assign) and not element_write:
            unpacked = [
                n.id
                for t in targets
                for n in ast.walk(t)
                if isinstance(n, ast.Name) and n.id != "_"
            ]
            undeclared = [name for name in unpacked if name not in declared]
            if undeclared and not needs_no_annotation(node.value):
                messages.append(f"no jaxtyping annotation for {', '.join(undeclared)}")
        for target in targets:
            for n in ast.walk(target):
                if isinstance(n, ast.Name) and len(n.id) == 1 and n.id != "_":
                    messages.append(f"single-letter name `{n.id}`")
    described = any(
        not MARKER.match(line) and not is_shape_comment(line) for line in block
    )
    array_assign = isinstance(node, ast.AnnAssign) and not (
        isinstance(node.annotation, ast.Name)
        and node.annotation.id in {"int", "bool", "str"}
    )
    if (block or array_assign) and not described:
        messages.append("no equation or description above")
    segment = ast.get_source_segment(source, node) or ""
    if re.search(rf"\)\.({HIDING_METHODS})\(", segment):
        messages.append("chained call hides an intermediate")
    return messages


def lint_cell(
    index: int, source: str, from_stack: set[str], defined: set[str]
) -> list[Finding]:
    """Report the faults of one code cell."""
    lines = source.splitlines()
    findings = []
    code = [line for line in lines if line.strip() and not line.strip().startswith("#")]
    if len(code) > MAX_CODE_LINES:
        message = f"cell has {len(code)} code lines (> {MAX_CODE_LINES})"
        findings.append(Finding(index, 1, message, lines[0] if lines else ""))
    tree = ast.parse(source)
    declared = {
        n.target.id
        for n in ast.walk(tree)
        if isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name)
    }
    statement = ast.Assign | ast.AugAssign | ast.AnnAssign | ast.Expr | ast.FunctionDef
    for node in ast.walk(tree):
        if not isinstance(node, statement):
            continue
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        text = lines[node.lineno - 1].strip()
        context = (lines, source, from_stack, defined, declared)
        for message in lint_statement(node, *context):
            findings.append(Finding(index, node.lineno, message, text))
    for number, line in enumerate(lines, start=1):
        if BESIDE.search(line) and not IN_STRING.search(line):
            message = "comment beside the code"
            findings.append(Finding(index, number, message, line.strip()))
    return findings


def lint_notebook(
    notebook: dict, stack: str = DEFAULT_STACK, dims: frozenset[str] = frozenset()
) -> list[Finding]:
    """Return every finding of one notebook.

    Args:
        notebook: The notebook as loaded from its JSON.
        stack: Regex of the top-level modules that count as the stack.
        dims: Dimension names allowed besides the vocabulary.

    Returns:
        The findings, in cell order.
    """
    cells = code_cells(notebook)
    from_stack, defined = imported_and_defined(cells, re.compile(rf"^({stack})"))
    allowed = allowed_dims(cells, dims)
    findings = []
    for index, source in enumerate(cells):
        findings += lint_dims(index, source, allowed)
        if index < 2 or "| label: fig" in source:
            continue
        findings += lint_cell(index, source, from_stack, defined)
    return findings


@app.default
def main(
    notebooks: list[Path],
    /,
    *,
    stack: str = DEFAULT_STACK,
    dims: tuple[str, ...] = (),
) -> None:
    """Lint the code cells of each notebook and exit 1 on any finding.

    Args:
        notebooks: The executed ``.ipynb`` files to check.
        stack: Regex of the top-level modules that count as the stack.
        dims: Dimension names allowed besides the vocabulary.
    """
    total = 0
    for path in notebooks:
        notebook = json.loads(path.read_text())
        for finding in lint_notebook(notebook, stack, frozenset(dims)):
            logger.warning(f"{path.name}: {finding}")
            total += 1
    logger.info(f"{total} findings in {len(notebooks)} notebooks")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    app()

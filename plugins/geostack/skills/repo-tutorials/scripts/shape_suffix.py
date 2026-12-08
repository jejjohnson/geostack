# /// script
# dependencies = ["cyclopts", "loguru"]
# ///
"""Append each array's dimension names to the comment above it.

    # xₙ ~ N(0, I)                      becomes   # xₙ ~ N(0, I), (sample, state)
    samples: SampleState = ...

The dimensions come from the jaxtyping annotation, written inline or through an
alias defined earlier in the notebook. A tuple unpack lists each array's
dimensions in order. Scalars and annotations that are not arrays get no suffix.
Running it twice changes nothing.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import cyclopts
from loguru import logger


app = cyclopts.App(help=__doc__)

ALIAS = re.compile(
    r"^\s*([A-Z]\w*) = (?:Float|Int|Bool)\[ArrayLike, \"([^\"]*)\"\]\s*$"
)
INLINE = re.compile(r"^(?:Float|Int|Bool)\[ArrayLike, \"([^\"]*)\"\]$")
DECLARATION = re.compile(r"^(\s*)(\w+): ([^=]+?)(?: = .*)?$")
UNPACK = re.compile(r"^(\s*)[\w, ]+,[\w, ]* = ")
SKIP_COMMENT = re.compile(r"^\s*# (today|user|proposed|Shapes:|\|)")


def dims_of(annotation: str, aliases: dict[str, str]) -> str | None:
    """Return ``(dim, dim)`` for an array annotation, or None for anything else."""
    annotation = annotation.strip()
    match = INLINE.match(annotation)
    dims = match.group(1) if match else aliases.get(annotation)
    if dims is None:
        return None
    names = dims.split()
    if not names or "..." in names:
        return None
    return "(" + ", ".join(names) + ")"


def add_suffixes(source: str, aliases: dict[str, str]) -> str:
    """Return a cell's source with the dimension suffixes added.

    Args:
        source: The code cell.
        aliases: Shape aliases seen so far in the notebook, updated in place.

    Returns:
        The new source.
    """
    lines = source.split("\n")
    out = list(lines)
    index = 0
    while index < len(lines):
        line = lines[index]
        alias = ALIAS.match(line)
        if alias:
            aliases[alias.group(1)] = alias.group(2)
            index += 1
            continue
        declaration = DECLARATION.match(line)
        if not declaration or line.lstrip().startswith(("#", "def ", "return")):
            index += 1
            continue
        start = index
        shapes = []
        if " = " in line:
            shape = dims_of(declaration.group(3), aliases)
            if shape:
                shapes.append(shape)
            index += 1
        else:
            while (
                index < len(lines)
                and DECLARATION.match(lines[index])
                and " = " not in lines[index]
            ):
                shape = dims_of(DECLARATION.match(lines[index]).group(3), aliases)
                if shape:
                    shapes.append(shape)
                index += 1
            if not (index < len(lines) and UNPACK.match(lines[index])):
                continue
            index += 1
        if not shapes or start == 0:
            continue
        comment = out[start - 1]
        if not comment.lstrip().startswith("#") or SKIP_COMMENT.match(comment):
            continue
        suffix = ", " + ", ".join(shapes)
        if not comment.endswith(suffix):
            out[start - 1] = comment + suffix
    return "\n".join(out)


def update_notebook(notebook: dict) -> int:
    """Add the suffixes to every code cell in place and return how many changed."""
    aliases: dict[str, str] = {}
    changed = 0
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        new = add_suffixes(source, aliases)
        if new != source:
            changed += 1
            cell["source"] = new.splitlines(keepends=True)
    return changed


@app.default
def main(notebook: Path, /, *, check: bool = False) -> None:
    """Add the suffixes to one notebook, or with ``--check`` only count them.

    Args:
        notebook: The ``.ipynb`` file.
        check: Report the cells that would change, write nothing, and exit 1
            if any would.
    """
    content = json.loads(notebook.read_text())
    changed = update_notebook(content)
    if check:
        logger.info(f"{notebook}: {changed} cells would change")
        sys.exit(1 if changed else 0)
    notebook.write_text(json.dumps(content, indent=1, ensure_ascii=False) + "\n")
    logger.info(f"{notebook}: {changed} cells changed")


if __name__ == "__main__":
    app()

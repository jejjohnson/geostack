"""The code-cell checkers of the repo-tutorials skill.

`sketch_lint.py` and `shape_suffix.py` in
`plugins/geostack/skills/repo-tutorials/scripts/` run on every tutorial
notebook before its PR; a fault they stop catching reaches review.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest


SCRIPTS = (
    Path(__file__).resolve().parents[1]
    / "plugins"
    / "geostack"
    / "skills"
    / "repo-tutorials"
    / "scripts"
)
pytest.importorskip("cyclopts")
pytest.importorskip("loguru")
sys.path.insert(0, str(SCRIPTS))

import shape_suffix as ss
import sketch_lint as sl


INSTALL = "import sys\n"
IMPORTS = "from jaxtyping import ArrayLike, Float\nfrom pyrox_gp import Matern\n"


def notebook(*cells: str) -> dict:
    """A notebook of the install cell, the imports cell and the given code cells."""
    sources = [INSTALL, IMPORTS, *cells]
    return {
        "cells": [
            {"cell_type": "code", "source": source.splitlines(keepends=True)}
            for source in sources
        ]
    }


def messages(*cells: str, **kwargs: object) -> list[str]:
    return [f.message for f in sl.lint_notebook(notebook(*cells), **kwargs)]


GOOD = (
    "# Shapes: sample (N) = 50; state (D_x) = 1\n"
    "# today (pyrox)\n"
    "# k = Matérn-5/2 kernel\n"
    "kernel = Matern()\n"
    "\n"
    "# Kₓₓ = k(X, X), (sample, sample)\n"
    'gram: Float[ArrayLike, "sample sample"] = kernel(inputs, inputs)\n'
)


def test_a_cell_in_the_standard_has_no_finding() -> None:
    assert messages(GOOD) == []


def test_a_stack_call_without_a_marker_is_reported() -> None:
    cell = "# k = Matérn-5/2 kernel\nkernel = Matern()\n"
    assert "stack call without a marker" in messages(cell)


def test_the_stack_is_set_by_the_option() -> None:
    cell = "# k = Matérn-5/2 kernel\nkernel = Matern()\n"
    assert "stack call without a marker" not in messages(cell, stack="gaussx")


def test_an_array_without_an_annotation_is_reported() -> None:
    cell = "# Kₓₓ = k(X, X)\ngram = kernel(inputs, inputs)\n"
    assert "no jaxtyping annotation for gram" in messages(cell)


def test_a_shape_comment_is_reported() -> None:
    cell = (
        "# Kₓₓ = k(X, X)\n"
        "# → (sample, sample)\n"
        'gram: Float[ArrayLike, "sample sample"] = k2\n'
    )
    assert "shape comment instead of a jaxtyping annotation" in messages(cell)


def test_a_dimension_outside_the_vocabulary_is_reported_unless_declared() -> None:
    cell = '# y = f(x), (grid)\nvalues: Float[ArrayLike, "grid"] = inputs\n'
    assert any("dimension `grid`" in m for m in messages(cell))
    declared = "# Shapes: lag = 20 offsets\n" + cell.replace("grid", "lag")
    assert not any("dimension" in m for m in messages(declared))


def test_a_synonym_cannot_be_declared_back() -> None:
    cell = (
        "# Shapes: grid = 400\n"
        "# y = f(x), (grid)\n"
        'values: Float[ArrayLike, "grid"] = inputs\n'
    )
    assert any("dimension `grid`" in m for m in messages(cell))


def test_extra_dims_extend_the_vocabulary() -> None:
    cell = '# y = f(x), (lag)\nvalues: Float[ArrayLike, "lag"] = inputs\n'
    assert not any("dimension" in m for m in messages(cell, dims=frozenset({"lag"})))


def test_a_long_cell_a_beside_comment_and_a_single_letter_are_reported() -> None:
    long_cell = "".join(f"# step {i}\nvalue_{i}: int = {i}\n" for i in range(16))
    assert "cell has 16 code lines (> 15)" in messages(long_cell)
    beside = "# a count\ncount: int = 3  # three\n"
    assert "comment beside the code" in messages(beside)
    single = "# a count\nn: int = 3\n"
    assert "single-letter name `n`" in messages(single)


def test_a_notebook_function_needs_the_user_marker() -> None:
    cell = (
        "# user\n# the squared error\ndef squared(value):\n    return value**2\n\n"
        "# e = (y - ŷ)²\nerror: float = squared(1.0)\n"
    )
    assert "notebook function without `# user`" in messages(cell)


def test_a_chained_call_that_hides_an_array_is_reported() -> None:
    cell = (
        "# log p(y)\n"
        'log_density: Float[ArrayLike, " sample"] = model.sample(key).log_prob(y)\n'
    )
    assert "chained call hides an intermediate" in messages(cell)


def test_shape_suffix_adds_the_dims_from_an_alias_and_from_an_unpack() -> None:
    source = (
        'SampleState = Float[ArrayLike, "sample state"]\n'
        "# xₙ ~ N(0, I)\n"
        "samples: SampleState = draw(key)\n"
        "\n"
        "# z = T(x) and log |dT(x)|\n"
        "latents: SampleState\n"
        'log_det: Float[ArrayLike, " sample"]\n'
        "latents, log_det = flow(samples)\n"
    )
    new = ss.add_suffixes(source, {})
    assert "# xₙ ~ N(0, I), (sample, state)\n" in new
    assert "# z = T(x) and log |dT(x)|, (sample, state), (sample)\n" in new
    assert ss.add_suffixes(new, {}) == new


def test_shape_suffix_leaves_markers_and_scalars_alone() -> None:
    source = "# today (pyrox)\nscale: float = 1.0\n"
    assert ss.add_suffixes(source, {}) == source

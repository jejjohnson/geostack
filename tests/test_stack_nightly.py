"""The parts of the nightly stack run that decide something, without a network."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest


pytest.importorskip("cyclopts")
pytest.importorskip("loguru")

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "stack_nightly.py"
_spec = importlib.util.spec_from_file_location("stack_nightly", SCRIPT)
assert _spec is not None and _spec.loader is not None
nightly = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(nightly)

A, B = "a" * 40, "b" * 40


def _git(repo: str, query: str = "") -> dict[str, str]:
    return {"git": f"https://github.com/jejjohnson/{repo}{query}#{A}"}


def test_locked_reads_the_stack_packages_only() -> None:
    lock = {
        "package": [
            {"name": "vardax", "source": {"editable": "."}},
            {"name": "vardax-extra", "source": _git("vardax")},
            {"name": "numpy", "source": {"registry": "https://pypi.org/simple"}},
            {"name": "functax", "source": _git("functax.git", "?tag=v0.0.15")},
            {
                "name": "gaussx-linalg",
                "source": _git(
                    "gaussx", "?subdirectory=packages%2Fgaussx-linalg&rev=x"
                ),
            },
        ]
    }
    found = nightly.locked(lock, "vardax")
    assert found == {
        "functax": {"repo": "functax", "folder": "", "commit": A},
        "gaussx-linalg": {
            "repo": "gaussx",
            "folder": "packages/gaussx-linalg",
            "commit": A,
        },
    }
    assert nightly.requirement("gaussx-linalg", found["gaussx-linalg"], B) == (
        f"gaussx-linalg @ git+https://github.com/jejjohnson/gaussx@{B}"
        "#subdirectory=packages/gaussx-linalg"
    )


def _result(status: str, *broken: str) -> dict:
    return {
        "consumer": "vardax",
        "commit": A,
        "upstreams": {"functax": {"from": A, "to": B}},
        "status": status,
        "broken": {repo: ["tests/test_a.py::test_b"] for repo in broken},
    }


OPEN = {"functax's main breaks vardax": 4, "functax's main breaks pyrox": 5}


@pytest.mark.parametrize(
    ("result", "issues", "expected"),
    [
        (_result("broken", "functax"), {}, [("create", "--title")]),
        (_result("broken", "functax"), OPEN, [("comment", "4")]),
        (_result("broken", "gaussx"), OPEN, [("close", "4"), ("create", "--title")]),
        (_result("green"), OPEN, [("close", "4")]),
        (_result("green"), {}, []),
        (_result("main-broken"), OPEN, []),
    ],
    ids=["new", "again", "another-upstream", "fixed", "green", "own-main-broken"],
)
def test_issue_changes(result: dict, issues: dict, expected: list) -> None:
    commands = nightly.issue_changes([result], issues, "run")
    assert [tuple(command[:2]) for command in commands] == expected

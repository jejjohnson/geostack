"""The parts of the nightly stack run that decide something, without a network."""

from __future__ import annotations

import importlib.util
import subprocess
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


def test_move_installs_into_the_library_environment(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Not into the script's own environment, nor with the library's own pins."""
    calls = []

    def run(command: list[str], **options: object) -> subprocess.CompletedProcess:
        calls.append((command, options["cwd"]))
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(nightly.subprocess, "run", run)
    (tmp_path / "pyproject.toml").write_text(
        '[tool.uv]\noverride-dependencies = ["functax[jax] @ git+x", "numpy<3"]\n'
    )
    locked = {
        "functax": {"repo": "functax", "folder": "", "commit": A},
        "gaussx": {"repo": "gaussx", "folder": "", "commit": A},
    }
    stack = {
        "functax": {"repo": "functax", "folder": "packages/functax", "commit": B},
        "gaussx": locked["gaussx"],
        "integrix": {"repo": "integrix", "folder": "", "commit": B},
    }
    assert nightly._move(tmp_path, locked, stack)
    ((command, cwd),) = calls
    assert cwd == tmp_path
    assert command[command.index("--python") + 1] == ".venv"
    moved = [part for part in command if "git+https" in part]
    assert moved == [nightly.requirement("functax", stack["functax"], B)]
    overrides = (tmp_path / ".stack-overrides.txt").read_text().splitlines()
    assert [line.split(" ")[0] for line in overrides] == [*stack, "numpy<3"]
    assert "--no-config" in command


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

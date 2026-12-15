# /// script
# requires-python = ">=3.12"
# dependencies = ["cyclopts>=4", "loguru>=0.7"]
# ///
"""Test the stack together: each library's unit tier with its upstreams at main.

A library pins its upstreams, so its own CI never sees what they have merged
since. ``test`` moves every stack package in one library's environment to the
main branch of its repository and runs the library's unit tier. When that
fails, the failing tests run again at the library's own lock and then with one
upstream moved at a time, which names the upstream that breaks it (rules X1 to
X3 of ``docs/design/testing_strategy.md``). ``report`` keeps one issue per
broken pair, and lists the pins that are over 30 days old (P3).

``.github/workflows/stack-nightly.yml`` runs it each night. By hand, for the
consumers of one library at a branch, before it releases a breaking change::

    gh workflow run stack-nightly.yml -f upstream=functax -f ref=my-branch
"""

from __future__ import annotations

import configparser
import json
import os
import re
import subprocess
import sys
import tomllib
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import cyclopts
from loguru import logger


ROOT = Path(__file__).resolve().parents[1]
OWNER = "jejjohnson"
NOT_OURS = {"georeader"}
LABEL = "downstream"
GIT = re.compile(
    rf"https://github\.com/{OWNER}/(?P<repo>[\w-]+?)(?:\.git)?"
    r"(?:\?(?P<query>[^#]*))?#(?P<commit>[0-9a-f]{40})"
)

app = cyclopts.App(help="Test the stack's libraries against each other's main.")


def _out(*command: str, cwd: Path = ROOT) -> str:
    return subprocess.run(
        command, cwd=cwd, check=True, capture_output=True, text=True
    ).stdout.strip()


def libraries() -> list[str]:
    """The stack's own libraries, from geostack's submodules."""
    modules = configparser.ConfigParser()
    modules.read(ROOT / ".gitmodules")
    names = {Path(modules[section]["path"]).name for section in modules.sections()}
    return sorted(names - NOT_OURS)


def locked(lock: dict[str, Any], consumer: str) -> dict[str, dict[str, str]]:
    """The repository, folder and commit of each stack package in a ``uv.lock``."""
    found = {}
    for package in lock.get("package", []):
        match = GIT.match(package.get("source", {}).get("git", ""))
        if match is None or match["repo"] == consumer:
            continue
        folder = re.search(r"subdirectory=([^&]+)", match["query"] or "")
        found[package["name"]] = {
            "repo": match["repo"],
            "folder": folder.group(1).replace("%2F", "/") if folder else "",
            "commit": match["commit"],
        }
    return found


def requirement(name: str, package: dict[str, str], commit: str) -> str:
    """The direct reference that installs ``name`` at ``commit``."""
    suffix = f"#subdirectory={package['folder']}" if package["folder"] else ""
    return f"{name} @ git+https://github.com/{OWNER}/{package['repo']}@{commit}{suffix}"


def members(repo: str, commit: str, work: Path) -> dict[str, dict[str, str]]:
    """The packages of ``repo`` at ``commit``, in the form ``locked`` returns.

    A package can have moved since a consumer was locked (gaussx became a
    workspace), so its folder is read at the commit that will be installed. The
    clone holds no files; git fetches each ``pyproject.toml`` when it is read.
    """
    clone = work / "upstreams" / repo
    if not clone.is_dir():
        options = ["--quiet", "--depth", "1", "--filter=blob:none", "--no-checkout"]
        url = f"https://github.com/{OWNER}/{repo}"
        _out("git", "clone", *options, url, str(clone))
    _out("git", "fetch", "--quiet", "--depth", "1", "origin", commit, cwd=clone)
    files = _out("git", "ls-tree", "-r", "--name-only", commit, cwd=clone)
    found = {}
    for file in re.findall(r"^(?:packages/[^/\n]+/)?pyproject\.toml$", files, re.M):
        text = _out("git", "show", f"{commit}:{file}", cwd=clone)
        name = tomllib.loads(text).get("project", {}).get("name")
        if name:
            folder = file.removesuffix("pyproject.toml").rstrip("/")
            name = re.sub(r"[-_.]+", "-", name).lower()
            found[name] = {"repo": repo, "folder": folder, "commit": commit}
    return found


# --- One library -------------------------------------------------------------


def _sync(library: Path) -> None:
    """Install the library as its own lock says."""
    table = tomllib.loads((library / "pyproject.toml").read_text(encoding="utf-8"))
    ci = table.get("tool", {}).get("geostack", {}).get("ci", {})
    arguments = ci.get("sync", ["--group", "dev"])
    subprocess.run(["uv", "sync", "--frozen", *arguments], cwd=library, check=True)


def _move(
    library: Path, packages: dict[str, dict[str, str]], stack: dict[str, dict[str, str]]
) -> bool:
    """Install the packages of the lock that ``stack`` holds at another commit.

    Args:
        library: The clone of the library, synced.
        packages: The stack packages in its lock.
        stack: Every stack package, at the commit it is to have.
    """
    moved = [
        requirement(name, stack[name], stack[name]["commit"])
        for name, package in packages.items()
        if name in stack and stack[name]["commit"] != package["commit"]
    ]
    lines = [requirement(name, p, p["commit"]) for name, p in stack.items()]
    # The overrides settle that each upstream pins the others at its own tags. The
    # library's own overrides hold stack packages at tags too, which uv rejects
    # beside ours, so --no-config leaves them out and the others are copied.
    table = tomllib.loads((library / "pyproject.toml").read_text(encoding="utf-8"))
    own = table.get("tool", {}).get("uv", {}).get("override-dependencies", [])
    kept = [line for line in own if re.split(r"[^\w.-]", line)[0] not in stack]
    overrides = library / ".stack-overrides.txt"
    overrides.write_text("\n".join([*lines, *kept]) + "\n", encoding="utf-8")
    # without --python, uv installs into the environment of this very script
    command = ["uv", "pip", "install", "--no-config", "--python", ".venv"]
    command += ["--overrides", overrides.name, *moved]
    return subprocess.run(command, cwd=library).returncode == 0


def _unit(library: Path, tests: list[str]) -> tuple[bool, list[str]]:
    """Run the library's unit tier, or ``tests`` of it: passed, and what failed."""
    reports = library / "ci-reports"
    for file in reports.glob("*.json"):
        file.unlink()
    env = {**os.environ, "CI": "true", "CI_NO_SYNC": "1", "CI_BUDGET": "0"}
    command = ["uv", "run", "--script", ".github/scripts/ci.py", "run", "unit", *tests]
    code = subprocess.run(command, cwd=library, env=env).returncode
    failed: list[str] = []
    for file in reports.glob("pytest-unit-*.json"):
        failed += json.loads(file.read_text(encoding="utf-8"))["failed"]
    return code == 0, sorted(set(failed))


@app.command
def test(
    consumer: str,
    work: Path,
    *,
    upstream: str | None = None,
    ref: str = "main",
    output: Path = Path("stack-report.json"),
) -> None:
    """Run ``consumer``'s unit tier with its upstreams moved, and name what breaks it.

    Args:
        consumer: The library to test, at its main.
        work: An empty folder for its clone.
        upstream: Move only this library; every upstream without it.
        ref: The branch or commit ``upstream`` moves to.
        output: Where to write the result.
    """
    library = work / consumer
    url = f"https://github.com/{OWNER}"
    _out("git", "clone", "--quiet", "--depth", "1", f"{url}/{consumer}", str(library))
    lock = tomllib.loads((library / "uv.lock").read_text(encoding="utf-8"))
    packages = locked(lock, consumer)
    repos = {package["repo"] for package in packages.values()}
    if upstream is not None:
        repos &= {upstream}
    heads: dict[str, str] = {}
    old: dict[str, str] = {p["repo"]: p["commit"] for p in packages.values()}
    # Every stack library, for the upstreams of an upstream that the lock lacks.
    for repo in {upstream} if upstream else {*libraries(), *repos} - {consumer}:
        listed = _out("git", "ls-remote", f"{url}/{repo}", ref)
        heads[repo] = listed.split()[0] if listed else ref
    latest = {repo: members(repo, heads[repo], work) for repo in sorted(heads)}
    heads = {r: heads[r] for r in sorted(repos) if heads[r] != old[r]}
    result: dict[str, Any] = {
        "consumer": consumer,
        "commit": _out("git", "rev-parse", "HEAD", cwd=library),
        "upstreams": {r: {"from": old[r], "to": heads[r]} for r in sorted(heads)},
        "status": "green",
        "broken": {},
    }

    def attempt(move: set[str], tests: list[str]) -> tuple[bool, list[str]]:
        _sync(library)
        stay = {n: p for n, p in packages.items() if p["repo"] not in move}
        stack = {n: p for r in latest if r not in old for n, p in latest[r].items()}
        for repo in move:
            stack |= latest[repo]
        if move and not _move(library, packages, stack | stay):
            return False, ["the packages do not install together"]
        return _unit(library, tests)

    passed, failed = attempt(set(heads), [])
    if not passed:
        tests = [name for name in failed if "::" in name]
        logger.warning("{} fails with every upstream at main: {}", consumer, failed)
        if not attempt(set(), tests)[0]:
            result["status"] = "main-broken"  # its own CI files that issue (R9)
        else:
            result["status"] = "broken"
            for repo in heads:
                alone, names = attempt({repo}, tests)
                if not alone:
                    result["broken"][repo] = names or failed
            if not result["broken"]:
                result["broken"]["several together"] = failed
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    logger.info("{}: {}", consumer, result["status"])


@app.command
def plan(upstream: str = "") -> None:
    """Print the libraries to test as a JSON list: all, or ``upstream``'s consumers."""
    chosen = []
    for name in libraries():
        (folder,) = ROOT.glob(f"references/*/{name}")
        lock = folder / "uv.lock"
        if not lock.is_file() or not (folder / ".github/scripts/ci.py").is_file():
            logger.warning("{} does not follow the testing standard yet", name)
            continue
        packages = locked(tomllib.loads(lock.read_text(encoding="utf-8")), name)
        if not upstream or upstream in {p["repo"] for p in packages.values()}:
            chosen.append(name)
    sys.stdout.write(json.dumps(chosen) + "\n")


# --- The report --------------------------------------------------------------


def title(consumer: str, upstream: str) -> str:
    """The title that identifies one broken pair."""
    return f"{upstream}'s main breaks {consumer}"


def issue_changes(
    results: list[dict[str, Any]], open_issues: dict[str, int], run: str
) -> list[list[str]]:
    """The ``gh issue`` commands that bring the issues in step with ``results``.

    A green night closes every issue of that consumer, and a pair that still
    fails gets a comment. A consumer whose own main is broken changes nothing.
    """
    commands = []
    for result in results:
        consumer = result["consumer"]
        if result["status"] == "main-broken":
            continue
        wanted = {title(consumer, repo): repo for repo in result["broken"]}
        for name, number in open_issues.items():
            if name.endswith(f"'s main breaks {consumer}") and name not in wanted:
                body = f"{consumer} passes with it again: {run}"
                commands.append(["close", str(number), "--comment", body])
        for name, repo in wanted.items():
            body = _edge_body(result, repo, run)
            if name in open_issues:
                commands.append(["comment", str(open_issues[name]), "--body", body])
            else:
                commands.append(
                    ["create", "--title", name, "--label", LABEL, "--body", body]
                )
    return commands


def _edge_body(result: dict[str, Any], repo: str, run: str) -> str:
    """What broke, between which commits, and who fixes it."""
    consumer = result["consumer"]
    lines = [
        f"{consumer} at {OWNER}/{consumer}@{result['commit']} passes its unit tests "
        f"with the versions it locks, and fails them with {repo} at its main.",
        "",
    ]
    ends = result["upstreams"]
    for name in [repo] if repo in ends else sorted(ends):
        span = f"{ends[name]['from']}...{ends[name]['to']}"
        lines.append(f"- {name}: https://github.com/{OWNER}/{name}/compare/{span}")
    lines += [f"- Run: {run}", "", "Failing tests:", ""]
    names = result["broken"][repo]
    lines += [f"- `{name}`" for name in names[:30]]
    if len(names) > 30:
        lines.append(f"- and {len(names) - 30} more")
    lines += [
        "",
        f"{repo} owns this break (rule X4): it fixes it, or files the change that "
        f"{consumer} needs before its next release. A night when {consumer} passes "
        "closes this issue.",
    ]
    return "\n".join(lines)


def stale_pins(max_days: int = 30) -> list[tuple[str, str, int]]:
    """(consumer, upstream, days) for a locked commit this far behind its upstream (P3).

    The age is from the locked commit to the upstream's newest tag.
    """
    rows, dates, newest = [], {}, {}

    def date(repo: str, ref: str) -> datetime:
        query = ".commit.committer.date"
        if (repo, ref) not in dates:
            text = _out(
                "gh", "api", f"repos/{OWNER}/{repo}/commits/{ref}", "--jq", query
            )
            dates[repo, ref] = datetime.fromisoformat(text).astimezone(UTC)
        return dates[repo, ref]

    def newest_tag(repo: str) -> datetime | None:
        if repo not in newest:
            query = (
                f'{{repository(owner:"{OWNER}",name:"{repo}"){{refs(refPrefix:'
                '"refs/tags/",first:1,orderBy:{field:TAG_COMMIT_DATE,direction:DESC})'
                "{nodes{name}}}}"
            )
            path = ".data.repository.refs.nodes[0].name // empty"
            tag = _out("gh", "api", "graphql", "-f", f"query={query}", "--jq", path)
            newest[repo] = date(repo, tag) if tag else None
        return newest[repo]

    for consumer in libraries():
        (folder,) = ROOT.glob(f"references/*/{consumer}")
        if not (folder / "uv.lock").is_file():
            continue
        lock = tomllib.loads((folder / "uv.lock").read_text(encoding="utf-8"))
        commits = {(p["repo"], p["commit"]) for p in locked(lock, consumer).values()}
        for repo, commit in sorted(commits):
            if (tag := newest_tag(repo)) is None:
                continue
            days = (tag - date(repo, commit)).days
            if days > max_days:
                rows.append((consumer, repo, days))
    return rows


@app.command
def report(results: Path, *, dry_run: bool = False, issues: bool = True) -> None:
    """File, update and close the ``downstream`` issues, and summarise the run.

    Args:
        results: The folder with every library's ``stack-report.json``.
        dry_run: Log the issue commands and run none.
        issues: Off for a run by hand, which tests a branch and not main.
    """
    found = [
        json.loads(file.read_text(encoding="utf-8"))
        for file in sorted(results.rglob("*.json"))
    ]
    run = os.environ.get("RUN_URL", "a local run")
    lines = ["## The stack at heads", "", "| Library | Result |", "| --- | --- |"]
    for result in found:
        detail = f": {', '.join(result['broken'])}" if result["broken"] else ""
        lines.append(f"| {result['consumer']} | {result['status']}{detail} |")
    if issues:
        listed = _out(
            *("gh", "issue", "list", "--label", LABEL, "--state", "open"),
            *("--limit", "200", "--json", "number,title"),
        )
        known = {item["title"]: item["number"] for item in json.loads(listed)}
        for command in issue_changes(found, known, run):
            logger.info("gh issue {}", " ".join(command[:3]))
            if not dry_run:
                subprocess.run(["gh", "issue", *command], cwd=ROOT, check=True)
        rows = stale_pins()
        lines += ["", "## Pins over 30 days old", ""]
        lines += [
            f"- {c} locks {u} {days} days behind its newest tag" for c, u, days in rows
        ]
        lines += [] if rows else ["None."]
    text = "\n".join(lines) + "\n"
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as file:
            file.write(text)
    sys.stdout.write(text)


if __name__ == "__main__":
    app()

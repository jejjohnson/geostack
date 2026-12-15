"""Measurements behind the testing-strategy design page.

`collect` captures the inputs: each library's pins and locks from local clones, and
its `ci.yml` runs and pull requests from the GitHub API. `report` computes every
number the page quotes from those captures and writes them as one JSON file.

    python docs/design/prototypes/testing_strategy.py collect <clones> <captures>
    python docs/design/prototypes/testing_strategy.py report <captures> <summary.json>

`<clones>` holds one clone per library, named as in `LIBRARIES`, each fetched with
its tags. The captures are megabytes of API responses and stay out of git; the
summary beside this script is what the page was written from.
"""

from __future__ import annotations

import json
import re
import subprocess
import tomllib
from collections import Counter, defaultdict
from pathlib import Path

import cyclopts
from loguru import logger


OWNER = "jejjohnson"
LIBRARIES = (
    "pipekit",
    "geotoolz",
    "plumax",
    "gaussx",
    "spectraldiffx",
    "radtrax",
    "filterax",
    "vardax",
    "pyrox",
    "gauss_flows",
    "geonnax",
    "kernellib",
    "functax",
    "argminax",
    "integrix",
    "geophysix",
    "radiomax",
    "manipy",
    "sesmax",
    "gridax",
    "tracerax",
    "diagnostix",
    "rbig",
)
GIT_URL = re.compile(
    r"https://github.com/[^/]+/([^?#]+?)(?:\.git)?(?:\?.*)?#([0-9a-f]{40})"
)
PYTHON = re.compile(r"3\.1\d")
SYSTEM = re.compile(r"ubuntu|macos|windows")

app = cyclopts.App(help=__doc__)


def run(*args: str) -> str:
    """Run a command and return its output; a failure stops the capture."""
    done = subprocess.run(args, capture_output=True, text=True, check=False)
    if done.returncode:
        raise RuntimeError(f"{' '.join(args)} failed: {done.stderr.strip()}")
    return done.stdout.strip()


def git(repo: Path, *args: str) -> str:
    return run("git", "-C", str(repo), *args)


def files_on_main(repo: Path, suffix: str) -> list[str]:
    listed = git(repo, "ls-tree", "-r", "--name-only", "origin/main")
    return [f for f in listed.splitlines() if f.endswith(suffix)]


def behind(repo: Path, commit: str) -> int | None:
    """Commits on main that ``commit`` lacks; None when the clone has no such commit."""
    if subprocess.run(
        ["git", "-C", str(repo), "cat-file", "-e", f"{commit}^{{commit}}"],
        capture_output=True,
    ).returncode:
        return None
    return int(git(repo, "rev-list", "--count", f"{commit}..origin/main"))


def pins(clones: Path) -> list[dict]:
    """The git sources in every `pyproject.toml` on each library's main."""
    rows = []
    for consumer in LIBRARIES:
        repo = clones / consumer
        for path in files_on_main(repo, "pyproject.toml"):
            data = tomllib.loads(git(repo, "show", f"origin/main:{path}"))
            sources = data.get("tool", {}).get("uv", {}).get("sources", {})
            for package, source in sources.items():
                for entry in source if isinstance(source, list) else [source]:
                    if "git" not in entry:
                        continue
                    upstream = re.sub(r"\.git$", "", entry["git"].rstrip("/"))
                    kind = next(
                        (k for k in ("rev", "tag", "branch") if k in entry), "head"
                    )
                    rows.append(
                        {
                            "consumer": consumer,
                            "package": package,
                            "upstream": upstream.split("/")[-1],
                            "kind": kind,
                            "ref": entry.get(kind, ""),
                        }
                    )
    return rows


def locks(clones: Path) -> list[dict]:
    """The stack commits that every `uv.lock` on each library's main installs."""
    rows = []
    for consumer in LIBRARIES:
        repo = clones / consumer
        for path in files_on_main(repo, "uv.lock"):
            lock = tomllib.loads(git(repo, "show", f"origin/main:{path}"))
            for package in lock.get("package", []):
                match = GIT_URL.match(package.get("source", {}).get("git", ""))
                if not match:
                    continue
                upstream, commit = match.groups()
                if upstream == consumer or upstream not in LIBRARIES:
                    continue
                rows.append(
                    {
                        "consumer": consumer,
                        "package": package["name"],
                        "upstream": upstream,
                        "commit": commit,
                        "behind": behind(clones / upstream, commit),
                    }
                )
    return rows


def gh_json(*args: str) -> list | dict:
    return json.loads(run("gh", *args) or "[]")


def ci_runs(repo: str, window: str) -> list[dict]:
    return gh_json(  # type: ignore[return-value]
        *("run", "list", "-R", f"{OWNER}/{repo}", "--workflow", "ci.yml"),
        *("--created", window, "--limit", "1000"),
        *("--json", "event,conclusion,createdAt,databaseId"),
    )


def pull_requests(repo: str, window: str) -> list[dict]:
    return gh_json(  # type: ignore[return-value]
        *("pr", "list", "-R", f"{OWNER}/{repo}", "--state", "all"),
        *("--search", f"created:{window}", "--limit", "500"),
        *("--json", "number,files"),
    )


def leg(name: str) -> tuple[str, str, str]:
    """Split a job name into the job, its Python and its operating system."""
    python = PYTHON.search(name)
    system = SYSTEM.search(name.lower())
    job = SYSTEM.sub("", PYTHON.sub("", name.lower()))
    job = re.sub(r"-latest|[ ,()]+", " ", job).strip()
    return (
        job,
        python.group(0) if python else "",
        system.group(0) if system else "ubuntu",
    )


def failed_legs(repo: str, runs: list[dict]) -> list[dict]:
    """For every failed run, each job's conclusion by Python and system."""
    rows = []
    for item in runs:
        if item["conclusion"] != "failure":
            continue
        path = f"repos/{OWNER}/{repo}/actions/runs/{item['databaseId']}/jobs"
        jobs = gh_json("api", f"{path}?per_page=100")
        groups: dict[str, dict[str, str]] = defaultdict(dict)
        for job in jobs.get("jobs", []) if isinstance(jobs, dict) else []:
            name, python, system = leg(job["name"])
            groups[name][f"{python}|{system}"] = job["conclusion"]
        rows.append({"repo": repo, "run": item["databaseId"], "groups": groups})
    return rows


@app.command
def collect(
    clones: Path,
    captures: Path,
    window: str = "2026-11-27..2026-12-10",
    matrix_since: str = "2026-09-12",
    only: list[str] | None = None,
) -> None:
    """Capture pins, locks, runs, pull requests and failed matrix legs."""
    captures.mkdir(parents=True, exist_ok=True)
    (captures / "pins.json").write_text(json.dumps(pins(clones)))
    (captures / "locks.json").write_text(json.dumps(locks(clones)))
    runs, prs, legs = {}, {}, []
    for repo in only or [*LIBRARIES, "geostack"]:
        runs[repo] = ci_runs(repo, window)
        prs[repo] = pull_requests(repo, window)
        long = ci_runs(repo, f">={matrix_since}")
        legs.append(
            {"repo": repo, "runs": len(long), "failed": failed_legs(repo, long)}
        )
        logger.info(
            "{}: {} runs, {} pull requests", repo, len(runs[repo]), len(prs[repo])
        )
    (captures / "runs.json").write_text(json.dumps(runs))
    (captures / "prs.json").write_text(json.dumps(prs))
    (captures / "matrix.json").write_text(json.dumps(legs))


def docs_only(pr: dict) -> bool:
    paths = [f["path"] for f in pr["files"]]
    return bool(paths) and all(
        p.endswith(".md")
        or (p.startswith("docs/") and not p.endswith((".py", ".ipynb")))
        for p in paths
    )


def lone_failures(groups: dict[str, dict[str, str]]) -> set[str]:
    """Which kind of leg failed while its sibling passed, in one run."""
    kinds = set()
    for legs in groups.values():
        split = {tuple(k.split("|")): v for k, v in legs.items()}
        passed = {k for k, v in split.items() if v == "success"}
        for (python, system), conclusion in split.items():
            if conclusion != "failure":
                continue
            others = [
                p for p, s in passed if s == system and p and python and p != python
            ]
            if others and all(python > p for p in others):
                kinds.add("newest_python_only")
            if system != "ubuntu" and (python, "ubuntu") in passed:
                kinds.add("macos_only")
    return kinds


@app.command
def report(captures: Path, summary: Path) -> None:
    """Compute the page's numbers from the captures."""
    runs = json.loads((captures / "runs.json").read_text())
    prs = json.loads((captures / "prs.json").read_text())
    sources = json.loads((captures / "pins.json").read_text())
    installed = json.loads((captures / "locks.json").read_text())
    matrix = json.loads((captures / "matrix.json").read_text())

    events = Counter(r["event"] for rs in runs.values() for r in rs)
    consumers = defaultdict(set)
    for row in [*sources, *installed]:
        if row["consumer"] != row["upstream"]:
            consumers[row["upstream"]].add(row["consumer"])
    pushes = {
        repo: [r["createdAt"] for r in rs if r["event"] == "push"]
        for repo, rs in runs.items()
    }

    def jobs(stamp: int) -> int:
        return sum(
            len({t[:stamp] for t in times}) * len(consumers[repo])
            for repo, times in pushes.items()
        )

    commits = defaultdict(set)
    for row in installed:
        commits[row["package"]].add((row["commit"], row["behind"]))
    lone = Counter()
    by_repo: dict[str, Counter] = defaultdict(Counter)
    for entry in matrix:
        for failed in entry["failed"]:
            for kind in lone_failures(failed["groups"]):
                lone[kind] += 1
                by_repo[kind][entry["repo"]] += 1

    out = {
        "ci_runs": {"total": sum(events.values()), **events},
        "pull_requests": {
            "total": sum(len(p) for p in prs.values()),
            "docs_only": sum(docs_only(pr) for p in prs.values() for pr in p),
        },
        "pin_sources": Counter(
            r["kind"] for r in sources if r["consumer"] != r["upstream"]
        ),
        "lock_commits": {
            package: {
                "commits": len(c),
                "behind": sorted(b for _, b in c if b is not None),
            }
            for package, c in sorted(commits.items(), key=lambda kv: -len(kv[1]))
            if len(c) > 1
        },
        "consumers": {u: len(c) for u, c in sorted(consumers.items())},
        "downstream_jobs": {
            "every_push": sum(len(t) * len(consumers[r]) for r, t in pushes.items()),
            "by_hour": jobs(13),
            "by_day": jobs(10),
            "nightly": len(LIBRARIES) * 14,
        },
        "matrix": {
            "runs": sum(e["runs"] for e in matrix),
            "failed": sum(len(e["failed"]) for e in matrix),
            **{k: {"runs": n, "by_repo": by_repo[k]} for k, n in lone.items()},
        },
    }
    summary.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    logger.info("wrote {}", summary)


if __name__ == "__main__":
    app()

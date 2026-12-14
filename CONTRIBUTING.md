# Contributing

This template uses a lightweight GitHub project scaffold so issues, PRs, and release waves stay consistent across research, implementation, and docs work.

## Development Setup

```bash
make install
```

Alternative full environment with pixi:

```bash
pixi install
```

## Quality Gates

Before opening a PR, run the checks for what you changed, from the repo root. The tests need the pixi environment (it installs the libraries from the submodules), so they run through `make`, not `uv run`:

```bash
make test        # every tier, as CI runs it on a PR to main
make test-unit   # the unit tier only: no submodules needed, a few seconds
make lint
make typecheck
```

A PR that only changes docs or `myst.yml` runs none of the tests in CI, and no workflow builds the docs on a PR, so run `make docs` yourself.

## What Runs On A Pull Request

Each check runs only on what the PR touches, so a docs PR waits for lint and the title check, not for the test suite.

- `ci.yml` runs only the test files whose area the PR changes. `tests/areas.py` maps each test file to the paths it reads: a change to `scripts/skill_tree.py` runs `test_skill_tree.py`, a moved submodule runs the checks over the whole stack, and a change to the environment, `pyproject.toml` or the test setup runs every file. A test that starts reading a new path adds it to its area there. The capability-layer jobs run only when the capability area changes. It runs on Ubuntu only; pushes to `main` run everything and add macOS.
- In a stack, the bottom PR (based on `main`) and the top PR run every tier; a PR in the middle runs only the unit tier (`.github/scripts/stack-position.sh`). To run every tier on a middle layer, run `gh workflow run ci.yml --ref <branch>`.
- `typecheck.yml` runs when `scripts/` or the environment changes; `experiment-report.yml` runs when the pipeline or any stage's command, dependency or parameter changes (its path filter lists them, and is kept in step with `dvc.yaml`), and `dvc-check.yml` when the pipeline, its configs or its scripts change; `notebooks.yml` when a notebook changes; `citation.yml` when `CITATION.cff` changes.
- Lint, CodeQL, the PR-title check and the labeller run on every PR.
- `claude-review.yml` runs only when the owner adds the `review:claude` or `review:claude-deep` label: the plugin's `review` skill reads the PR, the workflow posts its findings inline with one summary comment and a neutral "GeoStack review" check, and removes the label. Add the label again to review a new head. The design is [`docs/design/review_commands.md`](docs/design/review_commands.md).
- The design pages' prototype tests never run in CI; run them with `make test-prototypes` when you change a prototype or its page.
- `main` has no branch protection, so no check is required to merge.

## Label Taxonomy

This template uses a small label taxonomy for issue planning and PR routing.

- `type:*` identifies the work item kind: `epic`, `feature`, `design`, `refactor`, `chore`, `docs`, `bug`, `research`; a docs or research issue also carries a kind label: `docs:fix`, `docs:tutorial`, `research:survey`, `research:experiment`
- `area:*` identifies the repo surface: `engineering`, `testing`, `docs`, `data`, `models`, `experiments`, `code`
- `wave:*` identifies the release wave: `wave:0`, `wave:1`, ...
- `priority:*` identifies urgency: `p0`, `p1`, `p2`

Bootstrap the standard label set with:

```bash
make gh-labels
```

## Epic Model

An epic (`type:epic`) groups issues that ship together. Its children are native sub-issues, and an epic can sit under another epic, so a roadmap is an epic whose children are epics. The body says why the issues ship together, why they run in the order they do, and the gates between steps; it does not list the children, because the Sub-issues panel already does.

The issue templates in `.github/ISSUE_TEMPLATE/` are bug, feature, design, refactor, chore, docs-fix, docs-tutorial, research-survey, research-experiment and epic. Use them to keep issue bodies predictable.

## Relationships

Parents, children and blockers are GitHub's native links, applied after the issue is opened; the body does not repeat them as lists. The body keeps one `## Related` block at the bottom, for issues that give context but are not part of the work.

- Parent / child: use a sub-issue link
- Blocked by: use a typed dependency
- Blocks: apply the same link on the blocked issue
- Related: the `## Related` block only

Helper commands:

```bash
make gh-sub PARENT=<parent#> CHILDREN="<child1#> <child2#>"
make gh-block ISSUE=<issue#> BLOCKED_BY=<other#>
make gh-show ISSUE=<issue#>
```

The underlying helper is [.github/scripts/link-issues.sh](.github/scripts/link-issues.sh).

From Claude Code, the maintainer's personal `report` skill writes the issue body, following these templates, and the `gh-issue` skill files it over REST and applies the native sub-issue and blocked-by links. The `link-gh-issues` skill in this repo (`.claude/skills/`) applies links in bulk.

## Docs And Examples

- Documentation source lives in [docs](docs/)
- Notebooks live in [notebooks](notebooks/) (Jupytext `.py`) and [marimo_notebooks](marimo_notebooks/)
- Docs build locally with `make docs-serve` (or `pixi run -e docs docs-serve`)
- If a notebook produces figures for docs, save committed artifacts under `docs/images/<notebook_name>/`

## Commit And PR Conventions

- Use Conventional Commits for commit messages and PR titles
- Keep diffs surgical; avoid adjacent refactors
- Add or update tests for behavior changes
- Prefer explicit paths and checklists in issue bodies so work is easy to hand off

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

Before opening a PR, run the full local checks from the repo root:

```bash
uv run pytest -v
uv run --group lint ruff check .
uv run --group lint ruff format --check .
uv run --group typecheck ty check scripts
```

Equivalent Make targets:

```bash
make test-cov
make lint
make typecheck
```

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

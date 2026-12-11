---
title: "Testing across the stack: run what a change can break"
subtitle: "Design · area selection and shared tiers inside every repository, and a nightly run in geostack that tests each library against the main branch of everything it installs"
short_title: Testing strategy
description: "How the 23 stack repositories and geostack decide which tests a change runs. Inside a repository, each test file names the paths it reads and a pull request runs only the unit tests whose paths it touches; merges to main add the full matrix and a nightly run executes everything. Across repositories, geostack runs every library's unit tier each night with every stack package it installs moved to that package's main, and names the upstream that broke it. Measured on origin/main and the GitHub API on 11 December 2026."
date: 2026-12-11
keywords:
  - continuous integration
  - test selection
  - test tiers
  - stacked pull requests
  - downstream testing
  - git pins
  - geostack
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

11 Dec 2026 · draft for review

- **Status:** a proposal. Only geostack's own area selection exists, in [geostack#440](https://github.com/jejjohnson/geostack/pull/440); the questions at the end are open.
- **Repositories:** all 24. That is geostack, the 21 libraries it holds as submodules, and diagnostix and rbig, which it does not hold. georeader is a submodule too, but it belongs to spaceml-org and is out of scope.
- **Related:** [geostack#439](https://github.com/jejjohnson/geostack/pull/439) (test tiers and the `pins` and `prototype` markers in geostack), [geostack#440](https://github.com/jejjohnson/geostack/pull/440) (`tests/areas.py`), [geostack#310](https://github.com/jejjohnson/geostack/issues/310) (diagnostix as a submodule), vardax's [`stack-top.yml`](https://github.com/jejjohnson/vardax/blob/main/.github/workflows/stack-top.yml).

## Decision

A change runs the tests it can break, and nothing else. The stack applies this one rule at two scales.

Inside a repository, each test file names the paths it reads, in `tests/areas.py`. A pull request runs only the unit tests whose paths it touches, on one Python and Ubuntu. A merge to main runs the same selection on the full matrix, and a nightly run executes every test as the backstop for a wrong map.

Across repositories, geostack runs every library's unit tier each night. Each library is installed from its own lock, but every stack package it installs is moved to that package's main. When a library fails, the run retries it with one moved upstream at a time, so the report names the upstream that broke it.

| Scale | Today | After |
| --- | --- | --- |
| A docs-only pull request | the whole suite | the tests that read docs |
| A code pull request | the whole suite, often on two Pythons | the touched areas, one Python |
| A stack of pull requests | every layer, or no layer until it targets main | the top of the stack once |
| An upstream merge | tested by no consumer until a pin moves | every consumer by the next morning |

## Motivation

Every number below was measured on 11 Dec 2026, from each repository's `origin/main` and from the GitHub API. The window for runs and pull requests is 27 Nov to 10 Dec 2026, fourteen days.

### Inside a repository

**Every change runs the whole suite.** No library's `ci.yml` filters its triggers by path. geostack is the one exception, and only once #440 merges. In the window, the 24 repositories ran `ci.yml` 2,357 times: 1,671 runs for pull requests, 656 for pushes to main and 30 for schedules and manual runs.

**Docs-only pull requests pay full price.** Of 688 pull requests opened in the window, 57 changed only Markdown files or non-code files under `docs/`. One example is [gaussx#968](https://github.com/jejjohnson/gaussx/pull/968), which changed three READMEs. It ran the fast tier on Python 3.12 (13 min) and 3.13 (15 min), the no-x64 job (6 min) and the gaussx-linalg package job (5 min), about 39 runner-minutes. Of its test files, only `tests/test_readme.py` reads a README.

**Stacks are handled three ways.** Eleven repositories test only pull requests into main, so the layers of a stack run nothing until they are retargeted. Eleven others test every pull request, so every layer runs the full suite. vardax alone uses a stack rule. The template's `stack-position.sh` is copied into 22 of the 23 libraries, but no workflow calls it. Fifteen of the 23 libraries do not cancel a run that a newer push has superseded.

**The matrix runs on every pull request.** Nineteen of the 23 libraries list two Python versions in their test matrix, and four of them (gridax, rbig, spectraldiffx, vardax) add macOS. 21 libraries already mark `slow` and `integration` tests, so the tiers exist; what differs from repository to repository is when each tier runs.

### Across repositories

**Each library tests against its own copy of the others.** Libraries take stack packages as git pins. Their `pyproject.toml` files hold 132 git sources (112 by `tag`, 19 by `rev` and one with no ref), plus direct `@ git+` URLs in the dependency lists. The lock files resolve these to different commits of the same upstream.

| Package | Commits installed across locks | Behind main |
| --- | --- | --- |
| pipekit-ops | 7 | 2 to 80 commits |
| functax | 6 | 2 to 65 |
| pipekit-array | 6 | 2 to 80 |
| integrix | 5 | 3 to 35 |
| diagnostix, gridax | 4 each | 1 to 22, 1 to 37 |
| gaussx | 2 | 17, and 110 |

**Some locks predate a split.** The gaussx at 110 commits behind is the single package from before the three-package split; radiomax and tracerax install it through their locks. vardax commits no lock, so its CI resolves its pins afresh on every run.

**Nothing tests a library's consumers.** No workflow in the 23 libraries listens for `repository_dispatch` or `workflow_run`. The only scheduled job that installs newer dependencies is gaussx's `latest-deps.yml`, which upgrades third-party packages. A change to functax, which 18 repositories install, therefore reaches its consumers only when each one moves its pin. If that pin move fails, it does not say which upstream commit caused the failure.

**geostack is where the stack already meets.** Its pixi environments install every library editable from its submodule, and they override the libraries' own pins. Its submodules sit between 0 and 12 commits behind each library's main (geostack b5ee97e, 11 Dec). Even so, geostack's tests only check its pages and indexes against the libraries; it runs none of the libraries' own tests.

**The map has two holes.** diagnostix is installed by six repositories but is not a submodule; [#310](https://github.com/jejjohnson/geostack/issues/310) is open. rbig is pinned by gauss_flows and appears nowhere in geostack.

## User stories

1. A README edit in gaussx runs `test_readme.py` and the lint gates, and nothing else.
2. A change to `packages/gaussx-infer` runs the tests of gaussx-infer, plus the tests of the workspace packages that import it.
3. A five-layer stack runs its suite once, on the top layer. A lower layer runs its own suite only when it has commits that the top layer lacks.
4. After a gaussx merge, the next morning's report says which of the 15 repositories that install gaussx fail at gaussx's main, and that gaussx is the reason.
5. Before moving plumax's pin on pipekit-ops, a manual run says whether plumax passes at pipekit's main.
6. A pull request that changes numerics can ask for every tier, on every Python, with one label.

## Inside a repository

### Areas

`tests/areas.py` maps each test file to the glob patterns of the paths it reads. geostack's version in #440 is the reference implementation.

- **Selection.** A test runs when its own file changed, when a changed path matches its area, or when it has no area. A change to anything in `EVERYTHING` (the lock, `pyproject.toml`, `conftest.py`, `areas.py`, the CI workflow) runs every test.
- **Guard.** `tests/test_areas.py` fails when a test file has no entry, so a new test is never silently skipped.
- **Granularity.** In a workspace an area is a package: a change under `packages/<p>/` selects the tests of `<p>` and of the workspace packages that depend on it. In a single-package repository an area is the source tree as a whole. A finer area is worth writing only for a test file that is measured as slow.
- **Where the gain is.** Most library tests read the source, so a source change still runs most of the suite. The saving comes from every change that is not source: docs, READMEs, skills and plugin cards, notebooks, workflow files outside `ci.yml`.

### Tiers

The markers stay as they are: unmarked tests are the unit tier, and `slow` and `integration` keep their meaning. `prototype` is added only where a repository has design prototypes, as geostack does.

| Tier | Pull request | Merge to main | Nightly |
| --- | --- | --- | --- |
| Unit, touched areas | Python 3.12, Ubuntu | every Python, and macOS where the repository tests it | |
| Slow and integration, touched areas | with the `ci:full` label | every Python | |
| Everything | | | every Python and OS |
| Prototype | never | never | never; `make test-prototypes` |

A merge-to-main failure is fixed forward, as it is today. The nightly run catches what a wrong area map misses within a day.

### Stacks

Every repository uses vardax's covered rule. Under it, a pull request skips its suite only when an open pull request stacked on it already contains its head commit, so a layer with new commits always runs. `ci.yml` triggers on pull requests to any base. The `branches: [main]` filters and the unused `stack-position.sh` go. Every test workflow cancels superseded runs on pull requests and accepts `workflow_dispatch`, so a skipped layer can be run on demand.

geostack's #440 uses `stack-position.sh`, which tests the bottom and the top of a stack. It moves to the covered rule with the others.

## Across repositories

### Nightly stack at heads

One workflow in geostack runs a matrix over the 23 libraries each night.

```mermaid
flowchart TD
  A["Library C at its main"] --> B["uv sync --frozen: C's own lock"]
  B --> D["Move every stack package in C's environment to its repository's main"]
  D --> E{"C's unit tier"}
  E -- passes --> G["Green: record the commits tested"]
  E -- fails --> F{"C's unit tier at its own lock"}
  F -- fails --> H["C's main is broken: C's own CI owns it"]
  F -- passes --> I["Move one changed upstream at a time"]
  I --> J["Report the edge: upstream U at commits a..b breaks C"]
```

1. **Install.** Check out C at its main and run `uv sync --frozen`; vardax, which has no lock, runs `uv sync`. C's own test dependencies come with it.
2. **Move to heads.** For each package in the environment that resolves from a stack repository, install that repository's main with `uv pip install --no-deps`.
3. **Run.** Run the unit tier, `-m "not slow and not integration"`.
4. **Attribute.** When C fails, rerun it at its own lock. If that fails too, C's main is broken and its own CI owns the failure. Otherwise, rerun with only one upstream moved at a time, for each upstream whose main changed since C's last green night. The upstream that fails alone is the broken edge.
5. **Report.** Each broken edge gets one issue in geostack, labelled `downstream`, naming the upstream's commit range. The next night updates it, and the next green night closes it.

### Why nightly, and not on every merge

The alternatives were costed from the window's pushes to main and from the consumer lists in the locks.

| Trigger | Consumer jobs in 14 days | Names the upstream |
| --- | --- | --- |
| Every push to main | 3,607 | yes |
| Pushes batched by hour | 1,645 | yes |
| Daily, consumers of what moved | 653 | yes |
| Nightly, every library at heads | 322, plus reruns on failure | yes, through step 4 |

A per-merge trigger would launch more jobs than all of today's `ci.yml` runs (2,357). The whole stack shares one account's limit on concurrent jobs, so those runs would queue behind everyday pull requests. The nightly run costs about a seventh of that, and in exchange a break surfaces the next morning rather than within the hour. It also catches a break that only appears when two upstream changes meet.

### On demand, before a pin move or a release

The same workflow accepts `workflow_dispatch` with a library and a ref. It then runs only that library's consumers, with only that library moved. This is the check to run before a breaking release, or before moving a pin.

### Why in geostack

geostack already holds the libraries as submodules and computes their dependency graph, so one workflow replaces 23. Every repository is public, so the run only reads them and needs no token. A trigger from each upstream would need a secret with write access to geostack in every library.

### Pins stay

Consumers keep pinning by tag, and their own CI stays reproducible. The nightly report says whether a pin move is safe before anyone makes it. A red edge is fixed upstream, or by a follow-up in the consumer before its next pin move.

### Complete the map

diagnostix becomes a submodule ([#310](https://github.com/jejjohnson/geostack/issues/310)). rbig needs a decision; see the open questions.

## Rollout

1. **The template.** pypackage_template gets `tests/areas.py` and its guard test, the scope job, the covered rule, cancellation, `workflow_dispatch` and the tier table above.
2. **gaussx as the pilot.** It has the docs-commit case and the longest unit tier. Measure a docs-only pull request and a source pull request before and after.
3. **The other libraries.** Sync the template, one pull request per repository, each with its own area map.
4. **geostack.** Move #440 to the covered rule, add diagnostix as a submodule, then add the nightly workflow and its script.
5. **On demand.** Add the `workflow_dispatch` inputs to the nightly workflow.

## Open questions

1. **The opt-in label.** `ci:full` is a placeholder name. Should a change to numerics opt in by label, or by area, for example any change under a `solvers/` directory?
2. **Where a broken edge is reported.** The proposal is an issue in geostack. An issue in the consumer is closer to the code that has to change, but it would mean a bot that writes to 23 repositories.
3. **vardax's lock.** Committing `uv.lock` would make vardax's step 1 the same as everyone else's. Is there a reason it is ignored?
4. **rbig.** Should it become a submodule of geostack? gauss_flows is its only consumer in the stack.
5. **The pull-request Python.** The proposal uses the lowest supported version, 3.12. rbig supports 3.10.

## How this was measured

- **Pins and locks.** Every `pyproject.toml` and `uv.lock` on each library's `origin/main`, parsed with `tomllib`. A commit's distance is `git rev-list --count <commit>..origin/main` in the upstream's checkout.
- **Workflows.** Each `ci.yml` on `origin/main`, parsed for its triggers, concurrency and matrix, and every workflow file searched for `repository_dispatch`, `workflow_run` and schedules.
- **Runs and pull requests.** `gh run list --workflow ci.yml` and `gh pr list --search created:2026-11-27..2026-12-10` for each repository. A pull request counts as docs-only when every changed path ends in `.md`, or sits under `docs/` and is neither `.py` nor `.ipynb`.
- **Costs.** For each library: its pushes to main in the window, or the distinct hours or days that had one, times the number of repositories whose lock or pins install it, summed over the libraries. The nightly figure is 23 libraries times 14 nights.

---
title: "Testing strategy: one standard for every repository"
subtitle: "Design · the tiers, the markers, what runs when, how stack packages are pinned, how the stack is tested together, and the check that keeps all 24 repositories the same"
short_title: Testing strategy
description: "The testing standard for geostack and the 23 libraries of the stack, as numbered rules. Six tiers with the same marker names everywhere; one table that says which tier runs on a pull request, on a merge, each night and each week; a change-class rule so a docs commit runs only docs tests; one rule for stacked pull requests; one way to pin stack packages; a nightly run in geostack that tests every library against the others' main; and a conformance test in geostack that fails when a repository drifts from the standard."
date: 2026-12-12
keywords:
  - testing strategy
  - test tiers
  - pytest markers
  - continuous integration
  - stacked pull requests
  - git pins
  - downstream testing
  - conformance
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

12 Dec 2026 · agreed on 15 Dec 2026 · the proof tier added on 22 Dec 2026

- **Status:** agreed on 15 Dec 2026; the owner's decisions are at the end. geostack's own selection (#440) and geobench's split ([geobench#58](https://github.com/jejjohnson/geobench/pull/58)) are built; the rest follows the [rollout](#rollout).
- **Scope:** geostack and the 23 libraries: its submodules, except georeader. geobench and geoknowledge use the libraries and are not libraries themselves: they follow the tiers and the table of R1, and they stay out of the nightly run and the conformance test. georeader belongs to spaceml-org and is out of scope.
- **Related:** [geostack#439](https://github.com/jejjohnson/geostack/pull/439) and [geostack#440](https://github.com/jejjohnson/geostack/pull/440) (geostack's own tiers and selection), [geostack#310](https://github.com/jejjohnson/geostack/issues/310) (diagnostix as a submodule), vardax's [`stack-top.yml`](https://github.com/jejjohnson/vardax/blob/main/.github/workflows/stack-top.yml).

## The strategy

Four principles, and every rule below follows from one of them.

1. **A change runs the tests it can break, and no others.** A docs commit runs docs tests. A source commit runs the unit tests of its package. Nothing runs twice for the same commit.
2. **Speed decides the tier, and the tier decides when a test runs.** Fast tests gate the pull request. Slow tests gate the merge. The most expensive tests run on a schedule. No test is in two tiers.
3. **Every repository is the same.** The same marker names, the same workflow and job names, the same commands and the same triggers. Knowing one repository means knowing all of them, and a difference is a defect.
4. **The stack is tested together, on purpose.** Libraries pin each other for reproducible CI, and one run tests them all at their heads, so a break is found by the next morning and not at the next pin move.

The standard lives in pypackage_template and is synced from there. A test in geostack reads every library and fails when one has drifted ([Enforcement](#enforcement)).

## The tiers

**T1. Six tiers, with these marker names in every repository.**

| Tier | Marker | What belongs in it |
| --- | --- | --- |
| Unit | none | offline, deterministic, at most 5 s per test |
| Docs | `docs` | reads a README, a docs page, a notebook or a skill card |
| Slow | `slow` | correct but over the unit budget: convergence, large sizes, long compiles |
| Integration | `integration` | an end-to-end workflow, or two or more stack libraries used together |
| Validation | `validation` | compares with a reference outside the repository: published numbers, data, another implementation |
| Proof | `proof` | a claim about the code that Lean proves, through [noether](https://github.com/pmocz/noether) |

- **T2. A test has exactly one tier.** An unmarked test is a unit test. `slow`, `integration`, `validation` and `proof` never combine; a slow end-to-end test is `integration`.
- **T3. The unit budget is 5 s, and it is enforced.** In CI, the template's pytest plugin `ci_tiers.py` times every unit test. The job summary lists each one over the budget, and a test fails only above 10 s, twice the budget, and only when the pull request changes its file. The margin is there for two reasons that gaussx showed. The same commit passed in one run and had three tests at 5.5 to 5.7 s in the next, on a slower runner. And JAX compiles a shared function for the first test that needs it, so moving one test out of the tier can push an untouched one over the budget. The plugin also fails a unit test that reads a docs file, because a docs pull request would skip that test. The number allows for JAX compilation, which a 1 s budget would not. A test over budget is made smaller or marked `slow`; the budget is not raised.
- **T4. Unit tests are offline.** No network, no downloaded data, no file outside the test's temporary directory. A test that needs any of these is `validation`.
- **T5. Markers are strict.** `--strict-markers` is in every `addopts`, so a misspelt marker fails collection.
- **T6. Other markers describe a capability, never a tier.** `x64_only` in gaussx and `jax` or `xarray` in diagnostix say what a test needs, and they stay. Markers that name a tier under another word are renamed: `fast` in functax goes (unmarked is the unit tier), and `statistical` in rbig and `oracle` in diagnostix become `validation`.
- **T7. A prototype is not a tier.** geostack's `prototype` tests rerun a design page's script. They never run in CI, and no library has them.
- **T8. Proofs live in the library that owns the code,** in `tests/proofs/`, with the parts finished by hand in `lean/Noether/Proofs/`. A library without proofs registers no `proof` marker and runs no proof job. A proof holds for every value of the arrays but treats numbers as exact, so it never replaces the numerical test of the same property. Each group of claims has one that is false and must fail. noether is pinned to one version in a `proof` dependency group, so no other tier installs it. A pull request proves only what it changed: CI traces every claim before and after the change, in seconds and without Lean, and compares the Lean statements. So a shared helper reaches every claim above it, and a refactoring that computes the same reaches none. A new version of noether proves them all. In CI, a proof that is skipped, because Lean is missing, fails.

## What runs when

**R1. One table, the same in every repository.**

| Event | Tiers | Python | OS |
| --- | --- | --- | --- |
| Pull request | unit and docs, by change class | 3.12 | Ubuntu |
| Pull request with the `ci:full` label, from its next push or re-run | adds slow and integration | 3.12 | Ubuntu |
| Pull request that changes the source, the proofs or the dependencies | adds the proofs whose statement changed (T8); with the `ci:proof` label, all of them | 3.12 | Ubuntu |
| Merge to main | unit, docs, slow, integration | 3.12 | Ubuntu |
| Weekly | everything, validation included | 3.12 and the newest; proofs on 3.12 | Ubuntu, and macOS where declared; proofs on Ubuntu |
| Nightly, in geostack | unit, with the stack at heads | 3.12 | Ubuntu |

**R2. The change class decides what a pull request runs.** The scope job sorts the changed paths into classes, and the classes are the same everywhere.

| Change class | Paths | Runs |
| --- | --- | --- |
| Meta | `.github/` outside the test workflows, `LICENSE`, issue templates | lint only |
| Docs | `docs/`, `*.md`, `notebooks/`, `plugins/`, `myst.yml` | `-m docs` |
| Source | `src/`, `packages/<p>/`, `tests/` | unit and docs of the package, and the proofs that changed |
| Proof | `tests/proofs/`, `lean/`, the `proof` dependency group | the proofs that changed |
| Everything | `pyproject.toml`, the lock file, `pixi.toml`, `conftest.py`, the test workflows, and any path no other class names | every unit and docs test |

For `pyproject.toml` and the lock file, the content decides. A change that no test can see is docs: the package's own version, the `docs`, `lint` and `typecheck` groups, the developer tools, and the settings of ruff, ty and poe. The `__version__` line that a release writes in `__init__.py` is docs as well, as long as nothing else in the file changed. A release or a newer ruff therefore runs no unit test. The scripts that build the docs, and the tests of those scripts, are docs too.

- **R3. In a workspace, the class is per package.** A change under `packages/<p>/` runs the tests of `<p>` and of the workspace packages that depend on it.
- **R4. A repository whose tests read many kinds of path keeps a map.** geostack is the only one today: `tests/areas.py` maps each test file to the paths it reads, and a guard test fails when a test file has no entry.
- **R5. A merge to main is not selected.** It runs the four tiers that R1 lists for it. It is the gate that R2 cannot get wrong.
- **R6. Lint, format and type checks run on every pull request,** whatever the class and whatever the base.
- **R7. Coverage is measured once,** on the unit tier of the pull request. Each repository's `fail_under` only goes up.
- **R8. The target for a pull request is ten minutes of waiting.** A unit tier that takes longer is split into shards, as plumax and gauss_flows do; it is not moved to a later event.
- **R9. A failed run on main files an issue.** When the merge run or the weekly run fails, the workflow opens one issue in the repository, labelled `ci-failure`. The issue names the failing tests, the tier, the Python and operating system, the commit and the pull request that merged it. A later failure of the same tier in the same environment adds a comment instead of a second issue. The issue closes when a run on main executes that same tier on that same Python and operating system and passes. A green merge run on Ubuntu therefore closes neither an issue that the weekly run opened for a validation test nor one it opened for a macOS failure. This is what makes it safe to run slow tests after the merge: a break on main is fixed forward, and it cannot go unnoticed.

## Versions and operating systems

- **V1. One Python floor for the whole stack: 3.12.** Every library sets `requires-python = ">=3.12"`, and rbig drops 3.10. Pull requests, merges and the nightly run test on the floor only, because the floor is the version that newer syntax and newer standard-library calls break.
- **V2. The newest Python is tested weekly.** It catches deprecations before they become errors, and nothing in it needs to gate a pull request.
- **V3. Ubuntu is the only operating system on a pull request and a merge.**
- **V4. macOS is tested weekly, and only where a repository declares it** in `[tool.geostack.ci]` (C5). vardax and gridax declare it, for the reason below. spectraldiffx and rbig drop it.

The matrix was counted before it was cut. Between 12 Sep and 12 Dec 2026 the 24 repositories ran `ci.yml` 9,272 times (the newest 1,000 runs of each), and 1,158 runs failed. In 9 of them the newest Python failed while the lowest passed on the same commit, under 0.1 % of all runs; their logs have expired, so they could not be told apart from flaky tests. In 18 of them macOS failed while Ubuntu passed, all in vardax (12) and gridax (6), and the logs that remain show real numerical differences: closed-form oracle tests off tolerance and a linear solve that returned non-finite values. macOS therefore finds something in those two libraries, and a weekly run is enough to find it. gridax's weekly macOS run failed five weeks in a row, from 19 Oct to 16 Nov, with no issue filed; R9 exists so that this cannot happen again.

## Stacked pull requests

- **S1. Tests trigger on a pull request to any base.** No `branches: [main]` filter.
- **S2. A stack runs its suite once, at the top.** A pull request skips its suite only when an open pull request stacked on it already contains its head commit. This is vardax's covered rule, and `stack-top.yml` is the one implementation. The pull request that runs for others selects for them too: its change classes (R2) are computed from the diff against the base of the lowest pull request it covers, so a docs-only top layer still runs the unit tests of a source change below it. `stack-position.sh` is removed.
- **S3. A newer push cancels the older run** on a pull request. Runs on main are never cancelled.
- **S4. Every test workflow accepts `workflow_dispatch`,** so a skipped layer or an extra tier can be run by hand.

## Pins between stack libraries

- **P1. A pin names a release tag.** `tag = "…"` in `[tool.uv.sources]` is the usual form. `rev = "<tag>"` is equivalent, and so is an `@ git+…@<tag>` URL, which a library needs when pip installs it without reading `[tool.uv.sources]`. A bare commit, a branch and a missing ref are not pins.
- **P2. Every library commits `uv.lock`,** vardax included, and CI installs with `uv sync --frozen`. What CI tested is what the lock says.
- **P3. A pin is at most 30 days behind its upstream's newest tag.** The nightly run lists the pins that are older. The list is a report, not a gate.
- **P4. A breaking release names its consumers.** Its pull request links the on-demand run of X2 for each consumer, so the breaks are known before the tag exists.
- **P5. geostack's submodules move at least once a week.**

## The stack together

**X1. geostack runs every library's unit tier each night with the stack at heads.**

```mermaid
flowchart TD
  A["Library C at its main"] --> B["uv sync --frozen: C's own lock"]
  B --> D["Move every stack package in C's environment to its repository's main"]
  D --> E{"C's unit tier"}
  E -- passes --> G["Green: record the commits tested"]
  E -- fails --> F{"C's unit tier at its own lock"}
  F -- fails --> H["C's main is broken: C owns it"]
  F -- passes --> I["Move one upstream at a time: each one whose main differs from C's lock"]
  I --> J["Report the edge: U from C's locked commit to U's main breaks C"]
```

- **X1a. Attribution compares with the lock, not with last night.** The one-at-a-time step moves every upstream whose main differs from the commit C's lock installs. An upstream that has not moved since the last green night is still tried, because C itself may have changed to use something that upstream's main no longer has. The range the report names runs from C's locked commit to the upstream's main.
- **X2. The same workflow runs on demand** for one library and one ref. It runs that library's consumers with only that library moved. It is the check before a breaking release (P4) and before a pin move.
- **X3. A broken edge is one issue in geostack,** labelled `downstream`, that names the consumer and the upstream's commit range. A green night for that consumer closes it.
- **X4. The upstream owns the break.** It fixes the break, or it files the change its consumer needs before its next release.
- **X5. The map is complete.** Every stack library is a geostack submodule, diagnostix ([#310](https://github.com/jejjohnson/geostack/issues/310)) and rbig included.

Nightly was chosen over a run on every merge by cost. From the pushes to main between 27 Nov and 10 Dec 2026, a run per merge would have launched 3,607 consumer jobs, more than the 2,357 `ci.yml` runs of all 24 repositories in the same fourteen days. The nightly run launches 322.

## Writing tests

- **W1. A bug fix arrives with the test that fails without it.**
- **W2. Incidental randomness uses a fixed seed.** A test of a random procedure bounds its statistic by its own sampling distribution, and a comment says where the bound comes from.
- **W3. Warnings are errors,** and `xfail_strict = true`. The rollout sets the second in every repository. A repository takes up the first in a pull request of its own, because each warning it raises has to be read first.
- **W4. A flaky test is fixed or deleted.** No rerun plugin, and no retry loop in a workflow.
- **W5. Every claim that a doc makes in code is tested in the docs tier:** the README quickstart, the code blocks of the mathematical reference, and notebooks that must stay in step with their source.

## The same in every repository

**C1. The names are fixed.**

| Thing | Name |
| --- | --- |
| Test workflow | `ci.yml`, named "Tests" |
| Its jobs | `scope`, `unit`, `docs`, `extended` (slow and integration), `proof` |
| Weekly workflow | `full-tests.yml` |
| Stack rule | `stack-top.yml` |
| Commands | `test` (unit), `test-docs`, `test-extended` and `test-all`, as `poe` tasks (B3); `test-proofs` in a library that has proofs |

- **C2. CI calls the same commands a developer does.** `uv run poe test` and the workflow both run `.github/scripts/ci.py run unit`; a workflow does not spell out its own pytest line.
- **C3. The Python floor is read from `requires-python` in `pyproject.toml`.** No workflow lists versions of its own.
- **C4. The template is the only place a rule changes.** A change to the standard is a pull request there, then a sync to every repository. A repository never edits its copy alone.
- **C5. A real difference is declared.** A repository that needs one (macOS support, shards, an x64 job) records it in a `[tool.geostack.ci]` table in its `pyproject.toml`, and the workflow reads it from there.

## Packaging and docs

Agreed on 15 Dec 2026. These rules make every library install, lint, type-check and publish its docs in the same way.

- **B1. The code lives in `src/<package>/`,** or in `packages/<p>/src/<package>/` in a workspace, and ships a `py.typed` file. Tests then run against the installed package, and a library that imports this one sees its types.
- **B2. Developer tools are dependency groups, never extras.** An extra is part of the published package, so it lists only what a user of the library needs.
- **B3. The commands are `poe` tasks in `pyproject.toml`,** with the same names everywhere: `install`, `lint`, `format`, `format-check`, `typecheck`, the four test commands, `docs` and `docs-serve`. geostack, geobench and geoknowledge need conda packages, so there the same names are `pixi` tasks. A repository has one runner, never both, and no repository has a `Makefile`.
- **B4. ruff selects at least the template's rules** (`E`, `F`, `I`, `UP`, `B`, `SIM`, `RUF`). A library may add rules and may ignore one with its reason.
- **B5. ty checks the package on every pull request.**
- **B6. MyST builds the prose and Zensical builds the API reference.** `docs/myst.yml` lists the pages that mystmd builds. Zensical reads `mkdocs.yml` and renders the docstrings at `/reference/`. `scripts/build_docs.py` joins the two and fails on a broken link. A workflow deploys the result to GitHub Pages; nothing pushes to a `gh-pages` branch. Material for MkDocs reached end of life on 5 Nov 2026.

## Enforcement

- **E1. A conformance test in geostack.** `tests/test_ci_conformance.py` reads each submodule's `pyproject.toml`, commands and workflows, and checks every rule here that a file can show: T1, T5, T6, T8 (the marker), V1, V4, S2, P1, P2, C1 and B1 to B6. T3, R1, R9, S1 to S4 and C3 are in the files that every repository copies from the template, so one digest of those files checks them all. While the proof tier is tried in gridax (decision 7), the test accepts two digests: the files with the tier, and the files without it.
- **E2. Its exceptions list only shrinks.** A repository that does not yet conform sits in a `KNOWN` list with its reason, as the dependency graph's does. The test reads each library at its submodule pin, so a library leaves the list when its submodule moves. The test fails on a new entry and on an entry that no longer applies.
- **E3. The plugin `ci_tiers.py` enforces T3** in each repository, and strict markers enforce T5.
- **E4. The nightly run reports P3** and files X3.
- **E5. The merge and weekly workflows file R9.**

## Where the repositories are today

Measured on 11 Dec 2026 on each library's `origin/main`. This is the starting `KNOWN` list. The script that makes every count on this page is [`prototypes/testing_strategy.py`](./prototypes/testing_strategy.py): `collect` captures the pins, the locks and the GitHub API responses, and `report` computes the numbers from them into [`prototypes/testing_strategy.json`](./prototypes/testing_strategy.json), which is committed beside it.

| Rule | Conform today, of 23 libraries |
| --- | --- |
| T1: `slow` and `integration` registered | 21 |
| T1: `docs` and `validation` registered | 0, and 1 (plumax) |
| R2: a pull request selects by change class | 0 |
| V3: Ubuntu only on a pull request | 19 |
| S1: tests on a pull request to any base | 12 |
| S2: the covered rule | 1 (vardax) |
| S3: superseded runs cancelled | 8 |
| S4: `workflow_dispatch` | 3 |
| P1: pinned by `tag` only | 112 of 132 `[tool.uv.sources]` entries; argminax, geonnax and integrix also pin with `@ git+` URLs, which this count leaves out |
| P2: `uv.lock` committed | 22 (not vardax) |
| X1: consumers tested at heads | 0 |

Three measurements show what the gaps cost. [gaussx#968](https://github.com/jejjohnson/gaussx/pull/968) changed three READMEs and ran about 39 runner-minutes of tests, of which only `tests/test_readme.py` reads a README. The locks install seven different commits of pipekit-ops and six of functax, between 2 and 80 commits behind main. radiomax and tracerax still lock the single gaussx package from before its split, 110 commits behind.

## Rollout

1. **Agree the rules.** This page, with the decisions below.
2. **The template, as an open pull request.** pypackage_template gets the markers, the budget hook, the scope job, `stack-top.yml`, the fixed names and the task names.
3. **gaussx first.** It has the docs-commit case and the longest unit tier. Measure a docs pull request and a source pull request before and after. The template merges once gaussx works, because a mistake in it would be copied to every other library.
4. **The conformance test.** geostack gets E1 with every other library in `KNOWN`. From here the gap is visible and can only shrink.
5. **The other libraries,** one pull request each, lowest tier of the dependency graph first. Each one leaves `KNOWN` when geostack's submodule moves to it.
6. **The stack together.** diagnostix and rbig become submodules, then the nightly run and its on-demand form.

## Decisions

Made by the owner on 12 Dec 2026.

1. **The unit budget is 5 s (T3),** because of JAX compilation.
2. **Slow and integration tests run at the merge (R1),** and R9 files an issue when they break main.
3. **A pin may be 30 days old (P3),** and the list of older pins is a report, never a gate.
4. **A broken edge is filed in geostack (X3).**
5. **vardax commits its lock (P2).**
6. **One Python on pull requests and merges, the newest weekly, and macOS weekly in vardax and gridax only (V1 to V4).**

Made by the owner on 22 Dec 2026.

7. **Proofs are a sixth tier (T8), tried in gridax first.** A claim that Lean proves is a test under its own marker, so it adds nothing to the time of the other tiers. The template and gridax get the tier. The other libraries keep the files they have until the owner has judged the pilot's run time and upkeep; then the files go to all of them, and the conformance test accepts one digest again.

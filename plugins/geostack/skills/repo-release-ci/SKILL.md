---
name: repo-release-ci
description: The GeoStack standard for releasing a library and keeping its CI green — conventional commits and what release-please does with them before 1.0 (a feat bumps the patch, a breaking change bumps 0.X.0, never X.0.0), deprecations, moving git-tag pins of other stack libraries (floor and tag together, then the lock and the capability index), and triaging a red scheduled run (latest dependencies, floors, extended tests). Use when cutting or preparing a release, writing a commit or PR title that changes the version, bumping a stack dependency, or looking at a ci-failure issue or a red run.
---

# Release and CI standard

Draft 1 · 6 Dec 2026 · gathered from the release-please configurations of the stack's libraries, gaussx's `triage-ci-failure` skill and gridax's, kernellib's and spectraldiffx's `bump-upstream-pins` skills.
A repository's own skill for one of these jobs wins: it knows its pins and its workflows.

## 1. Versions before 1.0

Every stack library releases with release-please, with `bump-minor-pre-major` and `bump-patch-for-minor-pre-major` on.

| Commit | Version change |
| --- | --- |
| `fix:`, `perf:` | patch: 0.4.2 → 0.4.3 |
| `feat:` | patch: 0.4.2 → 0.4.3 |
| `feat!:` or a `BREAKING CHANGE:` footer | minor: 0.4.2 → 0.5.0 |
| `docs:`, `test:`, `refactor:`, `build:`, `ci:`, `chore:` | none |

- No library is ready for 1.0: a breaking change bumps 0.X.0, never X.0.0, and nothing sets `release-as: 1.0.0`.
- Never bump a version by hand; the release pull request does it, together with `uv.lock`'s own version through `extra-files`.
- PR titles are Conventional Commits with a lowercase subject, checked by `conventional-commits.yml`; the squash commit is the PR title (the `squash-commit` skill).

## 2. Breaking changes and deprecations

- A rename or removal of a public name keeps the old name importable for at least one release: an alias that emits a `DeprecationWarning` naming the replacement.
- The suites run with `filterwarnings = "error"` except `DeprecationWarning`, so read the test output for new upstream deprecations and replace those calls.
- Mark the change with `!` and a `BREAKING CHANGE:` footer saying what to change in calling code.
- A breaking change in a library others pin is announced in each dependent's issue tracker, with the version that carries it.

## 3. Moving a pin to another stack library

Most stack libraries are not on PyPI, so each pins another by a git tag, and a move touches places that must agree.

1. Find the tags: `git ls-remote --tags https://github.com/jejjohnson/<lib>.git`; a workspace tags all its packages with one prefix (`gaussx-v0.10.0`).
2. Read the changelog between the old and the new tag for removals, renames and changed signatures.
3. Change the `>=` floor in `[project] dependencies` and the `tag` in `[tool.uv.sources]` together.
4. Check the new tag's own pins: if it needs a newer version of a library you also pin, move that one in the same pull request.
5. `uv lock`, `uv sync --all-extras`, then the capability index (`make capabilities` or `poe capabilities`); a new name clash is renamed or allowed with a reason.
6. Run the tests that touch the upstream, then the repository's `pre-pr-check`.
7. PR title: `build(deps): bump <lib> to <tag>`.

Runtime dependencies take `>=` floors and no upper bounds.
geostack's own pins are submodules: move them there separately, so its tree and capability gates run against the new version.

## 4. A red scheduled run

Scheduled workflows open a `ci-failure` issue when they go red.

| Workflow | Runs | Usual cause |
| --- | --- | --- |
| latest dependencies, highest | the fast tier at the newest versions | an upstream release changed behaviour or removed an API |
| latest dependencies, lowest-direct | the fast tier at the declared floors | the library started using something newer than its floor |
| extended tests | every tier | a slow test regressed, a tolerance tuned on one draw, a timeout |

1. **Read the run.** Find the failing tests and the resolved versions; compare them with `uv.lock`.
2. **Reproduce in a scratch copy of the lock.** `cp uv.lock /tmp/uv.lock.bak`, `uv lock --upgrade --resolution highest` (or `lowest-direct`), `uv sync --group dev`, run the failing ids, then restore the lock. Bisect with `uv lock --upgrade-package <pkg>` one package at a time.
3. **Classify and fix.**
   - Upstream behaviour change: work on both versions, or raise the floor and say so.
   - Floor too low: raise it to the first version with what the code uses.
   - Upstream bug: report it with a minimal reproduction; a narrow workaround or an `xfail(strict=True)` names the upstream issue.
   - Flaky numerics: bound the statistic by its sampling distribution (`repo-testing` §4); do not widen the tolerance.
   - Too slow: move it to the slow tier, shrink it, or raise its timeout with a reason.
4. **Close the loop.** The fix PR says "Fixes #N", re-runs the workflow on its branch (`gh workflow run <file> --ref <branch>`), and comments the cause on the issue.

Never skip, disable or loosen a test to get green.

## Review checklist

- [ ] The PR title's type matches the version change it should cause.
- [ ] A breaking change is marked, deprecates before it removes, and says what callers change.
- [ ] A pin move changes the floor and the tag together, with the lock and the capability index.
- [ ] A CI fix names its cause and links the upstream change or issue.

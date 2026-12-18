---
title: "Review on a label: an Opus orchestrator with cheaper reviewers"
subtitle: "Design · a `review:claude` label on a pull request runs the geostack plugin's review skill in GitHub Actions, with Opus routing and verifying and Sonnet and Haiku doing the reading, and reports in Codex's P1 and P2 form"
short_title: Review on a label
description: "Adding the review:claude label to a pull request in any stack repository, as the owner, runs the geostack plugin's review skill in GitHub Actions. Opus orchestrates: it routes the diff, reads the candidate findings, confirms or drops each one and writes the report. The reviewers that read the code run on cheaper models: Sonnet for reuse, behaviour, numerics, API and tests, Haiku for docs and style. The review:claude-deep label puts the numerics and behaviour reviewers on Opus. Findings are posted as inline comments in Codex's P1 and P2 form plus one summary comment. The design is parked: a pilot is built but not switched on."
date: 2026-12-14
keywords:
  - code review
  - claude-code-action
  - GitHub Actions
  - review skill
  - reviewers
  - evaluation
numbering:
  heading_1: true
  heading_2: true
  figure: true
  table: true
  code: true
---

14 Dec 2026 · draft for review

- **Status:** a proposal; the decisions that need the owner are at the end.
- **Scope:** geostack and the 23 stack libraries, through pypackage_template, and the geostack plugin's `review` skill wherever it runs.
- **Related:** [geostack#378](https://github.com/jejjohnson/geostack/pull/378) (the review skill and its seven reviewers), [Testing strategy](./testing_strategy.md) (rule C4: the template is the only source of shared CI), [`anthropics/claude-code-action`](https://github.com/anthropics/claude-code-action).

## Decision

When the owner adds the `review:claude` label to a pull request, GitHub Actions runs the geostack plugin's `review` skill on it. Opus runs the skill and orchestrates; the reviewers that read the code run on cheaper models.

| Role | Model | Job |
| --- | --- | --- |
| Orchestrator | Opus | route the diff, confirm or drop every candidate, assign P1 or P2, write the report |
| Reuse, behaviour, numerics, API, tests reviewers | Sonnet | read the diff and its code, report every candidate with a file and line |
| Docs, style reviewers | Haiku | the same, for docs, docstrings and house style |

The `review:claude-deep` label runs the numerics and behaviour reviewers on Opus as well, for changes where a subtle bug costs most. Findings arrive as inline comments marked 🔴 P1 or 🟡 P2 (Codex's priorities), with 🟣 for a bug the pull request did not introduce, plus one summary comment and a check run that never blocks. The owner fixes, resolves and minimizes them exactly as with Codex. Nobody else can trigger a run.

The same models apply when the skill runs in a local session, so a review reads the same wherever it is asked for.

## Motivation

**Codex is the only review that runs on a pull request today, and it is busy.** Between 30 Nov and 13 Dec 2026, Codex left 244 inline findings across 22 of the 24 repositories: 106 at P1 and 138 at P2. No repository has a Claude workflow. The geostack plugin's `review` skill runs only inside a local session, so its findings never reach the pull request where the work is checked.

**The review skill knows the stack and Codex does not.** The skill's reviewers read the stack's house styles, its layers and the capability indexes; Codex reads only the repository's `AGENTS.md`. Running the skill on the pull request adds the stack's view beside Codex's, at the moment the change is reviewed.

**The repository facts the reviewers need are missing.** The review skill and Codex both read a `## Review guidelines` section in each repository's `AGENTS.md`: the helpers to reuse, the traps, the rules a reviewer should not flag. pypackage_template has the section, but on 14 Dec 2026 none of the 23 libraries and not geostack had it, so every review today runs on the stack-wide checklists alone.

**Asking should be cheap and deliberate.** A review on every push would spend the owner's subscription on commits nobody asked about. A label spends it only when asked.

**The expensive model is in the wrong place.** In the review skill today, four of the seven reviewers (reuse, behaviour, numerics and API) run on Opus, and the step that decides which findings are real runs on whatever model the session uses. Reading the diff and the code around it is where most of a review's tokens go, and every reviewer does that reading again. Judging a short list of findings takes few tokens and the most judgement. The design puts Opus on the judging and cheaper models on the reading.

## User stories

1. A docs-only pull request gets the `review:claude` label; only the docs reviewer runs, on Haiku, and Opus checks what it found.
2. A gridax pull request that changes a stencil gets `review:claude-deep`, and the numerics reviewer runs on Opus with gridax's own grid reviewer beside it.
3. Every finding can be resolved and minimized like a Codex finding, so the loop does not change.
4. The label added by anyone else does nothing.
5. Adding the label again after a new commit replaces the first summary, not adds to it.
6. The pull request's label list shows at a glance whether a review is running.

## Why seven reviewers

The review skill has seven reviewers because [geostack#378](https://github.com/jejjohnson/geostack/pull/378) (6 Dec 2026) gave one to each kind of mistake Codex caught that in-session reviews had missed: reuse, behaviour, numerics, tests, docs, style, and API with boundaries. Before it, each repository carried copies of one or two reviewers (reuse and correctness from the template), so nothing looked at tests, docstrings or style.

Seven is the most that run, not the usual number. The orchestrator routes by what the diff touches.

| The diff touches | Reviewers that run |
| --- | --- |
| Source code | all seven |
| Tests only | tests, style |
| Docs, READMEs, notebooks | docs |
| `pyproject.toml`, locks, CI | api |

**The count was never measured.** No evaluation compared seven reviewers with fewer. With cheap reviewers the count matters less for cost than it did with four on Opus, but each reviewer still re-reads the diff. The [Evaluation](#evaluation) settles it; until then the design keeps seven.

## How it works

```mermaid
flowchart TD
  A["Owner adds the review label"] --> B{"Added by the owner?"}
  B -- no --> X["Job skipped"]
  B -- yes --> C["Opus: read the diff's file list, route"]
  C --> D["Sonnet and Haiku reviewers in parallel: candidates with file and line"]
  D --> E["Opus: open the cited lines, run a check, confirm or drop"]
  E --> F["Inline comments, P1 then P2"]
  E --> G["One summary comment and a neutral check run, replaced on a re-run"]
  F --> H["The workflow removes the label"]
  G --> H
```

### Roles

- **O1. Opus orchestrates, and its context stays small.** It reads the diff's file list and the pull request's body to route, then only the candidates the reviewers return and the lines each one cites. It does not read the whole diff itself.
- **O2. Reviewers aim for recall.** Each reports every candidate it suspects, with a file, a line, the claim and the scenario it expects to fail, and does not filter its own list. Dropping is the orchestrator's job.
- **O3. The orchestrator aims for precision.** It confirms a candidate the way the skill's verify step says: it runs a short script for a claim of wrong behaviour, and reads the cited symbol for a claim of reuse or a convention. It drops what it cannot confirm, merges duplicates, and alone assigns P1 or P2.
- **O4. Models are set per run, not only in the agent files.** The reviewers' definitions name their default models (O5), and the orchestrator passes a model when it starts a reviewer, which takes precedence over the definition. That is how the `review:claude-deep` label lifts two reviewers to Opus without a second set of agents.
- **O5. The defaults.** The plugin's agent files change from Opus to Sonnet for reuse, behaviour, numerics and API, and from Sonnet to Haiku for docs and style; tests stays on Sonnet. The review skill states that it runs on Opus.
- **O6. The risk, and its guard.** The orchestrator can only verify what a reviewer reported, so a bug that a Sonnet reviewer never flags is lost. Numerics and behaviour therefore never run below Sonnet, and the evaluation counts these misses by reviewer. A reviewer whose misses cluster goes back to Opus by default.

### Triggers

- **T1. Labels, not comments or mentions.** A label is the cleanest request: it leaves no comment in the conversation, notifies nobody, and shows in the pull request's label list while the review runs. A mention would also be unsafe: `@claude-haiku` and `@claude-sonnet` are real GitHub accounts (created in 2024 and 2025), so it would notify a stranger.
- **T2. Two labels.** `review:claude` runs the default; `review:claude-deep` puts numerics and behaviour on Opus. Both are created in every repository by the template's label script, with one colour and a description that says what each runs.
- **T3. The event is the label being added.** The workflow runs on `pull_request` with `types: [labeled]` and its job runs only when `github.event.label.name` is one of the two labels. The action's own `label_trigger` input matches labels on issues only, so the workflow filters itself and passes the review skill to the action as its `prompt`.
- **T4. The label is a request, and the workflow removes it when the run ends,** whether the run succeeded or failed. A label present means a review is running; adding it again asks for a new review of the current head. A push does not start a review on its own.
- **T5. One run per pull request.** A new label on the same pull request cancels the run still going.

### Who may run it

- **A1. The owner only.** The job's condition is `github.event.sender.login == 'jejjohnson'`: the account that added the label, not the pull request's author. The action also refuses anyone without write access, and pull requests from forks get no secrets, so they cannot run it.
- **A2. Read-only.** The job has `contents: read` and `pull-requests: write`, and the agents' tools are limited to reading, searching and running Python. Nothing pushes, commits or approves.

### What it reads

- **R1. The plugin from geostack's main.** The action's `plugin_marketplaces` points at geostack and `plugins` names the geostack plugin, so every repository reviews with the same skill and checklists, and a change to a checklist reaches every repository at once.
- **R2. The repository's `## Review guidelines`** in `AGENTS.md`, the section Codex also reads. The review skill already reads it, but no stack repository has it yet, so writing it in each repository comes before the rollout. Anthropic's managed Code Review reads a root `REVIEW.md` instead; a `REVIEW.md` holding only the line `@AGENTS.md` would let it read the same guidelines, if the owner ever moves to a plan that includes it.
- **R3. A repository's own reviewers** (gridax's grid reviewer, spectraldiffx's spectral one) run beside the plugin's on Sonnet, and their candidates go through the same verification.
- **R4. The diff against the pull request's base,** which in a stack is the parent branch, never main.

### The report

The report keeps the review skill's P1 and P2, which are Codex's labels, so the owner's loop and the evaluation treat both bots' findings alike. It borrows two things from Anthropic's managed Code Review: a flag for bugs the pull request did not introduce, and a check run that never blocks. Anthropic's Code Review itself is a GitHub App for Team and Enterprise plans only, which is why this design runs the review skill through the action on the owner's own subscription.

| | Codex | Anthropic's Code Review | This design |
| --- | --- | --- | --- |
| Severity | `P1`, `P2` badges | 🔴 Important, 🟡 Nit, 🟣 Pre-existing | 🔴 P1, 🟡 P2, with 🟣 Pre-existing as a flag |
| Each finding | title, explanation, link to the `AGENTS.md` rule, hidden tag | inline comment, collapsed "Why this was flagged" | inline comment, collapsed "Why this was flagged", hidden tag |
| Summary | a separate comment | review body and a check run | one comment and a check run |
| Blocks a merge | no | no (the check ends neutral) | no (the check ends neutral) |

- **F1. One inline comment per finding,** on the line it is about, in this form:

  ```markdown
  **🔴 P1 · `src/gridax/_src/stencils.py:120` · The fourth-order weights lose an order on a stretched grid**

  With a 1.1 stretch the error falls as h², not h⁴: ran `uv run python -c "…"`, slopes 2.01 and 1.98.

  **Fix:** use `nonuniform_coeffs(order=4)` from `gridax.stencils`.

  <details><summary>Why this was flagged</summary>

  numerics reviewer (Sonnet) · confirmed by the orchestrator (Opus), which ran the check above · rule: `AGENTS.md` Review guidelines, "stencil order"

  </details>

  <!-- geostack-review-finding:v1 priority=P1 reviewer=numerics -->
  ```

- **F2. The first line carries everything a glance needs:** the marker (🔴 P1 or 🟡 P2), the file and line, and the problem in one sentence. The body gives the scenario and what was seen when it ran, then the fix with the symbol or path to use. The priorities are the review skill's: P1 for a wrong result, lost behaviour, a broken contract or boundary, a re-implementation or a test that cannot fail; P2 for a misleading doc or claim, a convention, a missing edge-case test, a cost.
- **F3. Pre-existing is a flag, not a level.** A finding about code the pull request did not change, but that a reviewer met while reading, gets 🟣 after its priority (`🔴 P1 · 🟣 pre-existing`). It does not hold up the merge. The summary lists it under its own heading, ready to become an issue.
- **F4. "Why this was flagged" says who and how.** The reviewer and its model, how the orchestrator confirmed the finding (the script it ran or the lines it read), and the guideline or checklist item it rests on, linked when it is in `AGENTS.md`. It stays collapsed, so the comment reads short.
- **F5. A hidden tag on every comment,** `<!-- geostack-review-finding:v1 … -->`, with the priority, the reviewer and the pre-existing flag. Scripts find Claude's comments by it, to resolve and minimize them or to score the evaluation, the way Codex's `codex-code-review-finding:v1` tag works.
- **F6. One summary comment.** It names the label, the commit reviewed, which reviewers ran on which model, and how many candidates each raised and how many the orchestrator confirmed; then the findings by priority, and the pre-existing ones last. A re-run replaces it (`use_sticky_comment`).
- **F7. A check run named "GeoStack review".** Its summary is a table of every confirmed finding (severity, `file:line`, the problem), most severe first. It always ends neutral: it informs and never blocks, as Anthropic's does. With no findings its title is "GeoStack review found no issues".
- **F8. A machine-readable copy.** The run uploads every candidate and the orchestrator's verdict on it as JSON, which is what the evaluation reads.
- **F9. Nothing inline when nothing survives.** The summary and the check run say so in one line.

### Where it lives

- **W1. A reusable workflow in pypackage_template,** synced to every repository as the testing strategy's rule C4 requires. Each repository's copy is a caller of a few lines.
- **W2. The sign-in is a token from `claude setup-token`,** stored as the `CLAUDE_CODE_OAUTH_TOKEN` secret, so runs draw on the owner's Claude subscription rather than an API key. GitHub offers no account-wide secrets for Actions on a personal account, so the token is set in each repository by one `gh secret set` loop, and set again when it expires.

## Usage

1. Open or update a pull request.
2. Add the `review:claude` label, or `review:claude-deep` on a change to numerics or behaviour.
3. Read the summary, fix the findings, resolve and minimize each thread.
4. To review the new head after fixing, add the label again.

## Rollout

1. **The plugin.** The review skill and the seven agent files change to the roles and models above, in geostack; in-session reviews use them at once.
2. **Pilot in geostack.** The workflow and the secret in geostack only, and both labels tried on one real pull request. Parked (owner, 15 Dec 2026): the workflow is built in the draft pull request [#475](https://github.com/jejjohnson/geostack/pull/475), with a limit of 20 minutes a review (30 for `review:claude-deep`), and has never run.
3. **Review guidelines.** Each repository gets its `## Review guidelines` section, filled from its own traps and from what Codex has flagged there.
4. **The template.** The reusable workflow and its caller go into pypackage_template, then sync to every repository with the secret.
5. **No full evaluation.** The replay below would cost hundreds of reviews, so it is not run (owner, 14 Dec 2026). The defaults change instead from what the review is seen to miss: each Codex finding on a pull request the review also read, recorded by the skill's "learn from misses" step against the reviewer that should have caught it.

## Evaluation

This replay is not run (Rollout, step 5); it stays here as the method, should a cheaper form of it be worth running later. The questions are what the cheaper reviewers miss, whether Opus's verification keeps the report clean, and how many reviewers are worth running.

1. **The set.** Every inline Codex finding in the stack from 30 Nov to 13 Dec 2026, 244 in all, each with the commit it was made on and its P1 or P2 label.
2. **The arms.** For each finding's commit, against the same base: `review:claude`; `review:claude-deep`; every reviewer on Opus (today's most expensive form); and one Sonnet reviewer with all seven checklists, under the same Opus orchestrator.
3. **What is counted.** For each arm: the share of Codex's findings that some reviewer reported as a candidate, the share that survived verification, the confirmed findings of its own, the candidates the orchestrator dropped that a person judges real, and the wall time and usage.
4. **The decision.** A Codex finding that no reviewer reported is a reviewer miss; if those cluster in one reviewer, it moves up a model. A finding reported but dropped is an orchestrator miss, and its verify rule is tightened. If the single-reviewer arm finds about as much as `review:claude`, the reviewers merge into fewer. If every reviewer on Opus finds clearly more than `review:claude-deep`, the defaults move up.

The `eval-builder` skill in Claude Code builds and runs this kind of replay over a repository's past.

## Decisions for the owner

1. **The label names.** `review:claude` and `review:claude-deep`. The `review:` prefix groups review requests together and leaves room for others, and `claude` says which reviewer answers, since Codex reviews too.
2. **Docs and style on Haiku.** The cheapest choice; Sonnet if the evaluation shows Haiku's candidates are too thin for Opus to work with.
3. **A design only, for now** (decided 15 Dec 2026). Nothing here is in use: the pilot is parked in a draft pull request, and the replay of 244 findings through four arms is not run, for its cost. If the pilot is switched on, the defaults move on recorded misses instead.

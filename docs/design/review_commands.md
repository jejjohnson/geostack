---
title: "Review on command: an Opus orchestrator with cheaper reviewers"
subtitle: "Design · /review on a pull request runs the geostack plugin's review skill in GitHub Actions, with Opus routing and verifying and Sonnet and Haiku doing the reading, and reports in Codex's form"
short_title: Review commands
description: "A comment of /review by the owner on a pull request in any stack repository runs the geostack plugin's review skill in GitHub Actions. Opus orchestrates: it routes the diff, reads the candidate findings, confirms or drops each one and writes the report. The reviewers that read the code run on cheaper models: Sonnet for reuse, behaviour, numerics, API and tests, Haiku for docs and style. /review deep puts the numerics and behaviour reviewers on Opus. Findings are posted as inline comments in Codex's P1 and P2 form plus one summary comment. An evaluation on 244 findings Codex made in two weeks measures what the cheaper reviewers miss and settles the number of reviewers."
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

A comment by the owner on a pull request that starts with `/review` runs the geostack plugin's `review` skill in GitHub Actions. Opus runs the skill and orchestrates; the reviewers that read the code run on cheaper models.

| Role | Model | Job |
| --- | --- | --- |
| Orchestrator | Opus | route the diff, confirm or drop every candidate, assign P1 or P2, write the report |
| Reuse, behaviour, numerics, API, tests reviewers | Sonnet | read the diff and its code, report every candidate with a file and line |
| Docs, style reviewers | Haiku | the same, for docs, docstrings and house style |

`/review deep` runs the numerics and behaviour reviewers on Opus as well, for changes where a subtle bug costs most. Findings arrive as inline comments in Codex's form plus one summary comment, so the owner fixes, resolves and minimizes them exactly as with Codex. Nobody else can trigger a run.

The same models apply when the skill runs in a local session, so a review reads the same wherever it is asked for.

## Motivation

**Codex is the only review that runs on a pull request today, and it is busy.** Between 30 Nov and 13 Dec 2026, Codex left 244 inline findings across 22 of the 24 repositories: 106 at P1 and 138 at P2. No repository has a Claude workflow. The geostack plugin's `review` skill runs only inside a local session, so its findings never reach the pull request where the work is checked.

**The review skill knows the stack and Codex does not.** The skill's reviewers read the stack's house styles, its layers and the capability indexes; Codex reads only the repository's `AGENTS.md`. Running the skill on the pull request adds the stack's view beside Codex's, at the moment the change is reviewed.

**The repository facts the reviewers need are missing.** The review skill and Codex both read a `## Review guidelines` section in each repository's `AGENTS.md`: the helpers to reuse, the traps, the rules a reviewer should not flag. pypackage_template has the section, but on 14 Dec 2026 none of the 23 libraries and not geostack had it, so every review today runs on the stack-wide checklists alone.

**Asking should be cheap and deliberate.** A review on every push would spend the owner's subscription on commits nobody asked about. A command spends it only when asked.

**The expensive model is in the wrong place.** In the review skill today, four of the seven reviewers (reuse, behaviour, numerics and API) run on Opus, and the step that decides which findings are real runs on whatever model the session uses. Reading the diff and the code around it is where most of a review's tokens go, and every reviewer does that reading again. Judging a short list of findings takes few tokens and the most judgement. The design puts Opus on the judging and cheaper models on the reading.

## User stories

1. A docs-only pull request gets `/review`; only the docs reviewer runs, on Haiku, and Opus checks what it found.
2. A gridax pull request that changes a stencil gets `/review deep`, and the numerics reviewer runs on Opus with gridax's own grid reviewer beside it.
3. Every finding can be resolved and minimized like a Codex finding, so the loop does not change.
4. A comment of `/review` by anyone else does nothing.
5. A second `/review` on a new commit replaces the first summary, not adds to it.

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
  A["Owner comments /review on a pull request"] --> B{"Author is the owner?"}
  B -- no --> X["Job skipped"]
  B -- yes --> C["Opus: read the diff's file list, route"]
  C --> D["Sonnet and Haiku reviewers in parallel: candidates with file and line"]
  D --> E["Opus: open the cited lines, run a check, confirm or drop"]
  E --> F["Inline comments, P1 then P2"]
  E --> G["One summary comment, replaced on a re-run"]
```

### Roles

- **O1. Opus orchestrates, and its context stays small.** It reads the diff's file list and the pull request's body to route, then only the candidates the reviewers return and the lines each one cites. It does not read the whole diff itself.
- **O2. Reviewers aim for recall.** Each reports every candidate it suspects, with a file, a line, the claim and the scenario it expects to fail, and does not filter its own list. Dropping is the orchestrator's job.
- **O3. The orchestrator aims for precision.** It confirms a candidate the way the skill's verify step says: it runs a short script for a claim of wrong behaviour, and reads the cited symbol for a claim of reuse or a convention. It drops what it cannot confirm, merges duplicates, and alone assigns P1 or P2.
- **O4. Models are set per run, not only in the agent files.** The reviewers' definitions name their default models (O5), and the orchestrator passes a model when it starts a reviewer, which takes precedence over the definition. That is how `/review deep` lifts two reviewers to Opus without a second set of agents.
- **O5. The defaults.** The plugin's agent files change from Opus to Sonnet for reuse, behaviour, numerics and API, and from Sonnet to Haiku for docs and style; tests stays on Sonnet. The review skill states that it runs on Opus.
- **O6. The risk, and its guard.** The orchestrator can only verify what a reviewer reported, so a bug that a Sonnet reviewer never flags is lost. Numerics and behaviour therefore never run below Sonnet, and the evaluation counts these misses by reviewer. A reviewer whose misses cluster goes back to Opus by default.

### Triggers

- **T1. Slash commands, not mentions.** `@claude-haiku` and `@claude-sonnet` are real GitHub accounts (created in 2024 and 2025), so a mention would notify a stranger on every review. `/review` notifies nobody.
- **T2. One workflow, two commands.** The workflow runs on `issue_comment` and `pull_request_review_comment`, with the action's `trigger_phrase` set to `/review`. The action matches a phrase only as a whole word; the first step reads whether `deep` follows it.
- **T3. One run per pull request.** A new command on the same pull request cancels the run still going.

### Who may run it

- **A1. The owner only.** The job's condition is `github.event.comment.user.login == 'jejjohnson'`. The action also refuses anyone without write access, and skips pull requests from forks by default.
- **A2. Read-only.** The job has `contents: read` and `pull-requests: write`, and the agents' tools are limited to reading, searching and running Python. Nothing pushes, commits or approves.

### What it reads

- **R1. The plugin from geostack's main.** The action's `plugin_marketplaces` points at geostack and `plugins` names the geostack plugin, so every repository reviews with the same skill and checklists, and a change to a checklist reaches every repository at once.
- **R2. The repository's `## Review guidelines`** in `AGENTS.md`, the section Codex also reads. The review skill already reads it, but no stack repository has it yet, so writing it in each repository comes before the rollout.
- **R3. A repository's own reviewers** (gridax's grid reviewer, spectraldiffx's spectral one) run beside the plugin's on Sonnet, and their candidates go through the same verification.
- **R4. The diff against the pull request's base,** which in a stack is the parent branch, never main.

### The report

- **F1. One inline comment per finding, in Codex's form.** A P1 or P2 badge, the problem in one sentence, the scenario that shows it and what was seen when it ran, and the fix.
- **F2. One summary comment.** It names the command, the commit reviewed, which reviewers ran on which model, and how many candidates each raised and how many the orchestrator confirmed. A re-run replaces it (`use_sticky_comment`).
- **F3. A machine-readable copy.** The run uploads every candidate and the orchestrator's verdict on it as JSON, which is what the evaluation reads.
- **F4. Nothing when nothing survives.** The summary says so in one line, and no inline comment is posted.

### Where it lives

- **W1. A reusable workflow in pypackage_template,** synced to every repository as the testing strategy's rule C4 requires. Each repository's copy is a caller of a few lines.
- **W2. The sign-in is a token from `claude setup-token`,** stored as the `CLAUDE_CODE_OAUTH_TOKEN` secret, so runs draw on the owner's Claude subscription rather than an API key. GitHub offers no account-wide secrets for Actions on a personal account, so the token is set in each repository by one `gh secret set` loop, and set again when it expires.

## Usage

1. Open or update a pull request.
2. Comment `/review` on it, or `/review deep` on a change to numerics or behaviour.
3. Read the summary, fix the findings, resolve and minimize each thread.

## Rollout

1. **The plugin.** The review skill and the seven agent files change to the roles and models above, in geostack; in-session reviews use them at once.
2. **Pilot in geostack.** The workflow and the secret in geostack only, and both commands tried on one real pull request.
3. **Review guidelines.** Each repository gets its `## Review guidelines` section, filled from its own traps and from what Codex has flagged there.
4. **The template.** The reusable workflow and its caller go into pypackage_template, then sync to every repository with the secret.
5. **The evaluation,** run once the commands exist everywhere.

## Evaluation

The questions are what the cheaper reviewers miss, whether Opus's verification keeps the report clean, and how many reviewers are worth running.

1. **The set.** Every inline Codex finding in the stack from 30 Nov to 13 Dec 2026, 244 in all, each with the commit it was made on and its P1 or P2 label.
2. **The arms.** For each finding's commit, against the same base: `/review`; `/review deep`; every reviewer on Opus (today's most expensive form); and one Sonnet reviewer with all seven checklists, under the same Opus orchestrator.
3. **What is counted.** For each arm: the share of Codex's findings that some reviewer reported as a candidate, the share that survived verification, the confirmed findings of its own, the candidates the orchestrator dropped that a person judges real, and the wall time and usage.
4. **The decision.** A Codex finding that no reviewer reported is a reviewer miss; if those cluster in one reviewer, it moves up a model. A finding reported but dropped is an orchestrator miss, and its verify rule is tightened. If the single-reviewer arm finds about as much as `/review`, the reviewers merge into fewer. If every reviewer on Opus finds clearly more than `/review deep`, the defaults move up.

The `eval-builder` skill in Claude Code builds and runs this kind of replay over a repository's past.

## Decisions for the owner

1. **The command.** `/review` and `/review deep`, or another name.
2. **Inline comments.** Codex's form, inline, so the loop stays the same; or the summary comment alone.
3. **Docs and style on Haiku.** The cheapest choice; Sonnet if the evaluation shows Haiku's candidates are too thin for Opus to work with.
4. **The evaluation first or the pilot first.** The pilot can run while the evaluation is built; the evaluation decides the defaults and the reviewer count either way.

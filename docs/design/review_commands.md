---
title: "Review on command: /haiku, /sonnet and /opus on a pull request"
subtitle: "Design · a GitHub workflow that runs the geostack plugin's review skill on a pull request when the owner asks, at the depth the command names, and reports in Codex's form"
short_title: Review commands
description: "A comment of /haiku, /sonnet or /opus by the owner on a pull request in any stack repository runs the geostack plugin's review skill in GitHub Actions, at three depths: one pass with every checklist, the routed reviewers on Sonnet, or the routed reviewers at their own models. Findings are posted as inline comments in Codex's P1 and P2 form plus one summary comment, so the fix-resolve-minimize loop already used for Codex applies unchanged. The page also asks why the review skill has seven reviewers, and proposes measuring that against 244 findings Codex made in two weeks."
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
- **Scope:** geostack and the 23 stack libraries, through pypackage_template.
- **Related:** [geostack#378](https://github.com/jejjohnson/geostack/pull/378) (the review skill and its seven reviewers), [Testing strategy](./testing_strategy.md) (rule C4: the template is the only source of shared CI), [`anthropics/claude-code-action`](https://github.com/anthropics/claude-code-action).

## Decision

A comment by the owner on a pull request that starts with `/haiku`, `/sonnet` or `/opus` runs a review in GitHub Actions. The review is the geostack plugin's `review` skill, the same one an in-session review uses. The command chooses the depth.

| Command | What runs | For |
| --- | --- | --- |
| `/haiku` | one agent on Haiku, every checklist in one pass | a quick look at a small or docs-only change |
| `/sonnet` | the routed reviewers, all on Sonnet | the everyday review |
| `/opus` | the routed reviewers at their own models (Opus for four) | numerics, API or boundary changes |

Findings arrive as inline comments in Codex's form (a P1 or P2 badge, the problem, the scenario, the fix), plus one summary comment. The owner fixes, resolves and minimizes them exactly as with Codex. Nobody else can trigger a run.

## Motivation

**Codex is the only review that runs on a pull request today, and it is busy.** Between 30 Nov and 13 Dec 2026, Codex left 244 inline findings across 22 of the 24 repositories: 106 at P1 and 138 at P2. No repository has a Claude workflow. The geostack plugin's `review` skill runs only inside a local session, so its findings never reach the pull request where the work is checked.

**The review skill knows the stack and Codex does not.** The skill's reviewers read the stack's house styles, its layers and the capability indexes; Codex reads only the repository's `AGENTS.md`. Running the skill on the pull request adds the stack's view beside Codex's, at the moment the change is reviewed.

**The repository facts the reviewers need are missing.** The review skill and Codex both read a `## Review guidelines` section in each repository's `AGENTS.md`: the helpers to reuse, the traps, the rules a reviewer should not flag. pypackage_template has the section, but on 14 Dec 2026 none of the 23 libraries and not geostack had it, so every review today runs on the stack-wide checklists alone.

**Asking should be cheap and deliberate.** A review on every push would spend the owner's subscription on commits nobody asked about. A command spends it only when asked, at the depth the change needs.

## User stories

1. A docs-only pull request gets `/haiku` and a review in a few minutes.
2. A gridax pull request that changes a stencil gets `/opus`, and the numerics reviewer runs on Opus with gridax's own grid reviewer beside it.
3. Every finding can be resolved and minimized like a Codex finding, so the loop does not change.
4. A comment of `/opus` by anyone else does nothing.
5. A second `/sonnet` on a new commit replaces the first summary, not adds to it.

## Why seven reviewers

The review skill has seven reviewers because [geostack#378](https://github.com/jejjohnson/geostack/pull/378) (6 Dec 2026) gave one to each kind of mistake Codex caught that in-session reviews had missed: reuse, behaviour, numerics, tests, docs, style, and API with boundaries. Before it, each repository carried copies of one or two reviewers (reuse and correctness from the template), so nothing looked at tests, docstrings or style.

Seven is the most that run, not the usual number. The skill routes by what the diff touches.

| The diff touches | Reviewers that run |
| --- | --- |
| Source code | all seven |
| Tests only | tests, style |
| Docs, READMEs, notebooks | docs |
| `pyproject.toml`, locks, CI | api |

**The count was never measured.** No evaluation compared seven reviewers with fewer, or separate agents with one agent reading all seven checklists. A source change runs seven agents, four of them on Opus, and each re-reads the diff. That is the cost to justify.

**The commands are the experiment.** `/haiku` is one agent with every checklist, and `/sonnet` and `/opus` are the routed reviewers on two models. Codex's 244 findings are a labelled set: for each, check out the commit Codex reviewed, run each command, and count how many of Codex's findings it reports, and how many findings of its own survive a check. The [Evaluation](#evaluation) section sets this out. Until it is run, the proposal keeps seven, because the routing already limits most runs to one or two reviewers.

## How it works

```mermaid
flowchart TD
  A["Owner comments /sonnet on a pull request"] --> B{"Author is the owner?"}
  B -- no --> X["Job skipped"]
  B -- yes --> C["Read the command: model and depth"]
  C --> D["claude-code-action installs the geostack plugin"]
  D --> E["review skill: route, run reviewers, verify"]
  E --> F["Inline comments, P1 then P2"]
  E --> G["One summary comment, replaced on a re-run"]
```

### Triggers

- **T1. Slash commands, not mentions.** `@claude-haiku` and `@claude-sonnet` are real GitHub accounts (created in 2024 and 2025), so a mention would notify a stranger on every review. `/haiku`, `/sonnet` and `/opus` notify nobody.
- **T2. One workflow, three commands.** The workflow runs on `issue_comment` and `pull_request_review_comment`. Its first step reads which command the comment starts with and sets the model and depth. The action matches a phrase only as a whole word, so `/sonnet` never fires `/haiku`.
- **T3. One run per pull request and command.** A new command on the same pull request cancels the run still going.

### Who may run it

- **A1. The owner only.** The job's condition is `github.event.comment.user.login == 'jejjohnson'`. The action also refuses anyone without write access, and refuses pull requests from forks by default.
- **A2. Read-only.** The job has `contents: read` and `pull-requests: write`, and the agent's tools are limited to reading, searching and running Python. It never pushes, commits or approves.

### Depth

- **D1. `/haiku` runs one agent** with every reviewer's checklist in its prompt and no subagents. It still verifies before it reports.
- **D2. `/sonnet` runs the routed reviewers, all on Sonnet,** including the four that name Opus. The Claude Code CLI reads `CLAUDE_CODE_SUBAGENT_MODEL` and `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`; whether the force flag overrides a plugin agent's `model:` line is the first thing the pilot checks. If it does not, the workflow passes the model to the skill and the skill passes it to each reviewer.
- **D3. `/opus` runs the routed reviewers at the models their definitions name:** Opus for reuse, behaviour, numerics and API, and Sonnet for tests, docs and style.
- **D4. A repository's own reviewers run too,** as they do in a session: gridax's grid reviewer, spectraldiffx's spectral one, and the like.

### What it reads

- **R1. The plugin from geostack's main.** The action's `plugin_marketplaces` points at geostack and `plugins` names the geostack plugin, so every repository reviews with the same skill and the same checklists, and a change to a checklist reaches every repository at once.
- **R2. The repository's `## Review guidelines`** in `AGENTS.md`, the section Codex also reads. The review skill already reads it, but no stack repository has it yet, so writing it in each repository comes before the rollout (step 2 below).
- **R3. The diff against the pull request's base,** which in a stack is the parent branch, never main.

### The report

- **F1. One inline comment per finding, in Codex's form.** A P1 or P2 badge, the problem in one sentence, the scenario that shows it and what was seen when it ran, and the fix. The priorities are the review skill's, which already match Codex's.
- **F2. One summary comment.** It names the command, the model, the commit reviewed, which reviewers ran, and how many findings each raised and how many survived verification. A re-run replaces it (`use_sticky_comment`).
- **F3. A machine-readable copy.** The run uploads its findings as JSON, the same fields as the comments, so the evaluation can read them without scraping.
- **F4. Nothing when nothing survives.** The summary says so in one line, and no inline comment is posted.

### Where it lives

- **W1. A reusable workflow in pypackage_template,** synced to every repository as the testing strategy's rule C4 requires. Each repository's copy is a caller of a few lines.
- **W2. The sign-in is a token from `claude setup-token`,** stored as the `CLAUDE_CODE_OAUTH_TOKEN` secret, so runs draw on the owner's Claude subscription rather than an API key. GitHub offers no account-wide secrets for Actions on a personal account, so the token is set in each repository by one `gh secret set` loop, and set again when it expires.

## Usage

1. Open or update a pull request.
2. Comment `/sonnet` on it.
3. Read the summary, fix the findings, resolve and minimize each thread.
4. On a change to numerics, comment `/opus` as well; the two summaries are separate.

## Rollout

1. **Pilot in geostack.** The workflow and the secret in geostack only, and the three commands tried on one real pull request, which settles D2.
2. **Review guidelines.** Each repository gets its `## Review guidelines` section, filled from its own traps and from what Codex has flagged there.
3. **The template.** The reusable workflow and its caller go into pypackage_template, then sync to every repository with the secret.
4. **The evaluation,** run once the commands exist everywhere.

## Evaluation

The question is which command finds what Codex finds, and what it adds, for its cost.

1. **The set.** Every inline Codex finding in the stack from 30 Nov to 13 Dec 2026, 244 in all, each with the commit it was made on and its P1 or P2 label.
2. **The runs.** For each finding's commit, run `/haiku`, `/sonnet` and `/opus` against the same base.
3. **What is counted.** For each command: the share of Codex's findings it reports (by file and line, then read by a person when they differ), the findings of its own that a person confirms, the wall time and the usage it spent.
4. **The decision.** If `/haiku` finds about as much as `/sonnet`, the reviewers merge into fewer. If a reviewer's confirmed findings are near zero in every run, it is dropped or merged. If `/opus` finds clearly more than `/sonnet`, it becomes the default for source changes.

The `eval-builder` skill in Claude Code builds and runs this kind of replay over a repository's past.

## Decisions for the owner

1. **The command names.** `/haiku`, `/sonnet`, `/opus`, or one `/review` with the model as an argument (`/review opus`).
2. **The default depth.** `/sonnet` everyday and `/opus` by hand, or `/opus` on every source change once the evaluation backs it.
3. **Inline comments.** Codex's form, inline (the loop stays the same), or the summary comment alone.
4. **The evaluation first or the pilot first.** The pilot in geostack can run while the evaluation is built; the evaluation decides the reviewer count either way.

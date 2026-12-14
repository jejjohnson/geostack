---
name: review
description: Review a diff, branch or pull request in any GeoStack repo. An Opus orchestrator routes the diff to the plugin's seven read-only reviewers on cheaper models (reuse, behaviour, numerics, tests, docs, style, API and boundaries), then confirms or drops every candidate before reporting it as P1 or P2. Reads the repo's own "Review guidelines" in AGENTS.md. Use when asked to review a change, before opening or updating a PR, or when Codex flags something and the miss should be recorded.
---

# Review a change

The method lives here, once; each repo's facts live in its `AGENTS.md`, under `## Review guidelines` (the section Codex also reads).
Every reviewer is read-only and reports; only this skill decides what reaches the report.

## 1. Find the base

Review only the change itself.

- An open PR: its base branch. In a stack that is the parent's branch, never `main`.
- A local branch: the branch it was cut from (`git merge-base origin/main HEAD` for a branch off main).

```bash
git diff --stat "$BASE"...HEAD
```

Note the files, the PR body if there is one, and the commits.

## 2. Route by what the diff touches

| The diff touches | Reviewers |
| --- | --- |
| Source code (`src/`) | reuse, behaviour, numerics, tests, docs, style, api |
| Tests only | tests, style |
| Docs, READMEs, notebooks, design pages | docs |
| `pyproject.toml`, lock files, CI, config | api |

A diff that touches several rows gets the union.
Skip a reviewer whose row is not touched; say which ran in the report.

## 3. Run the reviewers in parallel

This skill is the orchestrator and runs on Opus; the reviewers read the code on cheaper models.
The orchestrator's own context stays small: it reads the file list and the PR body to route, then only the candidates the reviewers return and the lines each one cites, never the whole diff.

Each reviewer is a plugin agent, named `geostack:<kind>-reviewer`, with its default model in its definition: Sonnet for reuse, behaviour, numerics, api and tests, Haiku for docs and style.
In **deep** mode (asked for by name, or by the `review:claude-deep` label) start the numerics and behaviour reviewers with `model: opus`; a model passed when starting an agent takes precedence over its definition.
Give each the base, the file list and, for a PR, its number.
Each reads its own checklist and the repo's `## Review guidelines`, and reports every candidate it suspects without filtering its own list.
A repository's own reviewers in `.claude/agents/` (grid numerics, spectral numerics, distributions and the like) run alongside these on Sonnet, with the same inputs, whenever their description fits the diff; their candidates go through the same verify pass.

## 4. Verify every candidate

Reviewers aim for recall; this step aims for precision. A candidate reaches the report only if it is confirmed here:

- **Run it** when it claims wrong behaviour: a short `uv run python -c "…"` that shows the failure, or the existing test that should catch it.
- **Read the cited lines** when it claims reuse, a convention or a missing doc: the existing symbol must exist at the path given, on the base.
- **Drop** what cannot be confirmed, what a linter or type checker already enforces, and what the repo's Review guidelines allow.
- **Merge** duplicates across reviewers into one finding.
- **Flag pre-existing** a confirmed finding about code the diff did not change; it is reported, but it does not hold up the merge.

Priority, as Codex labels it, so the two reports compare:

- **P1**: a wrong result, lost behaviour, a broken contract or boundary, a re-implementation of an existing name, or a test that cannot fail.
- **P2**: a misleading doc or claim, a convention, a missing test for an edge case, a cost.

## 5. Report

Most severe first, one block per finding:

```markdown
**🔴 P1 · `src/<pkg>/_src/<module>.py:120` · <what is wrong, in one sentence>**

<The input or scenario that shows it, and what was seen when it was run.>

**Fix:** <the concrete change, with the symbol or path to use>.

<details><summary>Why this was flagged</summary>

<reviewer> reviewer (<model>) · confirmed by the orchestrator, which <ran the check above | read the cited lines> · rule: <the Review guidelines bullet or checklist item>

</details>
```

🟡 marks P2; a pre-existing finding adds `· 🟣 pre-existing` after its priority.
Then one line: which reviewers ran on which model, and how many candidates each raised and how many survived.
For a PR, the docs reviewer also checks the body's claims against the diff, so run it even when no docs changed; a false claim is a P2 finding.

When a workflow runs this skill (the `review:claude` labels, `.github/workflows/claude-review.yml` in geostack), it asks for the same content as structured output and posts it itself; the review never writes to GitHub.

## 6. Learn from misses

When Codex (or a person) later flags something this review did not:

1. Name the reviewer that should have caught it.
2. Record it where it belongs, with the PR linked:
   - specific to the repo (a helper, a trap, a rule): a bullet in that repo's `## Review guidelines`;
   - true of the whole stack: a checklist item in that reviewer's agent file in this plugin.
3. If Codex was wrong because it did not know a rule (it asked for a deprecation window, for example), add the rule to the repo's Review guidelines so Codex stops raising it.

# CLAUDE.md

The rules for every agent live in `AGENTS.md`; this file adds only what is
specific to Claude Code.

@AGENTS.md

## Claude Code specifics

- **Template.** Passages marked `<!-- template-example: … -->` in the agent files
  still describe the template's example; rewrite them from real code as it
  lands (the `adopt-template` skill).
- **No local package.** Reusable code goes upstream, not into `src/`: to the
  library that owns it, in the lowest layer that may hold it. The layers are
  GeoStack (pipekit, geotoolz with xrtoolz, georeader), GeoNumerics (gaussx (a workspace: gaussx-sketch, -linalg, -infer),
  functax, argminax, integrix, geophysix, gridax, spectraldiffx, radiomax, tracerax), GeoML (geonnax,
  kernellib, filterax, vardax, gauss_flows, pyrox (a workspace: pyrox,
  -gauss, -xtreme, -gp, -lgm, -nn, -ssm),
  manipy) and GeoModels (plumax, radtrax, sesmax), under
  `references/<layer>/`; edges between layers point down ("The layers" in
  `AGENTS.md`).
- **georeader is not ours.** It is spaceml-org's: read it, never write it,
  commit or push in it, or open issues and PRs on its repository.
  `.claude/settings.json` denies edits there and its PreToolUse hook
  (`.claude/hooks/guard_readonly.py`) refuses shell writes and `gh` writes;
  if one refuses, don't work round it, ask.
- **Reuse first.** Search the capability indexes (`docs/api/capabilities.md`
  for GeoStack, `capabilities_{numerics,geoml,geomodels}.md` for the others)
  before writing a loader, a model, a training step or a helper in a script
  or a notebook; the "Reuse before you write" table in `AGENTS.md` maps the
  usual hand-rolled code to what already exists.
- **Two environments.** `make` / `uv run` for tests, lint, types and docs;
  `pixi run` for experiments, DVC and anything CI runs. The layers above
  GeoStack have their own pixi environments (`pixi run -e geomodels …`).
- **No conda-forge here?** `pixi lock` needs it. Push the branch and let
  `pixi-lock.yml` commit `pixi.lock` and the indexes.
- **Skills** in `.claude/skills/` load on their own when a task matches
  their description (or run them as `/<name>`):
  - adopting the template: `adopt-template`;
  - research workflow: `add-experiment`, `add-dataset`, `add-model`,
    `add-notebook`, `reproduce-results`, `write-up-results`;
  - shipping: `pre-pr-check`, `geostack-review`, `squash-commit`;
  - GitHub housekeeping: `link-gh-issues`;
  - the README, docs figures and mathematical reference of a stack
    library: `repo-readme`, `repo-docs-figures` and
    `repo-math-reference`, with `repo-design-docs` for its design docs,
    kept in `plugins/geostack/skills/` so the
    geostack plugin installs them in every repository;
  - the stack's three organising axes: `data-levels`, `modeling-cycle` and
    `six-step-cycle`, in the same place;
  - the house styles for Python, maths notation and pseudocode:
    `style-python`, `style-math` and `style-code-sketch`, in the same place;
  - the engineering standards for a stack library's tests, JAX
    performance, numerical stability and releases and CI:
    `repo-testing`, `jax-performance`, `numerical-stability` and
    `repo-release-ci`, in the same place;
  - reviewing a change in any stack repository: `review`, in the same
    place, with its seven reviewers in `plugins/geostack/agents/`.
- **Subagents** (`.claude/agents/`), both read-only, both used by
  `geostack-review`; run them on any diff that adds code, configs
  or pipeline stages, before committing:
  - `reuse-reviewer`: does the diff re-implement something in the package
    (`docs/api/capabilities.md`), a script, a config or a tool, or put
    reusable code in a script or notebook?
  - `reproducibility-reviewer`: seeds, hard-coded settings, incomplete DVC
    stages, leakage between splits, metrics written where nothing reads
    them, working-directory paths, results that cannot be regenerated.
- **GitHub.** When the `gh` CLI is unavailable, use the GitHub MCP tools for
  the same operations (PRs, issues, review threads, check runs).

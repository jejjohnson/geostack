# AGENTS.md

Standing instructions for every coding agent working in this repository (Claude Code, Copilot, Codex, …). `CLAUDE.md` and `.github/copilot-instructions.md` point here. Rules that matter only for some files are in `.claude/rules/`: see "Rules by path".

## What this repo is

The GeoStack umbrella repository: the design, the experiments and the write-up for a JAX-native research stack for geophysical modeling, inference and data assimilation. **It has no package of its own**, so there is no `src/`. The reusable code lives in the libraries under `references/`, which are git submodules; thin scripts and notebooks here compose them, Hydra configs hold every setting, a DVC pipeline ties data, code, configs and results together, and MyST docs write it up.

The lenses, courses, applications and knowledge base live in [geoknowledge](https://github.com/jejjohnson/geoknowledge). Pages here link to them with `[text](xref:geoknowledge#label)`.

geostack also publishes a Claude Code plugin for every repository of the stack (`plugins/geostack/`), and a generated marketplace of all the libraries' plugins (`.claude-plugin/marketplace.json`); the design is [`docs/design/skill_tree.md`](docs/design/skill_tree.md).

### The layers

| Layer | `references/…` | Libraries | pixi environment | Capability index |
|---|---|---|---|---|
| GeoStack | `geostack/` | pipekit, geotoolz (holds xrtoolz too), georeader | every environment (`default`) | [`capabilities.md`](docs/api/capabilities.md) |
| GeoNumerics | `numerics/` | gaussx, functax, argminax, integrix, geophysix, spectraldiffx, gridax, meshax, radiomax, diagnostix, tracerax | `numerics` | [`capabilities_numerics.md`](docs/api/capabilities_numerics.md) |
| GeoML | `geoml/` | geonnax, kernellib, filterax, vardax, gauss_flows, pyrox, manipy, rbig | `geoml` | [`capabilities_geoml.md`](docs/api/capabilities_geoml.md) |
| GeoModels | `geomodels/` | plumax, radtrax, sesmax | `geomodels` | [`capabilities_geomodels.md`](docs/api/capabilities_geomodels.md) |

Edges between layers point down: GeoModels may import GeoML, GeoStack and GeoNumerics; GeoML may import GeoStack and GeoNumerics; GeoStack may import GeoNumerics; GeoNumerics imports none of the others. pipekit, gaussx, functax, argminax and integrix also rank as Core, below GeoStack and GeoNumerics, so both may import them; their submodules stay in the directories above. The tiers inside each layer are on [the dependency graph](docs/api/dependency_graph.md).

Each environment installs its layer and the layers it may import, every library from its submodule, so the libraries' own git pins of one another are ignored. A fresh clone has empty submodule folders until `git submodule update --init`.

### Boundaries

- **Dependencies point one way: scripts and notebooks → upstream libraries.** Library code never imports a script, Hydra, DVC or a notebook, and takes plain arguments (numbers, paths, arrays), not a `DictConfig`, so it can be tested and reused without a config.
- **Side effects live in scripts.** Reading configs, choosing paths, and writing metrics and figures happen in `scripts/`; the libraries compute.
- **Reusable code goes upstream**, into the library that owns the concept, in the lowest layer that may hold it, with its test there. A function that a second script or notebook needs is reusable. It does not go into a new local package.
- **Data and results never go into git.** They are DVC outputs or `dvc add` pointers; the exceptions are the `cache: false` metrics JSON and the figures under `docs/images/`.
- **georeader is read-only.** It is spaceml-org's library, not ours: geostack pins it and reads it. Never edit, commit or push in `references/geostack/georeader`, and never open issues, pull requests or comments on its repository. Moving the pin to another upstream commit is fine. When a name clashes with it, the copy in our library changes. If a guard refuses a command there, ask instead of working round it.

## Rules by path

Claude Code loads a rule file when it opens a matching file. With any other agent, read the file before you change anything on its paths.

| Before you change… | Read |
|---|---|
| `configs/`, `dvc.yaml`, `scripts/`, `data/`, `results/` | [`.claude/rules/pipeline.md`](.claude/rules/pipeline.md) |
| `notebooks/`, `marimo_notebooks/` | [`.claude/rules/notebooks.md`](.claude/rules/notebooks.md) |
| `docs/`, `myst.yml`, `references.bib`, `CITATION.cff` | [`.claude/rules/docs.md`](.claude/rules/docs.md) |
| `tests/` | [`.claude/rules/tests.md`](.claude/rules/tests.md) |
| `references/`, `pixi.toml`, `plugins/`, `skill_tree/`, and the scripts that read the submodules | [`.claude/rules/stack.md`](.claude/rules/stack.md) |

The step-by-step recipes for the common jobs are the skills in `.claude/skills/<name>/SKILL.md`, plain Markdown that any agent can follow.

## Reuse before you write

The stack has thousands of public names, so what you are about to write often exists.

1. **Search the four capability indexes** (the table above): every public name of every library, once, with a one-line summary. They are generated, and a test keeps them current.
2. **Search `scripts/` and `configs/`**: an entry point or a setting may already do it.
3. **If it is missing, add it upstream**, not inline in the one script or notebook that needs it today.
4. **One object, one name.** Two modules never export the same name for different things. A deliberate exception goes into `ALLOWED_SHARED_NAMES` in `scripts/capabilities.py` with its reason. `KNOWN_CLASHES` there lists the duplicates of today and only shrinks: remove the duplicate instead of adding to it.

| You are about to write… | Use instead |
|---|---|
| A loader, operator, model, metric or training loop in a script or notebook | the upstream library that owns it |
| A literal learning rate, epoch count, seed or split fraction | a key in `configs/`, overridden on the command line |
| A config dataclass written by hand | hydra-zen `builds(TheClass, populate_full_signature=True)` |
| A shell script that runs the steps in order | a stage in `dvc.yaml`, run with `dvc repro` |
| A loop calling `jupytext` / `nbconvert` | `pixi run notebooks-to-ipynb` |
| A reference typed into a page | an entry in `references.bib`, cited with `[@key]` |

## Working in the repo

pixi manages the environments and runs every task, here and in CI: `pixi run <task>`, and `pixi task list` shows them all. There is no Makefile and no uv environment. Never `pip install` or `conda install` into an environment: a dependency goes into `pixi.toml` and the lock is regenerated, or the next machine does not have it.

```bash
pixi run test-unit                    # the unit tier: no submodules, a few seconds
pixi run pytest tests/test_capabilities.py -v -o addopts=          # one test file
pixi run -e geoml pytest tests/test_capabilities.py -o addopts=    # in one layer's environment
pixi run check                        # lint, format-check, typecheck and every test
pixi run docs                         # the site; no workflow builds it on a pull request
```

`pixi lock` needs conda-forge. Where it is unreachable, push the branch and let `pixi-lock.yml` commit `pixi.lock` and the indexes.

### Before every commit

- While you work, run the tests of what you changed, once. Run `pixi run check` once at the end, before the pull request, and fix every failure.
- Do not re-run passing checks, benchmark, or compare old and new unless asked. For a bug that is hard to reproduce or a risky change (a migration, a moved submodule), check as much as you need to.
- Lint and format cover the entire repo, so never check a subdirectory alone.
- The `pre-pr-check` skill lists what a change to a submodule, a dependency, the pipeline, a skill or the docs needs on top.

If a check cannot run where you are (no pixi, no submodules), say which one and leave it to CI.

## How to work

- State your assumptions. If a request has several readings, name them; if something is unclear, stop and ask; say so when a simpler approach exists.
- Do what was asked, with the least code that solves it, in the style of the file you are in. If you notice other work worth doing, list it at the end and leave it alone.
- A bug fix or a feature comes with the test that would have caught it.

## Git, commits and pull requests

- **Never** push to or merge into `main` unless explicitly told to ("push to main", "merge to main"). Work on a feature branch and commit locally; never run `git push` unless asked. "Merge the branch" means push the feature branch, not merge into `main`. Confirm before any action that affects a shared branch.
- Commit messages and PR titles follow [Conventional Commits](https://www.conventionalcommits.org/) with a lowercase subject; CI checks PR titles.
- release-please cuts the releases and bumps the version; don't bump it by hand.
- **Never replace or remove an existing PR title or description.** An agent called for a small follow-up tends to write a fresh description scoped to its own work and silently discard the rest: read the existing one first, and only append checklist items or update their status.
- After you fix a review comment, resolve its thread. Don't resolve threads you didn't address. Where GraphQL is refused (Claude's cloud sessions), use the GitHub tools the session offers for review threads.
- Issues follow the label taxonomy and epic model in [`CONTRIBUTING.md`](CONTRIBUTING.md).
- Plans and scratch design notes go in `.plans/` (gitignored); track work in GitHub issues.

## Review guidelines

Every reviewer reads this section: the geostack plugin's `review` skill and its seven reviewers, `geostack-review` with the two reviewers in `.claude/agents/`, Codex and Copilot. The checklist and the report format are in [`CODE_REVIEW.md`](CODE_REVIEW.md). When a review misses something that a later review or a person catches, add it here with the PR linked.

- **Where code lives:** a loader, model, metric or helper added to a script or a notebook, or any new `src/`, belongs upstream; an edge between libraries points down the layers.
- **Reproducibility:** settings come from `configs/`, draws are seeded from the config, a DVC stage declares everything it reads and writes, and a number or figure in the docs comes from a committed pipeline output or notebook.
- **Generated files:** `docs/api/capabilities*.md`, `docs/api/dependency_graph.md`, the diagram in `README.md`, the measured tables of `docs/design/skill_tree_*.md` and `.claude-plugin/marketplace.json` were regenerated, not edited.
- **The lists that only shrink** (`KNOWN_CLASHES` and `KNOWN_UNLISTED` in `scripts/capabilities.py`, and `KNOWN` in `scripts/dependency_graph.py` and `tests/test_ci_conformance.py`) gained no entry.
- **Do not flag:** lint in `notebooks/` and `marimo_notebooks/` (ruff skips them on purpose), or the aligned shape comments in the docs' Python sketches (`ruff format` leaves Markdown alone on purpose).

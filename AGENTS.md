# AGENTS.md

Standing instructions for **every** coding agent working in this repository
(Claude Code, Copilot, Codex, Gemini, …). This is the single source of truth:
`CLAUDE.md` and `.github/copilot-instructions.md` point here.

> **Template note.** This repository started from a GitHub template for
> research projects. Passages that still describe the template's example
> (its configs, its DVC stages, its notebooks) start with an HTML
> comment `<!-- template-example: … -->`; after adopting the template, rewrite each
> of them from your own code (the `adopt-template` skill walks through
> the whole adoption). List them with
> `grep -rnE '(<!--|#) template-example:' --exclude-dir=.git --exclude-dir=.venv --exclude-dir=.pixi .`.
> Everything without the marker is a rule for every project made from the
> template.

## What this repo is

The GeoStack umbrella repository: the design, the experiments and the
write-up for a JAX-native research stack for geophysical modeling,
inference and data assimilation. **It has no package of its own.** The
reusable code lives in the libraries it builds on, twenty-two of them in four
layers (GeoStack, GeoNumerics, GeoML, GeoModels; see "The layers" below); thin
scripts and notebooks here compose them, Hydra
configs hold every setting, a DVC pipeline ties data, code, configs and
results together, and MyST docs write it up. Anything a script or a
notebook needs twice goes upstream into the library that owns the concept,
not into a local package.

The stack's lenses, courses, applications and knowledge base live in their own repository, [geoknowledge](https://github.com/jejjohnson/geoknowledge), and its site; pages here link to them with cross-site references, `[text](xref:geoknowledge#label)`, resolved through `references` in `myst.yml`.

| Path | Owns |
|---|---|
| `references/<layer>/` | Git submodules of the libraries geostack builds on, one folder per layer (`geostack/`, `numerics/`, `geoml/`, `geomodels/`; see "The layers"). Installed into pixi from there (`pixi.toml`): GeoStack in every environment, the other layers in their own environments. Read them for the real API; change them upstream, never here |
| `scripts/` | Entry points: `convert_notebooks.py` (jupytext → `.ipynb`), `capabilities.py` (the capability indexes of the upstream libraries, one per layer) |
| `dvc.yaml` | The pipeline (no stages yet; add them with the `add-experiment` skill) |
| `data/{raw,processed,external}/`, `results/{metrics,figures,tables}/` | DVC-managed data and outputs: gitignored except the `.gitkeep` files, `.dvc` pointers and the `cache: false` metrics JSON |
| `notebooks/` | Jupytext percent-format `.py` notebooks (`01_eda.py`) |
| `marimo_notebooks/` | marimo notebooks (`01_exploration.py`) |
| `docs/`, `myst.yml`, `references.bib` | MyST documentation (notes, tutorials, API pages, capability indexes) and its bibliography |
| `CITATION.cff` | How to cite the project |
| `.claude-plugin/marketplace.json`, `plugins/geostack/`, `skill_tree/cards/` | The skill tree for projects that build on the stack: the generated marketplace of every library's plugin, geostack's root plugin (`role-ladder`, the three axes `data-levels`, `modeling-cycle` and `six-step-cycle`, the `repo-readme`, `repo-docs-figures`, `repo-math-reference`, `repo-tutorials` and `repo-design-docs` standards, the three `style-*` house styles, and the `review` skill with its seven reviewers in `plugins/geostack/agents/`), and the contract cards geostack holds for libraries that ship none |

### The layers

| Layer | `references/…` | Libraries | pixi environment | Capability index |
|---|---|---|---|---|
| GeoStack | `geostack/` | pipekit, geotoolz (uv workspaces; members under `packages/`; geotoolz holds xrtoolz too), georeader | every environment (`default`) | [`docs/api/capabilities.md`](docs/api/capabilities.md) |
| GeoNumerics | `numerics/` | gaussx (a workspace: gaussx-sketch, gaussx-linalg, gaussx-infer, and a thin gaussx that re-exports them), functax, argminax, integrix, geophysix, spectraldiffx, gridax (a workspace; the package is under `packages/`), radiomax, tracerax | `numerics` | [`capabilities_numerics.md`](docs/api/capabilities_numerics.md) |
| GeoML | `geoml/` | geonnax, kernellib, filterax, vardax, gauss_flows, pyrox (a workspace: pyrox, -gauss, -xtreme, -gp, -lgm, -nn, -ssm), manipy | `geoml` | [`capabilities_geoml.md`](docs/api/capabilities_geoml.md) |
| GeoModels | `geomodels/` | plumax, radtrax, sesmax (a workspace: sesmax, sesmax-core, sesmax-ocean, sesmax-experiment) | `geomodels` | [`capabilities_geomodels.md`](docs/api/capabilities_geomodels.md) |

Edges between layers point down: GeoModels may import GeoML, GeoStack and
GeoNumerics; GeoML may import GeoStack and GeoNumerics; GeoStack may import GeoNumerics, and GeoNumerics imports
none of the others. The dependency graph also ranks pipekit, gaussx, functax, argminax and integrix as Core, below GeoStack and GeoNumerics, so both may import them; their submodules stay in the directories above. Each environment installs its layer and the layers it
may import, every library from its submodule (`[pypi-options.dependency-overrides]`
in `pixi.toml`), so the libraries' own git pins of one another are ignored.

### Boundaries

These hold for every project made from the template:

- **Dependencies point one way: scripts and notebooks → upstream
  libraries.** Library code never imports a script, Hydra, DVC or a
  notebook. It takes plain arguments (numbers, paths, arrays), not a
  `DictConfig`, so it can be tested and reused without a config.
- **Side effects live in scripts.** Reading configs, choosing paths, writing
  metrics and figures happen in `scripts/`; the libraries compute. A
  function that a script and a notebook both need belongs upstream.
- **Data and results never go into git.** They are DVC outputs or `dvc add`
  pointers; `.gitignore` keeps `data/*` and `results/*` out.
- **Every library geostack builds on is a submodule in its layer's folder and
  is listed in its layer's table** in `scripts/capabilities.py` (`UPSTREAM`,
  `NUMERICS`, `GEOML`, `GEOMODELS`), so its API joins that layer's index.
- **Edges between layers point down** (see "The layers"). Code that would
  make a lower layer import a higher one belongs in the higher layer.
  Within a layer, each repository, or a group of packages inside one, has a tier and imports only lower tiers;
  every library edge counts (extras, lazy and guarded imports; not dev, docs
  or tutorial dependency groups),
  every import is declared, and a reverse edge is fixed by moving code, never
  by a re-export. The rules, the graph and where it breaks them today are on
  [`docs/api/dependency_graph.md`](docs/api/dependency_graph.md);
  `tests/test_dependency_graph.py` checks them, with a `KNOWN` list in
  `scripts/dependency_graph.py` that only shrinks. A new submodule gets its
  layer and tier in `TIERS` there.
- **georeader is read-only.** It is spaceml-org's library
  ([spaceml-org/georeader](https://github.com/spaceml-org/georeader)), not
  ours: geostack pins it and reads it. Never edit, commit or push in
  `references/geostack/georeader`, and never open issues, pull requests or
  comments on its repository; moving the pin to another upstream commit is
  fine. De-duplication never moves code into georeader and files nothing
  there: when a name clashes with it, the copy in our library changes. The
  guards: `scripts/check_readonly_submodules.py` (pre-commit and the Lint
  workflow), the deny rule and hook in `.claude/settings.json`, and the
  push URL `make install` disables. A further third-party submodule joins
  `READ_ONLY` in that script.

## What it is built on

Each tool brings a rule. Breaking one runs fine once on your machine and
fails on the next run, the next machine or in CI.

| Tool | Used for | The rule it brings |
|---|---|---|
| **pixi** (`pixi.toml`, `pixi.lock`) | The runtime and CI environment: Python, NumPy, SciPy, xarray, netCDF4, matplotlib, DVC, hydra-core, hydra-zen, OmegaConf (conda-forge first, PyPI second); extra environments `docs`, `marimo`, `background` (for geoknowledge's background notebooks, which import the stack: `pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/<name>.py` from a geoknowledge checkout), `viz` (Zarr, COG and vector viewing; solve group `viz`), `jupyterlab` and `jupyterlab-ai` (the server alone, no stack; every other environment is its kernel through pixi-kernel, see `docs/tutorials/jupyterlab.md`), and one per layer above GeoStack: `numerics`, `geoml`, `geomodels` (solve group `geo`, apart from the default solve) | CI's test, lint, type-check, DVC and docs workflows run through `pixi run`. A runtime dependency goes into `pixi.toml` and the lock is regenerated (`pixi lock`, commit `pixi.lock`); one the package imports also goes into `dependencies` in `pyproject.toml`, so the package installs on its own. Never `pip install` / `conda install` into an environment by hand. |
| **uv** (`pyproject.toml`, `Makefile`) | The local developer loop: pytest, ruff, ty, pre-commit, the MyST CLI | The uv environment holds the tooling but not the upstream libraries, Hydra or DVC: lint, types and docs run with `make` / `uv run`; tests, the capability index and experiments with `pixi run` (`make test` / `make capabilities` call pixi). `uv.lock` is gitignored: `pixi.lock` is the lockfile of record. Always `uv run`, never the system Python. |
| **Hydra** + **OmegaConf** (`configs/`) | Every setting of a run, composed from config groups and overridden on the command line | No hard-coded hyperparameter, seed, split or path in a script; read it from `cfg`. Outputs the pipeline tracks go to fixed project-root paths (`get_original_cwd()`), not into Hydra's run directory. |
| **hydra-zen** | Configs generated from Python signatures (`builds`, `make_config`, `ZenStore`) | The structured config is built from the class it configures (`builds(TheClass, populate_full_signature=True)`), so the two cannot drift apart. |
| **DVC** (`dvc.yaml`, `.dvc/`, `.dvcignore`) | Data versioning and the pipeline from raw data to metrics | Every stage declares everything it reads (`deps`, `params`) and everything it writes (`outs`, `metrics`, `plots`); commit `dvc.lock` and `.dvc` pointer files, never the data. |
| **NumPy** / `random` (optionally PyTorch) | Numerics and random draws | Seed once per run, from the config, with an explicit `np.random.default_rng(seed)` passed down. |
| **jupytext** / **marimo** | Notebooks as plain `.py` files | No `.ipynb` is committed (`*.ipynb` is gitignored); notebooks import from the package instead of defining reusable code. |
| **MyST** (`mystmd`, `myst.yml`) | Documentation and the write-up, with citations from `references.bib` | Pages are MyST Markdown listed in the `myst.yml` toc; cite with `[@key]`. |
| **pytest**, **ruff**, **ty** | Tests, lint and format (line length 88), type checks | See "Before every commit". |

## Reuse before you write

Before writing a loader, a model, a training step, a metric or a helper —
in the package, a script or a notebook — find out whether it exists:

1. **Search the capability indexes.** One page per layer lists every
   public name in its libraries, once, with a one-line summary:
   [GeoStack](docs/api/capabilities.md),
   [GeoNumerics](docs/api/capabilities_numerics.md),
   [GeoML](docs/api/capabilities_geoml.md) and
   [GeoModels](docs/api/capabilities_geomodels.md). They are generated
   (`make capabilities`) and checked by `tests/test_capabilities.py`, so they
   are current.
2. **Search the scripts and configs**: an entry point may already do it
   (`scripts/`), and a setting may already exist (`configs/`).
3. **If it is missing, add it upstream** in the library that owns the
   concept, with a test, not inline in the one script or notebook that
   needs it today.
4. **One object, one name.** Two modules never export the same name for
   different things (`tests/test_capabilities.py`); a deliberate exception
   goes into `ALLOWED_SHARED_NAMES` in `scripts/capabilities.py` with its
   reason. The layers above GeoStack ship with clashes today, most of them
   duplicate implementations; they are listed in `KNOWN_CLASHES` with why,
   and the test fails on a new one and on one that no longer clashes, so the
   list only shrinks. Do not add to it; remove the duplicate instead.

| You are about to write… | Use instead |
|---|---|
| A loader, operator, model or training loop in a script or notebook | the upstream library that owns it (search the [capability indexes](docs/api/capabilities.md)) |
| A literal learning rate, epoch count, seed or split fraction | a key in `configs/`, overridden on the command line |
| A config dataclass written by hand | hydra-zen `builds(TheClass, populate_full_signature=True)` |
| A shell script that runs the steps in order | a stage in `dvc.yaml`, run with `dvc repro` |
| A loop calling `jupytext` / `nbconvert` to make `.ipynb` files | `scripts/convert_notebooks.py` (`pixi run notebooks-to-ipynb`) |
| `os.path.join`, string paths | `pathlib.Path` |
| A reference typed into a page | an entry in `references.bib`, cited with `[@key]` |

## The contracts

The step-by-step for each is a skill (see "Recipes").

### 1. Reusable code lives upstream

- geostack has no `src/` package. Reusable code goes into the upstream
  library that owns the concept, in the lowest layer that may hold it (see
  "The layers"), typed, documented and tested there, and appears here
  through the capability indexes.
- Functions take plain arguments (paths as `str | Path`, numbers, arrays)
  and return values; they do not read configs, environment variables or
  global state, and do not write files unless that is their job and the
  path is an argument.
- Randomness comes from a seed or generator the caller passes, seeded once
  by the entry point from the config.

### 2. Configs: every setting in `configs/`

- Each entry point has one entry config in `configs/`; alternatives are
  config groups (e.g. `configs/model/`, `configs/data/`) chosen with `model=<name>` /
  `data=<name>` and composed through its `defaults` list.
- A script reads every value from `cfg`; a new hyperparameter is a new key,
  with its default in the YAML, never a literal in Python.
- A config group option must provide every key the script reads from that
  group (when a script builds `cfg.model` with `hydra.utils.instantiate`,
  every `configs/model/*.yaml` names its class in `_target_` and lists that
  class's constructor arguments; add a test that builds every option).
- Sweeps are Hydra multirun (`-m training.lr=0.001,0.01`); a sweep whose
  jobs write to the same fixed output path overwrites itself, so give each
  job its own output or use DVC experiments.
- A hydra-zen entry point generates its configs from
  signatures; keep the two entry points configuring the same objects.

### 3. The pipeline: DVC stages declare everything

- Each stage in `dvc.yaml` has a `cmd` and lists as `deps` the script, the
  upstream code it imports (the submodule folder of each library,
  `references/<layer>/<library>`, or `pixi.lock`, so a moved pin reruns the
  stage) and the data it reads; as `params` the config
  keys it uses (keys that exist in the params file — a Hydra defaults group
  such as `model` is not a key of `configs/train.yaml`; depend on the group
  file instead); as `outs` what it writes. An output path must not contain
  files git tracks: DVC refuses to reproduce such a stage (no `.gitkeep`
  inside an output directory; the stage's script creates the directory).
- Metrics are flat JSON dicts of scalars (final or summary values) under
  `results/metrics/`, declared with `cache: false`; per-epoch or per-step
  values are plots (CSV or JSON) under `results/figures/`; the script writes
  exactly the paths the stage declares, and notebooks read those shapes.
- Raw data enters with `dvc add` (commit the `.dvc` pointer) and leaves
  with `dvc push`; `dvc.lock` is committed after `dvc repro`. The template
  itself ships no `dvc.lock` (it has no data and no remote, so the lock
  would pin placeholder outputs nobody can pull); commit one after your
  first `dvc repro`.
- What DVC expects in git must not be gitignored: the `.dvc` pointers and
  the `cache: false` metrics files (without them in `HEAD`,
  `dvc metrics diff` has nothing to compare). `git check-ignore -v <path>`
  shows the rule that hides a file; keep the template's
  `!data/raw/*.dvc` and `!results/metrics/*.json` exceptions when you
  change `.gitignore`.

### 4. Results: regenerable from a commit

- A number or figure in the docs or a paper comes from a pipeline output
  (or a notebook that reads one), never from a one-off session.
- Train / validation / test splits are made once, from config fractions and
  a seed, before any fitting; statistics used to transform data are fitted
  on the training split only.

### 5. Notebooks

- `notebooks/**/*.py` (including `notebooks/reports/`) are jupytext
  percent-format scripts: a YAML header, then `# %%` / `# %% [markdown]`
  cells. `.ipynb` files are generated locally
  (`pixi run notebooks-to-ipynb`) and never committed.
- `marimo_notebooks/*.py` are marimo apps (`app = marimo.App(...)`,
  `@app.cell` functions) with a PEP 723 `# /// script` header listing their
  dependencies.
- Notebooks import from the package and read pipeline outputs; figures for
  the docs are saved under `docs/images/<notebook_name>/` and committed with
  the notebook.
- ruff skips both directories (`exclude` in `pyproject.toml`); CI only
  checks that `notebooks/*.py` parse.

### 6. Docs and citation

- Pages are MyST Markdown under `docs/`, each listed in the `myst.yml` toc;
  the bibliography is `references.bib`; `CITATION.cff` says how to cite the
  project and is validated in CI when it changes.

## What enforces them

| Check | Enforces |
|---|---|
| `tests/test_capabilities.py` | each layer's capability index is current; no new name bound to two objects (GeoStack in `ci.yml`'s test job, the other layers in its `layers` job) |
| `tests/test_dependency_graph.py` | no cycle, no upward or same-tier edge, no undeclared import beyond `KNOWN`; the diagram in `README.md` and `docs/api/dependency_graph.md` is current |
| `tests/test_skill_shelf.py` | the measured tables of the skill-shelf pages (`docs/design/skill_tree_<library>.md`) match the submodules; every public name of a shelf's library belongs to a unit; a dependent that subclasses a unit's name receives its card |
| `tests/test_skill_tree.py` | the skill tree at the pins: no cycle; a "Builds on" block that a repository's `SKILL.md` carries equals what `scripts/skill_tree.py` generates; skills, descriptions and contract cards stay within their budgets; no skill names a skill of a repository that is not below it; every repository that another builds on has a contract card, and each `package.name` a card writes is public; a library's copy of the shelf check equals `scripts/templates/skill_shelf.py`; `.claude-plugin/marketplace.json` is current |
| `tests/test_builds_on.py` | each repository's `builds-on` node (`scripts/builds_on.py`): parents are the edges no other edge reaches, ancestors imported directly keep their unit cards, a base repository's parents are the root standards; a node a repository carries is current (BO-1) and every node is within budget (BO-2) |
| `tests/test_shelf_check.py` | the shelf check that every library with a shelf carries (`scripts/templates/skill_shelf.py`): its gates SH-1 to SH-3 on a library of one module and of two |
| `pixi-lock.yml` | on a feature branch whose `pixi.toml`, submodules or `capabilities.py` changed: regenerates `pixi.lock` and the indexes and commits them |
| ruff (`make lint`), ty (`make typecheck`) | Lint (`E F I UP B SIM RUF`) and types on `scripts/`; `lint.yml` also runs `ruff format --check .`, which leaves Markdown alone so the docs' sketches keep their aligned shape comments |
| `.pre-commit-config.yaml` (`make precommit`) | ruff, ruff-format, whitespace, YAML / JSON syntax, files over 5 MB |
| `notebooks.yml` | `notebooks/*.py` parse; warns on committed `.ipynb` |
| `dvc-check.yml` | `dvc status` and `dvc dag` run on PRs touching the pipeline |
| `experiment-report.yml` | A PR comment with `dvc metrics diff`, `dvc params diff`, `dvc status`, on PRs that touch the pipeline, its configs or its scripts |
| `reproducibility.yml` | The whole pipeline (`dvc repro`) weekly and on demand |
| `citation.yml` | `CITATION.cff` validates |
| `conventional-commits.yml` | PR titles are Conventional Commits with a lowercase subject |

## Recipes

Step-by-step recipes for the common jobs live as plain Markdown in
`.claude/skills/<name>/SKILL.md` (Claude Code loads them automatically; any
agent can read and follow them), and two read-only review checklists in
`.claude/agents/`:

| Job | Recipe |
|---|---|
| Turn a fresh copy of the template into your project | `adopt-template` |
| Add an experiment: a config, a DVC stage, metrics, a sweep | `add-experiment` |
| Add a dataset: DVC-tracked raw data, a loader, a data config, splits | `add-dataset` |
| Add a model: a class, a config-group option, the training wiring | `add-model` |
| Add or update a jupytext or marimo notebook | `add-notebook` |
| Reproduce the results, or debug a pipeline that does not reproduce | `reproduce-results` |
| Write up methods and results in the MyST docs, cite, update `CITATION.cff` | `write-up-results` |
| Verify before a PR | `pre-pr-check` |
| Review a change | `geostack-review` (+ the read-only `.claude/agents/reuse-reviewer.md` and `reproducibility-reviewer.md`); in any stack repository, `review`, in `plugins/geostack/skills/`, with its seven reviewers in `plugins/geostack/agents/` |
| Write a squash commit message | `squash-commit` |
| Write, rebuild or review the README of a stack library (vardax, argminax, …) | `repo-readme`, in `plugins/geostack/skills/` |
| Draw, place or update the figures of a stack library's docs | `repo-docs-figures`, in `plugins/geostack/skills/` |
| Plan, write or review the mathematical reference of a stack library's docs | `repo-math-reference`, in `plugins/geostack/skills/` |
| Plan, port, write or review a stack library's tutorial series of executed notebooks | `repo-tutorials`, in `plugins/geostack/skills/` |
| Write or review a stack library's design docs, a boundary or a decision record | `repo-design-docs`, in `plugins/geostack/skills/` |
| Place data, a method or a next step on the stack's three axes | `data-levels`, `modeling-cycle`, `six-step-cycle`, in `plugins/geostack/skills/` |
| Write or review Python, maths notation or pseudocode in a stack library | `style-python`, `style-math`, `style-code-sketch`, in `plugins/geostack/skills/` |
| Open or link GitHub issues | `link-gh-issues` (templates in `.github/ISSUE_TEMPLATE/`; `make gh-labels`, `gh-sub`, `gh-block`, `gh-show`) |

A research project is not a library other projects build on, so the
template ships no downstream plugin or `llms.txt`; the skills above are for
work inside the project.

geostack does publish one thing for other projects: the skill tree.
`.claude-plugin/marketplace.json` lists every library's Claude Code plugin,
each with the plugins of the libraries it builds on, and geostack's own
plugin (`plugins/geostack/`: `role-ladder`, the three axes (`data-levels`,
`modeling-cycle`, `six-step-cycle`), the `repo-readme`,
`repo-docs-figures`, `repo-math-reference`, `repo-tutorials` and `repo-design-docs` standards, and the
`style-python`, `style-math` and `style-code-sketch` house styles, and the
`review` skill with its seven reviewers). It is generated
(`make skill-tree`); the design is
[`docs/design/skill_tree.md`](docs/design/skill_tree.md). Inside the stack,
where plugins from other repositories do not load, each repository carries
one generated skill instead, `.claude/skills/builds-on/SKILL.md`: its parents,
their cards and where their skills are (`scripts/builds_on.py`).

## Working in the repo

Two environment managers share the repo. uv (via `make`) is the local
developer loop; pixi is what CI and the experiments run in.

```bash
make install              # uv sync --all-groups + pre-commit hooks
make test                 # pixi run pytest -v -o addopts=   (no coverage)
make test-cov             # pytest with the coverage report (pyproject addopts)
make lint                 # ruff check .   (entire repo)
make format               # ruff format . && ruff check --fix .
make typecheck            # ty check scripts
make precommit            # pre-commit on every file
make capabilities         # regenerate the four capability indexes (one per layer)
make dependency-graph     # regenerate the dependency graph (README.md, docs/api/)
make skill-shelves        # regenerate the measured tables of the skill-shelf pages
make skill-tree           # regenerate the plugin marketplace and print the skill tree (scripts/skill_tree.py --write <repo> writes a repository's blocks)
make builds-on            # check every repository's builds-on node (scripts/builds_on.py --write <repo> writes one, --preview DIR all)
make docs                 # myst build --html  (into _build/html)
make docs-serve           # myst start (live preview)
make help                 # every target
```

```bash
pixi install                          # the default environment (-e <env> for another)
pixi run test                         # pytest -v with coverage (what CI runs)
pixi run lint                         # ruff check .      (what CI runs)
pixi run typecheck                    # ty check scripts/ (what CI runs)
pixi run dvc repro                    # the whole pipeline (dvc repro <stage>: one stage + upstream)
pixi run dvc status                   # what changed since dvc.lock
pixi run dvc dag                      # the stage graph
pixi run dvc add data/raw/<file>      # track a raw file (commit the .dvc pointer)
pixi run dvc push                     # upload data (dvc pull downloads); needs a
                                      # remote: dvc remote add -d <name> <url>
pixi run dvc metrics diff             # compare metrics with the last commit
pixi run notebooks-to-ipynb           # notebooks/**/*.py → .ipynb (local only)
pixi run -e docs docs-build           # what pages.yml runs
pixi run -e jupyterlab lab
pixi run -e marimo marimo-edit
pixi run -e geomodels python notebooks/geomodels/<notebook>.py   # a GeoModels page's notebook
pixi run -e geoml pytest tests/test_capabilities.py -o addopts=   # one layer's index
```

`pixi.toml` pins `python` below 3.14: Hydra 1.3 does not run on Python
3.14 (`ValueError: badly formed help string` from argparse). Lift the pin
(and re-lock) only once the Hydra release in `pixi.lock` supports it.

Run one test with `uv run pytest tests/test_capabilities.py -v -o addopts=`.

### Test tiers

- Three tiers, by what a test reads. Unmarked tests check the scripts on small inputs written in the test; they need no submodule and run in seconds (`make test-unit`). `pins` tests check this repository against the libraries at their submodule pins (the dependency graph, the capability indexes, the skill shelves and the skill tree); `tests/conftest.py` skips them when the submodules are not checked out. `prototype` tests rerun a design page's prototype script and compare what it prints with the page; a design page records a decision, often about code that has since merged upstream, so they are skipped unless asked for with `--prototypes` (`make test-prototypes`) and never run in CI. The markers are registered in `pyproject.toml` and `--strict-markers` refuses any other.
- CI ("CI", `ci.yml`) runs `pytest -v` with the coverage `addopts` on Ubuntu, and on macOS too for pushes to `main`; it uploads `coverage.xml` and gates nothing on it. A PR runs only the test files whose area it changes (`tests/areas.py` maps each test file to the paths it reads; a test that reads a new path adds it there), and a PR in the middle of a stack runs the unit tier only. "What Runs On A Pull Request" in `CONTRIBUTING.md` lists every workflow's trigger.
- A check over the whole stack reads each source file once per run (`skill_shelf.file_facts`, `dependency_graph._file_imports`); a new one reuses them rather than parsing the submodules again.
- `filterwarnings = ["error", "ignore::DeprecationWarning"]` turns any
  other warning into a failure; `xfail_strict = true`.
- Keep tests fast and offline. A test that needs data, a network or minutes
  of compute gets a marker: register it under `markers` in
  `[tool.pytest.ini_options]` first, deselect it in the `test` task, and
  run it in a separate workflow.
- The pipeline itself is checked by `reproducibility.yml` (`dvc repro`),
  not by pytest.

### Tests that assert on random draws

- **Incidental randomness** (any draw would do): a fixed seed
  (`np.random.default_rng(0)`).
- **Behaviour under test** (a sampler, a stochastic training step): bound
  the statistic by its own sampling distribution (a number of standard
  errors), not a tolerance tuned on one draw, and say in a comment where
  the bound came from.

### Before every commit

All of these must pass, from the repo root:

1. `make test` (or `pixi run test`): zero failures.
2. `uv run --group lint ruff check .`: the **entire** repo, including
   `tests/` and `scripts/` (notebooks are excluded by the ruff config).
3. `uv run --group lint ruff format --check .`
4. `make typecheck` (or `pixi run typecheck`).
5. After changing a layer's table in `scripts/capabilities.py` or moving a
   submodule (`git submodule update --remote references/<layer>/<name>`):
   `pixi lock` and `make capabilities`, then commit the submodule,
   `pixi.lock` and the indexes together. Where conda-forge is unreachable,
   push the branch and let `pixi-lock.yml` commit the lock and the indexes.
6. After changing `dvc.yaml`, a stage's script or its configs:
   `pixi run dvc status` and `pixi run dvc dag`, and `pixi run dvc repro`
   for the stages you touched (commit `dvc.lock`).
7. After changing a dependency: `pixi lock` and commit `pixi.lock`. After
   moving or adding a submodule: `make dependency-graph`, and commit the
   README and `docs/api/dependency_graph.md` with it.
8. After changing `docs/`, `myst.yml` or `references.bib`: `make docs`.

## Coding principles

1. **Think before coding.** State assumptions; if a request has several
   readings, name them instead of picking one silently; if something is
   unclear, stop and ask; push back when a simpler approach exists.
2. **Simplicity first.** The minimum code that solves the problem: no
   speculative features, no single-use abstractions, no configurability
   nobody asked for, no error handling for impossible cases.
3. **Surgical changes.** Touch only what the task needs; match the existing
   style; don't refactor or add docstrings to code you didn't change;
   remove only what your change made unused, and mention (don't delete)
   unrelated dead code.
4. **Goal-driven.** Turn the task into a check (a failing test, a
   reproduced bug, a metric to match) and loop until it passes; for
   multi-step work state the plan with a check per step.

Also: Python 3.12+, `from __future__ import annotations` in every module,
type hints on every public function, `X | None` over `Optional`,
`pathlib.Path` for filesystem work, specific exceptions with
`raise … from …`, ruff with line length 88.

## Git, commits and pull requests

- **Never** push to or merge into `main` / `master` unless explicitly told
  to ("push to main", "merge to main"). Work on a feature branch and commit
  locally; never run `git push` unless asked. "Merge the branch" means push
  the feature branch, not merge into `main`. Confirm before any action that
  affects a shared branch.
- Commit messages and PR titles follow
  [Conventional Commits](https://www.conventionalcommits.org/)
  (`<type>[optional scope]: <description>`) with a lowercase subject;
  `conventional-commits.yml` validates PR titles. Types: `feat`, `fix`,
  `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`,
  `revert`. Breaking changes use `!` and a `BREAKING CHANGE:` footer.
- Releases are cut by release-please (`release-please-config.json`: one
  Python package at `.`, tags `<package-name>-vX.Y.Z`, the version bumped in
  `pyproject.toml`); don't bump versions by hand. A release is a natural
  point to archive results (Zenodo DOI, `CITATION.cff`).
- **Never replace or remove an existing PR title or description.** An
  agent called for a small follow-up tends to write a fresh description
  scoped to its own work and silently discard the rest: read the existing
  description first, treat it as the base, and only append checklist items
  or update their status.
- Code review follows [`CODE_REVIEW.md`](CODE_REVIEW.md); issues follow the
  label taxonomy and epic model in [`CONTRIBUTING.md`](CONTRIBUTING.md)
  (`make gh-labels`, `gh-sub`, `gh-block`, `gh-show`).

### Pull Request Review Comments

After fixing a review comment, resolve its thread. Don't resolve threads you
didn't address.

```bash
# 1. List the review threads and their IDs
gh api graphql -f query='
  query($owner: String!, $repo: String!, $pr: Int!) {
    repository(owner: $owner, name: $repo) {
      pullRequest(number: $pr) {
        reviewThreads(first: 100) {
          nodes { id isResolved comments(first: 1) { nodes { body path line } } }
        }
      }
    }
  }' -f owner=OWNER -f repo=REPO -F pr=PR_NUMBER

# 2. Resolve an addressed thread
gh api graphql -f query='mutation($threadId: ID!) {
  resolveReviewThread(input: {threadId: $threadId}) { thread { isResolved } } }' \
  -f threadId=THREAD_ID
```

When the `gh` CLI is unavailable, use the GitHub MCP tools for the same
operations.

## Documentation

MyST Markdown built by the `mystmd` CLI from `myst.yml` at the repo root
(book theme); `pages.yml` builds it (`pixi run -e docs docs-build`) and
deploys `_build/html` to GitHub Pages on every push to `main`. No workflow
builds the docs on a pull request, so run `make docs` yourself.

- **Pages** live under `docs/` (`notes/` for background and methods,
  `tutorials/`, `api/`), each listed in the `toc` of `myst.yml`; a page
  that is not in the toc is not built into the site.
- **Citations**: add the BibTeX entry to `references.bib` and cite it with
  `[@key]` (or `{cite:t}` / `{cite:p}`).
- **Figures** from notebooks go to `docs/images/<notebook_name>/`, committed
  together with the notebook that makes them.
- **Notebooks** are not rendered into the site; the docs show their saved
  figures.
- **API pages**: the four capability indexes (`docs/api/capabilities*.md`)
  are generated (`make capabilities`).

## Plans

Plans and scratch design notes go in `.plans/` (gitignored, never
committed); track work in GitHub issues (`docs/templates/wave-backlog.md`
drafts a whole wave of them).

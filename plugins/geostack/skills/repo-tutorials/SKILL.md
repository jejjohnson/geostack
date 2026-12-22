---
name: repo-tutorials
description: The GeoStack standard for a library's tutorial series, the executed notebooks in docs/notebooks/<part>/ that teach a curriculum chapter by chapter and check every step against the library. How to plan the curriculum from a master list (parts, lettered sections, one question per notebook, what belongs in which library), the site (mystmd for prose and notebooks, an API reference beside it), the anatomy of a notebook (front matter, Colab cell, setup, numbered sections, recap table), the maths (each display equation written once with an eq-<topic>-<name> label, an equation bank and a notation file), the code cells in the style-code-sketch form with jaxtyping shapes from one dimension vocabulary, reuse of the library's own pieces instead of hand-written copies, compact figures under a size budget, the one-time setup of a repository, the chapter workflow (one PR per chapter, forks per notebook, gates, review, bugs filed upstream with a docs ticket), and the traps met so far. Ships two checkers for the code cells. gauss_flows' Gaussianization tutorials are the example it was taken from. Use when planning, porting, writing, reviewing or re-executing a tutorial notebook or chapter in a stack library, when setting up a repository for a tutorial series, or when moving flat example notebooks into one.
---

# Library tutorials

Draft 1 · 8 Dec 2026 · taken from gauss_flows' Gaussianization tutorials (`docs/notebooks/<part>/`, Parts 0 to 8, written in November and December 2026).

A stack library's tutorials are a curriculum of executed notebooks: each part is a chapter, each notebook answers one question, and every claim on the page is a number the notebook printed. They differ from the mathematical reference (`repo-math-reference`), whose chapters are Markdown pages that derive what the code computes: a tutorial teaches a reader the subject, with the library as the tool, and checks the library against an exact answer as it goes.

This skill builds on others and does not repeat them: `style-math` for the notation, `style-code-sketch` and `style-python` for the code cells, `eman-prose-tech` for the voice, `repo-docs-figures` for any drawn figure, and `report` with `gh-issue` for the bugs a tutorial finds. gauss_flows is the example, not the standard; where the two disagree, follow this skill.

## 1. The curriculum

1. **Start from a master list and the stack's map.** The research notebook holds one master list per subject (`research_notebook/projects/<subject>/TUTORIAL_MASTER_LIST.md`): parts, lettered sections (`0.A`, `0.B`), and the source notebooks for each. geostack's Library tutorials map (`docs/tutorials/library/`) places every section in one library and gives each library's merged series of parts; take the parts from there, and change the map in the same PR when a part moves. A section with no source is written new from the library, its design docs and the papers it cites, and the PR says so.
2. **Each part is one folder and one chapter:** `docs/notebooks/NN_<part>/`, with notebooks `00_<topic>.ipynb`, `01_<topic>.ipynb`, … and a landing page `<part>.md`.
3. **One question per notebook.** A source notebook that answers two questions becomes two notebooks; two sources that answer one become one, and the landing page says which section each covers.
4. **A chapter belongs to the library that owns its subject.** A chapter about another library's code (structured operators in a GP library, say) goes in that library's tutorials, and this library's landing page links to it. This is the floor rule of `repo-math-reference` §2: go one rung down, never two.
5. **Link out instead of repeating.** Each part of `tutorials.md` ends with "Links out": the other libraries' tutorials a reader needs first. In a notebook, cite them with a MyST cross-reference: add the library's docs site under `references:` in `docs/myst.yml` (`gaussx: https://jejjohnson.github.io/gaussx/`), then write `[the Schur complement](xref:gaussx#eq-<topic>-<name>)` or `<xref:gaussx#sec-nb-<part>-NN>`. Every mystmd site publishes `myst.xref.json`, and the strict build fails on a missing target, so a planned tutorial is named in plain text until it is merged.
6. **Existing flat example notebooks** (`docs/notebooks/*.ipynb`) move into the part that covers them when that part is written (`git mv`, then rewritten to this standard). Until then they stay where they are, outside the checks.

The pages around the notebooks:

| Page | Holds |
| --- | --- |
| `docs/notebooks/tutorials.md` | what the series teaches in one paragraph, the axes the curriculum is organised along, and "Curriculum at a glance": a nested list of parts and sections, a link for each written notebook and plain text for a planned one |
| `docs/notebooks/NN_<part>/<part>.md` | front matter `title: "Part N · Name"`; one paragraph on what the part covers and why; a table `# · Notebook · What you take away` whose last column gives the measured numbers and the equation labels; a closing line linking the next or a related part |
| `docs/equations.md` | the equation bank, generated (§4) |
| `docs/notation.yml` | one entry per symbol: `symbol`, `meaning`, `shape`, and `code` (its dimension name) |

## 2. The site

- **Prose and notebooks are built by mystmd**, the API reference by Zensical or MkDocs with mkdocstrings, and one script assembles both into one site. mystmd gives what the series needs: equation labels that resolve across notebooks, `{cite:p}` on `docs/references.bib`, and `xref:api#…` links into the API. A repository whose docs are MkDocs only moves its prose to mystmd in the setup PR (§8).
- **Notebooks are committed executed**, with every output stored. mystmd renders the stored outputs and never runs them, so a notebook with an unexecuted or stale cell is not done, whatever CI says.
- **URLs are flat:** a page's URL is its basename with `_` turned into `-`, and mystmd drops a leading number (`03_rbig_loop.ipynb` → `/rbig-loop/`). A basename must therefore be unique across the docs after its prefix is dropped: `06_coupling_equivalence` collides with an example `04_coupling_equivalence`, and the clash gets an unstable `-1` suffix.
- **Every notebook is listed in the `toc` of `docs/myst.yml`**, under its part's landing page.

## 3. The anatomy of a notebook

The cells, in order:

1. **Front matter and title** (markdown): `title`, `short_title: "NN · Topic"`, a one-sentence `subtitle`, a `description` of what is computed; then a section label `(sec-nb-<part>-NN)=`, the heading `# NN · Topic` and the Open in Colab badge.
2. **Install cell:** detect Colab and `pip install` the library's packages and the docs package's `notebooks` extra from GitHub `main`.
3. **Imports and setup:** `warnings` first, then imports sorted by ruff, then `jax.config.update("jax_enable_x64", True)` **before any library object is built** (§10), `use_compact_figures()`, and `watermark(...)` for the packages used.
4. **Background** (markdown): the problem, the question the notebook answers and what the reader will take away.
5. **Numbered sections** `## 1. …`, `## 2. …`, each a sentence about its content, alternating markdown and code. A section introduces its equation, computes it with the library, checks it against an exact answer or a by-hand version, and reads the printed number back in words.
6. **Recap** (markdown): a table `Piece · Equation · In code`, one row per idea, with the equation labels and the library names.

Content rules:

- **Every number in the prose is one the notebook printed**, rounded the same way. After any re-execution, compare the printed outputs with the last commit, and update the prose, the landing page row and the PR body wherever a number moved.
- **Toy data, seconds of compute.** Data is simulated or subsampled, a training run takes seconds, and the whole notebook executes in a few minutes on a CPU.
- **Seeded:** every draw takes a key from a fixed seed (`jr.key(0)`), so a re-run reproduces the outputs.
- **Checked:** each result the notebook teaches is compared with something exact (a closed form, a dense solve, quadrature, an independent implementation such as `rbig` for gauss_flows) and the difference is printed.

## 4. Maths and prose

- **Notation follows `style-math`**, with the macros in `docs/myst.yml` (`\vect`, `\mat`, `\gvect`, …). Every symbol is defined in words, with its shape, before its first use, and gets an entry in `docs/notation.yml` in the notebook that first uses it.
- **Each display equation is written once**, where it is first derived, with a label on its closing line, `$$ (eq-<topic>-<name>)`. Other cells and notebooks reference it (`[](#eq-survae-tax-identity)`) and never write it again; labels are global, so this works across notebooks. A whole `$…$` or `$$…$$` expression sits on one source line.
- **The equation bank** `docs/equations.md` is generated from the labels (`uv run poe equations`), with the notation table at its top. An agent reads it instead of opening every notebook. A test fails on an unlabelled or repeated display equation and on a stale bank.
- **No spacing or sizing macros** (`\quad`, `\,`, `\!`, `\;`): check each changed Markdown page with `style-math`'s `check_math.py --target myst`.
- **Prose follows `eman-prose-tech`** in the docs register: full sentences, one line per paragraph, no hard wraps.
- **Link library names into the API** with their public path, ``[`SurVAEFlow`](xref:api#gauss_flows_models.flows.SurVAEFlow)``, never a `_src` path; a missing target fails the strict build. Cite papers with `{cite:p}` on `docs/references.bib`.

## 5. Code cells

Code cells read as maths first, in the form of `style-code-sketch`, so a reader can match each line to an equation.

- **Above each operation**, in this order: a marker on a call into the stack (`# today (gauss_flows)`, `# today (pipekit)`) or on a function the notebook defines (`# user`), then the equation in Unicode or a short description, ending with the dimension names of what it makes: `# xₙ ~ 𝒩(0, I), (sample, state)`. A tuple unpack lists each output's dims; a scalar gets none. Equation comments never name a MyST label; labels belong to the markdown.
- **One operation per line**, a blank line between operations, descriptive names (`samples`, `log_density`, never `x` or `z`), no comment beside code, and no chained call that hides an intermediate result.
- **At most 15 lines of code per cell.** Split a longer one with a sentence of markdown between the pieces.
- **Shapes are jaxtyping annotations, never comments:** `samples: Float[ArrayLike, "sample state"] = ...`, with `from jaxtyping import ArrayLike, Float, Int`. A tuple unpack declares each name on its own line just above it. Ruff's F722 is ignored for notebooks so the shape strings lint.
- **A shape used twice gets an alias**, defined just above its first use, never in a block at the top, named from its dims in CapWords: `SampleState`, `Per<Dim>` for one dim (`PerSample`), `<Dim>Matrix` for a square matrix on one dim (`StateMatrix`, never `StateState`), and `Scalar` for `Float[ArrayLike, ""]`.
- **A `# Shapes:` header** opens the cell where a dimension first appears, with its maths size and count: `# Shapes: sample (N) = 6,000; state (D_x) = 2; test = 400 grid points`.

Dimension names come from one vocabulary, the dims of `style-python` §3 (`sample`, `test`, `member`, `batch`, `time`, `cell`, `obs`, `channel`, `var`, `level`, `inducing`, `state`, `latent`, `param`, …) plus these, which tutorials need:

| Dim | Meaning |
| --- | --- |
| `train`, `held_out` | the training rows and the held-out rows |
| `component` | mixture components |
| `bin`, `knot` | histogram or spline bins, and their edges |
| `quantile` | levels at which an inverse or a CDF is evaluated (`level` stays for vertical levels) |
| `step`, `epoch` | iterations of a solver, epochs of training |
| `feature`, `output` | basis functions or random features, and the outputs of a multi-output model |
| `input` | coordinates of an input $\vect{x}$ that is not a state, such as a GP's inputs (size $D_x$, since the inputs are an $\vect{x}$) |

`test` is any grid a function is evaluated on; two grids that meet in one expression get distinct names. A notebook that needs another dimension names it once in a `# Shapes:` header. Record each dimension in the `code` column of `docs/notation.yml`.

Check every cell with the two scripts in `scripts/` (§11). They catch the mechanical faults; whether an equation is right and a name is clear is a reading job.

## 6. Reuse the library

A tutorial is a user of the library: it imports the public API and never re-implements what the library or the stack already provides. Reviewers hold notebook code to the reuse table in the repository's `AGENTS.md` as strictly as package code, and in gauss_flows Codex flagged each of these in turn:

| Written by hand in the notebook | What the library already had |
| --- | --- |
| a linear Gaussian decoder | `ConditionalDiagGaussian(..., nn_depth=0)` with its weight and bias set by `eqx.tree_at` |
| an affine standardisation applied around the flow | a frozen `Affine` (`paramax.non_trainable`) last in the `Chain` |
| a mixture's sampler and log-density | `GaussianMixture.from_fitted(loc, scale, weights)` |
| a stack of spline couplings and flips | `coupling_gaussianization_flow(...).bijection` |
| a training loop | `pipekit-train`'s `TrainingLoop` on the library's own loss |

Before opening a PR, search the notebook for each kind of piece the library ships (distributions, layers, builders, losses, loops) and replace any hand-written copy. A by-hand version is allowed in one place only: as the check of a library call, marked `# user`, with the difference between the two printed. A feature the library lacks is reported to the owner, not filed or written into the notebook.

## 7. Figures

- **matplotlib defaults, with fixed meanings for colours**, set once in the docs package (`DATA_COLOR = "C0"`, `LATENT_COLOR = "C1"`, a black dashed reference). No `plt.style.use`, no `rcParams`.
- **Inline:** `plt.show()`, no `savefig`, no committed PNGs.
- **Compact:** the setup cell calls `use_compact_figures()`, which stores each figure as a 256-colour palette PNG, about a third of the size. A test holds every figure to 150 KB and every notebook to 500 KB.
- **Few, and each says one thing:** the sentence before a figure says what to look for.

## 8. Setting up a repository

One PR before the first chapter. Copy each piece from gauss_flows and rename it; keep the copies close to gauss_flows' so a fix in one can be carried to the other.

| Piece | Copy from gauss_flows |
| --- | --- |
| docs workspace package `<pkg>-docs` (never published) with a `notebooks` extra holding everything the notebooks import | `docs/pyproject.toml` |
| figure helpers and the version readout | `docs/src/gauss_flows_docs/plotting.py`, `environment.py` |
| the mystmd site: `myst.yml` with the math macros and toc, and the script that builds the API, runs `myst build --html --strict` and checks every internal link | `docs/myst.yml`, `scripts/build_docs.py` |
| the equation bank, its notation and its test | `scripts/equations.py`, `docs/notation.yml`, `tests/test_equations.py` |
| the size budget | `tests/test_tutorial_notebook_sizes.py` |
| poe tasks `docs`, `docs-check`, `equations` | `pyproject.toml` |
| ruff per-file ignores for notebooks (`E501`, `B023`, `B905`, `F541`, `RUF003`, `I001`, `F722`) | `pyproject.toml` |
| the notebook standard and its checklist | `.github/instructions/docs-examples.instructions.md` (sections Equations, Figure Size, Code Cells), `.claude/skills/add-notebook/` |
| the AGENTS.md lines on the tutorials | `AGENTS.md`, section Documentation |
| the curriculum landing page | `docs/notebooks/tutorials.md` |

The setup PR builds the site with the landing page and no chapter yet, and the tests pass on an empty tutorial set.

## 9. The chapter workflow

1. **Plan the chapter:** its notebooks from the master list, the sources of each, the library names each will use, and the exact answer each will check against.
2. **Write in a worktree**, one per chapter. With several notebooks, write them in parallel, one forked agent per notebook; each fork touches only its own notebook, and the parent alone edits the shared files (`myst.yml`, `notation.yml`, `equations.md`, `references.bib`, `tutorials.md` and the landing page), so the forks never conflict.
3. **Execute** each notebook in full, in the background: `uv run jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1800 <nb>`. Edit cells through `nbformat` (read, change `cell.source`, write), never by hand in the JSON, and re-execute the whole notebook after any change.
4. **Run the gates**, all green before the PR:
   - `scripts/sketch_lint.py` and `scripts/shape_suffix.py --check` on each notebook;
   - `ruff check .` and `ruff format --check .` on the whole repository;
   - `check_math.py --target myst` on each changed Markdown page;
   - `poe equations`, then `pytest tests/test_equations.py tests/test_tutorial_notebook_sizes.py`;
   - `poe docs` (or `poe docs-check` where a local mystmd is too old), then serve the site in a named tmux session and give the URL.
5. **Open one PR per chapter**, titled `docs(tutorials): add Part N, <name>`. The body says what each notebook shows, with its key numbers, which sections were written new, and which bugs were found.
6. **Answer review in code:** fix, re-execute, update every number that moved (prose, landing page, PR body), push, and resolve the thread. Reuse findings (§6) are the common kind.
7. **Merge on the owner's go**, then remove the worktree.

**Bugs a tutorial finds** are filed so that they are fixed, not worked around in silence:

- an issue in the library that owns the bug, written with `report` (bug type) and filed with `gh-issue`;
- a docs ticket in the tutorial's repository, `docs(tutorials): <what to change> once #N is fixed`, blocked by that issue;
- a link to the issue in the notebook, where the workaround or the odd number appears, and in the landing page row.

## 10. Traps

- **x64 switched on after an import:** a module constant built at import time stays float32, and a check that should agree to 1e−15 agrees to 1e−8 (gauss_flows#272). Turn x64 on before importing the library, and when a check is worse than float64, suspect this first.
- **A fresh layer may be the identity:** gauss_flows' couplings start with a zero readout, so a figure of an untrained coupling shows nothing. Perturb or train it before showing its structure.
- **Splines outside their interval:** a rational-quadratic spline passes values outside its interval through, and its gradient there can be NaN (gauss_flows#276). Keep the data inside the interval.
- **Shell heredocs eat `$`:** an unquoted heredoc expands `$K` and `$1` in a PR body or a Python string. Quote it (`<<'EOF'`).
- **ruff's UP037 unquotes jaxtyping strings** in packages (`"S *shape"` becomes `S * shape`); notebooks are safe because F722 is ignored, but grep after `ruff format`.
- **mystmd lowercases anchors** built by `$`-abbreviation, and `{figure}` rejects raw HTML; the gauss_flows build script repairs the first, and a `{div}` replaces the second.

## 11. Scripts

Both read the executed `.ipynb` and run with `uv run` (their dependencies are inline):

```bash
uv run plugins/geostack/skills/repo-tutorials/scripts/sketch_lint.py docs/notebooks/08_survae/*.ipynb --stack 'gauss_flows\w*|rbig|flowjax|pipekit\w*'
```

```bash
uv run plugins/geostack/skills/repo-tutorials/scripts/shape_suffix.py docs/notebooks/08_survae/00_survae_taxonomy.ipynb --check
```

- `sketch_lint.py` checks each code cell after the first two: markers on stack calls and on the notebook's own functions, a jaxtyping annotation on every array, dims from the vocabulary or a `# Shapes:` header, an equation or description above each operation, at most 15 code lines, no comment beside code, no single-letter names, and no chained call that hides an intermediate. `--stack` is a regex of the top-level modules that count as the stack; `--dims` adds dimension names. It exits 1 on any finding.
- `shape_suffix.py` appends each array's dims to the comment above it, from its annotation or an alias; `--check` reports how many cells it would change, writes nothing, and exits 1 if any would.

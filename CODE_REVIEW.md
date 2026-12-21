# Code Review Agent Instructions

Standing instructions for **all** agents performing code reviews on this
repository. This is a research project: most defects worth finding are about
**reproducibility** (a hard-coded hyperparameter that bypasses the configs, an
unseeded draw, a DVC stage that does not declare what it reads, a metric
written somewhere the pipeline does not look, statistics leaking from the
test split into training) or about **where code lives** (a loader or a
training loop re-implemented in a script or a notebook instead of reused from
the library that owns it), not style. Read "Boundaries", "Reuse before you
write" and "Review guidelines" in [`AGENTS.md`](AGENTS.md) first, and the file
in `.claude/rules/` for each area the diff touches; this file is the checklist
and the report format.

---

## How to Obtain the Diff

Use the following command to get the diff for review:

```bash
BASE_BRANCH="$(git rev-parse --verify main >/dev/null 2>&1 && echo main || echo master)"
git --no-pager diff --no-prefix --minimal $(git merge-base --fork-point "$BASE_BRANCH")...HEAD
```

If that fails (e.g. detached HEAD, shallow clone), fall back to:

```bash
git --no-pager diff --no-prefix --minimal "$BASE_BRANCH"...HEAD
```

Open the changed files where the hunks alone do not show enough context.

---

## Review Checklist

Skip anything ruff, ty or the tests already enforce (formatting, import
order, unused imports); review what they cannot see.

### 1. Reuse and where code lives

- Every function, class or module the diff **adds** has been checked against
  the four capability indexes (`docs/api/capabilities*.md`). A loader, model,
  training loop, seeding helper or metric re-implemented in a script or a
  notebook is a **High** finding, with the existing name to use.
- The diff adds no `src/`: geostack has no package, so reusable logic goes
  into the upstream library that owns it, with its test there. Scripts only
  read the config, call the libraries and write outputs; notebooks import
  from the libraries.
- A moved submodule comes with the regenerated capability indexes
  (`pixi run capabilities`) and dependency graph.

### 2. Configs

- No hyperparameter, seed, split fraction, path or model choice written as
  a literal in a script or notebook: it is a key in `configs/`, read from
  `cfg`, with its default in the YAML.
- A new config group option provides every key the scripts read from that
  group; a renamed key is renamed everywhere it is read (scripts,
  `dvc.yaml` `params`, notebooks, docs).
- The hydra-zen entry point and the YAML configs still configure the same
  objects with the same defaults.
- Sweeps (`-m`) do not write every job's result to the same path.

### 3. The DVC pipeline

- Every stage lists as `deps` its script, the upstream code it imports
  (each library's submodule folder under `references/`, or `pixi.lock`)
  and the data it reads; as `params` the config keys it uses (keys that
  exist in the params file); as `outs` / `metrics` / `plots` exactly what
  the script writes.
- No output path contains a file git tracks; no data or result file is
  committed to git; `.dvc` pointers and `dvc.lock` are committed with the
  change that produced them.
- A new script that produces results is a stage, not a manual step.

### 4. Reproducibility and data hygiene

- One seed per run, from the config, with an explicit
  `np.random.default_rng(seed)` passed down; no unseeded draws and no
  global-state RNG calls.
- Splits are made once, before any fitting, from config fractions and the
  seed; normalisation statistics, vocabularies, imputers and feature
  selection are fitted on the training split only; nothing tuned on the
  test split.
- Order-dependent operations are deterministic (sorted file listings,
  stable sorts, `set` iteration not relied on); non-deterministic GPU
  kernels are called out.
- Metrics are written as JSON to the path `dvc.yaml` declares, with keys
  that `dvc metrics diff` and the results notebook read.
- Paths are `pathlib.Path`, built from the project root (or an argument),
  never from the current working directory Hydra may change.

### 5. Notebooks, docs and citation

- Notebooks are jupytext percent-format `.py` (in `notebooks/`) or marimo
  apps (in `marimo_notebooks/`); no `.ipynb` is added; a figure used by the
  docs is saved under `docs/images/<notebook_name>/` and committed with it.
- A number or figure quoted in the docs comes from a pipeline output or a
  notebook that reads one.
- A new page is in the `myst.yml` toc; references are BibTeX entries in
  `references.bib` cited with `[@key]`; `CITATION.cff` is updated when the
  authors, title or version change.

### 6. Tests

- New code in `scripts/` has tests in `tests/` against a hand computation, a
  closed form or a small fixture (`tmp_path` for files); no network, no
  real data, well under a second each.
- Incidental randomness is seeded; a test on a random quantity bounds it by
  its sampling distribution, with the bound's source in a comment.

### 7. Python, dependencies and security

- Type hints on every public function; `X | None`; specific exceptions
  with `raise … from …`; guard clauses over deep nesting; Google-style
  docstrings with the formula for a scientific computation (Unicode, e.g.
  `σ² = Σ(xᵢ − μ)² / N`).
- A new runtime dependency is in `pixi.toml` with `pixi.lock`
  regenerated; nothing is installed by hand.
- No credentials, tokens or DVC remote secrets in the diff (they belong in
  `.env` or `.dvc/config.local`, both gitignored).

---

## Research-Specific Checks

The snippets show patterns, with `cfg` the config the script composed; the
file names and keys in them are examples.

### Settings come from the config

```python
import kernellib
from hydra.utils import instantiate

# ❌ Literals: a run cannot be reproduced or swept from the command line,
#    and DVC's params tracking never sees them
model = kernellib.KRR(kernel=kernellib.RBF(lengthscale=1.0), regularization=1e-3)

# ✅ Every value from cfg; override with `model=<name>` or
#    `model.regularization=1e-2` (each configs/model/<name>.yaml names its
#    class in `_target_`)
model = instantiate({k: v for k, v in cfg.model.items() if k != "name"})
```

### One seed, from the config

```python
import numpy as np

x = np.arange(10.0)

# ❌ A different split on every run
idx = np.random.permutation(len(x))

# ✅ The same split for the same config
rng = np.random.default_rng(cfg.seed)
idx = rng.permutation(len(x))
```

### No leakage from the test split

```python
n_train = int(cfg.data.train_split * len(x))

# ❌ The mean and standard deviation include the test samples
x_std = (x - x.mean()) / x.std()
train, test = x_std[idx[:n_train]], x_std[idx[n_train:]]

# ✅ Split first; fit the statistics on the training split only
train, test = x[idx[:n_train]], x[idx[n_train:]]
mu, sigma = train.mean(), train.std()
train, test = (train - mu) / sigma, (test - mu) / sigma
```

### A stage declares what it reads and writes

```yaml
# ❌ DVC cannot tell when evaluate is stale, and does not track its output
evaluate:
  cmd: python scripts/evaluate.py

# ✅
evaluate:
  cmd: python scripts/evaluate.py
  deps:
    - scripts/evaluate.py
    - data/processed
    - results/metrics/train_metrics.json
  metrics:
    - results/metrics/eval_metrics.json:
        cache: false
```

---

## Output Format

Format each review using this structure:

````
# Code Review for ${feature_description}

Overview of the changes, including the purpose, context, and files involved.

## Suggestions

### ${emoji} ${Summary of suggestion with necessary context}

* **Priority**: ${priority_emoji} ${priority_label}
* **File**: `${relative/path/to/file.py}`
* **Line(s)**: ${line_numbers}
* **Details**: Explanation of the issue and why it matters
* **Current Code**:
  ```python
  # problematic code
  ```
* **Suggested Change**:
  ```python
  # improved code with explanation
  ```

### (additional suggestions…)

## Summary

Brief summary of overall code quality and key action items.
````

---

## Priority Levels

| Emoji | Level | Use when |
|-------|-------|----------|
| 🔥 | **Critical** | Bugs, security issues, or code that will fail |
| ⚠️ | **High** | Significant issues affecting maintainability or correctness |
| 🟡 | **Medium** | Improvements for code quality or consistency |
| 🟢 | **Low** | Minor polish or optional enhancements |

## Suggestion Type Emojis

Prefix each suggestion title with a type indicator:

| Emoji | Type |
|-------|------|
| 🐛 | Bug or potential bug |
| 🔒 | Security concern |
| 🔧 | Change request (must fix) |
| ♻️ | Refactor suggestion |
| 📝 | Documentation improvement |
| 🎨 | Style / formatting issue |
| ⚡ | Performance consideration |
| 🧪 | Testing suggestion |
| ❓ | Question or clarification needed |
| ⛏️ | Nitpick (very minor) |
| 💭 | Design consideration |
| 👍 | Positive feedback (highlight good patterns) |
| 🌱 | Future consideration (not blocking) |

---

## Review Tone

- Be **constructive** and **specific**
- Name a good pattern (👍) when the author should keep doing it; a small,
  correct change gets a short review, with no suggestion for the sake of one
- Explain the *why* behind every suggestion
- Offer **concrete alternatives**, not just criticism
- Recognize that context matters — ask clarifying questions when needed
- Keep feedback **actionable**: every suggestion should have a clear next step
- Don't nitpick what linters and formatters catch, or code the change did
  not touch

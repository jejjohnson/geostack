---
paths:
  - "notebooks/**"
  - "marimo_notebooks/**"
---

# Notebooks

The `add-notebook` skill is the step-by-step.

- `notebooks/**/*.py` are jupytext percent-format scripts: a YAML header, then `# %%` and `# %% [markdown]` cells. `.ipynb` files are generated locally (`pixi run notebooks-to-ipynb`) and never committed.
- `marimo_notebooks/*.py` are marimo apps with a PEP 723 `# /// script` header that lists their dependencies.
- Notebooks import from the upstream libraries and read pipeline outputs. A function that a second notebook or a script needs goes upstream.
- One that uses a layer above GeoStack runs in that layer's environment: `pixi run -e geomodels python notebooks/geomodels/<notebook>.py`.
- Figures for the docs are saved under `docs/images/<notebook_name>/` and committed with the notebook, because the site shows the saved figures and does not render notebooks.
- ruff skips both directories and CI only checks that `notebooks/*.py` parse, so run a notebook top to bottom after you change it.

---
paths:
  - "configs/**"
  - "dvc.yaml"
  - "dvc.lock"
  - "scripts/**"
  - "data/**"
  - "results/**"
---

# Configs, the DVC pipeline and results

The `add-experiment`, `add-dataset` and `add-model` skills are the step-by-step; `reproduce-results` lists what usually breaks.

## Configs

- A script reads every setting (hyperparameter, seed, split, path, model choice) from `cfg`. A new one is a new key with its default in the YAML, because DVC's `params` and the command line never see a literal in Python.
- Each entry point has one entry config in `configs/`; alternatives are config groups (`configs/model/`, `configs/data/`) composed through its `defaults` list.
- A config group option provides every key the script reads from that group. When a script builds `cfg.model` with `hydra.utils.instantiate`, each option names its class in `_target_` and lists that class's constructor arguments; add a test that builds every option.
- hydra-zen configs are built from the class they configure, so the two cannot drift apart. Two entry points for the same objects keep the same defaults.
- `python` stays below 3.14 in `pixi.toml` until Hydra supports it: Hydra 1.3 fails there with `ValueError: badly formed help string`.

## Stages

- A stage lists as `deps` its script, the data it reads and the upstream code it imports (the submodule folder `references/<layer>/<library>`, or `pixi.lock`), so a moved pin reruns it; as `params` the config keys it uses; as `outs`, `metrics` and `plots` exactly what it writes.
- `params` names keys that exist in the file. A Hydra defaults group such as `model` is not a key of the entry config; depend on the group's file instead.
- An output path contains no file that git tracks (no `.gitkeep`), or DVC refuses the stage. The script creates the directory.
- Outputs go to fixed paths under the project root (`get_original_cwd()`), not into Hydra's run directory.
- A Hydra multirun whose jobs write the same path overwrites itself; use one `dvc exp run` per point for anything you compare.
- A stage that needs a layer above GeoStack runs in that environment (`cmd: pixi run -e numerics python …`).
- `experiment-report.yml` filters on the paths of the stages: a new stage's command, dependencies and configs join its list.

## Results

- Metrics are flat JSON dicts of scalars under `results/metrics/`, declared with `cache: false` and committed, or `dvc metrics diff` has no `HEAD` to compare with. Per-epoch or per-step values are plots (CSV or JSON) under `results/figures/`.
- Raw data enters with `dvc add`, or with a stage that fetches it. Commit `.dvc` pointers and `dvc.lock`, never the data. `git check-ignore -v <path>` shows a rule that hides one of them.
- Seed once per run, from the config, with an explicit `np.random.default_rng(seed)` passed down.
- Splits are made once, before any fitting, from config fractions and the seed. Statistics that transform the data are fitted on the training split only.

After a change: `pixi run dvc status`, `pixi run dvc dag`, and `pixi run dvc repro <stage>` for the stages you touched.

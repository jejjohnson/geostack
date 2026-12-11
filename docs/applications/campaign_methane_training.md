---
title: "The methane campaign: training and release"
subtitle: "GeoStack · application · the reference and learning phases, end to end · 11 December 2026"
short_title: "Training and release"
description: "Training a methane plume detector on GeoStack so that every model and every published dataset can be rebuilt: a hashed configuration, a real training set cut from labelled swaths with geopatcher, simulated plumes injected through radtrax, training on a mixture with the simulator in the loop and a curriculum over emission rates, evaluation and promotion, predictions over the archive, and a release to STAC. Eight code sketches, an ownership table, a rerun table and the gaps still to build."
label: "campaign-methane-training"
date: "2026-12-11"
keywords: ["methane", "training", "simulation", "provenance", "release", "pipekit", "geotoolz", "radtrax", "plumax"]
numbering:
  figure: true
  table: true
  equation: true
---
+++ {"part": "abstract"}

This page is a worked answer to [phases 1 and 2 of the methane campaign](#campaign-methane-ph1), building reference labels and learning a better detector, carried through to predictions over the archive and a public release. It shows how one detector is trained on real and simulated plumes together, with pipekit's training loop, geopatcher's patch datasets, plumax's plume model and radtrax's transmittance, so that a model, its training set and its predictions can each be rebuilt from their IDs. The daily flow that uses the detector is the [monitoring flow](#campaign-methane-monitoring); the concepts behind both are taught in the orchestration course.

+++

(campaign-methane-training-the-problem-a-detector)=
## The problem: a detector questioned months later

Every detector a monitoring service runs must lead back to the exact examples, simulations, preprocessing and code it was trained on, and every dataset or model it publishes must be reproducible by someone outside the team. The daily monitoring flow (the companion [monitoring flow](#campaign-methane-monitoring)) only *uses* a detector; this page covers how one is made: simulating plumes, assembling training data, training on real and simulated plumes together, evaluating, promoting, predicting at scale and publishing.

The question that sets the design comes after a release. In May 2027, three months after detector `plumenet` v8 was promoted, its recall over small plumes (Q < 500 kg/h) in Turkmenistan has dropped, and a partner who downloaded the published training set asks why their retrained model differs. They ask five things:

1. Which real examples went into θ: which labels, made under which guideline, on which scenes?
2. Which simulated plumes went in: which simulator and settings, which winds, which emission range, and were they stored or drawn during training?
3. Was the preprocessing at training time the same as in the daily flow, or did the two drift apart?
4. How was v8 evaluated, against which held-out set, and who promoted it over v7?
5. What exactly was published (training set, model, predictions), and can the partner rebuild it bit for bit?

The first three and the fifth are provenance; the fourth is observability of the training system. The rest of this page answers all five by construction.

(campaign-methane-training-running-example)=
### Running example

Detector v8 is trained on EMIT patches of P × P = 128 × 128 pixels (60 m, so 7.7 km on a side). Its symbols are used in every sketch below and match the monitoring flow.

- C = 285 bands; a patch's radiance is L ∈ ℝ^{C×P×P}, its matched-filter enhancement ΔX ∈ ℝ^{P×P} (ppm·m), and the detector's input is x = (ΔX, L\_sel), with L\_sel the bands the network sees.
- The pre chain p\_pre turns radiance into ΔX; it is the same graph, with the same hash h\_pre, in training and in the daily flow.
- Real examples: N\_real = 41,000 patches cut from labelled EMIT scenes, each with a mask y ∈ {0, 1}^{P×P} drawn or confirmed by a reviewer under a guideline version.
- Simulated examples: a plume model g\_ω (plumax) maps an emission rate Q (kg/h), a wind u (m/s) and a stability class to a column mass enhancement ΔΩ ∈ ℝ^{P×P} (kg/m²); ω are the simulator's settings.
- Injection: the plume is put into a clear background radiance L\_bg through the radtrax transmittance of each band c, with σ\_c its effective absorption per unit column mass (m²/kg) and A the air-mass factor of the scene's geometry:

```{math}
L_{\mathrm{sim}, c} = L_{\mathrm{bg}, c} \, \exp\left(-A \, \sigma_c \, \Delta\Omega\right)
```

- The simulated example is then (p\_pre(L\_sim), 𝟙\[ΔΩ > ε\]), with ε the smallest enhancement counted as plume, so a synthetic plume passes through exactly the preprocessing a real one does.
- Training minimises the expected loss over a mixture of the two sources, with λ the share of simulated examples in a batch and ℓ the per-pixel binary cross-entropy:

```{math}
\mathcal{L}(\theta) = (1 - \lambda)\, \mathbb{E}_{(x, y) \sim \mathcal{D}_{\mathrm{real}}} \left[ \ell(f_\theta(x), y) \right] + \lambda \, \mathbb{E}_{(x, y) \sim \mathcal{S}_{\omega}} \left[ \ell(f_\theta(x), y) \right]
```

v8 uses λ = 0.5 and draws its simulated half during training (sim in the loop) rather than from a stored set; that choice, and what it costs provenance, is Sketch 5.

(campaign-methane-training-versioning-provenance-and-observability)=
## Versioning, provenance and observability here

A training run has six ingredients, and each must have an ID before the run starts; the general ideas are in the orchestration course, in its built chapters 13, 15 and 16 (from [](#course-orchestration-ch16-built-ingredients)), its plume-watch dropdowns and its chapter [](#course-orchestration-ch21). Training adds two things the daily flow does not have: a simulator, which is code that makes data, and randomness that decides which examples the model sees.

| Ingredient | Changes when | Versioned by | Its ID |
| --- | --- | --- | --- |
| Real examples 𝒟\_real | a reviewer labels more scenes, or the guideline changes | a frozen label snapshot, and the patch store committed in Icechunk | `label_snapshot.id` and the store's snapshot ID, folded into h\_real |
| Clear backgrounds 𝒟\_bg | new clear scenes are added | the same Icechunk patch store, a separate group | its snapshot ID, folded into h\_sim |
| Simulator 𝒮\_ω | plume model, settings ω, emission prior, wind dataset or the radtrax optics change | pipekit-train's dataset content hash, plus a `simulator_version` label | h\_sim |
| Pre chain p\_pre | an operator or parameter changes | pipekit-ops content hash, shared with the daily flow | h\_pre |
| Training recipe κ\_train | architecture, optimiser, schedule, λ, batch size or seed k₀ change | hydra-zen config, hashed | h(κ\_train) |
| Code and environment | a library or the lockfile changes | git, `provenance()`, the uv lockfile | `TrainingArtifact.deps_lock`, `lineage.run.host` |

The run's recipe hash chains them, in the same framing as the daily flow's h\_chain:

```{math}
h_\mathrm{train} = \mathrm{SHA256}\left(h_\mathrm{real} \,\|\, h_\mathrm{sim} \,\|\, h_\mathrm{pre} \,\|\, h(\kappa_\mathrm{train})\right)
```

Its output is the weights θ, identified as in the registry by h\_model = SHA256(state ‖ 0x00 ‖ weights). The model's provenance is the edge from h\_model back to h\_train, stored twice by design: in pipekit's `TrainingArtifact` beside the weights, and in Postgres as the training run that produced the model version.

Two properties are weaker than in the daily flow, and the page says so where they bite:

- **Training is reproducible to a tolerance, not bitwise.** GPU reductions are not ordered, so the same h\_train gives a different h\_model on a rerun. Equal h\_train means "trained from the same things"; whether the result is the same model is a measurement (Sketch 6), not a hash.
- **A simulated example has no stored bytes when it is drawn in the loop.** Its identity is (h\_sim, k₀, step, index), and it is reproduced by drawing it again. That is sound only while h\_sim pins everything the draw depends on, which is why the hash bugs in pipekit#432, radtrax#350 and plumax#487 matter more here than for detection.

(campaign-methane-training-the-tech-stack)=
## The tech stack

Training uses the same tools as the daily flow plus four from the stack that only training needs: plumax and radtrax to simulate, geopatcher to cut patches, and pipekit-train and pipekit-evaluate to fit and score. Each row says what the tool does here and what it deliberately does not.

| Layer | Tool | Job in training | Not its job |
| --- | --- | --- | --- |
| Configuration | hydra-zen + Hydra | compose the simulation, training and hybrid configs; sweeps by Hydra multirun; h(κ) | storing results |
| Plume simulation | plumax (`ColumnPlume`, the Gaussian puff, the LES solver) | column enhancement ΔΩ from Q, wind and stability | radiance |
| Radiance | radtrax, through `plumax.coupled.RadianceObservationOperator` | band transmittance of a column, for injection into a clear background | the plume |
| Preprocessing | geotoolz (geoops) and radtrax.geo, as a pipekit `Graph` | p\_pre, the same graph and hash as the daily flow | anything training-specific |
| Patching | geotoolz-patcher (`SpatialPatcher`, `XarrayWindowDataset`) | cut training patches; read them lazily; sliding-window inference with overlap-add | deciding which patches are positives |
| Arrays | Icechunk | patch stores, stored simulation sets, predictions; each version a snapshot | metadata queries |
| Training | pipekit-train (`TrainingLoop`, `SimulationDataset`, `CachedDataset`, `Checkpoint`, `LogToExperiment`), Grain, pipekit-jax | the fit, its data pipeline, checkpoints, the `TrainingArtifact` | scheduling and retries |
| Evaluation | pipekit-evaluate (`evaluate`, `MetricScorer`, `Benchmark`) | scored, hashed reports against held-out sets | promotion |
| Weights | pipekit-experiment registry on blob storage | weights by h\_model, verified on load | which model is in production |
| Curves and sweeps | MLflow, through `MLflowTracker` (pipekit#430) | loss curves, sweep comparisons, the run's tags | lineage, promotion |
| Orchestration | Prefect | simulation jobs, the GPU training job, evaluation, publication; retries | identity of results |
| Records | PostgreSQL | label snapshots, recipes, runs, model versions and their promotion, evaluation summaries, releases | arrays |
| Publication | Icechunk tags, a STAC collection, Zenodo DOIs | frozen, citable releases of the training set, the model and the predictions | anything mutable |

Postgres table names follow the methane campaign schema (`lineage.*`, `obs.*`). [geoapps#1](https://github.com/jejjohnson/geoapps/issues/1) has since settled the base: geoapps-db with a `lineage` module (geoapps#2–#8), so the `obs.*` names here map to geoapps-db's `review.*` and `monitor.*` tables; the sketches only need the tables to exist under some name.

(campaign-methane-training-who-owns-what)=
## Who owns what

The rules are the daily flow's: every value has one owner that writes it; everyone else keeps its ID, never a copy; and what can be derived is queried, not stored. Training adds four values (simulated sets, training runs, evaluations, releases), each with one owner.

| Value | Owner | Written by | Others keep |
| --- | --- | --- | --- |
| Labels and the guideline they were made under | `obs.label`, `obs.guideline` | reviewers | nothing |
| The frozen set of labels a model trains on | `obs.label_snapshot` + members (copies, by design) | Sketch 2 | `label_snapshot.id` in the dataset hash |
| Training patches (radiance, ΔX, masks) and clear backgrounds | Icechunk `ch4-training` | Sketch 2 | the snapshot ID, as `store_version` of the dataset |
| A stored simulated set | Icechunk `ch4-sims` | Sketch 3 | the snapshot ID; h\_sim on the recipe |
| Simulator, pre chain and training settings | hydra-zen store in git; pipekit hashes | a person, by commit | `lineage.recipe.definition`, `content_hash` = h\_train |
| That a training run happened, and how it ended | `lineage.run` (kind training) | `LineageTracker`, Sketch 4 | MLflow (`lineage.run.mlflow_run_id`), Prefect (`external_id`) |
| What a run read and wrote | `lineage.run_io` | Sketch 4 | nothing |
| Loss curves, sweeps | MLflow | `MLflowTracker` | the run ID |
| Weights and h\_model | pipekit registry in blob | `Checkpoint(registry=…)`, Sketch 4 | `lineage.model_version.registry_hash` |
| The run's reproducibility record | `TrainingArtifact` JSON beside the weights | `TrainingLoop` | nothing (it is the deliberate copy that travels with a published model) |
| Evaluation reports | Icechunk `ch4-evals` (per-patch scores) + `lineage.evaluation` (summary, report hash) | Sketch 6 | `model_version_id` on the summary |
| Which detector is in production | `lineage.model_version.status` | a person, through `PostgresModelRegistry.tag` | history in `audit.row_change` |
| Archive predictions | Icechunk `ch4-predictions`; `obs.retrieval` / `obs.candidate` rows | Sketch 7 | `model_version_id` on every row |
| Releases (training set, model, predictions) | `lineage.release`; the Icechunk tag; the STAC collection; the DOI | Sketch 8 | the release ID and DOI, everywhere it is cited |

Two tables are new: `lineage.evaluation` and `lineage.release`. They are listed with the other gaps at the end.

(campaign-methane-training-where-each-product-lives)=
## Where each product lives

Each step on the left writes to the store on its right and reads only the IDs of what came before it; training (highlighted) is the one step whose result is reproducible to a tolerance rather than bit for bit.

(campaign-methane-training-sketch-1-configuration)=
## Sketch 1: configuration

One hydra-zen store holds three configs — the simulator, the data and the training run — and a training run composes them. Each config is a frozen dataclass, so it hashes the same way everywhere, and the training run's h(κ\_train) is pipekit-train's `hash_config` over the composed value. The pre chain is not configured here: training imports the daily flow's `chains.emit_pre`, so the two cannot drift.

In the block, Q is the emission rate (kg/h) with log-normal prior parameters (m\_Q, s\_Q), ε the smallest column enhancement counted as plume (kg/m²), λ the simulated share of a batch, k₀ the master seed, and `sim_mode` chooses a stored simulated set (Sketch 3) or draws in the loop (Sketch 5).

```python
# conf.py
from dataclasses import asdict, dataclass

from hydra_zen import store
from pipekit_train import hash_config

# Shapes: P = 128 patch side (pixels); C = 285 bands


@dataclass(frozen=True)
class SimCfg:
    """Settings ω of the plume simulator and the injection."""

    plume_model: str = "column_plume"
    # ln Q ~ 𝒩(m_Q, s_Q²), Q in kg/h
    q_log_mean: float = 6.2
    q_log_sd: float = 1.1
    stability_classes: tuple[str, ...] = ("A", "B", "C", "D", "E", "F")
    # ε in kg/m²: the label is 𝟙[ΔΩ > ε]
    min_enhancement_kg_m2: float = 1.6e-4
    wind_dataset: str = "ERA5-SL"
    # changes whenever plumax or radtrax change behaviour that config cannot show
    simulator_version: str = "column-plume-v1"


@dataclass(frozen=True)
class DataCfg:
    """Which frozen labels and which patch store the run reads."""

    label_snapshot: str = "labels-2027-01"
    patch_repo: str = "icechunk://ch4/training"
    patch_size: int = 128
    # split by source region, never by patch (Sketch 2)
    split_by: str = "region"


@dataclass(frozen=True)
class TrainCfg:
    """The fit: architecture, optimiser, mixture and seed."""

    architecture: str = "plumenet-unet-s"
    optimizer: tuple[tuple[str, float | str], ...] = (
        ("name", "adamw"),
        ("lr", 3e-4),
        ("weight_decay", 0.01),
    )
    max_steps: int = 120_000
    batch_size: int = 64
    # λ: share of simulated examples per batch
    sim_fraction: float = 0.5
    sim_mode: str = "loop"
    # k₀
    seed: int = 20270114


@dataclass(frozen=True)
class DetectorTrainCfg:
    sim: SimCfg = SimCfg()
    data: DataCfg = DataCfg()
    train: TrainCfg = TrainCfg()


store(DetectorTrainCfg, name="detector_train_v8")


# today (pipekit-train)
# h(κ) = SHA256(json(κ) ‖ 0x00)
# → ()
def config_hash(cfg: DetectorTrainCfg) -> str:
    return hash_config(asdict(cfg))
```

A Hydra multirun over `train.sim_fraction=0,0.25,0.5,0.75` is four configs, four values of h(κ\_train) and four recipes; the sweep's comparison lives in MLflow, its lineage in Postgres.

(campaign-methane-training-sketch-2-the-real)=
## Sketch 2: the real training set

The real set is built once per label snapshot, not per training run. A flow freezes the labels, reopens each labelled scene at the snapshot the daily flow recorded, runs the shared pre chain on the whole scene, cuts P × P patches around every labelled plume and at random clear places, and commits them to the `ch4-training` Icechunk repo in one snapshot. A training run then reads that snapshot through geopatcher's `XarrayWindowDataset`, whose `store_version` is the snapshot ID, so its content hash names the exact bytes.

Two choices here decide whether the evaluation in Sketch 6 means anything:

- **The pre chain runs on the full scene, then patches are cut.** radtrax's ColumnEnhancement estimates its background mean μ and covariance Σ from every valid pixel of the cube it is given; run on a 128-pixel patch, it would see a different background and ΔX would differ from what the daily flow computes.
- **The split is by region, not by patch.** Patches of one scene, or of one source on different days, are near-duplicates. They all go to one split, chosen by the region of the source, so the test set holds places the model never saw.

In the block, N\_s is the number of labelled scenes, K\_s the labelled plumes in scene s, N\_neg the clear patches drawn per scene, and r the region a scene is assigned to.

```python
# build_real.py
from geopatcher import SpatialPatcher, spatial
from geopatcher.fields import XarrayField
from geopatcher.integrations.train import XarrayWindowDataset
from geoops import io
from prefect import flow, task

from geoapps.db import queries as db
from geoapps.db.engine import transaction

import chains
from conf import DataCfg

# Shapes: C = 285 bands; H × W swath; P = 128 patch side; K_s plumes in scene s


@task(retries=2)
def patches_for_scene(scene, labels, cfg: DataCfg, seed: int) -> dict:
    """Cut the labelled and clear patches of one scene, after the shared pre chain.

    Algorithm:
        1. Open L1B radiance at the scene's recorded snapshot.
        2. Run p_pre on the whole swath: ΔX = p_pre(L).
        3. Anchor one patch on each labelled plume's origin, and N_neg at random.
        4. Cut radiance, ΔX and the rasterised label mask for every anchor.

    Args:
        scene: The `obs.scene` row, with its L1B snapshot ID.
        labels: The snapshot's labels on this scene.
        cfg: The data configuration.
        seed: Seed for the clear anchors: the first 8 bytes of SHA256(k₀ ‖ scene ID),
            never Python's hash(), which is salted per process.

    Returns:
        Arrays keyed by name, each with a leading patch dimension.
    """
    # proposed (geoops.io, geotoolz#873's source half)
    # L at the snapshot the daily flow recorded
    # → GeoSwath["band row col"], (C, H, W)
    radiance = io.ReadIcechunk(
        repo="icechunk://ch4/emit-l1b",
        group=scene.granule_id,
        snapshot=scene.l1b_snapshot_id,
    )()
    # today (pipekit-ops), the daily flow's graph
    # ΔX = p_pre(L), μ and Σ estimated over the swath's valid pixels
    # (C, H, W) → (H, W) ppm·m
    delta_x = chains.emit_pre()(radiance)
    # user
    # y(i, j) = 𝟙[pixel (i, j) inside a labelled plume mask]
    # → (H, W) bool
    mask = rasterise_labels(labels, delta_x)
    # today (geoarray, geopatcher): a GeoSwath is patched as an xarray grid
    # (C + 2, H, W) → a GridDomain over (band, row, col)
    stack = XarrayField(stack_layers(radiance, delta_x, mask).to_xarray())
    n_layers = radiance.shape[0] + 2
    # today* (geopatcher): explicit index anchors on a GridDomain are unverified
    # one anchor per plume origin, centred; N_neg uniform over the swath
    positives = SpatialPatcher(
        geometry=spatial.geometry.Rectangular(
            size=(n_layers, cfg.patch_size, cfg.patch_size), boundary="pad"
        ),
        sampler=spatial.sampler.Explicit(centred_corners(labels, cfg.patch_size)),
    )
    negatives = SpatialPatcher(
        geometry=spatial.geometry.Rectangular(
            size=(n_layers, cfg.patch_size, cfg.patch_size), boundary="pad"
        ),
        sampler=spatial.sampler.Random(n_samples=8, seed=seed),
    )
    # today* (geopatcher)
    # → (K_s + N_neg) patches of (C + 2, P, P)
    cut = list(positives.split(stack)) + list(negatives.split(stack))
    return as_patch_arrays(cut, scene_id=scene.id, region=region_of(scene))


# not pinned (prefect)
@flow(name="ch4-build-real-set")
def build_real(engine, cfg: DataCfg, seed: int) -> str:
    with transaction(engine, actor="ch4-build-real-set") as tx:
        # proposed (geoapps.db): copies the live labels, so later edits never change it
        snapshot = db.review.freeze_label_snapshot(tx, name=cfg.label_snapshot)
        scenes = db.review.scenes_in_snapshot(tx, snapshot.id)
    arrays = patches_for_scene.map(
        scenes,
        [snapshot.labels_for(s) for s in scenes],
        cfg,
        [scene_seed(seed, s.id) for s in scenes],
    )
    # proposed (geoops.io WriteIcechunk, geotoolz#873)
    # one group per split, one commit for the whole set
    written = io.WriteIcechunk(
        repo=cfg.patch_repo,
        group=f"real/{cfg.label_snapshot}",
        message=f"real patches from {cfg.label_snapshot}",
    )(split_by_region(concat(arrays)))
    with transaction(engine, actor="ch4-build-real-set") as tx:
        db.lineage.upsert_snapshot(tx, cfg.patch_repo, written.snapshot_id, run_id=None)
    return written.snapshot_id


# today (geopatcher.integrations.train): sample_dim over patches, a point stencil;
# radiance and ΔX as separate variables needs collate="dict" (geotoolz#885)
# h_real = SHA256(class ‖ config ‖ store_version ‖ seed ‖ split)
def real_dataset(store, snapshot_id: str, split: str, seed: int) -> XarrayWindowDataset:
    return XarrayWindowDataset(
        {"input": store[["radiance", "delta_x"]], "target": store[["mask"]]},
        {"input": PATCH_STENCIL, "target": PATCH_STENCIL},
        sample_dim="patch",
        collate="dict",
        squeeze_point=True,
        store_version=snapshot_id,
        seed=seed,
        split=split,
    )
```

Two things in the block were checked by running them on geotoolz @ `49f3327`. A `GeoSwath` patches and merges through `XarrayField(swath.to_xarray())`: the patch size names every dimension, band included, and `boundary="pad"` covers the trailing rows and columns (with the default `"drop"`, a 300 × 260 swath lost 36 % of its pixels). And `XarrayWindowDataset` reads one example per index along a `patch` dimension with a point stencil, splitting 80/10/10 by contiguous index, so a store sorted by region splits by region. It cannot yet read radiance and ΔX as separate variables of different shapes, and it returns two length-one axes; `collate` and `squeeze_point` are proposed in [geotoolz#885](https://github.com/jejjohnson/geotoolz/issues/885).

(campaign-methane-training-sketch-3-simulated-plumes)=
## Sketch 3: simulated plumes, stored

A simulated example is a real clear background with a plume put into its radiance, then run through the same pre chain. Simulating in radiance space, not by adding ΔX, is what keeps training and the daily flow on one preprocessing: the matched filter sees a synthetic plume exactly as it would see a real one, noise, background and all.

One dataset class makes the examples for both modes. Item i is a pure function of (h\_sim, k₀, split, i): its key is k₀ folded with i, and everything random is drawn from that key, so a stored set (this sketch) and an in-loop draw (Sketch 5) of the same index are the same example. Its content hash is h\_sim, built with pipekit-train's `hash_config` from the simulator settings ω, the background store's snapshot, the plumax and radtrax versions and the `simulator_version` label.

The example's maths, for a background b with wind (u, v) at its centre, source position s₀ and stability class k:

```{math}
\ln Q \sim \mathcal{N}(m_Q, s_Q^2), \qquad U_{10} = \sqrt{u^2 + v^2}
```

```{math}
\Delta\Omega(s) = \frac{Q}{U_{10}} \, r(s; s_0, \phi, k)
```

```{math}
L_{\mathrm{sim}} = L_{b} \odot T(\Delta\Omega)
```

```{math}
x = p_\mathrm{pre}(L_\mathrm{sim})
```

```{math}
y = \mathbb{1}[\Delta\Omega > \varepsilon]
```

Here r is plumax's `ColumnPlume` ridge per unit line density (1/m), φ the downwind direction from (u, v), ΔΩ the column mass (kg/m², with Q converted to kg/s), and T(ΔΩ) ∈ ℝ^{C×P×P} the band transmittance from `plumax.coupled.RadianceObservationOperator`, which wraps radtrax's slab model and the EMIT band responses.

In the block, N\_bg is the number of clear background patches and N\_sim the size of the stored set.

```python
# simulate.py
import jax
import jax.numpy as jnp
from geoops import io
from plumax.coupled import RadianceObservationOperator
from plumax.gauss_plume import ColumnPlume
from pipekit_train import TrainingDataset, hash_config
from prefect import flow

import chains
from conf import SimCfg

# Shapes: C = 285 bands; P = 128; N_bg backgrounds; N_sim stored examples


class InjectedPlumes(TrainingDataset):
    """Real clear backgrounds with simulated plumes put into their radiance.

    Objective: item i = (p_pre(L_b ⊙ T(ΔΩ_i)), 𝟙[ΔΩ_i > ε]), a pure function of
    (h_sim, k₀, split, i).

    Algorithm:
        1. key_i = fold_in(k₀, offset(split) + i).
        2. Draw a background b, ln Q, a stability class and a source position.
        3. ΔΩ = Q / U₁₀ · r(s; s₀, φ, k) on the patch's pixel centres.
        4. L_sim = L_b ⊙ T(ΔΩ); x = p_pre(L_sim); y = 𝟙[ΔΩ > ε].

    Args:
        backgrounds: Clear patches with radiance, wind and their scene's
            column statistics; opened at `background_snapshot`.
        background_snapshot: Icechunk snapshot ID of the backgrounds.
        cfg: Simulator settings ω.
        n_samples: Examples per split.
        seed: k₀.
        split: "train", "val" or "test".
    """

    def __init__(
        self,
        backgrounds,
        background_snapshot: str,
        cfg: SimCfg,
        n_samples: int,
        seed: int = 0,
        split: str = "train",
    ) -> None:
        super().__init__(seed=seed, split=split)
        self.backgrounds = backgrounds
        self.background_snapshot = background_snapshot
        self.cfg = cfg
        self.n_samples = n_samples
        # today* (plumax): pixel-averaged ridge on the 60 m grid
        self.plume = ColumnPlume(pixel_size=60.0)
        # today* (plumax): radtrax slab model with the EMIT band responses
        self.optics = RadianceObservationOperator(**emit_optics())
        # proposed (radtrax#358): ΔX with the scene's stored μ and Σ, not re-estimated
        self.pre = chains.emit_pre(background="given")

    def __len__(self) -> int:
        return self.n_samples

    def __getitem__(self, i: int):
        # key_i = fold_in(k₀, offset + i)
        key = jax.random.fold_in(jax.random.key(self.seed), self._offset() + i)
        k_bg, k_q, k_k, k_s0 = jax.random.split(key, 4)
        b = self.backgrounds[
            int(jax.random.randint(k_bg, (), 0, len(self.backgrounds)))
        ]
        # ln Q ~ 𝒩(m_Q, s_Q²); kg/h → kg/s
        # → ()
        q_kg_s = (
            jnp.exp(self.cfg.q_log_mean + self.cfg.q_log_sd * jax.random.normal(k_q))
            / 3600.0
        )
        # U₁₀ = √(u² + v²)
        # → () m/s
        u10 = jnp.hypot(b.u_m_s, b.v_m_s)
        # today* (plumax)
        # ΔΩ(s) = Q / U₁₀ · r(s; s₀, φ, k)
        # (P, P, 2) → (P, P) kg/m²
        column = (
            q_kg_s
            / u10
            * self.plume(
                b.pixel_xy_m,
                source=random_source(k_s0, b),
                direction=(b.u_m_s, b.v_m_s),
                stability=random_class(k_k, self.cfg),
            )
        )
        # today* (plumax → radtrax)
        # T_c(s) = exp(−a_c ΔVMR(ΔΩ(s))), band-integrated
        # (P, P) → (C, P, P)
        transmittance = jax.vmap(jax.vmap(self.optics, 1, 1), 1, 2)(column)
        # L_sim = L_b ⊙ T
        # → (C, P, P)
        radiance = b.radiance * transmittance
        # proposed (radtrax#358), the daily flow's graph with μ and Σ from b's scene
        # (C, P, P) → (P, P) ppm·m
        delta_x = self.pre(radiance, background=b.column_stats)
        # y = 𝟙[ΔΩ > ε]
        # → (P, P) bool
        mask = column > self.cfg.min_enhancement_kg_m2
        return (delta_x, radiance), mask

    def content_hash(self) -> str:
        # today (pipekit-train)
        # h_sim = SHA256(ω ‖ snapshot ‖ versions ‖ n ‖ k₀ ‖ split)
        return hash_config(
            "InjectedPlumes",
            self.cfg,
            self.background_snapshot,
            package_versions("plumax", "radtrax", "geotoolz-ops"),
            chains.H_PRE,
            self.n_samples,
            self.seed,
            self.split,
        )


# not pinned (prefect)
@flow(name="ch4-build-sim-set")
def build_sim_set(dataset: InjectedPlumes, chunk: int = 4096) -> str:
    """Materialise a simulated set to Icechunk, under its own content hash."""
    h_sim = dataset.content_hash()
    # proposed (geoops.io WriteIcechunk, geotoolz#873), one commit for the set
    writer = io.WriteIcechunk(repo="icechunk://ch4/sims", group=h_sim, commit="none")
    for start in range(0, len(dataset), chunk):
        writer(materialise(dataset, start, chunk))
    return writer.commit(message=f"simulated set {h_sim[:12]}")
```

A stored set costs storage (about 19 MB per example: 285 × 128 × 128 float32 values, so 200,000 examples is 3.7 TB) and buys three things: the examples can be inspected, the slow full-scene path can be used instead of given background statistics, and the set can be published as data. Sketch 5 is the other side of that trade.

(campaign-methane-training-sketch-4-training)=
## Sketch 4: training

A training run is a Prefect flow on a GPU work pool around one pipekit-train `TrainingLoop`. The loop owns the fit, the checkpoints and the `TrainingArtifact`; the flow owns the records around it: it opens a `lineage.run` with the recipe h\_train before the first step, and after the last it registers the weights as a new `lineage.model_version` with status `candidate`, linked to the run and, through `run_io`, to every input.

The two sources are mixed by a dataset that draws item i from the simulated source with probability λ, seeded by (k₀, i). Mixing with a Grain pipeline instead would train, but a pipeline has no content hash, so `TrainingLoop` would record `dataset_hash=None`; the mixture's hash is the two sources' hashes with λ, the length and k₀, and that is the h\_data the artifact and the recipe carry. `MixtureDataset` is proposed for pipekit-train in [pipekit#436](https://github.com/jejjohnson/pipekit/issues/436).

In the block, B is the batch size, f\_θ the detector network as an Equinox module, and ℓ the per-pixel binary cross-entropy averaged over the P × P pixels of a batch.

```python
# train.py
from dataclasses import asdict

from pipekit_experiment import S3ModelRegistry
from pipekit_experiment.bridges.mlflow import MLflowTracker
from pipekit_jax import JaxModelOp
from pipekit_train import (
    Checkpoint,
    EarlyStopping,
    LogToExperiment,
    TrainingLoop,
    hash_config,
)
from prefect import flow

from geoapps.db import queries as db
from geoapps.db.bridges import LineageTracker
from geoapps.db.engine import transaction

import chains
from build_real import real_dataset
from conf import DetectorTrainCfg, config_hash
from simulate import InjectedPlumes
from plumenet import PlumeNet, PixelBCE

# Shapes: B = 64 batch; C = 285 bands; P = 128


# proposed (pipekit#436): a mixture with a content hash
# h_data = SHA256(h_real ‖ h_sim ‖ λ ‖ k₀)
def mixture(real, sim, cfg: DetectorTrainCfg) -> MixtureDataset:
    """Draw from `sim` with probability λ and from `real` otherwise.

    Objective: an iterator of batches of B pairs (x, y) whose source labels
    are Bernoulli(λ), reproducible from k₀ and resumable from a checkpoint.

    Args:
        real: The real training set (Sketch 2).
        sim: The simulated set, stored (Sketch 3) or drawn in the loop (Sketch 5).
        cfg: The composed configuration.

    Returns:
        An indexable dataset with ``content_hash()``.
    """
    # c_i ~ Categorical(1 − λ, λ); j_i ~ U{0, …, |D_{c_i}| − 1}, seeded by (k₀, i)
    # the loop's batcher shuffles, shards and resumes it like any indexable set
    return MixtureDataset(
        [real, sim],
        weights=[1.0 - cfg.train.sim_fraction, cfg.train.sim_fraction],
        n_samples=cfg.train.max_steps * cfg.train.batch_size,
        seed=cfg.train.seed,
    )


# not pinned (prefect)
@flow(name="ch4-train")
def train(engine, cfg: DetectorTrainCfg, real_snapshot: str, background_snapshot: str):
    real = real_dataset(
        open_store(cfg.data.patch_repo, real_snapshot),
        real_snapshot,
        split="train",
        seed=cfg.train.seed,
    )
    val = real_dataset(
        open_store(cfg.data.patch_repo, real_snapshot),
        real_snapshot,
        split="val",
        seed=cfg.train.seed,
    )
    sim = InjectedPlumes(
        open_backgrounds(background_snapshot),
        background_snapshot,
        cfg.sim,
        n_samples=10_000_000,
        seed=cfg.train.seed,
    )
    data = mixture(real, sim, cfg)
    # h_train = SHA256(h_real ‖ h_sim ‖ h_pre ‖ h(κ_train))
    h_train = hash_config(
        real.content_hash(), sim.content_hash(), chains.H_PRE, config_hash(cfg)
    )
    with transaction(engine, actor="ch4-train") as tx:
        # proposed (geoapps.db)
        recipe_id = db.lineage.upsert_recipe(
            tx,
            name="plumenet-training",
            version="v8",
            content_hash=h_train,
            definition={
                "h_real": real.content_hash(),
                "h_sim": sim.content_hash(),
                "h_pre": chains.H_PRE,
            },
            params=asdict(cfg),
        )
    # proposed (geoapps.db.bridges); today (pipekit-experiment bridge, pipekit#430)
    lineage = LineageTracker(engine, packages=["pipekit-train", "plumax", "radtrax"])
    mlflow = MLflowTracker(experiment="plumenet", tracking_uri=MLFLOW_URI)
    # today (pipekit-experiment)
    registry = S3ModelRegistry("s3://ch4-models")
    # today* (pipekit-train): the Equinox backend
    # θ* ≈ argmin_θ (1 − λ) 𝔼_real ℓ(f_θ(x), y) + λ 𝔼_sim ℓ(f_θ(x), y)
    loop = TrainingLoop(
        model_op=JaxModelOp(PlumeNet.from_config(cfg.train.architecture)),
        dataset=data,
        val_dataset=val,
        loss=PixelBCE(),
        optimizer_config=dict(cfg.train.optimizer),
        max_steps=cfg.train.max_steps,
        backend="equinox",
        callbacks=(
            Checkpoint(every_n_steps=5_000, keep_last=3, registry=registry),
            LogToExperiment(
                lineage,
                run_name="plumenet-v8",
                config={"recipe_id": recipe_id, "h_train": h_train},
            ),
            LogToExperiment(
                mlflow, run_name="plumenet-v8", config={"pipeline_hash": h_train}
            ),
            EarlyStopping(metric="val_loss", patience=10, restore_best=True),
        ),
        eval_every_n_steps=2_000,
        checkpoint_dir=f"s3://ch4-checkpoints/{h_train[:16]}",
        seed=cfg.train.seed,
    )
    # today (pipekit-train)
    # → trained operator, TrainingArtifact(dataset_hash, trained_model_hash, …)
    model_op, artifact = loop.run()
    # today (pipekit-experiment): the reproducibility record beside the weights
    artifact.save(f"s3://ch4-models/artifacts/{artifact.trained_model_hash}.json")
    with transaction(engine, actor="ch4-train") as tx:
        # proposed (geoapps.db): status 'candidate'; promotion is Sketch 6
        model_version_id = db.lineage.register_model_version(
            tx,
            kind="detector",
            name="plumenet",
            version="v8",
            registry_hash=artifact.trained_model_hash,
            registry_uri=artifact.model_registry_uri,
            run_id=lineage.run.id,
            recipe_id=recipe_id,
            status="candidate",
        )
        # proposed (geoapps.db): the inputs, by ID
        db.lineage.add_run_io(
            tx,
            lineage.run.id,
            inputs=[
                ("label_snapshot", cfg.data.label_snapshot),
                ("snapshot", real_snapshot),
                ("snapshot", background_snapshot),
            ],
        )
    return model_version_id
```

The run's checkpoint directory is keyed by h\_train, so a preempted job restarts from its last checkpoint, and because the mixture is indexable, pipekit-train's batcher saves its position with each checkpoint and resumes on the batch it would have read next rather than replaying the epoch.

(campaign-methane-training-sketch-5-hybrid-training)=
## Sketch 5: hybrid training, the simulator in the loop

In the loop, simulated examples are drawn as the model trains and never stored. v8 does two things a stored set cannot: it sees 120,000 × 32 = 3.8 million simulated plumes without 70 TB of storage, and it moves its emission-rate proposal towards the rates it is missing (a curriculum). The cost is provenance: an example is no longer bytes with a snapshot ID, but a draw that must be repeatable from what was recorded.

What makes a draw repeatable is the ledger. Item i of the simulated stream is fixed by (h\_sim, k₀, i, v), where v is the version of the proposal in force when it was drawn; the ledger records each version with the step it took effect and the probe scores that caused it. The ledger is small (one row per update), is written to MLflow as parameters and to the checkpoint directory as JSON, and its hash goes, through a callback hook proposed in pipekit#437, into the `TrainingArtifact` metadata, so the run's provenance is h\_train plus h\_ledger.

The curriculum works on J log-spaced bins of Q. Every N\_c steps it scores recall R\_j on a fixed, stored probe set (simulated, Sketch 3) and moves the bin weights towards the bins the model misses, keeping a share 1 − η of the base prior π so no bin is starved; γ sets how hard it pushes:

```{math}
w_j^{(v+1)} = (1 - \eta)\, \pi_j + \eta \, \frac{(1 - R_j^{(v)})^{\gamma}}{\sum_{i=1}^{J} (1 - R_i^{(v)})^{\gamma}}
```

```{math}
\ln Q \mid j \sim \mathcal{U}(\ln Q_j^{\mathrm{lo}}, \ln Q_j^{\mathrm{hi}}), \qquad j \sim \mathrm{Categorical}(w^{(v)})
```

The objective is then no longer the fixed mixture of the running example: its simulated half follows w^{(v)}, which depends on θ. Evaluation (Sketch 6) therefore always scores on the base prior and on real data, never on the curriculum's distribution.

In the block, J = 8 bins, N\_c = 5,000 steps, η = 0.5, γ = 1 and v counts proposal versions.

```python
# curriculum.py
import json

import numpy as np
from pipekit_train import Callback

# Shapes: J = 8 rate bins; N_probe stored probe examples


class RateCurriculum(Callback):
    """Move the simulator's Q proposal towards the bins the model misses.

    Objective: w^(v+1) = (1 − η) π + η (1 − R^(v))^γ / ∑ (1 − R^(v))^γ.

    Algorithm:
        1. Every N_c steps, predict the probe set with the current weights.
        2. R_j = recall over probe plumes whose Q falls in bin j.
        3. Update w; publish it as version v + 1 to the simulated dataset.
        4. Append (v + 1, step, w, R) to the ledger; log it to the trackers.

    Args:
        probe: The stored probe set, opened at its snapshot.
        policy: The proposal shared with the simulated dataset.
        every_n_steps: N_c.
        eta: η, the share given to the misses.
        gamma: γ.
        ledger_path: Where the ledger is written, beside the checkpoints.
    """

    def __init__(
        self,
        probe,
        policy,
        every_n_steps: int = 5_000,
        eta: float = 0.5,
        gamma: float = 1.0,
        ledger_path: str = "",
    ) -> None:
        self.probe, self.policy = probe, policy
        self.every_n_steps, self.eta, self.gamma = every_n_steps, eta, gamma
        self.ledger_path = ledger_path
        self.ledger: list[dict] = []

    # today (pipekit-train): the hook; its body is user code
    def on_step_end(self, loop, state, metrics: dict[str, float]) -> None:
        if state.step % self.every_n_steps:
            return
        # user
        # R_j = TP_j / (TP_j + FN_j) on probe plumes with Q in bin j
        # → (J,)
        recall = recall_by_rate_bin(loop.model_op, self.probe, self.policy.edges)
        # (1 − R_j)^γ / ∑_i (1 − R_i)^γ
        # → (J,)
        miss = (1.0 - recall) ** self.gamma
        miss = miss / max(miss.sum(), 1e-12)
        # w^(v+1) = (1 − η) π + η miss
        # → (J,)
        weights = (1.0 - self.eta) * self.policy.base + self.eta * miss
        version = self.policy.publish(weights, from_step=state.step)
        self.ledger.append(
            {
                "version": version,
                "step": state.step,
                "weights": weights.tolist(),
                "recall": recall.tolist(),
            }
        )
        write_json(self.ledger_path, self.ledger)
        loop.log({f"recall_bin_{j}": float(r) for j, r in enumerate(recall)})
```

Two details carry the provenance. The dataset reads the proposal version through the policy object, and the loader's worker processes prefetch ahead, so a batch can be drawn with the version before the one just published; each simulated example therefore carries the version it used, and the training step logs the versions in its batch. And the probe set is stored and frozen, because a curriculum steered by a probe that changes from run to run would make two runs with the same h\_train train on different streams.

A third kind of hybrid training, backpropagating through the simulator (fitting θ together with the plume parameters, with a physics-consistency loss on IME), is possible because plumax and radtrax are differentiable, but v8 does not use it; its provenance would be the same as here, with the simulator's parameters added to the checkpoint.

(campaign-methane-training-sketch-6-evaluation-and)=
## Sketch 6: evaluation and promotion

A candidate is promoted only by a person, and only after one evaluation flow has scored it and the production model on the same three frozen sets: the real test split (regions never trained on), a stored simulated test set drawn from the base prior (not the curriculum's), and the controlled-release overpasses, where the true rate is metered. Each score is a pipekit-evaluate `EvaluationReport`, which records the model and dataset it scored and hashes them with its settings; the per-patch scores go to Icechunk and the summary to a `lineage.evaluation` row.

The promotion rule compares v8 with v7 bin by bin, not on one average, because an average over Q hides exactly the small-plume loss that started this page. With R\_j recall in rate bin j, F the false positives per 1,000 km² of clear scene, and δ\_j twice the standard deviation of R\_j across retrains of the same recipe (see below):

```{math}
R_j^{\mathrm{v8}} \ge R_j^{\mathrm{v7}} - \delta_j \quad \text{for every bin } j
```

```{math}
F^{\mathrm{v8}} \le 1.1 \, F^{\mathrm{v7}}
```

Passing the rule makes v8 eligible; a person promotes it through `PostgresModelRegistry.tag`, which sets `lineage.model_version.status` and leaves the change in the audit history. The daily flow picks it up the next morning (its Sketch 5) and its rerun table shows what that reruns.

**Retraining to a tolerance.** Because training is not bitwise reproducible, the same h\_train is retrained three times with seeds k₀, k₀ + 1, k₀ + 2 before the first release of a recipe. The spread of R\_j across the three is δ\_j, stored on the recipe. It makes the promotion rule honest (a difference smaller than δ\_j is noise) and it is what a partner who retrains from the published recipe should expect to match.

In the block, N\_test is the size of a test set and J = 8 rate bins.

```python
# evaluate.py
from pipekit_evaluate import MetricScorer, evaluate
from prefect import flow

from geoapps.db import queries as db
from geoapps.db.engine import transaction

import metrics

# Shapes: N_test patches of P × P; J = 8 rate bins

SCORERS = [
    # today (pipekit-evaluate): wraps any (prediction, reference) → result callable
    # R_j = TP_j / (TP_j + FN_j)
    MetricScorer(metrics.recall_by_rate_bin, name="recall_by_rate"),
    # F = false-positive components per 1,000 km² of clear scene
    MetricScorer(metrics.false_positive_density, name="false_positives_per_1000km2"),
    # IoU = |ŷ ∩ y| / |ŷ ∪ y| over plume pixels
    MetricScorer(metrics.pixel_iou, name="pixel_iou"),
    # ECE = ∑_b (n_b / n) |acc_b − conf_b| over 15 probability bins
    MetricScorer(metrics.expected_calibration_error, name="calibration_error"),
]


# not pinned (prefect)
@flow(name="ch4-evaluate")
def evaluate_candidate(
    engine, registry, candidate_id: int, production_id: int, test_sets: dict
) -> dict:
    """Score the candidate and production detectors on the same frozen sets.

    Algorithm:
        1. Load both models by registry hash (verified on load).
        2. Predict every test set with each model.
        3. Score with the same scorers; store per-patch scores and summaries.
        4. Apply the promotion rule; record the verdict, never the promotion.

    Returns:
        Summaries keyed by (model, test set), and the rule's verdict.
    """
    reports = {}
    for model_id in (candidate_id, production_id):
        # proposed (geoapps.db.bridges), pipekit#431
        model = registry.load(db.lineage.registry_hash(engine, model_id))
        for name, test in test_sets.items():
            # user: sliding prediction of each patch, as in Sketch 7
            # (N_test, C + 1, P, P) → (N_test, P, P) probabilities
            prediction = predict_patches(model, test)
            # today (pipekit-evaluate)
            report = evaluate(
                prediction,
                test.targets,
                SCORERS,
                model_ref=f"model_version:{model_id}",
                dataset_ref=test.content_hash(),
            )
            reports[model_id, name] = report
    with transaction(engine, actor="ch4-evaluate") as tx:
        for (model_id, name), report in reports.items():
            # proposed (geoapps.db): the summary and the report's hash
            db.lineage.insert_evaluation(
                tx,
                model_version_id=model_id,
                dataset_hash=report.dataset_ref,
                report=report,
            )
    # user: the two inequalities above, with δ_j from the recipe
    return promotion_verdict(reports, candidate_id, production_id)
```

The flow returns a verdict and stops. Promotion stays a person's act because it changes what the service notifies on; the record shows who, when, and which evaluation they were looking at.

(campaign-methane-training-sketch-7-predictions-over)=
## Sketch 7: predictions over the archive

Before a candidate is promoted, it is run in shadow over the whole EMIT archive the daily flow has already processed; after promotion, the same run is the backfill. Either way it is the daily flow's per-scene task with a different model: the same pre chain, the same post chain, the recipe h\_chain built from the candidate's h\_model, and results written beside v7's, never over them. Every `obs.candidate` row names its `model_version_id`, so "what did v8 find that v7 missed, and the reverse" is a join, not a recomputation.

A whole swath does not fit the network at once, so prediction runs patch by patch with geopatcher: overlapping P × P windows on a stride of S pixels, each window's probabilities weighted by a Hann taper w and summed back by overlap-add. With p\_k the probabilities of window k and w\_k its taper placed on the swath grid:

```{math}
p(s) = \frac{\sum_k w_k(s)\, p_k(s)}{\sum_k w_k(s)}
```

In the block, S = 96 (a quarter overlap on each side), N\_arch is the number of archived scenes and N\_win(s) the windows over scene s.

```python
# predict.py
from geoarray import GeoSwath
from geopatcher import SpatialPatcher, spatial
from geopatcher.fields import XarrayField
from prefect import flow, task

from geoapps.db import queries as db

import chains
from flow import process_scene

# C_SEL: the number of radiance bands the network sees
from plumenet import C_SEL

# Shapes: C = 285 bands; H × W swath; P = 128; S = 96 stride

# today (geopatcher): checked on a GeoSwath through XarrayField, exact on round-trip
# size and step name every dim, the C_sel + 1 input layers included
PATCHER = SpatialPatcher(
    geometry=spatial.geometry.Rectangular(size=(C_SEL + 1, 128, 128), boundary="pad"),
    sampler=spatial.sampler.RegularStride(step=(C_SEL + 1, 96, 96)),
    window=spatial.window.Hann(),
    aggregation=spatial.aggregation.OverlapAdd(),
)


def sliding_detector(model):
    """The detector over a whole swath, by overlapping windows.

    Objective: p(s) = ∑_k w_k(s) p_k(s) / ∑_k w_k(s).

    Algorithm:
        1. Split (ΔX, L_sel) into N_win(s) windows of P × P on stride S.
        2. p_k = σ(f_θ(x_k)) for each window.
        3. Merge with the Hann taper by overlap-add.

    Args:
        model: The detector, loaded by registry hash.

    Returns:
        A callable (H, W) ΔX and (C_sel, H, W) radiance → (H, W) probabilities.
    """

    def detect(inputs):
        # today (geoarray, geopatcher)
        # → N_win(s) windows of (C_sel + 1, P, P)
        field = XarrayField(inputs.to_xarray())
        windows = PATCHER.split(field)
        # today (pipekit-jax)
        # p_k = σ(f_θ(x_k))
        # (C_sel + 1, P, P) → (P, P)
        scored = (window.with_data(model(window.data)) for window in windows)
        # today (geopatcher): the merge returns a plain array on the field's grid
        # (N_win, P, P) → (H, W), rewrapped with the swath's lat/lon
        return GeoSwath(
            PATCHER.merge(list(scored), field.domain), inputs.lat, inputs.lon
        )

    return detect


# not pinned (prefect): a GPU pool with a concurrency limit
@flow(name="ch4-archive-predict")
def archive_predict(engine, registry, model_version_id: int, since, until):
    model = registry.load(db.lineage.registry_hash(engine, model_version_id))
    with engine.connect() as conn:
        # proposed (geoapps.db): scenes the daily flow processed, without this model
        scenes = db.monitoring.scenes_without_model(
            conn, model_version_id, since, until
        )
    # the daily flow's task, with the model, its recipe and h_chain swapped in
    return process_scene.map(
        scenes, detector=sliding_detector(model), model_version_id=model_version_id
    )
```

The archive run is safe to repeat for the same reason the daily flow is: a scene already processed under the recipe h\_chain has a succeeded run, and the query skips it. A shadow run that is abandoned leaves rows whose model version is never promoted; nothing reads them unless asked.

(campaign-methane-training-sketch-8-publishing)=
## Sketch 8: publishing

A release is a frozen, citable set of IDs, not a copy of the data. Each of the three kinds — a training set, a model, a set of predictions — is a manifest that lists every member by hash, an Icechunk tag that pins the arrays, a STAC collection that makes them findable, and a DOI that makes them citable. The manifest's own hash identifies the release, and a `lineage.release` row records it; nothing in a release can change after it is made, only be superseded by a new version.

| Release | Arrays pinned by | Manifest lists | What an outsider needs to rebuild it |
| --- | --- | --- | --- |
| Training set `ch4-train-2027.1` | tag on `ch4-training` (real patches, backgrounds) and on `ch4-sims` (stored test and probe sets) | label snapshot and guideline, h\_real, h\_sim, h\_pre, split by region, counts per split and rate bin | the tags (public read), the simulator recipe and code versions to redraw the in-loop half |
| Model `plumenet-v8` | the registry's weights under h\_model | h\_model, h\_train, h\_ledger, the `TrainingArtifact`, evaluation report hashes, δ\_j | the training-set release, the recipe and the uv lockfile; results within δ\_j, not bitwise |
| Predictions `ch4-emit-v8-2022-2026` | tag on `ch4-predictions` | h\_model, the recipe h\_chain, the scenes covered, the archive run IDs | the model release and the L1B granules, by their NASA IDs |

The in-loop half of the training data is published as its recipe, not as samples: 3.8 million draws are not worth 73 TB to a partner, and the ledger plus h\_sim regenerates any of them. The stored test and probe sets are published as data, because they are what a partner compares against.

With m\_1, …, m\_n the hashes of the release's members, sorted:

```{math}
h_\mathrm{release} = \mathrm{SHA256}\left(\mathrm{json}(\{\text{kind}, \text{version}, m_1, \dots, m_n, \text{licence}\})\right)
```

In the block, `members` maps a member's role to its hash and location.

```python
# publish.py
import json

from geocatalog.storage import to_stac_collection
from prefect import flow
from pipekit_ops.saving import sha256_hex, stable_json

from geoapps.db import queries as db
from geoapps.db.engine import transaction

import chains


# not pinned (prefect)
@flow(name="ch4-publish-training-set")
def publish_training_set(
    engine,
    version: str,
    real_snapshot: str,
    sims_snapshot: str,
    sim_dataset,
    real_dataset,
) -> str:
    """Freeze a training-set release: tags, manifest, STAC collection, DOI.

    Algorithm:
        1. Tag the patch and simulation snapshots (immutable in Icechunk).
        2. Build the manifest from the members' hashes; h_release = its hash.
        3. Write a STAC collection pointing at the tagged groups.
        4. Deposit the manifest and data card; mint a DOI.
        5. Record the release; refuse a second release of the same version.

    Returns:
        The DOI.
    """
    # not pinned (icechunk): tags are immutable names for a snapshot
    tag_snapshot("icechunk://ch4/training", f"release/{version}", real_snapshot)
    tag_snapshot("icechunk://ch4/sims", f"release/{version}", sims_snapshot)
    manifest = {
        "kind": "training_set",
        "version": version,
        "licence": "CC-BY-4.0",
        "members": {
            "real": {"hash": real_dataset.content_hash(), "tag": f"release/{version}"},
            "simulator": {
                "hash": sim_dataset.content_hash(),
                "recipe": sim_dataset.cfg,
                "versions": package_versions(),
            },
            "pre_chain": {"hash": chains.H_PRE, "definition": chains.emit_pre_json()},
        },
        "counts": counts_by_split_and_rate_bin(real_dataset),
    }
    # today (pipekit-ops)
    # h_release = SHA256(json(manifest))
    h_release = sha256_hex(stable_json(manifest))
    # today (geotoolz-catalog): geocatalog.storage.to_stac_collection over a
    # catalogue of the released groups, one item per split group
    collection = to_stac_collection(
        release_catalog(manifest),
        collection_id=f"ch4-train-{version}",
        description=f"h_release {h_release}",
    )
    # not pinned (zenodo REST API): manifest, data card, collection; returns a DOI
    doi = zenodo_deposit(
        files={
            "manifest.json": json.dumps(manifest, indent=2),
            "datacard.md": render_datacard(manifest),
            "collection.json": collection.to_json(),
        }
    )
    with transaction(engine, actor="ch4-publish") as tx:
        # proposed (geoapps.db): unique on (kind, version); rows never updated
        db.lineage.insert_release(
            tx,
            kind="training_set",
            version=version,
            manifest_hash=h_release,
            doi=doi,
            manifest=manifest,
        )
    return doi
```

The model and predictions releases are the same flow with different members. The model release ships the weights exported from the registry with their h\_model, so a partner's `LocalModelRegistry` re-hashes them on load and refuses a corrupted download.

The licence shown is a placeholder; which licence the data and models are released under is not decided here.

(campaign-methane-training-answering-the-five-questions)=
## Answering the five questions

Each question is a walk along IDs from the model version, ending in a check that recomputes a hash rather than trusting it.

| Question | Walk | Check |
| --- | --- | --- |
| 1 · real examples | model version → training run → `run_io` → label snapshot and patch snapshot | the snapshot's members name their guideline version; reopening the patch store at the snapshot gives the dataset hash h\_real recorded on the recipe |
| 2 · simulated examples | recipe → h\_sim and `sim_mode`; `TrainingArtifact.metadata` → h\_ledger | regenerate any example from (h\_sim, k₀, i, v) and compare with a logged sample; the ledger's hash matches |
| 3 · same preprocessing | recipe `definition.h_pre` against the daily recipes' h\_pre on the dates in question | equal hashes, and since pipekit#432, hashes that see every table and model |
| 4 · evaluation and promotion | `lineage.evaluation` rows of v8 and v7 on the same dataset hashes; `audit.row_change` on `model_version.status` | each report's content hash recomputes; the promotion row names a person and a time after the evaluation |
| 5 · the release | `lineage.release` → manifest → tags | the downloaded manifest hashes to h\_release; each member's hash recomputes; a retrain lands within δ\_j |

Question 3 deserves an alert rather than an audit. A production model trained with one h\_pre, served by a daily flow running another, is a silent train–serve skew; the daily flow knows both hashes at the start of every run, so the check costs one comparison:

```python
# observability.py
from geoapps.db import queries as db

with ENGINE.connect() as conn:
    # proposed (geoapps.db)
    # skew: h_pre of the production detector's training recipe ≠ today's h_pre
    skew = db.audit.train_serve_skew(conn, kind="detector")
    # proposed (geoapps.db)
    # R_j on plumes confirmed since promotion vs R_j at evaluation, per rate bin
    drift = db.audit.recall_since_promotion(conn, kind="detector", by="rate_bin")
```

The second query is the one that would have caught v8's small-plume drop in Turkmenistan: recall on plumes reviewers confirmed after promotion, by rate bin and region, against the recall the evaluation promised, with δ\_j as the tolerance. It needs reviewers to keep labelling misses, which the review app already asks for.

(campaign-methane-training-what-reruns-when-something)=
### What reruns when something changes

| Change | What moves | What reruns | Old results |
| --- | --- | --- | --- |
| New labels frozen | a new label snapshot → h\_real | the real-set build; training only if someone starts it | kept: old models name the old snapshot |
| Labelling guideline revised | new labels under the new version | as above | kept |
| Simulator behaviour changes (plumax, radtrax) | `simulator_version` → h\_sim | stored sets rebuilt; training if started | kept |
| Pre chain changes | h\_pre | real set and stored sets rebuilt; retraining required, or the skew alert fires | kept |
| Training settings or seed | h(κ\_train) → h\_train | training only | kept; a seed change should land within δ\_j |
| A library upgraded, no behaviour change | nothing | nothing | unchanged; versions differ in `lineage.run.host` |
| A model promoted | `model_version.status` | the daily flow's lookback window; the archive backfill (Sketch 7) | kept: rows name their model version |
| A release made | nothing | nothing | releases are never changed, only superseded |

(campaign-methane-training-gaps)=
## Gaps

Every gap is filed as a sub-issue of the records-and-provenance epic, [geostack#426](https://github.com/jejjohnson/geostack/issues/426). Six from the daily flow apply here too: the Icechunk sink and its read half ([geotoolz#873](https://github.com/jejjohnson/geotoolz/issues/873)), `MLflowTracker` ([pipekit#430](https://github.com/jejjohnson/pipekit/issues/430)), tags outside the registry ([pipekit#431](https://github.com/jejjohnson/pipekit/issues/431)), and hashes that see tables and models ([pipekit#432](https://github.com/jejjohnson/pipekit/issues/432), [radtrax#350](https://github.com/jejjohnson/radtrax/issues/350), [plumax#487](https://github.com/jejjohnson/plumax/issues/487)). The schema follows [geoapps#1](https://github.com/jejjohnson/geoapps/issues/1), now decided. Training adds five:

1. **A mixture dataset with a content hash**, [pipekit#436](https://github.com/jejjohnson/pipekit/issues/436). A Grain pipeline given to `TrainingLoop` has no `content_hash()`, so the `TrainingArtifact` records `dataset_hash=None`; an indexable `MixtureDataset` hashes its parts, weights, length and seed, and the loop's own batcher shuffles, shards and resumes it. Sketch 4.
2. **Callbacks add to the artifact's metadata**, [pipekit#437](https://github.com/jejjohnson/pipekit/issues/437). `TrainingLoop` writes `metadata={}`, so the curriculum ledger's hash has no way into the record that travels with the weights. Sketch 5.
3. **A scene's background, fitted once and stored**, [radtrax#358](https://github.com/jejjohnson/radtrax/issues/358). `ColumnEnhancement` re-estimates μ and Σ from whatever it is given; `fit(scene)`, `transform(patch)` and a storable `Background` let a patch be processed exactly as within its scene. Sketches 2, 3 and 5; without it the in-loop path must inject into whole scenes, which is too slow to train on.
4. **Patch catalogues in `XarrayWindowDataset`**, [geotoolz#885](https://github.com/jejjohnson/geotoolz/issues/885). It reads a patch dimension with a point stencil today, but not variables of different shapes, and it returns two length-one axes. Sketch 2.
5. **Evaluation and release tables**, [geoapps#9](https://github.com/jejjohnson/geoapps/issues/9), in geoapps-db's lineage module (after geoapps#2); releases insert-only. Sketches 6 and 8.

Two suspected gaps turned out to work today and are not filed: a `GeoSwath` patches and merges through `XarrayField` (Sketch 2 has the details), and `geocatalog.storage.to_stac_collection` writes a release's STAC collection from a catalogue of its groups. Application code, not library gaps: the PlumeNet module and its loss, the per-rate-bin scorers, the curriculum callback, the promotion rule, and the Zenodo deposit.

(campaign-methane-training-versions-checked)=
## Versions checked

Names marked `today` or `today*` were read in these commits on 10–11 Dec 2026:

- pipekit @ `974bcf6`: pipekit-ops 0.4.2, pipekit-train 0.5.0, pipekit-evaluate 0.4.1, pipekit-experiment 0.2.3, pipekit-jax 0.4.2
- geotoolz @ `207c63c`: geotoolz-ops 0.20.1, geotoolz-patcher 0.16.1 (the patcher checks in Sketch 2 ran on `49f3327`, 11 Dec)
- plumax @ `87c256e` (0.7.1), radtrax @ `2b0a2dd` (0.2.3)

Not pinned and not checked: Grain, Prefect, Icechunk's tag API, hydra-zen, MLflow and the Zenodo REST API. Apart from the two geopatcher checks in Sketch 2, nothing on this page was run.

:::{admonition} Sources and status
:class: dropdown
From the artifact "MARS training: versioning, provenance and observability" (`U6h8ZKjm2gbRALezyjP4zm`), revision of 11 December 2026, converted and generalised on 11 December 2026 ([](#am-group-h), AM-D7).
Generalised: the service is not named; storage containers lose their service prefix (`ch4-…`); the promotion process and release licence are described in general terms. The MARS-specific version stays as an artifact.
Changed in conversion: the diagram of the training lifecycle is left out (the ownership and storage tables say the same); links to the concept docs now point at the course chapters they were folded into.
The sketches follow the code-sketch standard; the `today` names were checked at the versions listed in its last section, and nothing marked `proposed` or `not pinned` was run.
:::

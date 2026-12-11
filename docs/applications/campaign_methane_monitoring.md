---
title: "The methane campaign: the monitoring flow"
subtitle: "GeoStack · application · the watch-known-sites phase, end to end · 11 December 2026"
short_title: "Monitoring flow"
description: "A daily methane monitoring flow on GeoStack, built so that every record leads back to the bytes, chain, model and settings that made it: watch areas read from a table, scenes found on STAC, loaded into Icechunk, run through hashed pipekit graphs and a detector from a content-addressed registry, recorded to object storage and PostgreSQL, overpasses recorded whether a plume was seen or not, and a weekly persistence fit per source. Ten code sketches, an ownership table, a rerun table and the queries that answer five audit questions."
label: "campaign-methane-monitoring"
date: "2026-12-11"
keywords: ["methane", "monitoring", "provenance", "versioning", "observability", "pipekit", "geotoolz", "Icechunk", "Prefect"]
numbering:
  figure: true
  table: true
  equation: true
---
+++ {"part": "abstract"}

This page is a worked answer to [phase 3 of the methane campaign](#campaign-methane-ph3), watching known sites, with [phase 5](#campaign-methane-ph5)'s persistence estimate as its weekly step. It shows one daily flow over EMIT, built from geotoolz, pipekit, radtrax and plumax and run by Prefect, whose every record leads back to the exact radiance, chain, model and settings that produced it, and which records every pass over a known source, so that how often a source emits can be estimated and checked. The concepts behind it are taught in the orchestration course's plume-watch dropdowns and its chapter on [pipelines that read their own records](#course-orchestration-ch21); the records it writes live in [geoapps' data model](https://github.com/jejjohnson/geoapps/blob/main/docs/design/03-data-model.md).

+++

(campaign-methane-monitoring-the-problem-a-plume)=
## The problem: a plume questioned months later

Every record the pipeline writes must lead back to the exact bytes, chain, model and settings that produced it, without trusting a directory name. Every morning the pipeline reads the watch areas in `ops.watch_area`, finds new EMIT scenes over them, writes plume detections that analysts review and that the service may notify on, and records every pass over a known source, whether it saw a plume or not. Confirmed plumes are grouped into sources, and once a week a second flow estimates how persistent each source is: how often it is on and how much it emits over a year.

The question that sets the design comes later. In March 2027 an operator disputes a notification from 14 Oct 2026, and the annual total the service reported for the same source, and asks five things:

1. Which radiance was it computed from, and is it still the same?
2. Which chain ran: which matched-filter window, which threshold τ, which vetting test?
3. Which detector weights produced the probability map?
4. Did the pipeline run normally that day, or was it retrying and skipping scenes?
5. How was "emits about 40 % of the time" worked out: from which overpasses, clear and cloudy, with which persistence model, and did it count the plume that found the source?

The first three and the fifth are provenance; the fourth is observability. The fifth adds a requirement the others do not: the record must hold the passes where nothing was seen, or no estimate of persistence can be checked. The rest of this page answers all five by construction.

(campaign-methane-monitoring-running-example)=
### Running example

One EMIT scene s over a watch area a in the Permian that contains a known source j. Its symbols are used in every sketch below.

- C = 285 spectral bands; H × W = 1,280 × 1,242 swath pixels (rows × columns, in sensor geometry).
- L ∈ ℝ^{C×H×W} is the L1B at-sensor radiance, band-first as `GeoSwath["band row col"]` stores it.
- F is the number of flag bands in the L2A mask product, and Mq ∈ {0,1}^{H×W} is the quality mask (cloud, cirrus, water) after dilation.
- μ ∈ ℝ^C is the background mean radiance over the scene's valid pixels, Σ ∈ ℝ^{C×C} its background covariance, and t ∈ ℝ^C the CH₄ target signature (unit absorption times μ).
- ΔX ∈ ℝ^{H×W} is the methane column enhancement in ppm·m, from the matched filter:

```{math}
\Delta X = \frac{t^\top \Sigma^{-1}(L - \mu)}{t^\top \Sigma^{-1} t}
```

- f\_θ is the detector network with weights θ, p = σ(f\_θ(ΔX, L)) ∈ \[0,1\]^{H×W} the plume probability, and τ the threshold of watch area a (the chain default unless the area overrides it).
- ŷ = 𝟙\[p > τ\] ∧ ¬Mq is the plume mask; its connected components give K candidate plumes, ŷ\_k for k = 1…K.
- For plume k, A\_i is the area of pixel i in m², U\_eff the effective wind speed in m/s, and ℓ\_k the plume length in m. The integrated mass enhancement and flux are:

```{math}
\mathrm{IME}_k = \sum_i \Delta X_i \, A_i \, \hat{y}_{i,k}, \qquad \hat{Q}_k = \frac{U_\mathrm{eff} \, \mathrm{IME}_k}{\ell_k}
```

IME\_k is in kg once ΔX is converted from ppm·m to kg/m², and Q̂\_k is in kg/s; the records store it in kg/h (3,600 Q̂\_k), and reports use t/h. U\_eff = α\_U U₁₀ + β\_U, with U₁₀ = √(u² + v²) the 10 m wind from ERA5 at the plume origin o\_k and (α\_U, β\_U) the calibration of the IME method (written ALPHA and BETA in Sketch 9).

(campaign-methane-monitoring-from-plumes-to-sources)=
### From plumes to sources to persistence

A single plume says a source was on at one instant. A monitoring service reports more than that, so the running example continues past the scene:

- A **source** j is a point x\_j with a radius r\_j (200 m by default). A confirmed plume k belongs to the nearest active source with ‖o\_k − x\_j‖ ≤ r\_j; if there is none, it founds a new source and is recorded as that source's **discovery plume** k₀(j).
- A **watch area** a is a region the daily flow searches, with optional overrides of τ and the minimum plume size; people add areas, and every source gets one of its own.
- An **overpass** k of source j is a scene whose footprint covers x\_j. It has a time t\_k, a validity v\_k ∈ {0, 1} (v\_k = 0 when the clear fraction f\_clear of the r\_j disc is below f\_min, or the source is outside the swath), a detection d\_k ∈ {0, 1} (1 when a candidate within r\_j became a confirmed plume of j), the rate Q̂\_k when d\_k = 1, and the conditions u\_k (wind, f\_clear, albedo) that set how detectable a plume was.
- The source is a two-state process, on or off, switching on at rate a and off at rate b. Its duty cycle is π\_on = a / (a + b), and its total over a period of length T is E\_T = T · 𝔼\[Q\_tot\].
- A valid overpass detects with probability α + (1 − α) p\_d(Q\_tot, u\_k), where α is the sensor's false-positive rate and p\_d its probability of detection. Invalid overpasses carry no information; valid empty ones are evidence that the source was off or too weak to see.

Sketch 7 writes the overpasses, Sketch 9 the sources, and Sketch 10 fits a, b and the rates to each source's record, conditioning on k₀(j), since the source is watched only because that plume was found.

(campaign-methane-monitoring-versioning-provenance-and-observability)=
## Versioning, provenance and observability here

The general ideas are taught in the orchestration course, in its built chapters 13, 15 and 16 (from [](#course-orchestration-ch16-built-ingredients)), its plume-watch dropdowns and its chapter [](#course-orchestration-ch21): the five ingredients of a run, one owner per value, content-addressed pipelines, versioned arrays, the three owners of a model, configuration as data, scheduling that is safe to repeat, observing the system, the audit, and pipelines that read their own records. This page records one choice for each. A morning's run on scene s in watch area a depends on the scene's data 𝒟\_s, the pre chain p\_pre, the detector weights θ, the post chain p\_post and the configuration κ (the chain defaults plus the area's overrides); their identities here are:

| Ingredient | Changes when | Versioned by | Its ID |
| --- | --- | --- | --- |
| Data 𝒟\_s | a new scene arrives, or the provider reprocesses one | Icechunk commit | snapshot ID |
| Chain p\_pre, p\_post | an operator or a parameter in it changes | pipekit-ops content hash | h(p) = SHA-256 of its JSON state |
| Model θ | a new model is trained | pipekit-experiment registry | h\_model = SHA-256 of state ‖ 0x00 ‖ weights |
| Config κ | the chain defaults or the lookback change, or the area's τ or minimum size | hydra-zen config, composed with the `ops.watch_area` row | h(κ), with the area's ID in the recipe's params |
| Code and environment | a library or the repo changes | git + installed versions | `provenance()` record |

The weekly persistence fit has its own five: the overpass record of a source over the window (read from the tables, pinned by the window and the run), the fit's recipe, the persistence model version, its settings, and the code. Its posterior goes to an Icechunk snapshot and its summary to `obs.persistence_estimate`, which names all of them.

(campaign-methane-monitoring-the-tech-stack)=
## The tech stack

Each layer gets one tool, chosen so that its ID is the one the record stores. The table names the tool, its job here and what it deliberately does not do.

Each row is the campaign's choice for one layer; why each layer exists, and the alternatives, are in the concepts page's trade-off tables.

| Layer | Tool | Its job here | Not its job |
| --- | --- | --- | --- |
| Discovery | geocatalog `STACSource` | query STAC for new EMIT items per watch area and date | knowing what was processed |
| Data | Icechunk + VirtualiZarr | L1B as virtual references; evidence arrays as real chunks; one commit per scene | tables, model weights |
| Operators | geoops (geotoolz) | QA masks, dilation, threshold, labelling, region properties, I/O | methane physics |
| Methane physics | radtrax.geo, plumax.geo | matched filter and vetting; IME and flux | orchestration |
| Pipeline | pipekit-ops | compose operators into `Graph`s; `pipeline_hash`; JSON round-trip | scheduling, storing |
| Model bytes | pipekit-jax + pipekit-experiment registry | `JaxModelOp`; weights stored and verified by h\_model | deciding which model is in production |
| Training record | MLflow  | sweeps, curves, the run that trained a model | serving or promoting models |
| Config | hydra-zen (Hydra underneath) | chain defaults and lookback; each watch area's overrides composed on top | building the chain's operators |
| Orchestration | Prefect | daily schedule, per-scene tasks, retries, concurrency, logs, alerts | the permanent run record; deciding what is done |
| Records | PostgreSQL + PostGIS, campaign schema | `lineage`: recipes, runs, snapshots, products, model versions and promotion; `obs`: scenes, retrievals, candidates | arrays, weights |
| Bridges | geoapps.db.bridges (proposed) | `LineageTracker` writes `lineage.run`; `PostgresModelRegistry` reads promotion from `lineage.model_version` | anything else |

(campaign-methane-monitoring-who-owns-what)=
## Who owns what

Every value in this system has exactly one owner: the one place it is written and the one place to trust when two copies disagree. Everyone else keeps only the owner's ID, so nothing is copied that could drift. Three rules follow from that:

The rules and the reasons for them are concepts ch. 2; the table below is this page's assignment of every value to its owner.

1. **One writer.** Only the owner writes the value; other tools read it or hold its ID.
2. **IDs, not copies.** A table that needs a value from elsewhere stores its ID (a snapshot ID, a hash, a run ID), never the value itself.
3. **Derived means queried.** If a value can be computed from owned values (whether a scene is done, how healthy the pipeline is), it is a query or a view, never a stored field.

In code, rule 1 has one enforcement point: only `geoapps.db` writes to Postgres, through its query functions and its two bridges, so a new pipeline cannot become a second writer by accident.

| Value | Owner | Written by | Others keep |
| --- | --- | --- | --- |
| EMIT scene metadata (granule, time, footprint) | NASA's STAC catalogue | NASA | `lineage.product.stac_item_id`, `obs.scene.granule_id` |
| L1B radiance bytes | NASA's files | NASA | Icechunk `emit-l1b` (references); `lineage.snapshot.snapshot_id` |
| ΔX, Mq, p, Λ bytes | Icechunk `emit-products` | Sketch 7 | `lineage.product.href` (`repo#group`); `lineage.snapshot.snapshot_id` |
| L2 STAC metadata | our pgSTAC | Sketch 7 | `lineage.product.stac_item_id` |
| Quick-look COGs | blob `ch4-cogs` | Sketch 7 | nothing; regenerable from the products repo |
| Where to look, and per-area τ and minimum size | `ops.watch_area` | people, in the review app; Sketch 9 adds source areas | `lineage.recipe.params.watch_area_id` |
| Chain defaults κ (lookback, w\_mf, f\_min, source radius) | hydra-zen store in `conf.py`, in git | a person, by commit | `lineage.recipe.params` (the composed value) |
| Chain definition and h\_chain | pipekit computes; `lineage.recipe` stores | Sketch 8, once per watch area | `lineage.recipe.definition`, `content_hash` |
| Detector weights and h\_model | pipekit registry in blob | training | `lineage.model_version.registry_hash` |
| Which detector is in production | `lineage.model_version.status` | a person promoting, through `PostgresModelRegistry.tag` | history in `audit.row_change` |
| Training curves and sweeps | MLflow | training | `lineage.run.mlflow_run_id` |
| That a run happened, and how it ended | `lineage.run` | `LineageTracker`, Sketches 8–10 | Prefect (its own copy for operations, pruned); `lineage.run.external_id` |
| Retries, logs, timings, schedule | Prefect | Prefect | nothing |
| Code and package versions | git; `lineage.run.host` records them | `LineageTracker` (`provenance()`) | nothing |
| What a run read and wrote | `lineage.run_io` | Sketch 7 | nothing |
| Candidates (outline, score, IME, p̂) | `obs.candidate` | Sketch 7 | nothing |
| Each pass over a source, detected or not | `obs.overpass` | Sketch 7; the backfill in Sketch 9 | nothing |
| Labels | `obs.label` | reviewers, in the review app | nothing |
| Plume, wind, emission rate | `obs.plume`, `obs.wind_sample`, `obs.emission_estimate` | Sketch 9 | nothing |
| Sources and their discovery plume | `obs.source` | Sketch 9 founds them; attributors edit them | `obs.plume.source_id`, `obs.overpass.source_id` |
| Persistence posterior samples | Icechunk `ch4-persistence` | Sketch 10 | `lineage.snapshot.snapshot_id` |
| Duty cycle and annual total per source | `obs.persistence_estimate` | Sketch 10 | `attr.mitigation_check.persistence_estimate_id` |
| Whether a scene is done | derived: a query on `lineage.run_io` | nobody | nothing |
| Pipeline health | derived: the view `app.pipeline_health` | nobody | nothing |

Three copies are deliberate. Prefect's run history sits beside `lineage.run` because operators need retries and logs, but it is pruned and never read as the record. MLflow logs the trained model as an artifact for comparing runs, but nothing loads it for serving. pgSTAC items sit beside `lineage.product` because STAC is the contract other tools read, while the product row only holds their IDs.

(campaign-methane-monitoring-where-each-product-lives)=
## Where each product lives

Arrays go to Icechunk repositories in object storage, model files go to the registry container, and every row that names them goes to Postgres. Nothing is addressed by path alone: a path is always paired with a snapshot ID or a hash.

The three steps in the middle are the hashed chain; Record writes arrays first, then the run record, then the rows that point at both.

(campaign-methane-monitoring-storage-containers-object-storage)=
### Storage containers (object storage)

| Container / repo | Holds | Written by | Mutable? |
| --- | --- | --- | --- |
| `ch4-icechunk/emit-l1b` | virtual references to provider L1B radiance and L2A mask, a group per scene | Sketch 3 | append-only commits |
| `ch4-icechunk/emit-products` | ΔX, Mq, p and the plume labels per scene, as real chunks | Sketch 7 | append-only commits |
| `ch4-registry` | `operator.json` + `weights.bin` per h\_model | training | content-addressed; never edited |
| `ch4-cogs` | quick-look COGs of ΔX for geoapps | Sketch 7 | regenerable output |

The L1B repo stays virtual because it is large and the provider already stores it. The products repo is materialised because a notification rests on it: if NASA reprocesses a granule in place, the evidence behind an old detection must not change.

(campaign-methane-monitoring-postgres-the-campaign-schema)=
### Postgres: the campaign schema

The records go into the existing schema of [geoapps' data model](https://github.com/jejjohnson/geoapps/blob/main/docs/design/03-data-model.md); this page defines no tables of its own. The daily flow writes seven of its tables, all in `lineage` and `obs`, and stops at `obs.candidate`: a candidate becomes an `obs.plume` only when a person confirms it.

All rows are written through `geoapps.db`, described in geoapps' data layer (geoapps-db; its design is beside the [data model](https://github.com/jejjohnson/geoapps/blob/main/docs/design/03-data-model.md)). In the sketches below, `db` stands for `geoapps.db.queries`, `db.transaction` for `geoapps.db.engine.transaction`, and the bridges come from `geoapps.db.bridges`; that page defines every call, so no SQL appears here.

| What the flow knows | Where it goes | Notes |
| --- | --- | --- |
| Where to look today | read from `ops.watch_area` | rows valid today for the sensor; never written by the daily flow |
| The chain p\_pre, p\_post, h\_model and κ | `lineage.recipe` | one row per watch area: `definition` = both graphs' pipekit JSON and h\_model; `params` = κ with the area's overrides and its ID; `content_hash` = h\_chain (below); `version` a readable label |
| One morning, one area | `lineage.run` with no parent | one row per area per Prefect flow run |
| One scene processed | `lineage.run` with `parent_id` = the morning | `external_id` = Prefect task-run ID; `host` = `provenance()`; `status`, `error` |
| An Icechunk commit | `lineage.snapshot` | `repo`, `snapshot_id`, `run_id` |
| The L1B radiance; the scene's L2 arrays | `lineage.product` | L1 in NASA's catalogue; one L2 item in pgSTAC with assets ΔX, p, Λ; `href` = `repo#group` |
| What the scene's run read and wrote | `lineage.run_io` | input: the L1 product; output: the L2 product |
| The acquisition | `obs.scene` | `sensor_id = 'EMIT'`, `granule_id`, `product_id` = the L1 |
| The matched-filter map | `obs.retrieval` | `model_version_id` = the matched filter; `product_id` = the L2 product |
| Each plume candidate | `obs.candidate` | `component` = k, `outline`, `origin`, `score`, `area_px`, `ime_kg`, `vet_p_value`, `run_id` |
| Each known source the scene covered | `obs.overpass` | `valid`, `invalid_reason`, `clear_fraction`, `candidate_id` when a candidate lies within r\_s, `wind_sample_id`, `conditions`; one row per (scene, source) |
| A confirmed plume's source | `obs.plume.source_id`; a new `obs.source` and `ops.watch_area` when none is near | Sketch 9; the founding plume is `obs.source.discovery_plume_id` |
| A source's fitted persistence | `obs.persistence_estimate` | Sketch 10: `p_on`, `mean_rate_kg_h`, `total_t` with its 90 % interval, `model_version_id` (kind persistence), `snapshot_id` |
| The detector θ and the matched filter | `lineage.model_version` | `registry_hash` = h\_model; the filter's `version` = h\_pre; read, never written, by this flow |

The chain's identity h\_chain combines the three hashes, so one recipe row names exactly one configuration of the scene task:

```{math}
h_\mathrm{chain} = \mathrm{SHA256}\big(h_\mathrm{pre} \,\Vert\, h_\mathrm{model} \,\Vert\, h_\mathrm{post} \,\Vert\, h(\kappa)\big)
```

The idempotency rule is a query, not a table: a scene is done for a recipe when a `lineage.run` of that recipe succeeded with the scene's L1 product among its `run_io` inputs. Promoting a new detector or changing τ gives a new h\_chain, so a new recipe row, so the scene runs again and both results are kept. Everything after a label (plumes, wind samples, emission estimates, attribution) is written by the review side, in Sketch 9.

(campaign-methane-monitoring-sketch-1-deployment-config)=
## Sketch 1: deployment config

The deployment config κ holds the chain's parameters and their defaults, the STAC source and the lookback window; its hash h(κ) goes on every record. *Where* to look is not configuration: it is the watchlist table `ops.watch_area`, which people edit in the app and the pipeline extends when a new source is confirmed (Sketch 2, Sketch 9). A watch area may override the default threshold τ and minimum plume size; the effective parameters for an area are the defaults with its overrides applied, and they go into that area's post chain and its hash.

In the block, Δt\_look is the lookback window in days, w\_mf the matched-filter column window in pixels, f\_min the minimum clear fraction for an overpass to count as valid, and r\_src the default radius around a source in metres.

```python
# conf.py
import dataclasses
import hashlib
from dataclasses import dataclass

from hydra_zen import builds, make_config, store, to_yaml

# Shapes: scalars only


# user
# κ_chain: the parameters the pre and post graphs are built from
@dataclass(frozen=True)
class EmitChain:
    mf_window: int = 32
    cloud_buffer_px: int = 3
    l2a_targets: tuple[str, ...] = ("cloud", "cirrus", "water")
    connectivity: int = 8
    # defaults for watch areas that do not set their own
    tau: float = 0.5
    min_plume_px: int = 15


# not pinned (hydra-zen)
ChainCfg = builds(EmitChain, populate_full_signature=True)

# not pinned (hydra-zen)
MonitorCfg = make_config(
    chain=ChainCfg(),
    stac_endpoint="https://cmr.earthdata.nasa.gov/stac/LPCLOUD",
    collection="EMITL1BRAD_001",
    lookback_days=7,
    # f_min: an overpass counts as valid when this much of the source is clear
    min_clear_fraction=0.7,
    # r_src: default radius of a new source, metres
    source_radius_m=200.0,
)
store(MonitorCfg, name="monitor")


# user
# h(κ) = SHA-256(yaml(κ)), resolved and sorted
def config_hash(cfg) -> str:
    # not pinned (hydra-zen)
    text = to_yaml(cfg, resolve=True, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()


# user
# κ_area = κ_chain with the area's overrides applied
def area_chain(chain: EmitChain, area) -> EmitChain:
    return dataclasses.replace(
        chain,
        tau=area.tau if area.tau is not None else chain.tau,
        min_plume_px=(
            area.min_plume_px if area.min_plume_px is not None else chain.min_plume_px
        ),
    )
```

Prefect owns the command line, so the flow composes κ with Hydra's compose API rather than `@hydra.main`. Changing a default (`chain.tau=0.55`) changes h(κ) and every area's post chain that uses the default; changing one area's τ in the app changes only that area's post chain.

The STAC endpoint and collection ID above are placeholders to confirm against NASA's catalogue before use.

(campaign-methane-monitoring-sketch-2-discover-scenes)=
## Sketch 2: discover scenes from STAC

Discovery starts by reading the watchlist: the `ops.watch_area` rows valid on the day, for EMIT. For each area it returns the EMIT items whose footprint intersects the area in the lookback window and that no succeeded run of the area's recipe has read. Both reads are queries on owned tables, so a new area drawn yesterday is watched today, and a retired one stops without a deploy.

In the block, N\_area is the number of watch areas valid on the day, N\_item the STAC items found for one area, N\_new ≤ N\_item those not yet processed under the area's recipe, and `recipe_id` is the `lineage.recipe` row for the area's h\_chain (Sketch 8 registers it).

```python
# discover.py
from datetime import date, timedelta

import pandas as pd
from geocatalog.sources import STACSource
from prefect import task

from geoapps.db import queries as db

# Shapes: N_area watch areas; N_item STAC items per area; N_new ≤ N_item new ones


@task(retries=3, retry_delay_seconds=60)
def watch_areas(engine, day: date) -> list:
    # proposed (geoapps.db)
    # {a ∈ ops.watch_area : day ∈ valid(a), 'EMIT' ∈ sensors(a)}
    # → N_area rows (id, name, kind, area, source_id, tau, min_plume_px, priority)
    with engine.connect() as conn:
        return db.monitoring.watch_areas(conn, day, sensor="EMIT")


@task(retries=3, retry_delay_seconds=300)
def discover(area, day: date, cfg, recipe_id, engine) -> list:
    # [day − Δt_look, day], closed
    interval = pd.Interval(
        pd.Timestamp(day - timedelta(days=cfg.lookback_days)),
        pd.Timestamp(day),
        closed="both",
    )
    # today (geocatalog)
    source = STACSource(cfg.stac_endpoint)
    # today (geocatalog)
    # → N_item SourceRow over the area's bounding box
    items = list(source.query(area.area.bounds, interval, collection=cfg.collection))
    # the footprint must cross the area itself, not just its bounding box
    items = [i for i in items if i.geometry.intersects(area.area)]
    # proposed (geoapps.db)
    # done(r) = {granule : ∃ succeeded run of recipe r with its L1 as an input}
    with engine.connect() as conn:
        done = db.monitoring.scenes_done(conn, recipe_id, [i.id for i in items])
    # → N_new SourceRow
    return [item for item in items if item.id not in done]
```

The L2A mask is a second collection with the same granule ID stem. The loader in Sketch 3 finds it by ID, so discovery queries only the radiance collection.

(campaign-methane-monitoring-sketch-3-load-a)=
## Sketch 3: load a scene into Icechunk

Loading writes chunk references to the provider's NetCDF into the `emit-l1b` repo, one commit per scene, and returns the snapshot ID that every later step reads from. No pixel bytes are copied, and a failed scene leaves no half-written commit.

In the block, N\_ref is the number of chunk references written for a scene, and `snap_l1b` is the returned snapshot ID. The reads at the end turn the snapshot into the carriers the chain takes: L as `GeoSwath["band row col"]` and the L2A flags as `GeoSwath["flag row col"]`.

```python
# load.py
import icechunk
from prefect import task
from virtualizarr import open_virtual_dataset
from virtualizarr.parsers import HDFParser

import geoproducts as gp

# Shapes: C = 285 bands; H × W = 1,280 × 1,242 swath pixels; F flag bands

# Virtual chunks must point inside this prefix, and Icechunk checks each
# source file's modification time, so a reprocessed granule fails loudly.
L1B_PREFIX = "https://data.lpdaac.earthdatacloud.nasa.gov/"


@task(retries=2, retry_delay_seconds=120)
def load_scene(item, l1b_repo: icechunk.Repository) -> str:
    # not pinned (icechunk)
    session = l1b_repo.writable_session("main")
    for asset_key in ("radiance", "mask"):
        # not pinned (virtualizarr)
        # N_ref chunk references; no pixel bytes read
        vds = open_virtual_dataset(
            item.assets[asset_key], parser=HDFParser(), registry=REGISTRY
        )
        # not pinned (virtualizarr)
        vds.vz.to_icechunk(session.store, group=f"{item.id}/{asset_key}")
    # not pinned (icechunk)
    # atomic: readers see the whole scene or nothing
    return session.commit(f"EMIT L1B {item.id}")


def read_scene(l1b_repo, snap_l1b: str, scene_id: str):
    # not pinned (icechunk)
    store = l1b_repo.readonly_session(snapshot_id=snap_l1b).store
    # proposed (geoproducts EMIT reader, radtrax#114)
    # (C, H, W) radiance, with wavelengths and the GLT in its attrs
    radiance = gp.emit.read_l1b(store, group=f"{scene_id}/radiance")
    # proposed (geoproducts EMIT reader, radtrax#114)
    # → (F, H, W) bit-packed flags
    l2a_mask = gp.emit.read_l2a_mask(store, group=f"{scene_id}/mask")
    return radiance, l2a_mask
```

The mask asset is shown inside the radiance item to keep the sketch short. In practice it comes from the L2A collection, found by the granule ID; both go into the same commit.

(campaign-methane-monitoring-sketch-4-pre-a)=
## Sketch 4: pre, a hashed pipekit graph

The pre chain turns radiance and flags into ΔX and Mq, and it is a pipekit `Graph` with no model inside, so it serialises to JSON and has a content hash h\_pre. The hash is computed once at import and is part of the idempotency key.

Calling an operator on an `Input` does not compute anything: it adds a node. `Graph(inputs, outputs)` wraps the nodes, and calling the graph with real carriers evaluates it in topological order. The quality mask Mq is the L2A flags OR-combined, then dilated `cloud_buffer_px` times by the 3 × 3 structuring element B, so that plume pixels stay off cloud edges.

```python
# chains.py (part 1)
import geoops as gz
import pipekit_ops as pk
from radtrax import geo as rg

# Shapes: C = 285 bands; H × W swath pixels; F flag bands


def emit_pre(chain) -> pk.Graph:
    # today (pipekit-ops)
    radiance = pk.Input("radiance")
    # today (pipekit-ops)
    l2a_mask = pk.Input("l2a_mask")

    # today (geoops)
    # Mq⁰ = cloud ∨ cirrus ∨ water
    # (F, H, W) → (H, W) bool
    flagged = gz.EMITL2AMask(targets=chain.l2a_targets)(l2a_mask)
    # today (geoops)
    # Mq = Mq⁰ ⊕ B ⊕ … ⊕ B, cloud_buffer_px dilations by B
    # (H, W) → (H, W) bool
    quality_mask = gz.DilateMask(iterations=chain.cloud_buffer_px)(flagged)
    # not pinned (radtrax)
    # ΔX = tᵀΣ⁻¹(L − μ) / tᵀΣ⁻¹t, μ and Σ over the scene's valid pixels
    # (C, H, W) → (H, W) ppm·m
    enhancement = rg.ColumnEnhancement(gas="CH4", window=chain.mf_window)(radiance)

    # today (pipekit-ops)
    return pk.Graph(
        inputs={"radiance": radiance, "l2a_mask": l2a_mask},
        outputs={"enhancement": enhancement, "quality_mask": quality_mask},
    )
```

The hash and its guard sit next to the chain. The guard is a test in the chain's own repo: if an operator keeps an array or a closure in its state, the round trip fails and the hash would not mean what the record claims.

```python
# chains.py (part 2)
PRE = emit_pre(CFG.chain)
# today (pipekit-ops)
# h_pre = SHA-256(json(state of p_pre))
H_PRE = pk.pipeline_hash(PRE)


# tests/test_chains.py
def test_pre_round_trips():
    # today (pipekit-ops)
    rebuilt = pk.loads(pk.dumps(PRE))
    # today (pipekit-ops)
    assert pk.pipeline_hash(rebuilt) == H_PRE
```

μ and Σ are estimated from the scene itself at call time, so they are outputs of the computation, not state of the operator. That is what lets `ColumnEnhancement` hash: its state is `gas` and `window` only.

(campaign-methane-monitoring-sketch-5-apply-the)=
## Sketch 5: apply the detector from the registry

The detector is resolved once per flow run from `lineage.model_version`, loaded by hash from the registry, and checked against that hash before it is used. Two owners meet here: Postgres says which model is in production, the registry holds its bytes. `PostgresModelRegistry` joins them behind the pipekit `ModelRegistry` protocol, so the flow calls `resolve_tag("production")` and never knows there are two stores. Pinning the hash at the start of the run means a promotion at 06:30 cannot change models halfway through a morning.

The registry stores the model as two files: the operator's JSON state s and the weight bytes w. Its address is h\_model, below, and `load_weights` recomputes it from the stored files and raises `HashMismatchError` when they differ. A JAX model cannot be rebuilt from JSON (its state holds a function), so the flow builds a skeleton of the same architecture and pours the verified weights into it.

```{math}
h_\mathrm{model} = \mathrm{SHA256}\big(\mathrm{json}(s) \,\Vert\, \mathtt{0x00} \,\Vert\, w\big)
```

In the block, x ∈ ℝ^{2×H×W} is the detector's input: ΔX and the radiance at one CH₄ band near 2,300 nm, stacked.

```python
# model.py
import jax
import pipekit_experiment as pe
from pipekit_jax import JaxModelOp

from geoapps.db.bridges import PostgresModelRegistry
from plumenet import PlumeUNet

# Shapes: H × W swath pixels; 2 input channels

# proposed (geoapps.db.bridges)
# store, load, load_weights → the blob registry (bytes, verified by h_model)
# tag, resolve_tag → lineage.model_version.status (promotion, audited)
REGISTRY = PostgresModelRegistry(
    # today* (pipekit-experiment)
    blobs=pe.S3ModelRegistry("az://ch4-registry/emit-detector"),
    engine=ENGINE,
    kind="detector",
    name="emit-unet",
)


def resolve_model(tag: str) -> str:
    # proposed (geoapps.db.bridges)
    # SELECT registry_hash FROM lineage.model_version
    #  WHERE kind = 'detector' AND name = 'emit-unet' AND status = 'production'
    return REGISTRY.resolve_tag(tag)


def load_detector(h_model: str) -> JaxModelOp:
    # user
    # f_θ with random θ: the architecture only
    unet = PlumeUNet(in_channels=2, depth=4, key=jax.random.key(0))
    # today (pipekit-jax)
    skeleton = JaxModelOp(unet)
    # today (pipekit-jax)
    # θ ← w, after sha256(json(s) ‖ 0x00 ‖ w) = h_model is checked
    return skeleton.from_registry(REGISTRY, h_model)


def apply_detector(detector, enhancement, radiance):
    # user
    # x = [ΔX ; L_2300]
    # (H, W), (C, H, W) → (2, H, W)
    features = stack_features(enhancement, radiance, band_nm=2300.0)
    # today (pipekit-jax)
    # p = σ(f_θ(x))
    # (2, H, W) → (H, W)
    return detector(features)
```

The detector is fully convolutional, so it runs on the whole swath. If memory limits that, geopatcher splits the scene into overlapping chips, runs the same operator on each and stitches the probabilities back; the registry hash does not change.

On the training side, each owner gets its one write: the registry the bytes, MLflow the training run, Postgres the model version and, later, its promotion. The `LineageTracker` and `MLflowTracker` both receive the run through one wrapper, so the training loop logs once.

```python
# proposed (geoapps.db.bridges; MLflowTracker in pipekit-experiment)
# one run, two owners: lineage.run for the record, MLflow for the curves
tracker = Fanout(
    [
        LineageTracker(ENGINE, packages=["jax", "pipekit-train"]),
        MLflowTracker("plume-detector"),
    ]
)
run = tracker.start_run("train/emit-unet", config=train_cfg)

# today (pipekit-jax)
trained = JaxModelOp(trained_unet)
# today (pipekit-experiment)
# h_model = SHA-256(json(s) ‖ 0x00 ‖ w); the bytes' only owner
h_model = REGISTRY.store(trained, weights=trained.serialize_weights())
# user
# lineage.model_version: status 'candidate', registry_hash = h_model,
# trained_by_run_id, data_snapshot_id, label_snapshot_id
db.insert_model_version(
    kind="detector",
    name="emit-unet",
    version="2026.12",
    registry_hash=h_model,
    trained_by_run_id=run.id,
    data_snapshot_id=patch_snapshot_id,
    label_snapshot_id=label_snapshot_id,
)

# later, by a person after review:
# proposed (geoapps.db.bridges)
# UPDATE lineage.model_version SET status = 'production'; audit records who and when
REGISTRY.tag(h_model, "production", force=True)
```

(campaign-methane-monitoring-sketch-6-post-segment)=
## Sketch 6: post, segment, vet and quantify

The post chain turns p, ΔX and Mq into K vetted plumes with IME and shape statistics, and like pre it holds no model, so it has a content hash h\_post. Because τ and the minimum plume size are parameters of its operators, h\_post differs per watch area, and changing τ for one area re-runs that area only.

In the block, ŷ⁰ = 𝟙\[p > τ\] is the raw mask before quality masking, Λ ∈ {0, 1, …, K}^{H×W} the label image (0 = background), and p̂\_k the vetting p-value of plume k: small p̂\_k means the spectrum inside the plume matches CH₄ absorption better than the background does. Region properties give each plume's pixel area and major-axis length, used as ℓ\_k in the flux.

```python
# chains.py (part 3)
import geoops as gz
import pipekit_ops as pk
from plumax import geo as pg
from radtrax import geo as rg

# Shapes: C = 285 bands; H × W swath pixels; K candidate plumes


def emit_post(chain) -> pk.Graph:
    # today (pipekit-ops)
    probability = pk.Input("probability")
    # today (pipekit-ops)
    enhancement = pk.Input("enhancement")
    # today (pipekit-ops)
    quality_mask = pk.Input("quality_mask")
    # today (pipekit-ops)
    radiance = pk.Input("radiance")

    # today (geoops)
    # ŷ⁰ = 𝟙[p > τ]
    # (H, W) → (H, W) bool
    raw_mask = gz.Threshold(threshold=chain.tau)(probability)
    # today (geoops)
    # ŷ = ŷ⁰ ∧ ¬Mq
    # (H, W), (H, W) → (H, W) bool
    plume_mask = gz.ApplyMask(fill_value=0)(raw_mask, quality_mask)
    # today (geoops)
    # drop components with fewer than n_min pixels
    # (H, W) → (H, W) bool
    plume_mask = gz.RemoveSmallObjects(min_area_px=chain.min_plume_px)(plume_mask)
    # today (geoops)
    # Λᵢ = k when pixel i is in the k-th 8-connected component of ŷ
    # (H, W) → (H, W) int
    labels = gz.LabelConnectedComponents(connectivity=chain.connectivity)(plume_mask)
    # today* (plumax)
    # p̂_k from the CH₄ transmittance fit inside plume k vs. its background
    # (H, W), (C, H, W), (H, W) → (H, W) int, (K,)
    vetted, vet_p = pg.PlumeVetting(window="CH4")(labels, radiance, enhancement)
    # not pinned (plumax)
    # IME_k = ∑ᵢ ΔXᵢ Aᵢ ŷᵢ,ₖ, ΔX converted to kg/m²
    # (H, W) int, (H, W) → (K,) kg
    ime = pg.IMEEstimate()(vetted, enhancement)
    # today (geoops)
    # area_k in pixels; ℓ_k = major-axis length in metres
    # (H, W) int → K rows
    shape = gz.RegionProps(
        properties=("label", "area", "major_axis_length", "centroid"),
        scale_to_crs=True,
    )(vetted)

    # today (pipekit-ops)
    return pk.Graph(
        inputs={
            "probability": probability,
            "enhancement": enhancement,
            "quality_mask": quality_mask,
            "radiance": radiance,
        },
        outputs={"labels": vetted, "vet_p": vet_p, "ime": ime, "shape": shape},
    )


# one post chain per watch area, from its effective parameters (Sketch 1)
def post_for(area) -> pk.Graph:
    return emit_post(conf.area_chain(CFG.chain, area))


def h_post_for(area) -> str:
    # today (pipekit-ops)
    # h_post(a) = SHA-256(json(state of p_post(a)))
    return pk.pipeline_hash(post_for(area))
```

The flux Q̂\_k is not part of the graph, because it needs the wind at the scene's time and place, and because the schema only takes an emission estimate for a confirmed `obs.plume`. The review side computes it once a person confirms the candidate; see the last sketch.

`ApplyMask` is marked `today*`: geoops ships it with a `mask` argument that takes an operator, and taking the mask as a second graph input is the sketched form. Georeferencing the labels to map coordinates (`gz.Georeference(glt=...)`) also stays outside the graph, since the GLT is per-scene data and would make the state unhashable.

(campaign-methane-monitoring-sketch-7-record-products)=
## Sketch 7: record products to storage and Postgres

Recording writes each value to its owner, bytes first and rows last, so a row never points at something that does not exist yet. The arrays go to the `emit-products` Icechunk repo as one commit, a quick-look COG to `ch4-cogs`, one L2 item to pgSTAC, and the rows into `lineage` and `obs` in one transaction. There is no separate run-record file: the chain is in `lineage.recipe`, the model in `lineage.model_version`, the code versions in `lineage.run.host`, and the snapshots in `lineage.snapshot`.

The rows follow the dependency order of the schema: snapshots before the products that name them, products before the scene and the run's inputs and outputs, the retrieval before its candidates. Each insert is an upsert on the table's natural key, so a retried task writes nothing twice.

| Table | Natural key the upsert uses |
| --- | --- |
| `lineage.snapshot` | (`repo`, `snapshot_id`) |
| `lineage.product` | (`catalog`, `stac_collection`, `stac_item_id`) |
| `lineage.run_io` | (`run_id`, `product_id`, `role`) |
| `obs.scene` | (`sensor_id`, `granule_id`) |
| `obs.retrieval` | (`scene_id`, `model_version_id`) |
| `obs.candidate` | (`retrieval_id`, `model_version_id`, `component`) |

In the block, O\_k is the outline of candidate k as a polygon in EPSG:4326, o\_k its origin (the pixel of highest ΔX inside it, georeferenced), and s\_k = maxᵢ pᵢ over its pixels, the score the schema stores. The scene's L2 arrays become one item in our pgSTAC with three assets (ΔX, p, Λ), since no provider holds them.

```python
# record.py
import geoops as gz

import db
from store import L1B_REPO_URL, PRODUCTS_REPO, PRODUCTS_REPO_URL, write_icechunk

# Shapes: H × W swath pixels; K candidates


def record_scene(tx, run, item, ids, snap_l1b, pre_out, probability, post_out):
    # ids: recipe_id, mf_version_id, detector_version_id, h_model, h_chain

    # ── bytes, to their owners ──
    # proposed (geoops.io WriteIcechunk)
    # owner: Icechunk emit-products; one commit with ΔX, Mq, p and Λ
    snap_products = write_icechunk(
        PRODUCTS_REPO,
        group=item.id,
        arrays={
            "enhancement": pre_out["enhancement"],
            "quality_mask": pre_out["quality_mask"],
            "probability": probability,
            "labels": post_out["labels"],
        },
    )
    # today* (geoops)
    # GLT → map grid; (H, W) swath → (H′, W′) EPSG:4326 grid
    enhancement_map = gz.Georeference(glt=item_glt(item))(pre_out["enhancement"])
    # today* (geoops)
    # owner: blob ch4-cogs; regenerable, so no row points at it
    gz.WriteCOG(f"az://ch4-cogs/emit/{item.id}/enhancement.tif")(enhancement_map)
    # not pinned (pypgstac)
    # owner: our pgSTAC; one item, three assets
    l2_item_id = db.upsert_stac_item(
        collection="ch4-emit-l2",
        item_id=f"{item.id}-l2",
        geometry=item.geometry,
        assets={
            k: f"{PRODUCTS_REPO_URL}#{item.id}/{k}"
            for k in ("enhancement", "probability", "labels")
        },
    )

    # ── lineage: IDs of the bytes above ──
    # user
    l1b_snap_id = db.upsert_snapshot(tx, L1B_REPO_URL, snap_l1b, run.id)
    out_snap_id = db.upsert_snapshot(tx, PRODUCTS_REPO_URL, snap_products, run.id)
    l1_product = db.upsert_product(
        tx,
        kind="radiance",
        level="L1",
        catalog=CFG.stac_endpoint,
        stac_collection=CFG.collection,
        stac_item_id=item.id,
        dataset_id="EMIT-L1B",
        provider_item_id=item.id,
        href=item.assets["radiance"],
        footprint=item.geometry,
        snapshot_id=l1b_snap_id,
    )
    l2_product = db.upsert_product(
        tx,
        kind="enhancement",
        level="L2",
        catalog="pgstac",
        stac_collection="ch4-emit-l2",
        stac_item_id=l2_item_id,
        href=f"{PRODUCTS_REPO_URL}#{item.id}",
        run_id=run.id,
        snapshot_id=out_snap_id,
        footprint=item.geometry,
    )
    db.add_run_io(tx, run.id, inputs=[l1_product], outputs=[l2_product])

    # ── obs: what was observed ──
    # user
    scene_id = db.upsert_scene(
        tx,
        sensor_id="EMIT",
        granule_id=item.id,
        product_id=l1_product,
        acquired_at=item.interval.left,
        footprint=item.geometry,
        cloud_fraction=float(pre_out["quality_mask"].mean()),
    )
    retrieval_id = db.upsert_retrieval(
        tx,
        scene_id=scene_id,
        model_version_id=ids.mf_version_id,
        product_id=l2_product,
        units="ppm m",
        run_id=run.id,
    )
    # today* (geoops)
    # Λ → {O_k}: one polygon per label, georeferenced
    # (H, W) int → K polygons, EPSG:4326
    outlines = gz.Vectorize()(gz.Georeference(glt=item_glt(item))(post_out["labels"]))
    # user
    # s_k = maxᵢ pᵢ over the pixels of candidate k
    # → (K,)
    scores = max_per_label(probability, post_out["labels"])
    candidate_rows = []
    for k in range(len(outlines)):
        # upsert on (retrieval_id, model_version_id, component)
        candidate_id = db.upsert_candidate(
            tx,
            retrieval_id=retrieval_id,
            model_version_id=ids.detector_version_id,
            component=k + 1,
            outline=outlines[k],
            origin=origin_point(pre_out["enhancement"], post_out["labels"], k),
            score=float(scores[k]),
            area_px=int(post_out["shape"][k]["area"]),
            ime_kg=float(post_out["ime"][k]),
            vet_p_value=float(post_out["vet_p"][k]),
            run_id=run.id,
        )
        candidate_rows.append((candidate_id, outlines[k]))
    return scene_id, retrieval_id, candidate_rows
```

`tx` is one database transaction, opened by the flow around this call. The flow marks the `lineage.run` row `succeeded` in that same transaction, after every insert above. If anything fails before it, the transaction rolls back, the run is marked `failed` with its error, and the next morning's discovery picks the scene up again; an Icechunk commit it may have made is harmless, since no row points at it.

`vet_p` is the vetting p-value p̂\_k per candidate; the post graph's `PlumeVetting` node is assumed to expose it as an output beside the labels. IME\_k and p̂\_k go on the candidate row for triage, and Sketch 9 recomputes IME from the confirmed mask, which may differ from the detector's.

(campaign-methane-monitoring-overpasses-recording-the-misses)=
### Overpasses: recording the misses

After the candidates, the same transaction records an overpass for every known source whose location the scene covers, whether or not a candidate was found there. The persistence model (Sketch 10) needs each valid overpass and its conditions; a source seen clear ten times with no plume is ten measurements, not silence.

In the block, S\_scene is the set of active sources inside the scene's footprint, r\_s the radius of source s, f\_clear the fraction of pixels within r\_s of the source that the quality mask Mq leaves clear, f\_min the threshold from Sketch 1, and an overpass is valid when the source is in swath and f\_clear ≥ f\_min. The detection is not decided here: it is a candidate within r\_s that a person later confirms.

```python
# record.py (continued)
# Shapes: H × W swath pixels; |S_scene| sources in the footprint


def record_overpasses(
    tx, run, item, scene_id, retrieval_id, quality_mask, candidate_rows, cfg
) -> int:
    # proposed (geoapps.db)
    # S_scene = {s ∈ obs.source : active, location(s) ∈ footprint(scene)}
    sources = db.monitoring.sources_in_footprint(
        tx, item.geometry, at=item.interval.left
    )
    for source in sources:
        # user
        # f_clear = 1 − mean(Mq) over pixels within r_s of the source; None if out of swath
        # (H, W) bool → ()
        f_clear = clear_fraction(
            quality_mask, item_glt(item), source.location, source.radius_m
        )
        # valid = in swath ∧ f_clear ≥ f_min
        valid = f_clear is not None and f_clear >= cfg.min_clear_fraction
        # user
        # (u, v) at 10 m from ERA5 at (t_s, source): a miss needs its wind too
        wind = era5_at(source.location, item.interval.left, height_m=10)
        # proposed (geoapps.db)
        wind_sample_id = db.monitoring.insert_wind_sample(
            tx,
            scene_id=scene_id,
            source_id=source.id,
            dataset_id="ERA5-SL",
            location=source.location,
            at=item.interval.left,
            run_id=run.id,
            method="bilinear",
            **wind,
        )
        # user
        # the candidate whose outline lies within r_s of the source, if any
        candidate_id = nearest_candidate(
            candidate_rows, source.location, source.radius_m
        )
        # proposed (geoapps.db)
        # upsert on (scene_id, source_id)
        db.monitoring.upsert_overpass(
            tx,
            scene_id=scene_id,
            source_id=source.id,
            retrieval_id=retrieval_id,
            at=item.interval.left,
            valid=valid,
            invalid_reason=None
            if valid
            else ("outside_swath" if f_clear is None else "cloud"),
            clear_fraction=f_clear,
            candidate_id=candidate_id,
            wind_sample_id=wind_sample_id,
            conditions=scene_conditions(item, source.location),  # SZA, VZA, albedo
            run_id=run.id,
        )
    return len(sources)
```

An overpass depends on the scene, the source and the quality mask, not on a watch area's threshold, so a scene processed under two overlapping areas writes each overpass once; the second run's upsert leaves it as it was.

(campaign-methane-monitoring-sketch-8-the-prefect)=
## Sketch 8: the Prefect daily flow

Prefect decides when each scene runs, retries what fails, and caps concurrency; the chain itself is the pipekit graphs, called inside one task per scene. The flow reads which detector is in production and computes every hash once, at the start, so the whole morning runs under one key.

The flow opens one parent `lineage.run` for the morning through `LineageTracker`; each scene task opens a child run, does the five steps in order (load, pre, apply, post, record), and closes it as `succeeded` or `failed`. Prefect owns retries, concurrency and logs, and nothing else: there is no Prefect cache key, because whether a scene is done is the `run_io` query in Sketch 2, and Prefect's result caching would be a second answer to the same question, kept in a second store.

```python
# flow.py
import dataclasses
import hashlib
from datetime import date

import pipekit_ops as pk
from prefect import flow, task
from prefect.concurrency.sync import concurrency
from prefect.runtime import flow_run, task_run

from geoapps.db import queries as db
from geoapps.db.bridges import LineageTracker
from geoapps.db.engine import make_engine, transaction

import chains
import conf
import model
from discover import discover, watch_areas
from load import load_scene, read_scene
from record import record_overpasses, record_scene
from store import L1B_REPO

# Shapes: C = 285 bands; H × W swath pixels; K candidates; |S_scene| sources

ENGINE = make_engine(DATABASE_URL)
# proposed (geoapps.db.bridges)
# owner of lineage.run: start_run inserts, end_run closes; host = provenance()
TRACKER = LineageTracker(
    ENGINE, packages=["geotoolz-ops", "pipekit-ops", "radtrax", "plumax", "jax"]
)


# not pinned (prefect)
# no cache_key_fn: "done" is owned by the run_io query, not by Prefect
@task(retries=2, retry_delay_seconds=300)
def process_scene(item, post, ids, detector, cfg, parent_run) -> int:
    # proposed (geoapps.db.bridges)
    run = TRACKER.start_run(
        name=item.id,
        config={
            "recipe_id": ids.recipe_id,
            "parent_id": parent_run.id,
            "external_id": str(task_run.id),
        },
    )
    try:
        # not pinned (prefect)
        with concurrency("emit-scenes", occupy=1):
            # 1. load: L1B refs → Icechunk; → snapshot ID
            snap_l1b = load_scene.fn(item, L1B_REPO)
            # L: (C, H, W); flags: (F, H, W)
            radiance, l2a_mask = read_scene(L1B_REPO, snap_l1b, item.id)

            # today (pipekit-ops)
            # 2. pre: (ΔX, Mq) = p_pre(L, flags)
            # → (H, W), (H, W)
            pre_out = chains.PRE(radiance=radiance, l2a_mask=l2a_mask)

            # 3. apply: p = σ(f_θ([ΔX ; L_2300]))
            # → (H, W)
            probability = model.apply_detector(
                detector, pre_out["enhancement"], radiance
            )

            # today (pipekit-ops)
            # 4. post: (Λ, p̂, IME, shape) = p_post(p, ΔX, Mq, L), this area's chain
            # → (H, W), (K,), (K,), K rows
            post_out = post(
                probability=probability,
                enhancement=pre_out["enhancement"],
                quality_mask=pre_out["quality_mask"],
                radiance=radiance,
            )

        # 5. record: bytes to their owners, then rows, then overpasses, one transaction
        with transaction(ENGINE, actor="ch4-emit-daily") as tx:
            scene_id, retrieval_id, candidate_rows = record_scene(
                tx, run, item, ids, snap_l1b, pre_out, probability, post_out
            )
            # every known source in the footprint, hit or miss
            record_overpasses(
                tx,
                run,
                item,
                scene_id,
                retrieval_id,
                pre_out["quality_mask"],
                candidate_rows,
                cfg,
            )
            # proposed (geoapps.db.bridges)
            TRACKER.end_run(run, "succeeded", conn=tx)
        return len(candidate_rows)
    except Exception as error:
        # proposed (geoapps.db.bridges)
        TRACKER.end_run(run, "failed", error=repr(error))
        raise


# not pinned (prefect)
@flow(name="ch4-emit-daily", log_prints=True)
def daily(day: date | None = None, overrides: list[str] | None = None):
    day = day or date.today()
    # not pinned (hydra-zen)
    # owner of κ: the hydra-zen store in conf.py
    cfg = conf.compose("monitor", overrides or [])
    h_config = conf.config_hash(cfg)

    # owner of promotion: lineage.model_version, read ONCE per morning
    h_model = model.resolve_model("production")
    detector = model.load_detector(h_model)
    with ENGINE.connect() as conn:
        # proposed (geoapps.db)
        detector_version_id = db.lineage.model_version_id(conn, registry_hash=h_model)
        # proposed (geoapps.db)
        mf_version_id = db.lineage.model_version_id(
            conn, kind="retrieval", name="emit-mf", version=chains.H_PRE
        )

    # owner of the watchlist: ops.watch_area, read ONCE per morning
    for area in watch_areas(ENGINE, day):
        # κ_area: the defaults with this area's overrides
        area_chain = conf.area_chain(cfg.chain, area)
        post = chains.emit_post(area_chain)
        # today (pipekit-ops)
        h_post = pk.pipeline_hash(post)
        # h_chain = SHA-256(h_pre ‖ h_model ‖ h_post ‖ h(κ))
        h_chain = hashlib.sha256(
            (chains.H_PRE + h_model + h_post + h_config).encode()
        ).hexdigest()
        with transaction(ENGINE, actor="ch4-emit-daily") as tx:
            # proposed (geoapps.db) — lineage.recipe, upserted on content_hash
            recipe_id = db.lineage.upsert_recipe(
                tx,
                name=f"emit-monitoring/{area.id}",
                version=day.isoformat(),
                content_hash=h_chain,
                definition={
                    # today (pipekit-ops)
                    "pre": pk.dumps(chains.PRE),
                    # today (pipekit-ops)
                    "post": pk.dumps(post),
                    "detector": h_model,
                },
                params={
                    "watch_area_id": str(area.id),
                    **dataclasses.asdict(area_chain),
                },
            )
        ids = db.Ids(recipe_id, mf_version_id, detector_version_id, h_model, h_chain)
        # proposed (geoapps.db.bridges)
        # the morning's parent run for this area; external_id = Prefect flow run
        parent_run = TRACKER.start_run(
            name=f"{area.name}/{day}",
            config={"recipe_id": recipe_id, "external_id": str(flow_run.id)},
        )
        items = discover(area, day, cfg, recipe_id, ENGINE)
        # not pinned (prefect)
        # one failed scene is a failed child run, never a failed morning
        states = process_scene.map(
            items, post, ids, detector, cfg, parent_run, return_state=True
        )
        # proposed (geoapps.db.bridges)
        TRACKER.end_run(parent_run, summarise(states))


if __name__ == "__main__":
    # not pinned (prefect)
    daily.deploy(
        name="daily",
        work_pool_name="gpu-pool",
        cron="0 6 * * *",
        timezone="UTC",
    )
```

(campaign-methane-monitoring-what-a-rerun-does)=
### What a rerun does

Each change on the left changes exactly one hash, so only the work that depends on it runs again. Old rows stay in Postgres with their old hashes, which is what makes "what did we say on 14 Oct" answerable.

| Change | What moves | What runs again | Old results |
| --- | --- | --- | --- |
| Same day, run twice | nothing | nothing | unchanged |
| A late granule appears | a new scene ID | that scene only | unchanged |
| A new detector promoted to production | h\_model → new recipe rows | every scene in the lookback window | kept: old candidates name the old detector version |
| τ changed for one watch area | that area's h\_post → new recipe row | that area's scenes | kept |
| A watch area added in the app | a new area, a new recipe row | its scenes in the lookback window | unchanged |
| A new source confirmed (Sketch 9) | a new 'source' watch area | its scenes from the next morning; past overpasses by backfill | unchanged |
| Matched-filter window changed | h\_pre → new recipes for every area | every scene | kept: old retrievals name the old filter version |
| geoops upgraded, no config change | nothing | nothing | unchanged; versions differ in `lineage.run.host` |
| Provider reprocesses a granule | the L1B check fails | that scene fails, as a `failed` run | kept; evidence was materialised |

Backfill is the same flow over a date range, `for d in days: daily(day=d)`. The `run_io` query in Sketch 2 makes it do only the missing work.

The whole scene is one task and one child run, so a τ change also re-runs the matched filter. If that becomes expensive, split the task into pre, apply and post, each its own recipe and run with `run_io` between them; a τ change then re-runs post only, reading ΔX back from the products repo.

(campaign-methane-monitoring-sketch-9-after-review)=
## Sketch 9: after review, plume and flux

A confirmed label turns a candidate into an `obs.plume`, and only then are the wind and the emission rate computed. This keeps the schema's rule that what we report has passed a person, and it means flux is never estimated for false positives.

A small Prefect flow runs every hour over labels with `decision = 'plume'` whose candidate has no plume yet. It is its own recipe, `emit-quantify`, so its runs and outputs sit in `lineage` like the daily flow's.

A confirmed plume also belongs to a source. The flow attaches it to the nearest active source whose radius contains its origin; if there is none, the plume founds a new source, is recorded as its discovery plume, and the source gets a watch area so the daily flow looks at it from the next morning. A new source also needs its past: the overpass backfill reruns `record_overpasses` over the scenes already in `obs.scene` whose footprint covers it, reading their quality masks from the products repo, so its persistence starts with every overpass since the archive began, not only those after it was found.

The flux uses the effective wind. U₁₀ is the 10 m wind speed from ERA5 at the overpass time and the plume's origin, α and β are the calibration coefficients for EMIT's 60 m pixels, and ℓ\_k is the plume length taken from the confirmed mask:

```{math}
U_\mathrm{eff} = \alpha \, U_{10} + \beta, \qquad \hat{Q}_k = \frac{U_\mathrm{eff} \, \mathrm{IME}_k}{\ell_k}
```

```python
# quantify.py
import math

from plumax import geo as pg
from prefect import flow

from geoapps.db import queries as db
from geoapps.db.bridges import LineageTracker
from geoapps.db.engine import transaction

import wind
from backfill import backfill_overpasses
from store import PRODUCTS_REPO

# Shapes: H × W swath pixels; one plume at a time


# not pinned (prefect)
@flow(name="ch4-emit-quantify")
def quantify(engine, cfg):
    # proposed (geoapps.db.bridges)
    tracker = LineageTracker(engine, packages=["plumax", "geotoolz-ops"])
    run = tracker.start_run("emit-quantify", {"recipe_id": QUANTIFY_RECIPE_ID})
    # proposed (geoapps.db)
    with engine.connect() as conn:
        pending = db.monitoring.confirmed_without_plume(conn)
    new_sources = []
    for row in pending:
        with transaction(engine, actor="emit-quantify") as tx:
            # user
            # the confirmed mask on the swath grid, and ΔX from the products repo
            # → (H, W) bool, (H, W) ppm·m
            mask, enhancement = read_confirmed(PRODUCTS_REPO, row)
            # proposed (geoapps.db): provenance 'detected', status 'confirmed'
            plume_id = db.monitoring.insert_plume(
                tx,
                public_id=next_public_id(row),
                scene_id=row.scene_id,
                candidate_id=row.candidate_id,
                mask=row.mask,
                origin=row.origin,
                status="confirmed",
                length_m=plume_length_m(row.mask),
            )
            # proposed (geoapps.db)
            # s = argmin_{s active} d(o_k, s) with d ≤ r_s; else a new source
            source_id, founded = db.monitoring.attach_or_found_source(
                tx, plume_id, row.origin, radius_m=cfg.source_radius_m
            )
            if founded:
                # proposed (geoapps.db)
                # discovery_plume_id = this plume; a 'source' watch area from tomorrow
                db.monitoring.add_source_watch_area(
                    tx, source_id, radius_m=cfg.source_radius_m
                )
                new_sources.append(source_id)
            # user
            # (u, v) at 10 m from ERA5 at (t_s, o_k), bilinear in space
            sample = wind.era5_at(row.origin, row.acquired_at, height_m=10)
            # proposed (geoapps.db)
            wind_sample_id = db.monitoring.insert_wind_sample(
                tx,
                scene_id=row.scene_id,
                plume_id=plume_id,
                source_id=source_id,
                dataset_id="ERA5-SL",
                run_id=run.id,
                method="bilinear",
                **sample,
            )
            # not pinned (plumax)
            # IME_k = ∑ᵢ ΔXᵢ Aᵢ ŷᵢ,ₖ
            # → () kg
            ime = pg.IMEEstimate()(mask, enhancement)
            # U₁₀ = √(u² + v²);  U_eff = α U₁₀ + β
            # → () m/s
            u_eff = ALPHA * math.hypot(sample["u_m_s"], sample["v_m_s"]) + BETA
            # Q̂_k = U_eff IME_k / ℓ_k, in kg/h
            # → ()
            q_kg_h = 3600.0 * u_eff * ime / plume_length_m(row.mask)
            # proposed (geoapps.db)
            db.monitoring.insert_emission_estimate(
                tx,
                plume_id=plume_id,
                method="ime",
                model_version_id=db.lineage.model_version_id(
                    tx, kind="quantifier", name="emit-ime", version=QUANTIFY_VERSION
                ),
                q_kg_h=q_kg_h,
                wind_sample_id=wind_sample_id,
                u_eff_m_s=u_eff,
                is_reported=True,
            )
    # a new source's past overpasses, from scenes already processed
    for source_id in new_sources:
        backfill_overpasses(engine, source_id, cfg)
    # proposed (geoapps.db.bridges)
    tracker.end_run(run, "succeeded")
```

The interval `q_lo_kg_h`, `q_hi_kg_h` is left out here; it comes from the wind spread across datasets and the IME noise, as the schema's `wind_sample` comment describes. Attribution and notification follow from the plume and are outside this page.

(campaign-methane-monitoring-sketch-10-persistence-weekly)=
## Sketch 10: persistence, weekly

Once a week, a flow fits the persistence model to every active source's record of overpasses and writes one `obs.persistence_estimate` per source and period. It is the step that turns plumes into what a monitoring service reports and prioritises: how often a source emits, how much over a year, and whether a claimed repair shows up in later overpasses.

The model follows the persistency paper proposal ([](#plumax-persistency)): a single on–off source (K = 1) seen through each sensor's observation operator, fitted as a continuous-time hidden Markov model. For overpass k of a source, t\_k is its time, v\_k ∈ {0, 1} whether it was valid, d\_k ∈ {0, 1} whether a confirmed plume was detected, Q̂\_k the reported rate when d\_k = 1, and u\_k the scene conditions (wind, clear fraction, albedo). The source switches on at rate a and off at rate b; α is the sensor's false-positive rate and p\_d(Q, u) its probability of detection. A valid overpass detects with probability

```{math}
\mathbb{P}(d_k = 1 \mid \text{state}) = \alpha + (1 - \alpha)\, p_d(Q_\mathrm{tot}, \mathbf{u}_k)
```

and the likelihood propagates the state probabilities φ between overpasses with the generator G, weighted by each overpass's observation term e\_k (invalid overpasses contribute nothing):

```{math}
\boldsymbol{\phi}_k \propto \boldsymbol{\phi}_{k-1}\, e^{\mathbf{G}\,\Delta t_k}\, \mathrm{diag}(\mathbf{e}_k), \qquad \log p(\mathbf{d}, \hat{\mathbf{Q}}) = \sum_k \log c_k
```

where c\_k is the normaliser at step k. With K = 1 the duty cycle is π\_on = a / (a + b), and the total over a period of length T is E\_T = T · 𝔼\[Q\_tot\], the daytime total unless a diurnal profile is supplied. The likelihood conditions on the source's discovery plume, because the source is only watched because it was detected once.

In the block, N\_src is the number of active sources, n\_k the overpasses in a source's window, and S the number of posterior samples.

```python
# persistence.py
from datetime import date, timedelta

from prefect import flow, task

from geoapps.db import queries as db
from geoapps.db.bridges import LineageTracker
from geoapps.db.engine import transaction

from store import PERSISTENCE_REPO, write_icechunk

# Shapes: N_src sources; n_k overpasses per source; S = 2,000 posterior samples


@task(retries=1)
def fit_source(engine, source, start: date, end: date, model, run) -> None:
    with engine.connect() as conn:
        # proposed (geoapps.db)
        # (t_k, v_k, d_k, Q̂_k, σ_k, u_k, sensor_k) for k = 1..n_k, from
        # obs.overpass ⋈ obs.plume (d_k) ⋈ obs.emission_estimate (Q̂_k) ⋈ obs.wind_sample (u_k)
        record = db.persistence.overpass_record(conn, source.id, start, end)
    # not pinned (pyrox-xtreme)
    # φ_k ∝ φ_{k−1} exp(G Δt_k) diag(e_k);  log p = ∑_k log c_k;  NUTS over (a, b, rates)
    # → S samples of (a, b, Q-state distribution)
    posterior = model.fit(
        record, condition_on_discovery=source.discovery_plume_id, num_samples=2000
    )
    # π_on = a / (a + b);  E_T = T · 𝔼[Q_tot]
    # → (S,), (S,) tonnes
    duty_cycle = posterior.duty_cycle()
    total_t = posterior.total_tonnes(start, end)
    # proposed (geoops.io WriteIcechunk): the samples are the evidence
    snapshot = write_icechunk(
        PERSISTENCE_REPO, group=f"{source.id}/{end}", arrays=posterior.samples
    )
    with transaction(engine, actor="ch4-persistence") as tx:
        snapshot_id = db.lineage.upsert_snapshot(
            tx, PERSISTENCE_REPO_URL, snapshot, run.id, committed_at=now()
        )
        # proposed (geoapps.db): unique on (source_id, period, model_version_id)
        db.persistence.upsert_estimate(
            tx,
            source_id=source.id,
            period=(start, end),
            model_version_id=model.version_id,
            overpasses=record.n_valid,
            detections=record.n_detected,
            p_on=float(duty_cycle.mean()),
            mean_rate_kg_h=float(posterior.mean_rate_kg_h().mean()),
            total_t=float(total_t.mean()),
            total_lo_t=float(quantile(total_t, 0.05)),
            total_hi_t=float(quantile(total_t, 0.95)),
            snapshot_id=snapshot_id,
        )


# not pinned (prefect)
@flow(name="ch4-persistence-weekly")
def persistence(engine, end: date | None = None, window_days: int = 365):
    end = end or date.today()
    start = end - timedelta(days=window_days)
    # proposed (geoapps.db): the production persistence model, pinned for the run
    model = load_persistence_model(engine)
    # proposed (geoapps.db.bridges)
    tracker = LineageTracker(engine, packages=["pyrox", "jax"])
    run = tracker.start_run("persistence", {"recipe_id": model.recipe_id})
    # proposed (geoapps.db)
    # active sources with a discovery plume → N_src rows
    with engine.connect() as conn:
        sources = db.persistence.active_sources(conn)
    fit_source.map(sources, start, end, model, run, return_state=True)
    # proposed (geoapps.db.bridges)
    tracker.end_run(run, "succeeded")
```

The same posterior answers two operational questions without another model. The probability that a source seen on day t is still emitting after a lag comes from the same propagator, and a start rate that drops after a reported repair gives the probability that the repair worked; the latter is what `attr.mitigation_check` records, with `persistence_estimate_id` pointing at this fit. The persistence model's package is not pinned here: the proposal places the on–off source in pyrox-xtreme, and the POD p\_d and false-positive rates α per sensor are its inputs.

(campaign-methane-monitoring-answering-the-five-questions)=
## Answering the five questions

The March question starts from the plume's public ID and walks the foreign keys back: plume → candidate → retrieval → scene → products → snapshots and run → recipe. Each step is a join in the campaign schema, and four checks then compare what was stored against what it claims to be.

```python
# audit.py
import pipekit_ops as pk

from geoapps.db import queries as db

import model
from store import open_snapshot

# Shapes: H × W swath pixels

with ENGINE.connect() as conn:
    # proposed (geoapps.db)
    # plume → candidate → retrieval → run → recipe, with both model versions
    trace = db.audit.trace_plume(conn, "P-2026-1014-03")
    # proposed (geoapps.db)
    # every product upstream of the plume's mask, however many runs back
    upstream = db.audit.upstream(conn, trace.mask_product_id)

# Q1 data: open every upstream product at the snapshot it was read at
for product in upstream:
    # not pinned (icechunk)
    # raises if a provider's file changed behind a virtual chunk
    open_snapshot(product.repo, product.snapshot_id)

# Q2 chain: rebuild both graphs from the recipe and check them
# today (pipekit-ops)
pre = pk.loads(trace.definition["pre"])
# today (pipekit-ops)
post = pk.loads(trace.definition["post"])
# today (pipekit-ops)
assert pk.pipeline_hash(pre) == trace.h_pre

# Q3 model: the registry re-hashes the stored bytes, or raises
# today (pipekit-experiment)
weights = model.REGISTRY.load_weights(trace.h_model)

# Q4 code and environment: owned by lineage.run.host
print(trace.host["git_commit"], trace.host["packages"], trace.status)
```

If Q1 to Q3 pass, re-running the post graph on the stored p, ΔX and Mq reproduces the plume mask and IME exactly. That is the strongest answer a monitoring system can give: the result is recomputed, not just described.

(campaign-methane-monitoring-observability-queries)=
### Observability queries

Observability lives in two places. Prefect shows each flow run's tasks, retries and timings; `lineage.run`, `obs.candidate` and `obs.label` hold the counts that describe the system over weeks, so no separate health table is needed.

```python
# observability.py
from datetime import date

from geoapps.db import queries as db

with ENGINE.connect() as conn:
    # proposed (geoapps.db)
    # Q4: runs per watch-area recipe and status on 14 Oct, from app.pipeline_health
    on_the_day = db.audit.runs_on(conn, date(2026, 10, 14))
    # proposed (geoapps.db)
    # drift: weekly 99th percentile of candidate scores per detector
    drift = db.audit.score_drift(conn)
    # proposed (geoapps.db)
    # model quality in operations: share of reviewed candidates rejected
    rejections = db.audit.rejection_rate(conn)
```

Two alerts are worth wiring from the start, as rows in `ops.alert_rule` evaluated by Prefect or as Prefect automations: a watch-area recipe with `failed` runs two days running, and a weekly rejection rate for the production detector above the rate it had in its first month. The second catches a degrading model long before anyone notices missed plumes.

The fifth question walks from the estimate instead of from the plume. The estimate names its source, period, persistence model version and snapshot; the overpass record is re-read with the same window, so the operator sees every pass, the clear empty ones included, and which plume founded the source.

```python
# audit_persistence.py
from geoapps.db import queries as db

with ENGINE.connect() as conn:
    # proposed (geoapps.db)
    # Q5: the estimate behind the reported total, with its model version and snapshot
    estimate = db.audit.persistence_estimate_for(conn, source_id, year=2026)
    # proposed (geoapps.db)
    # (t_k, v_k, d_k, Q̂_k, u_k) for k = 1..n_k over the estimate's period
    record = db.persistence.overpass_record(
        conn, source_id, estimate.period.lower, estimate.period.upper
    )
    # proposed (geoapps.db)
    # the discovery plume k₀(j) the fit conditioned on
    source = db.persistence.source(conn, source_id)
    discovery = db.audit.trace_plume(conn, source.discovery_plume_id)
# re-fit from the record with the named model version and compare to the snapshot
```

If the overpass counts or the detections differ from those stored on the estimate, something changed after the fit (a plume retracted, a source merged), and the estimate is stale rather than wrong; the refit is the answer.

`obs.label` also closes the loop to training. An `obs.label_snapshot` freezes a set of labels; the training flow reads it, writes a patch set to Icechunk, and the new detector enters `lineage.model_version` with `label_snapshot_id` and `data_snapshot_id` set, and enters the pipekit registry under its own h\_model.

(campaign-methane-monitoring-gaps-to-build-and)=
## Gaps to build and versions checked

Five pieces are missing today; everything else in the sketches either ships or is a short user function. The order below is the order to build them in.

1. **Build `geoapps.db`** as the [geoapps' data model](https://github.com/jejjohnson/geoapps/blob/main/docs/design/03-data-model.md) describes, and pass its acceptance test: the generated migration must reproduce the campaign schema, including the 10 Dec changes (`recipe.content_hash`, `run.parent_id`, `model_version.registry_hash`, the new `obs.candidate` columns and key, the audit trigger on `lineage.model_version`, `app.pipeline_health`). Every sketch here assumes it.
2. **EMIT L1B reader** (`geoproducts.emit`, radtrax#114): radiance as `GeoSwath["band row col"]` with wavelengths and the GLT in its attributes, plus the L2A mask reader. Sketch 3 needs it.
3. **Icechunk I/O in geoops** (`geoops.io`): a `WriteIcechunk` sink that takes a repo and a group and returns the snapshot ID, and a matching source. Sketch 7 needs it.
4. **Bridges**: `LineageTracker` and `PostgresModelRegistry` in `geoapps.db.bridges`, implementing pipekit-experiment's `ExperimentTracker` and `ModelRegistry` protocols; `MLflowTracker` in `pipekit_experiment.bridges`. Sketches 5, 8 and 9 use the first two; training uses all three.
5. **Hash guards in radtrax and plumax**: a test per operator that `pipeline_hash(loads(dumps(op)))` equals `pipeline_hash(op)`, and `PlumeVetting` exposing p̂\_k as an output. h\_pre and h\_post mean nothing without the first.
6. **Watchlist and overpasses in the schema**: `ops.watch_area`, `obs.overpass` and `obs.source.discovery_plume_id` are new in the campaign schema, with their queries in `geoapps.db.queries.monitoring` and `.persistence`. Sketches 2, 7, 9 and 10 need them; the review app needs a form for watch areas.
7. **Persistence model and POD**: the on–off source and its CT-HMM likelihood (pyrox-xtreme, per the persistency proposal), a probability-of-detection model p\_d(Q, u) and a false-positive rate α per sensor, and a fit that conditions on the discovery plume. Sketch 10 needs all of it; until then it can only count detections over valid overpasses.

Each bridge is the owner's single write path. Nothing in the flows writes `lineage.run` or `model_version.status` except through them, which is what keeps the ownership table true as the code grows.

(campaign-methane-monitoring-versions-checked-for-the)=
### Versions checked for the markers

Every `today` marker was checked by name in the repos on 10 Dec 2026. `today*` means the name ships but the arguments shown are sketched; `not pinned` means the library's API was not checked for this page.

| Repo | Commit | Packages and versions |
| --- | --- | --- |
| [jejjohnson/geotoolz](https://github.com/jejjohnson/geotoolz) | `207c63c` | geotoolz-ops 0.20.1, geotoolz-catalog 0.9.0, geotoolz-patcher 0.16.1, geotoolz-array 0.6.1 |
| [jejjohnson/pipekit](https://github.com/jejjohnson/pipekit) | `974bcf6` | pipekit-ops 0.4.2, pipekit-experiment 0.2.3, pipekit-jax 0.4.2 |

radtrax, plumax, Icechunk, VirtualiZarr, hydra-zen, Prefect and MLflow are marked `not pinned`. `PlumeVetting` is in `plumax.geo` (its arguments here are sketched); `ColumnEnhancement` and `IMEEstimate` follow the radtrax backlog and must be re-checked before the sketches are run. geoops removed its own matched filter and plume operators (geotoolz#482), which is why they come from those two packages.

:::{admonition} Sources and status
:class: dropdown
From the artifact "MARS daily monitoring: versioning, provenance and observability" (`5WrGBjV8c63cwqdcCtFQHa`), revision of 11 December 2026, converted and generalised on 11 December 2026 ([](#am-group-h), AM-D7).
Generalised: the service is not named; storage containers and flow names lose their service prefix (`ch4-…`); object storage is not tied to a cloud; the operational flow, watchlist contents and production figures of the service are not here. The MARS-specific version stays as an artifact.
Changed in conversion: the diagram "where each product lives" is left out (the storage and Postgres tables beside it say the same); links to the concept docs now point at the course chapters they were folded into, and links to the schema and data-layer docs at geoapps' data model.
Corrected in conversion: `ColumnEnhancement` estimates μ and Σ over the scene's valid pixels, not per column; `ApplyMask` ships with the mask as a call argument (`today`); `PlumeVetting` is in `plumax.geo`.
The sketches follow the code-sketch standard; the `today` names were checked at the versions listed in its last section, and nothing marked `proposed` or `not pinned` was run.
:::

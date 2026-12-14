---
title: "Discovery: from raw scenes to detections"
subtitle: "Design · extreme events framework · page 3 of 6 · working title, October 2026"
short_title: "Discovery"
description: "How discovery data is fetched, stored and turned into detections, and the data model that supports it."
label: "design-extremes-discovery"
date: 2026-10-01
keywords: ["extreme events", "framework", "discovery", "monitoring", "attribution", "analysis", "design"]
numbering:
  figure: true
  equation: true
---

+++ {"part": "abstract"}

How discovery data is fetched, stored and turned into detections, and the data model that supports it.

+++

:::{note} Running example
Tanager-1 scene TAN_20260914T173200 over the Permian Basin, 14 September 2026.
:::

(design-extremes-discovery-what-discovery-has-to-produce)=
## What discovery has to produce

Discovery scans whole scenes for emissions nobody was watching for. One discovery run over one scene must leave behind five things:

1. **Product items**: the retrieved fields (e.g. methane enhancement), as COGs catalogued in STAC.
1. **Detections**: every anomaly found, as rows in PostgreSQL.
1. **Candidate entities**: detections outside any known entity become proposed new locations.
1. **Observations**: for every known entity the scene covered, how much of it was valid, whether or not anything was found.
1. **Provenance**: which data, code and parameters produced all of the above.

Item 4 is easy to forget and impossible to recover later. Without it, monitoring cannot compute persistence, because it only knows about detections and never about the clear looks that found nothing.

(design-extremes-discovery-six-layers)=
## Six layers

Data moves through six layers. Each layer only reads from the one before it, so any layer can be rebuilt from the layers below.

(fig-design-extremes-discovery-six-layers)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow
:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Inventory` {span .gs-q}`What exists upstream?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Selection` {span .gs-lvl}`Rows in etl.acquisition` {span .gs-q}`Which of those do we want?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Raw` {span .gs-q}`Bytes exactly as downloaded`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Staging` {span .gs-q}`Validated, normalized inputs`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Raw products` {span .gs-q}`Direct algorithm outputs`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Downstream products` {span .gs-q}`Detections, candidates, observations`
:::
::::

:::{div}
:class: gs-figcap
Six layers, in order, each with what it is or asks.
:::
:::::

Inventory
: inventory/ as stac-geoparquet, plus etl.harvest watermarks

Raw
: raw/ in blob, plus mirror STAC items

Staging
: staging/ in blob, staging.\* tables

Raw products
: products/ COGs, plus product STAC items

Downstream products
: Rows in events.\*, entities.\*, core.\*

### 2.1Inventory

A local copy of upstream catalog metadata: IDs, footprints, datetimes, cloud cover, asset links, upstream versions. No imagery, only the records describing it. A harvester queries each upstream catalog (STAC, CMR, provider APIs) incrementally, asking only for items added or updated since its last watermark, and appends them to `inventory/` as stac-geoparquet. It is the only component allowed to call external catalogs; everything else queries the inventory.

This pays off three ways. Repeated searches cost nothing, which matters for metered commercial APIs. Searches are fast, because a DuckDB query over local GeoParquet replaces a paginated remote API. And you keep a record of what was available on a given date, which upstream catalogs do not.

Keep it in GeoParquet rather than pgstac. A regional Sentinel-2 or Landsat inventory runs to millions of items, most of which you will never fetch; pgstac holds only what you actually acquire.

### 2.2Selection

Query the inventory for scenes that match discovery criteria: region, sensor, time, cloud cover. Record each selected scene in `etl.acquisition` before touching any bytes. This table is the pipeline's to-do list and its memory: it makes runs idempotent and makes failures visible.

### 2.3Raw

Download, or record a reference, according to the storage policy for that sensor (per-sensor rules are on a later page). Raw is immutable: files are never edited, only added. Every raw file carries a checksum and the upstream version identifier.

### 2.4Staging

Validate and normalize the raw inputs so every algorithm sees the same shape. For rasters this means consistent georeferencing, units and metadata, written as COG or Zarr. For third-party detection lists (e.g. Carbon Mapper plumes, delivered as JSON) it means loading them into `staging.*` tables exactly as received, with their source and fetch time. Staging is where bad inputs are rejected, so nothing downstream has to defend against them.

### 2.5Raw products

Run the operators: retrieval, then segmentation. Outputs are COGs (enhancement, mask, validity) registered as one STAC item per scene in `hsi-scene-products`. An operator is a pure function of its inputs and parameters, so the same inputs always give the same product.

### 2.6Downstream products

Turn raw products into rows. Each connected region above threshold becomes a detection. Each detection is spatially joined against known locations; detections that match none produce a candidate location. Grouping detections into events with a start and an end happens in monitoring ([page 5](#design-extremes-monitoring)). The validity mask is clipped to every known location in the footprint to produce observations.

(design-extremes-discovery-the-data-model)=
## The data model

### 3.1Blob storage

```text
inventory/  upstream catalog metadata (stac-geoparquet)
raw/        as downloaded, immutable
staging/    normalized inputs (COG, Zarr)
products/   raw products (COG)
public/     release snapshots
```

### 3.2STAC collections (in pgstac)

- **External, referenced:** the upstream collections (e.g. `emit-l1b` via CMR-STAC); not copied.
- **`tanager-l1b-mirror`, `enmap-l1b-mirror`:** raw scenes you store yourself.
- **`hsi-staged`:** normalized radiance, one item per scene.
- **`hsi-scene-products`:** raw products, one item per scene per processing version.

Each item links to its input with a `derived_from` link, so the chain from product back to raw bytes is always walkable.

### 3.3PostgreSQL schemas

- **`etl.harvest`:** one row per upstream catalog; the watermark of the last successful harvest.
- **`etl.acquisition`:** one row per selected scene; status, attempts, errors.
- **`core.run`:** one row per operator execution; the provenance primitive.
- **`staging.*`:** third-party data as received.
- **`events.detection`:** one row per anomaly found in one observation, any problem class.
- **`entities.location`:** monitored and candidate locations.
- **`core.observation`:** one row per (location, item): the valid fraction.

(design-extremes-discovery-worked-example)=
## Worked example

**Inventory.** The hourly harvest asks Planet only for Tanager items updated since its last watermark, and gets back one new item:

```text
etl.harvest
  catalog:    planet-tanager
  watermark:  2026-09-14 18:00 UTC → 19:00 UTC
  new_items:  1

inventory/tanager/2026/09/items.parquet
  id:               TAN_20260914T173200
  datetime:         2026-09-14 17:32 UTC
  geometry:         POLYGON(…scene footprint…)
  eo:cloud_cover:   4
  upstream_version: (provider product version)
  harvested_at:     2026-09-14 19:00 UTC
```

**Selection.** The discovery job queries the inventory locally, with no call to Planet:

```sql
SELECT id FROM 'inventory/tanager/2026/09/*.parquet'
WHERE datetime >= '2026-09-14'
  AND "eo:cloud_cover" < 30
  AND ST_Intersects(geometry, ST_GeomFromText('POLYGON(…Permian…)'))
  AND id NOT IN (SELECT scene_id FROM etl.acquisition);
```

It returns the new scene, which is recorded:

```text
etl.acquisition
  scene_id:   TAN_20260914T173200
  provider:   planet
  selected_at: 2026-09-14 19:05 UTC
  status:     selected
```

**Raw.** The storage policy for Tanager is a full mirror, so the file is downloaded and registered:

```text
raw/tanager/2026/09/14/TAN_20260914T173200_L1B.h5

STAC item  TAN_20260914T173200
  collection:        tanager-l1b-mirror
  file:checksum:     1220ab34…
  upstream_version:  (provider product version)
```

`etl.acquisition.status` becomes `fetched`.

**Staging.** The HDF5 radiance is validated (no missing bands, sane geolocation) and written as a normalized cube:

```text
staging/tanager/TAN_20260914T173200/radiance.zarr

STAC item  stg_TAN_20260914T173200
  collection:    hsi-staged
  derived_from:  TAN_20260914T173200
```

**Raw products.** The retrieval and segmentation operators run, and every execution is recorded:

```text
core.run
  run_id:     r_90412
  operator:   ch4_matched_filter
  version:    hsi-v2.3
  commit:     a1b2c3d
  params:     sha256:5e7f…
  inputs:     [stg_TAN_20260914T173200]

products/hsi/TAN_20260914T173200/v2.3/
  xch4.tif   mask.tif   valid.tif

STAC item  hsi_TAN_20260914T173200_v2.3
  collection:          hsi-scene-products
  derived_from:        stg_TAN_20260914T173200
  processing:version:  hsi-v2.3
  geostack:run_id:     r_90412
```

**Downstream products.** The mask has two connected regions. One falls inside location 231; the other falls outside every known location.

```text
events.detection
  id:          48213
  kind:        ch4_plume
  item_id:     hsi_TAN_20260914T173200_v2.3
  run_id:      r_90413
  location_id: 231
  origin:      POINT(-103.409 31.876)

events.detection
  id:          48214
  kind:        ch4_plume
  item_id:     hsi_TAN_20260914T173200_v2.3
  run_id:      r_90413
  location_id: NULL
  origin:      POINT(-103.520 31.910)

entities.location
  id:             512
  status:         candidate
  aoi:            POLYGON(…2×2 km around detection 48214…)
  created_by:     detection 48214
```

The scene also covered three known locations, so three observations are written, one of them cloudy:

```text
core.observation
  location_id | item_id                       | valid_fraction
  231         | hsi_TAN_20260914T173200_v2.3  | 0.97
  232         | hsi_TAN_20260914T173200_v2.3  | 0.41
  240         | hsi_TAN_20260914T173200_v2.3  | 1.00
```

`etl.acquisition.status` becomes `done`. Location 240 had a clear look and no plume; that row is what makes it count as a non-detection rather than a gap.

(design-extremes-discovery-rules)=
## Rules

Runs are idempotent: rerunning the same scene with the same version finds existing rows and items and does nothing. A new version never overwrites: it writes new items and new detections alongside the old ones. Operators are pure functions; all I/O lives in the ETL wrapper. If an upstream version identifier changes, the ETL stops and flags the scene instead of silently reprocessing. Every item and row carries a `run_id`, so any result traces back to code, parameters and raw bytes. Only the harvester calls external catalogs; selection always runs against the local inventory.

(design-extremes-discovery-open-questions)=
## Open questions

**Per-detection quantification.** Should the emission rate be computed here, at detection, since alerts need it immediately? That would make it a property of the detection rather than an analysis output. Page 6 adopts this: the rate is computed at detection, and analysis aggregates it.

**Third-party detections.** When a Carbon Mapper plume in staging and one of your own detections describe the same emission, do they merge into one detection or stay as two linked rows?

**Inventory staleness.** Upstream items change: Sentinel-2 is reprocessed to new baselines, Landsat RT scenes are replaced by T1. The harvest must pick up updated items, not just new ones, and mark replaced items rather than deleting them. Commercial catalog metadata (e.g. Planet) may also carry licence limits, so that part of the inventory stays private.

**Promoting candidates.** Who or what turns a candidate location into a monitored one: an analyst, a rule such as repeated detections, or both?

The framework's pages: [The point](#design-extremes) · [Problem classes](#design-extremes-classes) · **Discovery** · [Monitoring](#design-extremes-monitoring) · [Attribution](#design-extremes-attribution) · [Analysis](#design-extremes-analysis).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Extreme events framework: discovery", page 3 of the design doc, October 2026, converted on 8 December 2026. Draft. Companion Markdown: 03-discovery.md
Every section of the page is here, in its order. Changed in conversion: the stage lists became live flow figures, with their examples listed after them; the maths, rendered in the browser by the source, is MyST maths; the decorative field of isolines at the top of the page is left out.
Not linked, because their pages are not on this site yet: nothing.
:::

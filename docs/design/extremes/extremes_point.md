---
title: "A framework for extreme events in geoscience data"
subtitle: "Design · extreme events framework · page 1 of 6 · working title, October 2026"
short_title: "The point"
description: "Gas leaks, heatwaves, floods, fires, blooms and ground deformation are all rare, localized anomalies inside continuous streams of observations. This framework describes that shape once, so each new domain only brings its own data and algorithms."
label: "design-extremes"
date: 2026-10-01
keywords: ["extreme events", "framework", "discovery", "monitoring", "attribution", "analysis", "design"]
numbering:
  figure: true
  equation: true
---

+++ {"part": "abstract"}

Gas leaks, heatwaves, floods, fires, blooms and ground deformation are all rare, localized anomalies inside continuous streams of observations. This framework describes that shape once, so each new domain only brings its own data and algorithms.

+++

(design-extremes-the-point)=
## The point

Working with any extreme event means doing the same things: find it, watch it, trace its cause, understand it, and keep the record consistent as data and methods improve.

Most projects rebuild that machinery from scratch for each new domain. Here it is built once, with clear places for the parts that change.

:::{note} Running example
A methane plume detected over a monitored well pad in the Permian Basin, location 231, on 14 September 2026.
:::

(design-extremes-four-stages)=
## Four stages

(fig-design-extremes-four-stages)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow
:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Discovery` {span .gs-q}`Where is something happening that we weren't watching?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Monitoring` {span .gs-q}`What is happening at the places we already know about?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Attribution` {span .gs-q}`What caused it, and who is responsible?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Analysis` {span .gs-q}`How much, how often, and how is it changing?`
:::
::::

:::{div}
:class: gs-figcap
Four stages, in order, each with what it is or asks.
:::
:::::

Discovery
: Produces detections and candidate entities. A hyperspectral scene-wide retrieval (Tanager, EMIT, EnMAP) finds a plume outside any monitored site. It becomes a candidate location.

Monitoring
: Produces time series, persistence and alerts. Sentinel-2 and Landsat crops over location 231 every few days give a persistence record: detections out of valid observations.

Attribution
: Produces links from sources to facilities, assets, companies and governments, with a confidence score and a review decision. The plume origin, ERA5 winds and an infrastructure database point to Well Pad 17-B and its operator. An analyst confirms or rejects the link.

Analysis
: Produces quantification, trends and reanalysis. The emission rate comes from the plume's mass and ERA5 winds. Rates are summed per facility and operator over time, and the archive is rerun when the retrieval improves.

Confirmed results feed back into discovery and monitoring as labels and new entities.

(design-extremes-problems-it-can-solve)=
## Problems it can solve

Six classes of problem fit this framework.

Trace-gas enhancements
: excess gas over a source, such as CH₄, CO₂, NO₂, SO₂, CO and NH₃

Field anomalies against climatology
: heatwaves on land and at sea, droughts, cold spells

Surface water and land change
: floods, landslides, deforestation, coastal erosion

Fire
: active fires, burned area, gas flaring

Water-surface anomalies
: algal blooms, sargassum, oil spills

Ground deformation
: volcanic uplift, earthquakes, subsidence

All six are the same problem underneath: estimate a quantity from satellite measurements, compare it against what is normal, and flag where it departs.

[Page 2](#design-extremes-classes) gives each class its ingredients, sensors and examples.

(design-extremes-five-core-objects)=
## Five core objects

:::{table} The five core objects, and where each lives.
:label: tbl-design-extremes-objects
| Object | What it is | Lives in |
| --- | --- | --- |
| **Entity** | Something persistent you care about: a location, facility, reef or river reach. | PostgreSQL |
| **Observation** | One look at an entity or region, with how much of it was actually valid. | STAC |
| **Detection** (an event object) | An anomaly found in one observation by one sensor: a plume in one scene. | PostgreSQL |
| **Event** (an event object) | One episode in time, built from its detections, with a start and an end known only within bounds: a three-week venting episode, a heatwave. | PostgreSQL |
| **Product** | A derived raster or array: a retrieval, a mask. | COG or Zarr in object storage, catalogued in STAC |
:::

(design-extremes-suggested-technologies)=
## Suggested technologies

Storage
: Object storage (e.g. Azure Blob) holding COG, Zarr, GeoParquet and PMTiles

Catalog
: STAC, served from PostgreSQL via pgstac

Database
: PostgreSQL + PostGIS for entities, detections, events, reviews and provenance

Compute
: Python (GeoStack) for ETLs and workers, with JAX only in workers

Backend
: FastAPI + titiler, with Rust added later for hot paths

Frontend
: TypeScript with MapLibre, deck.gl and Mosaic

Public data
: Static snapshots (GeoParquet, PMTiles, COG) with a static STAC catalog

(design-extremes-principles)=
## Principles

- Raw data is immutable, and everything downstream can be rebuilt from it.
- Files hold bytes and rows hold relationships. Rows point at files, never the reverse.
- Every result carries the versions that produced it.
- Heavy compute never runs inside a request.

(design-extremes-what-comes-next)=
## What comes next

1. [Problem classes: a whirlwind tour](#design-extremes-classes)
1. [Discovery: from raw scenes to detections](#design-extremes-discovery)
1. [Monitoring: watching known places over time](#design-extremes-monitoring)
1. [Attribution: from detections to responsible companies](#design-extremes-attribution)
1. [Analysis: rates and totals, from sources to the world](#design-extremes-analysis)
1. Data model: entities, observations, detections, events, products (not written yet)
1. Storage and formats: COG, Zarr, GeoParquet, PMTiles (not written yet)
1. Catalog: STAC collections, branches, raw-data policy (not written yet)
1. Database: schemas, review workflow, provenance (not written yet)
1. Compute: ETLs, workers, operators (not written yet)
1. Serving and frontend (not written yet)
1. Reanalysis and versioning (not written yet)

The framework's pages: **The point** · [Problem classes](#design-extremes-classes) · [Discovery](#design-extremes-discovery) · [Monitoring](#design-extremes-monitoring) · [Attribution](#design-extremes-attribution) · [Analysis](#design-extremes-analysis).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Extreme events framework: the point", page 1 of the design doc, October 2026, converted on 8 December 2026. Draft. Companion Markdown: 01-the-point.md
Every section of the page is here, in its order. Changed in conversion: the stage lists became live flow figures, with their examples listed after them; the maths, rendered in the browser by the source, is MyST maths; the decorative field of isolines at the top of the page is left out.
Not linked, because their pages are not on this site yet: nothing.
:::

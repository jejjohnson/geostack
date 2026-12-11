---
title: "Orchestration: running algorithms many times, on many machines, reliably, and knowing afterwards what ran"
subtitle: "GeoStack · course 10 of 13 · 5 December 2026"
short_title: "10 · Orchestration"
description: "The fourth course, after data structures, algorithms and databases. An algorithm runs once; this course is about the layer that runs it thousands of times: the Process steps of the GeoStack data-engineering lens (Stream, Split, Apply, Combine) and the orchestrate shelf (pipelines, caching, cycling, evaluation), plus what the docs do not yet describe: the machine, runtimes, platforms, reliability and serving. The running example is the methane basin study: a year of Sentinel-2 over one basin, under two processing baselines and three detector variants, cycled, scored on the Sources benchmark cards and served. Chapters marked core make up the course for anyone who runs pipelines. The course overview shows all four together. The running example is the one from Maths for Earth Scientists: follow the methane in the Permian Basin. Every card is tagged with the stages of that story it serves, and its sketch runs one piece of the basin study."
label: "course-orchestration"
date: "2026-12-05"
keywords: ["orchestration", "pipelines", "provenance", "scaling out", "methane"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The fourth course, after data structures, algorithms and databases. An algorithm runs once; this course is about the layer that runs it thousands of times: the Process steps of the GeoStack data-engineering lens (Stream, Split, Apply, Combine) and the orchestrate shelf (pipelines, caching, cycling, evaluation), plus what the docs do not yet describe: the machine, runtimes, platforms, reliability and serving. The running example is the methane basin study: a year of Sentinel-2 over one basin, under two processing baselines and three detector variants, cycled, scored on the Sources benchmark cards and served. Chapters marked core make up the course for anyone who runs pipelines. The [course overview](#course-hub) shows all four together. The running example is the one from Maths for Earth Scientists: follow the methane in the Permian Basin. Every card is tagged with the stages of that story it serves, and its sketch runs one piece of the basin study.

+++

(course-orchestration-running-example)=
## The running example: the methane pipeline, end to end

A methane monitoring system is four jobs that never stop. Discovery scans every new EMIT, Sentinel-2 and TROPOMI scene for plumes nobody is watching. Monitoring revisits known sites on every polar pass and every geostationary frame, keeping each site's record of detections and misses. Attribution links each confirmed plume to an asset, its operator and its owner, and sends a notification. Analysis turns rates into persistency and annual totals every night. When a retrieval model changes, all four rerun over the archive. This course is about running that reliably, many thousands of times, and knowing exactly what produced every number.

:::{figure} ../images/course_orchestration/scene.svg
:label: fig-course-orchestration-scene
:alt: The methane pipeline: new scenes, frames and registry updates trigger a scheduler; four lanes for discovery, monitoring, attribution and analysis, each load, apply, combine and commit; outputs as alerts, notifications, a catalogue and dashboards; and a backfill loop when a model changes
:width: 100%

The methane pipeline: new scenes, frames and registry updates trigger a scheduler; four lanes for discovery, monitoring, attribution and analysis, each load, apply, combine and commit; outputs as alerts, notifications, a catalogue and dashboards; and a backfill loop when a model changes.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-orchestration-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Discovery | Scan every new scene for plumes nobody is watching | [0](#course-orchestration-ch0), [1](#course-orchestration-ch1), [2](#course-orchestration-ch2), [3](#course-orchestration-ch3), [4](#course-orchestration-ch4), [5](#course-orchestration-ch5), [6](#course-orchestration-ch6), [7](#course-orchestration-ch7), [8](#course-orchestration-ch8), [9](#course-orchestration-ch9), [10](#course-orchestration-ch10), [11](#course-orchestration-ch11), [12](#course-orchestration-ch12), [15](#course-orchestration-ch15) |
| 2 · Monitoring | Revisit known sites on every pass and frame | [0](#course-orchestration-ch0), [3](#course-orchestration-ch3), [5](#course-orchestration-ch5), [9](#course-orchestration-ch9), [10](#course-orchestration-ch10), [11](#course-orchestration-ch11), [12](#course-orchestration-ch12), [14](#course-orchestration-ch14), [21](#course-orchestration-ch21) |
| 3 · Attribution | Plume to asset and operator; send the notification | [0](#course-orchestration-ch0), [9](#course-orchestration-ch9), [11](#course-orchestration-ch11), [12](#course-orchestration-ch12) |
| 4 · Analysis | Rates, persistency and totals, nightly | [0](#course-orchestration-ch0), [6](#course-orchestration-ch6), [9](#course-orchestration-ch9), [11](#course-orchestration-ch11), [12](#course-orchestration-ch12), [18](#course-orchestration-ch18), [21](#course-orchestration-ch21) |
| 5 · Reprocess | Backfill all four when a model changes | [8](#course-orchestration-ch8), [10](#course-orchestration-ch10), [12](#course-orchestration-ch12), [13](#course-orchestration-ch13), [15](#course-orchestration-ch15), [16](#course-orchestration-ch16), [18](#course-orchestration-ch18), [19](#course-orchestration-ch19), [21](#course-orchestration-ch21) |
| 6 · Serve | Alerts, notifications, catalogue and dashboards | [17](#course-orchestration-ch17), [20](#course-orchestration-ch20) |
:::

Running-example data: NASA EMIT; Sentinel-2 and TROPOMI on Copernicus; GOES-R ABI and MTG FCI; [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) as the model of the four activities. GeoBench cards: atm.ch4.\*. The data model is the data-structures course's running example; the viewer is visualisation's.

(course-orchestration-plume-watch)=
:::{note} A second, smaller example: the plume watch
Some chapters carry a dropdown titled "The plume watch": a small team's daily methane watch over the Permian, here asking how each of its outputs can be traced back to the data, chain, model and configuration that made it, and how its runs can be watched. The example is introduced in the [databases course](#course-databases-plume-watch).
:::

(course-orchestration-contents)=
## Twenty-two chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-orchestration-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-orchestration-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Why orchestration: from one run to many runs</span><span class="gs-co-lshort">the run, the study, the platform</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-orchestration-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">The machine: CPU, GPU, memory and I/O</span><span class="gs-co-lshort">where time actually goes</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-orchestration-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">The jit boundary: where carriers convert</span><span class="gs-co-lshort">host NumPy and xarray outside, compiled kernels inside</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-orchestration-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Stream: reading at the speed of the network</span><span class="gs-co-lshort">range reads, concurrency, prefetch, back-pressure</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-orchestration-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Split: patches, windows and halos</span><span class="gs-co-lshort">patchers, samplers, halo overhead</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-orchestration-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Apply: one operator over many patches</span><span class="gs-co-lshort">map, executors, Amdahl</span></span><span class="gs-co-lneeds">builds on 2, 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-orchestration-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Combine: stitching and reducing</span><span class="gs-co-lshort">overlap-add, halos cropped, mergeable reductions</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-orchestration-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Threads, processes and async</span><span class="gs-co-lshort">the GIL, pools, event loops</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-orchestration-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Accelerators: vmap, sharding and many devices</span><span class="gs-co-lshort">batching, device meshes, collectives</span></span><span class="gs-co-lneeds">builds on 2, 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-orchestration-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Task graphs and distributed runtimes</span><span class="gs-co-lshort">futures, lazy graphs, schedulers</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-orchestration-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Where it runs: laptop, HPC and cloud batch</span><span class="gs-co-lshort">queues, containers, cost per node-hour</span></span><span class="gs-co-lneeds">builds on 7, 9</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-orchestration-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Pipelines as composed operators</span><span class="gs-co-lshort">one signature, configs, registries</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-orchestration-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Orchestration: DAGs, schedules and backfills</span><span class="gs-co-lshort">partitions, triggers, backfills</span></span><span class="gs-co-lneeds">builds on 9, 11</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-orchestration-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Caching and incremental recompute</span><span class="gs-co-lshort">content-addressed results, invalidation</span></span><span class="gs-co-lneeds">builds on 11</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-orchestration-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Cycling: assimilation loops and checkpoints</span><span class="gs-co-lshort">cycles, late data, restarts</span></span><span class="gs-co-lneeds">builds on 11, 12</span></a>
<a class="gs-co-layer gs-co-int" href="#course-orchestration-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Failure: retries, idempotence and partial runs</span><span class="gs-co-lshort">backoff, dead letters, atomic outputs</span></span><span class="gs-co-lneeds">builds on 12</span></a>
<a class="gs-co-layer gs-co-int" href="#course-orchestration-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Reproducibility and provenance</span><span class="gs-co-lshort">run records, seeds, provenance</span></span><span class="gs-co-lneeds">builds on 13</span></a>
<a class="gs-co-layer gs-co-int" href="#course-orchestration-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Observability and cost</span><span class="gs-co-lshort">logs, metrics, traces, cost per product</span></span><span class="gs-co-lneeds">builds on 12</span></a>
<a class="gs-co-layer gs-co-par" href="#course-orchestration-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Evaluation runs: sweeps and benchmark cards</span><span class="gs-co-lshort">methods × cards, floors and bars</span></span><span class="gs-co-lneeds">builds on 11, 13</span></a>
<a class="gs-co-layer gs-co-par" href="#course-orchestration-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Training at scale</span><span class="gs-co-lshort">loaders, checkpoints, data parallelism</span></span><span class="gs-co-lneeds">builds on 3, 8</span></a>
<a class="gs-co-layer gs-co-par" href="#course-orchestration-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Serving: batch, online and amortised inference</span><span class="gs-co-lshort">latency budgets, APIs, endpoints</span></span><span class="gs-co-lneeds">builds on 11, 16</span></a>
<a class="gs-co-layer gs-co-par" href="#course-orchestration-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Pipelines that read their own records</span><span class="gs-co-lshort">targets, misses and feedback as data</span></span><span class="gs-co-lneeds">builds on 12, 15, 16</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-orchestration-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">discovery, monitoring, attribution and analysis, end to end</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Foundations</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · The Process steps</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Parallel runtimes</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Pipelines</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Reliability</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · Evaluation and serving</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-orchestration-chain)=
## The chain

(fig-course-orchestration-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Count the runs` {span .gs-lvl}`ch. 0` {span .gs-q}`four lanes × scenes × versions`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`The machine and the jit boundary` {span .gs-lvl}`ch. 1, 2` {span .gs-q}`memory-bound filters; two shapes`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Stream, split, apply, combine` {span .gs-lvl}`ch. 3–6` {span .gs-q}`halos, vmap, stitching`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Runtimes` {span .gs-lvl}`ch. 7–10` {span .gs-q}`threads, devices, graphs, batch`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Four pipelines` {span .gs-lvl}`ch. 11` {span .gs-q}`discovery, monitoring, attribution, analysis`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Triggers, schedules, backfills` {span .gs-lvl}`ch. 12` {span .gs-q}`DAGs per lane`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Cache and cycle` {span .gs-lvl}`ch. 13, 14` {span .gs-q}`incremental; checkpointed monitoring`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Fail safely, reproduce exactly` {span .gs-lvl}`ch. 15, 16` {span .gs-q}`retries, provenance`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Watch it` {span .gs-lvl}`ch. 17` {span .gs-q}`throughput, lag, cost`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-tra
{span .gs-name}`Evaluate, train, serve` {span .gs-lvl}`ch. 18–20` {span .gs-q}`cards, GPUs, endpoints`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and once others need the answers</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then served to people` {span .gs-lvl}`visualisation and apps` {span .gs-q}`PlumeViewer across the four activities`
:::
::::

:::{div}
:class: gs-figcap
Each box is one decision in running the study, coloured by its part and labelled with the chapter that teaches it. The data-structures, algorithms and databases courses follow the same methane pipeline through what it holds, computes and stores.
The dashed box is where this course hands over.
:::
:::::

(course-orchestration-how-to-read)=
## How to read a chapter

The chain above is the Permian basin study as a run: counting the runs, then stream, split, apply and combine, then the graph, the pipeline, its triggers, caches and failures, and the scores. Each box names the chapter that teaches it.

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

Toolbox, GeoStack, the other courses and scaling out
: Folded: the libraries to use, where the topic stands in GeoStack today, the chapters of the other courses it touches, and how it scales out.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

**core** chapters form the course for anyone who runs pipelines; the rest are electives.

Every card says where its topic stands in GeoStack today, and links the data-structures, algorithms and databases chapters it builds on.

(course-orchestration-toolbox)=
## The reference toolbox

Taught with the stack's own libraries first; everything else is named where it fits.

:::{table} The reference toolbox.
:label: tbl-course-orchestration-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **pipekit** | Pipelines and executors | Composing operators; Map and ThreadMap; cycling, evaluation and training through pipekit-cycle, pipekit-evaluate and pipekit-train. |
| **geopatcher** | Split, Apply, Combine | Patching with halos, `parallel_map`, overlap-add. |
| **JAX** | Compilation and accelerators | jit, vmap and sharding inside the jit boundary. |
| **Python concurrency** | Threads, processes, async | asyncio and `concurrent.futures` for I/O and host work. |
| **Dask and Ray** | Task graphs across machines | Named: lazy graphs over xarray, distributed tasks. |
| **Slurm and cloud batch** | Where jobs run | Named: HPC arrays, Azure ML and Kubernetes jobs, containers. |
| **Orchestrators** | Schedules, triggers, backfills | Named: Prefect, Airflow, Dagster; cron for the simple case. |
:::

(course-orchestration-steps)=
## Where the GeoStack steps meet this course

The Process group of the [data-engineering lens](#lens-data-engineering) and the orchestrate shelf of the [application stack](#app-application-stack), with the chapters that teach each, and the layer the docs do not yet describe.

:::{table} Where the GeoStack steps meet this course.
:label: tbl-course-orchestration-steps
| Group | Step or shelf | Chapters | What this course adds |
| --- | --- | --- | --- |
| II · Process | **4 Stream** | [3](#course-orchestration-ch3) | Range reads, concurrency and prefetch for COG and Zarr sources. |
| II · Process | **5 Split** | [4](#course-orchestration-ch4) | Patchers, samplers and halos sized by the widest operator. |
| II · Process | **6 Apply** | [5](#course-orchestration-ch5), [7](#course-orchestration-ch7), [8](#course-orchestration-ch8), [9](#course-orchestration-ch9) | The operator separated from its executor: threads, processes, devices, graphs. |
| II · Process | **7 Combine** | [6](#course-orchestration-ch6) | Overlap-add and mergeable reductions. |
| Orchestrate shelf | **Pipelines** | [11](#course-orchestration-ch11), [12](#course-orchestration-ch12) | Composition, registries, schedules and backfills. |
| Orchestrate shelf | **Caching** | [13](#course-orchestration-ch13) | Content-addressed results and incremental recompute. |
| Orchestrate shelf | **Cycling** | [14](#course-orchestration-ch14) | Assimilation loops and checkpoints (pipekit-cycle). |
| Orchestrate shelf | **Evaluation** | [18](#course-orchestration-ch18) | Benchmark cards and sweeps (pipekit-evaluate, GeoBench). |
| Not yet in the docs | **Compute, runtimes, reliability, serving** | [1](#course-orchestration-ch1), [2](#course-orchestration-ch2), [10](#course-orchestration-ch10), [15](#course-orchestration-ch15), [16](#course-orchestration-ch16), [17](#course-orchestration-ch17), [19](#course-orchestration-ch19), [20](#course-orchestration-ch20) | The layer this course drafts: hardware, the jit boundary, platforms, failure, provenance, telemetry, training and serving. |
:::

(course-orchestration-trad)=
## From a traditional course to our chapters

Where each topic of a standard parallel- and distributed-computing course lands here, with a free resource to read alongside. The last row lists the chapters with no counterpart in a traditional course: they are what running a geoscience study adds.

:::{table} From a traditional course to our chapters.
:label: tbl-course-orchestration-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| The memory hierarchy and profiling | [1](#course-orchestration-ch1) | [Drepper, What every programmer should know about memory](https://akkadia.org/drepper/cpumemory.pdf) |
| Parallelism, threads and Amdahl's law | [5](#course-orchestration-ch5), [7](#course-orchestration-ch7) | [MIT 6.172 Performance Engineering of Software Systems](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) |
| Accelerators and sharding | [8](#course-orchestration-ch8) | [How to Scale Your Model (JAX)](https://jax-ml.github.io/scaling-book/) |
| Task graphs and distributed runtimes | [9](#course-orchestration-ch9) | [MIT 6.5840 Distributed Systems](https://pdos.csail.mit.edu/6.824/) |
| Failure, retries and idempotence | [15](#course-orchestration-ch15) | [MIT 6.5840 Distributed Systems](https://pdos.csail.mit.edu/6.824/) |
| Reproducibility and provenance | [16](#course-orchestration-ch16) | [The Turing Way](https://book.the-turing-way.org/) |
| Monitoring and observability | [17](#course-orchestration-ch17) | [Google, Site Reliability Engineering](https://sre.google/sre-book/table-of-contents/) |
| Training at scale | [19](#course-orchestration-ch19) | [How to Scale Your Model (JAX)](https://jax-ml.github.io/scaling-book/) |
| The jit boundary, streaming, patches and halos, stitching, HPC and cloud batch, pipelines, scheduling, caching, cycling, evaluation, serving | none: geoscience-specific |  |
:::

(course-orchestration-code-conventions)=
## Code conventions

Each card's sketch is its build step on the Permian study: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets, as in `# N_run = N_scene × N_base × N_var [runs]`, and the shape it produces. Chapter 10 holds a Slurm script in a string. Library calls use the public APIs of the packages imported below, unchecked against any version; helpers the sketches name but do not define are left for the student to write. No GeoStack name is used and nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import asyncio
import hashlib
import json
import math
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from uuid import uuid4

import dask
import jax
import jax.numpy as jnp
import numpy as np
import pandas as pd
from fastapi import FastAPI
from jax.sharding import NamedSharding, PartitionSpec as P
from prefect import flow
from prometheus_client import Counter, Gauge

app = FastAPI()
```

(course-orchestration-part-1)=
## Part I · Foundations

Why one run becomes many, what the machine underneath costs, and the boundary between host code and compiled code that every later chapter has to respect.

(course-orchestration-ch0)=
### 0 · Why orchestration: from one run to many runs

**Core** · the run, the study, the platform · stages 1 · Discovery, 2 · Monitoring, 3 · Attribution, 4 · Analysis

A recipe tells you how to bake one cake. A bakery needs ovens, a schedule, someone who notices when a batch burns, and a record of which flour went into which loaf. Orchestration is the bakery around the algorithm.

Builds on
: nothing: start here

Concepts
: one run versus many; batch, streaming and interactive work; the Process steps (Stream, Split, Apply, Combine) and the orchestrate shelf (pipelines, caching, evaluation, cycling); what a run record must hold; the ladder from a script to a pipeline to a scheduled workflow to a platform.

Trade-offs
: A script is fastest to write and hardest to rerun; a workflow platform is the reverse. Climb a rung only when reruns, failures or other people make the one below hurt.

Geoscience
: One basin, four jobs that never stop: discovery scans every new scene, monitoring revisits known sites on every polar pass and geostationary frame, attribution links each plume to an asset and its operator and sends a notification, analysis rolls rates into persistency and totals. Each runs thousands of times a year, and all of it reruns when a model changes.

ML
: Hyperparameter sweeps and ablations are the same multiplication.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: Python scripts, pipekit and a scheduler, each introduced on the ladder.

In GeoStack
: The Process group and the orchestrate shelf name this layer; compute, runtimes and serving are not yet described in the GeoStack docs, and this course is a first draft of them.

Data structures
: [0 · Geoscience data](#course-data-structures-ch0)

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Databases
: [0 · Why databases](#course-databases-ch0)

Scaling out
: One run, one study, one archive, one service: each step up needs more of this course.
:::

:::{caution} Pitfall
Scripts only their author can rerun; runs with no record of what went in.
:::

::::{exercise} Build
:label: course-orchestration-build-0
:nonumber:
Count the runs of each lane (discovery, monitoring, attribution, analysis) for one basin in a year, and under a reprocessing.
::::

::::{solution} course-orchestration-build-0
:class: dropdown
Count the runs of a Permian basin study and decide what each run must record. $N_{\mathrm{run}}$ is the number of runs and $t_{\mathrm{run}}$ the time of one.

```python
# Shapes: N_scene = 4,000 Permian scenes; N_base = 3 baselines; N_var = 4 variants

# N_run = N_scene × N_base × N_var   [runs]
# → ()
n_runs = n_scenes * n_baselines * n_variants

# t_total = N_run t_run, on one machine   [h]
# → ()
hours_serial = n_runs * minutes_per_run / 60


# what each run must record to be found, trusted and rerun
# → class
@dataclass(frozen=True)
class RunRecord:
    run_id: str
    granule_id: str
    baseline: str
    variant: str
    code_version: str
    config_hash: str
    started: datetime
    status: str
    outputs: tuple[str, ...]
```
::::

(course-orchestration-ch1)=
### 1 · The machine: CPU, GPU, memory and I/O

**Core** · where time actually goes · stages 1 · Discovery

A kitchen has a fast chef, a small counter, a big fridge and a supermarket down the road. The chef is rarely the bottleneck; fetching ingredients is. Every machine is the same: arithmetic is cheap, moving data is not.

Builds on
: [0 · Why orchestration: from one run to many runs](#course-orchestration-ch0)

Concepts
: cores, caches and SIMD; RAM and swapping; GPUs and TPUs, device memory and host-to-device transfer; disks, networks and object storage as levels of one hierarchy; CPU-bound, memory-bound and I/O-bound work; profiling to tell which.

Trade-offs
: GPUs win on large dense arithmetic and lose on small, branchy or transfer-heavy work; more cores help only work that is CPU-bound.

Geoscience
: The matched filter on a GPU is memory-bound; reading the scene from a bucket is I/O-bound and slower than the filter; radiative-transfer table lookups are latency-bound.

ML
: Training is compute-bound with large batches and input-bound when the loader cannot keep up.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: profilers (py-spy, the JAX profiler), top and nvidia-smi.

In GeoStack
: Hardware is not described in the GeoStack docs; the algorithms course keeps the cost analysis and points here.

Data structures
: [1 · Memory and layout](#course-data-structures-ch1)

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Databases
: [14 · Storage engines](#course-databases-ch14)

Scaling out
: The bottleneck moves as data grows: from compute to memory to disk to network.
:::

:::{caution} Pitfall
Optimising arithmetic in an I/O-bound pipeline; timing a GPU without waiting for it to finish.
:::

::::{exercise} Build
:label: course-orchestration-build-1
:nonumber:
Profile one scene end to end and label each phase CPU-, memory- or I/O-bound.
::::

::::{solution} course-orchestration-build-1
:class: dropdown
Profile one Permian scene from end to end and label each phase by what limits it. $B_{\mathrm{phase}}$ is the bytes a phase moves and $t_{\mathrm{phase}}$ its time.

```python
# Shapes: one Permian EMIT scene; phases read, decode, filter, label, write

# t_phase for each phase, by wall clock   [s]
# → dict of 5
timings = {}
for phase, step in pipeline_phases.items():
    start = time.perf_counter()
    step()
    timings[phase] = time.perf_counter() - start

# B_phase / t_phase: achieved bandwidth of each phase   [B s⁻¹]
# → dict of 5
bandwidth = {phase: bytes_moved[phase] / t for phase, t in timings.items()}

# label: I/O-bound if near disk or network speed, memory-bound if near RAM speed,
# CPU-bound otherwise
# → dict of 5
bound_by = {
    phase: classify(bandwidth[phase], flops[phase] / t) for phase, t in timings.items()
}
```
::::

(course-orchestration-ch2)=
### 2 · The jit boundary: where carriers convert

**Core** · host NumPy and xarray outside, compiled kernels inside · stages 1 · Discovery

A factory line runs fast because every part arrives in the same shape. Compiled code is that line: it wants fixed shapes and plain arrays. Everything messy (labels, files, odd sizes) is handled at the loading dock, before the line.

Builds on
: [1 · The machine: CPU, GPU, memory and I/O](#course-orchestration-ch1)

Concepts
: tracing and compilation; static versus dynamic arguments; recompilation on new shapes; padding and bucketing to a few stable shapes; the carrier conversions (to and from xarray, georeader, CField) as the boundary; keeping I/O, labels and Python control flow outside and kernels inside.

Trade-offs
: Compiling pays off when the same shapes run many times; for one-off or ragged work, NumPy on the host is faster end to end.

Geoscience
: Scenes of different sizes padded to two bucket shapes, so the filter compiles twice rather than once per scene; products opened with xarray on the host, unwrapped, filtered on the device and rewrapped with their coordinates.

ML
: Every training step is a jitted function, and batches whose shape changes recompile it.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: `jax.jit`, static arguments, `jax.make_jaxpr`; the geoarray and xarray conversions.

In GeoStack
: Defined in the data-engineering lens: the conversion functions form the jit boundary, and xarray stays outside jit. The carriers are taught in data-structures chapter 4.

Data structures
: [4 · Carriers](#course-data-structures-ch4); [6 · Ragged data](#course-data-structures-ch6)

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Databases
: none

Scaling out
: Compilation is paid once per shape: amortised at scale, dominant at small scale.
:::

:::{caution} Pitfall
A new shape on every call, so every call compiles; Python control flow on traced values; xarray inside jit.
:::

::::{exercise} Build
:label: course-orchestration-build-2
:nonumber:
Bucket scene shapes so the filter compiles twice, and compare first-call and later-call times.
::::

::::{solution} course-orchestration-build-2
:class: dropdown
Pad scenes to a few bucket shapes so the filter compiles twice, not once per scene, and compare first and later calls. H is a scene's height in pixels.

```python
# Shapes: scenes of varying H × W; bucket edges every 256 rows

# H_bucket = 256 ⌈H / 256⌉: pad to the next bucket so few shapes compile   [px]
# (H, W) → (H_bucket, W)
def pad_to_bucket(scene):
    height = scene.shape[-2]
    bucket = 256 * math.ceil(height / 256)
    return jnp.pad(scene, ((0, 0), (0, bucket - height), (0, 0)))


# the filter compiled once per bucket shape
# (N_b, H_bucket, W) → (H_bucket, W)
compiled_filter = jax.jit(matched_filter)

# t_first includes tracing and compilation; t_later does not   [s]
# → (), ()
seconds_first = time_call(compiled_filter, pad_to_bucket(scene_a))
seconds_later = time_call(compiled_filter, pad_to_bucket(scene_b))

# number of compilations = number of distinct bucket shapes seen   [count]
# → ()
n_compiles = compiled_filter._cache_size()
```
::::

(course-orchestration-part-2)=
## Part II · The Process steps

The four steps of the Process group in the GeoStack data-engineering lens, modelled on split, apply and combine: reading at the speed of the network, cutting data into pieces, running an operator over them, and putting the results back together.

(course-orchestration-ch3)=
### 3 · Stream: reading at the speed of the network

**Core** · range reads, concurrency, prefetch, back-pressure · stages 1 · Discovery, 2 · Monitoring

A cook who waits for each ingredient to arrive before ordering the next spends the evening waiting. Streaming orders the next batch while the current one is cooking.

Builds on
: [1 · The machine: CPU, GPU, memory and I/O](#course-orchestration-ch1)

Concepts
: range reads of COG tiles and Zarr chunks; request concurrency and connection pools; async I/O and event loops; prefetch queues and back-pressure; caching hot objects; reading from the same cloud region as the data.

Trade-offs
: More concurrency hides latency until the network, the store or memory saturates; reading across regions costs time and egress money.

Geoscience
: The B11 and B12 windows of the next scene stream from the bucket while the current one is filtered; COG range reads fetch only the windows around watched facilities.

ML
: Data loaders prefetch so the accelerator never waits.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: asyncio; obstore and fsspec concurrency; geopatcher fields and COG sources.

In GeoStack
: Stream is step 4 of the data-engineering lens, today: `geocatalog.patch` `field_for`, `geopatcher.fields` CogField, `geocloud.cog` CogSource.

Data structures
: [19 · Chunked formats](#course-data-structures-ch19)

Algorithms
: [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Databases
: [20 · Object storage](#course-databases-ch20); [21 · Array stores and Icechunk](#course-databases-ch21)

Scaling out
: Concurrency scales throughput until the store or the network saturates.
:::

:::{caution} Pitfall
Unbounded concurrency that exhausts memory or gets throttled; reading across regions.
:::

::::{exercise} Build
:label: course-orchestration-build-3
:nonumber:
Stream a scene's windows with 1, 8 and 32 requests in flight and plot the throughput.
::::

::::{solution} course-orchestration-build-3
:class: dropdown
Read one scene's windows from object storage with 1, 8 and 32 requests in flight, and see how throughput grows. k is the number of requests in flight.

```python
# Shapes: N_win windows of one scene in object storage; k requests in flight

# throughput ≈ min(k × window bytes / latency, link bandwidth)   [B s⁻¹]
# k → ()
async def read_windows(urls, in_flight):
    limit = asyncio.Semaphore(in_flight)

    async def fetch(url):
        async with limit:
            return await client.get(url)

    return await asyncio.gather(*(fetch(url) for url in urls))


# measured throughput for k = 1, 8, 32   [B s⁻¹]
# → dict of 3
throughput = {}
for in_flight in (1, 8, 32):
    start = time.perf_counter()
    chunks = asyncio.run(read_windows(window_urls, in_flight))
    throughput[in_flight] = sum(map(len, chunks)) / (time.perf_counter() - start)
```
::::

(course-orchestration-ch4)=
### 4 · Split: patches, windows and halos

**Core** · patchers, samplers, halo overhead · stages 1 · Discovery

A huge map is cut into sheets that each fit on a desk, with a margin copied from the neighbouring sheets so nothing on an edge is lost.

Builds on
: [2 · The jit boundary: where carriers convert](#course-orchestration-ch2)

Concepts
: spatial, temporal and spatiotemporal patching; regular, random and stratified samplers; halos sized by the widest operator; patch metadata recording where each patch came from; patch size against device memory.

Trade-offs
: Small patches fit any device and waste more on halos; large ones waste less and may not fit; random samplers suit training, regular grids suit inference.

Geoscience
: A $5490 \times 5490$ tile in 512-pixel patches is $11 \times 11 = 121$ patches; a 16-pixel halo for the point-spread function adds about 13 % ($544^2/512^2 - 1$); temporal windows of ten overpasses for persistence.

ML
: Training samplers are Split with randomness, and the split also decides whether train and test leak into each other.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: geopatcher SpatialPatcher and TemporalPatcher.

In GeoStack
: Split is step 5, today: geopatcher SpatialPatcher and TemporalPatcher.

Data structures
: [3 · Arrays](#course-data-structures-ch3); [18 · Multiscale structures](#course-data-structures-ch18); [20 · Distributed arrays](#course-data-structures-ch20)

Algorithms
: [2 · Scale and resolution](#course-algorithms-ch2); [6 · Rasters](#course-algorithms-ch6)

Databases
: none

Scaling out
: Patch size is the knob between device memory and halo overhead.
:::

:::{caution} Pitfall
Halos narrower than the widest operator; patch grids that leak test pixels into training.
:::

::::{exercise} Build
:label: course-orchestration-build-4
:nonumber:
Cut a tile into 512-pixel patches with a 16-pixel halo and check the overhead against the formula.
::::

::::{solution} course-orchestration-build-4
:class: dropdown
Cut a Permian tile into patches with a halo, and check the extra reading against the formula. P is the patch size and h the halo, both in pixels.

```python
# Shapes: H × W tile; P = 512 patch; h = 16 halo

# patch origins every P pixels; each patch reads P + 2h pixels per side   [px]
# (H, W) → N_patch × (P + 2h, P + 2h)
patches = [
    tile[max(i - 16, 0) : i + 512 + 16, max(j - 16, 0) : j + 512 + 16]
    for i in range(0, height, 512)
    for j in range(0, width, 512)
]

# overhead = ((P + 2h)² − P²) / P² = 4h / P + 4h² / P² ≈ 12.9 %   [–]
# → ()
overhead_formula = ((512 + 2 * 16) ** 2 - 512**2) / 512**2

# measured: pixels read over pixels in the tile   [–]
# → ()
overhead_measured = sum(p.size for p in patches) / (height * width) - 1
```
::::

(course-orchestration-ch5)=
### 5 · Apply: one operator over many patches

**Core** · map, executors, Amdahl · stages 1 · Discovery, 2 · Monitoring

An assembly line repeats one action on every item. Apply is that action, run over every patch, and how it runs (one by one, in threads, in processes, on a device) is a separate choice from the action itself.

Builds on
: [2 · The jit boundary: where carriers convert](#course-orchestration-ch2); [4 · Split: patches, windows and halos](#course-orchestration-ch4)

Concepts
: map as the unit of parallelism; the operator kept separate from the executor; sequential, thread, process and device executors; batching patches for a device; ordering and determinism of results; a failed patch that does not lose the rest.

Trade-offs
: The same operator should run under any executor. When reading, writing and glue are a tenth of the work, ten workers give at most about five times the speed.

Geoscience
: The matched filter over a scene's 121 patches, run sequentially while debugging and in threads in production, with no change to the filter.

ML
: Batched inference is Apply with a device as the executor.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: pipekit Map and ThreadMap; `geopatcher.run` `parallel_map`; `jax.vmap` for batches on a device.

In GeoStack
: Apply is step 6, today: geoops operators, `geopatcher.run` `parallel_map`, pipekit Map and ThreadMap.

Data structures
: [3 · Arrays](#course-data-structures-ch3); [4 · Carriers](#course-data-structures-ch4)

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Databases
: none

Scaling out
: Speed-up is capped by the serial fraction, whatever the worker count.
:::

:::{caution} Pitfall
Executors baked into the operator; results returned out of order; one failed patch failing the whole scene.
:::

::::{exercise} Build
:label: course-orchestration-build-5
:nonumber:
Run the filter over all patches with Map and with ThreadMap, and compare the speed-up with Amdahl's bound.
::::

::::{solution} course-orchestration-build-5
:class: dropdown
Run the filter over every patch one after another and on threads, and compare the speed-up with Amdahl's bound. f is the fraction of the work that runs in parallel and n the number of workers.

```python
# Shapes: N_patch patches; n workers; f the parallel fraction

# Map: one patch after another   [s]
# N_patch × (P, P) → N_patch × (P, P)
seconds_serial = time_call(lambda: list(map(score_patch, patches)))

# ThreadMap: n threads, numpy releases the GIL inside the filter   [s]
# N_patch × (P, P) → N_patch × (P, P)
with ThreadPoolExecutor(max_workers=8) as pool:
    seconds_threads = time_call(lambda: list(pool.map(score_patch, patches)))

# measured speed-up S = t₁ / t_n   [–]
# → ()
speedup = seconds_serial / seconds_threads

# Amdahl's bound S ≤ 1 / ((1 − f) + f / n)   [–]
# → ()
amdahl_bound = 1 / ((1 - parallel_fraction) + parallel_fraction / 8)
```
::::

(course-orchestration-ch6)=
### 6 · Combine: stitching and reducing

**Core** · overlap-add, halos cropped, mergeable reductions · stages 1 · Discovery, 4 · Analysis

Once the sheets of the map have been worked on separately, they are laid back together and blended where they overlap so no seam shows. Combining can also mean adding everything up into one number.

Builds on
: [5 · Apply: one operator over many patches](#course-orchestration-ch5)

Concepts
: overlap-add and window weighting; cropping halos; mergeable summaries for statistics; tree reductions across workers; handing combined outputs to Write (databases course); floating-point sums that depend on order.

Trade-offs
: Blending removes seams and costs memory for the weights; reductions in a different order give slightly different floating-point totals.

Geoscience
: Patch scores blended back into one seamless score map; scene background statistics merged from per-patch summaries.

ML
: Sliding-window inference with overlap; the gradient all-reduce of data-parallel training.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: geopatcher OverlapAdd and Mean aggregation.

In GeoStack
: Combine is step 7, today: `geopatcher.spatial.aggregation` OverlapAdd and Mean.

Data structures
: [3 · Arrays](#course-data-structures-ch3); [5 · Masks and flags](#course-data-structures-ch5)

Algorithms
: [1 · Quantities](#course-algorithms-ch1); [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Databases
: none

Scaling out
: Reductions scale as trees, with depth growing as the logarithm of the number of parts.
:::

:::{caution} Pitfall
Seams from unweighted stitching; totals that change with the reduction order.
:::

::::{exercise} Build
:label: course-orchestration-build-6
:nonumber:
Blend the patches back with overlap-add, and show the seams that plain stitching leaves.
::::

::::{solution} course-orchestration-build-6
:class: dropdown
Blend scored patches back into one map with overlap-add, and compare with plain stitching. $w$ is a taper window, $s_k$ patch $k$'s scores, $S$ their weighted sum and $W$ the summed weights.

```python
# Shapes: N_patch scored patches of (P + 2h)²; H × W output

# a weight window w that tapers to 0 at the patch edge   [–]
# → (P + 2h, P + 2h)
taper = np.outer(np.hanning(544), np.hanning(544))

# overlap-add: S = Σ_k w ⊙ s_k and W = Σ_k w, each placed at its origin   [ppm m, –]
# N_patch × (P + 2h)² → (H, W), (H, W)
weighted_sum = np.zeros((height, width))
weight_total = np.zeros((height, width))
for (i, j), score in zip(origins, scored_patches):
    weighted_sum[i : i + 544, j : j + 544] += taper * score
    weight_total[i : i + 544, j : j + 544] += taper

# blended score α̂ = S / W, no seams   [ppm m]
# (H, W), (H, W) → (H, W)
blended = weighted_sum / np.maximum(weight_total, 1e-12)

# plain stitching: each patch's centre P × P pasted in; seams where neighbours disagree
# N_patch × (P + 2h)² → (H, W)
stitched = paste_centres(scored_patches, origins, halo=16)
```
::::

(course-orchestration-part-3)=
## Part III · Parallel runtimes

The ways Apply actually runs in parallel: threads, processes and async on one machine, accelerators, task graphs across machines, and the places those machines live.

(course-orchestration-ch7)=
### 7 · Threads, processes and async

**Core** · the GIL, pools, event loops · stages 1 · Discovery

One cook can stir a pot while the oven heats (async), several cooks can share one kitchen (threads), or each can have a kitchen of their own (processes). Which helps depends on what is slow.

Builds on
: [1 · The machine: CPU, GPU, memory and I/O](#course-orchestration-ch1)

Concepts
: the global interpreter lock and which libraries release it; thread pools and process pools; async and event loops; pickling and the cost of sending data to processes; shared memory; free-threaded Python, named only.

Trade-offs
: Threads share memory and contend for the lock in pure Python; processes are isolated and pay in memory and serialisation; async is the cheapest way to wait.

Geoscience
: Downloads in async, NumPy filters in threads, a pure-Python geometry loop in processes.

ML
: Data-loader workers are processes, and their memory multiplies with the worker count.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: asyncio; `concurrent.futures` thread and process pools.

In GeoStack
: pipekit ThreadMap is in the stack today; process and async executors are not described.

Data structures
: [1 · Memory and layout](#course-data-structures-ch1)

Algorithms
: none

Databases
: none

Scaling out
: Processes multiply memory; threads and async do not.
:::

:::{caution} Pitfall
Threads for pure-Python arithmetic; processes that copy the whole scene to every worker.
:::

::::{exercise} Build
:label: course-orchestration-build-7
:nonumber:
Run downloads in async, filters in threads and a pure-Python step in processes, and explain which wins where.
::::

::::{solution} course-orchestration-build-7
:class: dropdown
Download Permian scenes with async, run numpy filters on threads and a pure-Python step in processes, each where it fits.

```python
# Shapes: N_scene scenes; downloads, numpy filters, one pure-Python step

# downloads wait on the network: async, one thread, many in flight   [s]
# N_scene urls → N_scene files
files = asyncio.run(download_all(scene_urls, in_flight=16))

# numpy filters release the GIL: threads share memory, no copies   [s]
# N_scene × (N_b, H, W) → N_scene × (H, W)
with ThreadPoolExecutor(max_workers=8) as pool:
    scores = list(pool.map(matched_filter_numpy, files))

# pure-Python polygon tracing holds the GIL: processes, at the cost of pickling   [s]
# N_scene × (H, W) → N_scene lists of polygons
with ProcessPoolExecutor(max_workers=8) as pool:
    outlines = list(pool.map(trace_outlines, scores))
```
::::

(course-orchestration-ch8)=
### 8 · Accelerators: vmap, sharding and many devices

**Core** · batching, device meshes, collectives · stages 1 · Discovery, 5 · Reprocess

A GPU is a drill sergeant with ten thousand soldiers who all do the same thing at once. Give it one large uniform task, not many small different ones.

Builds on
: [2 · The jit boundary: where carriers convert](#course-orchestration-ch2); [5 · Apply: one operator over many patches](#course-orchestration-ch5)

Concepts
: batching with vmap; sharding arrays over a device mesh; data, model and pipeline parallelism; collectives (all-reduce, all-gather); host-to-device transfer; memory limits and rematerialisation.

Trade-offs
: Batching raises throughput and memory together; sharding scales until communication dominates; a batch that does not fit is split or rematerialised.

Geoscience
: All 121 patches of a scene filtered in one vmapped call; a year of scenes sharded across four GPUs by time.

ML
: Every modern training run; batched inference.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: `jax.vmap`, `jax.jit` with shardings, `shard_map`.

In GeoStack
: Pytrees and plain arrays are the carriers inside jit; device layouts and sharding are not yet described in the docs.

Data structures
: [20 · Distributed arrays](#course-data-structures-ch20)

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Databases
: none

Scaling out
: Devices scale until communication dominates.
:::

:::{caution} Pitfall
Host-to-device copies inside the loop; batches larger than device memory; communication that costs more than the work.
:::

::::{exercise} Build
:label: course-orchestration-build-8
:nonumber:
vmap the filter over a scene's patches, then shard a month of scenes across the available devices.
::::

::::{solution} course-orchestration-build-8
:class: dropdown
Batch the filter over a scene's patches with vmap, then spread a month of scenes over the available devices. $T$ is the number of scenes and $N_{\mathrm{dev}}$ of devices.

```python
# Shapes: N_patch patches of (N_b, P, P); T scenes in a month; N_dev devices

# vmap: the per-patch filter becomes one batched kernel   [ppm m]
# (N_patch, N_b, P, P) → (N_patch, P, P)
scores = jax.vmap(score_patch)(patch_batch)

# a mesh over the devices; scenes split along the first axis
# → Mesh
mesh = jax.make_mesh((jax.device_count(),), ("scenes",))

# shard the month: each device holds T / N_dev scenes   [µW cm⁻² sr⁻¹ nm⁻¹]
# (T, N_b, H, W) → sharded (T, N_b, H, W)
month = jax.device_put(month_cube, NamedSharding(mesh, P("scenes")))

# jit follows the sharding: each device scores its own scenes   [ppm m]
# sharded (T, N_b, H, W) → sharded (T, H, W)
month_scores = jax.jit(jax.vmap(matched_filter))(month)
```
::::

(course-orchestration-ch9)=
### 9 · Task graphs and distributed runtimes

*Elective* · futures, lazy graphs, schedulers · stages 1 · Discovery, 2 · Monitoring, 3 · Attribution, 4 · Analysis

A wedding planner writes down which jobs depend on which (the cake before the cutting, the hall before the guests) and hands each job to a helper as soon as it can start. Task graphs do that for computation.

Builds on
: [5 · Apply: one operator over many patches](#course-orchestration-ch5)

Concepts
: tasks, futures and dependencies; lazy graphs and their optimisation (fusion, culling); schedulers and work stealing; distributed memory and spilling to disk; graphs too large to schedule; Dask and Ray, named only.

Trade-offs
: Graphs express any workflow and pay a scheduling overhead per task; millions of tiny tasks cost more to schedule than to run.

Geoscience
: A lazy graph per job: scene tasks for discovery, site tasks for monitoring, a join for attribution, and basin reductions for analysis.

ML
: Hyperparameter search and reinforcement learning on distributed task runtimes.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: Dask with xarray, and Ray, named rather than toured.

In GeoStack
: Not described in the GeoStack docs; pipekit pipelines would lower to such a graph.

Data structures
: [16 · Graphs and union-find](#course-data-structures-ch16)

Algorithms
: [7 · Graphs](#course-algorithms-ch7); [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Databases
: [11 · Query processing](#course-databases-ch11)

Scaling out
: The scheduler's overhead per task sets the smallest useful task.
:::

:::{caution} Pitfall
Millions of tiny tasks; graphs that pull all data to one worker; laziness that hides the cost until compute.
:::

::::{exercise} Build
:label: course-orchestration-build-9
:nonumber:
Express the basin study as a Dask graph and find its critical path.
::::

::::{solution} course-orchestration-build-9
:class: dropdown
Write the basin study as a Dask graph and find its critical path, the longest chain of tasks that must run one after another.

```python
# Shapes: N_scene scenes × 3 baselines; tasks read, score, label, rate, total

# one delayed task per (scene, baseline, step): a graph, not yet run
# → N_task nodes
rates = []
for scene in scenes:
    for baseline in baselines:
        cube = dask.delayed(read_scene)(scene)
        score = dask.delayed(score_scene)(cube, baseline)
        plumes = dask.delayed(label_plumes)(score)
        rates.append(dask.delayed(estimate_rates)(plumes, scene.wind))

# the basin total depends on every rate: the graph's sink   [t yr⁻¹]
# → node
basin_total = dask.delayed(sum_inventory)(rates)

# critical path: the longest chain of dependent tasks bounds the wall time   [s]
# graph → ()
critical_seconds = critical_path_length(basin_total.dask, task_seconds)
```
::::

(course-orchestration-ch10)=
### 10 · Where it runs: laptop, HPC and cloud batch

*Elective* · queues, containers, cost per node-hour · stages 1 · Discovery, 2 · Monitoring, 5 · Reprocess

You can cook at home, book a slot in a shared professional kitchen, or rent kitchens by the hour. Each has its own rules about queues, cost and what you may bring.

Builds on
: [7 · Threads, processes and async](#course-orchestration-ch7); [9 · Task graphs and distributed runtimes](#course-orchestration-ch9)

Concepts
: laptops and workstations; HPC schedulers (Slurm), MPI and shared filesystems; cloud batch (Azure ML, Kubernetes jobs, AWS Batch), containers and images; spot and pre-emptible capacity; moving compute to the data.

Trade-offs
: HPC is cheap per hour and slow to queue, with fast shared disks; the cloud is elastic and costs egress and attention; a laptop is free until it is the bottleneck.

Geoscience
: Discovery and monitoring as cloud batch near the scene buckets; attribution and analysis as small jobs near the database; training on GPUs wherever they are cheapest.

ML
: Spot GPUs for training with checkpoints; HPC for large simulations.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: Slurm and MPI; Azure ML and Kubernetes jobs; containers built in engineering chapter 16.

In GeoStack
: Not described in the docs: the stack is library-level and leaves the platform open.

Data structures
: [20 · Distributed arrays](#course-data-structures-ch20)

Algorithms
: [24 · Parallel and streaming algorithms](#course-algorithms-ch24)

Databases
: [20 · Object storage](#course-databases-ch20); [24 · Distributed databases](#course-databases-ch24)

Scaling out
: Queues and quotas set how far a study can fan out.
:::

:::{caution} Pitfall
Data in one cloud and compute in another; jobs that assume a shared filesystem that is not there.
:::

::::{exercise} Build
:label: course-orchestration-build-10
:nonumber:
Run the study as a Slurm array and as cloud batch, and compare queue time, wall time and cost.
::::

::::{solution} course-orchestration-build-10
:class: dropdown
Run the study as a Slurm array on HPC and as a cloud batch job, and compare queue time, wall time and cost.

```python
# Shapes: N_task = 12,000 tasks; one array job or one batch job

# Slurm array: one task index per element, %200 at most at once
# → script
slurm_script = """#!/bin/bash
#SBATCH --array=0-11999%200
#SBATCH --cpus-per-task=4 --mem=16G --time=00:30:00
python run_scene.py --index $SLURM_ARRAY_TASK_ID
"""

# cloud batch: the same container, N_task tasks, parallelism 200
# → job
job = batch_client.submit(
    image="methane-detector:1.4.2",
    command=["python", "run_scene.py", "--index", "$TASK_INDEX"],
    task_count=12_000,
    parallelism=200,
)

# cost = N_task × t_task × price per core-hour × cores   [€]
# → ()
cloud_cost = 12_000 * task_hours * price_per_core_hour * 4
```
::::

(course-orchestration-part-4)=
## Part IV · Pipelines

The orchestrate shelf: composing operators into pipelines, scheduling and backfilling them, caching what does not need to run again, and cycling models that feed their own output back in.

(course-orchestration-ch11)=
### 11 · Pipelines as composed operators

**Core** · one signature, configs, registries · stages 1 · Discovery, 2 · Monitoring, 3 · Attribution, 4 · Analysis

Bricks snap together because every brick has the same studs. Pipelines compose because every step has the same signature: a carrier in, a carrier out, its settings declared.

Builds on
: [5 · Apply: one operator over many patches](#course-orchestration-ch5)

Concepts
: operators with one signature; composition and branching; configuration kept separate from code, so a config never reaches a function; registries of operators, models and pipelines; serialising a pipeline; checking carriers between steps.

Trade-offs
: A strict signature makes steps swappable and costs some boilerplate; registries make pipelines findable and need versioning like data.

Geoscience
: Four pipelines as composed operators: discovery (load, mask, filter, label, outline), monitoring (site windows, frame by frame), attribution (match, link, notify), analysis (rates, persistency, totals), each registered with a name and version.

ML
: scikit-learn pipelines and model registries are the same idea.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: pipekit composition, Map and ThreadMap; registries.

In GeoStack
: pipekit sits in Core with named arrays and kernels written against one Signature; versioned registries of operators and pipelines are planned.

Data structures
: none

Algorithms
: none

Databases
: [18 · Versioning](#course-databases-ch18); [21 · Array stores and Icechunk](#course-databases-ch21)

Scaling out
: The pipeline is the unit that scales; its steps should not need to know how far.
:::

:::{caution} Pitfall
Configuration leaking into functions; registered pipelines with no version.
:::

::::{exercise} Build
:label: course-orchestration-build-11
:nonumber:
Compose the four pipelines as registered, versioned operators.
::::

::::{solution} course-orchestration-build-11
:class: dropdown
Compose the detector as one pipeline of named steps and register it with a version. $\circ$ is composition: $(g \circ f)(x) = g(f(x))$.

```python
# Shapes: one Permian scene in, plumes with rates out

# the detector as composed operators: D = rate ∘ label ∘ score ∘ mask ∘ read
# scene id → table of plumes
detector = Pipeline(
    [
        ("read", ReadScene()),
        ("mask", CloudMask(threshold=0.4)),
        ("score", MatchedFilter(window_um=(2.10, 2.45))),
        ("label", LabelPlumes(tau_low=300.0, tau_high=600.0)),
        ("rate", IMERate(wind="era5")),
    ]
)

# register it with a name and version, so every output can name its producer
# → registry entry
registry.register(name="permian-detector", version="1.4.2", pipeline=detector)
```
::::

(course-orchestration-ch12)=
### 12 · Orchestration: DAGs, schedules and backfills

**Core** · partitions, triggers, backfills · stages 1 · Discovery, 2 · Monitoring, 3 · Attribution, 4 · Analysis, 5 · Reprocess

A railway timetable runs every service on time, knows which trains wait for which connections, and runs extra trains to catch up after a strike. Workflow orchestrators run pipelines the same way.

Builds on
: [9 · Task graphs and distributed runtimes](#course-orchestration-ch9); [11 · Pipelines as composed operators](#course-orchestration-ch11)

Concepts
: workflow DAGs of pipelines; schedules and event triggers; partitions and backfills; dependencies on data, not only on tasks; concurrency limits; orchestrators named only (Prefect, Airflow, Dagster).

Trade-offs
: An orchestrator buys visibility, retries and backfills for one more service to run; cron and a script go a long way for one team.

Geoscience
: New scenes trigger discovery; a watched site's overpass or a geostationary frame triggers monitoring; a confirmed plume triggers attribution and a notification; a nightly schedule runs analysis; a new model version backfills all four.

ML
: Scheduled retraining; feature pipelines with backfills.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: cron; Prefect, Airflow and Dagster, named.

In GeoStack
: The orchestrate shelf is drawn as a box of its own in the data-engineering lens; schedules and triggers are not yet described.

Data structures
: [16 · Graphs and union-find](#course-data-structures-ch16)

Algorithms
: [7 · Graphs](#course-algorithms-ch7)

Databases
: [17 · Transactions](#course-databases-ch17); [18 · Versioning](#course-databases-ch18)

Scaling out
: Partitions are the unit of scheduling and of backfill.
:::

:::{caution} Pitfall
Schedules with no backfill plan; overlapping partitions; triggers that fire twice.
:::

::::{exercise} Build
:label: course-orchestration-build-12
:nonumber:
Write the DAGs: triggers for discovery and monitoring, an event for attribution, a schedule for analysis, and a backfill for a new model version.
::::

::::{solution} course-orchestration-build-12
:class: dropdown
Run the detector on each new Permian granule as it arrives, and backfill a year under a new baseline.

```python
# Shapes: one run per new granule; a backfill of 365 days

# event trigger: each new granule in the bucket starts one run
# granule key → run
@flow(name="permian-detector")
def on_new_granule(granule_key: str, baseline: str = "v2"):
    plumes = detect(granule_key, baseline)
    publish(plumes)


# backfill: one run per day of the year under the new baseline   [runs]
# 365 dates → 365 runs
for day in pd.date_range("2025-01-01", "2025-12-31", freq="D"):
    for granule_key in granules_on(day):
        on_new_granule.submit(granule_key, baseline="v3")
```
::::

(course-orchestration-ch13)=
### 13 · Caching and incremental recompute

**Core** · content-addressed results, invalidation · stages 5 · Reprocess

A good student keeps solved homework and only redoes the problems whose questions changed. Caching keeps results keyed by exactly what produced them, so a rerun only does new work.

Builds on
: [11 · Pipelines as composed operators](#course-orchestration-ch11)

Concepts
: memoising pure steps; content-addressed keys; invalidation when code, config or inputs change; incremental recompute over partitions; where caches live (memory, disk, object storage); eviction and LRU.

Trade-offs
: Caching saves reruns and costs storage plus the discipline of pure steps; a key that misses an input returns stale results without a word.

Geoscience
: Masks and background statistics cached per scene and code version, so changing the threshold reruns only the last steps; a new baseline invalidates everything downstream of the retrieval.

ML
: Cached preprocessed datasets and feature caches.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: `functools.cache` and joblib Memory, named; object storage as a shared cache.

In GeoStack
: Caching is on the orchestrate shelf; its design is not yet written.

Data structures
: [12 · Hash tables](#course-data-structures-ch12)

Algorithms
: [3 · Strings and hashing](#course-algorithms-ch3)

Databases
: [20 · Object storage](#course-databases-ch20)

Scaling out
: The cache hit rate decides how much of a rerun is free.
:::

:::{caution} Pitfall
Keys that miss an input; caches that grow for ever; impure steps cached as if pure.
:::

::::{exercise} Build
:label: course-orchestration-build-13
:nonumber:
Cache masks and statistics by content key, and show that changing the threshold reruns only the last steps.
::::

::::{solution} course-orchestration-build-13
:class: dropdown
Cache each step's output under a key built from its inputs, code and parameters, so changing the threshold reruns only the last step. $\tau$ is the detection threshold.

```python
# Shapes: one scene; steps mask, statistics, score, threshold

# key = h(inputs, code version, parameters): same key ⇒ same output   [256 bit]
# → str
def cache_key(step, inputs, params):
    payload = json.dumps([step.name, step.version, inputs, params], sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()


# run a step only on a cache miss
# key → output
def cached(step, inputs, params):
    key = cache_key(step, inputs, params)
    if key not in store:
        store[key] = step(inputs, **params)
    return store[key]


# changing τ changes only the threshold step's key: mask and statistics are hits
# → dict of outputs
mask = cached(cloud_mask, scene_key, {"threshold": 0.4})
stats = cached(background_stats, mask, {})
score = cached(matched_filter, stats, {})
plumes = cached(threshold, score, {"tau": 700.0})
```
::::

(course-orchestration-pw-v3)=
::::::{dropdown} The plume watch · Pipelines with a content address

*A pipeline is named by a hash of what it is* · plume-watch stages: Detect

A Git commit is named by a hash of its contents, so two people with the same commit hash have the same code, whatever they called their branches. A pipeline can be named the same way, if the pipeline is data: a graph of operators, each with its parameters, that serialises to text.

**Concepts**

- **A pipeline as data.** When every step is an operator whose state is its class and its JSON-able parameters, the whole graph serialises to JSON and rebuilds from it.
- **Its content hash.** Write s\_p for the state of pipeline p (every operator's class, module and parameters, and the graph's wiring) and json for serialisation with sorted keys. Its identity is

```{math}
h(p) = \mathrm{SHA256}\big(\mathrm{json}(s_p)\big)
```

Change one threshold and h(p) changes; rebuild the same graph anywhere and h(p) is the same.

- **Split around what does not serialise.** A neural network's weights are not JSON. Keep the chain in three parts: p\_pre (hashable), the model (hashed by the registry, [Models: bytes, promotion and training records](#course-orchestration-pw-v5)), p\_post (hashable). The scene task's recipe combines them.
- **Estimates are outputs, not state.** The matched filter's background mean μ and covariance Σ are computed from each scene; if an operator stored them in its state, its hash would change every scene and identify nothing.
- **A round-trip guard.** A test asserts h(loads(dumps(p))) = h(p) for every operator a pipeline uses. If an operator keeps a closure or an array in its state, the test fails before the hash is trusted.

**Trade-offs**

| Pipeline identity | Gains | Costs |
| --- | --- | --- |
| hash of the operator graph | exact; computed, not attached | every operator must serialise cleanly |
| git commit of the pipeline code | no extra work | changes when unrelated code changes; misses runtime parameters |
| hash of the config file | simple | misses defaults set in code |
| a version string | readable | nobody bumps it |

**Example**

```python
import geoops as gz
import pipekit_ops as pk
from radtrax import geo as rg

# Shapes: C bands; H × W swath pixels

# today (pipekit-ops)
radiance, flags = pk.Input("radiance"), pk.Input("l2a_mask")
# today (geoops)
# Mq = cloud ∨ cirrus ∨ water, then dilated
# (F, H, W) → (H, W) bool
quality_mask = gz.DilateMask(iterations=3)(gz.EMITL2AMask()(flags))
# not pinned (radtrax)
# ΔX = tᵀΣ⁻¹(L − μ) / tᵀΣ⁻¹t, μ and Σ estimated per column, not stored
# (C, H, W) → (H, W)
enhancement = rg.ColumnEnhancement(gas="CH4", window=32)(radiance)
# today (pipekit-ops)
pre = pk.Graph(
    inputs={"radiance": radiance, "l2a_mask": flags},
    outputs={"enhancement": enhancement, "quality_mask": quality_mask},
)

# today (pipekit-ops)
# h(p_pre) = SHA256(json(s_pre))
h_pre = pk.pipeline_hash(pre)


def test_pre_round_trips():
    # today (pipekit-ops)
    assert pk.pipeline_hash(pk.loads(pk.dumps(pre))) == h_pre
```

:::{caution} Pitfall
A parameter given as a NumPy float, a tuple or a `Path` may serialise differently on another machine or library version, so two identical pipelines get two hashes. Keep operator parameters to plain JSON types (numbers, strings, lists, dicts), and pin the serialiser with the hash.
:::

::::{exercise} Plume watch
:label: course-orchestration-pw-v3-ex
:nonumber:
The team wants the threshold τ to differ per site. Should τ be a parameter of the post chain (so each site has its own h\_post) or an input passed at run time (so one h\_post serves all sites)? What does each choice mean for reprocessing when one site's τ changes?
::::

::::{solution} course-orchestration-pw-v3-ex
:class: dropdown
A parameter of the chain. Then each site's post chain has its own h\_post, and changing one site's τ changes only that site's hash, so only that site's scenes rerun. Passed as a run-time input, τ is invisible to h\_post: either it must be recorded separately (another ingredient to version) or a change goes unnoticed and nothing reruns. Anything that changes outputs belongs inside what is hashed.
::::

::::::

(course-orchestration-ch14)=
### 14 · Cycling: assimilation loops and checkpoints

*Elective* · cycles, late data, restarts · stages 2 · Monitoring

A weather forecast is never finished: every few hours new observations arrive, the model is nudged towards them, and it runs forward again. Cycling is a pipeline that feeds its own output back in.

Builds on
: [11 · Pipelines as composed operators](#course-orchestration-ch11); [12 · Orchestration: DAGs, schedules and backfills](#course-orchestration-ch12)

Concepts
: cycles, windows and lags; state checkpoints and restarts; late observations; rerunning past cycles; long-running loops and their monitoring; a cycle as a partitioned workflow.

Trade-offs
: Frequent checkpoints make restarts cheap and cost storage; strict ordering keeps the state right and limits parallelism to inside each cycle.

Geoscience
: Monitoring as a cycle: each site's persistency state carried from frame to frame, checkpointed so a failure resumes rather than restarts.

ML
: Online learning and continual training.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: pipekit-cycle; checkpoints in Zarr or Icechunk.

In GeoStack
: pipekit-cycle is used today for the ocean and calibration applications.

Data structures
: [21 · PDE structures](#course-data-structures-ch21)

Algorithms
: [12 · Recursions over time](#course-algorithms-ch12)

Databases
: [6 · Model runs and states](#course-databases-ch6); [18 · Versioning](#course-databases-ch18); [21 · Array stores and Icechunk](#course-databases-ch21)

Scaling out
: Cycles are sequential; the parallelism lives inside each cycle.
:::

:::{caution} Pitfall
A late observation that silently changes a past cycle; checkpoints that miss part of the state.
:::

::::{exercise} Build
:label: course-orchestration-build-14
:nonumber:
Cycle a source's persistence model through a year of overpasses with a checkpoint each cycle, and restart from the middle.
::::

::::{solution} course-orchestration-build-14
:class: dropdown
Cycle one source's persistence model through a year of overpasses with a checkpoint each cycle, and restart from the middle. m and P are the state's mean and variance.

```python
# Shapes: T overpasses of one source over a year; state (m, P)

# one cycle: forecast to the next overpass, then update with its evidence
# (m, P) → (m, P)
state = initial_state
for t, overpass in enumerate(overpasses):
    state = kalman_update(kalman_forecast(state, overpass.time), overpass)

    # checkpoint each cycle: state and cycle number, written atomically
    # → file
    write_atomic(f"checkpoints/source_P0412/{t:04d}.json", {"cycle": t, **state})

# restart from the middle: load the latest checkpoint, continue from cycle t + 1
# → (m, P)
latest = load_latest("checkpoints/source_P0412/")
for overpass in overpasses[latest["cycle"] + 1 :]:
    state = kalman_update(kalman_forecast(latest, overpass.time), overpass)
```
::::

(course-orchestration-part-5)=
## Part V · Reliability

What makes thousands of runs trustworthy: surviving failure without double counting, recording enough to rerun anything, and watching throughput, errors and cost.

(course-orchestration-ch15)=
### 15 · Failure: retries, idempotence and partial runs

**Core** · backoff, dead letters, atomic outputs · stages 1 · Discovery, 5 · Reprocess

In any batch of thousands of jobs, some fail: a node dies, a granule is corrupt, a request times out. Good systems expect it, retry what is worth retrying, and never count anything twice.

Builds on
: [12 · Orchestration: DAGs, schedules and backfills](#course-orchestration-ch12)

Concepts
: transient versus permanent failures; retries with backoff and jitter; timeouts; idempotent tasks and atomic outputs; dead-letter lists for poison inputs; resuming partial runs; checkpoints inside long tasks.

Trade-offs
: Retrying everything wastes time on permanent failures; retrying nothing turns every blip into a failed study.

Geoscience
: A corrupt granule goes to the dead-letter list while the other 729 scenes finish; outputs are committed only when a scene is complete (databases chapters 17 and 21), so a crash leaves nothing half written.

ML
: Pre-empted training jobs resume from checkpoints.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: tenacity, named; orchestrator retries; Icechunk commits for atomic outputs.

In GeoStack
: Commit through Icechunk is proposed in the data-engineering lens; retries are not yet described.

Data structures
: none

Algorithms
: none

Databases
: [17 · Transactions](#course-databases-ch17); [21 · Array stores and Icechunk](#course-databases-ch21)

Scaling out
: Failure probability grows with the task count, so reliability must grow with it.
:::

:::{caution} Pitfall
Retrying permanent errors; outputs that double-count on retry; no record of what failed.
:::

::::{exercise} Build
:label: course-orchestration-build-15
:nonumber:
Make 1 % of tasks fail, and show that retries, a dead-letter list and atomic commits keep the study correct.
::::

::::{solution} course-orchestration-build-15
:class: dropdown
Make 1 % of tasks fail, and show that retries, a dead-letter list and atomic commits keep the study correct. k is the attempt number.

```python
# Shapes: N_task tasks; failure probability 1 %; up to 3 retries

# retry with exponential backoff: wait 2ᵏ s before attempt k + 1   [s]
# task → result or dead letter
def run_with_retries(task, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            return task()
        except TransientError:
            time.sleep(2**attempt)
    dead_letters.append(task.id)
    return None


# atomic commit: write to a temporary key, then rename, so readers never see half
# result → object
def commit(result, key):
    temporary = f"{key}.tmp-{uuid4()}"
    store.put(temporary, result)
    store.rename(temporary, key)


# P(task still fails after 3 attempts) = 0.01³ = 10⁻⁶   [–]
# → ()
p_dead = 0.01**3
```
::::

(course-orchestration-pw-v7)=
::::::{dropdown} The plume watch · Scheduling that is safe to repeat

*Whether work is done is a query, so reruns are safe* · plume-watch stages: Ingest, Detect

A good postal clerk stamps each letter once, however many times it is handed over. A monitoring flow is handed the same scenes again and again: a retry after a timeout, tomorrow's lookback window overlapping today's, a backfill after a model change. If "have I done this?" has one exact answer, all of these are the same operation.

**Concepts**

- **The unit of work and its key.** The unit is a scene; its key is the scene plus the identity of everything that would change its result. Combine the [Pipelines with a content address](#course-orchestration-pw-v3) and [Models: bytes, promotion and training records](#course-orchestration-pw-v5) identities and the configuration into one recipe identity:

```{math}
h_\mathrm{chain} = \mathrm{SHA256}\big(h_\mathrm{pre} \,\Vert\, h_\mathrm{model} \,\Vert\, h_\mathrm{post} \,\Vert\, h(\kappa)\big)
```

- **A watermark derived from data.** "Done" means: a succeeded run of the recipe h\_chain read this scene. It is a lineage query, so it is right after crashes, redeploys and runs started outside the scheduler.
- **Lookback catches late arrivals.** Each morning searches the last N days and processes what is not done; a granule published three days late is simply new.
- **Retries are for the work, not its side effects.** A retried task must not notify twice. Side effects (emails, alerts) happen in their own step, keyed by the thing they are about, and check whether they already happened.
- **One failure is a failed unit, not a failed morning.** Each scene succeeds or fails alone, and its failure is a recorded run with its error.
- **Backfill is the same flow over past dates.** The watermark makes it do only missing work.

**Trade-offs**

| "Done" lives in | Gains | Costs |
| --- | --- | --- |
| lineage records (a query) | exact; survives everything | a query per batch |
| the orchestrator's result cache | free with the tool | pruned; tool-bound; blind to runs outside it |
| a `processed` flag on the input | simple | wrong the day the recipe changes |
| marker files next to outputs | no database | races; no history |

**Example**

```python
# not pinned (prefect)
@task(retries=2, retry_delay_seconds=300)
def process_scene(item, recipe_id) -> int:
    run = tracker.start_run(item.id, {"recipe_id": recipe_id})
    try:
        ...  # load, pre, apply, post, record: one transaction for the rows
        tracker.end_run(run, "succeeded")
    except Exception as error:
        tracker.end_run(run, "failed", error=repr(error))
        raise


# not pinned (prefect)
@flow
def daily(day: date):
    recipe_id = db.upsert_recipe(content_hash=h_chain, ...)       # one row per h_chain
    items = stac_search(site, day - timedelta(days=7), day)       # the lookback
    todo = [i for i in items if i.id not in db.scenes_done(recipe_id, items)]
    process_scene.map(todo, recipe_id, return_state=True)          # failures stay per scene
```

What each kind of change does, because each changes exactly one identity:

| Change | What moves | What runs again |
| --- | --- | --- |
| same day, run twice | nothing | nothing |
| a late granule | a new scene | that scene |
| a new model promoted | h\_model, so h\_chain | every scene in the window |
| one site's τ | that site's h\_post, so its h\_chain | that site's scenes |
| a library upgrade, same configuration | nothing (versions differ in the run record) | nothing |

:::{caution} Pitfall
A lookback window shorter than the provider's publication delay. If EMIT granules can appear up to five days late and the lookback is three, some scenes are never seen. Measure the delay from the catalogue (acquisition time vs. first-seen time) and set the lookback above its tail.
:::

::::{exercise} Plume watch
:label: course-orchestration-pw-v7-ex
:nonumber:
The last row of the table says a library upgrade reruns nothing. When is that wrong, and how should the pipeline notice?
::::

::::{solution} course-orchestration-pw-v7-ex
:class: dropdown
When the upgrade changes results without changing any operator's parameters, for example a bug fix inside the matched filter. h\_pre is computed from the graph's state, so it stays the same. Two defences: include the versions of the packages that define the numbers in the chain's identity (at the cost of rerunning on every upgrade), or keep them out and run a regression check in CI that compares outputs on a fixed set of scenes before and after; a difference is then a deliberate decision to bump the recipe.
::::

::::::

(course-orchestration-ch16)=
### 16 · Reproducibility and provenance

**Core** · run records, seeds, provenance · stages 5 · Reprocess

A lab notebook records the recipe, the batch of reagents and the date, so anyone can repeat the experiment. A run record does the same for a computation.

Builds on
: [13 · Caching and incremental recompute](#course-orchestration-ch13)

Concepts
: recording the environment and image a run used (making them is engineering chapters 3 and 16); seeds and determinism on accelerators; run records and provenance graphs; outputs linked to input snapshots (databases chapters 18 and 21); what reproducible can promise across hardware.

Trade-offs
: Bitwise reproducibility across GPUs is expensive and often impossible; recording enough to explain differences is cheap and essential.

Geoscience
: Every detection product records the code commit, container digest, detector config, granule ids and baseline, so a reviewer can rerun one scene a year later.

ML
: Experiment trackers; model cards that cite data and code versions.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: run records in a database, citing the lockfile hash and image digest from the engineering course.

In GeoStack
: Run records would link to the product catalogue and to Icechunk snapshots, both proposed.

Data structures
: none

Algorithms
: [3 · Strings and hashing](#course-algorithms-ch3)

Databases
: [18 · Versioning](#course-databases-ch18); [21 · Array stores and Icechunk](#course-databases-ch21); [23 · Catalogues](#course-databases-ch23)

Scaling out
: Run records grow with runs, so provenance must be queryable (databases course).
:::

:::{caution} Pitfall
Unpinned dependencies; seeds set in one place and not another; promising bitwise reproducibility across hardware.
:::

::::{exercise} Build
:label: course-orchestration-build-16
:nonumber:
Rerun one scene from its run record a month later, and explain any difference.
::::

::::{solution} course-orchestration-build-16
:class: dropdown
Rerun one Permian scene from its run record a month later, and explain any difference. Q is a rate.

```python
# Shapes: one run record; one scene

# the run record: everything needed to rerun
# → dict
record = json.loads(Path("runs/2026-06-12/scene_007.json").read_text())

# rerun with the recorded code, configuration and inputs
# → table of plumes
rerun = run_pipeline(
    code_version=record["code_version"],
    config=record["config"],
    inputs=record["inputs"],
    environment=record["lockfile"],
)

# difference from the stored output   [kg h⁻¹]
# → ()
max_rate_difference = (rerun.rate_kg_h - load_output(record).rate_kg_h).abs().max()
```
::::

(course-orchestration-pw-v1)=
::::::{dropdown} The plume watch · The five ingredients of a run

*A run has five ingredients; each needs an identity* · plume-watch stages: all stages

A recipe card says "flour, eggs, the usual oven". To bake the same cake next year you need which flour, which eggs, which oven setting, and which edition of the recipe. A run is the same: name each ingredient precisely enough that a stranger could fetch exactly it.

**Concepts**

Write one morning's run on scene s as a function of five ingredients:

```{math}
r : (\mathcal{D}_s,\; p_\mathrm{pre},\; \theta,\; p_\mathrm{post},\; \kappa) \mapsto \big(\Delta X,\; p,\; \{\hat{y}_k\}_{k=1}^{K}\big)
```

Here 𝒟\_s is the scene's data (radiance L and quality flags), p\_pre the chain before the model (quality masks and the matched filter), θ the detector's weights, p\_post the chain after it (threshold, labelling, vetting), and κ the deployment configuration (sites, thresholds, lookback). The outputs are the enhancement map ΔX, the probability map p and the K candidate masks ŷ\_k. Code and library versions are a sixth, quieter ingredient, recorded rather than chosen.

- **Versioning** gives each ingredient an ID that changes when, and only when, its content changes.
- **Provenance** stores those IDs on every output.
- **A name is not an ID.** A path (`patches.zarr`), a tag (`production`) or a file (`conf.yaml`) can point at different contents tomorrow. An ID cannot.

| Ingredient | Changes when | Versioned by | Its ID |
| --- | --- | --- | --- |
| data 𝒟\_s | a scene arrives, or a provider reprocesses one | array store commits ([Versioned arrays](#course-databases-pw-v4)) | snapshot ID |
| chain p\_pre, p\_post | an operator or a parameter changes | content hash of the graph ([Pipelines with a content address](#course-orchestration-pw-v3)) | h(p) |
| model θ | a model is trained | content-addressed registry ([Models: bytes, promotion and training records](#course-orchestration-pw-v5)) | h\_model |
| configuration κ | a site, threshold or window changes | hash of the composed config ([Configuration as data](#course-engineering-pw-v6)) | h(κ) |
| code, environment | a package or the repo changes | git and installed versions | a provenance record |

**Trade-offs**

| Identity scheme | Gains | Costs |
| --- | --- | --- |
| content hashes | equal content, equal ID, everywhere; dedupes | long IDs; everything must serialise deterministically |
| version numbers set by people | readable | two versions with the same content; one number for two contents |
| timestamps | free | say when, not what |
| tool-issued IDs (run IDs, snapshot IDs) | free and unique | only meaningful inside that tool |

**Example**

The record a run should be able to produce about itself, before any tool is chosen:

```python
# what one scene's run must be able to say about itself
run_record = {
    "scene": "EMIT_L1B_RAD_001_20261014T172530",
    "data": {"repo": "emit-l1b", "snapshot": "1CECHNKREF0000000000"},  # not a path
    "chain": {"h_pre": "9f2c…", "h_post": "41ab…"},  # not a version tag
    "model": {"h_model": "d415…"},  # not 'production'
    "config": {"h_kappa": "7e01…"},  # not 'conf.yaml'
    "code": {
        "git_commit": "207c63c",
        "dirty": False,
        "packages": {"geotoolz-ops": "0.20.1", "pipekit-ops": "0.4.2"},
    },
}
```

:::{caution} Pitfall
Recording the tag `production` instead of the hash it pointed to. On the day of the run the two meant the same thing; after the next promotion they do not, and every old record now claims the new model made it.
:::

::::{exercise} Plume watch
:label: course-orchestration-pw-v1-ex
:nonumber:
A colleague's run log says `{"model": "emit-unet-latest", "data": "az://emit/patches.zarr", "config": "configs/permian.yaml", "date": "2026-10-14"}`. For each field, say why it is not an identity and what should replace it.
::::

::::{solution} course-orchestration-pw-v1-ex
:class: dropdown
`emit-unet-latest` is a tag that moves; replace it with the model's content hash. `az://emit/patches.zarr` is a mutable path; replace it with the repo and the snapshot ID read. `configs/permian.yaml` is a file that can be edited; replace it with the hash of the composed configuration (and keep the composed config itself in the record). `date` is when, not what; keep it, but it identifies nothing. Missing entirely: the chain's hash and the code version.
::::

::::::

(course-orchestration-pw-v2)=
::::::{dropdown} The plume watch · One owner per value

*Every value has one owner; everyone else keeps its ID* · plume-watch stages: all stages

A team with two shared calendars soon has two different meeting times. A pipeline stack has the same risk at every layer: the orchestrator records whether a run succeeded, so does the tracker, so does the database; the registry has a `production` tag, so does the model table. Each copy is written by different code, and eventually one is wrong.

**Concepts**

Three rules remove most duplication.

1. **One writer.** Each value has exactly one owner: the one place it is written and the one place to trust when two copies disagree.
2. **IDs, not copies.** A system that needs another's value stores the owner's ID (a snapshot ID, a hash, a run ID), never the value.
3. **Derived means queried.** A value computable from owned values (is a scene done, is the pipeline healthy) is a query or a view, never a stored field.

Some copies are deliberate, and should be named as such: an orchestrator's run history for operators (pruned, never the record), a tracker's logged model for comparing runs (never served), a public catalogue beside the internal records (a contract for other tools).

**Trade-offs**

| Who owns "which model is in production" | Gains | Costs |
| --- | --- | --- |
| the model registry's tags | next to the bytes | no join to records; no audit of who promoted |
| a status column in the records database | audited; joins with everything | the registry must read it (a seam, [Models: bytes, promotion and training records](#course-orchestration-pw-v5)) |
| the tracker's model registry | good UI | a third store; tied to one tool |
| a config file in git | reviewed by pull request | deploys to promote; not queryable |

**Example**

The plume watch's ownership table, written before any code. The other plume-watch dropdowns of this course fill in the rows.

| Value | Owner | Others keep |
| --- | --- | --- |
| radiance bytes | the provider's files | array store references; snapshot ID |
| enhancement and probability maps | the products array store | snapshot ID; STAC item ID |
| chain definition and h(p) | the pipeline library computes; the records database stores | h(p) |
| configuration κ | the config store in git | h(κ), the composed value |
| weights and h\_model | the model registry (blob storage) | h\_model |
| which model is in production | a status column in the records database | nothing |
| training curves | the experiment tracker | its run ID |
| that a run happened, and how it ended | the records database | the orchestrator's run ID |
| retries, logs, timings | the orchestrator | nothing |
| whether a scene is done | derived: a lineage query | nothing |
| pipeline health | derived: a view | nothing |

:::{caution} Pitfall
Using the orchestrator's result cache as the answer to "is this done". It works until the cache is pruned, the deployment moves, or someone reruns from a notebook outside the orchestrator; then work is either skipped wrongly or repeated. The cache is a performance detail; "done" belongs to the lineage records.
:::

::::{exercise} Plume watch
:label: course-orchestration-pw-v2-ex
:nonumber:
The team wants a dashboard tile "scenes processed today". Three proposals: a counter the flow increments, a field in the orchestrator's run metadata, a query over the run records. Which one follows the rules, and what goes wrong with the other two?
::::

::::{solution} course-orchestration-pw-v2-ex
:class: dropdown
The query: "processed today" is derived from runs, so it is computed, never stored. The counter is a second copy that drifts on every retry or crash between the work and the increment. The orchestrator's metadata is owned by the orchestrator, pruned on its schedule, and unknown to work done outside it.
::::

::::::

(course-orchestration-pw-v9)=
::::::{dropdown} The plume watch · Audit: walking a result back

*An audit walks the IDs back* · plume-watch stages: Report

An audit is where the earlier chapters pay off. With every ingredient identified ([The five ingredients of a run](#course-orchestration-pw-v1)), owned once ([One owner per value](#course-orchestration-pw-v2)) and recorded on every output, answering the operator's four questions is a walk along IDs, ending in checks that compare what is stored with what it claims to be.

**Concepts**

- **Walk the foreign keys.** Plume → candidate → retrieval → scene and run → recipe and products → snapshots. Each step is a join; the walk ends at the five IDs.
- **Re-derive, don't trust.** Rebuild the chain from the recipe's stored JSON and check that its hash equals the one recorded. Load the weights and let the registry re-hash them. Open the arrays at the recorded snapshots. A matching hash is evidence; a stored claim is not.
- **Recompute, if you can.** With the inputs, chain and weights all verified, rerunning the post chain on the stored probability map reproduces the plume mask and its IME exactly. That is the strongest answer a monitoring system can give: the result is recomputed, not described.
- **What we knew then.** The notification also depended on records people edit (who operated the asset). Recorded-time history answers "what did we believe when we wrote the letter".
- **System health that day.** [Observing the system](#course-orchestration-pw-v8)'s views, filtered to the date.

| Question | Walk | Check |
| --- | --- | --- |
| 1 · data | product → snapshot | open the snapshot; a changed virtual source fails |
| 2 · pipeline | run → recipe | h(loads(definition)) equals the recorded hash |
| 3 · model | candidate → model version | the registry re-hashes the weights |
| 4 · system | the day's runs | health view: coverage, failures, retries |

**Trade-offs**

| Audit depth | Gives | Costs |
| --- | --- | --- |
| read the stored IDs | what the system claims | trust in the claims |
| verify hashes and snapshots | that the claims are true | the original bytes kept |
| recompute the result | the result itself, again | compute; every dependency still installable |

**Example**

```python
# proposed (data layer): plume → candidate → retrieval → run → recipe
trace = db.audit.trace_plume(conn, "P-2026-1014-03")

# 1 · data: open every upstream product at its snapshot
for product in db.audit.upstream(conn, trace.mask_product_id):
    open_snapshot(product.repo, product.snapshot_id)

# 2 · pipeline: rebuild and re-hash
# today (pipekit-ops)
assert pk.pipeline_hash(pk.loads(trace.definition["pre"])) == trace.h_pre

# 3 · model: the registry refuses bytes that no longer hash to h_model
# today (pipekit-experiment)
weights = registry.load_weights(trace.h_model)

# 4 · system: the day's runs
health = db.audit.runs_on(conn, date(2026, 10, 14))
```

:::{caution} Pitfall
An audit that needs the people who built the system. If answering requires someone to remember which config file was used in October, the identities were not recorded. Run this audit on a random result every month, by someone who did not build the pipeline; what they cannot answer is the next fix.
:::

::::{exercise} Plume watch
:label: course-orchestration-pw-v9-ex
:nonumber:
The audit finds that h(loads(definition)) does not equal the recorded h\_pre. List three causes, and what each says about the pipeline.
::::

::::{solution} course-orchestration-pw-v9-ex
:class: dropdown
(1) The serialiser or a library changed how a parameter is written (a float's format, a renamed module): the hash depended on more than the content, so pin and test the round trip ([Pipelines with a content address](#course-orchestration-pw-v3)). (2) An operator kept non-JSON state, such as an array or closure, so the stored definition is lossy: the round-trip guard was missing. (3) The recipe row was edited after the run: the records were not immutable, and recorded-time history should show who changed it. In each case the recorded hash, not the rebuilt one, is the evidence of what ran.
::::

::::::

(course-orchestration-ch17)=
### 17 · Observability and cost

*Elective* · logs, metrics, traces, cost per product · stages 6 · Serve

A pilot flies on instruments, not on feel. Logs, metrics and traces are a pipeline's instruments, and cost is one of the dials.

Builds on
: [12 · Orchestration: DAGs, schedules and backfills](#course-orchestration-ch12)

Concepts
: structured logs; metrics (throughput, latency, error rate, queue depth); traces across steps; profiling hot spots; dashboards and alerts; cost attributed to runs, steps and products.

Trade-offs
: Too little telemetry and failures are mysteries; too much and the telemetry costs more than the pipeline.

Geoscience
: Scenes per hour, frames per site, notifications awaiting reply and cost per detection on one dashboard, with an alert when any lane falls behind.

ML
: Training curves and accelerator utilisation as metrics.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: logging; OpenTelemetry and Prometheus, named; cloud cost reports.

In GeoStack
: Not described in the docs.

Data structures
: none

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Databases
: [13 · Analytical queries](#course-databases-ch13)

Scaling out
: Telemetry grows with tasks; sample it.
:::

:::{caution} Pitfall
Logs written as prose that cannot be counted; no cost attribution until the bill arrives.
:::

::::{exercise} Build
:label: course-orchestration-build-17
:nonumber:
Put scenes per hour, failures and cost per detection on one dashboard.
::::

::::{solution} course-orchestration-build-17
:class: dropdown
Put scenes per hour, failures and cost per detection on one dashboard.

```python
# Shapes: one metrics stream; three panels

# scenes per hour   [scene h⁻¹]
# → counter
scenes_done = Counter("scenes_processed_total", "Scenes processed")

# failures by cause   [count]
# → counter
failures = Counter("scene_failures_total", "Scene failures", ["cause"])

# cost per detection = cloud cost / detections   [€ detection⁻¹]
# → gauge
cost_per_detection = Gauge("cost_per_detection_eur", "Cost per detection")
cost_per_detection.set(daily_cost_eur / max(daily_detections, 1))
```
::::

(course-orchestration-pw-v8)=
::::::{dropdown} The plume watch · Observing the system

*The system's behaviour is data too* · plume-watch stages: Report

A ship's log records the weather and the engine, not just the cargo delivered. Provenance describes each result; observability describes the system that produced them: how many scenes it found and finished, how often it failed, and whether its model is drifting. The fourth audit question ("was the pipeline healthy that day?") is answered here.

**Concepts**

- **Two kinds of observation.** *Product observations* describe one result (its provenance, [The five ingredients of a run](#course-orchestration-pw-v1)). *System observations* describe many runs: counts, failures, durations, distributions.
- **Operational vs. recorded.** The orchestrator shows the live picture (retries, logs, timings) and prunes it. The records database keeps the permanent one; health is a view over runs, not a table someone maintains ([One owner per value](#course-orchestration-pw-v2)'s third rule).
- **Signals a monitoring pipeline needs:**

| Signal | Question | Computed from |
| --- | --- | --- |
| coverage | did we see what was there? | scenes found vs. scenes processed, per site and day |
| failure rate | is something broken? | failed runs over all runs, per recipe |
| latency | how late are results? | acquisition time to record time |
| score drift | is the model seeing something new? | weekly quantiles of detector scores |
| rejection rate | is the model still good? | analysts' labels on its candidates |

- **Drift without labels.** Write s for a candidate's score and Q₀.₉₉(w) for the 99th percentile of scores in week w; a shift in Q₀.₉₉ at constant coverage hints at a change in the inputs or the model before anyone labels anything.
- **Rejection rate with labels.** For a detector version, with N reviewed candidates and decision dᵢ for candidate i:

```{math}
\hat{r} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{1}[d_i \neq \mathrm{plume}]
```

r̂ rising for the production model, against its own first month, is the clearest sign it is degrading.

- **Alerts as rules.** A rule names a signal, a threshold and a channel: failed runs two days running; r̂ above its baseline for two weeks.

**Trade-offs**

| Where system observations live | Gains | Costs |
| --- | --- | --- |
| views over the records database | joins with results; permanent | dashboards query the production database |
| the orchestrator's UI | live; free | pruned; tool-bound |
| a metrics stack (Prometheus, OpenTelemetry) | real-time, standard | another system; little domain context |
| the experiment tracker | familiar plots | built for training, not operations |

**Example**

```sql
-- health: runs per recipe, day and status, a view over the records
CREATE VIEW app.pipeline_health AS
SELECT rec.name AS recipe, run.started_at::date AS day, run.status, count(*) AS runs
FROM lineage.run run JOIN lineage.recipe rec ON rec.id = run.recipe_id
GROUP BY 1, 2, 3;

-- drift: Q0.99 of scores by acquisition week, per detector
SELECT mv.registry_hash, date_trunc('week', s.acquired_at) AS week,
       percentile_cont(0.99) WITHIN GROUP (ORDER BY c.score) AS q99
FROM obs.candidate c
JOIN lineage.model_version mv ON mv.id = c.model_version_id
JOIN obs.retrieval r ON r.id = c.retrieval_id
JOIN obs.scene s ON s.id = r.scene_id
GROUP BY 1, 2;
```

:::{caution} Pitfall
Counting only what the pipeline processed. If discovery silently returns nothing (an expired credential, a changed collection name), the failure rate is zero and every dashboard is green. Coverage needs an independent count of what *should* have been found, such as the provider's catalogue queried separately, or the historical overpass rate per site.
:::

::::{exercise} Plume watch
:label: course-orchestration-pw-v8-ex
:nonumber:
Design the two alerts named above as rows of a rule table: what each rule stores, which query evaluates it, and when it is evaluated.
::::

::::{solution} course-orchestration-pw-v8-ex
:class: dropdown
A rule row stores a name, the signal (`failed_runs`, `rejection_rate`), a scope (a recipe, a detector), a threshold, a window (two days, two weeks), and a channel. A data-layer function per signal evaluates it: failed runs from `app.pipeline_health`; rejection rate from labels joined to candidates and model versions, compared to the same model's first-month rate. The orchestrator runs the evaluation after each daily flow, and an alert fires once per rule and window, keyed so a rerun does not send it twice.
::::

::::::

(course-orchestration-part-6)=
## Part VI · Evaluation and serving

The runs that decide and deliver: scoring every method on the same benchmark cards, training at scale, and serving answers in batch or online.

(course-orchestration-ch18)=
### 18 · Evaluation runs: sweeps and benchmark cards

**Core** · methods × cards, floors and bars · stages 4 · Analysis, 5 · Reprocess

A tasting panel scores every recipe on the same plates by the same rules. Evaluation runs apply every method variant to the same cases and score them the same way.

Builds on
: [11 · Pipelines as composed operators](#course-orchestration-ch11); [13 · Caching and incremental recompute](#course-orchestration-ch13)

Concepts
: experiment matrices and sweeps; fixed splits and truth ladders; scoring rules; floors and bars; cached method outputs; reporting with uncertainty; benchmark cards as the unit of evaluation.

Trade-offs
: A large sweep is cheap to launch and expensive to read; without cached outputs and a fixed protocol, comparisons drift.

Geoscience
: Every detector variant scored on the Sources cards: probability of detection against plume size, rate error against controlled releases.

ML
: Benchmarks, leaderboards and ablations.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: pipekit-evaluate; GeoBench.

In GeoStack
: pipekit-evaluate is the benchmark engine used today by all five applications; GeoBench is the planned runs layer.

Data structures
: none

Algorithms
: [22 · Monte Carlo](#course-algorithms-ch22)

Databases
: [13 · Analytical queries](#course-databases-ch13)

Scaling out
: Sweeps grow as methods × cards; caching keeps them affordable.
:::

:::{caution} Pitfall
Variants compared on different data or splits; reading a sweep without its uncertainty.
:::

::::{exercise} Build
:label: course-orchestration-build-18
:nonumber:
Score three detector variants on the Sources cards with cached outputs, and report skill between floor and bar.
::::

::::{solution} course-orchestration-build-18
:class: dropdown
Score three detector variants on the Sources benchmark cards, reusing cached outputs, and report skill between each card's floor and bar.

```python
# Shapes: 3 detector variants × 11 Sources cards

# each variant's outputs on each card, from the cache when inputs are unchanged
# → (3, 11)
scores = {
    variant: [cached(run_variant, variant, card.inputs) for card in sources_cards]
    for variant in ("baseline", "wider-window", "learned-background")
}

# skill s = (score − floor) / (bar − floor): 0 at the floor, 1 at the bar   [–]
# (3, 11) → (3, 11)
skill = {
    variant: [
        (v - card.floor) / (card.bar - card.floor)
        for v, card in zip(values, sources_cards)
    ]
    for variant, values in scores.items()
}
```
::::

(course-orchestration-ch19)=
### 19 · Training at scale

*Elective* · loaders, checkpoints, data parallelism · stages 5 · Reprocess

Training is a factory that runs for days. It must be fed steadily, survive a power cut, and leave a record of everything it did.

Builds on
: [3 · Stream: reading at the speed of the network](#course-orchestration-ch3); [8 · Accelerators: vmap, sharding and many devices](#course-orchestration-ch8)

Concepts
: data loaders and samplers; streaming training data from object storage; checkpointing and resuming; data, model and pipeline parallelism; mixed precision; experiment tracking.

Trade-offs
: Bigger effective batches use more devices and may need a different learning rate; frequent checkpoints cost time and storage.

Geoscience
: A plume segmentation network trained on patches streamed from Zarr; an emulator of the radiative-transfer model trained on a sweep of simulations.

ML
: The chapter is ML; geoscience adds sampling over space and time without leakage.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: pipekit-train; Grain, optax and Orbax, named.

In GeoStack
: pipekit-train is in the stack; an indexable xarray window dataset for it is being designed.

Data structures
: [3 · Arrays](#course-data-structures-ch3); [19 · Chunked formats](#course-data-structures-ch19)

Algorithms
: [20 · Optimisation](#course-algorithms-ch20)

Databases
: [21 · Array stores and Icechunk](#course-databases-ch21); [22 · Lakehouse tables](#course-databases-ch22)

Scaling out
: The effective batch grows with devices, and the learning rate may need to follow.
:::

:::{caution} Pitfall
Loaders that starve the device; checkpoints without the optimiser state; leakage across space and time.
:::

::::{exercise} Build
:label: course-orchestration-build-19
:nonumber:
Train a plume segmentation network on streamed patches, stop it mid-run, and resume from the checkpoint.
::::

::::{solution} course-orchestration-build-19
:class: dropdown
Train a plume segmentation network on patches streamed from storage, stop it, and resume from the checkpoint. $\theta$ are the weights, $\eta$ the learning rate and $\mathcal{L}$ the loss.

```python
# Shapes: batches of B = 32 patches of (N_b, 256, 256); one checkpoint every 1,000 steps

# stream patches from object storage, shuffled within a buffer
# → iterator of (B, N_b, 256, 256)
batches = patch_stream("s3://methane/patches/", batch_size=32, shuffle_buffer=4096)

# resume if a checkpoint exists: weights, optimiser state, step, data position
# → state
state = checkpointer.restore_latest() or init_state(rng_key)

for batch in batches.skip(state.data_position):
    # one step: θ ← θ − η ∇ℒ(θ; batch)
    # state, batch → state
    state = train_step(state, batch)

    # checkpoint every 1,000 steps, atomically
    if state.step % 1000 == 0:
        checkpointer.save(state.step, state)
```
::::

(course-orchestration-pw-v5)=
::::::{dropdown} The plume watch · Models: bytes, promotion and training records

*Bytes, promotion and training are three owners* · plume-watch stages: Detect

"The model" means three different things: the weights on disk, the decision that this model is the one in service, and the story of how it was trained. Most tools bundle all three; a monitoring system is easier to trust when each has its own owner and the others hold its ID.

**Concepts**

- **Bytes, content-addressed.** A registry stores a model's state s (class and configuration) and weights w under

```{math}
h_\mathrm{model} = \mathrm{SHA256}\big(\mathrm{json}(s) \,\Vert\, \mathtt{0x00} \,\Vert\, w\big)
```

and re-hashes the stored files on every load, refusing any that no longer match. The same weights registered twice are one entry.

- **Promotion is a decision, not a property of the bytes.** "This hash is in production for detector X" is a row with who decided it and when. Moving it never touches the model.
- **Training records** (curves, sweeps, the data and labels used) belong to an experiment tracker. The tracker points at h\_model; the registry does not need to know the tracker exists.
- **Pin at the start of a run.** A run resolves "production" to a hash once, then uses the hash. A promotion halfway through a morning cannot split one run across two models.
- **Reprocessing is a consequence of identity.** A new h\_model gives a new recipe identity ([Scheduling that is safe to repeat](#course-orchestration-pw-v7)), so every scene in the window reruns, and the old outputs stay beside the new ones, each naming its model.

**Trade-offs**

| Model store | Gains | Costs |
| --- | --- | --- |
| content-addressed registry + promotion row | verified bytes; audited promotion | two places to read, joined by a seam |
| the tracker's model registry (MLflow) | one tool, good UI | bytes not verified on load; promotion tied to the tool |
| files in a bucket by version name | simple | anyone can overwrite `v3` |
| models baked into the container image | immutable per deploy | a deploy per promotion; no audit beyond CI |

**Example**

```python
# training side: each owner gets its one write
# today (pipekit-experiment)
# h_model = SHA256(json(s) ‖ 0x00 ‖ w)
h_model = registry.store(trained, weights=trained.serialize_weights())
# not pinned (mlflow): the tracker points at the hash
mlflow.set_tag("model_hash", h_model)
# user: a model version row, status 'candidate', with the data and labels it saw
db.insert_model_version(
    name="emit-unet",
    version="2026.12",
    registry_hash=h_model,
    data_snapshot_id=patches_snapshot,
    label_snapshot_id=labels,
)

# later, a person promotes it; the audit trail records who and when
db.promote("detector", "emit-unet", h_model)

# monitoring side: resolve once, then use the hash
h_model = db.production_hash("detector", "emit-unet")
# today (pipekit-jax): weights verified against h_model before use
detector = JaxModelOp(PlumeUNet(...)).from_registry(registry, h_model)
```

:::{caution} Pitfall
Loading by tag inside each task (`registry.load("production")` per scene). Scenes processed before a promotion use the old model, scenes after use the new one, and the run's record names neither correctly.
:::

::::{exercise} Plume watch
:label: course-orchestration-pw-v5-ex
:nonumber:
A retrained detector scores better on the benchmark but analysts suspect it misses small plumes. Describe a shadow deployment that runs it beside production for two weeks without notifying anyone from its outputs, using only the identities in this chapter.
::::

::::{solution} course-orchestration-pw-v5-ex
:class: dropdown
Register the new weights (a new h\_model) with status `candidate`. Run the daily flow twice: once with the production hash, once with the candidate's. The candidate's recipe identity differs, so its runs and candidates are separate rows naming the candidate model, and the notification step reads only outputs of the production recipe. After two weeks, compare per scene: candidates found by one model and not the other, with analysts' labels on both. Promote only if the comparison holds; nothing has to be deleted either way.
::::

::::::

(course-orchestration-ch20)=
### 20 · Serving: batch, online and amortised inference

*Elective* · latency budgets, APIs, endpoints · stages 6 · Serve

A bakery can bake overnight for the morning shelves (batch) or bake to order while the customer waits (online). Serving decides how answers reach the people who need them.

Builds on
: [11 · Pipelines as composed operators](#course-orchestration-ch11); [16 · Reproducibility and provenance](#course-orchestration-ch16)

Concepts
: batch versus online serving; APIs and their contracts; model loading and warm starts; latency budgets and autoscaling; amortised inference as a service; versioned endpoints and rollbacks; the product catalogue as the batch output.

Trade-offs
: Batch is cheap and stale; online is fresh and costs capacity that is always on; amortised answers are fast and must be checked against full inference.

Geoscience
: Discovery in nightly batch; monitoring near real time on geostationary frames; attribution and notifications as events; analysis served behind an API.

ML
: Model serving, request batching and staged rollouts.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: FastAPI, named; containers; the product catalogue for batch outputs.

In GeoStack
: Serving and APIs are not described in the docs; an amortised posterior exists as a named component.

Data structures
: none

Algorithms
: [20 · Optimisation](#course-algorithms-ch20); [22 · Monte Carlo](#course-algorithms-ch22)

Databases
: [23 · Catalogues](#course-databases-ch23); [24 · Distributed databases](#course-databases-ch24)

Scaling out
: Load decides between batch and online; autoscaling follows demand.
:::

:::{caution} Pitfall
An always-on endpoint for a nightly need; amortised answers never checked against full inference.
:::

::::{exercise} Build
:label: course-orchestration-build-20
:nonumber:
Serve each lane its own way: batch, near real time, events and an API.
::::

::::{solution} course-orchestration-build-20
:class: dropdown
Serve the rate posterior online with an amortised network, and compare its answers and latency with full MCMC. $q_\varphi(Q \mid y)$ is the network's approximation to $p(Q \mid y)$.

```python
# Shapes: one plume in; posterior summary of Q out

# full inference: MCMC on p(Q | y), minutes per plume   [kg h⁻¹]
# plume → (4, 1000) draws
full_draws = run_mcmc(plume)

# amortised: a network q_φ(Q | y) trained once, milliseconds per plume   [kg h⁻¹]
# plume → (1000,) draws
amortised_draws = posterior_net.sample(plume, n=1000)

# compare means and 90 % intervals   [kg h⁻¹]
# → (), ()
mean_difference = amortised_draws.mean() - full_draws.mean()
interval_ratio = np.ptp(np.quantile(amortised_draws, [0.05, 0.95])) / np.ptp(
    np.quantile(full_draws, [0.05, 0.95])
)


# serve it: one endpoint, latency measured per request   [s]
# → app
@app.post("/rate")
def rate(plume: Plume):
    draws = posterior_net.sample(plume.to_array(), n=1000)
    return {"rate_kg_h": float(draws.mean()), "q05": float(np.quantile(draws, 0.05))}
```
::::

(course-orchestration-ch21)=
### 21 · Pipelines that read their own records

*Elective* · targets, misses and feedback are data too · stages 2 · Monitoring, 4 · Analysis, 5 · Reprocess

A monitoring pipeline is not only a writer. It decides where to look from a table people edit, it records where it looked and saw nothing, and what it finds changes where it looks next. A ship's lookout works the same way: the captain's orders say which stretch of coast to watch, the lookout writes "nothing sighted" as carefully as "smoke on the headland", and a sighting adds that headland to tomorrow's orders. A log with only the sightings could not say how often the headland smokes.

Builds on
: [12 · Orchestration: DAGs, schedules and backfills](#course-orchestration-ch12); [15 · Failure: retries, idempotence and partial runs](#course-orchestration-ch15); [16 · Reproducibility and provenance](#course-orchestration-ch16)

Concepts
: targets as a table with an owner, a validity range and an audit trail, read once at the start of a run and pinned in each target's recipe; a miss as a measurement: one row per scene and covered source, valid or not, why not, and whether anything was detected; validity and its conditions (wind, clear fraction, albedo) kept beside each overpass; feedback loops whose selection is recorded: a target founded by a detection keeps that detection's ID; backfilling a new target's past without rerunning detection; a model stage (persistence, annual totals) as a run like any other.

Trade-offs
: Targets in git are reviewed by pull request but need a deploy to change; targets in a table are edited by operators, and the flow must pin what it read or reruns disagree. Recording detections only keeps tables small and biases rates and duty cycles high, with no fix later; recording every overpass costs a row per scene and source and gives unbiased inputs for persistence.

Geoscience
: Monitoring reads the watchlist; every overpass of a known source is written, detected or not, cloudy or clear; persistence is estimated from that record weekly, conditioned on how each source was discovered.

ML
: Training and evaluation sets built from detections alone are selected on the outcome; the overpass record is the denominator a detector's recall and a source's duty cycle both need.

:::{dropdown} Toolbox, GeoStack, the other courses and scaling out
Toolbox
: A records database (PostgreSQL, [databases ch. 18](#course-databases-ch18)) for targets and overpasses; the orchestrator for the weekly fit and the backfill.

In GeoStack
: The thinned-point-process view of persistence is [plumax's persistency page](#plumax-persistency); the methane campaign's [monitoring flow](#campaign-methane-monitoring) is the full case.

Data structures
: none

Algorithms
: none

Databases
: [8 · Events and detections](#course-databases-ch8); [18 · Versioning, time travel and lineage](#course-databases-ch18)

Scaling out
: One overpass row per scene and covered source; the backfill for a new target is a spatial join over the scene archive, cheap next to detection.
:::

:::{caution} Pitfall
Counting the discovery. A source found on its only detection, then seen clear and empty on ten later overpasses, has 1 detection in 11 if the discovery counts and 0 in 10 if it does not. The first says it emits about one day in eleven; the second says it may have been a one-off. Neither is right alone: the likelihood conditions on the discovery, which is why the source keeps its ID.
:::

::::{exercise} Build
:label: course-orchestration-build-21
:nonumber:
Record every overpass of a known source, found a new source from a confirmed plume, and backfill its past without rerunning detection.
::::

::::{solution} course-orchestration-build-21
:class: dropdown
A scene s covers the sources whose positions fall in its footprint, S_s. For each source k ∈ S_s the run writes one overpass: whether the scene was valid there, why not, and the candidate it detected, if any. Whether a source was detected, d_k, is derived by joining to confirmed plumes, never stored.

```python
# Shapes: N_src known sources; |S_s| sources in scene s's footprint

# user
# S_s = {k : x_k ∈ footprint(s)}, read from the watchlist as pinned at the run's start
# → (|S_s|,)
covered = sources_in_footprint(scene.footprint, watchlist_rows)

# user
# one row per (s, k): valid, reason, candidate_id; d_k comes later, by a join
# → (|S_s|,) rows
overpasses = [overpass_row(scene, source, candidates, masks) for source in covered]

# user: written with the scene's other rows, in one transaction (chapter 15)
write_overpasses(session, run_id, overpasses)

# user
# a confirmed plume far from every known source founds a new one
# → () row; discovery_plume_id keeps the selection
new_source = found_source(plume, discovery_plume_id=plume.id)

# user
# backfill: scenes already processed that covered the new source; no detection rerun
# → (n_past,) rows
for past_scene in scenes_covering(new_source.position, before=plume.observed_at):
    write_overpasses(session, run_id, [overpass_row(past_scene, new_source, (), ())])
```

The weekly persistence fit reads one source's overpasses, conditions on its discovery plume and writes its estimate with the window and model version it used, so a plume retracted later lists the estimates to refit.
::::

(course-orchestration-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter. The first route is the core course; the others serve particular readers.

Core course
: The core chapters in order. [0](#course-orchestration-ch0) → [1](#course-orchestration-ch1) → [2](#course-orchestration-ch2) → [3](#course-orchestration-ch3) → [4](#course-orchestration-ch4) → [5](#course-orchestration-ch5) → [6](#course-orchestration-ch6) → [7](#course-orchestration-ch7) → [8](#course-orchestration-ch8) → [11](#course-orchestration-ch11) → [12](#course-orchestration-ch12) → [13](#course-orchestration-ch13) → [15](#course-orchestration-ch15) → [16](#course-orchestration-ch16) → [18](#course-orchestration-ch18)

Pipeline engineer
: From one scene to a scheduled, cached, reliable pipeline. [0](#course-orchestration-ch0) → [2](#course-orchestration-ch2) → [3](#course-orchestration-ch3) → [4](#course-orchestration-ch4) → [5](#course-orchestration-ch5) → [6](#course-orchestration-ch6) → [11](#course-orchestration-ch11) → [12](#course-orchestration-ch12) → [13](#course-orchestration-ch13) → [15](#course-orchestration-ch15) → [16](#course-orchestration-ch16)

Scientist on a laptop
: Faster studies without a platform. [0](#course-orchestration-ch0) → [1](#course-orchestration-ch1) → [2](#course-orchestration-ch2) → [5](#course-orchestration-ch5) → [7](#course-orchestration-ch7) → [8](#course-orchestration-ch8) → [13](#course-orchestration-ch13) → [16](#course-orchestration-ch16)

Modeller
: Cycling, training and evaluation at scale. [0](#course-orchestration-ch0) → [2](#course-orchestration-ch2) → [8](#course-orchestration-ch8) → [9](#course-orchestration-ch9) → [14](#course-orchestration-ch14) → [18](#course-orchestration-ch18) → [19](#course-orchestration-ch19) → [20](#course-orchestration-ch20)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-orchestration-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Why orchestration: from one run to many runs](#course-orchestration-ch0) | — | 1 |
| [1 · The machine: CPU, GPU, memory and I/O](#course-orchestration-ch1) | 0 | 2, 3, 7 |
| [2 · The jit boundary: where carriers convert](#course-orchestration-ch2) | 1 | 4, 5, 8 |
| [3 · Stream: reading at the speed of the network](#course-orchestration-ch3) | 1 | 19 |
| [4 · Split: patches, windows and halos](#course-orchestration-ch4) | 2 | 5 |
| [5 · Apply: one operator over many patches](#course-orchestration-ch5) | 2, 4 | 6, 8, 9, 11 |
| [6 · Combine: stitching and reducing](#course-orchestration-ch6) | 5 | — |
| [7 · Threads, processes and async](#course-orchestration-ch7) | 1 | 10 |
| [8 · Accelerators: vmap, sharding and many devices](#course-orchestration-ch8) | 2, 5 | 19 |
| [9 · Task graphs and distributed runtimes](#course-orchestration-ch9) | 5 | 10, 12 |
| [10 · Where it runs: laptop, HPC and cloud batch](#course-orchestration-ch10) | 7, 9 | — |
| [11 · Pipelines as composed operators](#course-orchestration-ch11) | 5 | 12, 13, 14, 18, 20 |
| [12 · Orchestration: DAGs, schedules and backfills](#course-orchestration-ch12) | 9, 11 | 14, 15, 17, 21 |
| [13 · Caching and incremental recompute](#course-orchestration-ch13) | 11 | 16, 18 |
| [14 · Cycling: assimilation loops and checkpoints](#course-orchestration-ch14) | 11, 12 | — |
| [15 · Failure: retries, idempotence and partial runs](#course-orchestration-ch15) | 12 | 21 |
| [16 · Reproducibility and provenance](#course-orchestration-ch16) | 13 | 20, 21 |
| [17 · Observability and cost](#course-orchestration-ch17) | 12 | — |
| [18 · Evaluation runs: sweeps and benchmark cards](#course-orchestration-ch18) | 11, 13 | — |
| [19 · Training at scale](#course-orchestration-ch19) | 3, 8 | — |
| [20 · Serving: batch, online and amortised inference](#course-orchestration-ch20) | 11, 16 | — |
| [21 · Pipelines that read their own records](#course-orchestration-ch21) | 12, 15, 16 | — |
:::

(course-orchestration-boundary)=
## Where the other four courses stop and this one starts

Data structures hold, algorithms compute, databases keep and find; orchestration runs the computation many times and reliably. Algorithms chapters 0 and 24 handed their runtime material to chapters 1, 3 to 6 and 13 here.

:::{table} Where the other four courses stop and this one starts.
:label: tbl-course-orchestration-boundary
| Course | It covers | This course covers |
| --- | --- | --- |
| **Data structures** | the carriers and their layouts in one program | carriers moved across processes and devices: serialisation, sharding, the jit boundary |
| **Algorithms** | what Apply computes, and its cost in work and span | where it runs, how many times, in what order, and how reliably |
| **Databases** | Find and Deliver: where data lives, how it is found, committed and published | Process: reading from those stores and committing into them |
| **Engineering** | making the code runnable: environments, tests, images, releases, infrastructure, logging calls | running it: platforms, schedules, run records, dashboards |
:::

(course-orchestration-capstone)=
## Capstone: discovery, monitoring, attribution and analysis, end to end

Your {term}`capstone` is this course's row in the methane {term}`campaign`(#campaign-methane): six pieces, one per phase, from a first look at the archive to persistence, each built on the phase before. The project below is where the row ends up. The course also has a row in the [land-extremes campaign](#campaign-land-extremes) and the [ocean-surface campaign](#campaign-ocean-surface).

::::{exercise} discovery, monitoring, attribution and analysis, end to end
:label: course-orchestration-capstone-project
:nonumber:
Run the four lanes of a methane monitoring system for one basin over a year, then reprocess the whole year under a new model version, and show that every number can be traced to the code, configuration and data that made it. It is this course's cell in the [capstone bank](#course-capstone-bank).

- **Discovery.** Scenes streamed, split, filtered and stitched (3–6) as batch jobs near the data (10), triggered by new scenes (12).
- **Monitoring.** Site windows on every pass and frame (11), persistency carried as a checkpointed cycle (14).
- **Attribution.** A confirmed plume triggers matching, linking and a notification as events (12, 20).
- **Analysis.** Nightly rates, persistency and totals (12), scored on the Sources cards (18).
- **Reprocess.** A new model version backfilled across all four lanes with caching, retries and provenance (13, 15, 16), watched for cost and lag (17).

Deliverable: the four pipelines and their DAGs, a reprocessing run with its provenance, and a dashboard of throughput, lag and cost. Data: EMIT, Sentinel-2, TROPOMI, GOES ABI, an infrastructure registry.
::::

(course-orchestration-further-reading)=
## Further reading in GeoStack

- **The docs:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), **orchestration**, [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Orchestration: running algorithms many times, on many machines, reliably, and knowing afterwards what ran", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
The plume-watch dropdowns come from the concept docs of 9–11 December 2026, folded in on 11 December 2026 ([](#am-group-h)): Versioning, provenance and observability (`NZoeEKq2HWV8Q2t8TPxnVm`), chapters 1–3, 5 and 7–9, and chapter 10 as chapter 21. Each chapter of a doc became one dropdown, with its concepts, trade-offs, example, pitfall and exercise in the doc's wording; its "builds on" line and the doc's introduction, tools list and capstone were left out, and its references to other chapters became links to the dropdowns they now live in.
:::

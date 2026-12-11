---
title: "Geo-Apps & Serving: the read/write web boundary"
subtitle: "GeoStack · course 13 of 13 · 5 December 2026"
short_title: "13 · Geo-Apps & Serving"
description: "The second Delivery course, for geo-engineers, applied ML engineers and scientific builders turning pipelines into tools. Cloud-native formats let the browser do most read-only exploration with no backend; this course teaches how far the browser goes, where exactly it breaks, and the thin, disciplined server for the rest: identity, private data, concurrent writes by people, and the loop that sends vetted truth back to databases, orchestration, scientific ML and GeoBench. It assumes Visualisation & Communication for how things should look. The running example is geoapps, on PlumeViewer's data."
label: "course-geo-apps"
date: "2026-12-05"
keywords: ["geo-apps", "serving", "tiles", "web", "labelling"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The second Delivery course, for geo-engineers, applied ML engineers and scientific builders turning pipelines into tools. Cloud-native formats let the browser do most read-only exploration with no backend; this course teaches how far the browser goes, where exactly it breaks, and the thin, disciplined server for the rest: identity, private data, concurrent writes by people, and the loop that sends vetted truth back to databases, orchestration, scientific ML and GeoBench. It assumes [Visualisation & Communication](#course-visualisation) for how things should look. The running example is geoapps, on PlumeViewer's data.

+++

(course-geo-apps-running-example)=
## The running example: geoapps

geoapps is a platform for events extracted from intermittent remote sensing, with methane plumes as the running example: bring your own data, public or private, one codebase from a lone researcher to a small team. It has six apps, one for each phase of the [methane campaign](#campaign-methane). The explorer browses scenes, enhancement maps and candidates straight from storage. In labelling and validation, a person has the final say on every predicted plume, and nothing unvalidated is published. The model lab puts two detector versions side by side and maps their errors. Watchlists and alerts tell people when something they care about happens. Attribution links plumes to sources, facilities, assets and operators, with evidence. Research passes data between notebooks and the app and reruns pipelines on what-ifs. Most of what people look at can be read straight from storage by the browser; the rest needs a thin, typed server, identity, safe concurrent writes and a loop that sends vetted truth back down the stack.

:::{figure} ../images/course_geo_apps/scene.svg
:label: fig-course-geo-apps-scene
:alt: geoapps architecture: a browser reading tiles, PMTiles and GeoParquet directly from object storage; a thin typed API with tilers; identity with three roles; PostGIS with locked writes and an audit log; six apps (explore, label, model lab, watch, attribute, analyse); and the loop back to databases, orchestration and GeoBench
:width: 100%

geoapps architecture: a browser reading tiles, PMTiles and GeoParquet directly from object storage; a thin typed API with tilers; identity with three roles; PostGIS with locked writes and an audit log; six apps (explore, label, model lab, watch, attribute, analyse); and the loop back to databases, orchestration and GeoBench.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-geo-apps-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Browser | Tiles, outlines and tables read straight from storage | [0](#course-geo-apps-ch0), [1](#course-geo-apps-ch1), [2](#course-geo-apps-ch2), [3](#course-geo-apps-ch3), [4](#course-geo-apps-ch4), [5](#course-geo-apps-ch5) |
| 2 · Server | A thin, typed API and a tiler | [0](#course-geo-apps-ch0), [6](#course-geo-apps-ch6), [7](#course-geo-apps-ch7), [8](#course-geo-apps-ch8), [18](#course-geo-apps-ch18) |
| 3 · Identity | Who may see and do what | [9](#course-geo-apps-ch9), [10](#course-geo-apps-ch10), [11](#course-geo-apps-ch11) |
| 4 · Validation | A human has the final say on every plume | [12](#course-geo-apps-ch12), [13](#course-geo-apps-ch13) |
| 5 · Apps | Attribution, analysis and watchlists | [14](#course-geo-apps-ch14), [15](#course-geo-apps-ch15), [16](#course-geo-apps-ch16) |
| 6 · Loop | Vetted truth back to models, pipelines and benchmarks | [17](#course-geo-apps-ch17), [18](#course-geo-apps-ch18) |
:::

Running-example data: PlumeViewer's products (enhancement tiles, plume outlines, infrastructure, persistency) over the [data-structures](#course-data-structures) course's methane data model; [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) and the [Carbon Mapper data portal](https://data.carbonmapper.org/) as public sources; [geoapps](https://github.com/jejjohnson/geoapps). GeoBench cards: atm.ch4.\*. Other projects for this course are in the [capstone bank](#course-capstone-bank).

(course-geo-apps-plume-watch)=
:::{note} A second, smaller example: the plume watch
Some chapters carry a dropdown titled "The plume watch": a small team's daily methane watch over the Permian, here asking how its review app writes labels and who may write what. The example is introduced in the [databases course](#course-databases-plume-watch).
:::

(course-geo-apps-contents)=
## Nineteen chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-geo-apps-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-geo-apps-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">The seam</span><span class="gs-co-lshort">browser-only or a thin server?</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-geo-apps-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">HTTP for geo</span><span class="gs-co-lshort">range requests, CORS, ETags, caching</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-geo-apps-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Files laid out for browsers</span><span class="gs-co-lshort">COG overviews, Zarr chunks, GeoParquet row groups, PMTiles, static STAC</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-geo-apps-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Spatial SQL in the browser</span><span class="gs-co-lshort">DuckDB-Wasm in a Web Worker</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-geo-apps-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">GPU rendering</span><span class="gs-co-lshort">vector tiles, colour ramps, uncertainty in shaders</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-geo-apps-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Where the browser breaks</span><span class="gs-co-lshort">memory, main thread, payload</span></span><span class="gs-co-lneeds">builds on 3, 4</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-geo-apps-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">API contracts</span><span class="gs-co-lshort">OpenAPI, Pydantic, errors, pagination</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-geo-apps-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Dynamic tiling and a STAC API</span><span class="gs-co-lshort">TiTiler, Martin, stac-fastapi</span></span><span class="gs-co-lneeds">builds on 2, 6</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-geo-apps-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Stateless and testable</span><span class="gs-co-lshort">horizontal scaling, dependency injection, tests</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-geo-apps-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Identity</span><span class="gs-co-lshort">OIDC, JWT, roles</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-geo-apps-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Signed URLs and private data</span><span class="gs-co-lshort">authorise on the server, read from storage</span></span><span class="gs-co-lneeds">builds on 1, 9</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-geo-apps-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Licences and access tiers</span><span class="gs-co-lshort">who may see, reuse and redistribute what</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-int" href="#course-geo-apps-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Labelling and validation</span><span class="gs-co-lshort">a human has the final say</span></span><span class="gs-co-lneeds">builds on 4, 6, 9</span></a>
<a class="gs-co-layer gs-co-int" href="#course-geo-apps-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Concurrent writes</span><span class="gs-co-lshort">transactions, optimistic locking, audit log</span></span><span class="gs-co-lneeds">builds on 6, 12</span></a>
<a class="gs-co-layer gs-co-int" href="#course-geo-apps-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Attribution</span><span class="gs-co-lshort">plume → source → facility → asset → operator</span></span><span class="gs-co-lneeds">builds on 12, 13</span></a>
<a class="gs-co-layer gs-co-int" href="#course-geo-apps-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Analysis and research</span><span class="gs-co-lshort">notebooks ↔ app, what-if reruns, user-callable ETL</span></span><span class="gs-co-lneeds">builds on 3, 6</span></a>
<a class="gs-co-layer gs-co-par" href="#course-geo-apps-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Watchlists and alerts</span><span class="gs-co-lshort">push: webhooks, email, websockets</span></span><span class="gs-co-lneeds">builds on 6, 13</span></a>
<a class="gs-co-layer gs-co-par" href="#course-geo-apps-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Closing the loop</span><span class="gs-co-lshort">vetted truth back down the stack</span></span><span class="gs-co-lneeds">builds on 13</span></a>
<a class="gs-co-layer gs-co-par" href="#course-geo-apps-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Running it</span><span class="gs-co-lshort">containers, logs, dashboards, smoke tests</span></span><span class="gs-co-lneeds">builds on 8</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-geo-apps-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">the validation and watchlist apps of geoapps</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Where does the compute live?</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part II · Reading directly from storage</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part III · A thin server</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part IV · Who may see and do what</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · State: the apps that write</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · Loops and operations</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-geo-apps-chain)=
## The chain

(fig-course-geo-apps-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`The seam` {span .gs-lvl}`ch. 0` {span .gs-q}`browser-only or a thin server`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`HTTP` {span .gs-lvl}`ch. 1` {span .gs-q}`ranges, CORS, caching`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Files for browsers` {span .gs-lvl}`ch. 2` {span .gs-q}`COG, PMTiles, sorted GeoParquet, static STAC`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`The page computes and draws` {span .gs-lvl}`ch. 3, 4` {span .gs-q}`DuckDB-Wasm, MapLibre, deck.gl`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Measured seam` {span .gs-lvl}`ch. 5` {span .gs-q}`laptop and phone`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Thin API and tiler` {span .gs-lvl}`ch. 6–8` {span .gs-q}`OpenAPI, TiTiler, Martin`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Identity and access` {span .gs-lvl}`ch. 9–11` {span .gs-q}`OIDC, roles, signed URLs, licences`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Validation` {span .gs-lvl}`ch. 12, 13` {span .gs-q}`a human decides; locks and an audit log`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Attribution, analysis` {span .gs-lvl}`ch. 14, 15` {span .gs-q}`evidence and review; notebooks ↔ app`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Watchlists and alerts` {span .gs-lvl}`ch. 16` {span .gs-q}`push to the people who care`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`The loop` {span .gs-lvl}`ch. 17, 18` {span .gs-q}`labels → retrain → rescore`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Back down the stack` {span .gs-lvl}`databases, orchestration, scientific ML, GeoBench` {span .gs-q}`vetted labels, reruns, rescoring`
:::
::::

:::{div}
:class: gs-figcap
Each box is one step from a static page to a platform where people change the data and the stack learns from it, coloured by its part.
The dashed box is where this course hands over.
:::
:::::

(course-geo-apps-how-to-read)=
## How to read a chapter

The chain above goes from the seam between browser and server, through direct reads, a thin API, identity and the six apps, to the loop back down the stack. Each box names the chapters that teach it.

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

Toolbox, GeoStack, the other courses and scales
: Folded: the libraries to use, where the topic stands in GeoStack today, the chapters of the other courses it touches, and how it changes across scales.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

**core**: every chapter is core. Every card links the databases, orchestration, engineering and visualisation chapters it touches.

(course-geo-apps-toolbox)=
## The reference toolbox

TypeScript in the browser, Python on the server.

:::{table} The reference toolbox.
:label: tbl-course-geo-apps-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **TypeScript, MapLibre GL, `deck.gl`** | The front end | Chapters 3–5, 12–16. |
| **DuckDB-Wasm** | SQL in the browser | Chapter 3. |
| **FastAPI and Pydantic** | The thin API | Chapters 6–10. |
| **TiTiler, Martin, stac-fastapi** | Dynamic tiles and search | Chapter 7. |
| **PostGIS and SQLAlchemy** | State and writes | Chapters 12–14. |
| **Docker, OpenTelemetry, Playwright** | Running and testing it | Chapter 18. |
:::

(course-geo-apps-steps)=
## Where geoapps meets this course

This course builds pieces of geoapps; the stack below supplies the products and receives the labels.

:::{table} Where geoapps meets this course.
:label: tbl-course-geo-apps-steps
| Part | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| geoapps | **`github.com`/jejjohnson/geoapps** | all | The platform this course builds pieces of. |
| catalogue | **GeoParquet, STAC** | [2](#course-geo-apps-ch2), [7](#course-geo-apps-ch7) | Bring your own data, public or private. |
| loop | **pipekit, GeoBench** | [17](#course-geo-apps-ch17) | Where vetted labels go. |
| No home yet | **browser layouts helpers, a geoapps Python client, alert delivery** | [2](#course-geo-apps-ch2), [15](#course-geo-apps-ch15), [16](#course-geo-apps-ch16) | Candidates for the platform. |
:::

(course-geo-apps-trad)=
## From a traditional course to our chapters

Where each topic of a web-development, web-GIS or API-design course lands here, with a free resource to read alongside.

:::{table} From a traditional course to our chapters.
:label: tbl-course-geo-apps-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| HTTP and the web | [1](#course-geo-apps-ch1) | [MDN Web Docs, HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) |
| Cloud-native geospatial formats | [2](#course-geo-apps-ch2) | [Cloud-Native Geospatial Foundation, guides](https://guide.cloudnativegeo.org/) |
| Databases in the browser | [3](#course-geo-apps-ch3) | [DuckDB-Wasm documentation](https://duckdb.org/docs/api/wasm/overview) |
| Web maps | [4](#course-geo-apps-ch4), [5](#course-geo-apps-ch5) | [MapLibre GL JS documentation](https://maplibre.org/maplibre-gl-js/docs/) |
| Web APIs | [6](#course-geo-apps-ch6), [8](#course-geo-apps-ch8) | [FastAPI documentation](https://fastapi.tiangolo.com/) |
| Dynamic tiling | [7](#course-geo-apps-ch7) | [TiTiler documentation](https://developmentseed.org/titiler/) |
| Web security | [9](#course-geo-apps-ch9), [10](#course-geo-apps-ch10), [11](#course-geo-apps-ch11) | [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) |
| Transactions and consistency | [13](#course-geo-apps-ch13) | [Kleppmann, Designing Data-Intensive Applications (O'Reilly)](https://dataintensive.net/) |
| Validation, attribution, analysis, alerts, loops, operations | [12](#course-geo-apps-ch12), [14](#course-geo-apps-ch14), [15](#course-geo-apps-ch15), [16](#course-geo-apps-ch16), [17](#course-geo-apps-ch17), [18](#course-geo-apps-ch18) |  |
:::

(course-geo-apps-code-conventions)=
## Code conventions

Each card's sketch is its build step on geoapps. The server side is Python (FastAPI, Pydantic, SQLAlchemy); the browser side is TypeScript (MapLibre GL, deck.gl, DuckDB-Wasm), shown as a string inside the Python sketch where a chapter needs it. Every sketch opens with a shapes header and puts the rule it applies, with units where there are units, above each block. Helpers the sketches name but do not define (`query_plumes`, `hilbert_index`, `dispatch`) are left for the student. Nothing has been run.

```{code-block} python
:caption: The imports every sketch assumes.
import httpx
import jwt
import pandas as pd
import pytest
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, select, text, update
from testcontainers.postgres import PostgresContainer
from titiler.core.factory import TilerFactory

import geoapps
import pipekit
```

(course-geo-apps-part-1)=
## Part I · Where does the compute live?

The seam between what a browser can do alone and what needs a thin server, and the HTTP that both stand on.

(course-geo-apps-ch0)=
### 0 · The seam

**Core** · browser-only or a thin server? · stages 1 · Browser, 2 · Server

A lot can run in the browser now: reading maps, filtering tables, drawing millions of points. Some things never can: keeping secrets, letting two people edit safely, running a big model. Knowing where that line is decides the architecture.

Builds on
: nothing: start here

Concepts
: what the browser does well (static and chunked reads, client SQL, GPU drawing) and where it breaks (memory, secrets, concurrent writes, heavy compute); the decision table: requirement → browser or thin server; costs on each side.

Trade-offs
: Browser-only is cheap, fast and public; a server is needed the moment data is private, shared writes happen, or compute is heavy.

Geoscience
: For geoapps on PlumeViewer's data: browsing tiles and plume outlines stays in the browser; validating a plume, linking it to an operator or creating a watchlist needs the server.

ML
: Serving a model in the browser (ONNX, WebGPU) against behind an API.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: A decision table.

In GeoStack
: geoapps: FastAPI, Postgres, a GeoParquet catalogue; bring your own data.

Databases
: [25 · Hand-off to serving](#course-databases-ch25)

Orchestration
: [20 · Serving](#course-orchestration-ch20)

Engineering
: [9 · API design](#course-engineering-ch9)

Visualisation
: [12 · Static web reports](#course-visualisation-ch12)

Across scales
: The seam moves as data and users grow.
:::

:::{caution} Pitfall
A server for what a static file could do; private data in a static bucket.
:::

::::{exercise} Build
:label: course-geo-apps-build-0
:nonumber:
Sort the geoapps requirements into browser-only and thin-server, with the reason for each.
::::

::::{solution} course-geo-apps-build-0
:class: dropdown
The seam for geoapps: each requirement, where it runs, and why.

```python
# Shapes: geoapps requirements, one row each

# where the compute lives: browser (B) or thin server (S), and why
seam = pd.DataFrame(
    [
        ("browse tiles and plume outlines", "B", "static, chunked, public"),
        ("filter a year of detections", "B", "GeoParquet by range requests"),
        (
            "mosaic every scene over a site",
            "S",
            "dozens of scenes exceed browser memory",
        ),
        ("view a private customer scene", "S", "the client cannot hold secrets"),
        ("validate a plume", "S", "shared state, concurrent writers"),
        ("rerun quantification", "S", "heavy compute; async job"),
    ],
    columns=["requirement", "where", "why"],
)
```
::::

(course-geo-apps-ch1)=
### 1 · HTTP for geo

**Core** · range requests, CORS, ETags, caching · stages 1 · Browser

A browser asks for bytes over HTTP. Ask for just the bytes you need, let the browser and the network remember them, and make sure the server allows the page to ask.

Builds on
: [0 · The seam](#course-geo-apps-ch0)

Concepts
: byte-range requests; CORS preflight and headers; ETags and conditional requests; Cache-Control; CDN edge caching; latency budgets; HTTP/2 multiplexing.

Trade-offs
: Long caches make pages fast and updates slow; short caches the reverse.

Geoscience
: An EMIT enhancement COG read by range requests from a bucket with CORS for the geoapps origin, cached at the CDN for a day, revalidated by ETag.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: curl, browser dev tools.

In GeoStack
: —

Databases
: [20 · Object storage](#course-databases-ch20)

Orchestration
: [3 · Stream](#course-orchestration-ch3)

Engineering
: none

Visualisation
: [12 · Static web reports](#course-visualisation-ch12)

Across scales
: CDNs turn one origin into many.
:::

:::{caution} Pitfall
Forgetting CORS; caching mutable files forever.
:::

::::{exercise} Build
:label: course-geo-apps-build-1
:nonumber:
Serve a COG from a bucket with CORS, caching and ETags, and read one tile by range request.
::::

::::{solution} course-geo-apps-build-1
:class: dropdown
HTTP for one COG: a range request, CORS, and conditional revalidation by ETag.

```python
# Shapes: one COG on object storage

# one tile's bytes: a range request, not the whole file   [B]
headers = {"Range": "bytes=16384-81919", "Origin": "https://geoapps.example.org"}
resp = httpx.get(cog_url, headers=headers)
assert resp.status_code == 206
assert resp.headers["access-control-allow-origin"] == "https://geoapps.example.org"

# conditional revalidation: 304 if unchanged, no body sent
again = httpx.get(cog_url, headers={**headers, "If-None-Match": resp.headers["etag"]})
assert again.status_code == 304

# cache policy for immutable, versioned files
bucket_headers = {"Cache-Control": "public, max-age=86400, immutable"}
```
::::

(course-geo-apps-part-2)=
## Part II · Reading directly from storage

Files laid out for browsers, spatial SQL and GPU rendering in the page, and measuring where the browser breaks.

(course-geo-apps-ch2)=
### 2 · Files laid out for browsers

**Core** · COG overviews, Zarr chunks, GeoParquet row groups, PMTiles, static STAC · stages 1 · Browser

The same file can be quick or slow to read from a browser depending on how it is cut up inside. Cut it for the way people look at it.

Builds on
: [1 · HTTP for geo](#course-geo-apps-ch1)

Concepts
: COG overviews and internal tiling; Zarr chunk shapes for map views against time series; GeoParquet sorted by space with small row groups; PMTiles for vectors; static STAC catalogues; the boundary with databases: same file, different reader.

Trade-offs
: Chunks for maps make time series slow, and the reverse; two layouts can be cheaper than one compromise.

Geoscience
: Plume outlines and facilities as PMTiles; detections as GeoParquet sorted by Hilbert curve; enhancement tiles as COGs with overviews; a static STAC catalogue of scenes.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: rio-cogeo, tippecanoe, GeoParquet tools.

In GeoStack
: Databases lays files out for queries and batch jobs; this chapter for browsers.

Databases
: [16 · Partitioning](#course-databases-ch16); [20 · Object storage](#course-databases-ch20); [22 · Lakehouse tables](#course-databases-ch22); [23 · Catalogues](#course-databases-ch23)

Orchestration
: [3 · Stream](#course-orchestration-ch3)

Engineering
: none

Visualisation
: [12 · Static web reports](#course-visualisation-ch12)

Across scales
: Layouts decide whether reads scale with the view or with the file.
:::

:::{caution} Pitfall
One layout for every reader; GeoParquet unsorted with huge row groups.
:::

::::{exercise} Build
:label: course-geo-apps-build-2
:nonumber:
Lay out detections as Hilbert-sorted GeoParquet, outlines as PMTiles, tiles as COGs, and scenes as a static STAC catalogue.
::::

::::{solution} course-geo-apps-build-2
:class: dropdown
Laying files out for browsers: Hilbert-sorted GeoParquet with bounding-box covering columns, PMTiles, COGs.

```python
# Shapes: N_d detections; outlines; tiles; scenes

# detections sorted along a Hilbert curve, small row groups for spatial range reads
detections = detections.assign(h=hilbert_index(detections.geometry, level=16))
detections.sort_values("h").to_parquet(
    "detections.parquet", row_group_size=20_000, write_covering_bbox=True
)

# outlines and facilities as PMTiles; zoom range for the app
subprocess.run(
    ["tippecanoe", "-o", "outlines.pmtiles", "-Z4", "-z14", "outlines.geojson"]
)

# enhancement tiles as COGs with overviews
cog_translate(
    "enhancement.tif",
    "enhancement_cog.tif",
    cog_profiles.get("deflate"),
    overview_level=5,
)
```
::::

(course-geo-apps-ch3)=
### 3 · Spatial SQL in the browser

**Core** · DuckDB-Wasm in a Web Worker · stages 1 · Browser

A database can run inside the web page. It reads the parts of a remote file it needs and answers questions without a server.

Builds on
: [2 · Files laid out for browsers](#course-geo-apps-ch2)

Concepts
: DuckDB-Wasm; Web Workers so the page stays responsive; reading remote GeoParquet by range requests; spatial functions; result size budgets.

Trade-offs
: Client SQL scales with the user's machine and the file layout; past a few hundred thousand rows per query it needs a server.

Geoscience
: In geoapps, filtering a year of detections by region, rate and date range in the browser, from GeoParquet on object storage.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: DuckDB-Wasm, TypeScript.

In GeoStack
: —

Databases
: [1 · Tables and core operations](#course-databases-ch1); [11 · Query processing](#course-databases-ch11); [22 · Lakehouse tables](#course-databases-ch22)

Orchestration
: none

Engineering
: none

Visualisation
: [12 · Static web reports](#course-visualisation-ch12)

Across scales
: Client SQL scales with the user's machine.
:::

:::{caution} Pitfall
Running heavy queries on the main thread.
:::

::::{exercise} Build
:label: course-geo-apps-build-3
:nonumber:
Filter a year of detections in the browser with DuckDB-Wasm in a Web Worker.
::::

::::{solution} course-geo-apps-build-3
:class: dropdown
Spatial SQL in the browser: DuckDB-Wasm in a Web Worker reading only the row groups it needs.

```python
# Shapes: N_d detections in a remote GeoParquet; result ≤ 50,000 rows

# in a Web Worker, so the page stays responsive
worker_ts = """
const db = await initDuckDB();                       // DuckDB-Wasm
await db.query(`INSTALL spatial; LOAD spatial;`);
const rows = await db.query(`
  SELECT id, rate_kg_h, rate_sd, ST_AsWKB(geometry) AS geom
  FROM read_parquet('https://data.example.org/detections.parquet')
  WHERE bbox.xmin > -104.5 AND bbox.xmax < -101.5          -- range reads only
    AND date BETWEEN '2026-01-01' AND '2026-06-30' AND rate_kg_h > 200
  LIMIT 50000`);
postMessage(rows.toArray());
"""
```
::::

(course-geo-apps-ch4)=
### 4 · GPU rendering

**Core** · vector tiles, colour ramps, uncertainty in shaders · stages 1 · Browser

The graphics card can draw millions of points and recolour a map instantly. Give it the data and the rules, and it does the rest.

Builds on
: [2 · Files laid out for browsers](#course-geo-apps-ch2)

Concepts
: MapLibre GL and `deck.gl`; vector and raster tiles; data-driven styling; colour ramps on the GPU; uncertainty encodings (from Viz & Communication) in shaders; picking.

Trade-offs
: GPU rendering is fast and needs care with precision and memory.

Geoscience
: PlumeViewer's map: enhancement tiles with a fixed ramp, plume outlines, facilities, and rates whose saturation falls with uncertainty.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: MapLibre GL JS, `deck.gl`.

In GeoStack
: Encodings from Viz & Communication.

Databases
: none

Orchestration
: none

Engineering
: none

Visualisation
: [2 · Colour](#course-visualisation-ch2); [3 · Honest maps](#course-visualisation-ch3); [5 · Uncertainty on fields](#course-visualisation-ch5)

Across scales
: GPUs scale to millions of features per frame.
:::

:::{caution} Pitfall
Colour ramps baked into tiles so the user cannot change them.
:::

::::{exercise} Build
:label: course-geo-apps-build-4
:nonumber:
Render tiles, outlines and rates with uncertainty-driven saturation in MapLibre and `deck.gl`.
::::

::::{solution} course-geo-apps-build-4
:class: dropdown
GPU rendering: rate as size, uncertainty as saturation; tiles and outlines as sources.

```python
# Shapes: tiles; outlines; N_d rates with standard deviations

# saturation falls with relative uncertainty: s = 1 − min(σ/Q, 1)   [–]
map_ts = """
const plumes = new ScatterplotLayer({
  data: detections,
  getPosition: d => [d.lon, d.lat],
  getRadius: d => Math.sqrt(d.rate_kg_h) * 20,
  getFillColor: d =>
    rampWithSaturation(d.rate_kg_h, 1 - Math.min(d.rate_sd / d.rate_kg_h, 1)),
  pickable: true,
});
map.addSource("enh", {
  type: "raster", tiles: [tilerUrl + "/{z}/{x}/{y}?rescale=0,1500"],
});
map.addSource("outlines", {type: "vector", url: "pmtiles://outlines.pmtiles"});
"""
```
::::

(course-geo-apps-ch5)=
### 5 · Where the browser breaks

**Core** · memory, main thread, payload · stages 1 · Browser

Push work to the browser until it hurts, then measure where. That measurement, not a rule of thumb, decides when a server is needed.

Builds on
: [3 · Spatial SQL in the browser](#course-geo-apps-ch3); [4 · GPU rendering](#course-geo-apps-ch4)

Concepts
: memory ceilings; main-thread blocking and Web Workers; payload size; time to first render; benchmarks on a mid-range laptop and a phone; the measured seam.

Trade-offs
: A benchmark on a fast laptop hides the phone; one on a phone may sell the browser short.

Geoscience
: Detections per query, scenes per mosaic and points on the map, each pushed until the page stalls, on a laptop and a phone.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Browser profiler, Lighthouse.

In GeoStack
: —

Databases
: none

Orchestration
: [1 · The machine](#course-orchestration-ch1); [17 · Observability and cost](#course-orchestration-ch17)

Engineering
: [15 · Performance in CI](#course-engineering-ch15)

Visualisation
: none

Across scales
: Phones set the floor.
:::

:::{caution} Pitfall
Benchmarking only on a fast laptop.
:::

::::{exercise} Build
:label: course-geo-apps-build-5
:nonumber:
Benchmark detections per query and points on the map on a laptop and a phone, and record the seam.
::::

::::{solution} course-geo-apps-build-5
:class: dropdown
Measuring the seam on two devices.

```python
# Shapes: N ∈ {10³, 10⁴, 10⁵, 10⁶} points; two devices

# time to first render and peak memory, per size and device   [ms], [MB]
results = []
for device in ("laptop-mid", "phone-mid"):
    for n in (1_000, 10_000, 100_000, 1_000_000):
        page = launch(device).goto(f"/bench?n={n}")
        results.append(
            {
                "device": device,
                "n": n,
                "first_render_ms": page.metric("first-render"),
                "heap_mb": page.metric("js-heap") / 1e6,
                "long_tasks": page.metric("long-tasks"),
            }
        )
seam = pd.DataFrame(results).query("first_render_ms > 1000 or long_tasks > 0")
```
::::

(course-geo-apps-part-3)=
## Part III · A thin server

Strict contracts, dynamic tiles and a STAC API, kept stateless and testable.

(course-geo-apps-ch6)=
### 6 · API contracts

**Core** · OpenAPI, Pydantic, errors, pagination · stages 2 · Server

An API is a promise. Write the promise down, check every request against it, and say clearly what went wrong.

Builds on
: [0 · The seam](#course-geo-apps-ch0)

Concepts
: OpenAPI from Pydantic models; typed GeoJSON and GeoParquet responses; pagination and cursors; error semantics (RFC 9457 problem details); versioning.

Trade-offs
: A strict contract is slow to change and safe to depend on.

Geoscience
: geoapps' API: GET plumes with filters and cursors, POST a validation decision, GET a source's history, each typed.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: FastAPI, Pydantic.

In GeoStack
: geoapps backend.

Databases
: [1 · Tables and core operations](#course-databases-ch1); [25 · Hand-off to serving](#course-databases-ch25)

Orchestration
: [20 · Serving](#course-orchestration-ch20)

Engineering
: [8 · Types and contracts](#course-engineering-ch8); [9 · API design](#course-engineering-ch9); [10 · Versioning and change](#course-engineering-ch10)

Visualisation
: none

Across scales
: Cursors scale; offsets do not.
:::

:::{caution} Pitfall
Untyped JSON; offset pagination over changing data.
:::

::::{exercise} Build
:label: course-geo-apps-build-6
:nonumber:
Write the geoapps API contract with Pydantic models, cursors and problem-detail errors.
::::

::::{solution} course-geo-apps-build-6
:class: dropdown
A typed API resource with cursor pagination.

```python
# Shapes: one resource, typed


class PlumeOut(BaseModel):
    id: UUID
    detected_at: datetime
    rate_kg_h: float
    rate_sd_kg_h: float
    status: Literal["candidate", "confirmed", "rejected"]
    geometry: Polygon


@app.get("/plumes", response_model=Page[PlumeOut])
def list_plumes(
    bbox: BBox = Depends(),
    cursor: str | None = None,
    limit: int = 200,
    db: Session = Depends(get_db),
):
    rows, next_cursor = query_plumes(db, bbox, cursor, min(limit, 1_000))
    return Page(items=rows, next_cursor=next_cursor)
```
::::

(course-geo-apps-ch7)=
### 7 · Dynamic tiling and a STAC API

**Core** · TiTiler, Martin, stac-fastapi · stages 2 · Server

Some maps cannot be prepared in advance: a mosaic of whatever scenes match a search, a colour ramp the user just chose. A tiler makes those tiles when asked.

Builds on
: [2 · Files laid out for browsers](#course-geo-apps-ch2); [6 · API contracts](#course-geo-apps-ch6)

Concepts
: dynamic raster tiling from COGs (TiTiler); vector tiles from PostGIS (Martin); mosaics; a STAC API for searching collections too big for static catalogues; caching dynamic tiles.

Trade-offs
: Dynamic tiles are flexible and cost compute per view; static tiles are cheap and fixed.

Geoscience
: A mosaic of every EMIT scene over a site in a month, rendered on demand with the analyst's rescale; detections served as vector tiles from PostGIS.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: TiTiler, Martin, stac-fastapi.

In GeoStack
: —

Databases
: [23 · Catalogues](#course-databases-ch23); [25 · Hand-off to serving](#course-databases-ch25)

Orchestration
: [20 · Serving](#course-orchestration-ch20)

Engineering
: none

Visualisation
: [12 · Static web reports](#course-visualisation-ch12)

Across scales
: Dynamic tiles scale with caching.
:::

:::{caution} Pitfall
Dynamic tiles with no cache.
:::

::::{exercise} Build
:label: course-geo-apps-build-7
:nonumber:
Serve an on-demand EMIT mosaic with TiTiler and detections as vector tiles with Martin.
::::

::::{solution} course-geo-apps-build-7
:class: dropdown
Dynamic tiles and a STAC-driven mosaic.

```python
# Shapes: a STAC search → N scenes → one mosaic

# dynamic raster tiles from COGs, rescaled per request
app.include_router(TilerFactory(router_prefix="/cog").router, prefix="/cog")

# a mosaic of every EMIT scene over a site in a month, found by STAC search
items = stac.search(
    collections=["emit-l2b-ch4enh"],
    intersects=site_geom,
    datetime="2026-07-01/2026-07-31",
).item_collection()
mosaic_id = register_mosaic([i.assets["ch4enh"].href for i in items])
tile_url = f"/mosaic/{mosaic_id}/tiles/{{z}}/{{x}}/{{y}}?rescale=0,1500"

# detections as vector tiles straight from PostGIS: martin --config martin.yaml
```
::::

(course-geo-apps-ch8)=
### 8 · Stateless and testable

**Core** · horizontal scaling, dependency injection, tests · stages 2 · Server

If the server remembers nothing between requests, you can run as many copies as you need and test each request alone.

Builds on
: [6 · API contracts](#course-geo-apps-ch6)

Concepts
: statelessness; dependency injection for the database and storage; contract tests; tests against a real Postgres in a container; load tests.

Trade-offs
: Stateless servers push state to the database, which must then carry it.

Geoscience
: The geoapps API tested against a Postgres container with fixtures of plumes, sources and decisions.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: pytest, testcontainers, Locust.

In GeoStack
: —

Databases
: [17 · Transactions](#course-databases-ch17)

Orchestration
: [15 · Failure](#course-orchestration-ch15)

Engineering
: [4 · Testing basics](#course-engineering-ch4); [13 · Continuous integration](#course-engineering-ch13)

Visualisation
: none

Across scales
: Statelessness scales horizontally.
:::

:::{caution} Pitfall
Tests against SQLite when production is Postgres.
:::

::::{exercise} Build
:label: course-geo-apps-build-8
:nonumber:
Test the API against a Postgres container, then load-test it.
::::

::::{solution} course-geo-apps-build-8
:class: dropdown
Testing against a real PostGIS in a container.

```python
# Shapes: a Postgres container with fixtures


@pytest.fixture(scope="session")
def db():
    with PostgresContainer("postgis/postgis:16-3.4") as pg:
        engine = create_engine(pg.get_connection_url())
        load_fixtures(engine, "tests/fixtures/plumes.sql")
        yield engine


def test_list_plumes_paginates(client, db):
    first = client.get("/plumes?limit=2").json()
    second = client.get(f"/plumes?limit=2&cursor={first['next_cursor']}").json()
    first_ids = {p["id"] for p in first["items"]}
    assert first_ids.isdisjoint(p["id"] for p in second["items"])
```
::::

(course-geo-apps-part-4)=
## Part IV · Who may see and do what

Identity, roles, signed URLs and licences, without rolling your own crypto.

(course-geo-apps-ch9)=
### 9 · Identity

**Core** · OIDC, JWT, roles · stages 3 · Identity

Prove who you are with someone you both trust, carry that proof with each request, and let the server decide what you may do.

Builds on
: [6 · API contracts](#course-geo-apps-ch6)

Concepts
: OIDC and OAuth 2.0 flows; JWT verification; roles (viewer, validator, admin); scopes; never rolling your own crypto.

Trade-offs
: An external identity provider is one more dependency and far fewer security bugs.

Geoscience
: geoapps with roles: viewers browse, validators decide plumes, admins manage sources and data; a lone researcher is all three.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: an OIDC provider, PyJWT, FastAPI security.

In GeoStack
: —

Databases
: none

Orchestration
: none

Engineering
: [19 · Security and the supply chain](#course-engineering-ch19)

Visualisation
: none

Across scales
: Roles scale from one person to a team.
:::

:::{caution} Pitfall
Rolling your own auth; trusting a JWT without verifying it.
:::

::::{exercise} Build
:label: course-geo-apps-build-9
:nonumber:
Protect the API with OIDC and three roles.
::::

::::{solution} course-geo-apps-build-9
:class: dropdown
Verifying a JWT from an OIDC provider and requiring roles.

```python
# Shapes: a JWT from an OIDC provider; three roles


def current_user(token: str = Depends(oauth2_scheme)) -> User:
    claims = jwt.decode(
        token,
        jwks.get_signing_key_from_jwt(token).key,
        algorithms=["RS256"],
        audience="geoapps",
        issuer=ISSUER,
    )
    return User(id=claims["sub"], roles=set(claims.get("roles", [])))


def require(role: str):
    def check(user: User = Depends(current_user)) -> User:
        if role not in user.roles:
            raise HTTPException(403, f"needs role {role}")
        return user

    return check
```
::::

(course-geo-apps-pw-r7)=
::::::{dropdown} The plume watch · Who may do what

*The database, not the app, decides who may write what* · plume-watch stages: Review, Notify

A building's doors check badges, not the receptionist's memory. If only the web app knows that labellers may not edit plumes, then a grid tool, a notebook or a `psql` session opened by the same person can. Put the rules on the doors: roles and grants for tables and columns, row-level security for rows, and one session setting that says which person is acting.

**Concepts**

- **Roles are groups.** `labeller`, `attributor`, `analyst`, `pipeline` and `public_export` are roles that cannot log in. People log in through the app, whose login role switches to one of these per request.
- **Grants** are per schema, table and column: everyone inside reads everything; each role writes only its own tables; a labeller updates only some columns of a label.
- **Row-level security** filters rows by a policy: a private note is visible to its author only.
- **The actor.** The app sets one setting per transaction, `app.actor`, to the person's identity (a Keycloak subject). `created_by`, `reviewer`, the audit trail and the policies all read it through one function, `audit.actor()`, which falls back to the database user for pipelines and `psql`.
- **`SET LOCAL`** scopes the role and the actor to the transaction, so a pooled connection never leaks one person's identity into the next request.

**Trade-offs**

| Where access is checked | Gains | Costs |
| --- | --- | --- |
| database roles, grants, RLS | holds for every client; auditable | roles to manage; errors to translate |
| app only, one powerful DB user | simple | any other client bypasses everything |
| one DB user per person | exact | thousands of roles; poor with connection pools |

**Example**

```sql
-- the actor: the person if the app said so, else the database user
CREATE FUNCTION audit.actor() RETURNS text LANGUAGE sql STABLE AS $$
  SELECT coalesce(nullif(current_setting('app.actor', true), ''), session_user)
$$;

CREATE ROLE labeller NOLOGIN;
GRANT USAGE ON SCHEMA obs TO labeller;
GRANT SELECT ON ALL TABLES IN SCHEMA obs TO labeller;
GRANT INSERT ON obs.label TO labeller;
GRANT UPDATE (decision, mask, confidence, comment, lock_version) ON obs.label TO labeller;

-- private notes are their author's
ALTER TABLE team.note ENABLE ROW LEVEL SECURITY;
CREATE POLICY note_read ON team.note FOR SELECT
  USING (visibility = 'team' OR author = audit.actor());

-- what the app does at the start of each request
BEGIN;
SET LOCAL app.actor = 'kc|7f3a...';     -- the person
SET LOCAL ROLE labeller;                -- what they may do
-- ... the request's reads and writes ...
COMMIT;
```

:::{caution} Pitfall
A view or function runs with the rights of the role that calls it, unless declared otherwise. A public view that calls a helper function reading `infra` will fail for `public_export`, which may not read `infra`, even though the view itself is granted. The campaign schema hit exactly this in its tests: `app.public_plume` called `infra.operator_at()`. Either join the tables directly inside the view (views run with their owner's rights for the tables they name), or declare the function `SECURITY DEFINER` with a fixed `search_path`, and know that it then bypasses the caller's grants.
:::

::::{exercise} Plume watch
:label: course-geo-apps-pw-r7-ex
:nonumber:
The public site must show confirmed plumes with their rate, but no operator, no notification, and no rate from a provider whose licence forbids republishing. Which role does the site use, what is it granted, and where does the licence rule live?
::::

::::{solution} course-geo-apps-pw-r7-ex
:class: dropdown
A `public_export` role, granted `USAGE` on the `app` schema and `SELECT` on one view, `app.public_plume`, and nothing else. The licence rule lives in the view's `WHERE` and `CASE` clauses, reading the licence from the dataset table, so it holds for any client that uses the role. Granting the role the underlying tables, even read-only, would let it see the operator.

```sql
CREATE ROLE public_export NOLOGIN;
GRANT USAGE ON SCHEMA app TO public_export;
GRANT SELECT ON app.public_plume TO public_export;
```
::::

::::::

(course-geo-apps-ch10)=
### 10 · Signed URLs and private data

**Core** · authorise on the server, read from storage · stages 3 · Identity

The server checks who you are, then hands you a short-lived ticket to fetch the heavy bytes straight from storage. The big files never pass through the server.

Builds on
: [1 · HTTP for geo](#course-geo-apps-ch1); [9 · Identity](#course-geo-apps-ch9)

Concepts
: pre-signed URLs; expiry and scope; private buckets; per-user masks; audit of access.

Trade-offs
: Signed URLs scale and leak if shared within their lifetime.

Geoscience
: A private EMIT scene for a validator: the API checks the role and returns a 10-minute signed URL; the browser reads the COG directly.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: boto3, azure-storage-blob.

In GeoStack
: Bring your own private data.

Databases
: [20 · Object storage](#course-databases-ch20)

Orchestration
: none

Engineering
: [19 · Security and the supply chain](#course-engineering-ch19)

Visualisation
: none

Across scales
: Signed URLs keep bytes off the server at any scale.
:::

:::{caution} Pitfall
Long-lived signed URLs; private bytes streamed through the API.
:::

::::{exercise} Build
:label: course-geo-apps-build-10
:nonumber:
Serve private scenes through short-lived signed URLs.
::::

::::{solution} course-geo-apps-build-10
:class: dropdown
A short-lived signed URL for a private scene, with an audit entry.

```python
# Shapes: one private COG; a 10-minute URL


@app.get("/scenes/{scene_id}/url")
def scene_url(scene_id: str, user: User = Depends(require("validator"))):
    scene = scenes.get(scene_id)
    if not may_view(user, scene):
        raise HTTPException(404)
    url = s3.generate_presigned_url(
        "get_object", Params={"Bucket": scene.bucket, "Key": scene.key}, ExpiresIn=600
    )
    audit.log(user=user.id, action="sign_url", scene=scene_id)
    return {"url": url, "expires_in_s": 600}
```
::::

(course-geo-apps-ch11)=
### 11 · Licences and access tiers

**Core** · who may see, reuse and redistribute what · stages 3 · Identity

Every dataset comes with rules. The app has to know them and show them, and never serve what a user may not have.

Builds on
: [9 · Identity](#course-geo-apps-ch9)

Concepts
: data licences (open, attribution, non-commercial, restricted); provenance shown with every layer; access tiers by role and dataset; DOIs and citations.

Trade-offs
: Strict tiers protect partners and make sharing harder.

Geoscience
: Public plumes beside private customer scenes and restricted asset registries, each tagged with its licence and served only to the right roles.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: —

In GeoStack
: From databases chapter 25.

Databases
: [25 · Hand-off to serving](#course-databases-ch25)

Orchestration
: none

Engineering
: [21 · Open source](#course-engineering-ch21)

Visualisation
: none

Across scales
: Tiers multiply with partners.
:::

:::{caution} Pitfall
Licences in a README nobody reads.
:::

::::{exercise} Build
:label: course-geo-apps-build-11
:nonumber:
Tag every layer with its licence and serve it only to allowed roles.
::::

::::{solution} course-geo-apps-build-11
:class: dropdown
Licences and access tiers by role.

```python
# Shapes: layers × roles

LICENCES = {
    "plumes-public": "CC-BY-4.0",
    "emit-l2b": "public domain",
    "customer-scenes": "restricted",
    "asset-registry": "partner-only",
}
ACCESS = {
    "viewer": {"plumes-public", "emit-l2b"},
    "validator": {"plumes-public", "emit-l2b", "customer-scenes"},
    "admin": set(LICENCES),
}


def layers_for(user: User):
    allowed = set().union(*(ACCESS[r] for r in user.roles))
    return [{"id": l, "licence": LICENCES[l]} for l in sorted(allowed)]
```
::::

(course-geo-apps-part-5)=
## Part V · State: the apps that write

Labelling and validation, concurrent writes, attribution, analysis and research: where people change the data. The explorer (Part II) and the model lab (chapters 6, 7, 15) read only.

(course-geo-apps-ch12)=
### 12 · Labelling and validation

**Core** · a human has the final say · stages 4 · Validation

A model suggests a plume; a person decides whether it is real. No machine prediction becomes a plume without that decision.

Builds on
: [4 · GPU rendering](#course-geo-apps-ch4); [6 · API contracts](#course-geo-apps-ch6); [9 · Identity](#course-geo-apps-ch9)

Concepts
: the candidate queue; ranking candidates; multi-band and context inspection; keyboard-first triage; confirm, reject, redraw; confidence; the rule that unvalidated predictions are never published.

Trade-offs
: Fast triage keeps queues short; careful triage keeps labels right.

Geoscience
: geoapps app 1: candidates from discovery and monitoring, with bands, enhancement, wind and the site's history; each decision stored with who, when, confidence and model version.

ML
: Active learning chooses which candidates to show first.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: MapLibre, FastAPI.

In GeoStack
: geoapps app 1; PlumeViewer's discovery tab.

Databases
: [8 · Events and detections](#course-databases-ch8); [18 · Versioning](#course-databases-ch18)

Orchestration
: none

Engineering
: none

Visualisation
: [3 · Honest maps](#course-visualisation-ch3); [4 · Two uncertainties](#course-visualisation-ch4)

Across scales
: Queues grow with detections; ranking keeps them workable.
:::

:::{caution} Pitfall
ML predictions published before validation.
:::

::::{exercise} Build
:label: course-geo-apps-build-12
:nonumber:
Build the validation queue with keyboard triage, recording each decision.
::::

::::{solution} course-geo-apps-build-12
:class: dropdown
The validation queue and its decision model. P(real) is the detector's probability, P(known) the chance the source is already confirmed.

```python
# Shapes: a queue of N_c candidates; one decision each

# ranking: expected value of review ≈ P(real) × rate × (1 − P(already known))
queue = candidates.assign(
    priority=candidates.p_real * candidates.rate_kg_h * (1 - candidates.p_known)
).sort_values("priority", ascending=False)


class Decision(BaseModel):
    candidate_id: UUID
    verdict: Literal["confirm", "reject", "redraw"]
    confidence: float = Field(ge=0, le=1)
    outline: Polygon | None = None
    seen_version: int


# never published unvalidated: only confirmed plumes enter the public table
```
::::

(course-geo-apps-ch13)=
### 13 · Concurrent writes

**Core** · transactions, optimistic locking, audit log · stages 4 · Validation

Two people must never silently overwrite each other. Every change is checked against what the person saw, and every change is written down for good.

Builds on
: [6 · API contracts](#course-geo-apps-ch6); [12 · Labelling and validation](#course-geo-apps-ch12)

Concepts
: transactions in PostGIS; optimistic locking with version columns; conflict responses; append-only audit logs (user, time, decision, confidence, model version, code SHA); idempotent requests.

Trade-offs
: Locking is safe and annoying; last-write-wins is easy and loses work.

Geoscience
: Two validators open the same candidate; the second to save gets a conflict, sees the first decision, and chooses.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: SQLAlchemy, PostGIS.

In GeoStack
: —

Databases
: [17 · Transactions](#course-databases-ch17); [18 · Versioning](#course-databases-ch18)

Orchestration
: [15 · Failure](#course-orchestration-ch15)

Engineering
: none

Visualisation
: none

Across scales
: Conflicts grow with validators.
:::

:::{caution} Pitfall
Last write wins; decisions deleted rather than superseded.
:::

::::{exercise} Build
:label: course-geo-apps-build-13
:nonumber:
Add optimistic locking and an append-only audit log, and test two validators colliding.
::::

::::{solution} course-geo-apps-build-13
:class: dropdown
Optimistic locking with a version column, and the audit log.

```python
# Shapes: one candidate row with a version column


@app.post("/decisions")
def decide(d: Decision, user: User = Depends(require("validator")), db=Depends(get_db)):
    with db.begin():
        updated = db.execute(
            update(Candidate)
            .where(Candidate.id == d.candidate_id, Candidate.version == d.seen_version)
            .values(status=d.verdict, version=Candidate.version + 1)
        ).rowcount
        if updated == 0:
            raise HTTPException(409, "changed since you opened it")
        db.add(
            AuditEntry(
                user_id=user.id,
                at=utcnow(),
                decision=d.verdict,
                confidence=d.confidence,
                model_version=MODEL,
                code_sha=SHA,
            )
        )
```
::::

(course-geo-apps-pw-r6)=
::::::{dropdown} The plume watch · People editing rows

*Rows people edit need locks, history and allowed moves* · plume-watch stages: Review, Notify

Pipelines append; people edit. Two analysts open the same label at 10:00; one saves at 10:05, the other at 10:07 without having seen the first change. A notification is marked `closed` before it was ever `sent`. Neither is a bug in the code that wrote it: both are rules the schema did not state.

**Concepts**

- **Transactions** make a group of writes all-or-nothing. A scene's rows and its run's status commit together or not at all ([databases ch. 17](#course-databases-ch17)).
- **Lost updates.** Under the default `READ COMMITTED`, the second analyst's save silently overwrites the first. Transactions do not prevent this, because the two edits are in different transactions minutes apart.
- **Optimistic locking.** Each editable row carries `lock_version`. A save says "update this row *if it is still at the version I read*": `UPDATE ... WHERE id = $1 AND lock_version = $2`. Zero rows updated means someone else saved first; the app tells the person instead of overwriting.
- **State machines as data.** A notification moves `draft → ready → sent → acknowledged → responded → closed`, with a few side paths. Store the allowed moves as rows, and a trigger refuses any move not in the table and logs every move with who made it and why.

Write S for the set of states and T ⊆ S × S for the allowed moves. A change from s to s′ is accepted exactly when

```{math}
(s, s') \in T
```

and T is a table, so changing the process is an `INSERT`, not a deploy.

**Trade-offs**

| Concurrency control | Gains | Costs |
| --- | --- | --- |
| optimistic (`lock_version`) | no locks held while a person thinks; detects every conflict | the second person must redo their edit |
| pessimistic (`SELECT ... FOR UPDATE`) | no conflicts | a lock held for minutes blocks everyone |
| last write wins | simplest | silent data loss |
| field-level merge | fewer conflicts | complex; rarely worth it for review data |

**Example**

```sql
CREATE TABLE attr.notification_transition (
  from_state text, to_state text, PRIMARY KEY (from_state, to_state)
);
INSERT INTO attr.notification_transition VALUES
  ('draft', 'ready'), ('ready', 'draft'), ('ready', 'sent'),
  ('sent', 'acknowledged'), ('sent', 'responded'), ('sent', 'no_response'),
  ('acknowledged', 'responded'), ('responded', 'closed'), ('no_response', 'closed');

CREATE FUNCTION attr.notification_guard() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
  IF NEW.state IS DISTINCT FROM OLD.state AND NOT EXISTS (
       SELECT 1 FROM attr.notification_transition
       WHERE from_state = OLD.state AND to_state = NEW.state) THEN
    RAISE EXCEPTION '% to % is not allowed', OLD.state, NEW.state
      USING ERRCODE = 'check_violation';
  END IF;
  -- the lock: a trigger bumps the version, so no client can forget to
  NEW.lock_version := OLD.lock_version + 1;
  INSERT INTO attr.notification_event (notification_id, from_state, to_state, actor, note)
  VALUES (NEW.id, OLD.state, NEW.state, audit.actor(), current_setting('app.note', true));
  RETURN NEW;
END $$;

-- a save from the review app: succeeds only at the version the person read
UPDATE attr.notification
SET state = 'sent'
WHERE id = $1 AND lock_version = $2;     -- 0 rows: someone saved first
```

:::{caution} Pitfall
If the application bumps `lock_version` and a trigger bumps it too, every save adds two and every check fails. Give the counter one owner. When the database owns it, as here, the ORM must be told not to bump it ([Editing from apps](#course-geo-apps-pw-o7) shows how).
:::

::::{exercise} Plume watch
:label: course-geo-apps-pw-r6-ex
:nonumber:
A reviewer can change a label's decision, mask, confidence and comment, but never which candidate it labels. Two reviewers may label the same candidate, one label each. Write the constraints, the column-level grant and the guarded update.
::::

::::{solution} course-geo-apps-pw-r6-ex
:class: dropdown
```sql
CREATE TABLE obs.label (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  candidate_id  uuid NOT NULL REFERENCES obs.candidate ON DELETE CASCADE,
  decision      text NOT NULL CHECK (decision IN ('plume', 'not_plume', 'artefact', 'unsure')),
  mask          geometry(MultiPolygon, 4326),
  confidence    smallint CHECK (confidence BETWEEN 1 AND 3),
  comment       text,
  reviewer      text NOT NULL DEFAULT audit.actor(),
  lock_version  integer NOT NULL DEFAULT 1,
  CHECK (decision <> 'plume' OR mask IS NOT NULL),
  UNIQUE (candidate_id, reviewer)
);
GRANT INSERT ON obs.label TO labeller;
GRANT UPDATE (decision, mask, confidence, comment, lock_version) ON obs.label TO labeller;

UPDATE obs.label
SET decision = $3, mask = $4, confidence = $5, comment = $6
WHERE id = $1 AND lock_version = $2;
```

The column grant is what stops a labeller moving a label to another candidate: `candidate_id` is not in the list. Grants come next.
::::

::::::

(course-geo-apps-pw-o7)=
::::::{dropdown} The plume watch · Editing from apps

*People edit objects, and conflicts must surface* · plume-watch stages: Review, Notify

A person reads a label, thinks for five minutes, and saves. In those five minutes someone else may have saved the same label. The schema already refuses a stale write ([People editing rows](#course-geo-apps-pw-r6)); the app's job is to send the version the person saw, and to turn a refusal into a message instead of a crash or, worse, a silent overwrite.

**Concepts**

- **One session per request.** Open it when the request arrives, set the person's role and actor, commit or roll back, close. Nothing is cached between requests.
- **Version column.** Telling the ORM that `lock_version` is the row's version makes every `UPDATE` include `AND lock_version = <the value loaded>`, and raise `StaleDataError` when it matches no row.
- **Who bumps the version.** If the database bumps it in a trigger, the ORM must not: `version_id_generator=False` makes it check the old value and read the new one back. If the ORM bumps it, there must be no trigger. One owner.
- **Two checks, two races.** The form carries the version the person saw; the app compares it with the freshly loaded row (catches edits during the five minutes), then the ORM's `WHERE` catches edits between that load and the commit.
- **Conflicts are a result, not an error.** The function returns or raises a named conflict, and the app shows the other person's change.

**Trade-offs**

| Conflict handling | Gains | Costs |
| --- | --- | --- |
| refuse and show both versions | nothing lost; the person decides | the second person redoes some work |
| refuse and reload silently | simple | the second person's edit is lost without them knowing |
| merge field by field | fewer refusals | complex; surprising for linked fields (decision and mask) |
| lock while editing | no conflicts | locks held while a person thinks; abandoned locks |

**Example**

```python
# watchdb/models/obs.py
class Label(Base):
    __tablename__ = "label"
    __table_args__ = (UniqueConstraint("candidate_id", "reviewer"), {"schema": "obs"})
    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, server_default=func.gen_random_uuid()
    )
    candidate_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("obs.candidate.id"))
    decision: Mapped[str]
    comment: Mapped[str | None]
    # bumped by a database trigger; the ORM only checks it
    lock_version: Mapped[int] = mapped_column(server_default=text("1"))

    __mapper_args__ = {"version_id_col": lock_version, "version_id_generator": False}


# watchdb/queries/review.py
class LabelConflict(Exception):
    """Someone else saved this label after it was opened."""


def save_label(session, label_id, *, seen_version, decision, comment=None) -> int:
    label = session.get(Label, label_id)
    # check 1: an edit while the person was reading
    if label.lock_version != seen_version:
        raise LabelConflict(str(label_id))
    label.decision = decision
    label.comment = comment
    try:
        # check 2: an edit between the load and this commit
        session.commit()
    except StaleDataError as error:
        session.rollback()
        raise LabelConflict(str(label_id)) from error
    return label.lock_version
```

:::{caution} Pitfall
`expire_on_commit=True` (the default) expires every loaded attribute at commit, so the first attribute read after `save_label` returns triggers a new `SELECT`, which fails if the session is already closed. For request-scoped sessions in an app, `expire_on_commit=False` keeps the saved object readable for the response.
:::

::::{exercise} Plume watch
:label: course-geo-apps-pw-o7-ex
:nonumber:
An attributor accepts an attribution and, in the same action, moves the notification it belongs to from `draft` to `ready`. Both rows carry `lock_version`. Write the function's outline: what it loads, what it checks, what can conflict, and what the person sees if it does.
::::

::::{solution} course-geo-apps-pw-o7-ex
:class: dropdown
One session, one transaction. Load both rows; compare each `lock_version` with the versions the form carried; set the attribution's status and the notification's state; commit. Three things can refuse it: either version check (someone else edited either row), and the state-machine trigger (the notification is no longer in `draft`). All three roll back the whole action, so the attribution is never accepted with the notification left behind. The person sees which row changed and its current values, then decides again.
::::

::::::

(course-geo-apps-ch14)=
### 14 · Attribution

**Core** · plume → source → facility → asset → operator · stages 5 · Apps

Linking a plume to who is responsible is a chain of judgements. Each link is a record someone made, with their reasons.

Builds on
: [12 · Labelling and validation](#course-geo-apps-ch12); [13 · Concurrent writes](#course-geo-apps-ch13)

Concepts
: linking plumes to sources and facilities; asset and operator registries; edits with provenance; disagreement and review; validity over time.

Trade-offs
: Automatic links are fast and wrong near clusters of facilities; manual links are slow and need review.

Geoscience
: geoapps app 2: an analyst links a plume to a compressor station and its operator, with evidence; a reviewer approves.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: —

In GeoStack
: geoapps app 2; the data model of the data-structures course.

Databases
: [8 · Events and detections](#course-databases-ch8); [9 · Hierarchies](#course-databases-ch9); [10 · Networks](#course-databases-ch10)

Orchestration
: none

Engineering
: none

Visualisation
: none

Across scales
: Attribution grows with infrastructure density.
:::

:::{caution} Pitfall
Automatic attribution without review near clusters.
:::

::::{exercise} Build
:label: course-geo-apps-build-14
:nonumber:
Build the attribution flow from plume to operator, with evidence and review.
::::

::::{solution} course-geo-apps-build-14
:class: dropdown
Attribution candidates within 2 km, with operators valid on the plume's date.

```python
# Shapes: plume → candidate sources within 2 km → facilities → assets → operators

candidates = db.execute(
    text("""
    SELECT s.id, f.id AS facility, o.name AS operator,
           ST_Distance(p.origin::geography, f.geom::geography) AS dist_m
    FROM plumes p JOIN facilities f
      ON ST_DWithin(p.origin::geography, f.geom::geography, 2000)
    JOIN sources s ON s.facility_id = f.id
    JOIN operator_spans o ON o.asset_id = f.asset_id AND p.detected_at <@ o.valid
    WHERE p.id = :plume ORDER BY dist_m"""),
    {"plume": plume_id},
).all()

# a link is a record with evidence and a reviewer
link = Attribution(
    plume_id=plume_id,
    source_id=chosen,
    evidence=notes,
    proposed_by=user.id,
    status="pending_review",
)
```
::::

(course-geo-apps-ch15)=
### 15 · Analysis and research

**Core** · notebooks ↔ app, what-if reruns, user-callable ETL · stages 5 · Apps

Researchers live in notebooks; analysts live in the app. Both should see the same data and be able to pass work back and forth.

Builds on
: [3 · Spatial SQL in the browser](#course-geo-apps-ch3); [6 · API contracts](#course-geo-apps-ch6)

Concepts
: notebook and script helpers for reading and writing the app's data; what-if reruns of a pipeline on a subset; user-callable ETL to preview and ingest a public catalogue; every layer visible to researchers.

Trade-offs
: Opening the app to notebooks is powerful and needs the same rules as the API.

Geoscience
: geoapps app 1b: a researcher pulls a site's detections into a notebook, reruns quantification with a new wind product, and pushes the result back as a tagged run.

ML
: Model evaluation and comparison live here.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: geoapps Python client.

In GeoStack
: geoapps analysis and research.

Databases
: [1 · Tables and core operations](#course-databases-ch1); [13 · Analytical queries](#course-databases-ch13)

Orchestration
: [11 · Pipelines](#course-orchestration-ch11); [12 · Orchestration and backfills](#course-orchestration-ch12); [18 · Evaluation runs](#course-orchestration-ch18)

Engineering
: [2 · Project layout and packaging](#course-engineering-ch2)

Visualisation
: [11 · When interaction helps](#course-visualisation-ch11)

Across scales
: Notebook access grows with researchers.
:::

:::{caution} Pitfall
A notebook client that bypasses the API's rules.
:::

::::{exercise} Build
:label: course-geo-apps-build-15
:nonumber:
Write the notebook client and a what-if rerun that pushes a tagged result back.
::::

::::{solution} course-geo-apps-build-15
:class: dropdown
The notebook client: same API, same roles; what-if reruns and user-callable ETL.

```python
# Shapes: one site; a what-if rerun

# the notebook client speaks the same API, with the same roles
client = geoapps.Client(token=os.environ["GEOAPPS_TOKEN"])
site = client.sites.get("permian-0421")
plumes = client.plumes.list(site=site.id, since="2026-01-01").to_geodataframe()

# what-if: rerun quantification with another wind product, push back as a tagged run
rates = quantify(plumes, wind=load_wind("hrrr"))
client.runs.create(site=site.id, tag="wind=hrrr", results=rates)

# user-callable ETL: preview a public catalogue, ingest if worthwhile
preview = client.etl.preview("carbonmapper", bbox=site.bbox)
```
::::

(course-geo-apps-part-6)=
## Part VI · Loops and operations

Watchlists and alerts, the loop back to the rest of the stack, and running it for one person or a small team.

(course-geo-apps-ch16)=
### 16 · Watchlists and alerts

**Core** · push: webhooks, email, websockets · stages 5 · Apps

Nobody watches a map all day. A watchlist says what matters to you, and the app tells you when it happens.

Builds on
: [6 · API contracts](#course-geo-apps-ch6); [13 · Concurrent writes](#course-geo-apps-ch13)

Concepts
: watchlists as saved queries; event matching on new data; delivery by webhook, email and websocket; prioritising new plumes for validation; rate limits and digests; later, notifications to operators.

Trade-offs
: Instant alerts are noisy; digests are calm and late.

Geoscience
: geoapps app 3: a watchlist over a basin's facilities; a new confirmed plume above a rate sends an alert and moves to the top of the validation queue.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: FastAPI websockets, a task queue.

In GeoStack
: geoapps app 3.

Databases
: [8 · Events and detections](#course-databases-ch8); [13 · Analytical queries](#course-databases-ch13)

Orchestration
: [12 · Orchestration and backfills](#course-orchestration-ch12); [20 · Serving](#course-orchestration-ch20)

Engineering
: none

Visualisation
: none

Across scales
: Digests scale where instant alerts do not.
:::

:::{caution} Pitfall
Alerts on every detection.
:::

::::{exercise} Build
:label: course-geo-apps-build-16
:nonumber:
Build a watchlist with webhook and websocket alerts and queue prioritisation.
::::

::::{solution} course-geo-apps-build-16
:class: dropdown
Watchlists and alert delivery.

```python
# Shapes: watchlists as saved queries; events as they arrive


class Watchlist(BaseModel):
    owner: str
    region: Polygon
    min_rate_kg_h: float = 500
    deliver: list[Literal["email", "webhook", "websocket"]]


def on_new_plume(plume, watchlists):
    for w in watchlists:
        inside = shape(w.region).contains(plume.origin)
        if inside and plume.rate_kg_h >= w.min_rate_kg_h:
            queue.bump(plume.id, reason=f"watchlist {w.owner}")
            for channel in w.deliver:
                dispatch(channel, w.owner, render_alert(plume))
```
::::

(course-geo-apps-ch17)=
### 17 · Closing the loop

**Core** · vetted truth back down the stack · stages 6 · Loop

Every validation is a label. Sent back down, labels retrain models, rescore benchmarks and trigger reruns.

Builds on
: [13 · Concurrent writes](#course-geo-apps-ch13)

Concepts
: exporting validated labels to the database; triggering orchestration reruns; retraining and recalibrating scientific ML; rescoring GeoBench cards; versioned label sets.

Trade-offs
: Tight loops improve models fast and risk feedback bias; slow loops are safer and stale.

Geoscience
: A validated batch of plumes becomes a new label set, triggers a detector retrain and a GeoBench rescoring of `atm.ch4.grid`.

ML
: Labels from validation are the training data of the next model.

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: pipekit, GeoBench.

In GeoStack
: GeoBench; pipekit-evaluate.

Databases
: [18 · Versioning](#course-databases-ch18); [21 · Array stores and Icechunk](#course-databases-ch21)

Orchestration
: [12 · Orchestration and backfills](#course-orchestration-ch12); [18 · Evaluation runs](#course-orchestration-ch18); [19 · Training at scale](#course-orchestration-ch19)

Engineering
: none

Visualisation
: none

Across scales
: Label sets grow with each loop.
:::

:::{caution} Pitfall
Training on validated labels without versioning them.
:::

::::{exercise} Build
:label: course-geo-apps-build-17
:nonumber:
Export a validated batch as a label set and trigger a retrain and a GeoBench rescoring.
::::

::::{solution} course-geo-apps-build-17
:class: dropdown
Closing the loop: a label set triggers a retrain and a GeoBench rescoring.

```python
# Shapes: a validated batch → a label set → a retrain → a rescoring

labels = db.execute(select(Decision).where(Decision.at >= last_export)).scalars().all()
label_set = write_label_set(labels, version=f"labels-{date.today():%Y%m%d}")

# trigger downstream runs, with the label set as their input
pipekit.trigger("retrain-detector", params={"labels": label_set.uri})
pipekit.trigger(
    "geobench-score", params={"card": "atm.ch4.grid", "labels": label_set.uri}
)
```
::::

(course-geo-apps-ch18)=
### 18 · Running it

**Core** · containers, logs, dashboards, smoke tests · stages 2 · Server, 6 · Loop

One person or a small team must be able to keep it running. Package it, watch it, and test the whole path regularly.

Builds on
: [8 · Stateless and testable](#course-geo-apps-ch8)

Concepts
: containers on a simple managed host; structured logs; latency and error dashboards; smoke tests from the browser through the API to the database; backups; one codebase from a laptop to a team.

Trade-offs
: Managed hosts are simple and limited; Kubernetes is flexible and a job in itself.

Geoscience
: geoapps on one container host with Postgres and a bucket; a smoke test that loads the map, validates a test plume and checks the audit log.

ML
: —

:::{dropdown} Toolbox, GeoStack, the other courses and scales
Toolbox
: Docker, OpenTelemetry, Playwright.

In GeoStack
: —

Databases
: [24 · Distributed databases](#course-databases-ch24)

Orchestration
: [17 · Observability and cost](#course-orchestration-ch17)

Engineering
: [16 · Containers](#course-engineering-ch16); [18 · Continuous deployment](#course-engineering-ch18)

Visualisation
: none

Across scales
: One host to a small team without changing the code.
:::

:::{caution} Pitfall
No end-to-end test; backups never restored.
:::

::::{exercise} Build
:label: course-geo-apps-build-18
:nonumber:
Containerise geoapps, add logs and a dashboard, and write an end-to-end smoke test.
::::

::::{solution} course-geo-apps-build-18
:class: dropdown
An end-to-end smoke test and instrumentation.

```python
# Shapes: one host; Postgres; a bucket

# end-to-end smoke test: browser → API → database → audit log
def test_smoke(page, api, db):
    page.goto("https://geoapps.example.org/validate")
    page.keyboard.press("c")  # confirm the test candidate
    page.wait_for_selector("text=confirmed")
    row = db.execute(text("SELECT decision FROM audit ORDER BY at DESC LIMIT 1")).one()
    assert row.decision == "confirm"


# structured logs and traces from the API
FastAPIInstrumentor.instrument_app(app)
```
::::

(course-geo-apps-paths)=
## Connections and paths

What each chapter builds on; nothing depends on a later chapter. The first route is the core course; the others serve particular readers.

Core course
: All chapters in order. [0](#course-geo-apps-ch0) → [1](#course-geo-apps-ch1) → [2](#course-geo-apps-ch2) → [3](#course-geo-apps-ch3) → [4](#course-geo-apps-ch4) → [5](#course-geo-apps-ch5) → [6](#course-geo-apps-ch6) → [7](#course-geo-apps-ch7) → [8](#course-geo-apps-ch8) → [9](#course-geo-apps-ch9) → [10](#course-geo-apps-ch10) → [11](#course-geo-apps-ch11) → [12](#course-geo-apps-ch12) → [13](#course-geo-apps-ch13) → [14](#course-geo-apps-ch14) → [15](#course-geo-apps-ch15) → [16](#course-geo-apps-ch16) → [17](#course-geo-apps-ch17) → [18](#course-geo-apps-ch18)

Static first
: Everything without a server. [0](#course-geo-apps-ch0) → [1](#course-geo-apps-ch1) → [2](#course-geo-apps-ch2) → [3](#course-geo-apps-ch3) → [4](#course-geo-apps-ch4) → [5](#course-geo-apps-ch5)

Build the validation app
: The shortest path to a working queue. [0](#course-geo-apps-ch0) → [6](#course-geo-apps-ch6) → [9](#course-geo-apps-ch9) → [12](#course-geo-apps-ch12) → [13](#course-geo-apps-ch13) → [17](#course-geo-apps-ch17)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-geo-apps-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · The seam](#course-geo-apps-ch0) | — | 1, 6 |
| [1 · HTTP for geo](#course-geo-apps-ch1) | 0 | 2, 10 |
| [2 · Files laid out for browsers](#course-geo-apps-ch2) | 1 | 3, 4, 7 |
| [3 · Spatial SQL in the browser](#course-geo-apps-ch3) | 2 | 5, 15 |
| [4 · GPU rendering](#course-geo-apps-ch4) | 2 | 5, 12 |
| [5 · Where the browser breaks](#course-geo-apps-ch5) | 3, 4 | — |
| [6 · API contracts](#course-geo-apps-ch6) | 0 | 7, 8, 9, 12, 13, 15, 16 |
| [7 · Dynamic tiling and a STAC API](#course-geo-apps-ch7) | 2, 6 | — |
| [8 · Stateless and testable](#course-geo-apps-ch8) | 6 | 18 |
| [9 · Identity](#course-geo-apps-ch9) | 6 | 10, 11, 12 |
| [10 · Signed URLs and private data](#course-geo-apps-ch10) | 1, 9 | — |
| [11 · Licences and access tiers](#course-geo-apps-ch11) | 9 | — |
| [12 · Labelling and validation](#course-geo-apps-ch12) | 4, 6, 9 | 13, 14 |
| [13 · Concurrent writes](#course-geo-apps-ch13) | 6, 12 | 14, 16, 17 |
| [14 · Attribution](#course-geo-apps-ch14) | 12, 13 | — |
| [15 · Analysis and research](#course-geo-apps-ch15) | 3, 6 | — |
| [16 · Watchlists and alerts](#course-geo-apps-ch16) | 6, 13 | — |
| [17 · Closing the loop](#course-geo-apps-ch17) | 13 | — |
| [18 · Running it](#course-geo-apps-ch18) | 8 | — |
:::

(course-geo-apps-boundary)=
## Where this course stops and the others start

Databases keeps and finds data; this course serves it to people and takes their writes. Non-goals: no CSS design systems, no framework wars, no home-made auth or crypto, no Kubernetes administration.

:::{table} Where this course stops and the others start.
:label: tbl-course-geo-apps-boundary
| Course | It covers | This course covers |
| --- | --- | --- |
| **Databases** | where data is kept and found; layouts for queries | layouts for browsers; serving; writes from people |
| **Orchestration** | batch and scheduled runs | triggering them from the app |
| **Engineering** | packages, CI, containers | the app as a product |
| **Visualisation & Communication** | perception, colour, uncertainty encodings, static pages | servers, auth, state and loops |
| **Scientific ML and GeoBench** | models and scores | the labels that feed them |
:::

(course-geo-apps-capstone)=
## Capstone: the validation and watchlist apps of geoapps

Your {term}`capstone` is this course's row in the methane {term}`campaign`(#campaign-methane): six pieces, one per phase, from a first look at the archive to persistence, each built on the phase before. The project below is where the row ends up. The course also has a row in the [land-extremes campaign](#campaign-land-extremes) and the [ocean-surface campaign](#campaign-ocean-surface).

::::{exercise} the validation and watchlist apps of geoapps
:label: course-geo-apps-capstone-project
:nonumber:
Build the validation and watchlist apps of geoapps on PlumeViewer's data: analysts browse candidates read straight from storage, decide each one with concurrent-safe writes and full provenance, set watchlists that bump new plumes up the queue, and send a validated batch back down as labels that trigger a GeoBench rescoring. It is this course's cell in the [capstone bank](#course-capstone-bank).

- **Browser first.** Files laid out for browsers (2), filters in DuckDB-Wasm (3), MapLibre and deck.gl with uncertainty encodings (4), the seam measured (5).
- **Thin server.** A typed API, dynamic tiles and STAC search, tested against PostGIS (6–8).
- **Who may do what.** OIDC with viewer, validator and admin roles, signed URLs for private scenes, licences per layer (9–11).
- **Validation and attribution.** A queue where a human decides, with optimistic locking and an audit log (12, 13); plume-to-operator links with evidence and review (14).
- **Watch and loop.** Watchlists and alerts (16); a validated batch becomes a label set that triggers a retrain and a GeoBench rescoring (17); the whole path smoke-tested (18).

Deliverable: the running app with its API contract, an end-to-end smoke test, an audit log of a validation session, and the GeoBench rescoring it triggered. Data: PlumeViewer's products, UNEP Eye on Methane (MARS), Carbon Mapper.
::::

(course-geo-apps-further-reading)=
## Further reading in GeoStack

- **The docs:** the [data-engineering lens](#lens-data-engineering), the [five lenses](#lens-five-lenses) and the [application stack](#app-application-stack).
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), [algorithms](#course-algorithms), [databases](#course-databases), [orchestration](#course-orchestration), [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and **geo-apps & serving**; all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Geo-Apps & Serving: the read/write web boundary", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
The plume-watch dropdowns come from the concept docs of 9–11 December 2026, folded in on 11 December 2026 ([](#am-group-h)): Relational records (`VPqGGPbUN6eUsVTizK13Mc`), chapters 6 and 7; ORMs and the data layer (`JCBngkqHfm8px9ztrPNDPY`), chapter 7. Each chapter of a doc became one dropdown, with its concepts, trade-offs, example, pitfall and exercise in the doc's wording; its "builds on" line and the doc's introduction, tools list and capstone were left out, and its references to other chapters became links to the dropdowns they now live in.
:::

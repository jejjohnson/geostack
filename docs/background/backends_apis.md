---
title: "How does a request from outside become a product?"
subtitle: "GeoStack · background · request → response"
short_title: "Backends and APIs"
description: "Pictures first. A backend is the part of a system other programs talk to. This page covers the conventions it speaks (HTTP and REST), the Python library most geo services are written in (FastAPI), the model-serving layer built on it (LitServe), and where each meets the stack. It builds one small service on the NDVI pipeline of the last page and measures it. One distinction runs through it: the cat"
label: "bg-backends-apis"
date: "2026-11-13"
---

+++ {"part": "abstract"}

Pictures first. A backend is the part of a system other programs talk to. This page covers the conventions it speaks (HTTP and REST), the Python library most geo services are written in (FastAPI), the model-serving layer built on it (LitServe), and where each meets the stack. It builds one small service on the NDVI pipeline of the last page and measures it. One distinction runs through it: the catalogs we *query* are not the catalog we *serve*.

+++

:::{important} TL;DR: A thin, typed, forgetful layer over the pipeline
- **REST** is a convention: things have addresses, a handful of verbs act on them, answers are JSON with a status code, and the server remembers nothing between requests.
- **Two STACs.** Upstream, we are a client of other people's STAC APIs. Downstream, our pipeline writes a product database, which is mirrored into a product catalog that we serve as STAC to others.
- **FastAPI** turns a typed Python function into an endpoint: it parses, validates, serialises and documents from the type hints.
- **Long work is a job.** Accept the request, return an id at once (7 ms here), let the client check back. Make the id a hash of the request, so a retry cannot run it twice.
- **The blocking trap is real:** one blocking call in an async endpoint turned 20 concurrent requests from 0.23 s into 4.03 s and held an unrelated health check for 4.0 s.
- **LitServe** is FastAPI plus what model serving needs: load once, batch, spread over GPUs. It belongs at one endpoint, predict.
:::

(bg-backends-apis-the-running-example)=
## The running example

:::{admonition} Running example: **The NDVI pipeline, behind an API**
:class: seealso
The ten-stage pipeline of [the geo pipeline](#bg-geo-pipeline) page (NDVI over a site for June, from a 24-scene archive), wrapped in a FastAPI service of 304 lines. A client asks for a run, the service runs the pipeline as a job, commits the product to Icechunk and adds a row to a product table; the client then finds the product by place and time. SQLite stands in for the product database.

| Quantity | Value | Source |
|---|---|---|
| Endpoints | 8: health, search, get, start job, job status, three read variants | the service |
| Start-a-job response | 202 in 6.6 ms | measured |
| Job finished after | 247 ms, 5 polls | measured |
| Same request again | 200, same job id | measured |
| Search our products | 2.3 ms, 1 hit; 0 hits for a box elsewhere | measured |
| Malformed request | 422: “Field required” at `body.bounds.3` | measured |
| Unknown product | 404: “no such product” | measured |
:::

(bg-backends-apis-rest)=
## HTTP and REST

(fig-bg-backends-apis-1)=
::::{div}
:class: gs-figure

<div class="gs-ba-http">
<span class="gs-ba-title">One request, one response</span>
<div class="gs-ba-hgrid">
<div class="gs-ba-hbox"><span class="gs-ba-hd">request</span><span class="gs-ba-code"><span class="gs-ba-ln">POST /jobs</span><span class="gs-ba-ln">Content-Type: application/json</span><span class="gs-ba-ln gs-ba-gap"></span><span class="gs-ba-ln">{"bounds": [723000, 4375000,</span><span class="gs-ba-ln">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;728000, 4379000],</span><span class="gs-ba-ln">&nbsp;"start": "2026-06-01",</span><span class="gs-ba-ln">&nbsp;"end": "2026-06-30", "recipe": "ndvi"}</span></span></div>
<span class="gs-ba-harrow"></span>
<div class="gs-ba-hbox gs-ba-hsea"><span class="gs-ba-hd">response</span><span class="gs-ba-code"><span class="gs-ba-ln">202 Accepted</span><span class="gs-ba-ln">Content-Type: application/json</span><span class="gs-ba-ln gs-ba-gap"></span><span class="gs-ba-ln">{"id": "35d3ee9cf866",</span><span class="gs-ba-ln">&nbsp;"status": "queued",</span><span class="gs-ba-ln">&nbsp;"product_id": null}</span></span></div>
</div>
<span class="gs-ba-note">method and path: what to do, to what · headers: how the body is written · body: the details</span>
<span class="gs-ba-note">status: how it went · the server keeps no memory of the conversation</span>
</div>

:::{div}
:class: gs-figcap
The actual first exchange with the page's service. Everything a web API does is this, repeated: text in, text out, one status number.
:::
::::

**HTTP** is the request-and-response exchange above. **REST** is a set of habits for using it: every thing the service knows about (a product, a job) is a **resource** with an address, and the HTTP verbs say what to do with it. You met the same verbs on the [object storage](#bg-object-storage) page; a bucket is a REST service.

| Request | Means | Safe to repeat? | In the demo |
|---|---|---|---|
| `GET /products?bbox=…&start=…` | list the products that match | yes: reads change nothing | 2.3 ms |
| `GET /products/{id}` | one product's record | yes | 200, or 404 |
| `POST /jobs` | create a run | only if you make it so | 202, then 200 for the same request |
| `GET /jobs/{id}` | how is the run going | yes | queued → running → done |
| `PUT`, `DELETE` | replace, remove | yes by definition | not used |

| Status | Says |
|---|---|
| 200 OK | here is what you asked for |
| 202 Accepted | I have taken the request; the work is not done yet |
| 404 Not Found | no such resource |
| 422 Unprocessable | the request is well-formed but its contents are wrong (FastAPI's validation answer) |
| 5xx | the server failed; a client may retry, which is why repeating must be safe |

Two properties matter more than the rest. A service is **stateless** when each request carries everything needed to answer it. A request is **idempotent** when sending it twice has the same effect as sending it once. Both come back below.

(bg-backends-apis-two)=
## Two STACs: the one we query and the one we serve

(fig-bg-backends-apis-2)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-ba-two

<span class="gs-ba-hd gs-ba-c1 gs-ba-r1">Upstream: catalogs we query</span> <span class="gs-ba-hd gs-ba-c3 gs-ba-r1">Downstream: what we serve</span>

::::{div}
:class: gs-ba-bx gs-ba-ex gs-ba-c1 gs-ba-r2s2

<span class="gs-ba-nm">Their STAC API</span> <span class="gs-ba-sub">Earth Search, Planetary Computer, CMR</span>
::::

::::{div}
:class: gs-ba-bx gs-ba-plain gs-ba-c1 gs-ba-r4

<span class="gs-ba-nm gs-ba-reg">their scenes, in their buckets</span>
::::

::::{div}
:class: gs-ba-vl gs-ba-down gs-ba-c1 gs-ba-r5

<span class="gs-ba-lab">we are the client</span>
::::

::::{div}
:class: gs-ba-bx gs-ba-sea gs-ba-c1 gs-ba-r6

<span class="gs-ba-nm">Our pipeline</span> {span .gs-ba-sub}`<span class="gs-libs">search</span> $\to$ $\ldots$ $\to$ <span class="gs-libs">write</span> $\to$ <span class="gs-libs">commit</span> $\to$ <span class="gs-libs">publish</span>`
::::

::::{div}
:class: gs-ba-bx gs-ba-ex gs-ba-wide gs-ba-c3 gs-ba-r2

<span class="gs-ba-nm">Our STAC API</span> <span class="gs-ba-aside">others are the clients</span>
::::

<span class="gs-ba-up gs-ba-c3 gs-ba-r3"></span>

::::{div}
:class: gs-ba-bx gs-ba-or gs-ba-c3 gs-ba-r4

<span class="gs-ba-nm">Product catalog</span> <span class="gs-ba-sub">the same products, as STAC items, read-only</span>
::::

::::{div}
:class: gs-ba-vl gs-ba-up gs-ba-orc gs-ba-c3 gs-ba-r5

<span class="gs-ba-lab">mirror</span>
::::

::::{div}
:class: gs-ba-bx gs-ba-or gs-ba-c3 gs-ba-r6

<span class="gs-ba-nm">Product database</span> <span class="gs-ba-sub">our table; only the pipeline writes it</span>
::::

<span class="gs-ba-dash gs-ba-c3 gs-ba-r7"></span>

::::{div}
:class: gs-ba-bx gs-ba-sea gs-ba-c3 gs-ba-r8

<span class="gs-ba-nm gs-ba-reg">products in Icechunk, named by snapshot</span>
::::

::::{div}
:class: gs-ba-hl gs-ba-c2 gs-ba-r6

<span class="gs-ba-lab">publish</span>
::::
:::::

:::{div}
:class: gs-figcap
Two different STACs. Blue boxes speak the STAC protocol: on the left someone else's server and we call it; on the right our server and others call it. Orange is what we own and write. The pipeline in the middle is a client on one side and the only writer on the other.
:::
::::::

STAC is a vocabulary and a REST API for catalogs of geospatial data (see [databases and catalogs](#bg-databases-catalogs)). The word appears on both sides of the stack, and they are different things with different owners.

|  | Upstream STAC | Product database | Product catalog |
|---|---|---|---|
| What it lists | a provider's scenes (Sentinel-2, Landsat, EMIT) | what our pipelines produced | the same products, as STAC |
| Who owns it | the provider | us | us |
| Who writes it | the provider | the pipeline's publish stage, and nothing else | a sync from the product database |
| Shape | STAC items | our own table: the core fields plus whatever we need (recipe, snapshot, quality flags, job) | STAC items: the core fields under agreed names |
| We are | a client | the only writer | the server |
| Reached by | `pystac-client`, geocatalog's `from_stac_search` | SQL, from our services | a STAC API (stac-fastapi over pgstac), by anyone we allow |
| Pipeline stage | 1 · search | 10 · publish | after publish |
| Status in the stack | ships | proposed (K, F) | proposed (F, L) |

```python
import geocatalog as gc
import pystac_client

# someone else's catalog: we send a search, they answer with STAC items
client = pystac_client.Client.open("https://earth-search.aws.element84.com/v1")
# today* (geocatalog)
scenes = gc.sources.from_stac_search(                 # → a GeoCatalog of their scenes
    client, collections=["sentinel-2-l2a"], bounds=site.bounds,
    datetime="2026-06-01/2026-06-30", asset_key="B04",
)
```

Why two stores downstream and not one? The product database is ours to shape: it changes with our pipelines and holds things no outside client needs. The product catalog is a promise to others: standard names, read-only, searchable by any STAC tool. Keeping the database as the source of truth and mirroring it outward means the public face can be rebuilt at any time and never has to be written by hand. In code, the [product catalog](../design/product_catalog.md) design puts one interface over both, so `publish` does not care which it is talking to.

:::{tip} Which one am I talking to?
- **Looking for input scenes**: an upstream STAC. You cannot write to it and should not mirror it wholesale; catalog only the hits.
- **Recording what a run made**: the product database, through publish.
- **Letting someone else find our products**: the product catalog, through our STAC API.
- **A later pipeline of ours looking for earlier products**: either; the database if it needs our extra columns, the catalog if it should work like any other archive.

*The demo's `/products` endpoint is the product database answered directly, with a small search of its own. It is not a STAC API; in production stac-fastapi provides that, with paging, filters and the standard item shape.*
:::

(bg-backends-apis-fastapi)=
## FastAPI: a typed function becomes an endpoint

(fig-bg-backends-apis-3)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-ba-rows

::::{div}
:class: gs-ba-row

<span class="gs-ba-rn">route</span> {span .gs-ba-rd}`<span class="gs-libs">POST /jobs</span> $\to$ <span class="gs-libs">start_job</span>` <span class="gs-ba-rt">FastAPI, from the type hints</span>
::::

::::{div}
:class: gs-ba-row

<span class="gs-ba-rn">parse</span> {span .gs-ba-rd}`JSON text $\to$ Python values` <span class="gs-ba-rt">FastAPI, from the type hints</span>
::::

::::{div}
:class: gs-ba-row

<span class="gs-ba-rn">validate</span> {span .gs-ba-rd}`values $\to$ <span class="gs-libs">RunRequest</span>, or 422` <span class="gs-ba-rt">FastAPI, from the type hints</span>
::::

::::{div}
:class: gs-ba-row gs-ba-mine

<span class="gs-ba-rn">your function</span> {span .gs-ba-rd}`<span class="gs-libs">start_job(request)</span> $\to$ <span class="gs-libs">Job</span>` <span class="gs-ba-rt">you write this</span>
::::

::::{div}
:class: gs-ba-row

<span class="gs-ba-rn">serialise</span> {span .gs-ba-rd}`<span class="gs-libs">Job</span> $\to$ JSON text` <span class="gs-ba-rt">FastAPI, from the type hints</span>
::::

::::{div}
:class: gs-ba-row

<span class="gs-ba-rn">document</span> {span .gs-ba-rd}`all of it $\to$ <span class="gs-libs">/openapi.json</span>, <span class="gs-libs">/docs</span>` <span class="gs-ba-rt">FastAPI, from the type hints</span>
::::
:::::

:::{div}
:class: gs-figcap
You write one typed function. The five steps around it come from its signature, which is why a wrong request is refused before your code runs. The demo service has 8 paths and 3 data models, all documented without a line of documentation code.
:::
::::::

The types are **pydantic** models: classes whose fields are declared with types and checked when an instance is built. They are the service's seams, in the sense of the pipeline page: a `RunRequest` is a `GeoSlice` that arrived as JSON; a `Product` is a product record on its way out.

```python
class RunRequest(pydantic.BaseModel):
    """What a client sends to start a job: a site, a period and a recipe."""

    bounds: tuple[float, float, float, float]
    start: datetime.date
    end: datetime.date
    recipe: Literal["ndvi"] = "ndvi"

class Product(pydantic.BaseModel):
    """One row of our product database, as the API returns it."""

    id: str
    start_time: datetime.date
    end_time: datetime.date
    bbox: tuple[float, float, float, float]
    href: str
    snapshot_id: str
    recipe_hash: str

class Job(pydantic.BaseModel):
    """A run in progress or finished; product_id is set once it is done."""

    id: str
    status: Literal["queued", "running", "done", "failed"]
    product_id: str | None = None
```

```python
@app.get("/products")
def search_products(
    bbox: str | None = None, start: datetime.date | None = None,
    end: datetime.date | None = None,
) -> list[Product]:
    """Our products that touch a box and a period: a query on our own table."""
    clauses, values = ["1 = 1"], []
    if bbox is not None:
        x0, y0, x1, y1 = (float(part) for part in bbox.split(","))
        clauses.append("x0 <= ? AND x1 >= ? AND y0 <= ? AND y1 >= ?")
        values += [x1, x0, y1, y0]
    if start is not None:
        clauses.append("end_time >= ?")
        values.append(str(start))
    if end is not None:
        clauses.append("start_time <= ?")
        values.append(str(end))
    query = f"SELECT * FROM products WHERE {' AND '.join(clauses)} ORDER BY id"
    with database() as db:
        return [product_from_row(row) for row in db.execute(query, values)]

@app.get("/products/{product_id}")
def get_product(product_id: str) -> Product:
    with database() as db:
        row = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if row is None:
        raise fastapi.HTTPException(status_code=404, detail="no such product")
    return product_from_row(row)
```

The record that comes back is the one the pipeline published:

```text
{
  "id": "ndvi_35d3ee9cf866",
  "start_time": "2026-06-01",
  "end_time": "2026-06-30",
  "bbox": [
    723000.0,
    4375000.0,
    728000.0,
    4379000.0
  ],
  "href": "products.icechunk#ndvi_35d3ee9cf866",
  "snapshot_id": "ZEEMGHXMGC446YN0A2G0",
  "recipe_hash": "4b8c154a8762594f\u2026"
}
```

(bg-backends-apis-kinds)=
## Four kinds of endpoint

| Kind | Does | Takes | Ready-made | On this page |
|---|---|---|---|---|
| Search | which products match a place and time | milliseconds | stac-fastapi over pgstac | `GET /products`, built small |
| Read | pixels for a window or a map tile | tens of milliseconds, mostly waiting on storage | TiTiler | named, not built |
| Run | start a pipeline | seconds to hours | none: this is yours | `POST /jobs`, built |
| Predict | a model on one patch | milliseconds on a GPU, batched | LitServe | explained, not built |

They differ in how long they take and what they wait on, so they should not share a design. Search and read answer inside the request. Run cannot. Predict needs hardware the others do not.

(bg-backends-apis-jobs)=
## Long work is a job

(fig-bg-backends-apis-4)=
::::::::{div}
:class: gs-figure

:::::::{div}
:class: gs-scroll

::::::{div}
:class: gs-ba-seq

::::{div}
:class: gs-ba-life gs-ba-c1

<span class="gs-ba-hd">client</span>
::::

::::{div}
:class: gs-ba-life gs-ba-sea gs-ba-c3

<span class="gs-ba-hd">API</span>
::::

:::::{div}
:class: gs-ba-life gs-ba-sea gs-ba-c5

<span class="gs-ba-hd">worker</span>

::::{div}
:class: gs-ba-bx gs-ba-or gs-ba-inner

<span class="gs-ba-nm gs-ba-reg">ten stages</span> <span class="gs-ba-sub">commit</span> <span class="gs-ba-sub">publish</span>
::::
:::::

::::{div}
:class: gs-ba-req gs-ba-r2 gs-ba-c2

<span class="gs-libs">POST /jobs</span>
::::

::::{div}
:class: gs-ba-resp gs-ba-r3 gs-ba-c2

{span .gs-ba-l}`202 · job 35d3ee… · $7\ \mathrm{ms}$`
::::

::::{div}
:class: gs-ba-req gs-ba-r4 gs-ba-c2

<span class="gs-libs">GET /jobs/{id}</span>
::::

::::{div}
:class: gs-ba-resp gs-ba-r5 gs-ba-c2

<span class="gs-ba-l">200 · running</span>
::::

::::{div}
:class: gs-ba-req gs-ba-r6 gs-ba-c2

<span class="gs-libs">GET /jobs/{id}</span>
::::

::::{div}
:class: gs-ba-resp gs-ba-r7 gs-ba-c2

<span class="gs-ba-l">200 · done · product id</span>
::::

::::{div}
:class: gs-ba-req gs-ba-r8 gs-ba-c2

<span class="gs-libs">GET /products/{id}</span>
::::

::::{div}
:class: gs-ba-resp gs-ba-r9 gs-ba-c2

<span class="gs-ba-l">200 · the record</span>
::::

::::{div}
:class: gs-ba-req gs-ba-r2 gs-ba-c4

<span class="gs-ba-l">queue the run</span>
::::

::::{div}
:class: gs-ba-back gs-ba-r6 gs-ba-c4

<span class="gs-ba-l">job row: done</span>
::::
::::::
:::::::

:::{div}
:class: gs-figcap
Measured: the POST answered in 7 ms; the job finished 247 ms after it was sent, 5 polls later. Sending the same POST again returned the same job with status 200, and started nothing.
:::
::::::::

```python
@app.post("/jobs", status_code=202)
def start_job(
    request: RunRequest, http: fastapi.Request, response: fastapi.Response
) -> Job:
    """Accept a run and answer at once; the same request always gives the same job."""
    # job id = SHA-256(request ‖ recipe hash): a retry cannot start a second run
    payload = request.model_dump_json() + RECIPE_HASH
    job_id = hashlib.sha256(payload.encode()).hexdigest()[:12]
    with database() as db:
        # one statement decides who starts the job: a new id is inserted, a failed job
        # is queued again, anything else is left alone; concurrent retries cannot both win
        claimed = db.execute(
            "INSERT INTO jobs VALUES (?, 'queued', NULL) ON CONFLICT (id) DO UPDATE"
            " SET status = 'queued' WHERE jobs.status = 'failed'",
            (job_id,),
        )
        started = claimed.rowcount == 1
        row = db.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if not started:
        response.status_code = 200
        return job_from_row(row)
    # only the request that claimed the row queues the work
    http.app.state.workers.submit(run_recipe, job_id, request, http.app.state.catalog)
    return job_from_row(row)

@app.get("/jobs/{job_id}")
def get_job(job_id: str) -> Job:
    with database() as db:
        row = db.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if row is None:
        raise fastapi.HTTPException(status_code=404, detail="no such job")
    return job_from_row(row)
```

Three things make this safe. The response returns before the work starts, so no connection is held open. The job id is a hash of the request and the recipe (the **idempotency key**), and one `INSERT … ON CONFLICT` statement decides who starts the job: only the request whose statement changes a row queues the work, so a retry, or 12 copies sent at once, finds the existing job instead of starting another. Sent together here, the 12 got 1 × 202 and 11 × 200, one job id and one product. A check followed by an insert would let two of them through. A run that raises is recorded as `failed`, so a client that polls always gets an end state, and the same statement lets the next identical request queue it again (here: failed, then 202 on the retry). And the worker ends with commit and publish, so a finished job is an ordinary product record: nothing about the result lives in the web service.

:::{tip} When to make an endpoint a job
- **Answer in the request** when the work is reliably under a second or two: search, a record, a small window.
- **Make it a job** when it may take longer than a client or a proxy will wait (often 30 to 60 s), or when it must survive a dropped connection.
- **Let users send a recipe** only as data, loaded through pipekit's `loads_sandboxed` with an allowlist: a recipe names classes, so a recipe from outside is code.

*Polling is the simplest way to report progress. Webhooks, server-sent events and websockets push instead of being asked; they are refinements of the same idea.*
:::

(bg-backends-apis-trap)=
## The blocking trap, measured

(fig-bg-backends-apis-5)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-ba-bars

{span .gs-ba-title}`20 requests at once, each a $200\ \mathrm{ms}$ blocking read`

:::::{div}
:class: gs-ba-brow

<span class="gs-ba-bl"><span class="gs-libs">async def</span> + blocking call</span>

::::{div}
:class: gs-ba-track

<span class="gs-ba-bar gs-ba-slow" style="width:80%"></span> {span .gs-ba-val}`$4.03\ \mathrm{s}$`
::::
:::::

:::::{div}
:class: gs-ba-brow

<span class="gs-ba-bl"><span class="gs-libs">async def</span> + <span class="gs-libs">to_thread</span></span>

::::{div}
:class: gs-ba-track

<span class="gs-ba-bar" style="width:16.3%"></span> {span .gs-ba-val}`$0.82\ \mathrm{s}$`
::::
:::::

:::::{div}
:class: gs-ba-brow

<span class="gs-ba-bl"><span class="gs-libs">plain def</span></span>

::::{div}
:class: gs-ba-track

<span class="gs-ba-bar" style="width:4.6%"></span> {span .gs-ba-val}`$0.23\ \mathrm{s}$`
::::
:::::

{span .gs-ba-title .gs-ba-title2}`…and how long a <span class="gs-libs">/health</span> check sent during the burst had to wait`

:::::{div}
:class: gs-ba-brow

<span class="gs-ba-bl"><span class="gs-libs">async def</span> + blocking call</span>

::::{div}
:class: gs-ba-track

<span class="gs-ba-bar gs-ba-slow" style="width:80%"></span> {span .gs-ba-val}`$3981\ \mathrm{ms}$`
::::
:::::

:::::{div}
:class: gs-ba-brow

<span class="gs-ba-bl"><span class="gs-libs">async def</span> + <span class="gs-libs">to_thread</span></span>

::::{div}
:class: gs-ba-track

<span class="gs-ba-bar" style="width:0.4%"></span> {span .gs-ba-val}`$3.0\ \mathrm{ms}$`
::::
:::::

:::::{div}
:class: gs-ba-brow

<span class="gs-ba-bl"><span class="gs-libs">plain def</span></span>

::::{div}
:class: gs-ba-track

<span class="gs-ba-bar" style="width:0.4%"></span> {span .gs-ba-val}`$2.8\ \mathrm{ms}$`
::::
:::::
::::::

:::{div}
:class: gs-figcap
Measured on the demo service. The first endpoint is not slow, it is serial: one blocking call holds the event loop, so 20 requests queue and an unrelated health check waits behind them all.
:::
:::::::

```python
def read_window() -> dict[str, float]:
    """Stand-in for a 200 ms blocking read (GDAL, NumPy, a database driver)."""
    time.sleep(0.2)
    return {"mean": 0.41}

@app.get("/read/blocking")
async def read_blocking() -> dict[str, float]:
    # async def + a blocking call: the event loop stops for every client
    return read_window()

@app.get("/read/plain")
def read_plain() -> dict[str, float]:
    # plain def: FastAPI runs it on a worker thread
    return read_window()

@app.get("/read/offloaded")
async def read_offloaded() -> dict[str, float]:
    # async def that hands the blocking call to a thread
    return await asyncio.to_thread(read_window)
```

FastAPI runs on an event loop (see [parallelism](#bg-parallelism)). An `async def` endpoint runs on that loop, so anything in it that blocks stops every other request. A plain `def` endpoint is run on a worker thread for you, which is why it is the fastest here. The middle bar is slower only because `asyncio.to_thread` uses a smaller pool (6 threads on this 2-core machine) than the one FastAPI uses for plain functions (40 by default).

:::{tip} Which to write
- **Plain `def`** when the body calls blocking libraries: GDAL, rasterio, NumPy, a synchronous database driver. This is most geo code.
- **`async def`** when everything inside is awaited: an async HTTP client, obstore, an async database driver.
- **A worker process or a job** when the body computes for long in Python or holds a lot of memory: threads share one interpreter.

*geocloud already guards the other direction: its helper for running a coroutine from blocking code checks for a running loop, the situation a FastAPI handler is in.*
:::

(bg-backends-apis-state)=
## Stateless services

(fig-bg-backends-apis-6)=
::::{div}
:class: gs-figure

<div class="gs-ba-st">
<span class="gs-ba-title">The service holds nothing, so there can be many of it</span>
<span class="gs-ba-clients">clients</span>
<span class="gs-ba-fan"><span class="gs-ba-dr gs-ba-d1"></span><span class="gs-ba-dr gs-ba-d2"></span><span class="gs-ba-dr gs-ba-d3"></span></span>
<div class="gs-ba-three"><span class="gs-ba-bx gs-ba-ex"><span class="gs-ba-nm">API copy 1</span></span><span class="gs-ba-bx gs-ba-ex"><span class="gs-ba-nm">API copy 2</span></span><span class="gs-ba-bx gs-ba-ex"><span class="gs-ba-nm">API copy 3</span></span></div>
<span class="gs-ba-bus"><span class="gs-ba-bd gs-ba-d1"></span><span class="gs-ba-bd gs-ba-d2"></span><span class="gs-ba-bd gs-ba-d3"></span></span>
<div class="gs-ba-three"><span class="gs-ba-bx gs-ba-or"><span class="gs-ba-nm">product database</span><span class="gs-ba-sub">records, jobs</span></span><span class="gs-ba-bx gs-ba-or"><span class="gs-ba-nm">Icechunk</span><span class="gs-ba-sub">the products</span></span><span class="gs-ba-bx gs-ba-or"><span class="gs-ba-nm">a queue</span><span class="gs-ba-sub">runs waiting</span></span></div>
</div>

:::{div}
:class: gs-figcap
Any copy can answer any request, because everything that must be remembered lives below the line. The demo cuts one corner: its worker is a thread inside the web process, so a restart loses queued runs. A real service puts the queue outside.
:::
::::

(bg-backends-apis-litserve)=
## LitServe: FastAPI for models

Serving a model has needs a plain endpoint does not: the weights must load once and stay loaded, requests that arrive together should run as one batch, and work should spread over the GPUs or processes available. **LitServe**, from Lightning AI, is a server built on FastAPI that provides those. You write a class with two required parts, `setup` (run once per worker) and `predict` (run per request or per batch), and it supplies the endpoint, the batching queue, the workers and streaming. Its own page reports at least twice the throughput of plain FastAPI on its benchmarks.

```python
import litserve as ls

# not pinned (litserve)
class PlumeDetector(ls.LitAPI):
    def setup(self, device):
        # once per worker: load the weights onto the device
        self.model = load_model(device)

    def predict(self, request):
        # per request, or per batch when batching is on
        patch = decode(request["patch"])              # → (band, h, w)
        return {"mask": encode(self.model(patch))}    # → (h, w)

# not pinned (litserve)
server = ls.LitServer(PlumeDetector(max_batch_size=16), accelerator="auto")
server.run(port=8000)
```

:::{tip} When LitServe, and where in the stack
- **Use it** for the predict kind of endpoint: a segmentation network, a retrieval emulator, anything on a GPU that benefits from batching.
- **In the pipeline** it sits inside Apply: the patcher splits a field, each patch goes to the model server, the results are combined as usual.
- **Do not use it** for search, read or run. None of them loads weights or batches, and each has a better-fitting tool.

*The code above follows LitServe's published quick-start and was not run for this page; `load_model`, `decode` and `encode` are placeholders.*
:::

(bg-backends-apis-stack)=
## In your stack

An API is orchestration: it sits above [the role ladder](#bg-role-ladder) and runs recipes without changing them. Checked at geotoolz `640670c` and pipekit `9e86a56`.

| Piece | Role in a backend | Status |
|---|---|---|
| geocatalog `from_stac_search`, `STACSource` | the upstream client: turns a provider's STAC answer into a catalog | ships |
| `GeoSlice` | the request, once validated: bounds × time × resolution × CRS | ships |
| pipekit `dumps`, `loads`, `loads_sandboxed` | a recipe as JSON in a request body, loaded safely | ships |
| `pipekit_ops.pipeline_hash` | half of the idempotency key, and the recipe's id on the record | ships |
| geocloud's loop-aware coroutine runner | lets blocking handlers call async readers | ships |
| `ProductCatalog`, `PostGISCatalog` | the product database behind publish | proposed · [geotoolz#671](https://github.com/jejjohnson/geotoolz/issues/671), [#672](https://github.com/jejjohnson/geotoolz/issues/672) |
| `PgstacCatalog`, `StacApiCatalog`, `sync_to_pgstac` | the product catalog and the mirror into it | proposed · [#673](https://github.com/jejjohnson/geotoolz/issues/673), [#674](https://github.com/jejjohnson/geotoolz/issues/674) |
| stac-fastapi, TiTiler, LitServe | ready-made search, read and predict services | outside the stack; none is a dependency today |

(bg-backends-apis-later)=
## Left for later

Each of these matters in production and gets a line here: **authentication** (who is asking: API keys or tokens, checked before the function runs), **rate limits** (how much one client may ask), **versioning** (a `/v1` prefix, so the shape of a response can change without breaking clients), a real **queue** for jobs, and **deployment** (containers, several copies, a load balancer).

(bg-backends-apis-where-this-goes-next)=
## Where this goes next

| Idea here | Shows up as |
|---|---|
| Product database and product catalog | the [product catalog](../design/product_catalog.md) design: one record with three encodings (K), the adapters (F), the sync into pgstac (L) |
| A job ends in commit and publish | stages 9 and 10 of [the geo pipeline](#bg-geo-pipeline) |
| The idempotency key | recipe stamps and hashes ([recipe registries](../design/recipe_registries.md), G); upserts ([databases and catalogs](#bg-databases-catalogs)) |
| Plain def against async def | [parallelism](#bg-parallelism): the event loop and the thread pool |

:::{admonition} Sources and status
:class: dropdown
Sources: the [FastAPI](https://fastapi.tiangolo.com/) documentation; [LitServe](https://github.com/lightning-ai/litserve)'s repository page (read 13 November 2026) for its quick-start, feature list and throughput claim; the [STAC](https://stacspec.org/) specification, and the stac-fastapi, pgstac and TiTiler projects as I know them, not re-checked online for this page. The service is `notebooks/background/backends_service.py` (304 lines) and the client that measures it is `notebooks/background/backends.py`; the recorded output is `docs/images/background_backends/results.json`. It was run as shown with FastAPI 0.162, uvicorn 0.54 and pydantic 2.13 over geotoolz at `640670c`, on one 2-core machine; SQLite stands in for the product database, the job worker is a thread in the web process, and the 200 ms read is an injected delay. The Earth Search address in the client sketch is illustrative and was not called.
:::

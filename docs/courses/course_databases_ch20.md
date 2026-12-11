---
title: "Object storage: 417 kB of Andalucía out of a 135 MB file"
subtitle: "GeoStack · Databases · chapter 20, built · 11 December 2026"
short_title: "20 · Object storage, built"
description: "The twenty-first chapter of the databases course, built. It starts from a notebook that downloaded a whole year of E-OBS-like Tmax every time it needed one window over Andalucía; and it teaches object storage on the archive's grids: buckets, keys and the four verbs, range requests and how chunk layout and client caching decide what they fetch, the cost of many tiny objects and of listing, rename as copy then delete, writes of several objects that are not one write, and conditional writes as the one atomic step. Every step runs against a local S3 API (moto) with boto3, s3fs and xarray."
label: "course-databases-ch20-built"
date: "2026-12-11"
keywords: ["databases", "object storage", "S3", "range requests", "chunking", "conditional writes", "fsspec", "s3fs"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The twenty-first chapter of the [databases](#course-databases) course, built.
It takes the card for [object storage](#course-databases-ch20) and works through it on the archive's gridded products, starting from a notebook that downloaded a whole year of data to look at one window of it.
Along the way we put objects in a bucket, read one window by HTTP range requests, see how the file's chunks and the client's cache decide how many bytes come back, pay for tiny objects and for listing, rename by copying, catch a reader between two writes, and use conditional writes as the one atomic operation a bucket offers.

+++

:::{important} TL;DR
- A bucket stores objects under keys and offers four verbs (PUT, GET, LIST, DELETE); an object is replaced whole, never edited, and there is no rename and no write of several objects at once.
- One July window over Andalucía (31 × 28 × 60 values, 417 kB as float32) out of a 135 MB year read as little as 1.2 MB (0.9 % of the file) by range requests, when the file was chunked in blocks; chunked one map per day, the same window cost 11.2 MB.
- The client decides too: s3fs's default 50 MB read-ahead block fetched 32.6 MB for the window; 1 MB blocks fetched 7.5 MB in the same 7 requests.
- 5,000 objects of 1 kB took 5,000 requests each way (16 s to write here), one object of 5 MB took one; "renaming" their prefix took 10,005 requests.
- A reader between three PUTs saw one of three objects; two writers updating `latest.json` with `If-Match` on the same ETag ended with one written and one `PreconditionFailed`.
:::

(course-databases-ch20-built-problem)=
## The problem: a whole year for one window

The team's E-OBS-like daily Tmax for 2022 sits in a cloud bucket as one NetCDF file per year (0.1° over Europe, 365 × 380 × 650 values, 135 MB compressed).
A student's notebook for the July heatwave in Andalucía started with `s3.download_file(...)`, then opened the file and selected 31 days over a box of 28 × 60 cells, 417 kB of data.
Run from a laptop at home it took minutes, and run in a loop over ten years it filled the disk.
The student asked whether there was a way to read only the part that was needed, and why the colleague's code that did so was sometimes no faster.

The card describes a bucket as an enormous cloakroom: hand over a file, get a key, ask for the key later.
So the question for this chapter is what that cloakroom can and cannot do, and how to read a small part of a large object without carrying the whole thing home.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 3 (*Grids*) ([](#tbl-course-databases-stages)).
It builds on [chapter 14](#course-databases-ch14-built) for files as pages and row groups, and the chunk shapes come from [data-structures chapter 19](#course-data-structures-ch19).
The grids are illustrative, and the bucket is a local S3 API (moto 5.2) on the build machine, so request counts and bytes are exactly what a cloud bucket would see, whereas the timings leave out the network: each request here took a few milliseconds, against tens of milliseconds to a cloud region, so every request count below should be read as a latency bill.

(course-databases-ch20-built-verbs)=
## Buckets, keys and four verbs

An **object store** holds **objects** (bytes plus a little metadata) in **buckets**, each object under a **key**, a string such as `eobs/tx/2022_blocks.nc`.
The slashes are part of the name and nothing more: there are no folders, only **prefixes** that `LIST` can filter on.
The interface is four verbs, `PUT` a whole object, `GET` it (or a byte range of it), `LIST` keys under a prefix a page at a time, and `DELETE` it, and the major clouds now give read-after-write consistency, so a `GET` after a successful `PUT` sees the new object.

What the interface leaves out matters as much.
An object cannot be edited in place: boto3 rejected a `PUT` with a `Content-Range`, and changing one value means writing the whole object again.
There is no rename, no append (outside special object types), and no write of several objects as one.
In exchange, a bucket is cheap, very durable and close to limitless, which is why every format in the next three chapters ([Zarr and Icechunk](#course-databases-ch21-built), [lakehouse tables](#course-databases-ch22-built), [catalogues](#course-databases-ch23-built)) is built on top of it.

(course-databases-ch20-built-range)=
## Range requests: reading part of an object

A `GET` can carry a `Range: bytes=start-end` header and return only those bytes, so a client that knows where the July window lives inside the file can fetch just that.
For a NetCDF4 (HDF5) file, the client first reads the file's header and chunk index, then fetches only the compressed chunks that overlap the selection; fsspec's `s3fs` makes the remote object look like a local file and turns each read into range requests.

```python
# Shapes: tx (time = 365, lat = 380, lon = 650), int16 × 0.01 °C
# window: July 2022 × 36.0–38.7° N × 7.5–1.6° W = (31, 28, 60)

# read only the chunks that overlap the window   [bytes]
fs = s3fs.S3FileSystem(...)
with fs.open("climate-grids/eobs/tx/2022_blocks.nc", "rb", block_size=2**20) as f:
    july = (
        xr.open_dataset(f, engine="h5netcdf")
        .tx.sel(
            time=slice("2022-07-01", "2022-07-31"),
            latitude=slice(36.0, 38.7),
            longitude=slice(-7.5, -1.6),
        )
        .load()
    )
```

The bytes that come back depend on two things, and we varied both ([the figure below](#fig-course-databases-ch20-built-range)).
The first is the file's **chunk layout**, fixed when it was written.
Chunked in blocks of 31 days × 95 × 130 cells, the window touched a handful of chunks; chunked one whole map per day, it touched 31 chunks, each the whole of Europe for one day.
The second is the client's **cache**: s3fs reads ahead in blocks (50 MB by default) so that a sequence of small reads becomes one request, which helps scans and wastes bytes on a window.

With block chunks the read cost 7 requests and 32.6 MB under the default block, 7 requests and 7.5 MB with 1 MB blocks, and 28 requests and 1.2 MB with no cache at all, 0.9 % of the file.
With one map per day it cost 8 requests and 36.7 MB under the default, and 56 requests and 11.2 MB with no cache.
So the colleague's code was sometimes no faster because the default read-ahead fetched a quarter of the file anyway, and on a high-latency link the no-cache setting would pay 28 round trips instead of 7.
Intuitively, bytes cost bandwidth and requests cost latency, so the right block size is the one that makes each request fetch about one chunk.

(fig-course-databases-ch20-built-range)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch20/range-light.svg
:class: gs-only-light
:alt: Six ways of reading one July window over Andalucía from a 135 MB yearly file in a bucket, plotted as range requests against megabytes fetched on a log scale. Files chunked in blocks: default 50 MB read-ahead, 7 requests and 32.6 MB; 1 MB blocks, 7 requests and 7.5 MB; no cache, 28 requests and 1.2 MB. Files chunked as one map per day: default, 8 requests and 36.7 MB; 1 MB blocks, 25 requests and 25.2 MB; no cache, 56 requests and 11.2 MB. A line marks the window itself, 417 kB.
```

```{image} ../images/course_databases_ch20/range-dark.svg
:class: gs-only-dark
:alt: Six ways of reading one July window over Andalucía from a 135 MB yearly file in a bucket, plotted as range requests against megabytes fetched on a log scale. Files chunked in blocks: default 50 MB read-ahead, 7 requests and 32.6 MB; 1 MB blocks, 7 requests and 7.5 MB; no cache, 28 requests and 1.2 MB. Files chunked as one map per day: default, 8 requests and 36.7 MB; 1 MB blocks, 25 requests and 25.2 MB; no cache, 56 requests and 11.2 MB. A line marks the window itself, 417 kB.
```
:::

:::{div}
:class: gs-figcap
One window, six reads. The file's chunks set the floor on bytes, the client's cache trades bytes for requests; the leanest read fetched about three times the window's size, in 28 requests.
:::
::::

(course-databases-ch20-built-small)=
## Tiny objects and the cost of listing

Every request pays the round trip, however small the object, so the number of objects decides the cost of reading many of them.
We wrote 5,000 objects of 1 kB, which took 5,000 `PUT`s (16 s even on a local server), and read them back with 5,000 `GET`s (14 s); the same bytes as one 5 MB object took one request each way, in 16 ms and 11 ms.
Station readings written one object per reading, or a cube written with tiny chunks, pay this bill on every read.

`LIST` returns at most 1,000 keys per request, so finding one product by listing the whole bucket took 6 requests for 5,003 keys here and takes thousands on a real archive, whereas a `HEAD` on a key built from what you already know (`eobs/tx/2022_blocks.nc`) took one.
So keys should be predictable from the question (product, variable, date), and anything that must be searched belongs in a catalogue ([chapter 23](#course-databases-ch23-built)), not in a `LIST`.

There is no rename either.
Moving the 5,000 objects from `tiny/` to `tiny_v2/` meant listing them, then a `COPY` and a `DELETE` per object, 10,005 requests in 34 s, and a crash halfway would leave some objects under each prefix.

(course-databases-ch20-built-atomic)=
## Several objects are not one write, and the one thing that is

A run that writes `data.parquet`, then `stats.json`, then a `_SUCCESS` marker makes three separate `PUT`s.
We listed the run's prefix after the first one and saw one object of three, which is what any reader arriving at that moment would see; a reader that trusts whatever is there reads a half-written run.
Marker files help only readers that check them, and a crash before the marker leaves debris behind.

What a bucket does offer is one atomic step per object: a **conditional write**.
`If-None-Match: *` writes a key only if it does not exist yet, and `If-Match: <etag>` writes it only if it has not changed since you read it, which is compare-and-swap on one key.
Two writers that both read `products/latest.json` at version 41 and both tried to write version 42 with `If-Match` on the ETag they had read ended with writer A's version written and writer B's request refused with `PreconditionFailed`; B must read again and retry.
Two writers creating `locks/2022-07.lock` with `If-None-Match: *` likewise gave the lock to A and refused B.
Every transactional layer on object storage, Icechunk's commits in [chapter 21](#course-databases-ch21-built) and Delta's and Iceberg's in [chapter 22](#course-databases-ch22-built), is built on this one step: write many objects that nobody points at yet, then switch one small pointer conditionally.

(course-databases-ch20-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem's quieter half: reading by range requests with the default 50 MB read-ahead, which fetched 32.6 MB for a 417 kB window and made the clever code no faster than a download.

The others are the card's.
Millions of tiny objects pay the round trip millions of times (5,000 took 16 s locally and would take minutes against a cloud region one at a time).
Renaming by copy then delete doubled the requests and was not atomic.
Listing a whole bucket to find one product turns a lookup into pages of `LIST`.
And assuming that a write of several objects is atomic let a reader see one of three.

(course-databases-ch20-built-tradeoffs)=
## Choosing how to use a bucket

Object storage is cheap, durable and close to limitless, with no rename, no partial update and no transaction across objects, and latency rather than bandwidth limits small reads.
For the archive's grids I keep one object per product, variable and year, chunked in blocks that match the usual windows (a month by a region), read them by range requests with a block size near one chunk, name keys so they can be built rather than listed, and let a catalogue answer "what exists".
Lifecycle rules move old years to colder, cheaper tiers, which is fine for files read once a year and expensive for files read every day.

(course-databases-ch20-built-exercises)=
## Exercises

::::{exercise} The block size
:label: ex-course-databases-ch20-built-block
A dashboard reads a different month-by-region window from the block-chunked file on every click, from a server 40 ms from the bucket. Which client setting would you choose from the build's numbers, and what does it cost per click?
::::

::::{solution} ex-course-databases-ch20-built-block
:class: dropdown
1 MB blocks: 7 requests and 7.5 MB, against 28 requests and 1.2 MB with no cache. At 40 ms a request (sequential, as h5netcdf reads them), that is about 0.3 s against 1.1 s of latency, and 7.5 MB is a fraction of a second on a cloud network, so the fewer, larger requests win. The default 50 MB block would fetch 32.6 MB for no benefit. Better still is to keep the file open between clicks, so the header and chunk index are read once. The latency figure is an assumption, not measured.
::::

::::{exercise} A safe "latest"
:label: ex-course-databases-ch20-built-latest
Each night a pipeline writes a new yearly file and then updates `latest.json` to point at it. Two pipelines run by mistake on the same night. How do you make sure readers never see a pointer to a file that does not exist, and that one run's pointer does not silently overwrite the other's?
::::

::::{solution} ex-course-databases-ch20-built-latest
:class: dropdown
Write the data file under a new key that is never overwritten (`eobs/tx/2022_<run_id>.nc`), and only after it is complete update `latest.json`, with `If-Match` on the ETag read at the start of the run. Readers then see either the old pointer or the new one, each pointing at a complete file, and the second pipeline's update fails with `PreconditionFailed` instead of overwriting the first, so it can stop or re-read and decide. The build ran the `If-Match` race, not this pipeline.
::::

::::{exercise} Stations as objects
:label: ex-course-databases-ch20-built-stations
Someone proposes storing each station-day as its own JSON object so that a new reading is one `PUT`. What does the build say about reading one station's year?
::::

::::{solution} ex-course-databases-ch20-built-stations
:class: dropdown
One station's year would be 365 `GET`s, and the whole archive's year 292,000, at about 3 ms each locally and tens of milliseconds each from a cloud region, against one range request into a Parquet file. Land new readings in a database or a small daily object and compact them into larger files ([chapter 14](#course-databases-ch14-built-writes)'s feed and dashboard), so reads touch few objects. The per-request costs come from the build's 5,000 tiny objects.
::::

(course-databases-ch20-built-gave)=
## What the chapter gave back

The student's notebook now reads the July window by range requests with 1 MB blocks from a block-chunked file, 7 requests and 7.5 MB instead of 135 MB; the archive's keys are built rather than listed, its runs switch one pointer with a conditional write at the end, and nothing waits on a rename.
[Chapter 21](#course-databases-ch21-built) builds versioned array stores on these objects, and [chapter 22](#course-databases-ch22-built) builds tables.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch20)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with boto3, s3fs, h5netcdf and xarray against moto 5.2's S3 server on the build machine, on illustrative data (an E-OBS-like daily Tmax for 2022 at 0.1° over Europe, written as int16 with a scale of 0.01 and zlib level 4). Request counts and bytes are what the client sent and received; timings are local and leave out network latency. The figure is drawn by `docs/images/course_databases_ch20/make_svgs.py` from the build's counts. The exercise solutions were not run unless they say so.
:::

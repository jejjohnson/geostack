---
title: "What is a bucket, and why can't you append to a file in it?"
subtitle: "GeoStack · background · key → bytes"
short_title: "Object storage"
description: "Pictures first. S3, Azure Blob Storage and Google Cloud Storage are not disks. Each is a dictionary from a name to a blob of bytes, reached over HTTP with five operations. Cloud-native formats, catalogs and versioned stores are all designed around what those five can and cannot do."
label: "bg-object-storage"
date: "2026-11-12"
---

+++ {"part": "abstract"}

Pictures first. S3, Azure Blob Storage and Google Cloud Storage are not disks. Each is a dictionary from a name to a blob of bytes, reached over HTTP with five operations. Cloud-native formats, catalogs and versioned stores are all designed around what those five can and cannot do.

+++

:::{important} TL;DR: A dictionary over HTTP
- **A bucket maps keys to objects.** There are no folders; a “/” in a key is just a character.
- **Five verbs:** PUT a whole object, GET it (or a byte range), HEAD its metadata, LIST keys by prefix, DELETE. No append, no edit in place, no rename.
- **Range requests** are what make COG, Parquet and Zarr sharding work: fetch the index, then only the bytes you need.
- **Listing is slow** (1 000 keys per page, one page after another), so serious layouts keep their own index.
- **One PUT is atomic; several are not.** Anything that must change together needs a design: write new objects, then swap one pointer with a conditional PUT.
- **Every request costs time and money,** so fewer, larger, concurrent requests from the same region win.
:::

(bg-object-storage-the-running-example)=
## The running example

:::{admonition} Running example: **The B12 band as one object**
:class: seealso
The same Sentinel-2 L2A band as the other background pages, now seen as what it is on the cloud: one object in a public bucket. The key follows the layout of the Sentinel-2 COG archive on AWS; the date and tile are illustrative.

| Quantity | Value |
|---|---|
| Bucket | `sentinel-cogs` |
| Key | `sentinel-s2-l2a-cogs/31/T/CJ/2026/6/S2A_31TCJ_20260612_0_L2A/B12.tif` |
| Object size, uncompressed band | 60 280 200 B |
| Tiles | 121 (11 × 11 of 512 px) |
| Site window | tiles 38, 39, 49, 50 |
| Large case | 500 scenes stored as Zarr chunks: 60 500 objects |
:::

(bg-object-storage-keys)=
## Keys, not folders

(fig-bg-object-storage-1)=
::::::::{div}
:class: gs-figure

<div class="gs-os-two">
<div class="gs-os-col"><span class="gs-os-title">What the store holds: a flat, sorted list of keys</span><div class="gs-os-kv"><span class="gs-os-box gs-os-code">…/S2A_31TCJ_20260612_0_L2A/B11.tif</span><span class="gs-os-ar"></span><span class="gs-os-box gs-os-bytes">bytes</span></div><div class="gs-os-kv"><span class="gs-os-box gs-os-code gs-os-hl">…/S2A_31TCJ_20260612_0_L2A/B12.tif</span><span class="gs-os-ar"></span><span class="gs-os-box gs-os-bytes">bytes</span></div><div class="gs-os-kv"><span class="gs-os-box gs-os-code">…/S2A_31TCJ_20260612_0_L2A/SCL.tif</span><span class="gs-os-ar"></span><span class="gs-os-box gs-os-bytes">bytes</span></div><div class="gs-os-kv"><span class="gs-os-box gs-os-code">…/S2A_31TCJ_20260617_0_L2A/B11.tif</span><span class="gs-os-ar"></span><span class="gs-os-box gs-os-bytes">bytes</span></div><div class="gs-os-kv"><span class="gs-os-box gs-os-code">…/S2A_31TCJ_20260617_0_L2A/B12.tif</span><span class="gs-os-ar"></span><span class="gs-os-box gs-os-bytes">bytes</span></div></div>
<div class="gs-os-col"><span class="gs-os-title">What a browser shows</span><span class="gs-os-dir">S2A_…_20260612_0_L2A/</span><span class="gs-os-file">B11.tif</span><span class="gs-os-file">B12.tif</span><span class="gs-os-file">SCL.tif</span><span class="gs-os-dir">S2A_…_20260617_0_L2A/</span><span class="gs-os-file">B11.tif</span><span class="gs-os-file">B12.tif</span><span class="gs-os-note">Folders are drawn from the “/” in the keys. None exist.</span></div>
</div>

:::{div}
:class: gs-figcap
A bucket is a dictionary from key to bytes. The highlighted key is the running example's object. “Listing a folder” is really “list every key that starts with this prefix”.
:::
::::::::

An **object** is a blob of bytes plus a little metadata (size, time, a fingerprint called the ETag). A **key** is its full name. A **bucket** (Azure: container) holds the keys. The store keeps keys sorted, which is why a prefix search is possible and nothing else is: you cannot ask for “every `B12.tif`” without walking every scene prefix.

(bg-object-storage-verbs)=
## Five verbs

(fig-bg-object-storage-2)=
::::::::{div}
:class: gs-figure

<div class="gs-os-ops">
<div class="gs-os-verb"><span class="gs-os-v">PUT</span><span class="gs-os-d">write a whole object</span><span class="gs-os-s">one request, all or nothing</span></div><div class="gs-os-verb"><span class="gs-os-v">GET</span><span class="gs-os-d">read an object, or a byte range of it</span><span class="gs-os-s">Range: bytes=a-b</span></div><div class="gs-os-verb"><span class="gs-os-v">HEAD</span><span class="gs-os-d">size, time and ETag, no bytes</span><span class="gs-os-s">the ETag changes when the object does</span></div><div class="gs-os-verb"><span class="gs-os-v">LIST</span><span class="gs-os-d">keys under a prefix</span><span class="gs-os-s">1 000 per page, in key order</span></div><div class="gs-os-verb"><span class="gs-os-v">DELETE</span><span class="gs-os-d">remove an object</span></div>
<div class="gs-os-not"><span class="gs-os-title">Not on the list</span><span class="gs-os-no">append to an object</span><span class="gs-os-no">edit bytes in place</span><span class="gs-os-no">rename (it is copy + delete)</span><span class="gs-os-no">lock an object</span></div>
</div>

:::{div}
:class: gs-figcap
Five verbs, each one HTTP request. Everything a format or a catalog does on the cloud is built from these, and shaped by the four that are missing.
:::
::::::::

The missing operations matter more than the present ones. No append means a growing array cannot be one growing file, so Zarr stores one object per chunk. No rename means the usual “write to a temp file, then rename” trick for safe writes does not exist. No lock means two writers cannot take turns unless the format gives them a way.

(bg-object-storage-range)=
## Range requests: reading part of an object

(fig-bg-object-storage-3)=
::::::::{div}
:class: gs-figure

:::::{div}
:class: gs-os-seq

:::{div}
:class: gs-os-req gs-os-lanes
<span>your code</span><span></span><span>object store</span>
:::

:::{div}
:class: gs-os-req
<span class="gs-os-box gs-os-code">GET  bytes=0–16383</span><span class="gs-os-ar"></span>{span .gs-os-resp}`206 · header: where every tile is · 16 kB`
:::

:::{div}
:class: gs-os-req
<span class="gs-os-box gs-os-code">GET  bytes of tile 38</span><span class="gs-os-ar"></span>{span .gs-os-resp}`206 · one compressed tile · $\le$ 524 kB`
:::

:::{div}
:class: gs-os-req
<span class="gs-os-box gs-os-code">GET  bytes of tile 39</span><span class="gs-os-ar"></span>{span .gs-os-resp}`206 · one compressed tile · $\le$ 524 kB`
:::

:::{div}
:class: gs-os-req
<span class="gs-os-box gs-os-code">GET  bytes of tile 49</span><span class="gs-os-ar"></span>{span .gs-os-resp}`206 · one compressed tile · $\le$ 524 kB`
:::

:::{div}
:class: gs-os-req
<span class="gs-os-box gs-os-code">GET  bytes of tile 50</span><span class="gs-os-ar"></span>{span .gs-os-resp}`206 · one compressed tile · $\le$ 524 kB`
:::

:::::

:::{div}
:class: gs-figcap
The window read from the storage formats page, as HTTP. Status 206 means “partial content”. Five requests fetch about 2.1 MB uncompressed out of a 60.28 MB band; the four tile requests can run at the same time.
:::
::::::::

A **range request** is a GET with a header naming the bytes wanted. It costs about the same as any other request, whatever the object's size. A format is **cloud-native** when its index sits where one small range request can fetch it and points to byte ranges for everything else. The [storage formats](#bg-storage-formats) page shows how COG, GeoParquet and Zarr each do that.

```python
import obstore

# not pinned (obstore)
store = obstore.store.S3Store("sentinel-cogs", region="us-west-2", skip_signature=True)
key = "sentinel-s2-l2a-cogs/31/T/CJ/2026/6/S2A_31TCJ_20260612_0_L2A/B12.tif"

# not pinned (obstore)
head = obstore.head(store, key)                       # size, last_modified, e_tag
# not pinned (obstore)
header = obstore.get_range(store, key, start=0, end=16_384)       # → 16 384 B
# not pinned (obstore)
tiles = obstore.get_ranges(store, key, starts=starts, ends=ends)  # → 4 buffers

# not pinned (obstore)
# fails if the key already exists: a conditional PUT
obstore.put(store, "models/_tags/v3", b"<hash>", mode="create")
```

Each request has a fixed cost of tens of milliseconds before the first byte arrives, so a read is priced in requests more than in bytes. Two consequences: merge nearby ranges into one request, and send independent requests at the same time (the [parallelism](#bg-parallelism) page measures that: 121 tile fetches drop from 6.4 s to 0.23 s).

(bg-object-storage-list)=
## Listing is the slow verb

(fig-bg-object-storage-4)=
::::::::{div}
:class: gs-figure

<div class="gs-os-list"><span class="gs-os-title">Find 60 500 chunk objects by listing</span><div class="gs-os-pages"><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span><span class="gs-os-pg"></span></div><span class="gs-os-note">61 pages of 1 000 keys, one after another: each page says where the next starts</span>
<span class="gs-os-title gs-os-gap">Find them from an index</span><div class="gs-os-one"><span class="gs-os-pg gs-os-pg-hl"></span><span class="gs-os-note">1 GET of a manifest that lists every chunk</span></div></div>

:::{div}
:class: gs-figcap
Listing is paged and sequential, so it scales with the number of objects, not with what you want. This is why Zarr has consolidated metadata, Icechunk has manifests, and geocatalog keeps a table of files.
:::
::::::::

:::{tip} When to list, and when not to
- **List** to discover what exists once: building a catalog, an inventory, a clean-up job.
- **Do not list** on the read path. Read an index instead: a STAC item, a geocatalog table, Zarr consolidated metadata, an Icechunk manifest.
- **Design keys for the prefix you will list by**: `tile/year/month/scene/` lets you list one month of one tile cheaply.

*Stores also scale request rates per prefix (S3 documents at least 3 500 writes and 5 500 reads per second for each one) and can answer 503 “Slow Down” while they scale up, so a retry with backoff belongs in any client.*
:::

(bg-object-storage-atomic)=
## Writing safely: one PUT, or a pointer swap

(fig-bg-object-storage-5)=
::::::::{div}
:class: gs-figure

<div class="gs-os-put">
<span class="gs-os-title">One PUT is all-or-nothing</span>
<div class="gs-os-line"><span class="gs-os-box gs-os-in gs-os-code">PUT weights.bin</span><span class="gs-os-note">readers see the old object or the new one, never half</span></div>
<span class="gs-os-title gs-os-gap">Four PUTs are four separate events</span>
<div class="gs-os-four"><span class="gs-os-box gs-os-in gs-os-code">operator.json</span><span class="gs-os-box gs-os-in gs-os-code">weights.bin</span><span class="gs-os-box gs-os-late gs-os-code">metadata.json</span><span class="gs-os-box gs-os-late gs-os-code">_tags/v3</span><span class="gs-os-crash"></span></div>
<span class="gs-os-crashlab">crash here: two of four objects exist</span>
<span class="gs-os-title gs-os-gap">A conditional PUT lets exactly one writer win</span>
<div class="gs-os-wr"><span class="gs-os-box gs-os-w">writer A</span><span class="gs-os-ar gs-os-ar-ok"></span><span class="gs-os-code">PUT refs/main  If-Match: etag-7  →  200, now etag-8</span></div>
<div class="gs-os-wr"><span class="gs-os-box gs-os-w">writer B</span><span class="gs-os-ar gs-os-ar-no"></span><span class="gs-os-code">PUT refs/main  If-Match: etag-7  →  412, try again</span></div>
</div>

:::{div}
:class: gs-figcap
The middle row is pipekit's model registry today (operator, weights, metadata, tag). The bottom row is how a versioned store commits safely: every new object is written under a fresh key, then one small pointer is swapped with a condition.
:::
::::::::

S3, Azure and GCS are **strongly consistent**: once a PUT returns, every later GET and LIST sees it. That covers one object. For several objects that must change together, the pattern is always the same: write the new objects under keys nobody reads yet, then make them visible with one conditional write. Icechunk commits this way; the [versions and identity](#bg-versions-identity) page builds on it.

:::{tip} When a plain bucket is enough, and when it is not
- **Enough**: write-once products, one object per output, readers that find objects through a catalog.
- **Not enough on its own**: several objects that form one logical thing (a Zarr store, a model with weights and metadata), or more than one writer. Use a transactional layer (Icechunk, a database) on top.

*A crash between PUTs is not rare at scale: at 60 500 objects per ingest, plan for it.*
:::

(bg-object-storage-providers)=
## Three providers, one model

|  | AWS S3 | Azure Blob / ADLS Gen2 | Google Cloud Storage |
|---|---|---|---|
| Container of keys | bucket | container (in a storage account) | bucket |
| URI | `s3://bucket/key` | `az://container/key`, `abfs://` | `gs://bucket/key` |
| Range reads | yes | yes | yes |
| Conditional writes | `If-None-Match`, `If-Match` | ETag conditions, leases | generation preconditions |
| Real directories | no | yes, with the hierarchical namespace (ADLS Gen2): atomic directory rename | no (optional on newer bucket types) |
| Auth you will meet | keys, roles, unsigned public access | account keys, SAS tokens, managed identity | service accounts |

The differences are in names and credentials. Libraries such as obstore and fsspec hide them behind one interface, which is why the stack addresses everything by URI.

(bg-object-storage-stack)=
## In your stack

Checked at geotoolz `640670c` and pipekit `9e86a56`.

| Where | What it does with the bucket |
|---|---|
| geocloud `store.py` | one process-wide pool of obstore clients, keyed by URI root (S3, Azure, GCS, Hugging Face, local); credentials live in the store, keys in `object_key(uri)` |
| geocloud `CogSource` | range requests for COG headers and tiles through async-geotiff on the pooled client |
| geocloud `files` | copy between stores, 8 objects at a time |
| geocatalog | lists once to build a catalog, then answers queries from the table, never from LIST |
| pipekit `S3ModelRegistry` | four PUTs per registered model, the tag last; the reason for the transactional registry in the recipe registries design |

```python
import geocloud.store

# today (geocloud)
store = geocloud.store.get_obstore("s3://sentinel-cogs/sentinel-s2-l2a-cogs/31/T/CJ/")
# today (geocloud)
key = geocloud.store.object_key(uri)       # the part of the URI after the store's root
```

(bg-object-storage-where-this-goes-next)=
## Where this goes next

| Idea here | Shows up as |
|---|---|
| Range requests | how COG, Parquet and Zarr are read ([storage formats](#bg-storage-formats)) |
| An index instead of LIST | catalogs and STAC ([databases and catalogs](#bg-databases-catalogs)); Icechunk manifests |
| New keys, then a conditional pointer swap | snapshots and commits ([versions and identity](#bg-versions-identity)); [Level 2 collections](../design/l2_collections.md), B |
| Four PUTs are not atomic | the transactional model registry ([recipe registries](../design/recipe_registries.md), H) |

:::{admonition} Sources and status
:class: dropdown
Sources, each read on 17 November 2026: Amazon S3 on its [consistency model](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html#ConsistencyModel), [conditional writes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html) and [conditional requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-requests.html), [request rates](https://docs.aws.amazon.com/AmazonS3/latest/userguide/optimizing-performance.html) and [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html); Azure on the [Data Lake Storage hierarchical namespace](https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-namespace); Google Cloud Storage on [consistency](https://docs.cloud.google.com/storage/docs/consistency) and [request preconditions](https://docs.cloud.google.com/storage/docs/request-preconditions); and obstore on [put](https://developmentseed.org/obstore/latest/api/put/) and [get](https://developmentseed.org/obstore/latest/api/get/). The same entries are in `references.bib` and cited from the page's MyST stub. The obstore `put`, `get_range` and `get_ranges` signatures were checked against those pages; the other obstore calls stay marked `not pinned`. Stack rows read from geotoolz at `640670c` and pipekit at `9e86a56`. The byte counts are the running example's; the bucket key is illustrative, and nothing on this page is measured.
:::

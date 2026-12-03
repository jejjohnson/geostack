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

:::{figure} ../images/background/object_storage/fig01.svg
:label: fig-bg-object-storage-1
:alt: An object store holds a flat sorted list of keys, each pointing to bytes; a file browser draws folders from the slashes in the keys.

A bucket is a dictionary from key to bytes. The highlighted key is the running example's object. “Listing a folder” is really “list every key that starts with this prefix”.
:::

An **object** is a blob of bytes plus a little metadata (size, time, a fingerprint called the ETag). A **key** is its full name. A **bucket** (Azure: container) holds the keys. The store keeps keys sorted, which is why a prefix search is possible and nothing else is: you cannot ask for “every `B12.tif`” without walking every scene prefix.

(bg-object-storage-verbs)=
## Five verbs

:::{figure} ../images/background/object_storage/fig02.svg
:label: fig-bg-object-storage-2
:alt: The five operations of an object store: PUT, GET with optional range, HEAD, LIST and DELETE. There is no append, in-place edit, rename or lock.

Five verbs, each one HTTP request. Everything a format or a catalog does on the cloud is built from these, and shaped by the four that are missing.
:::

The missing operations matter more than the present ones. No append means a growing array cannot be one growing file, so Zarr stores one object per chunk. No rename means the usual “write to a temp file, then rename” trick for safe writes does not exist. No lock means two writers cannot take turns unless the format gives them a way.

(bg-object-storage-range)=
## Range requests: reading part of an object

:::{figure} ../images/background/object_storage/fig03.svg
:label: fig-bg-object-storage-3
:alt: A window read is five requests: one range for the file header, then one range for each of tiles 38, 39, 49 and 50.

The window read from the storage formats page, as HTTP. Status 206 means “partial content”. Five requests fetch about 2.1 MB uncompressed out of a 60.28 MB band; the four tile requests can run at the same time.
:::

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

:::{figure} ../images/background/object_storage/fig04.svg
:label: fig-bg-object-storage-4
:alt: Listing 60,500 objects takes 61 sequential pages of 1,000 keys; reading one manifest object takes one request.

Listing is paged and sequential, so it scales with the number of objects, not with what you want. This is why Zarr has consolidated metadata, Icechunk has manifests, and geocatalog keeps a table of files.
:::

:::{tip} When to list, and when not to
- **List** to discover what exists once: building a catalog, an inventory, a clean-up job.
- **Do not list** on the read path. Read an index instead: a STAC item, a geocatalog table, Zarr consolidated metadata, an Icechunk manifest.
- **Design keys for the prefix you will list by**: `tile/year/month/scene/` lets you list one month of one tile cheaply.

*Stores also scale request rates per prefix (S3 documents at least 3 500 writes and 5 500 reads per second for each one) and can answer 503 “Slow Down” while they scale up, so a retry with backoff belongs in any client.*
:::

(bg-object-storage-atomic)=
## Writing safely: one PUT, or a pointer swap

:::{figure} ../images/background/object_storage/fig05.svg
:label: fig-bg-object-storage-5
:alt: A single PUT is atomic; four PUTs can be interrupted half way; a conditional PUT with If-Match lets one of two writers succeed and tells the other to retry.

The middle row is pipekit's model registry today (operator, weights, metadata, tag). The bottom row is how a versioned store commits safely: every new object is written under a fresh key, then one small pointer is swapped with a condition.
:::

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

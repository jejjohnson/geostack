---
title: "Which data, which code and which settings made this map?"
subtitle: "GeoStack · background · bytes → id → history"
short_title: "Versions and identity"
description: "Pictures first. B12_v2_final_fixed.zarr is a name someone chose; it says nothing reliable about what is inside. This page builds the alternative step by step: ids that come from content, snapshots that never overwrite, history with branches and tags, commits that cannot half-happen, and products stamped with what made them. git, DVC, Icechunk and pipekit are all this one idea."
label: "bg-versions-identity"
date: "2026-11-13"
---

+++ {"part": "abstract"}

Pictures first. `B12_v2_final_fixed.zarr` is a name someone chose; it says nothing reliable about what is inside. This page builds the alternative step by step: ids that come from content, snapshots that never overwrite, history with branches and tags, commits that cannot half-happen, and products stamped with what made them. git, DVC, Icechunk and pipekit are all this one idea.

+++

:::{important} TL;DR: Never overwrite; name every state
- **A hash** is a fingerprint of bytes. Same content, same id; one pixel changed, a different id.
- **A snapshot** is a list of pointers to immutable pieces. A new version writes only the pieces that changed (4 of 121 chunks here) and a new list.
- **History** is snapshots linked to their parents. A **branch** is a name that moves; a **tag** is a name that does not.
- **A commit** is one pointer move, so it happens entirely or not at all, and two writers cannot silently overwrite each other.
- **Provenance** is recording the ids of the data, code, environment and settings on every product.
- **The test:** after reprocessing the site, tag `v1` still reads 3449 where `main` reads 3450.
:::

(bg-versions-identity-the-running-example)=
## The running example

:::{admonition} Running example: **The B12 band, ingested, then reprocessed over the site**
:class: seealso
The same band as the other background pages, stored as a Zarr array of 121 chunks in an Icechunk repository on local disk. It is ingested once, then the 100 × 100 site window is rewritten (a stand-in for a reprocessing). Pixel values are synthetic; sizes and counts are real and measured.

| Quantity | Value | Source |
|---|---|---|
| Band | 5 490 × 5 490 uint16, 60.28 MB | running example |
| Chunks | 121 (512 px) | running example |
| Chunks touched by the site window | 4 (38, 39, 49, 50) | measured |
| Chunk objects after commit 1 / commit 2 | 121 / 125 | measured |
| First snapshot id | `E76W51X7SY6XW8MFJVG0` | measured |
| Second snapshot id | `HDTKHFT9FYTZRB13JBCG` | measured |
| SHA-256 of the whole band | 54 ms | measured |
:::

(bg-versions-identity-identity)=
## Identity: a name that comes from the content

(fig-bg-versions-identity-1)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-vi-fig

<span class="gs-vi-t">A hash: any bytes in, one short fingerprint out</span>

:::::{div}
:class: gs-vi-rows

::::{div}
:class: gs-vi-row gs-vi-rs

:::{div}
:class: gs-vi-box gs-vi-pl

<span class="gs-vi-b">band B12</span>{span .gs-vi-s}`$60\,280\,200\ \mathrm{B}$`
:::

<span class="gs-vi-ar gs-vi-ar-in"></span>

:::{div}
:class: gs-vi-box gs-vi-in

<span class="gs-vi-b">SHA-256</span>
:::

<span class="gs-vi-ar gs-vi-ar-in"></span>

:::{div}
:class: gs-vi-hash gs-vi-hin

<span class="gs-vi-m">ce51a570eb6e4d0b0b50a4c45e370ab9</span><span class="gs-vi-m">5c4d68f5b8dd87da82a02adf648fb406</span>
:::
::::

::::{div}
:class: gs-vi-row gs-vi-rs

:::{div}
:class: gs-vi-box gs-vi-pl

{span .gs-vi-b}`one pixel $+1$`{span .gs-vi-s}`$60\,280\,200\ \mathrm{B}$`
:::

<span class="gs-vi-ar gs-vi-ar-set"></span>

:::{div}
:class: gs-vi-box gs-vi-in

<span class="gs-vi-b">SHA-256</span>
:::

<span class="gs-vi-ar gs-vi-ar-set"></span>

:::{div}
:class: gs-vi-hash gs-vi-hset

<span class="gs-vi-m">5d32c793384f3f313e96d34c69e57e4c</span><span class="gs-vi-m">450a188c36b609647d659307573e5668</span>
:::
::::
:::::

{span .gs-vi-n}`63 of 64 digits differ. Hashing the band took $54\ \mathrm{ms}$.`
::::::

:::{div}
:class: gs-figcap
Measured on a synthetic band of the running example's size. Same bytes always give the same hash; different bytes give a different one, for every practical purpose. A hash is a name the content gives itself.
:::
:::::::

```python
import hashlib

# id = SHA-256(bytes)
band_id = hashlib.sha256(band.tobytes()).hexdigest()       # (5490, 5490) → 64 hex digits
```

A **hash function** maps any number of bytes to a fixed-length value. A good one (SHA-256, or the older SHA-1 and MD5 that git and DVC use) changes completely when one bit of input changes, and two different inputs sharing a hash is not something you will meet. An id made this way is a **content address**: anyone holding the bytes can recompute it and check.

:::{tip} When to identify by content, and when by name
- **Content id** for anything that must be checked or cached: a file DVC tracks, a pipeline definition, model weights, a lock file.
- **Human name** (a tag, a branch, a scene id) for anything people ask for. Names point at ids; they do not replace them.

*Hashing costs a pass over the bytes, so very large arrays are identified per chunk or by the snapshot that holds them, not by one hash of everything.*
:::

(bg-versions-identity-snapshots)=
## Snapshots: versions that share what did not change

(fig-bg-versions-identity-2)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-vi-fig

:::::{div}
:class: gs-vi-cols

::::{div}
:class: gs-vi-gcol

<span class="gs-vi-t">Version 1: 121 chunks</span>

:::{div}
:class: gs-vi-ch

<span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span>
:::
::::

::::{div}
:class: gs-vi-gcol

<span class="gs-vi-t">Version 2: the site window reprocessed</span>

:::{div}
:class: gs-vi-ch

<span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc gs-vi-cc-hi"></span><span class="gs-vi-cc gs-vi-cc-hi"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc gs-vi-cc-hi"></span><span class="gs-vi-cc gs-vi-cc-hi"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span><span class="gs-vi-cc"></span>
:::
::::

::::{div}
:class: gs-vi-side

<span class="gs-vi-hs">4 chunks changed</span><span class="gs-vi-s">(38, 39, 49, 50)</span><span class="gs-vi-gapl"></span><span class="gs-vi-s">117 are byte-for-byte the same, so they are stored once.</span><span class="gs-vi-gapl"></span><span class="gs-vi-hin">Stored: 125 chunks, not 242</span>
::::
:::::
::::::

:::{div}
:class: gs-figcap
Measured in an Icechunk repository: the first commit wrote 121 chunk objects, the second added 4 (1.8 MB on top of 51.6 MB). A new version costs what changed, not a copy.
:::
:::::::

(fig-bg-versions-identity-3)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-vi-fig

<span class="gs-vi-t">A snapshot is a list of pointers</span>

:::::{div}
:class: gs-vi-snaps

::::{div}
:class: gs-vi-box gs-vi-ex gs-vi-snp gs-vi-g-s1

<span class="gs-vi-b">snapshot <span class="gs-vi-m">E76W51X7…</span></span>{span .gs-vi-l .gs-vi-lk}`<span class="gs-vi-m">B12/c/3/5</span>&nbsp;$\to$ chunk $a$`{span .gs-vi-l .gs-vi-lk}`<span class="gs-vi-m">B12/c/3/6</span>&nbsp;$\to$ chunk $b$`<span class="gs-vi-s">… 119 more</span>
::::

<span class="gs-vi-ar gs-vi-ar-pl gs-vi-g-a1"></span>

::::{div}
:class: gs-vi-mc gs-vi-g-o

:::{div}
:class: gs-vi-box gs-vi-pl

<span class="gs-vi-b">4 old chunks</span>
:::

<span class="gs-vi-s">still there: version 1 reads exactly as before</span>
::::

<span class="gs-vi-ar gs-vi-ar-in gs-vi-g-a2"></span>

::::{div}
:class: gs-vi-box gs-vi-in gs-vi-g-sh

<span class="gs-vi-b">117 shared chunks</span>
::::

<span class="gs-vi-ar gs-vi-ar-in gs-vi-g-a3"></span>

::::{div}
:class: gs-vi-box gs-vi-ex gs-vi-snp gs-vi-g-s2

<span class="gs-vi-b">snapshot <span class="gs-vi-m">HDTKHFT9…</span></span>{span .gs-vi-l .gs-vi-lk .gs-vi-lkset}`<span class="gs-vi-m">B12/c/3/5</span>&nbsp;$\to$ chunk $a'$`{span .gs-vi-l .gs-vi-lk .gs-vi-lkset}`<span class="gs-vi-m">B12/c/3/6</span>&nbsp;$\to$ chunk $b'$`<span class="gs-vi-s">… 119 more</span>
::::

<span class="gs-vi-ar gs-vi-ar-set gs-vi-g-a4"></span>

::::{div}
:class: gs-vi-mc gs-vi-g-n

:::{div}
:class: gs-vi-box gs-vi-set

<span class="gs-vi-b">4 new chunks</span>
:::

<span class="gs-vi-s">never overwrote anything</span>
::::
:::::
::::::

:::{div}
:class: gs-figcap
Nothing is edited in place. A change writes new chunks and a new list that points at them and at everything unchanged. Each list gets an id; that id names the whole state of the data.
:::
:::::::

The rule that makes this work is **immutability**: a stored piece is never changed after it is written. Old versions cannot break, because nothing they point to is ever touched. The cost is that deleted data lingers until a clean-up (expiry and garbage collection) removes pieces no snapshot points to any more.

(bg-versions-identity-history)=
## History: branches and tags

(fig-bg-versions-identity-4)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-vi-fig

<span class="gs-vi-t">History: each snapshot remembers its parent</span>

::::{div}
:class: gs-vi-tls

:::{div}
:class: gs-vi-tl

<span class="gs-vi-pill gs-vi-pill-e"></span><span class="gs-vi-dr gs-vi-dr-a"></span><span class="gs-vi-m">1CECHNKR…</span><span class="gs-vi-s">repository created</span>
:::

:::{div}
:class: gs-vi-tl

<span class="gs-vi-pill gs-vi-pill-in">tag v1</span><span class="gs-vi-dr"></span><span class="gs-vi-m">E76W51X7…</span><span class="gs-vi-s">ingest 2026-06-12</span>
:::

:::{div}
:class: gs-vi-tl

<span class="gs-vi-pill gs-vi-pill-e"></span><span class="gs-vi-dr"></span><span class="gs-vi-m">HDTKHFT9…</span><span class="gs-vi-s">reprocess site window</span>
:::

:::{div}
:class: gs-vi-tl

<span class="gs-vi-pill gs-vi-pill-set">branch main</span><span class="gs-vi-dr gs-vi-dr-z gs-vi-dr-f"></span><span class="gs-vi-m">6XCPCASN…</span><span class="gs-vi-s">writer A</span>
:::
::::

<span class="gs-vi-n">A tag never moves. A branch moves to each new snapshot. An id is forever.</span>
:::::

:::{div}
:class: gs-figcap
The actual history from the test repository. Reading tag `v1` returns the pixel as 3449; reading `main` returns 3450. Both are available at once, which is what “time travel” means.
:::
::::::

```python
import icechunk
import zarr

# today (icechunk 2.3)
repo = icechunk.Repository.create(icechunk.local_filesystem_storage(path))

# today (icechunk 2.3)
session = repo.writable_session("main")
array = zarr.create_array(
    session.store, name="B12", shape=(5490, 5490), chunks=(512, 512), dtype="uint16"
)
array[:] = band                                            # 121 chunks, not yet visible
first = session.commit("ingest 2026-06-12")                # → snapshot id

# today (icechunk 2.3)
session = repo.writable_session("main")
array = zarr.open_array(session.store, path="B12")
array[2000:2100, 3050:3150] = reprocessed                  # touches 4 chunks
second = session.commit("reprocess site window")           # → snapshot id

# today (icechunk 2.3)
repo.create_tag("v1", snapshot_id=first)
old = zarr.open_array(repo.readonly_session(tag="v1").store, path="B12")
new = zarr.open_array(repo.readonly_session("main").store, path="B12")
```

:::{tip} When to use an id, a tag or a branch
- **Snapshot id** in anything a machine records: a product's provenance, a training run, a cache key.
- **Tag** for a state people cite: a release, the data behind a paper.
- **Branch** for a line of work that moves: `main` for the collection, a side branch to trial a reprocessing before it replaces `main`.

*Reading “latest” from a branch is convenient and not reproducible: record the id it resolved to.*
:::

(bg-versions-identity-commit)=
## Commits: all or nothing, one writer at a time

(fig-bg-versions-identity-5)=
:::::::{div}
:class: gs-figure

::::::{div}
:class: gs-vi-fig

<span class="gs-vi-t">A commit: write everything new, then move one pointer</span>

:::::{div}
:class: gs-vi-stps

::::{div}
:class: gs-vi-stp

<span class="gs-vi-bd">1</span>

:::{div}
:class: gs-vi-box gs-vi-pl

<span class="gs-vi-b">write new chunks under fresh keys</span><span class="gs-vi-s">invisible: no snapshot points at them</span>
:::
::::

::::{div}
:class: gs-vi-stp

<span class="gs-vi-bd">2</span>

:::{div}
:class: gs-vi-box gs-vi-pl

<span class="gs-vi-b">write the new snapshot and its lists</span><span class="gs-vi-s">invisible: no branch points at it</span>
:::
::::

::::{div}
:class: gs-vi-stp

<span class="gs-vi-bd">3</span>

:::{div}
:class: gs-vi-box gs-vi-set gs-vi-hl

<span class="gs-vi-b">move the branch, on one condition: it has not moved since I started</span><span class="gs-vi-s">one small conditional write: the commit</span>
:::
::::
:::::

<span class="gs-vi-n">Crash before step 3: readers never see any of it.</span><span class="gs-vi-n gs-vi-n0">Two writers: the first moves the branch; the second's condition fails (<span class="gs-vi-m">ConflictError</span>) and it retries on top.</span>
::::::

:::{div}
:class: gs-figcap
Both behaviours were checked on the test repository: discarding a session left `main` where it was, and the second of two concurrent writers got a `ConflictError`. Step 3 is the conditional PUT from the object storage page.
:::
:::::::

This is the same promise a database transaction makes ([databases and catalogs](#bg-databases-catalogs)), built from the only safe multi-object pattern a bucket offers ([object storage](#bg-object-storage)). It is what lets a catalog row and the chunks it describes appear together, or not at all.

(bg-versions-identity-provenance)=
## Provenance: ids on the product

(fig-bg-versions-identity-6)=
::::::::{div}
:class: gs-figure

:::::::{div}
:class: gs-vi-fig

<span class="gs-vi-t">What made this product?</span>

::::::{div}
:class: gs-vi-fan

:::::{div}
:class: gs-vi-ins

::::{div}
:class: gs-vi-box gs-vi-pl gs-vi-inp

:::{div}
:class: gs-vi-inl

<span class="gs-vi-b">data</span><span class="gs-vi-s">snapshot id</span>
:::

<span class="gs-vi-m">HDTKHFT9…</span>
::::

::::{div}
:class: gs-vi-box gs-vi-pl gs-vi-inp

:::{div}
:class: gs-vi-inl

<span class="gs-vi-b">code</span><span class="gs-vi-s">pipeline hash</span>
:::

{span .gs-vi-v}`$\mathrm{sha256}\bigl(\mathrm{operators} \parallel \mathrm{weights}\bigr)$`
::::

::::{div}
:class: gs-vi-box gs-vi-pl gs-vi-inp

:::{div}
:class: gs-vi-inl

<span class="gs-vi-b">environment</span><span class="gs-vi-s">lock-file hash</span>
:::

{span .gs-vi-v}`$\mathrm{sha256}\bigl(\texttt{pixi.lock}\bigr)$`
::::

::::{div}
:class: gs-vi-box gs-vi-pl gs-vi-inp

:::{div}
:class: gs-vi-inl

<span class="gs-vi-b">settings</span><span class="gs-vi-s">in the pipeline's state</span>
:::

<span class="gs-vi-m">ridge</span>{span .gs-vi-v}`$= 0.5,\ \dots$`
::::
:::::

<span class="gs-vi-jn"></span>

:::::{div}
:class: gs-vi-box gs-vi-in gs-vi-prod

<span class="gs-vi-b">plume enhancement map</span><span class="gs-vi-s">stamped with all four</span>
:::::
::::::
:::::::

:::{div}
:class: gs-figcap
Versioning the data is half the answer. A product is reproducible when every input has an id and the product records them. Same four ids in, same product out, provided the code is deterministic (seeded).
:::
::::::::

```python
import pipekit_ops.hashing

# today (pipekit)
# h = SHA-256(stable_json(state) ‖ 0x00 ‖ weights)
recipe_id = pipekit_ops.hashing.pipeline_hash(pipeline, weights)   # → 64 hex digits
```

pipekit already computes the code half. What is missing today is writing it, with the data snapshot id, onto each output; that is the recipe stamp in the [recipe registries](../design/recipe_registries.md) design.

(bg-versions-identity-tools)=
## One idea, several tools

|  | Immutable pieces | A state | Movable names | Ids are |
|---|---|---|---|---|
| git | blobs (file contents) | commit → tree of blobs | branches, tags | content hashes (SHA-1) |
| DVC | files in a cache | `.dvc` pointers and `dvc.lock`, committed to git | git's | content hashes (MD5) |
| Icechunk | chunks | snapshot → manifests → chunks | branches, tags | generated, not content hashes |
| pipekit registry | operator, weights, metadata under `<hash>/` | one registered model | tags (`_tags/<name>`) | content hashes (SHA-256) |
| Lock files (pixi, uv) | exact package builds | the resolved environment | — | hashes per package |
| Container images | layers | an image manifest | tags such as `latest` | content hashes (digests) |

One row differs. Icechunk's ids are generated, not derived from content: writing the same band into a second repository gave a different snapshot id (measured). Its ids tell you *which commit*, not *which bytes*. If you need to prove two arrays are equal, hash them; if you need to say which state you read, the snapshot id is enough.

(bg-versions-identity-dvc)=
## DVC and Icechunk together

The two overlap in one place only, versioning large arrays, and are otherwise good at different things. DVC versions whole files and the pipeline that made them, and ties both to a git commit. Icechunk versions an array chunk by chunk, lets it be read straight from storage, and gives writers transactions.

|  | DVC | Icechunk |
|---|---|---|
| Versions | whole files, and the stages that made them | chunks of arrays |
| Tied to | git: one commit names code and data | its own history of snapshots |
| A small change costs | the whole file again | the chunks that changed |
| Reading | pull a copy to disk first | a window, straight from storage |
| Several writers | no coordination | transactions; conflicts detected |
| Knows how the data was made | yes: stages, dependencies, `dvc.lock` | no |
| Storage | almost anything, Google Drive included | an object store with conditional writes (S3, GCS, Azure), or local disk |

(fig-bg-versions-identity-7)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-vi-fig

<span class="gs-vi-t">One git commit names both</span>

::::{div}
:class: gs-vi-dvc

:::{div}
:class: gs-vi-box gs-vi-pl gs-vi-top

<span class="gs-vi-b">git commit (tag <span class="gs-vi-m">v1</span>)</span>
:::

<span class="gs-vi-ad gs-vi-ad-pl"></span>

:::{div}
:class: gs-vi-box gs-vi-pl gs-vi-top2

<span class="gs-vi-b"><span class="gs-vi-m">dvc.lock</span> · <span class="gs-vi-m">*.dvc</span> files</span>
:::

<span class="gs-vi-ad gs-vi-ad-in"></span><span class="gs-vi-ad gs-vi-ad-set"></span>

:::{div}
:class: gs-vi-box gs-vi-in

<span class="gs-vi-l"><span class="gs-vi-m">labels.csv.dvc</span></span><span class="gs-vi-s">a content hash (MD5)</span>
:::

:::{div}
:class: gs-vi-box gs-vi-set

<span class="gs-vi-l"><span class="gs-vi-m">snapshot.json</span></span><span class="gs-vi-s">snapshot <span class="gs-vi-m">DYQD9P6W…</span></span>
:::

<span class="gs-vi-ad gs-vi-ad-in"></span><span class="gs-vi-ad gs-vi-ad-set"></span>

:::{div}
:class: gs-vi-box gs-vi-in

<span class="gs-vi-b">DVC remote</span>{span .gs-vi-s}`1 file, $22\ \mathrm{kB}$ · Drive is fine`
:::

:::{div}
:class: gs-vi-box gs-vi-set

<span class="gs-vi-b">Icechunk repository</span>{span .gs-vi-s}`138 objects, $53\ \mathrm{MB}$ · an object store`
:::
::::
:::::

:::{div}
:class: gs-figcap
DVC keeps the pipeline and the ordinary files; Icechunk keeps the array. The join is a pointer file a few lines long: to DVC it is one more output, and inside it is the snapshot id.
:::
::::::

```text
stages:
  ingest:
    cmd: python ingest.py $STORE/b12.icechunk
    deps:
      - ingest.py
    params:
      - reprocess_site
    outs:
      - snapshot.json:          # the pointer; small, so git keeps it
          cache: false
  stats:
    cmd: python stats.py
    deps:
      - stats.py
      - snapshot.json           # a new snapshot reruns this stage
    metrics:
      - metrics.json:
          cache: false
```

```python
# --- ingest.py, the last lines ---
snapshot_id = session.commit(f"B12, reprocess_site={params['reprocess_site']}")
# a tag keeps this snapshot from being expired while git still points at it
repo.create_tag(f"dvc-{snapshot_id}", snapshot_id=snapshot_id)
pointer = {"repo": store_path, "snapshot_id": snapshot_id}
pathlib.Path("snapshot.json").write_text(json.dumps(pointer, indent=2) + "\n")

# --- stats.py: read exactly the snapshot the pointer names, never "latest" ---
pointer = json.loads(pathlib.Path("snapshot.json").read_text())
repo = icechunk.Repository.open(icechunk.local_filesystem_storage(pointer["repo"]))
session = repo.readonly_session(snapshot_id=pointer["snapshot_id"])
window = zarr.open_array(session.store, path="B12")[2000:2100, 3050:3150]   # → (100, 100)
```

Run with DVC 3.67.1 on the running example: a DVC project with a labels file and the two stages above, a local folder as the DVC remote (standing in for Drive), and the band in a local Icechunk repository. `$STORE` is the folder that holds it.

| Step | What happened |
|---|---|
| `dvc repro`, then `git commit` and tag `v1` | both stages ran; pointer `DYQD9P6WW7ZXXC64SGZG`; site pixel 3449 |
| `dvc repro` again | both stages skipped: nothing changed |
| set `reprocess_site: true`, `dvc repro`, tag `v2` | both stages reran; pointer `981DA6145WQFHJTQE0XG`; site pixel 3450 |
| `dvc metrics diff v1` | site mean 2001.2117 → 2002.2117 |
| `git checkout v1`, run the stats stage | pointer back to the first snapshot; site pixel 3449 again, though the repository has moved on |
| What each store holds | DVC remote: 1 file, 22 kB. Icechunk: 138 objects, 53 MB |

- **DVC cannot check the array.** It hashes the pointer file, not the data; an Icechunk id says which commit, not which bytes. The pointer is trusted.
- **`dvc pull` does not fetch it.** Reproducing the work also needs access to the Icechunk store.
- **Clean-up can break old commits.** If Icechunk expires a snapshot that an old git commit points at, that commit can no longer be reproduced. The ingest stage tags every snapshot it records for that reason.

:::{tip} Which one holds what
- **DVC** (any remote, Drive included): inputs of modest size, labels, model weights, catalogs as GeoParquet, figures, metrics, and every pointer file.
- **Icechunk** (an object store): arrays too large to pull whole, arrays that are appended to, arrays with more than one writer.
- **Neither twice**: do not `dvc add` an Icechunk repository. It works, but it stores a second copy of every object (138 files and 53 MB here), versions the same thing twice, and makes every read wait for a full pull.

*Google Drive cannot hold an Icechunk repository as far as I know: it is not an object store and has no conditional write.*
:::

(bg-versions-identity-stack)=
## In your stack

Checked at geostack `343d60e`, pipekit `9e86a56` and icechunk 2.3.1.

| Where | What it versions, and how |
|---|---|
| geostack: git + DVC | code and configs in git; data and results as DVC outputs with `dvc.lock` committed, so a commit names code and data together |
| pipekit `DVCDatasetVersioning` | tracks a dataset's content hash through the DVC command line (add, pull, hash); the snapshot-aware dataset of the recipe registries design is its Icechunk counterpart |
| `pipekit_ops.hashing.pipeline_hash` | SHA-256 over an operator graph's state and its weights: the id of a recipe |
| pipekit model registries | content-addressed entries under `<hash>/`, with tags as one-line files; written as separate objects, so not yet all-or-nothing |
| `TrainingDataset.content_hash` | a hash of the dataset's configuration; it does not change when the data behind the same path does |
| Design pages | Icechunk snapshots for collections ([Level 2 collections](../design/l2_collections.md), A, B); a transactional registry, recipe stamps and snapshot-aware datasets ([recipe registries](../design/recipe_registries.md), G–J) |

(bg-versions-identity-where-this-goes-next)=
## Where this goes next

| Idea here | Shows up as |
|---|---|
| Snapshot id names a state | `IcechunkGeoCatalog.open(ref=…)` pins rows and chunks together ([Level 2 collections](../design/l2_collections.md), A) |
| Commit = one pointer move | `CatalogTransaction` (Level 2 collections, B); `IcechunkModelRegistry` (recipe registries, H) |
| Ids on the product | `RecipeStamp` (recipe registries, G), stored in the [product catalog](../design/product_catalog.md) record |
| Config hash is not data identity | `SnapshotDataset` folds the snapshot id into the hash (recipe registries, J) |

:::{admonition} Sources and status
:class: dropdown
Sources: the [Icechunk](https://icechunk.io/) documentation and behaviour observed in icechunk 2.3.1 with zarr 3.4.2; the git and DVC documentation, as I know them and not re-checked online for this page; pipekit at `9e86a56`; geostack at `343d60e`. The DVC section was run with DVC 3.67.1 and a local folder as its remote; Google Drive itself was not used. Measurements: a synthetic 5 490 × 5 490 uint16 band in a local-disk Icechunk repository, one machine. Random pixel values compress poorly, so the stored megabytes overstate a real band; the chunk counts do not depend on that. Every number and listing on the page comes from `notebooks/background/versions.py`; its recorded output is `docs/images/background_versions/` (results.json and dvc_icechunk.json).
:::

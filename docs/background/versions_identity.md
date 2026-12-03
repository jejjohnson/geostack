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

:::{figure} ../images/background/versions_identity/fig01.svg
:label: fig-bg-versions-identity-1
:alt: SHA-256 turns the 60 MB band into a 64-digit fingerprint; changing one pixel by one changes 63 of the 64 digits.

Measured on a synthetic band of the running example's size. Same bytes always give the same hash; different bytes give a different one, for every practical purpose. A hash is a name the content gives itself.
:::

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

:::{figure} ../images/background/versions_identity/fig02.svg
:label: fig-bg-versions-identity-2
:alt: Two versions of a band cut into 121 chunks; only the four chunks under the site window differ, so the store holds 125 chunks rather than 242.

Measured in an Icechunk repository: the first commit wrote 121 chunk objects, the second added 4 (1.8 MB on top of 51.6 MB). A new version costs what changed, not a copy.
:::

:::{figure} ../images/background/versions_identity/fig03.svg
:label: fig-bg-versions-identity-3
:alt: Two snapshots, each a list from chunk key to stored chunk; they share 117 chunks and differ in four, and the old four are still stored.

Nothing is edited in place. A change writes new chunks and a new list that points at them and at everything unchanged. Each list gets an id; that id names the whole state of the data.
:::

The rule that makes this work is **immutability**: a stored piece is never changed after it is written. Old versions cannot break, because nothing they point to is ever touched. The cost is that deleted data lingers until a clean-up (expiry and garbage collection) removes pieces no snapshot points to any more.

(bg-versions-identity-history)=
## History: branches and tags

:::{figure} ../images/background/versions_identity/fig04.svg
:label: fig-bg-versions-identity-4
:alt: Four snapshots in a chain, each with an id and a message; tag v1 is fixed on the second snapshot and branch main points at the latest.

The actual history from the test repository. Reading tag `v1` returns the pixel as 3449; reading `main` returns 3450. Both are available at once, which is what “time travel” means.
:::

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

:::{figure} ../images/background/versions_identity/fig05.svg
:label: fig-bg-versions-identity-5
:alt: A commit in three steps: write new chunks, write the new snapshot, then move the branch pointer with a conditional write; only the last step is visible.

Both behaviours were checked on the test repository: discarding a session left `main` where it was, and the second of two concurrent writers got a `ConflictError`. Step 3 is the conditional PUT from the object storage page.
:::

This is the same promise a database transaction makes ([databases and catalogs](#bg-databases-catalogs)), built from the only safe multi-object pattern a bucket offers ([object storage](#bg-object-storage)). It is what lets a catalog row and the chunks it describes appear together, or not at all.

(bg-versions-identity-provenance)=
## Provenance: ids on the product

:::{figure} ../images/background/versions_identity/fig06.svg
:label: fig-bg-versions-identity-6
:alt: Four inputs identify a product: the data snapshot id, the pipeline hash, the lock-file hash and the settings; the product is stamped with all four.

Versioning the data is half the answer. A product is reproducible when every input has an id and the product records them. Same four ids in, same product out, provided the code is deterministic (seeded).
:::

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

:::{figure} ../images/background/versions_identity/fig07.svg
:label: fig-bg-versions-identity-7
:alt: A git commit holds dvc.lock and the .dvc files, which record a content hash for each ordinary file in the DVC remote and a snapshot pointer for the array in the Icechunk repository.

DVC keeps the pipeline and the ordinary files; Icechunk keeps the array. The join is a pointer file a few lines long: to DVC it is one more output, and inside it is the snapshot id.
:::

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

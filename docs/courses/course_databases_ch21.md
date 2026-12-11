---
title: "Array stores: the reprocessing a reader caught halfway"
subtitle: "GeoStack · Databases · chapter 21, built · 11 December 2026"
short_title: "21 · Array stores, built"
description: "The twenty-second chapter of the databases course, built. It starts from a dashboard that read a reprocessed July while it was being written, with the north of Spain 0.8 °C warmer and the south unchanged; and it teaches array stores on the archive's grids: Zarr chunks and metadata, why plain Zarr on object storage has no transactions, Icechunk sessions, commits, tags and time travel, conflicts between writers, expiry and garbage collection, and virtual references to provider files with VirtualiZarr. It also absorbs the plume watch's versioned arrays. Every step runs with xarray, Zarr 3, Icechunk 2.4 and VirtualiZarr 2.8 on an illustrative ERA5-Land-like cube."
label: "course-databases-ch21-built"
date: "2026-12-11"
keywords: ["databases", "Zarr", "Icechunk", "VirtualiZarr", "array stores", "commits", "time travel", "virtual references", "xarray"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The twenty-second chapter of the [databases](#course-databases) course, built.
It takes the card for [array stores](#course-databases-ch21) and works through it on the archive's ERA5-Land-like Tmax cube, starting from a reader that caught a reprocessing half written.
Along the way we write the cube as Zarr chunks, catch plain Zarr mid-update, commit monthly updates to an Icechunk repository and travel back to a tag, make two writers conflict, expire old snapshots, and index provider NetCDF files as one store without copying them.
It also absorbs the plume watch's dropdown on versioned arrays.

+++

:::{important} TL;DR
- A Zarr store is an array cut into chunks, one object per chunk, plus metadata saying how they fit; our 2022 cube (365 × 78 × 127) was 48 chunks.
- Plain Zarr writes chunk by chunk: a reader arriving while July was being reprocessed (+0.8 °C) saw the north changed by +0.80 and the south by +0.00, a July that never existed.
- Icechunk adds commits: inside a session the writer saw +0.80, a reader on `main` saw +0.00 until the commit, then +0.80; a tag set before the reprocessing still read +0.00.
- Two writers on the same chunks: the second commit failed with `ConflictError` and rebase reported a `ChunkDoubleUpdate` on 8 chunks; writers on different months rebased and committed.
- Virtual references indexed 12 monthly NetCDF files (14.6 MB) in an 11 kB repository; when the provider rewrote July in place, reading the old snapshot failed loudly because the file's checksum had changed.
:::

(course-databases-ch21-built-problem)=
## The problem: July, half reprocessed

The archive keeps an ERA5-Land-like daily Tmax cube for Spain in Zarr on object storage, and a dashboard reads it for the heatwave maps.
In October the provider reprocessed July 2022 (a bias correction that raised it by 0.8 °C), and the pipeline rewrote July in place.
For about a minute the dashboard's map showed northern Spain with the new values and southern Spain with the old ones, and a forecaster who happened to load it then asked why the July anomaly had a seam along 40° N.
A week later a paper's reviewer asked for the figure "as it was before the reprocessing", and nobody could produce it.

The card says a Zarr store is a datacube cut into chunks, and that Icechunk adds a ledger in which each change is a commit, readers see a whole version or nothing, and old versions stay readable.
So the question for this chapter is how we change an array on object storage so that readers never see half a change, and how we name a version so it can be read again.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 3 (*Grids*) ([](#tbl-course-databases-stages)).
It builds on [chapter 17](#course-databases-ch17-built) for transactions and [chapter 20](#course-databases-ch20-built) for objects and conditional writes, and the chunking choices come from [data-structures chapter 19](#course-data-structures-ch19).
The cube is illustrative (0.1° over mainland Spain, daily for 2022), the stores live on the local disk, which Icechunk treats as it treats a bucket, and every number below comes from running the steps with xarray, Zarr 3.4, Icechunk 2.4 and VirtualiZarr 2.8.

(course-databases-ch21-built-zarr)=
## Zarr: chunks and metadata

A **Zarr** store holds each array as a grid of **chunks**, each compressed and written as its own object (a key such as `tmax/c/5/0/1`), and a small `zarr.json` per array and group with the shape, chunk shape, data type, codecs and attributes.
Our cube of 365 days × 78 × 127 cells, chunked as 31 days × 39 × 64 cells, made 48 chunks, and the whole store was 56 files on disk.
A reader opens the metadata, works out which chunks a selection touches, and fetches only those, which is the range-request idea of [chapter 20](#course-databases-ch20-built) with each chunk as its own object.

What plain Zarr does not have is a transaction.
Writing a region rewrites the chunks it touches one object at a time, and a reader between two of those writes sees some new chunks and some old ones.
We reproduced the forecaster's seam: the writer had rewritten July's northern chunks (+0.8 °C) when a reader opened the store, and the reader saw the north changed by +0.80 °C and the south by +0.00, a July mean of +0.40 that had never existed and never would.
Two writers on plain Zarr with no coordination are worse, since nothing stops one from overwriting the other's chunks.

(course-databases-ch21-built-icechunk)=
## Icechunk: sessions, commits and time travel

**Icechunk** turns a Zarr store into a repository.
Chunks are written as new, immutable objects; a **manifest** lists which chunk object holds each chunk coordinate; a **snapshot** points at the manifests and metadata of one version; and a **branch** such as `main` is a small pointer to a snapshot, moved by a conditional write ([chapter 20](#course-databases-ch20-built-atomic)).
A writer works in a **session**. Its `commit` writes the new snapshot and moves the branch in one atomic step, so readers see the old version or the new one, never a mixture.

We loaded 2022 one month at a time, one commit per monthly update, which left 13 snapshots on `main` (including the empty one the repository starts with), and tagged the December snapshot `v2022-as-released`.
Then we reprocessed July in a session:

```python
# Shapes: tmax (time = 365, lat = 78, lon = 127); July = days 181–211

# write July + 0.8 °C into a session; nothing is visible until commit
session = repo.writable_session("main")
july_fixed.to_zarr(
    session.store,
    region={"time": slice(181, 212), "lat": slice(None), "lon": slice(None)},
)
# one atomic step: new snapshot, branch moved   [snapshot id]
snapshot = session.commit("reprocess July 2022 (+0.8 °C)")
```

Inside the session the writer read July at +0.80 °C, while a reader opening `main` at the same moment read +0.00, and after the commit `main` read +0.80 everywhere.
Opening the tag `v2022-as-released` (or the snapshot id it points at) read +0.00, which is the reviewer's figure, reproducible for as long as the tag exists ([the figure below](#fig-course-databases-ch21-built-commits)).
This is [chapter 18](#course-databases-ch18-built)'s versioning, done for arrays: a path plus a snapshot id names bytes that never change.

(fig-course-databases-ch21-built-commits)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch21/commits-light.svg
:class: gs-only-light
:alt: Two timelines of the same July reprocessing. Above, plain Zarr: the writer rewrites the northern chunks, then the southern ones, and a reader arriving in between sees the north at +0.8 degrees and the south at 0, a seam along 40 degrees north. Below, Icechunk: twelve monthly commits on main, a tag v2022-as-released on the December snapshot, a session that writes July and commits it as one new snapshot; readers on main see 0 until the commit and +0.8 after, and the tag still reads 0.
```

```{image} ../images/course_databases_ch21/commits-dark.svg
:class: gs-only-dark
:alt: Two timelines of the same July reprocessing. Above, plain Zarr: the writer rewrites the northern chunks, then the southern ones, and a reader arriving in between sees the north at +0.8 degrees and the south at 0, a seam along 40 degrees north. Below, Icechunk: twelve monthly commits on main, a tag v2022-as-released on the December snapshot, a session that writes July and commits it as one new snapshot; readers on main see 0 until the commit and +0.8 after, and the tag still reads 0.
```
:::

:::{div}
:class: gs-figcap
The same reprocessing on plain Zarr and on Icechunk. Plain Zarr changes chunk by chunk, in place; Icechunk writes new chunks, then moves one pointer, so a version is all or nothing and older versions stay readable by tag or snapshot id.
:::
::::

(course-databases-ch21-built-conflicts)=
## Two writers

Two sessions started from the same snapshot of `main` both rewrote July with different corrections.
The first committed; the second's commit failed with `ConflictError`, because `main` had moved since its session began, and asking it to rebase onto the new `main` failed with a `ChunkDoubleUpdate` conflict on `/tmax`, listing the 8 chunks both had written.
That is the behaviour we want: a second writer that would silently overwrite the first is refused, and a person decides.

July touched 8 chunks, not 4, because 31-day chunks start on day 0 and July starts on day 181, so it straddles two time chunks, and rewriting it rewrote parts of June and August too.
Chunks aligned with the unit of update (monthly chunks for monthly updates, or one chunk per day) keep a correction to the chunks it means to change.

Two sessions writing different months, January and December, behaved differently.
The second commit again failed with `ConflictError` (`main` had moved), and a rebase found no overlapping chunks, replayed the change on top of the new `main`, and committed, so both updates landed.

(course-databases-ch21-built-expiry)=
## History costs storage

Every snapshot keeps the chunks it references alive. So a repository that rewrites arrays grows with its history.
After the monthly loads, the reprocessing and the writer experiments, our repository held 17 snapshots in 29.6 MB.
We expired every snapshot older than the moment we ran it and collected garbage: 14 snapshots were expired, the collector deleted 56 chunks, 49 manifests and 12.7 MB, and the repository fell to 16.9 MB.
The tag `v2022-as-released` survived, since tagged snapshots are never expired, and still read July at +0.00, so a rule for what to keep (tags for anything cited, a window for everything else) is what makes expiry safe.

(course-databases-ch21-built-virtual)=
## Virtual references: an index over files you do not copy

Providers publish NetCDF, HDF5 and GRIB files, and copying an archive into Zarr doubles its storage and its maintenance.
**Virtual references** (VirtualiZarr, Kerchunk) instead record, for each chunk of a logical array, which file and which byte range hold it, so a set of files can be read as one store.
We wrote 2022 as 12 monthly NetCDF files, indexed them with VirtualiZarr's HDF5 parser, concatenated the 12 virtual datasets along time and wrote the references into an Icechunk repository:

```python
# Shapes: 12 files of (days_in_month, 78, 127) → one virtual (365, 78, 127)

# chunk references: (file, offset, length) per chunk, no data copied
vds = xr.concat(
    [
        open_virtual_dataset(f"file://{p}", parser=HDFParser(), registry=registry)
        for p in files
    ],
    dim="time",
    coords="minimal",
    compat="override",
)
vds.vz.to_icechunk(session.store, last_updated_at=now)
session.commit("virtual references to 12 monthly NetCDF files")
```

The 14.6 MB of NetCDF became an 11 kB repository of references and metadata. Reading July through it returned exactly the values in the July file.
The references tie the store to the files' layout, though.
Our first attempt failed at the concatenation, because each file was chunked by its month (28, 30 or 31 days) and Zarr needs every chunk along an axis to be the same length (`Cannot concatenate arrays with inconsistent chunk shapes: (28, 39, 64) vs (31, 39, 64)`); with the files chunked one day at a time it worked.

They also tie the store to the files' location and content.
After the commit, we rewrote the July file in place with +0.8 °C, as a provider reprocessing would, and read the same snapshot again: Icechunk refused with `the checksum of the object owning the virtual chunk has changed`, because the references had been written with `last_updated_at`.
That is a loud failure where the alternative is a snapshot whose bytes changed under it.

(course-databases-ch21-built-plume)=
## The plume watch: one snapshot per scene

The plume watch ([](#course-databases-plume-watch)) stores satellite scenes and detection evidence as arrays, and its rule is that an array is named by a snapshot, not a path.
A library that lends out a book and later swaps its pages has broken every citation to it, and a Zarr path that is rewritten does the same to every record that pointed at it.
So the plume watch commits **once per scene**: loading a scene writes its L1B radiance (as virtual references to the provider's file) in one session and commits it, and a scene that fails before its commit leaves nothing half written.
Downstream steps hand each other **snapshot ids**, never paths, so a detector reads exactly the bytes the loader committed even if another scene has been committed since, and every product row in the records database stores the snapshot id of its evidence.

Evidence behind a notification (the enhancement ΔX, its p-value, the masks) is **materialised** as real chunks in a products repository, since if it stayed virtual a provider's reprocessing would change it under the notification; source radiance can stay virtual, with Icechunk's modification check on so that a changed file fails loudly, as it did above.
The alternatives are a new path per version (full copies, and no atomicity across arrays), DVC over a Zarr store (it hashes thousands of chunk files, slowly) or lakeFS over the bucket (a service to run, and versions whole files, not chunks); Icechunk is chunk-level, atomic and native to Zarr, and costs a library and a schedule for expiring snapshots.
The plume watch's pitfall is committing once per day instead of once per scene: one failed scene then forces a choice between losing the day's other scenes and committing a partial day, and every record from that day points at a snapshot mixing good and bad scenes.

(course-databases-ch21-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: two writes and a reader on plain Zarr with no coordination, which showed a July that never existed.

The second is chunk shapes that fight the access pattern or the update pattern: 31-day chunks made a July correction rewrite 8 chunks, and month-length chunks in the source files stopped VirtualiZarr from concatenating them at all.

The third is virtual references to files that later move or change, which Icechunk catches by checksum only if the references were written with a modification time.

The last is snapshots never expired, which keep every rewritten chunk alive; ours held 12.7 MB of history that expiry and garbage collection removed.

(course-databases-ch21-built-tradeoffs)=
## Choosing an array store

Plain Zarr is simple and readers can catch an update half written; Icechunk adds atomic commits and history at the price of a manifest layer and a library; virtual references avoid copying and tie you to the original files' layout and location.
For the archive's cubes I use Icechunk, one commit per monthly update, chunks of one month in time so an update touches only its own chunks, tags for every version a paper or report cites, and expiry of untagged snapshots after a year.
Provider archives we only read stay virtual, with modification checks on.

(course-databases-ch21-built-exercises)=
## Exercises

::::{exercise} Aligning chunks with updates
:label: ex-course-databases-ch21-built-align
The cube receives one month per update and is read mostly as "one month over a region". Propose a chunk shape and say what it changes in the July conflict above.
::::

::::{solution} ex-course-databases-ch21-built-align
:class: dropdown
One chunk per calendar month in time needs variable-length chunks, which Zarr v3 does not have yet, so use one day (or seven days) in time with larger spatial chunks, e.g. (1, 78, 127) or (7, 39, 64). A July correction then rewrites only July's chunks, never June's or August's, and two writers correcting different months never share a chunk, so they rebase cleanly. The reads of a month over a region fetch more, smaller chunks, so check the request count against the window as in [chapter 20](#course-databases-ch20-built-range). This was not run.
::::

::::{exercise} Pinning a training set
:label: ex-course-databases-ch21-built-pin
A model is trained on the cube. What should its run record store so that the training data can be read again exactly in two years?
::::

::::{solution} ex-course-databases-ch21-built-pin
:class: dropdown
The repository location and the snapshot id the data loader read (or a tag created for the run), not the branch name: `main` moves, a snapshot id does not. The expiry policy must keep that snapshot (tag it), and if the cube holds virtual references, the source files must stay where they are and unchanged, or the read will fail as it did in the build. This was not run.
::::

::::{exercise} 2,000 commits a month
:label: ex-course-databases-ch21-built-expire
The plume watch's products repository grows by about 2,000 commits a month. What does keeping all of them cost, which ones must never be expired, and how would you find them?
::::

::::{solution} ex-course-databases-ch21-built-expire
:class: dropdown
Each snapshot keeps the chunks it references alive, so storage grows with every rewritten array and listing history slows. Snapshots that any record points at (a product row, a notification's evidence) must never be expired, and the records database knows them all because every product stores its snapshot id. Expire the rest on a schedule: a query over the records gives the keep-list (tag those snapshots, or pass them to the expiry), and Icechunk's expiry and garbage collection remove the others, as the build's did to 14 untagged snapshots.
::::

(course-databases-ch21-built-gave)=
## What the chapter gave back

The archive's cube now lives in an Icechunk repository with one commit per update, readers never see half a reprocessing, the version a paper cites is a tag that survives expiry, writers who collide are refused instead of silently overwritten, and provider files are indexed virtually with checks that fail loudly when a file changes.
[Chapter 22](#course-databases-ch22-built) does the same for tables, and [chapter 23](#course-databases-ch23-built) catalogues both so they can be found.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch21)) and its plume-watch dropdown "Versioned arrays", which this page absorbs. The format is [](#design-built-chapters).
Every code block in the chapter's body ran with xarray, Zarr 3.4, Icechunk 2.4 and VirtualiZarr 2.8 on illustrative data (an ERA5-Land-like daily Tmax cube for 2022 at 0.1° over mainland Spain, and the same year as 12 monthly NetCDF files), with repositories on local disk. The figure is drawn by `docs/images/course_databases_ch21/make_svgs.py` from the build's results. The exercise solutions were not run unless they say so.
:::

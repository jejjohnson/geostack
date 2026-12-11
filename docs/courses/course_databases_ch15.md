---
title: "Indexes in practice: 194 ms, 0.6 ms, and the index nobody used"
subtitle: "GeoStack · Databases · chapter 15, built · 11 December 2026"
short_title: "15 · Indexes, built"
description: "The sixteenth chapter of the databases course, built. It starts from a PostgreSQL archive where one station's summer took 194 ms because every query read the whole table, and a well-meant index on every column that slowed loading sevenfold; and it teaches indexes on the station archive: B-trees and column order, covering and partial indexes, BRIN on data ordered by time, GiST for points and nearest neighbours, low-selectivity queries that ignore indexes, and the cost of every index on writes. Every step runs on PostgreSQL 16 with illustrative readings and fire hotspots."
label: "course-databases-ch15-built"
date: "2026-12-11"
keywords: ["databases", "indexes", "B-tree", "BRIN", "GiST", "partial index", "covering index", "PostgreSQL"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The sixteenth chapter of the [databases](#course-databases) course, built.
It takes the card for [indexes in practice](#course-databases-ch15) and works through it on the Spanish station archive in PostgreSQL, starting from queries that each read the whole table.
Along the way we build a B-tree and see why its column order matters, cover a query from the index alone, index only the rows that matter, summarise a time-ordered table with a 33 kB BRIN index, find fire hotspots with GiST, and count what each index costs on every insert.

+++

:::{important} TL;DR
- Without an index, one station's summer and one week of all stations each read the whole 440 MB table: 194 ms and 193 ms.
- A B-tree on `(station_id, date)` answered the station query in 0.63 ms; the same columns in the other order, `(date, station_id)`, took 14 ms; adding `INCLUDE (tmax)` answered it from the index alone in 0.14 ms, reading 8 pages.
- A BRIN index of 33 kB on `date` answered the week in 2.6 ms, because the table arrives in date order; on a shuffled copy the planner ignored it and read everything (194 ms). A B-tree on `date` was faster (0.70 ms) and 77 MB.
- A partial index on the 9,965 suspect rows (221 kB) found 2024's in 0.07 ms; a B-tree on `tmax` was ignored for `tmax > 20`, which matches half the table.
- GiST on 2 million hotspot points answered a box in 2.2 ms and three nearest neighbours in 0.04 ms, against 53 ms and 173 ms without it.
- Each B-tree slowed loading 200,000 rows: 88 ms with none, 610 ms with three.
:::

(course-databases-ch15-built-problem)=
## The problem: every query reads everything

The archive's PostgreSQL table had grown to 9,935,200 daily readings (800 stations, 1991 to 2024, 440 MB), and it had no indexes beyond what nobody remembered.
The verification dashboard's two commonest queries, one station's record since June and every station's readings for one week, each took about 190 ms, and with a few users clicking they queued.
A well-meaning colleague added a B-tree on every column and the dashboard sped up, but the nightly load slowed down sevenfold, and some of the new indexes, a later check showed, had never been used.
So the team asked which indexes the archive actually needs, and how to tell.

The card says an index is a second, smaller copy of the data, sorted so that a question can jump straight to its answer, and that every index speeds some reads and slows every write.
So the question for this chapter is which kind of index fits which question, and what each one costs.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 2 (*Records*) ([](#tbl-course-databases-stages)).
It builds on [chapter 14](#course-databases-ch14-built) for pages and on [chapter 11](#course-databases-ch11-built) for reading plans; [chapter 12](#course-databases-ch12-built) used a spatial index without building one.
The readings and the hotspots are illustrative, the table is loaded day by day as a feed would write it, and every number below comes from `EXPLAIN (ANALYZE, BUFFERS)` on PostgreSQL 16, best of three runs.
PostGIS was not available in the build environment, so the spatial index is PostgreSQL's built-in GiST on its `point` type, which is the same index PostGIS builds on geometries.

(course-databases-ch15-built-btree)=
## The B-tree and its column order

A **B+-tree** keeps the index's keys sorted in pages arranged as a shallow tree: the root splits the key range coarsely, each level below more finely, and the leaves hold every key with a pointer to its row, linked left to right so a range is a walk along them.
Finding a key is a descent of three or four pages for millions of rows, and finding a range is that descent plus a walk.
Without one, PostgreSQL answered "S417 since 1 June 2022" with a parallel sequential scan of every page (53,728 of them) in 194 ms.

```python
# Shapes: N = 9,935,200 readings; 440 MB of heap pages

# B-tree on the composite key (station_id, date)   [–]
pg.execute("CREATE INDEX tmax_sd ON tmax (station_id, date)")
# σ_{station = S417 ∧ date ≥ 2022-06-01}(tmax), then the mean   [°C]
pg.execute(
    "EXPLAIN (ANALYZE, BUFFERS) SELECT avg(tmax) FROM tmax "
    "WHERE station_id = 'S417' AND date >= '2022-06-01'"
)
```

With the index the query became a bitmap heap scan touching 952 pages, in 0.63 ms, three hundred times faster.
The index was 313 MB, which is most of the size of the table it indexes, so this is not a free copy.
A **composite** index sorts by its first column, then by the second within it, so it serves questions that fix the leading column: `(station_id, date)` holds each station's record as one contiguous range of leaves.
We dropped it and built `(date, station_id)` instead, and the same query took 14 ms, reading 3,843 pages, because one station's readings are now scattered across every date's run of leaves; the planner still used the index, scanning it for each date and filtering by station.
The week-long query, which fixes only `date`, could not use `(station_id, date)` at all and stayed at 190 ms.

A **covering** index carries extra columns in its leaves (`INCLUDE (tmax)`), so a query that needs only those columns never visits the table.
With `(station_id, date) INCLUDE (tmax)` the station query became an index-only scan reading 8 pages, in 0.14 ms.
It works as long as the table's visibility map is current, which `VACUUM` maintains, so a covering index on a table that is written all day may still visit the heap.

(course-databases-ch15-built-brin)=
## BRIN: an index for data that arrives in order

A feed writes the archive day by day, so the table's physical order follows `date` almost exactly (PostgreSQL's statistics gave a correlation of 1.0).
A **BRIN** (block range index) stores, for each range of 128 table pages, only the minimum and maximum of the column, which is the zone map of a column store ([chapter 14](#course-databases-ch14-built-rowgroups)) kept for a row store.
A query for one week checks those summaries, reads only the block ranges that can hold the week, and rechecks the rows.

The BRIN index on `date` was 33 kB, more than two thousand times smaller than a B-tree on the same column (77 MB), and it answered the week in 2.6 ms against the B-tree's 0.70 ms and 193 ms with no index ([the figure below](#fig-course-databases-ch15-built-indexes)).
For an append-only archive queried by time ranges, I would take the BRIN index and its 33 kB over the B-tree, since the range queries that matter are a few milliseconds either way and the BRIN index costs almost nothing to maintain.

BRIN is only as good as the table's order.
We copied the table in random order (correlation 0.0007) and built the same BRIN index: every block range now held dates from all 34 years, the summaries excluded nothing, and the planner ignored the index and read the whole table in 194 ms.

(fig-course-databases-ch15-built-indexes)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch15/indexes-light.svg
:class: gs-only-light
:alt: Query times on a logarithmic axis from 0.01 to 1,000 milliseconds for six questions on the archive, each without and with an index, labelled with the index size. One station since June, 194 ms with no index, 0.63 ms with a B-tree of 313 MB, 14 ms with the columns in the other order, 0.14 ms with a covering index. One week of all stations, 193 ms with no index, 2.6 ms with BRIN of 33 kB, 0.70 ms with a B-tree on date of 77 MB, 194 ms with BRIN on a shuffled copy. Suspect rows of 2024, 18 ms without, 0.07 ms with a partial index of 221 kB. Hotspots in a box, 53 ms and 2.2 ms with GiST; three nearest hotspots, 173 ms and 0.04 ms.
```

```{image} ../images/course_databases_ch15/indexes-dark.svg
:class: gs-only-dark
:alt: Query times on a logarithmic axis from 0.01 to 1,000 milliseconds for six questions on the archive, each without and with an index, labelled with the index size. One station since June, 194 ms with no index, 0.63 ms with a B-tree of 313 MB, 14 ms with the columns in the other order, 0.14 ms with a covering index. One week of all stations, 193 ms with no index, 2.6 ms with BRIN of 33 kB, 0.70 ms with a B-tree on date of 77 MB, 194 ms with BRIN on a shuffled copy. Suspect rows of 2024, 18 ms without, 0.07 ms with a partial index of 221 kB. Hotspots in a box, 53 ms and 2.2 ms with GiST; three nearest hotspots, 173 ms and 0.04 ms.
```
:::

:::{div}
:class: gs-figcap
Each question with no index and with the indexes the build tried, on a log scale, with each index's size. The right index buys two to three orders of magnitude; the wrong one, or the right one on unordered data, buys nothing.
:::
::::

(course-databases-ch15-built-partial)=
## Partial indexes, and queries that ignore indexes

Quality control flags about one reading in a thousand as suspect (9,965 rows), and reviewers ask for the latest year's (2024).
A **partial** index covers only the rows its `WHERE` clause admits, so `CREATE INDEX ON tmax (date) WHERE flag = 'suspect'` indexes 9,965 rows instead of ten million: it was 221 kB and answered the reviewers' query in 0.07 ms, against 18 ms through the BRIN index and a filter.
The planner uses it only when the query's condition implies the index's, so the query must say `flag = 'suspect'` in so many words.

The opposite case is a query that matches much of the table.
We built a B-tree on `tmax` and asked how many readings were above 20 °C, about half of them; the planner chose a sequential scan anyway (377 ms), correctly, because fetching half the rows one index entry at a time would read every page in random order instead of once in sequence.
An index pays for **selective** predicates, the ones that keep a small fraction of the rows, and a B-tree on a column that is only ever filtered loosely is pure cost.

(course-databases-ch15-built-gist)=
## GiST: indexes for space

A B-tree needs a total order, and points in the plane have none, so spatial data uses a **GiST** index, PostgreSQL's framework for search trees over other types, which for points and geometries is an R-tree: each node holds a bounding box of everything beneath it.
We made 2 million fire hotspots over Spain's box (a `point` per detection) and asked two questions of them:

```python
# Shapes: N_h = 2,000,000 hotspots; 104 MB table

# R-tree over bounding boxes   [–]
pg.execute("CREATE INDEX hs_gist ON hotspot USING gist (p)")
# σ_{p ∈ box(Sevilla)}(hotspot)   [count]
pg.execute(
    "SELECT count(*) FROM hotspot WHERE p <@ box(point(-6.1, 37.2), point(-5.7, 37.6))"
)
# the three p nearest Sevilla: ORDER BY ‖p − q‖ LIMIT 3   [ids]
pg.execute("SELECT id FROM hotspot ORDER BY p <-> point(-5.98, 37.39) LIMIT 3")
```

The box query took 53 ms without the index and 2.2 ms with it; the three nearest hotspots took 173 ms without (a full scan and a sort) and 0.04 ms with it, reading 8 pages, because GiST walks its tree in order of distance and stops after three.
The index was 133 MB on a 104 MB table, larger than the data, which is typical of R-trees on points.
(Distances between `point`s are in the units of the coordinates, degrees here, which is fine for ranking a few nearby hotspots and wrong for anything measured, as [chapter 12](#course-databases-ch12-built) showed; PostGIS geography avoids it.)

(course-databases-ch15-built-cost)=
## What every index costs

Every index is updated on every insert, so its cost is paid on the write path whether a query ever uses it or not.
We loaded the same 200,000 rows into an empty table with no index, one, two and three B-trees: 88 ms, 277 ms, 380 ms and 610 ms, so three indexes made the load seven times slower.
They also cost space (the B-trees here were 77 MB to 313 MB each, on a 440 MB table) and vacuum time.

PostgreSQL counts how often each index is used in `pg_stat_user_indexes.idx_scan`, and an index whose count stays at zero over a few weeks of normal traffic is a candidate to drop.
For a large one-off load, dropping the indexes, loading, and rebuilding them afterwards is usually faster than loading through them.

(course-databases-ch15-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem's second half: an index on every column, which slowed loading sevenfold and included indexes, such as the B-tree on `tmax`, that the planner rightly never used.

The second is BRIN on data that is not ordered by its key, which on the shuffled copy saved nothing; a table reorganised, partitioned or bulk-loaded out of order loses its correlation, and `pg_stats.correlation` shows it.

The third is a composite index in the wrong order, `(date, station_id)` for station queries, twenty times slower than `(station_id, date)` and silently so, since the plan still says "Index Scan".

(course-databases-ch15-built-tradeoffs)=
## Choosing indexes

Indexes cost space and slow inserts, and low-selectivity predicates ignore them; column stores lean on sorted data and zone maps more than on B-trees, which is why DuckDB and Parquet needed none in [chapter 14](#course-databases-ch14-built).
For the archive's PostgreSQL table we keep three: a B-tree on `(station_id, date)` that includes `tmax`, a BRIN index on `date`, and a partial index on suspect readings, and a GiST index on the station and hotspot locations.
Anything else has to show up in `idx_scan` to stay.
Vector indexes for embedding search (HNSW, IVF) are the same bargain for similarity: an approximate structure that answers "nearest" fast and costs memory and build time.

(course-databases-ch15-built-exercises)=
## Exercises

::::{exercise} One index or two
:label: ex-course-databases-ch15-built-two
The dashboard asks for one station's record by date range and for all stations on one date. Can one B-tree serve both well?
::::

::::{solution} ex-course-databases-ch15-built-two
:class: dropdown
Not well. `(station_id, date)` serves the first as one contiguous range and the second not at all; `(date, station_id)` serves the second as one range and the first twenty times slower, as the build measured. Keep `(station_id, date)` for the station record and let the BRIN index on `date` (33 kB) serve the one-date question, which on a date-ordered table costs a couple of milliseconds. This was not run as a pair, though each half was.
::::

::::{exercise} Read the plan
:label: ex-course-databases-ch15-built-plan
A query `WHERE station_id = 'S417' AND date::text LIKE '2022-07%'` is slow despite the `(station_id, date)` index. What does the plan show, and what is the fix?
::::

::::{solution} ex-course-databases-ch15-built-plan
:class: dropdown
The plan uses the index for `station_id = 'S417'` only, reading the station's whole 34-year range, and filters the cast dates row by row, since the index is on `date`, not on `date::text` ([chapter 11](#course-databases-ch11-built)'s function on an indexed column). Write the date condition as a range on the bare column, `date >= '2022-07-01' AND date < '2022-08-01'`, and the index serves both conditions. This was not run.
::::

::::{exercise} BRIN after a backfill
:label: ex-course-databases-ch15-built-backfill
A historical backfill appends 1955 to 1990 to the end of the table. What happens to the BRIN index on `date`, and what would you do?
::::

::::{solution} ex-course-databases-ch15-built-backfill
:class: dropdown
The new block ranges hold old dates, so the table is now two sorted runs; the BRIN summaries stay tight within each run and a date query reads ranges from the right run only, so it still works, though `pg_stats.correlation` drops. Interleaved or random backfills would ruin it. If the table is later rewritten (`CLUSTER` on a date index, or a partitioned table by decade), the order and the index are restored. Run `SELECT brin_summarize_new_values('tmax_brin')` or rely on autosummarize so the new ranges are summarised. This was not run.
::::

(course-databases-ch15-built-gave)=
## What the chapter gave back

The archive's table now has a covering B-tree for station records, a BRIN index for time ranges, a partial index for suspect readings and GiST on locations, the dashboard's queries take under a millisecond to a few, and the nightly load pays for four indexes instead of one per column.
[Chapter 12](#course-databases-ch12-built) uses the spatial index for joins, and [chapter 14](#course-databases-ch14-built) explains why the column-store copy needs none of them.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch15)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with PostgreSQL 16.15 on illustrative data (800 made-up stations, daily from 1991 to 2024, loaded in date order; 2,000,000 made-up hotspots uniform over Spain's box). Timings are the best of three `EXPLAIN (ANALYZE, BUFFERS)` runs on one machine and vary between runs; the plans, page counts and index sizes do not. PostGIS was not installed, so the spatial index is GiST on PostgreSQL's `point` type. The figure is drawn by `docs/images/course_databases_ch15/make_svgs.py` from the build's timings. The exercise solutions were not run unless they say so.
:::

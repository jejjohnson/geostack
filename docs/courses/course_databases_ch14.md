---
title: "Storage engines: the summary that read 726 MB for two columns"
subtitle: "GeoStack · Databases · chapter 14, built · 11 December 2026"
short_title: "14 · Storage engines, built"
description: "The fifteenth chapter of the databases course, built. It starts from a decade-mean summary that took 4.4 s on a SQLite file and 58 ms on DuckDB, on the same 20 million rows; and it teaches storage engines on the station archive: pages, row and column layouts, per-column compression, Parquet row groups and their statistics, the write-ahead log and crash recovery, and one writer per embedded file. Every step runs with SQLite, DuckDB and pyarrow on illustrative stations."
label: "course-databases-ch14-built"
date: "2026-12-11"
keywords: ["databases", "storage engines", "row store", "column store", "compression", "Parquet", "row groups", "write-ahead log", "SQLite", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The fifteenth chapter of the [databases](#course-databases) course, built.
It takes the card for [storage engines](#course-databases-ch14) and works through it on the Spanish station archive, starting from a summary that was seventy-five times faster in one embedded database than in another.
Along the way we lay the same 20 million rows out by row and by column, see what each layout reads and how much it compresses, skip Parquet row groups by their statistics, kill a writer halfway through a transaction, and meet the one-writer rule of embedded files.

+++

:::{important} TL;DR
- A row store keeps each row together on its pages; a column store keeps each column together. On 20,454,400 readings the decade means took 4,385 ms in SQLite (a row store) and 58 ms in DuckDB (a column store), and 70 ms straight from Parquet.
- The row store's file was 726 MB and the column store's 53 MB, against 530 MB of CSV, because columns of one type and slowly changing values compress well (dictionaries, run lengths, deltas).
- A row store wins the other way round: one reading by key took 3.4 µs in SQLite with an index, 0.74 ms in DuckDB and 3 ms from Parquet; single-row committed inserts took 0.40 ms in SQLite and 0.97 ms in DuckDB.
- Parquet's row groups carry min and max per column, so a file sorted by station read 1 of 167 row groups for one station (3 ms); shuffled, every row group admitted it (35 ms).
- The write-ahead log makes a crash harmless: killed with 500,000 uncommitted inserts, the SQLite file reopened with its 1,000 committed rows and passed its integrity check.
:::

(course-databases-ch14-built-problem)=
## The problem: the same rows, two speeds

A postdoc kept the archive's 70 years of daily Tmax at 800 stations (1955 to 2024, 20,454,400 rows) in a SQLite file. It was one file, it needed no server, and every language could read it.
The decade means for a climate-change slide took 4.4 s every time, which was fine until a dashboard needed them per comunidad, per season and per decade, on every page load.
A colleague loaded the same rows into a DuckDB file and the same SQL took 58 ms, and the file was a fourteenth of the size.
The postdoc asked what DuckDB was doing differently with the same rows and the same query, and whether to move everything to it.

The card compares a library that shelves whole books together with one that puts every first chapter together.
So the question for this chapter is how a database lays rows out on disk, what each layout is fast at, and how to pick one for a given workload.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 2 (*Records*) ([](#tbl-course-databases-stages)).
It builds on [chapter 1](#course-databases-ch1-built) for the operations and on [chapter 11](#course-databases-ch11-built) for how a query turns into a plan; [chapter 13](#course-databases-ch13-built) used column stores for analytical queries without opening them up.
The readings are illustrative, and every number below comes from running the steps with SQLite 3, DuckDB 1.5 and pyarrow on one machine with a warm file cache, so the timings are illustrative and their ratios are the point.

(course-databases-ch14-built-pages)=
## Pages and the two layouts

A database stores a table in fixed-size **pages** (4 KB in SQLite, 8 KB in PostgreSQL, larger blocks in DuckDB), and it reads and writes whole pages through a **buffer pool** in memory.
What differs is what goes on a page.
A **row store** puts whole rows on each page, one after another (station, date, decade, Tmax, then the next row), so a page holds a few hundred complete readings.
A **column store** puts the values of one column on each page (a run of Tmax values, a run of dates), so a page holds thousands of values of one kind ([the figure below](#fig-course-databases-ch14-built-layout)).

The decade-mean query uses two of the four columns of every row.
In a row store it must read every page of the table, all 726 MB, to reach those two columns, and then pick them out of each row one by one. In a column store we read only the pages of `decade` and `tmax`, and process them in vectors of a few thousand values at a time, which is what modern CPUs are good at.

```python
# Shapes: N = 20,454,400 readings (800 stations × 25,568 days)

# mean_t over each decade: Σ tmax / n per decade   [°C]
query = "SELECT decade, avg(tmax) FROM tmax_dec GROUP BY decade ORDER BY decade"
sqlite.execute(query).fetchall()
duckdb.sql(query).fetchall()
duckdb.sql(query.replace("tmax_dec", "'archive.parquet'")).fetchall()
```

The three returned the same means (the 1950s at 21.03 °C) in 4,385 ms from SQLite, 58 ms from the DuckDB file and 70 ms from the Parquet file, best of three each.
So the answer to "what is DuckDB doing differently" is mostly layout: reading two columns instead of four, compressed, in vectors.

(fig-course-databases-ch14-built-layout)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch14/layout-light.svg
:class: gs-only-light
:alt: The same four readings laid out on pages two ways. On the left, a row store puts station, date, decade and Tmax of each reading together on one page, so a query for decade and Tmax reads every page. On the right, a column store puts each column on its own pages, so the query reads only the decade and Tmax pages. Below, the file sizes and timings from the build: SQLite 726 MB and 4,385 ms for the decade means, DuckDB 53 MB and 58 ms, Parquet 106 MB and 70 ms; and for one reading by key, SQLite 3.4 microseconds, DuckDB 0.74 ms, Parquet 3 ms.
```

```{image} ../images/course_databases_ch14/layout-dark.svg
:class: gs-only-dark
:alt: The same four readings laid out on pages two ways. On the left, a row store puts station, date, decade and Tmax of each reading together on one page, so a query for decade and Tmax reads every page. On the right, a column store puts each column on its own pages, so the query reads only the decade and Tmax pages. Below, the file sizes and timings from the build: SQLite 726 MB and 4,385 ms for the decade means, DuckDB 53 MB and 58 ms, Parquet 106 MB and 70 ms; and for one reading by key, SQLite 3.4 microseconds, DuckDB 0.74 ms, Parquet 3 ms.
```
:::

:::{div}
:class: gs-figcap
One table, two layouts. A scan over two columns reads every row page but only two kinds of column page; a lookup of one row reads one row page but a page of every column.
:::
::::

(course-databases-ch14-built-compression)=
## Compression comes with columns

A column holds values of one type that often repeat or change slowly, which is what compressors like.
**Dictionary encoding** stores each distinct value once and the column as small integer codes (800 station identifiers, 8 decades); **run-length encoding** stores a value and how many times it repeats (a station's identifier for 25,568 sorted rows); **delta encoding** stores the difference from the previous value (consecutive dates differ by one day).
The DuckDB file came to 53 MB, the Parquet file to 106 MB, the CSV to 530 MB and the SQLite file to 726 MB. So the row store took more space than the text we loaded it from, since each row carries its own header and every value its own type.

The Parquet file shows where the bytes went, per column, because its metadata records them: `station_id` and `decade` took almost nothing (dictionary codes in long runs), `tmax` took 23.4 MB, and `date` took 81.8 MB, three quarters of the file, because DuckDB's writer stored the dates plainly rather than as deltas.
A query on `decade` and `tmax` read 22 % of the file's column bytes, which is projection push-down at the level of storage.
I would not have guessed that the dates were the expensive column; reading the file's metadata before tuning it is cheap and usually surprising.

(course-databases-ch14-built-rowgroups)=
## Row groups and the statistics that skip them

A Parquet file is cut into **row groups** (122,880 rows each here, 167 in all), and each column chunk of each row group stores its **min and max** in the footer, as DuckDB's own storage does per block.
A filter compares its value with those ranges and skips every row group that cannot contain a match, which is the zone map of [chapter 15](#course-databases-ch15-built).

```python
# Shapes: 167 row groups × 4 column chunks, each with (min, max)

# row groups g with min_g(station_id) ≤ 'S417' ≤ max_g(station_id)   [–]
md = pq.ParquetFile("archive.parquet").metadata
hits = [
    g
    for g in range(md.num_row_groups)
    if md.row_group(g).column(0).statistics.min
    <= "S417"
    <= md.row_group(g).column(0).statistics.max
]
```

Sorted by station and date, only 1 of the 167 row groups could hold station S417, and its mean came back in 3 ms.
We wrote the same rows in random order and every one of the 167 row groups admitted S417 (each held all stations), so the query read the whole file in 35 ms. The shuffled file was larger too (142 MB), because random order breaks the runs that compression lives on.
So the order rows are written in is a storage decision, and for a station archive sorting by station then date serves both one station's record and compression.

(course-databases-ch14-built-writes)=
## Writes, logs and crashes

The row store wins when the work is many small reads and writes.
We looked up one reading by its key. Through an index on `(station_id, date)` it took 3.4 µs in SQLite (a few pages of a B-tree, then one row page), 0.74 ms in DuckDB and 3 ms from Parquet, which must open the file, read its footer and decompress a page of every column.
Two thousand single-row inserts, each in its own transaction, took 0.40 ms each in SQLite and 0.97 ms in DuckDB, and Parquet cannot append a row at all (a file is rewritten, or a new one is added beside it).

Every committed write must survive a crash, and engines do it with a **write-ahead log** (WAL). A change is appended to a log and flushed to disk before the pages it touches are, so after a crash the engine replays committed changes from the log and discards uncommitted ones.
We tested it: a process began a transaction on a SQLite file in WAL mode, inserted 500,000 rows, and was killed with `SIGKILL` before it committed.
Reopened, the file had its 1,000 previously committed rows and passed `PRAGMA integrity_check`, so the half-done transaction left no trace.
**Log-structured merge** (LSM) engines (RocksDB, Cassandra) take the log idea further and keep the data itself as sorted immutable runs merged in the background, which makes writes very fast and reads do more work; B-tree engines such as SQLite and PostgreSQL update pages in place.

(course-databases-ch14-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: a row store used for analytics, seventy-five times slower on the decade means and fourteen times larger on disk.

The opposite mistake is a column store for many tiny writes, such as a feed of single readings each committed on arrival; DuckDB was more than twice as slow per insert as SQLite here, and Parquet cannot take them at all, so a feed lands in a row store or a log and is compacted into columns in batches.

The quiet one is forgetting that an embedded file has one writer.
When a second process opened the DuckDB file while the first held it, it failed with `IO Error: Could not set lock on file ... Conflicting lock is held`; SQLite allows many readers and one writer at a time.
A dashboard reading the archive while the pipeline writes it needs either a server (PostgreSQL), read-only Parquet snapshots, or a single process that owns the file.

(course-databases-ch14-built-tradeoffs)=
## Choosing an engine

Row stores suit many small reads and writes by key, column stores suit scans and aggregates over a few columns, and log-structured engines write fastest and pay on reads.
Embedded engines (SQLite, DuckDB) are one file and no server, with one writer at a time, whereas client–server engines (PostgreSQL) serve many writers and cost a server.
For the archive I keep the incoming feed in PostgreSQL, write sorted Parquet snapshots for analysis, and query them with DuckDB. The postdoc moved the dashboard to DuckDB over Parquet and kept SQLite for the small table of station metadata that people edit by hand.

(course-databases-ch14-built-exercises)=
## Exercises

::::{exercise} Fix the dates
:label: ex-course-databases-ch14-built-dates
The dates take three quarters of the Parquet file. What would you change, and how would you check it worked?
::::

::::{solution} ex-course-databases-ch14-built-dates
:class: dropdown
Ask the writer for a delta encoding on the date column (pyarrow's `column_encoding={"date": "DELTA_BINARY_PACKED"}` with dictionary encoding turned off for that column), or write the dates as 32-bit day numbers, which compress well under the default codec. Check by reading `total_compressed_size` per column from the metadata again, as the build did, and by timing a query that reads the dates. This was not run.
::::

::::{exercise} Row-group size
:label: ex-course-databases-ch14-built-rg
What do you gain and lose by writing row groups of 1,000,000 rows instead of 122,880?
::::

::::{solution} ex-course-databases-ch14-built-rg
:class: dropdown
Larger row groups mean fewer footers and longer runs to compress, so slightly smaller files and faster full scans; they also mean coarser min–max ranges, so a filter on one station skips less (each row group would hold about 40 stations' records instead of about 5). For an archive queried by station, smaller row groups sorted by station skip more; for one scanned whole, larger ones are fine. This was not run.
::::

::::{exercise} A feed and a dashboard
:label: ex-course-databases-ch14-built-feed
Readings arrive every ten minutes from 800 stations and a dashboard shows daily means for the last year. Sketch the storage.
::::

::::{solution} ex-course-databases-ch14-built-feed
:class: dropdown
Land the readings in a row store built for small writes (a PostgreSQL table, or a SQLite file owned by one ingest process), and each night compact the previous day into a Parquet file sorted by station and time, partitioned by month. The dashboard queries the Parquet files with DuckDB, read-only, so it never contends for the writer's lock, and it is at most a day behind; the last day can be read from the row store if it must be live.
::::

(course-databases-ch14-built-gave)=
## What the chapter gave back

The archive's analytical copy is now sorted Parquet queried by DuckDB, fourteen times smaller than the SQLite file and seventy-five times faster for the decade means, while small writes land in a row store with a write-ahead log and one writer.
[Chapter 15](#course-databases-ch15-built) adds the indexes that make row-store lookups fast and explains the zone maps column stores use instead, and [chapter 12](#course-databases-ch12-built) used those indexes for space.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch14)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with SQLite 3, DuckDB 1.5 and pyarrow on illustrative data (800 made-up stations, daily from 1955 to 2024). Timings are best of three (lookups: median of twenty) with a warm file cache on one machine, and vary between runs; the sizes, row counts and row groups do not. The figure is drawn by `docs/images/course_databases_ch14/make_svgs.py` from the build's sizes and timings. The exercise solutions were not run.
:::

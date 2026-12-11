---
title: "Lakehouse: one file opened out of thirty-four"
subtitle: "GeoStack · Databases · chapter 22, built · 11 December 2026"
short_title: "22 · Lakehouse, built"
description: "The twenty-third chapter of the databases course, built. It starts from the question of whether the archive's observation table could leave its database server for a bucket without becoming slow or unsafe to change; and it teaches the lakehouse on the station archive: partitioned GeoParquet on object storage, queries in place with DuckDB over an Arrow dataset, partition pruning and row-group statistics, the cost of small files and of listing, a table format's log of commits written with put-if-absent, and schema evolution. Every step runs against a local S3 API (moto) with GeoPandas, pyarrow, s3fs and DuckDB."
label: "course-databases-ch22-built"
date: "2026-12-11"
keywords: ["databases", "lakehouse", "GeoParquet", "partitioning", "object storage", "table formats", "Iceberg", "Delta", "DuckDB", "pyarrow"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The twenty-third chapter of the [databases](#course-databases) course, built.
It takes the card for the [lakehouse](#course-databases-ch22) and works through it on the station archive, starting from a plan to move the observation table out of its database server and into a bucket.
Along the way we write the table as partitioned GeoParquet, query it in place, see which files and bytes a query reads, pay for small files and for listing, commit changes through a log written with put-if-absent, and add a column without breaking the readers.

+++

:::{important} TL;DR
- A lakehouse table is files (Parquet or GeoParquet) on object storage plus a small record of which files make up the table now; any engine that reads both can query it.
- 9,935,200 readings became 34 yearly GeoParquet files, 15 MB in all; summer 2022's maxima per station opened 1 file and fetched 0.5 MB in 2 range requests, because the query named the partition column.
- The same query filtered only on `date` opened all 34 files (2.6 MB, 34 requests), since the engine had to read each file's statistics to rule it out.
- 2022 as 365 daily files took 370 LIST requests to discover and 365 GETs to read (3.4 s locally), against 1 file and 1 request as one yearly file (0.02 s).
- A table format's commit is a new log entry written with `If-None-Match: *`: of two writers committing version 1, one won and the other got `PreconditionFailed` and committed version 2; version 0 stayed readable.
:::

(course-databases-ch22-built-problem)=
## The problem: a table that outgrew its server

The archive's observations live in PostgreSQL (the table of [chapter 15](#course-databases-ch15-built)), and four groups now read them: the verification dashboard, two training pipelines that scan every year, and a partner institute that wants direct access without an account on the server.
The training jobs' scans slow the dashboard down, and giving the partner a database login is not something the IT office will do.
The proposal on the table is to put the observations in the bucket the grids already live in, as files, and let each group query them with whatever engine it uses.
The worries were that the files would be slow to query, that nobody would know which files made up the table during a nightly update, and that two pipelines would overwrite each other.

The card says to put the data in cheap buckets as well-organised files, keep a small record of which files make up the table right now, and query it with whatever engine you like.
So the question for this chapter is how to lay a table out as files so queries read little of it, and how that small record makes a set of files behave like one table.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 2 (*Records*) ([](#tbl-course-databases-stages)).
It builds on [chapter 14](#course-databases-ch14-built) for Parquet's row groups and statistics, on [chapter 16](#course-databases-ch16) for partitioning, and on [chapter 20](#course-databases-ch20-built) for objects and conditional writes.
The readings are illustrative (800 stations, daily from 1991 to 2024), the bucket is a local S3 API (moto 5.2), and DuckDB's own S3 reader could not be installed in the build environment, so DuckDB queried the files through a pyarrow dataset over s3fs, which is how we counted every file, request and byte.

(course-databases-ch22-built-files)=
## The table as partitioned GeoParquet

We wrote the table as one GeoParquet file per year under **hive-style partition** paths, `tmax/year=2022/part-0.parquet`, sorted by station and date inside each file, with row groups of 100,000 rows.
**GeoParquet** is Parquet with a `geo` entry in the file's metadata that says which column holds geometries (here each station's point, as WKB) and in which coordinate reference system, so GeoPandas, DuckDB's spatial extension and GDAL read the points as points.

```python
# Shapes: N_o = 9,935,200 readings; 34 years; one file per year

# write each year as GeoParquet under year=YYYY/   [files]
for year, part in obs.groupby("year"):
    gdf = gpd.GeoDataFrame(part.drop(columns="year"), geometry="geometry", crs=4326)
    with fs.open(f"climate-obs/tmax/year={year}/part-0.parquet", "wb") as f:
        gdf.sort_values(["station_id", "date"]).to_parquet(f, row_group_size=100_000)
```

The 34 files came to 15 MB on object storage, small because station identifiers and points repeat (dictionary-encoded) and Tmax has few distinct values at one decimal.
The `geo` metadata was present in every file with WKB encoding, so the table is readable as geometry by any tool that knows the convention.

(course-databases-ch22-built-query)=
## Queries in place: what gets read

A query on a lakehouse table runs in two stages.
The engine first **plans**: it lists the table's files (or reads the table format's metadata, below), drops files whose partition values cannot match (**partition pruning**), and for the rest reads each footer's row-group statistics to drop row groups that cannot match ([chapter 14](#course-databases-ch14-built-rowgroups)).
Only then does it fetch the column chunks it needs by range requests.

```python
# Shapes: 34 files; summer 2022 = June–August 2022

# max_{d ∈ summer 2022} tmax per station, read in place   [°C]
table = pds.dataset("climate-obs/tmax", filesystem=s3, partitioning="hive")
duckdb.sql("""
    SELECT station_id, max(tmax) AS tmax_max FROM table
    WHERE year = 2022 AND date BETWEEN '2022-06-01' AND '2022-08-31'
    GROUP BY 1 ORDER BY 2 DESC""")
```

It returned 800 stations, the hottest at 49.6 °C. It opened 1 of the 34 files and fetched 0.5 MB in 2 range requests, in 0.04 s.
We dropped `year = 2022` from the `WHERE`, keeping only the date range, and the same answer took 34 files, 34 range requests and 2.6 MB, since the engine had to read every file's footer and statistics to learn that 33 of them held no summer 2022.
So partitions prune only for queries that name the partition column, and a dataset partitioned by year should say so in its documentation and its examples.
A scan of the whole table, the decade means a training job needs, fetched 14.4 MB in 35 requests, the projection of two columns out of a 15 MB table.

(fig-course-databases-ch22-built-prune)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch22/prune-light.svg
:class: gs-only-light
:alt: Thirty-four yearly files of the observation table drawn as a row of boxes, and what three queries read of them. Summer 2022 filtered on the partition column year opens one file and fetches 0.5 MB in 2 range requests. The same query filtered only on date opens all 34 files to read their statistics, 2.6 MB in 34 requests. The year 2022 written instead as 365 daily files needs 370 LIST requests to discover and 365 GET requests to read.
```

```{image} ../images/course_databases_ch22/prune-dark.svg
:class: gs-only-dark
:alt: Thirty-four yearly files of the observation table drawn as a row of boxes, and what three queries read of them. Summer 2022 filtered on the partition column year opens one file and fetches 0.5 MB in 2 range requests. The same query filtered only on date opens all 34 files to read their statistics, 2.6 MB in 34 requests. The year 2022 written instead as 365 daily files needs 370 LIST requests to discover and 365 GET requests to read.
```
:::

:::{div}
:class: gs-figcap
What a query reads of a lakehouse table. Naming the partition column prunes files before any is opened; a filter on another column opens every file's footer; small files multiply both the listing and the reads.
:::
::::

(course-databases-ch22-built-small)=
## Too many small files

Partitioning finer is tempting, since a query for one day would then read one small file.
We wrote 2022 again as 365 daily files and timed both the planning and the reading.
Discovering the daily table took 370 `LIST` requests (s3fs walks one prefix per partition directory), against 39 for the 34 yearly files.
The 2022 mean per station then took 365 `GET`s and 3.4 s, against 1 request and 0.02 s from the one yearly file, for the same 2.7 MB of values.
Each request pays a round trip ([chapter 20](#course-databases-ch20-built-small)), so a table should be partitioned so that most files are tens to hundreds of megabytes, and data that arrives daily should be **compacted** into larger files on a schedule.

(course-databases-ch22-built-format)=
## The small record: a table format

A directory of files is not yet a table.
While a nightly job writes 2025's file, a reader listing the directory might see it half written or not at all, and a compaction that replaces ten yearly files with one decade file cannot swap them atomically, since a bucket has no write of several objects.
**Table formats** (Apache Iceberg, Delta Lake) add the small record the card mentions: a **log** of commits, each saying which files were added and removed, so the table at any version is the set of files the log adds and does not remove.
Readers read the log, not the directory. So files that no commit mentions are invisible however they got there.

The commit itself is [chapter 20](#course-databases-ch20-built-atomic)'s conditional write.
Delta Lake's log, for instance, is a sequence of numbered JSON files, and a writer commits version *n* by creating `_log/n.json` only if it does not exist yet.
We built that log in a few lines to see it work: version 0 added the 34 yearly files; then an ingest job (adding 2025) and a compaction (replacing 1991 to 1999 with one decade file) both read version 0 and both tried to create version 1.

```python
# Shapes: one JSON log entry per commit: {"add": [...], "remove": [...]}

# commit v: create _log/{v}.json only if no one else has   [–]
s3.put_object(
    Bucket="climate-obs",
    Key=f"tmax_tbl/_log/{v:08d}.json",
    Body=json.dumps({"add": add, "remove": remove}),
    IfNoneMatch="*",
)
```

The ingest committed version 1; the compaction's request was refused with `PreconditionFailed`, so it committed again as version 2, which was safe because the ingest had touched none of the files it replaced (a table format checks that for you; our stand-in did not).
The table at version 2 had 27 files (34, plus 2025, minus the nine years, plus the decade file), and version 0 was still readable as its original 34, which is the time travel of [chapter 18](#course-databases-ch18-built) for tables.
Iceberg does the same with a catalogue that holds the pointer to the current metadata, swapped by compare-and-swap, and adds manifests that store each file's statistics so planning does not need to open the files' footers at all.

(course-databases-ch22-built-schema)=
## Schema evolution

The archive later adds a quality `flag` column to new readings.
New files carry it and old files do not, and a reader that takes its schema from the first file it finds silently loses the new column: our pyarrow dataset, built without a schema, listed `station_id, date, tmax, geometry, year` and no `flag`.
Given a schema unified across the files, the same dataset read the old year's 1,000 rows with `flag` empty and the new year's with it filled.
Table formats record the schema, and its changes, in the log, so every engine agrees on it; without one, the schema is whatever each engine guesses.

(course-databases-ch22-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the card's first: too many small files, which turned one year into 370 listings and 365 reads.

The second is planning a query by listing, which grows with the number of partitions and files; a table format's manifests replace the listing with one read of metadata.

The third is a filter that does not name the partition column, which opened every file.

The fourth is one table written by two engines that disagree, whether on format versions, schema or the log, which is how a column disappears for one reader and not another; one table format, written through one library per format version, avoids it.

(course-databases-ch22-built-tradeoffs)=
## Lakehouse or database

Files plus a catalogue scale cheaply and stay open to many engines, whereas small updates and many concurrent writers are harder than in a server database: every change writes new files and a commit, and writers that collide must retry.
For the archive I would keep the incoming feed and the edited tables (stations, flags, reviews) in PostgreSQL, and publish the observations as yearly GeoParquet files in a table format, compacted nightly, for the training jobs, the dashboard's analytical queries and the partner institute.
[Chapter 21](#course-databases-ch21-built)'s Icechunk is the same idea for arrays, and [chapter 23](#course-databases-ch23-built) catalogues both.

(course-databases-ch22-built-exercises)=
## Exercises

::::{exercise} Partition by what?
:label: ex-course-databases-ch22-built-partition
The training jobs scan everything, the dashboard asks for one station's record, and the partner asks for one region and one summer. Would you partition by year, by station or by comunidad, and what goes inside each file?
::::

::::{solution} ex-course-databases-ch22-built-partition
:class: dropdown
By year: it gives 34 files of a useful size, and both the partner's summer and any time window prune to a few files. Partitioning by station would make 800 small files per year and scatter every time window across all of them. Inside each file, sort by station then date so that one station's record is a narrow range of row groups ([chapter 14](#course-databases-ch14-built-rowgroups)), and add the comunidad as a column so the region filter can use row-group statistics if the files are also clustered by it. This was not run.
::::

::::{exercise} A late correction
:label: ex-course-databases-ch22-built-correction
A correction changes 400 readings of July 2022. How is it applied to a lakehouse table, and what happens to a reader that is halfway through a scan?
::::

::::{solution} ex-course-databases-ch22-built-correction
:class: dropdown
Rewrite the 2022 file with the corrected rows as a new file, then commit a log entry that removes the old file and adds the new one (Iceberg and Delta can also write small delete files that are merged on read). A reader that started on the previous version keeps reading the old file, which still exists, and sees a consistent version; the next query sees the corrected one. The old file is deleted only when the version that references it is expired. This was not run.
::::

::::{exercise} Retrying a commit
:label: ex-course-databases-ch22-built-retry
In the build the compaction retried as version 2 after checking the ingest's commit. When must a retry fail instead of re-committing?
::::

::::{solution} ex-course-databases-ch22-built-retry
:class: dropdown
When the winning commit touched what the retry depends on: if the ingest had removed or replaced any of the 1991–1999 files, the compaction's decade file would be built from stale inputs, so it must fail (or redo the compaction from the new version). Table formats check this conflict for you: a commit that only adds files rarely conflicts, whereas two commits removing the same file always do.
::::

(course-databases-ch22-built-gave)=
## What the chapter gave back

The observations are now a lakehouse table: yearly GeoParquet files on object storage, sorted inside, compacted nightly, committed through a log written with put-if-absent, and queried in place by whichever engine each group uses, with queries that name the year reading one file of 34.
[Chapter 23](#course-databases-ch23-built) makes the table and the grids findable from one catalogue.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch22)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with GeoPandas 1.2, pyarrow, s3fs and DuckDB 1.5 against moto 5.2's S3 server on the build machine, on illustrative data (800 made-up stations, daily Tmax from 1991 to 2024). DuckDB's httpfs extension could not be installed, so DuckDB read the files through a pyarrow dataset over s3fs; Iceberg and Delta are named, not run, and the log of commits is a minimal stand-in that shows their commit step. Request counts and bytes are what the client sent and received; timings are local. The figure is drawn by `docs/images/course_databases_ch22/make_svgs.py` from the build's counts. The exercise solutions were not run unless they say so.
:::

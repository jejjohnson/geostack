---
title: "Why databases: ten CSV files and three questions"
subtitle: "GeoStack · Databases · chapter 0, built · 11 December 2026"
short_title: "0 · Why databases, built"
description: "The first chapter of the databases course, built. It starts from ten station files in a shared folder that answer three questions about Spanish heat until one file arrives in tenths of a degree, a correction overwrites a value, and two scripts write the same file; and it teaches why a database: one table loaded through a checked schema, declarative questions to an embedded engine, what files cannot do once data is shared and corrected, and the toolbox ladder from files to dataframes, DuckDB, PostgreSQL and lakehouse tables. Every step runs with pandas and DuckDB on illustrative station series."
label: "course-databases-ch0-built"
date: "2026-12-11"
keywords: ["databases", "files", "DuckDB", "pandas", "Parquet", "toolbox ladder"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The first chapter of the [databases](#course-databases) course, built.
It takes the card for [why databases](#course-databases-ch0) and works through it on the Spanish station archive, starting from ten CSV files that answer three questions well and fail in three different ways as soon as the data is shared and corrected.
Along the way we load the files into one table through a checked schema, ask the questions declaratively, watch what files cannot do, and lay out the ladder of tools the rest of the course climbs.

+++

:::{important} TL;DR
- Ten station CSVs (2.0 MB) became one Parquet table (0.45 MB) that DuckDB queried in 10 ms; looping over the files in Python gave the same three answers in 71 ms.
- A file that looks the same is not a schema: one ECA&D-style file stores Tmax in tenths of a degree under other column names, and a naive load gave 122 days at or above 40 °C instead of 125, without an error.
- A correction written into the file changed the count from 125 to 124 and kept the old value nowhere, so the earlier answer can no longer be reproduced or explained.
- Two scripts appending to one CSV by read-modify-write lost rows and crashed one writer; two scripts inserting into one DuckDB file took turns and kept all 400 rows.
- The toolbox ladder (files, dataframes, embedded SQL, server SQL, lakehouse tables) is climbed one rung at a time, when the number of writers, the size or the corrections demand it.
:::

(course-databases-ch0-built-problem)=
## The problem: a folder that answers, until it doesn't

A small team studying heat in Spain keeps the daily maximum temperature of ten stations as ten CSV files in a shared folder, one per station, 1991 to 2024.
For a year this works.
Someone writes a short script whenever a question comes in: which station had the hottest day, how many station-days reached 40 °C, what was the mean Tmax in August 2022.
Then three things happen in one summer.
A new station arrives from ECA&D in that provider's own layout, a correction to one hot day arrives from AEMET, and two colleagues run loading scripts against the same folder on the same afternoon.

None of these is unusual, and each breaks something different: a count that quietly changes, an answer that can no longer be reproduced, and rows that disappear.
The card compares a database to a field notebook with rules: where things go, who may change what, and how to find anything fast.
So the question for this chapter is what those rules are, why files alone do not provide them, and which tool to reach for when.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stages 2 (*Records*) and 6 (*Served*) ([](#tbl-course-databases-stages)).
It builds on nothing; [chapter 1](#course-databases-ch1-built) picks up the table operations, and [chapter 2](#course-databases-ch2-built) the schema.
The series are illustrative (seeded random weather with a seasonal cycle and a warming trend, 12,419 days per station), and every number below comes from running the steps with pandas and DuckDB.

(course-databases-ch0-built-one-table)=
## One table, through a checked door

The first step is to stop asking ten files and start asking one table.
A **table** here is a set of rows with the same columns and types (station, date, Tmax in °C), and loading means reading every file into that shape.
The ECA&D file is the reason this needs care: it calls its columns `DATE` and `TX`, writes the date as `YYYYMMDD`, and stores Tmax in tenths of a degree, so 40.6 °C is the integer 406.
That is the provider's documented format, not an error, and a loader that assumes every file looks alike turns it into something wrong.

We loaded the files the naive way first, lower-casing column names and stacking them.
The result had a `tmax` column and a `tx` column, the ECA&D station's 12,419 rows had no `tmax` at all, and counting days at or above 40 °C gave 122 instead of 125, because that station's three hot days were sitting in a column nobody asked about.
No step raised an error.

So the loader checks the schema at the door: it knows each provider's layout, converts it, and refuses values outside a plausible range.

```python
# Shapes: N_s = 10 station files; N_d = 12,419 days each


def read_station(path: Path) -> pd.DataFrame:
    d = pd.read_csv(path)
    if "TX" in d.columns:
        # ECA&D: DATE as YYYYMMDD, TX in 0.1 °C → tmax = TX / 10   [°C]
        d = pd.DataFrame(
            {"date": pd.to_datetime(d.DATE.astype(str)), "tmax": d.TX / 10.0}
        )
    else:
        d["date"] = pd.to_datetime(d.date)
    # −30 °C ≤ tmax ≤ 50 °C, or refuse the file
    assert d.tmax.between(-30, 50).all(), path.stem
    return d.assign(station_id=path.stem)


# ⋃ᵢ station_i: (N_s files) → (N_s · N_d rows)
daily = pd.concat([read_station(f) for f in files])
daily.to_parquet("tmax.parquet", index=False)
```

The ten CSVs took 2.0 MB and the Parquet file 0.45 MB, with 124,190 rows.
Parquet stores each column together and compresses it, and it keeps the types, so the next reader gets dates as dates and Tmax as a float without parsing anything.
The schema is now written down once, in the loader, instead of being re-guessed by every script that opens a CSV.

(course-databases-ch0-built-declarative)=
## Asking, not looping

With one table, a question can be asked **declaratively**: we say what we want and the engine decides how to get it.
DuckDB is an embedded SQL engine, a library rather than a server, and it reads the Parquet file directly:

```python
q = "tmax.parquet"
# max_t tmax per station, top 3   [°C]
hottest = duckdb.sql(
    f"SELECT station_id, max(tmax) FROM '{q}' GROUP BY 1 ORDER BY 2 DESC LIMIT 3"
)
# |{ rows : tmax ≥ 40 }|   [station-days]
days_40 = duckdb.sql(f"SELECT count(*) FROM '{q}' WHERE tmax >= 40")
# mean tmax over August 2022   [°C]
august = duckdb.sql(
    f"SELECT avg(tmax) FROM '{q}' WHERE month(date) = 8 AND year(date) = 2022"
)
```

The answers were station 8416Y with 44.9 °C, then 3469A and 9434; 125 station-days at or above 40 °C; and an August 2022 mean of 32.52 °C, all three in 10 ms.
The **imperative** version, a Python loop that opens each file, converts it and accumulates the three answers by hand, gave the same answers in 71 ms.
The speed is not the main point at this size.
The loop decides the order of work, so changing the question means changing the loop, whereas the query states the question and leaves the order to the engine, which is what the card calls **data independence**: the same query keeps working when the data moves from one file to a partitioned directory or a server.

(course-databases-ch0-built-files)=
## What files cannot do

Files fail at the two things the card names, change and sharing.

The correction came first.
AEMET revised one hot day at station 8416Y, 7 June 2022, from 40.6 °C to 38.9 °C, and the obvious fix was to edit the CSV.
The count of days at or above 40 °C went from 125 to 124, which is right, but the old value is now kept nowhere.
A report printed in May that said 125 can no longer be reproduced or explained, and nobody can ask "what did we believe on 1 June?".
Keeping both values with the time each was known is [chapter 18](#course-databases-ch18-built)'s subject, and it needs rows that are added, not files that are overwritten.

Then the shared afternoon.
We ran two processes that each appended 200 rows to the same CSV the way a script usually does it: read the file, add a row, write it back.
In this run one writer read the file while the other was rewriting it, found it empty and crashed at its first row, and the file ended with 200 rows of the 400 meant for it; in other runs both survive and rows are silently lost instead.
The same two processes inserting into one DuckDB file kept all 400 rows, because the engine holds a lock on the file and each insert is a transaction, so the writers took turns.
[Chapter 17](#course-databases-ch17-built) is about what a server adds when writers must not even take turns.

(course-databases-ch0-built-ladder)=
## The toolbox ladder

The course's tools form a ladder, and each rung earns its place by one of the failures above.

**Files** (CSV, GeoJSON, GeoParquet) are the bottom rung and remain the way data arrives and leaves.
**Dataframes** (pandas, GeoPandas) put a table in one program's memory, convenient up to a few gigabytes and for one person.
**Embedded SQL** (DuckDB, SQLite) adds declarative queries, types and transactions in a library, with one writer at a time.
**Server SQL** (PostgreSQL with PostGIS) adds many concurrent writers, roles and a process that is always there.
**Lakehouse tables** over object storage (Parquet with a table format, [chapter 22](#course-databases-ch22)) add very large, versioned, shared analytical data without a server holding it.

(fig-course-databases-ch0-built-ladder)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch0/ladder-light.svg
:class: gs-only-light
:alt: The toolbox ladder as five rungs from bottom to top - files, dataframes, embedded SQL, server SQL and lakehouse tables - each with its tools, what it adds, and the reason to climb to it. Beside the lower rungs, the build's numbers - ten CSVs of 2.0 MB against one Parquet file of 0.45 MB, a loop of 71 ms against a query of 10 ms, two CSV writers that kept 200 of 400 rows against two DuckDB writers that kept 400.
```

```{image} ../images/course_databases_ch0/ladder-dark.svg
:class: gs-only-dark
:alt: The toolbox ladder as five rungs from bottom to top - files, dataframes, embedded SQL, server SQL and lakehouse tables - each with its tools, what it adds, and the reason to climb to it. Beside the lower rungs, the build's numbers - ten CSVs of 2.0 MB against one Parquet file of 0.45 MB, a loop of 71 ms against a query of 10 ms, two CSV writers that kept 200 of 400 rows against two DuckDB writers that kept 400.
```
:::

:::{div}
:class: gs-figcap
The toolbox ladder, with the reason to climb each rung. The numbers beside the lower rungs are from this chapter's build; the upper rungs are where later chapters go.
:::
::::

Most geoscience work is **analytical**: it reads a lot, appends new data and rarely edits a row, which is why columnar files and embedded engines fit so often.
**Transactional** work, many small reads and writes by many people at once (an analyst labelling, a pipeline recording runs), is what servers are for.
A heat archive is mostly the first kind with a thin layer of the second, which is why the course keeps both rungs in view.

(course-databases-ch0-built-tradeoffs)=
## Choosing a rung

Files are simple, portable and readable by everything, whereas they have no types, no checks and no way to share writes safely.
A dataframe is the fastest way to explore, whereas it lives in one process's memory and its code does not carry over to other engines.
An embedded engine gives SQL, types and transactions with nothing to run, whereas it allows one writer at a time.
A server allows many writers and fine-grained access, whereas it is one more thing to run, back up and upgrade.
For the station archive I would load files through a checked schema into Parquet, ask questions with DuckDB, and move the records that people edit (corrections, flags, verdicts) to PostgreSQL only when more than one person or job writes them.

(course-databases-ch0-built-pitfalls)=
## Where it goes wrong

The pitfall the build found first is the file that looks the same: a provider's layout in other units and names, loaded without a check, which changed a count without an error.
Write the schema down once, in the loader, and refuse what does not fit it.

The classic mistake is a CSV file as the system of record, which the correction showed: an edit in place destroys the history every later question needs.

Another is shared files written by more than one process, which lose rows or crash depending on timing, so the same script works on Monday and fails on Tuesday.

The last is the opposite: building a server before the questions need one, and spending a month on infrastructure for ten files that DuckDB reads in milliseconds.

(course-databases-ch0-built-exercises)=
## Exercises

::::{exercise} Which rung?
:label: ex-course-databases-ch0-built-rung
For each situation, which rung of the ladder would you use and why? (a) One researcher explores 30 years of ten stations. (b) A nightly job loads new AEMET days while three analysts flag suspect values during the day. (c) Twenty years of E-OBS grids, 40 GB, read by a dozen notebooks. (d) A public API serving station series to a health service.
::::

::::{solution} ex-course-databases-ch0-built-rung
:class: dropdown
(a) Parquet and DuckDB, or pandas: one person, read-only, small. (b) PostgreSQL: several writers editing rows during the day, which needs concurrent transactions and roles. (c) Array storage on object storage, Zarr behind xarray ([chapter 21](#course-databases-ch21)), or for tabular extracts a lakehouse table: large, read-mostly, shared. (d) The API reads from whichever store holds the series (PostgreSQL, or Parquet through DuckDB for read-only data) and the database is behind the service, never exposed directly.
::::

::::{exercise} The fourth question
:label: ex-course-databases-ch0-built-fourth
Add a fourth question to the three: the number of days in 2022 on which at least three of the ten stations reached 40 °C. Write it as one SQL query over the Parquet file.
::::

::::{solution} ex-course-databases-ch0-built-fourth
:class: dropdown
Count stations per day, then count the days with three or more. The inner query groups by date, the outer filters and counts.

```sql
SELECT count(*) FROM (
  SELECT date, count(*) AS n
  FROM 'tmax.parquet'
  WHERE tmax >= 40 AND year(date) = 2022
  GROUP BY date
) WHERE n >= 3;
```

This query was not run. Written as a Python loop it needs a dictionary from date to a set of stations, which is the bookkeeping the engine does for us.
::::

::::{exercise} Keeping the correction
:label: ex-course-databases-ch0-built-correction
Without leaving files, how could the team keep the corrected value and the original one, so that the 125 of May can still be explained? What does that design start to look like?
::::

::::{solution} ex-course-databases-ch0-built-correction
:class: dropdown
Never edit the loaded table; write corrections to a separate file of rows (station, date, new value, source, received at), and build the current table as the original rows with the corrections applied, latest first. A query as of 1 June applies only corrections received before then. That is a versioned table with a recorded-time column, which is exactly what [chapter 18](#course-databases-ch18-built) builds properly, and doing it by hand in files is the moment a database starts to pay.
::::

(course-databases-ch0-built-gave)=
## What the chapter gave back

The station archive is now one table loaded through a checked schema, asked declaratively through DuckDB, and we have seen why files alone cannot hold data that is corrected and shared, and which rung of the ladder each later chapter climbs to.
[Chapter 1](#course-databases-ch1-built) asks the archive the handful of table operations that answer almost every question, and [chapter 2](#course-databases-ch2-built) designs the tables so each fact lives once.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch0)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with pandas 3.1 and DuckDB 1.5 on ten illustrative station series (the station ids are AEMET's, the values are made up; the ECA&D layout is that provider's documented one). The two-writer race depends on timing, so its outcome differs between runs; the one quoted is from one run. The figure is drawn by `docs/images/course_databases_ch0/make_svgs.py`. The second exercise's query was not run.
:::

---
title: "Transactions and concurrency: two loads at five in the morning"
subtitle: "GeoStack · Databases · chapter 17, built · 11 December 2026"
short_title: "17 · Transactions, built"
description: "The seventeenth chapter of the databases course, built. It starts from a morning when the nightly feed and a batch of corrections loaded at the same time, and Valencia's reading came out uncorrected, a counter lost an update and a retry doubled a day; and it teaches transactions on the Spanish station archive: all-or-nothing loads, the isolation level PostgreSQL actually uses and the lost update it allows, three ways to prevent it, idempotent upserts that make retries and load order safe, and single-writer files. Every step runs on PostgreSQL 16 and DuckDB."
label: "course-databases-ch17-built"
date: "2026-12-11"
keywords: ["databases", "transactions", "isolation", "concurrency", "idempotent writes", "upsert", "PostgreSQL", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The seventeenth chapter of the [databases](#course-databases) course, built.
It takes the card for [transactions and concurrency](#course-databases-ch17) and works through it on the course's station archive, starting from a morning when two loads ran at once and the archive woke up with an uncorrected reading, a lost update and a duplicated day.
Along the way we make a load all or nothing, see the anomaly that PostgreSQL's default isolation allows, prevent it three ways, and write upserts that give the same archive whatever order the loads run in and however often they are retried.

+++

:::{important} TL;DR
- A transaction makes a group of changes all or nothing: in the build, a feed file with one garbled row leaves 3 of its 4 rows behind when each row commits on its own, and none when the file is one transaction.
- PostgreSQL's default isolation is read committed, which allows a lost update: two loaders that each read a counter of 100 and write back their own sum leave 192 instead of 193.
- An atomic `UPDATE … SET n = n + x`, a `SELECT … FOR UPDATE` that makes the second loader wait (1.0 s in the build), or `SERIALIZABLE` with a retry all give 193.
- An upsert keyed on the natural key makes a retry harmless (1 row, not 2), and a "newer wins" guard on the upsert makes the result independent of which load runs first.
- DuckDB and SQLite files allow one writer at a time; a second process that opens the file to write is refused with a lock error, which is a design choice to plan around, not a bug.
:::

(course-databases-ch17-built-problem)=
## The problem: two loads at five in the morning

Every morning at 05:00 the archive loads the previous day's readings from the weather service's nightly feed.
On 15 July 2026 a batch of quarterly corrections was scheduled for the same hour, and both ran.
By 08:00 three things were wrong.
Valencia's reading for 14 July was the feed's 38.9 °C, although the correction (38.3 °C, after a sensor recalibration) had been loaded too.
Sevilla's count of loaded days was 192 where both loaders' logs said it should be 193.
And Sevilla's 14 July appeared twice in the daily extract, because the feed loader had timed out, retried, and inserted the row again.

None of these is a bug in the readings or in the loaders' arithmetic.
They are what happens when two programs change the same rows at the same time, or when one program is not sure whether its last change happened, and a database has precise tools for both.
So the question for this chapter is how to load data so that the archive ends up the same whatever runs at once, in whatever order, and however many times.

The station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 2 (*Records*) ([](#tbl-course-databases-stages)).
It builds on [chapter 1](#course-databases-ch1) and on [chapter 14](#course-databases-ch14) (how storage engines write).
The readings and timings are illustrative, and every number below comes from running the steps on PostgreSQL 16 with two connections.

(course-databases-ch17-built-transactions)=
## All or nothing

Start with the simplest failure, one loader on its own.
The night before, the feed file for 14 July held four rows, and the fourth (Córdoba) was garbled: 999 °C, which the table's range check refuses ([chapter 19](#course-databases-ch19-built-rules)).
If we insert and commit each row on its own, the first three are in the archive by the time the fourth fails. The archive now holds a day that is three quarters loaded, and it looks complete to anybody who does not count.

A **transaction** groups changes so that they all happen or none do.
Its changes are invisible to everyone else until it **commits**, and if anything fails before then, a **rollback** undoes all of them:

```python
# Shapes: one feed file of 4 rows, one of them garbled

# the whole file, or nothing   [°C]
with conn.transaction():
    for station, day, tmax in rows:
        conn.execute(
            "INSERT INTO feed.tmax VALUES (%s, %s, %s, 'feed', '2026-07-15 05:00')",
            (station, day, tmax),
        )
```

When we ran it, loading the file row by row left 3 rows behind when the garbled one failed, and loading it inside one transaction left none.
An empty day is easy to notice and to reload once the file is fixed, whereas a three-quarter day is not, so the unit of a transaction should be the unit that has to be complete to make sense, here one feed file.
This is the A of the classic **ACID** list (atomicity, consistency, isolation, durability), and we spend the rest of the chapter on the I, isolation.

(course-databases-ch17-built-isolation)=
## Two writers: the lost update

Now the 192.
Each loader keeps a count of the days it has loaded per station in `station_load`, and each updates it in the obvious way: read the current value, add its own number, write the sum back.
On the morning of 15 July the feed loader (A) was adding 1 day for Sevilla and the corrections loader (B) 92 days, on a count of 100.

**Isolation** is how much one transaction sees of others running at the same time, and PostgreSQL's default level is **read committed**: each statement sees the data committed before that statement began.
That sounds safe, but it allows exactly what happened.
A read 100, B read 100 (A had not written yet), A wrote 101 and committed, and B wrote 100 + 92 = 192 and committed, overwriting A's change without ever seeing it.
This is a **lost update**, and nothing failed: both transactions succeeded, and the database did exactly what each was told.

(fig-course-databases-ch17-built-lost-update)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch17/lost_update-light.svg
:class: gs-only-light
:alt: Two sequence diagrams of loaders A and B updating one row that starts at 100. Left, with a plain read under read committed, both read 100, A writes 101, B writes 192, and A's +1 is lost. Right, with SELECT FOR UPDATE, A reads 100 and holds the lock, B's read waits until A writes 101 and commits, then B reads 101 and writes 193.
```

```{image} ../images/course_databases_ch17/lost_update-dark.svg
:class: gs-only-dark
:alt: Two sequence diagrams of loaders A and B updating one row that starts at 100. Left, with a plain read under read committed, both read 100, A writes 101, B writes 192, and A's +1 is lost. Right, with SELECT FOR UPDATE, A reads 100 and holds the lock, B's read waits until A writes 101 and commits, then B reads 101 and writes 193.
```
:::

:::{div}
:class: gs-figcap
The lost update of 15 July, as the build ran it. With a plain read (left), both loaders read 100 before either writes, so the second write erases the first. With `SELECT … FOR UPDATE` (right), the first reader holds the row's lock until it commits, so the second waits, reads 101 and writes 193.
:::
::::

There are three standard ways to prevent it, and the build ran all three.
The simplest is not to read at all: `UPDATE station_load SET days_loaded = days_loaded + 92` computes the new value inside the database, which locks the row for the update, so the second loader's update applies on top of the first.
The second is to read *with* a lock: `SELECT … FOR UPDATE` takes the row's write lock at the read, so another transaction that wants to read it for update waits until the first commits.
When we ran it with a real thread, loader B's `SELECT … FOR UPDATE` waited 1.0 s (exactly as long as A held the lock), then read 101 and wrote 193.

```python
# atomic: n ← n + 92, computed by the database   [days]
b.execute(
    "UPDATE feed.station_load SET days_loaded = days_loaded + 92 WHERE station = '5783'"
)

# or: read with the row's lock, so the other loader waits for our commit   [days]
n = b.execute(
    "SELECT days_loaded FROM feed.station_load WHERE station = '5783' FOR UPDATE"
).fetchone()[0]
b.execute(
    "UPDATE feed.station_load SET days_loaded = %s WHERE station = '5783'", (n + 92,)
)
b.commit()
```

The third is to ask for a stronger isolation level, **serializable**, under which PostgreSQL guarantees that the result is the same as running the transactions one after the other, and refuses any transaction it cannot fit into such an order.
We also tried serializable, where B's write was refused with a serialisation failure; B retried from its read, saw 101 and wrote 193.
So serializable moves the problem from "a wrong answer, silently" to "an error you must retry", which is a very good trade, as long as the loader really does retry.

(course-databases-ch17-built-idempotent)=
## Idempotent writes: retries and order

The duplicated day is a different kind of problem.
The feed loader inserted Sevilla's row, the commit succeeded, and then the network dropped before the confirmation arrived, so the loader could not tell whether its insert had happened and, very reasonably, tried again.
Without a key, the second attempt is a second row, and in the build the extract table ends up with 2 rows for one station-day.

A write is **idempotent** when doing it twice has the same effect as doing it once, which is exactly what a retry needs.
An upsert on the natural key is idempotent: `INSERT … ON CONFLICT (station, date) DO UPDATE` writes the row the first time and rewrites it with the same values the second, so in the build a retried upsert leaves 1 row ([chapter 2](#course-databases-ch2-built-identity) built the same idea for reloads).

Valencia's uncorrected reading needs one more step, because it is about *order*.
Both loads wrote Valencia's 14 July: the feed's 38.9 °C, produced at 05:00, and the correction's 38.3 °C, produced at 05:30.
With a plain upsert the last writer wins, so the answer depends on which load happened to commit last; in the build, feed-then-correction leaves 38.3 °C and correction-then-feed leaves 38.9 °C, and on 15 July the feed was slower.
The fix is to make the upsert compare versions, so that a row is only replaced by a newer one:

```python
# newer wins: replace a row only with one its source produced later   [°C]
GUARDED = """
INSERT INTO feed.tmax VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (station, date) DO UPDATE
SET tmax = excluded.tmax, source = excluded.source, loaded_at = excluded.loaded_at
WHERE excluded.loaded_at > feed.tmax.loaded_at
"""
```

where `loaded_at` is when the source produced the value (not when this load ran, which would bring the race back).
With the guard, both orders leave 38.3 °C from the correction, so the two loads can run at the same time, in either order, and be retried, and the archive ends up the same.
That is the property the morning of 15 July was missing, and it is the card's build: the concurrent loads give the same result as loading them in turn.

(course-databases-ch17-built-single-writer)=
## One writer per file

Everything so far used PostgreSQL, a server that many programs can write to at once.
The course also uses DuckDB, and SQLite is everywhere, and both are files that a program opens directly, without a server in between.
Each allows **one writer at a time**: a process that opens the file for writing takes a lock on it, and in the build a second process that opened the same DuckDB file to insert a row was refused with `Could not set lock on file … Conflicting lock`.

I see it as a design choice to plan around rather than a bug, and it is what keeps these engines simple and very fast for one program at a time.
It means two loaders cannot share a DuckDB file. We can run them one after the other (one scheduled job that loads the feed and then the corrections), or let each write its own file and merge them in a final step; when several writers need the archive at once, I would move it to a server.
For the station archive, analysis in DuckDB and loading into PostgreSQL is the split the course uses.

(course-databases-ch17-built-tradeoffs)=
## Choosing how strict to be

Stronger isolation is safer and costs retries and some throughput, whereas read committed is fast and leaves the anomalies to the application.
For a loader that does read-modify-write, I would prefer atomic updates where the arithmetic fits in SQL, `FOR UPDATE` where it does not, and serializable for transactions whose correctness depends on several rows at once (with a retry loop around them, always).

A transaction should be as big as the unit that has to be complete (a feed file, a correction batch) and no bigger, because a long transaction holds its locks for its whole length and blocks other loaders.
Idempotent upserts cost a unique index and a little more work per row, whereas plain inserts are cheaper and make every retry a risk.
And single-writer files are simple and fast for one writer, whereas a server costs operations and lets many write at once.

(course-databases-ch17-built-pitfalls)=
## Where it goes wrong

Assuming serializable when the default is read committed is the first pitfall, because nothing fails: a read-modify-write under read committed loses updates silently, so use an atomic update, `FOR UPDATE`, or ask for serializable explicitly.

Retries that insert duplicates are the second.
Any write that can be retried (and with networks, every write can) should be an upsert on the natural key.

A "newer wins" guard on the time the load ran, rather than the time the source produced the value, is the third.
If the corrections loader runs after the feed but its values are older, a guard on the load time lets them overwrite newer data, so compare the source's own timestamp or version.

Lastly, long transactions block everyone else.
A correction batch that holds a transaction open for an hour while it validates files holds its row locks for an hour, so validate first and open the transaction only for the writes.

(course-databases-ch17-built-exercises)=
## Exercises

::::{exercise} Which anomaly?
:label: ex-course-databases-ch17-built-anomaly
A report transaction under read committed counts Sevilla's hot days, then sums their excess heat, in two statements, while a correction batch commits between them. What can go wrong, and which isolation level prevents it?
::::

::::{solution} ex-course-databases-ch17-built-anomaly
:class: dropdown
Each statement under read committed sees the data committed before *it* began, so the count can see the old readings and the sum the corrected ones, and the report's two numbers describe two different archives (a non-repeatable read). `REPEATABLE READ` gives the whole transaction one snapshot, taken at its first statement, so both statements see the same data; for a read-only report that is enough, and it never needs a retry.
::::

::::{exercise} A guard on the wrong clock
:label: ex-course-databases-ch17-built-clock
The guard above compares `loaded_at`, the time the source produced each value. Suppose it compared `now()` at load time instead. Construct the morning on which it gives the wrong answer.
::::

::::{solution} ex-course-databases-ch17-built-clock
:class: dropdown
The correction was produced at 05:30 and the feed at 05:00. If the corrections loader starts first and commits at 05:31, and the feed loader, delayed, commits at 05:40, then with `now()` the feed's row looks newer (05:40 against 05:31) and replaces the correction, which is exactly the uncorrected Valencia reading of 15 July. The guard has to compare when the *value* was produced, which the sources must therefore supply.
::::

::::{exercise} Two writers and DuckDB
:label: ex-course-databases-ch17-built-duckdb
The team wants the feed and the corrections to keep writing to the DuckDB file that analysts query. Propose a design that never needs two writers on the file at once.
::::

::::{solution} ex-course-databases-ch17-built-duckdb
:class: dropdown
Run the two loads as two steps of one scheduled job, so one process writes the file at a time, with the guarded upsert so their order does not matter. If the loads must stay independent, each writes its own staging file (or Parquet files in object storage) and a third step merges them into the analysts' file; analysts reading the file while the merge runs should open it read-only, or read a copy the merge publishes when it finishes. And once more than a couple of writers are involved, the records belong in PostgreSQL, with DuckDB reading from it or from exports.
::::

(course-databases-ch17-built-second-case)=
## A second case: pipelines that write in bulk

The station archive has two loaders.
A monitoring pipeline writes thousands of rows per scene, is retried constantly, and reprocesses old days whenever a model changes, and the [plume watch](#course-databases-plume-watch) shows what that adds.

Everything for one scene (its products, the run's inputs and outputs, the retrieval, the candidates and the run's status) goes into **one transaction per scene**, so a failure rolls back the scene and the next run picks it up again.
The array is written to object storage *before* the rows that point at it, so a row never points at something that does not exist; an orphaned file from a failed scene is harmless, whereas an orphaned row is not.
And the transaction is opened by the pipeline, not by the query functions it calls, because only the pipeline knows what belongs together.

The upserts follow the station archive's rule, with one trap the build reproduced.
`INSERT … ON CONFLICT DO NOTHING RETURNING id` returns the new id the first time, and *nothing* when the row already exists, because no row was inserted or updated.
In the build, the first run returned id 1 for a scene and the rerun returned `None`, which a pipeline then writes into its candidates as a NULL foreign key:

```sql
INSERT INTO feed.scene (granule) VALUES ($1)
ON CONFLICT (granule) DO UPDATE SET granule = excluded.granule
RETURNING id;
```

Updating a column on conflict (even to its own value) makes `RETURNING` fire every time, and the rerun returned id 1, so the same idempotent upsert serves the first run and every retry, exactly as it did for the station archive.

(course-databases-ch17-built-gave)=
## What the chapter gave back

The archive's loads are now all or nothing per file, safe to run at the same time, independent of their order and harmless to retry, and the archive knows which of its stores allow one writer and which allow many.
[Chapter 13](#course-databases-ch13-built) refreshes its views after these loads commit, and [chapter 18](#course-databases-ch18-built) keeps the history that a correction like 15 July's would otherwise overwrite.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch17)) and the concept doc folded into the course earlier the same day, "ORMs and the data layer", chapter 6 (writing from pipelines), with its plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran on PostgreSQL 16.15 with two connections (and a thread for the lock wait) or on DuckDB 1.5.6 in two processes, on illustrative readings; the numbers quoted are their output, as is the second case's `RETURNING` behaviour. The figure is drawn by `docs/images/course_databases_ch17/make_svgs.py` from the same run. The exercise solutions were not run.
:::

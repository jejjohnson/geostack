---
title: "Versioning, time travel and lineage: two clocks and a release"
subtitle: "GeoStack · Databases · chapter 18, built · 11 December 2026"
short_title: "18 · Versioning, built"
description: "The eighteenth chapter of the databases course, built. It starts from a heat report that changed its answer after a correction, and teaches the two clocks every corrected archive needs, valid time (when a fact was true) and recorded time (when the database believed it), on the Spanish station archive: a station that moved, a homogenisation of its old readings, an audit trail for the rows people edit, and a release that names the moment it read. Every step runs on PostgreSQL 16."
label: "course-databases-ch18-built"
date: "2026-12-11"
keywords: ["databases", "versioning", "bitemporal", "valid time", "audit", "lineage", "PostgreSQL"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The eighteenth chapter of the [databases](#course-databases) course, built.
It takes the card for [versioning, time travel and lineage](#course-databases-ch18) and works through it on the course's station archive, starting from a heat report whose answer changed after a correction and a question about which answer was right.
Along the way we build the two clocks every corrected archive needs, an audit trail for the rows people edit, and a release table that lets any published number be rebuilt.

+++

:::{important} TL;DR
- An archive changes in two ways: the world changes (a station moves) and what we know changes (a correction arrives years later). These are two different clocks, *valid time* and *recorded time*, and a schema that keeps only the latest row can answer questions about neither.
- Valid time is ordinary data, a range column on each row, and an exclusion constraint stops a station from standing in two places on the same day.
- Recorded time is history: a correction closes the old row's range and opens a new row in the same transaction, so nothing is ever overwritten.
- The rows people edit one at a time (a station's name, its province) get one audit table, filled by a trigger, and one function that reads any row as it stood on any date.
- A release stores the moment it read the archive, its code version and its parameters, so a report can be rebuilt exactly. In the build, a 0.6 °C correction takes July 1997 from 10 days at or above 35 °C to 5, and both numbers can be reproduced.
:::

(course-databases-ch18-built-problem)=
## The problem: a report questioned two years later

In December 2025 a heat report for Valencia says that July 1997 had 10 days at or above 35 °C.
In March 2026 the station's old readings are homogenised: the site the station stood on until 1998 is found to read about 0.6 °C warm, so every reading from before the move is corrected down.
Then in 2027 the regional health service, which used the 2025 report to plan its heat alerts, opens this year's edition and finds 5 days for the same month.
They ask a fair question: which number is right, and why did it change?

Both numbers are right, as long as we say *when* each one was right.
The 10 is what the archive said on 31 December 2025, and the 5 is what it says now.
So to answer the health service we need the database to tell us two things that most schemas cannot: what a reading was believed to be at a given moment, and where the station actually stood on a given day (since that is the reason for the correction in the first place).
These are questions about two different clocks, and the rest of this chapter is about keeping both of them.

The station archive is the course's running example ([](#course-databases-running-example)): about 800 stations measuring the daily maximum temperature across Spain since 1950, with corrections arriving years after the reading.
This chapter serves stage 2 (*Records*) and stage 5 (*Return levels*) of it ([](#tbl-course-databases-stages)).
It builds on the tables of [chapter 2](#course-databases-ch2-built), on events and lineage keys from [chapter 8](#course-databases-ch8), and on transactions from [chapter 17](#course-databases-ch17), since a correction has to happen all at once or not at all.

(course-databases-ch18-built-two-clocks)=
## Two clocks

The first clock is **valid time**, which is when a fact was true in the world.
Valencia's station stood at one site from 1950 and at another from June 1998 (the move is illustrative, like every number in this chapter).
Somebody who knows the station's history writes this down, so valid time is data like any other column, and we store it as a range: `[1950-01-01, 1998-06-01)` for the first site and `[1998-06-01, )` for the second, where the missing upper bound means "until further notice".

The second clock is **recorded time** (also called *transaction time*), which is when the database held a given version of a row.
Nobody types it in; the database stamps it as changes happen.
The July 1997 readings were held as raw values from the day they were loaded until March 2026, and as homogenised values since then.

Keeping both clocks is called **bitemporal** storage, and it is what lets us answer the health service.
"What was Valencia's July 1997 Tmax, as the archive said on 31 December 2025?" fixes the recorded time and reads the raw values; the same question for today reads the corrected ones.

It's worth saying what does *not* need either clock.
A computed product, like a map of 50-year return levels, is never edited in place: when the method improves we write a new version beside the old one, and each version names what it was made from.
So history is only needed for what changes in place, which in this archive means station metadata, readings under correction and quality verdicts ([chapter 19](#course-databases-ch19-built)).

(fig-course-databases-ch18-built-two-clocks)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch18/two_clocks-light.svg
:class: gs-only-light
:alt: Two timelines. Above, valid time: station 8416Y stood at site 1 from 1950 to June 1998 and at site 2 since, and a query for 12 July 1995 finds site 1. Below, recorded time for the July 1997 readings: the raw version was believed from 2025 until the homogenisation of 1 March 2026, the homogenised version since; the 2025 release reads raw and counts 10 days at or above 35 °C, a read today counts 5.
```

```{image} ../images/course_databases_ch18/two_clocks-dark.svg
:class: gs-only-dark
:alt: Two timelines. Above, valid time: station 8416Y stood at site 1 from 1950 to June 1998 and at site 2 since, and a query for 12 July 1995 finds site 1. Below, recorded time for the July 1997 readings: the raw version was believed from 2025 until the homogenisation of 1 March 2026, the homogenised version since; the 2025 release reads raw and counts 10 days at or above 35 °C, a read today counts 5.
```
:::

:::{div}
:class: gs-figcap
The two clocks of the station archive. Valid time (above) is when something was true in the world: the station's two sites, one row each, never overlapping, so a date has one answer. Recorded time (below) is when the archive held a version of the July 1997 readings, marked in red above: raw until the homogenisation of 1 March 2026, corrected since. A read names its moment on the lower axis, which is why the 2025 report and today's read can both be right. The numbers are the chapter's build output, on illustrative readings.
:::
::::

(course-databases-ch18-built-valid)=
## Valid time: where the station stood

We give the station's sites a table of their own, with the range as a column.
The interesting part is the last line, an exclusion constraint, which is a generalisation of `UNIQUE`: instead of "no two rows have equal keys", it says "no two rows for the same station have overlapping ranges".
With it, the database itself refuses a history in which the station stands in two places on the same day.

```python
# Shapes: one station; one row per site it has stood on

# sites with valid time v = [v₀, v₁); no overlap for one station   [°, m]
with postgres.cursor() as cur:
    cur.execute("""
    CREATE EXTENSION IF NOT EXISTS btree_gist;
    CREATE TABLE archive.station_site (
        station_key integer NOT NULL REFERENCES archive.station,
        lat         double precision NOT NULL,
        lon         double precision NOT NULL,
        elevation_m double precision NOT NULL,
        valid       daterange NOT NULL,
        EXCLUDE USING gist (station_key WITH =, valid WITH &&)
    )""")

    # the two sites of 8416Y
    cur.execute("""
    INSERT INTO archive.station_site VALUES
        (1, 39.480, -0.366, 11, '[1950-01-01, 1998-06-01)'),
        (1, 39.481, -0.341, 13, '[1998-06-01,)')""")

    # where did it stand on 12 July 1995?   (v ∋ d)
    cur.execute("""
    SELECT lower(valid), lat, lon FROM archive.station_site
    WHERE station_key = 1 AND valid @> DATE '1995-07-12'""")
```

The `btree_gist` extension is there because the constraint mixes an equality (`=` on the station) with a range operator (`&&`, "overlaps"), and PostgreSQL needs it to index both in one place.
Asking for 12 July 1995 returns the first site, at 39.480° N, 0.366° W, and trying to insert a third site that overlaps the second is refused with an exclusion violation.
So the question "where was the station on that day" is now a single filter, and the database guarantees it has one answer.

(course-databases-ch18-built-recorded)=
## Recorded time: what we believed, and when

Readings are corrected in bulk (a whole series at once), so we keep their recorded time on the rows themselves.
Each reading carries a range `recorded`, which starts when that version was written and stays open until a later version replaces it.
The exclusion constraint now says that for one station and one day, two versions never overlap in recorded time, which is exactly "one belief at a time".

```python
# readings with recorded time ρ = [τ₀, τ₁); one belief per (s, d) at any τ   [°C]
with postgres.cursor() as cur:
    cur.execute("""
    CREATE TABLE archive.tmax_history (
        station_key integer NOT NULL REFERENCES archive.station,
        date        date NOT NULL,
        tmax        double precision NOT NULL,
        version     text NOT NULL,                     -- 'raw', 'homog-2026'
        recorded    tstzrange NOT NULL DEFAULT tstzrange(clock_timestamp(), NULL),
        EXCLUDE USING gist (station_key WITH =, date WITH =, recorded WITH &&)
    )""")
```

Reading the archive "as of" a moment then follows from one idea.
Write $c_1, \dots, c_n$ for the successive versions of one row, each written at a recorded time $\tau_i$ and holding the values $r_i$.
The row as it stood at a time $t$ is the latest version written at or before $t$:

```{math}
:label: eq-course-databases-ch18-built-as-of
\mathrm{row}(t) = r_{i^*}, \qquad i^* = \arg\max_i \{\, \tau_i : \tau_i \le t \,\}
```

where the $\arg\max$ picks the index of the last version that already existed at $t$.
Intuitively, we rewind the row's history to $t$ and read whatever was there.
When each version carries its own range, as here, this is simply the version whose range contains $t$, so the "as of" read becomes the filter `recorded @> t`.

Now the homogenisation.
For every reading before the 1998 move, we close the open version at the correction time $\tau_c$ (1 March 2026) and insert a new version with $T_{\max} - \delta$, where $\delta = 0.6$ °C is the correction, valid in recorded time from $\tau_c$ onwards.
The two statements run in one transaction, because a reader in between would otherwise see a day with no current version at all.

```python
# the correction, all or nothing: close ρ at τ_c, then insert T_max − δ from τ_c   [°C]
with postgres.cursor() as cur:
    cur.execute("""
    BEGIN;
    UPDATE archive.tmax_history
    SET recorded = tstzrange(lower(recorded), '2026-03-01')
    WHERE station_key = 1 AND date < DATE '1998-06-01' AND upper_inf(recorded);
    INSERT INTO archive.tmax_history (station_key, date, tmax, version, recorded)
    SELECT station_key, date, tmax - 0.6, 'homog-2026', tstzrange('2026-03-01', NULL)
    FROM archive.tmax_history
    WHERE station_key = 1 AND date < DATE '1998-06-01'
      AND upper(recorded) = '2026-03-01';
    COMMIT;
    """)

    # mean T_max of July 1997 as recorded at t   [°C]
    as_of = """
    SELECT avg(tmax), min(version) FROM archive.tmax_history
    WHERE station_key = 1 AND date BETWEEN '1997-07-01' AND '1997-07-31'
      AND recorded @> %s::timestamptz"""
    cur.execute(as_of, ["2025-12-31"])
    cur.execute(as_of, ["2026-12-11"])
```

With illustrative readings between 31 and 36 °C, the mean for July 1997 is 33.45 °C as recorded on 31 December 2025 (version `raw`) and 32.85 °C as recorded today (version `homog-2026`).
Nothing was deleted: the raw values are still there, closed at the correction, and anybody can read them again by asking for an earlier moment.

(course-databases-ch18-built-audit)=
## Edits by people: an audit trail

Station metadata changes differently.
Nobody corrects a thousand names at once; a curator fixes one station's name or province at a time, through an app or a notebook, and we want to know who did it and when as much as what changed.
For this kind of data I prefer one generic audit table over a recorded range on every table, because a single trigger can serve every table people edit and nobody has to remember to close ranges in their code.

```python
# every change to an audited table, with who and when   [–]
with postgres.cursor() as cur:
    cur.execute("""
    CREATE TABLE audit.row_change (
        id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        table_name  text NOT NULL,
        row_id      text NOT NULL,
        op          char(1) NOT NULL CHECK (op IN ('I', 'U', 'D')),
        new_row     jsonb,
        actor       text NOT NULL DEFAULT coalesce(
                        nullif(current_setting('app.actor', true), ''), session_user),
        recorded_at timestamptz NOT NULL DEFAULT clock_timestamp()
    )""")

    # row(t): the last change at or before t, or nothing if that change was a delete
    cur.execute("""
    CREATE FUNCTION audit.as_of(p_table text, p_row_id text, p_at timestamptz)
    RETURNS jsonb LANGUAGE sql STABLE AS $f$
      SELECT CASE WHEN op = 'D' THEN NULL ELSE new_row END
      FROM audit.row_change
      WHERE table_name = p_table AND row_id = p_row_id AND recorded_at <= p_at
      ORDER BY recorded_at DESC, id DESC
      LIMIT 1
    $f$""")
```

The function `audit.as_of` is equation {eq}`eq-course-databases-ch18-built-as-of` written in SQL: filter to the changes at or before $t$, sort newest first and take one.
The trigger that fills the table (`audit.capture()`, an `AFTER INSERT OR UPDATE OR DELETE` trigger that inserts one row per change) is left out of the block for length.
The `actor` column reads a setting the app puts at the start of each transaction (`SET app.actor = 'curator:ana'`), and falls back to the database user for scripts and pipelines, so a change made from `psql` is still attributed to someone.

In the build, Madrid Retiro is loaded as `Madrid Retiro` and a curator later renames it to `Madrid, Retiro`.
Reading the row as of a moment between the two returns the old name, and the trail shows an insert by `postgres` followed by an update by `curator:ana`.

(course-databases-ch18-built-release)=
## Releases: naming the moment a report read

We can now answer the health service, but only if we know *which moment* the 2025 report read.
So the last piece is a release table.
A release is anything that leaves the building (a report, a map, a dataset with a DOI), and its row stores the recorded time it read the archive at, the code version that produced it and the parameters it used.

```python
# a release: what a published number was read from   [–]
with postgres.cursor() as cur:
    cur.execute("""
    CREATE TABLE archive.release (
        release_id   text PRIMARY KEY,                 -- 'heat-report-2025'
        as_of        timestamptz NOT NULL,
        code_version text NOT NULL,                    -- the git commit
        params       jsonb NOT NULL                    -- {"threshold_c": 35}
    )""")

    # N₃₅(t) = |{d ∈ July 1997 : T_max(d) ≥ 35 °C, as recorded at t}|   [days]
    cur.execute(
        """
    SELECT count(*) FILTER (WHERE h.tmax >= (r.params->>'threshold_c')::float)
    FROM archive.release r
    JOIN archive.tmax_history h ON h.recorded @> %s::timestamptz
    WHERE r.release_id = 'heat-report-2025'""",
        [t],
    )
```

where $N_{35}(t)$ counts the July 1997 days at or above the release's threshold, as the archive recorded them at time $t$.
Run with the release's own `as_of`, it gives 10 days, which is the 2025 report exactly.
Run with today's date, it gives 5.
The correction moved the count this much because the readings sit close to the threshold, which is very typical of heatwave statistics and is also why a report that cannot say which moment it read is very hard to defend.

So the answer to the health service is a sentence rather than an argument: the 2025 report read the archive before the homogenisation of March 2026, and here is the same query at both moments.
Lineage further back (which run read which file, and which file came from which provider) is a graph of runs and products, which [chapter 8](#course-databases-ch8) builds; the release is where that graph meets the people who use the numbers.

(course-databases-ch18-built-tradeoffs)=
## Choosing how to keep history

We used two ways of keeping recorded time, and the choice between them is mostly about who makes the changes.
A recorded range on each row keeps typed columns and makes an "as of" read a plain filter, whereas it asks every writer to close and open ranges correctly inside one transaction, which suits a few well-tested pipelines that correct data in bulk.
An audit table filled by a trigger asks nothing of the writers and serves every table at once, whereas its history is stored as `jsonb` and every read goes through `audit.as_of`, which suits metadata edited one row at a time by people.

There are other options too.
A `_history` table per table gives typed history at the price of one more table to keep in step with every schema change.
System-versioned tables (the SQL:2011 standard) do much the same with standard syntax, but in PostgreSQL they need an extension and give you less control over what is recorded.
And overwriting in place is the cheapest of all, right up until somebody asks about last year's report.
For a seventy-year archive of daily readings the storage cost of keeping every version is small, and I don't think the alternative (numbers nobody can reproduce) is a real option.

(course-databases-ch18-built-pitfalls)=
## Where it goes wrong

The most common mistake is the one-line homogenisation, `UPDATE readings SET tmax = tmax - 0.6`.
It does the correction perfectly and destroys the ability to rebuild anything published before it, so a correction should always close the old version and insert a new one.

A schema with a single `updated_at` column mixes the two clocks.
"The station moved in 1998" is valid time and "we learned in 2026 that it moved in 1998" is recorded time, and one timestamp cannot say both.

Using `now()` for recorded time is a quieter trap.
In PostgreSQL `now()` is the start of the transaction, so every change in one transaction gets the same time and they cannot be put in order; `clock_timestamp()` gives each change its own time, and the identity column breaks any remaining ties.

Lastly, an "as of" read that starts from today's rows misses the rows deleted since.
Asking "which sites covered that day, as of 2025" by filtering the current `station_site` table cannot see a site that was deleted in 2026, whereas the audit table kept the delete, so a complete answer reads from the audit trail.

(course-databases-ch18-built-exercises)=
## Exercises

::::{exercise} When, or what?
:label: ex-course-databases-ch18-built-correction
A curator finds that the 1998 move happened in March, not June. Should the correction change the site rows' `valid` ranges, or end one row and insert another? What does each leave in the history, and which lets a report say what was believed before the correction?
::::

::::{solution} ex-course-databases-ch18-built-correction
:class: dropdown
Change the ranges. The first site's `valid` ends in March and the second's starts in March, in one transaction; shrinking the first range before extending the second keeps the exclusion constraint satisfied at every step. The audit trail keeps the June version, so a report can still say what was believed before. Ending a row and inserting another is the right move when the *thing* changes (a different site), not its dates. So corrections to *when* change ranges, and corrections to *what* end one row and start another.
::::

::::{exercise} The ERA5-Land reissue
:label: ex-course-databases-ch18-built-grid
ERA5-Land is reissued with a fix for 2019–2021. The 2025 report compared the stations with the old version. How do the tables of [chapter 2](#course-databases-ch2-built-pointers) keep both comparisons available, and what does the release row need?
::::

::::{solution} ex-course-databases-ch18-built-grid
:class: dropdown
The reissue is a new `grid_version` row with new `grid_sample` rows, and the old ones stay because the version is part of the sample's key. The release row also needs the grid versions it read, for example a `grid_versions jsonb` column or a `release_input(release_id, dataset, version)` table, so the comparison is rebuilt against the version the report used rather than the newest.
::::

::::{exercise} The disputed date
:label: ex-course-databases-ch18-built-dispute
Write the query that answers "which site was station 1 at on 12 July 1997, as the archive recorded it on 31 December 2025?" using only `station_site` and `audit.row_change`.
::::

::::{solution} ex-course-databases-ch18-built-dispute
:class: dropdown
Read each site row as it stood at the recorded time, then filter by valid time:

```sql
SELECT r.*
FROM (
  SELECT DISTINCT row_id FROM audit.row_change WHERE table_name = 'archive.station_site'
) ids
CROSS JOIN LATERAL audit.as_of('archive.station_site', ids.row_id, '2025-12-31') AS snap
CROSS JOIN LATERAL jsonb_populate_record(NULL::archive.station_site, snap) AS r
WHERE snap IS NOT NULL
  AND r.station_key = 1
  AND r.valid @> DATE '1997-07-12';
```

This needs the site table audited (a trigger on it) and an id per site, which the build's `station_site` does not have yet: add `site_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY`.
::::

(course-databases-ch18-built-second-case)=
## A second case: a disputed notification

In the station archive, corrections come from scientists.
In a monitoring system they also come from the world arguing back, which the [plume watch](#course-databases-plume-watch) shows well.
In March 2027 an operator disputes a methane notification sent on 14 October 2026, saying that the asset had already been sold.

This is the health service's question again, with an asset instead of a station.
*Who operated the asset at the overpass* is valid time, kept on `asset_role` rows with the same exclusion constraint (one operator per asset at a time), and *what did we believe about that when the letter went out* is recorded time, read with `audit.as_of` at the letter's date:

```sql
-- valid time: who operated the asset at the overpass
-- recorded time: as we knew it when the letter went out
SELECT audit.as_of('infra.asset_role', ar.id::text, '2026-10-20')
FROM infra.asset_role ar
WHERE ar.asset_id = $1 AND ar.role = 'operator'
  AND ar.valid @> '2026-10-14T17:25Z'::timestamptz;
```

So the structure carries over unchanged: a range for when something was true, and an audit trail for when it was known.

(course-databases-ch18-built-gave)=
## What the chapter gave back

The archive now keeps both clocks: sites with valid time, readings with recorded time, an audit trail for the metadata people edit, and releases that name the moment they read, so every published number can be rebuilt.
[Chapter 19](#course-databases-ch19-built) adds the rules these tables must obey, and [chapter 21](#course-databases-ch21) gives the gridded products the same kind of versioning with Icechunk snapshots.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch18)) and two concept docs folded into the course earlier the same day: "Relational records", chapter 4 (two kinds of time), and the plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran on PostgreSQL 16.15 with `btree_gist`, on illustrative readings; the numbers quoted are its output. The audit trigger function and the inserts are left out of the blocks for length. The third exercise's query was run on the same database, with a site id and an audit trigger added to `station_site`; the other solutions and the second case were not run.
:::

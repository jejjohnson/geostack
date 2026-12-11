---
title: "Versioning, time travel and lineage: two clocks and a release"
subtitle: "GeoStack · Databases · chapter 18, built · 11 December 2026"
short_title: "18 · Versioning, built"
description: "The eighteenth chapter of the databases course, built. It teaches the two clocks every corrected archive needs, valid time (when a fact was true) and recorded time (when the database believed it), on the Spanish station archive: a station that moved, a homogenisation that changed seventy years of readings, an audit trail for the rows people edit, and a release that names the moment it read. The build runs on PostgreSQL 16 and reproduces a 2025 heat report after a 2026 correction."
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
It takes the card for [versioning, time travel and lineage](#course-databases-ch18) and teaches it on the station archive, whose facts change in two different ways: the world changes (a station moves) and what we know changes (a correction arrives years later).
The build keeps both clocks in PostgreSQL, records who edited what, and shows a 2025 heat report reproduced exactly after a 2026 homogenisation halved its count of hot days.

+++

:::{important} TL;DR
- **Two clocks, kept apart.** *Valid time* is when a fact was true in the world (the station stood here from 1950 to 1998). *Recorded time* is when the database held a belief (we believed this reading until the correction of March 2026).
- **Valid time is data:** a range column, kept consistent by an exclusion constraint so a station never stands in two places on one day.
- **Recorded time is history:** a correction closes the old row's range and opens a new row; nothing is overwritten.
- **People's edits get an audit trail:** one trigger writes every change with who made it and when, and one function reads any row as it stood.
- **A release names the moment it read.** A report that stores its as-of time, code version and parameters can be rebuilt exactly, however the archive has changed since.
- **In the build, the July 1997 count of days at or above 35 °C at Valencia is 10 as the 2025 report read it and 5 today,** after a 0.6 °C correction; both answers are right for their moment.
:::

(course-databases-ch18-built-where)=
## Where the chapter sits

The station archive keeps readings since 1950, and they are not final.
Stations move, instruments change, and homogenisation, the statistical correction of breaks in a series, arrives years after the reading.
A heat report published in 2025 and one published in 2026 can disagree, and both must be reproducible.
This chapter serves stages 2 · *Records* and 5 · *Return levels* ([](#tbl-course-databases-stages)).

It builds on [chapter 8](#course-databases-ch8) (events and lineage keys), [chapter 17](#course-databases-ch17) (transactions) and the tables of [chapter 2](#course-databases-ch2-built).
[Chapter 21](#course-databases-ch21) does the same for arrays, with Icechunk snapshots; [chapter 22](#course-databases-ch22) names time travel in table formats.

(course-databases-ch18-built-concepts)=
## Concepts

(course-databases-ch18-built-two-clocks)=
### Two clocks

In 2027 a health service asks why the 2025 heat report counted more hot days at Valencia in the 1990s than this year's does.
Two questions follow, about different clocks: where was the station, and what did the archive say about those days when the 2025 report was made?

**Valid time** is when a fact was true in the world.
Valencia's station stood at one site from 1950 and at another from June 1998.
It is data, entered by people who know it, stored as a range column named `valid`.

**Recorded time** (also *transaction time*) is when the database held a version of a row.
Nobody types it; the database records it as changes happen.
The 1997 readings were believed as raw values until March 2026, and as homogenised values since.

**Bitemporal** means keeping both.
Then "what was Valencia's July 1997 Tmax, as the archive said on 31 December 2025" has an answer, and so does the same question for today.

**Immutable outputs need neither.**
A computed product (a return-level map) is never edited: a new version writes new rows beside the old. History is for what changes in place: station metadata, readings under correction, quality verdicts.

(course-databases-ch18-built-as-of)=
### Reading a row as it stood

Write $c_1, \dots, c_n$ for the changes to one row, each with a recorded time $\tau_i$ and the row after it, $r_i$.
The row as it stood at time $t$ is the last change at or before $t$:

```{math}
:label: eq-course-databases-ch18-built-as-of
\mathrm{row}(t) = r_{i^*}, \qquad i^* = \arg\max_i \{\, \tau_i : \tau_i \le t \,\}
```

If $c_{i^*}$ is a delete, the row did not exist at $t$.
For tables that carry their recorded range on each row, the same read is a filter: the rows whose range contains $t$.

(course-databases-ch18-built-history)=
### Two ways to keep recorded time

**On the row.**
Each row carries `recorded tstzrange`.
A correction closes the old row's range at the correction time and inserts the new row from that time on, in one transaction.
This suits data that is corrected in bulk, such as a homogenisation of a whole series.

**In an audit table.**
One generic table, `audit.row_change`, receives every insert, update and delete on the tables people edit, written by a trigger with the actor and the time.
This suits metadata edited one row at a time, such as a station's name or province.

**The actor.**
An app sets one setting per transaction, `app.actor`, to the person's identity; the trigger records it, and falls back to the database user for scripts and pipelines.

(course-databases-ch18-built-lineage)=
### Releases and lineage

A number that left the building (a report, a map, a DOI) must say what it was made from.
For data under correction that means four things: the recorded time it read the archive at, the code version, the parameters, and the gridded products' versions ([chapter 2](#course-databases-ch2-built-records)).

A **release** row stores them.
Rebuilding the report is then the same query with the release's as-of time, and a dispute about it becomes a comparison between two moments instead of an argument.
Lineage further back (which run read which file) is a graph of runs and products, the subject of [chapter 8](#course-databases-ch8).

(course-databases-ch18-built-tradeoffs)=
## Trade-offs

:::{table} Ways to keep recorded time.
:label: tbl-course-databases-ch18-built-recorded
| Approach | Gains | Costs |
| --- | --- | --- |
| a recorded range on each row | typed columns; as-of is a filter | every writer must close and open ranges, in one transaction |
| one audit table, filled by a trigger | one table for every edited table; nothing to remember in app code | rows stored as `jsonb`; reads need `audit.as_of` |
| a `_history` table per table | typed history | one more table per table; schema changes twice |
| system-versioned tables (SQL:2011) | standard syntax | an extension in PostgreSQL; less control |
| overwrite in place | simplest; smallest | last year's report can never be rebuilt |
:::

Keeping every version costs storage and makes queries name a time; for a seventy-year archive of daily readings the cost is small and the alternative is irreproducible numbers.

(course-databases-ch18-built-build)=
## The build

::::{exercise} Build
:label: course-databases-ch18-built-build-step
:nonumber:
Give Valencia's station its two sites with valid time; apply a homogenisation of its pre-1998 readings as a bitemporal correction; audit edits to the station table; and reproduce the 2025 heat report after the correction.
::::

::::{solution} course-databases-ch18-built-build-step
:class: dropdown
Write $v = [v_0, v_1)$ for a valid range in days and $\rho = [\tau_0, \tau_1)$ for a recorded range in time.
A site row holds where station $s$ stood during $v$; a reading row holds $T_{\max}(s, d)$ as believed during $\rho$.
The homogenisation subtracts $\delta = 0.6$ °C from every reading before the 1998 move.
$N_{35}(t)$ is the number of July 1997 days with $T_{\max} \geq 35$ °C, as recorded at time $t$.

```python
# Shapes: one station; 2 sites; 31 July days × 2 recorded versions

# valid time: where s stood during v; no two sites overlap for one station   [°, m]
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

    # recorded time: T_max(s, d) as believed during ρ; one belief per (s, d) at a time   [°C]
    cur.execute("""
    CREATE TABLE archive.tmax_history (
        station_key integer NOT NULL REFERENCES archive.station,
        date        date NOT NULL,
        tmax        double precision NOT NULL,
        version     text NOT NULL,                     -- 'raw', 'homog-2026'
        recorded    tstzrange NOT NULL DEFAULT tstzrange(clock_timestamp(), NULL),
        EXCLUDE USING gist (station_key WITH =, date WITH =, recorded WITH &&)
    )""")

    # the correction, in one transaction: close ρ at τ_c, insert T_max − δ from τ_c   [°C]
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

    # row(t) for edited metadata: every change, with who and when   [–]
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
    );
    CREATE FUNCTION audit.as_of(p_table text, p_row_id text, p_at timestamptz)
    RETURNS jsonb LANGUAGE sql STABLE AS $f$
      SELECT CASE WHEN op = 'D' THEN NULL ELSE new_row END
      FROM audit.row_change
      WHERE table_name = p_table AND row_id = p_row_id AND recorded_at <= p_at
      ORDER BY recorded_at DESC, id DESC
      LIMIT 1
    $f$;
    """)
    # (the trigger function audit.capture() inserts one row per change; omitted here)

    # a release: the as-of time, code and parameters a report read with   [–]
    cur.execute("""
    CREATE TABLE archive.release (
        release_id   text PRIMARY KEY,                 -- 'heat-report-2025'
        as_of        timestamptz NOT NULL,
        code_version text NOT NULL,                    -- the git commit
        params       jsonb NOT NULL                    -- {"threshold_c": 35}
    )""")

    # N₃₅(t) = |{d ∈ July 1997 : T_max(d) ≥ 35 °C as recorded at t}|   [days]
    cur.execute(
        """
    SELECT count(*) FILTER (WHERE h.tmax >= (r.params->>'threshold_c')::float)
    FROM archive.release r
    JOIN archive.tmax_history h ON h.recorded @> %s::timestamptz
    WHERE r.release_id = 'heat-report-2025'
    """,
        [release_as_of],
    )
```
::::

What the run shows, on one station with illustrative July 1997 readings between 31 and 36 °C:

:::{table} The build, in numbers.
:label: tbl-course-databases-ch18-built-run
| Check | Result |
| --- | --- |
| the site valid on 12 July 1995 | the 1950–1998 site, 39.480° N, 0.366° W |
| a third site overlapping the second | refused by the exclusion constraint |
| July 1997 mean Tmax, as recorded on 31 Dec 2025 | 33.45 °C (`raw`) |
| the same, as recorded on 11 Dec 2026 | 32.85 °C (`homog-2026`) |
| days at or above 35 °C, at the 2025 release's as-of time | 10 |
| the same query, today | 5 |
| the station's name before a curator's edit, by `audit.as_of` | `Madrid Retiro` |
| the audit trail of that row | insert by `postgres`, update by `curator:ana` |
:::

A 0.6 °C correction halves the count because the readings sit near the threshold, as real heatwave counts do; it is why a report that cannot say which moment it read cannot be defended.

(course-databases-ch18-built-pitfalls)=
## Pitfalls

:::{caution} Overwriting in place
`UPDATE readings SET tmax = tmax - 0.6` is the homogenisation done in one line, and last year's report can never be rebuilt. Close and insert instead.
:::

:::{caution} Valid time and recorded time confused
"The station moved in 1998" is valid time; "we learned in 2026 that it moved in 1998" is recorded time. A table with one `updated_at` column cannot say either.
:::

:::{caution} `now()` for recorded time
`now()` is the start of the transaction, so every change in one transaction gets the same time and cannot be ordered. Use `clock_timestamp()`, and break ties with the identity column.
:::

:::{caution} An as-of query that misses deletions
Reading today's rows whose range covers a moment misses rows deleted since. A full answer to "what did we believe on that day" searches the audit table, which keeps the delete.
:::

(course-databases-ch18-built-exercises)=
## Exercises

::::{exercise} When, or who?
:label: ex-course-databases-ch18-built-correction
A curator finds that the 1998 move happened in March, not June. Should the correction change the site rows' `valid` ranges, or end one row and insert another? What does each leave in the history, and which lets a report say what was believed before the correction?
::::

::::{solution} ex-course-databases-ch18-built-correction
:class: dropdown
Change the ranges: the first site's `valid` ends in March and the second starts in March, in one transaction (the exclusion constraint checks the pair at commit if it is declared `DEFERRABLE`, or the order of the two updates avoids an overlap). The audit trail keeps the June version, so a report can still say what was believed. Ending a row and inserting another is right when the *thing* changes (a different site), not its dates. The rule: corrections to *when* change ranges; corrections to *what* end one row and start another.
::::

::::{exercise} The ERA5-Land reissue
:label: ex-course-databases-ch18-built-grid
ERA5-Land is reissued with a fix for 2019–2021. The 2025 report compared stations with the old version. How do the tables of [chapter 2](#course-databases-ch2-built-build) keep both comparisons available, and what does the release row need?
::::

::::{solution} ex-course-databases-ch18-built-grid
:class: dropdown
The reissue is a new `grid_version` row and new `grid_sample` rows; the old ones stay, because the version is part of the sample's key. The release row needs the grid versions it read, for example a `grid_versions jsonb` column or a `release_input(release_id, dataset, version)` table, so the comparison is rebuilt against the version the report used, not the newest.
::::

::::{exercise} The disputed date
:label: ex-course-databases-ch18-built-dispute
Write the query that answers: "which site was station 1 at on 12 July 1997, as the archive recorded it on 31 December 2025?" using only `station_site` and `audit.row_change`.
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

It needs the site table audited (the trigger on it) and a row id per site, which the build's `station_site` does not yet have: add `site_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY`.
::::

(course-databases-ch18-built-second-case)=
## A second case: a disputed notification

The station archive's corrections come from scientists.
In a monitoring system they also come from the world arguing back, which the [plume watch](#course-databases-plume-watch) shows.

In March 2027 an operator disputes a notification sent on 14 October 2026: the asset, they say, had been sold.
Two questions follow, one per clock.
*Who operated the asset at the overpass* is valid time, kept on `asset_role` rows with an exclusion constraint so one asset has one operator at a time.
*What did we believe about that when the letter went out* is recorded time, read with `audit.as_of` at the letter's date.

```sql
-- valid time: who operated the asset at the overpass
-- recorded time: as we knew it when the letter went out
SELECT audit.as_of('infra.asset_role', ar.id::text, '2026-10-20')
FROM infra.asset_role ar
WHERE ar.asset_id = $1 AND ar.role = 'operator'
  AND ar.valid @> '2026-10-14T17:25Z'::timestamptz;
```

The structure is the station archive's: a range for when it was true, an audit trail for when it was known.

(course-databases-ch18-built-gave)=
## What the chapter gave back

The archive now keeps both clocks: sites with valid time, readings with recorded time, an audit trail for metadata, and releases that name the moment they read.
Every published number can be rebuilt.
[Chapter 19](#course-databases-ch19-built) adds the rules these tables must obey; [chapter 21](#course-databases-ch21) gives the gridded products the same versioning with Icechunk snapshots.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch18)) and two concept docs folded into the course earlier the same day: "Relational records", chapter 4 (two kinds of time), and the plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
The build ran on PostgreSQL 16.15 with `btree_gist`, with illustrative readings; the trigger function and inserts it used are left out of the sketch for length. The third exercise's query was run on the same database, with a site id and an audit trigger added to `station_site`; the other solutions and the second case were not run.
:::

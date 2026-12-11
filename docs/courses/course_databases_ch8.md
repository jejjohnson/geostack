---
title: "Events and detections: definitions, verdicts and lineage"
subtitle: "GeoStack · Databases · chapter 8, built · 11 December 2026"
short_title: "8 · Events, built"
description: "The eighth chapter of the databases course, built. It starts from a journalist asking why the summer of 2022 had 14 heatwave events in one report and 10 in the next, and teaches events as rows on the Spanish station archive: detecting runs of hot days by gaps and islands, storing the definition that made each event, keeping an analyst's verdict as a new row instead of a deletion, and lineage as a graph of runs and products that a recursive query can walk. Every step runs on DuckDB."
label: "course-databases-ch8-built"
date: "2026-12-11"
keywords: ["databases", "events", "gaps and islands", "provenance", "lineage", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The eighth chapter of the [databases](#course-databases) course, built.
It takes the card for [events and detections](#course-databases-ch8) and works through it on the course's station archive, starting from a heatwave count that went from 14 to 10 between two reports and a journalist asking which events disappeared.
Along the way we detect events from daily readings, store the definition that made them, record judgements about them without deleting anything, and keep the lineage that says what every published number was made from.

+++

:::{important} TL;DR
- An event is a row with a place, a time and a size (its marks), derived from the readings by a definition, and the definition is data too: a row with a version, stored with every event it made.
- Runs of consecutive hot days come out of one SQL pattern, gaps and islands: subtract each hot day's position in the sequence from its date, and consecutive days share the result.
- Keeping the events of every definition side by side turns "which events disappeared?" into a query: in the build, the 2023 definition finds 14 events and the 2025 one finds 11, and the three it dropped are the two-day runs.
- An analyst's judgement is a new row, a verdict, never an edit or a deletion; the event it rejects stays, with the reason, so the 2025 report counts 10 and anybody can see why.
- Lineage is two tables, runs and products with the edges between them, and "what was this made from?" is a recursive query that walks them back to the provider's file.
- The build found a trap: a day that appears twice splits a heatwave in two, so a three-day event vanishes under the new definition unless the days are counted with `dense_rank`.
:::

(course-databases-ch8-built-problem)=
## The problem: fourteen events, then ten

In January 2023 the archive's heat report lists 14 heatwave events at three stations (Valencia, Madrid Retiro and Sevilla San Pablo) in the summer of 2022.
In June 2025 the next report, covering the same summer, lists 10.
A journalist writing about the 2022 summer notices and asks a very reasonable question: which four events disappeared, and who decided that they were not heatwaves after all?

Three different things happened between the two reports, and a database that keeps only "the events" cannot tell them apart.
Three things happened in between. The definition changed (in 2024 the team decided an event needs at least three hot days, not two), and an analyst looked at one event and found that the station's radiation screen had been damaged. The 2025 report was also made by a different run, from inputs we would like to be able to name.
So the question for this chapter is how to store events so that every change in a count can be explained, row by row, long after it happened.

The station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 4 (*Events*) ([](#tbl-course-databases-stages)).
It builds on the keys and tables of [chapter 2](#course-databases-ch2-built), and on [chapter 7](#course-databases-ch7) for events that move.
All the data below is illustrative: three stations, one summer, and runs of hot days placed by hand so that the numbers are easy to follow.

(course-databases-ch8-built-events)=
## Events from days: gaps and islands

A **hot day** at a station is a day whose maximum is above that station's 95th percentile of summer maxima over 1981–2010 ($p_{95}$), and a **heatwave event** is a run of consecutive hot days at least as long as the definition asks for.
An event has **marks**, the numbers that describe it: when it started and stopped, how many days it lasted and how hot its hottest day was.
So the event table holds one row per event, and each row says which definition made it and which run wrote it.

Finding runs of consecutive days sounds like a loop, but SQL does it in one pass with a trick called **gaps and islands**.
Write $d_i$ for the dates of a station's hot days in order, and $r_i$ for each one's position in that order (1, 2, 3, …).
The island key of a hot day is

```{math}
:label: eq-course-databases-ch8-built-island
k_i = d_i - r_i
```

where the subtraction is in days.
Intuitively, while hot days follow each other, the date and the position both go up by one, so their difference stays the same; a gap (a day that was not hot) makes the date jump ahead of the position, and the key changes.
Grouping by the key then gives one group per run, and keeping the groups with at least the definition's number of days gives the events:

```python
# Shapes: N_o station-days; N_e events

# k_i = d_i − r_i: consecutive hot days share an island   [days]
# an event: an island of at least min_days hot days, with its marks   [days, °C]
duckdb.execute(
    """
INSERT INTO event (station, start_date, stop_date, duration_days, peak_c,
                   definition_id, run_id)
WITH hot AS (
    SELECT t.station, t.date, t.tmax,
           t.date - CAST(row_number() OVER (PARTITION BY t.station ORDER BY t.date)
                         AS INTEGER) AS island
    FROM tmax t JOIN p95 USING (station)
    WHERE t.tmax > p95.p95
)
SELECT station, min(date), max(date), count(*), max(tmax), d.definition_id, ?
FROM hot, definition d
WHERE d.definition_id = ?
GROUP BY station, island, d.definition_id, d.min_days
HAVING count(*) >= d.min_days
""",
    [run_id, definition_id],
)
```

The event table's natural key is (station, start date, definition), so running a definition twice cannot duplicate its events ([chapter 2](#course-databases-ch2-built-identity)), and the `run_id` column says which run wrote each row.
Run on the illustrative summer, the 2023 definition finds 14 events across the three stations.

(fig-course-databases-ch8-built-events)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch8/events-light.svg
:class: gs-only-light
:alt: Summer 2022 at three stations, one cell per day with hot days filled. Under each station the events of definition v1 (at least two hot days) and v2 (at least three). Valencia's two two-day runs and Madrid's one are events under v1 and dashed under v2; Sevilla's six-day June event is crossed out under v2, rejected as a sensor fault.
```

```{image} ../images/course_databases_ch8/events-dark.svg
:class: gs-only-dark
:alt: Summer 2022 at three stations, one cell per day with hot days filled. Under each station the events of definition v1 (at least two hot days) and v2 (at least three). Valencia's two two-day runs and Madrid's one are events under v1 and dashed under v2; Sevilla's six-day June event is crossed out under v2, rejected as a sensor fault.
```
:::

:::{div}
:class: gs-figcap
The illustrative summer of 2022, one cell per day. Each run of hot days is an island; the definition decides which islands are events. The 2023 definition (v1, at least two days) finds 14 and the 2025 one (v2, at least three) finds 11, and the three it does not count are the two-day runs, dashed. Sevilla's June event is still an event under v2, but an analyst's verdict rejects it.
:::
::::

(course-databases-ch8-built-definitions)=
## The definition is data

Now the first part of the journalist's question.
If the definition lived only in the detection script (a `3` somewhere in the code), the 2023 events would have been overwritten by the 2025 ones and nobody could say what changed.
So we store the **definition** as a row of its own, with a version name, its parameters and the date it was adopted, and every event points at the definition that made it:

```python
# a definition: the rule that turns hot days into events   [days, percentile]
duckdb.sql("""
CREATE TABLE definition (
    definition_id VARCHAR PRIMARY KEY,         -- 'hw-def-v1'
    min_days      INTEGER NOT NULL,            -- a run must last at least this
    percentile    INTEGER NOT NULL,            -- of summer Tmax, 1981–2010
    adopted       DATE    NOT NULL
);
INSERT INTO definition VALUES ('hw-def-v1', 2, 95, DATE '2021-05-01'),
                              ('hw-def-v2', 3, 95, DATE '2024-05-01');
""")
```

Because the detection query reads `min_days` from this table, the same query serves both versions, and the events of both live side by side in one table.
Running the 2025 definition gives 11 events, and "which events did v1 find that v2 did not?" is now a plain anti-join:

```python
# events of v1 with no event of v2 at the same station and start   [–]
duckdb.sql("""
SELECT a.station, a.start_date, a.duration_days FROM event a
WHERE a.definition_id = 'hw-def-v1' AND NOT EXISTS (
    SELECT 1 FROM event b WHERE b.definition_id = 'hw-def-v2'
      AND b.station = a.station AND b.start_date = a.start_date)
""")
```

It returns three rows, Valencia on 12 June and 25 August and Madrid on 30 July, each two days long.
So three of the four missing events are explained by the definition, and the explanation is in the data rather than in somebody's memory of a meeting in 2024.

(course-databases-ch8-built-verdicts)=
## Verdicts are new rows

The fourth event is a different story.
Sevilla's six-day event in June 2022 is a heatwave under both definitions, but in March 2025 an analyst, checking the station's maintenance log, found that its radiation screen had been damaged that month and that the readings ran warm.
The tempting fix is to delete the event (or the readings), and it would make the 2025 count right while destroying the evidence: the next person to look would see a gap and no reason for it.

Instead, a judgement about an event is a **verdict**, a row of its own with the event it is about, the decision, the reason, who decided and when.
Events are append-only; verdicts accumulate, and the latest verdict on an event is its current status:

```python
# a verdict: a judgement about an event, never an edit of it   [–]
duckdb.sql("""
CREATE TABLE verdict (
    event_id   INTEGER NOT NULL REFERENCES event,
    verdict    VARCHAR NOT NULL CHECK (verdict IN ('confirmed', 'rejected')),
    reason     VARCHAR,
    decided_by VARCHAR NOT NULL,
    decided_at TIMESTAMP NOT NULL
)""")

# the count a report publishes: one definition, the latest verdict not 'rejected'   [events]
report_count = """
SELECT count(*) FROM event e
WHERE e.definition_id = ?
  AND coalesce((SELECT v.verdict FROM verdict v WHERE v.event_id = e.event_id
                ORDER BY v.decided_at DESC LIMIT 1), 'unreviewed') <> 'rejected'
"""
```

With the analyst's rejection recorded, the 2025 report's count under v2 is 10, and the 2023 report's count (v1, read before any verdict existed) is still 14.
The rejected event is still in the table, with its six days and the reason "sensor fault: screen damaged, readings warm", so the journalist's fourth event has an answer with a name and a date on it.
This is the same idea as the quality verdicts of [chapter 19](#course-databases-ch19-built-verdicts), applied to derived events instead of readings, and it is what machine learning people call a label with provenance.

(course-databases-ch8-built-lineage)=
## Lineage: what was this made from?

The journalist has one more question, which is the one people usually ask last and most need: what exactly was the 2025 report made from?
A family tree stores people and parent links, and never "great-grandparent", because you can walk the links.
**Lineage** is stored the same way, as a graph with two kinds of node: **products**, things that exist (a provider's file, a table of readings, a set of events, a report), and **runs**, things that happened (one execution of one recipe).
The edges say which products each run read and which it wrote:

```python
# lineage: runs, products, and an edge per input or output   [–]
duckdb.sql("""
CREATE TABLE run (run_id VARCHAR PRIMARY KEY, recipe VARCHAR NOT NULL,
                  status VARCHAR NOT NULL, started_at TIMESTAMP NOT NULL);
CREATE TABLE product (product_id VARCHAR PRIMARY KEY, kind VARCHAR NOT NULL);
CREATE TABLE run_io (
    run_id     VARCHAR NOT NULL REFERENCES run,
    product_id VARCHAR NOT NULL REFERENCES product,
    role       VARCHAR NOT NULL CHECK (role IN ('input', 'output')),
    PRIMARY KEY (run_id, product_id, role)
)""")
```

Write $P$ for the products, $R$ for the runs and $E \subseteq R \times P \times \{\mathrm{in}, \mathrm{out}\}$ for the edges.
The products upstream of a product $p$ are the smallest set $U(p)$ with

```{math}
:label: eq-course-databases-ch8-built-upstream
U(p) = \{\, q : \exists\, r \in R,\ (r, p, \mathrm{out}) \in E,\ (r, q, \mathrm{in}) \in E \,\} \;\cup \bigcup_{q \in U(p)} U(q)
```

where the first set is what the run that wrote $p$ read, and the union repeats the step for each of those.
Intuitively, we step from a product to the run that wrote it, then to that run's inputs, and keep going until we reach products nothing wrote, which came from outside.
In SQL that is a recursive query:

```python
# U(p): every product upstream of the 2025 report, with how many runs back   [–]
duckdb.sql("""
WITH RECURSIVE up(product_id, depth) AS (
    SELECT 'heat-report-2025', 0
    UNION
    SELECT i.product_id, up.depth + 1
    FROM up
    JOIN run_io o ON o.product_id = up.product_id AND o.role = 'output'
    JOIN run_io i ON i.run_id = o.run_id AND i.role = 'input'
)
SELECT product_id, min(depth) AS depth FROM up WHERE depth > 0
GROUP BY product_id ORDER BY depth, product_id
""")
```

For the 2025 report it returns the v2 events one run back, the 2022 readings and the 1981–2010 percentiles two runs back, and AEMET's summer file and the 1981–2010 readings three runs back.
So the journalist's last question has a complete answer too, and so does the reverse one ("which reports used the 2022 file?"), by walking the same edges forwards.

The same tables also answer a question pipelines ask every day: what has the new definition not processed yet?
"Processed" is not a flag on the readings but a fact in the graph, a succeeded run of that recipe that read them, so when the 2023 and 2024 readings arrive the query returns exactly those two and nothing has to be reset.

(course-databases-ch8-built-tradeoffs)=
## Choosing what to keep

Keeping every event of every definition, with verdicts beside them, costs storage and makes every count name its definition and its verdict policy, whereas overwriting events with the latest run is cheaper and makes the 2023 report impossible to explain.
For an archive this size the storage is a few thousand rows a year, and I would keep everything.

For lineage, two tables in the records database join with everything else (events, verdicts, reports) and are backed up with them, whereas a graph database walks deep chains faster but becomes a second source of truth to keep in step.
The orchestrator's own run history is free, but it is pruned and specific to the tool, and we cannot join it with the events it produced. OpenLineage events sent to a collector are a standard, at the price of another service to run.
For a project like this one the two tables are enough, and the recursive query stays fast as long as chains are tens of runs deep, not thousands.

(course-databases-ch8-built-pitfalls)=
## Where it goes wrong

The build found the first pitfall.
Gaps and islands numbers *rows*, not days, so if a day appears twice (two providers' readings for 25 July at Valencia, loaded into a table without the primary key of [chapter 2](#course-databases-ch2-built-identity)), the positions run ahead of the dates and the island splits.
In the build, Valencia's three-day event of 24 to 26 July became two islands of two rows each, so v2 lost it entirely and v1 would have counted two events.
Numbering the days with `dense_rank()` over the date (equal dates get equal numbers) keeps the island whole, and a primary key on (station, date) stops the duplicate getting in at all.

Deleting flagged events is the second.
It makes today's count right and every earlier report unexplainable, so record a verdict instead and let the reports choose their policy.

Events stored without their definition are the third.
A table of events with no `definition_id` mixes the output of every rule ever used, and once the rule changes the table means nothing; the definition and the run belong on every row.

Lastly, a `processed` flag on the readings answers "done" for one recipe only, so the day the definition changes, every summer is still marked done and nothing reruns.
Keeping the answer in the lineage graph keeps it right as recipes change.

(course-databases-ch8-built-exercises)=
## Exercises

::::{exercise} Events across a definition change
:label: ex-course-databases-ch8-built-match
The anti-join above matches events of v1 and v2 by station and start date. Find an event it would wrongly report as dropped if v2 also raised the percentile from 95 to 97, and write a better match.
::::

::::{solution} ex-course-databases-ch8-built-match
:class: dropdown
With a higher threshold, the first hot day of a v1 event may no longer be hot, so the v2 event covering the same days starts a day later and the match on start date fails, although the heatwave is still there. Match on overlap instead: two events at the same station are the same heatwave if their date ranges overlap, `b.start_date <= a.stop_date AND a.start_date <= b.stop_date`. An event of v1 overlapping no event of v2 was dropped; one overlapping two was split.
::::

::::{exercise} The verdict that changes its mind
:label: ex-course-databases-ch8-built-flip
In 2026 the station's maintenance log turns out to be wrong about the date, and a second analyst confirms Sevilla's June event. What rows change, and what does each report count afterwards?
::::

::::{solution} ex-course-databases-ch8-built-flip
:class: dropdown
No row changes: a new verdict row is inserted, `confirmed`, with its reason, its analyst and its time. The report query takes the latest verdict, so a report read after the new verdict counts 11 under v2, while the 2025 report, if it stored its as-of time ([chapter 18](#course-databases-ch18-built-release)), can still be rebuilt with its 10 by reading only the verdicts decided before it.
::::

::::{exercise} Upstream and downstream
:label: ex-course-databases-ch8-built-down
Write the query that lists every report that used AEMET's summer 2022 file, however many runs downstream.
::::

::::{solution} ex-course-databases-ch8-built-down
:class: dropdown
The same walk in the other direction: from a product, to the runs that read it, to what those runs wrote.

```sql
WITH RECURSIVE down(product_id) AS (
    SELECT 'aemet-file-2022-summer'
    UNION
    SELECT o.product_id
    FROM down
    JOIN run_io i ON i.product_id = down.product_id AND i.role = 'input'
    JOIN run_io o ON o.run_id = i.run_id AND o.role = 'output'
)
SELECT d.product_id FROM down d JOIN product p USING (product_id)
WHERE p.kind = 'report';
```

On the build's graph it returns `heat-report-2025`.
::::

(course-databases-ch8-built-second-case)=
## A second case: "done" for a detector that changes

The station archive changes its definition once every few years.
A methane monitoring pipeline changes its detector far more often, and it reprocesses old scenes each time, which is where the [plume watch](#course-databases-plume-watch) shows why "done" has to be a query.

The plume watch keeps the same graph, with scenes as products and each detector version as a recipe identified by a hash of its configuration.
Asking which scenes in a list have not been processed by a given recipe is the station archive's question again, with a list of granule ids in place of summers:

```sql
SELECT g.granule_id
FROM unnest($2::text[]) AS g(granule_id)
WHERE NOT EXISTS (
  SELECT 1
  FROM lineage.product p
  JOIN lineage.run_io io ON io.product_id = p.id AND io.role = 'input'
  JOIN lineage.run r ON r.id = io.run_id
  WHERE r.recipe_id = $1 AND r.status = 'succeeded'
    AND p.kind = 'radiance' AND p.stac_item_id = g.granule_id
);
```

It uses `NOT EXISTS` rather than `NOT IN`, because if the subquery ever returned a NULL, `NOT IN` would return no rows at all.
Late arrivals, backfills and a new detector all reduce to this one query, so the pipeline never needs to reset a flag, and the structure is exactly the station archive's.

(course-databases-ch8-built-gave)=
## What the chapter gave back

The archive now has events with their marks, the definition and run that made each one, verdicts that judge them without erasing them, and a lineage graph from every report back to the provider's files, so any change in a count can be explained row by row.
[Chapter 13](#course-databases-ch13-built) ranks and aggregates these events, and [chapter 18](#course-databases-ch18-built) adds the clocks that let a report be rebuilt as it was read.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch8)) and the concept doc folded into the course earlier the same day, "Relational records", chapter 5 (lineage as a graph in tables), with its plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran on DuckDB 1.5.6 with the illustrative summer shown in the figure; the numbers quoted are its output, including the split island. The figure is drawn by `docs/images/course_databases_ch8/make_svgs.py` from the same runs. The third exercise's query ran on the same database; the second case's SQL (PostgreSQL) was not run.
:::

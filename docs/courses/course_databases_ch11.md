---
title: "Query processing: the same question, forty times slower"
subtitle: "GeoStack · Databases · chapter 11, built · 11 December 2026"
short_title: "11 · Query processing, built"
description: "The twelfth chapter of the databases course, built. It starts from a training-set build in pandas that took 4.3 s for a question DuckDB answered in 38 ms, because pandas ran the joins in the order they were written; and it teaches query processing on the station archive: relational algebra and push-down, reading a plan with EXPLAIN, the three join algorithms, cardinality estimates and stale statistics, and a function on an indexed column that turns the index off. Every step runs with DuckDB, pandas and PostgreSQL 16 on illustrative data."
label: "course-databases-ch11-built"
date: "2026-12-11"
keywords: ["databases", "query processing", "query plans", "EXPLAIN ANALYZE", "join algorithms", "push-down", "statistics", "DuckDB", "PostgreSQL"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The twelfth chapter of the [databases](#course-databases) course, built.
It takes the card for [query processing](#course-databases-ch11) and works through it on the Spanish station archive, starting from a feature pipeline that ran a hundred times longer in pandas than the same question in SQL.
Along the way we write the question in relational algebra, read the plan DuckDB chose, force PostgreSQL through its three join algorithms, watch a function on an indexed column turn the index off, and see what stale statistics do to an estimate.

+++

:::{important} TL;DR
- SQL says what you want and the planner decides the order; pandas runs exactly the order you wrote, so in pandas you are the planner.
- "Days above 44 °C at Andalucían stations during a heatwave event" took 4.3 s in pandas joined first (largest intermediate 14,555,068 rows) and 101 ms filtered first (10,044 rows); DuckDB ran both SQL versions in about 38 ms with the same plan, filters pushed into the scans.
- PostgreSQL has three ways to join: on one self-join, hash join took 766 ms, merge join 546 ms, nested loop 2,920 ms; the planner's choice is a guess from statistics.
- `date_part('year', date) = 2022` on an indexed `date` column read the whole table (149 ms); the same filter as a range used the index (3 ms).
- After 3 million rows arrived unanalysed, PostgreSQL estimated 3,990 rows for a query that returned 3,000,000; `ANALYZE` fixed the estimate.
:::

(course-databases-ch11-built-problem)=
## The problem: a feature build that crawled

A student building a training set for a heatwave model needed every station-day above 44 °C in Andalucía that fell inside a heatwave event, with the event attached.
The pandas pipeline merged the observations with the stations, merged the result with the events, then filtered, which is the order the question reads in English.
On our illustrative archive (800 stations, 34 years, 9,935,200 observations, 1,172 events) it took 4.3 s, and a colleague's SQL for the same question took 38 ms.
The student asked why the database was faster with the same data and the same answer, and how to find out what it had done differently.

The card says you say what you want and the database decides how to get it, and that reading the route it chose, the plan, is how you find out why a query is slow.
So the question for this chapter is how a database turns a query into a plan, and how we read that plan when something is slow.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 4 (*Events*) ([](#tbl-course-databases-stages)).
It builds on [chapter 1](#course-databases-ch1-built) for the operations themselves and [chapter 8](#course-databases-ch8-built) for heatwave events, which here are runs of three or more days at or above 40 °C.
Every number below comes from running the steps with DuckDB 1.5, pandas 3.1 and PostgreSQL 16 on one laptop-sized machine, so the timings are illustrative and their ratios are the point.

(course-databases-ch11-built-algebra)=
## A query is an expression

A database reads a query in three steps: it **parses** the text into a tree of relational operators, **plans** an order and an algorithm for each operator, and **executes** the plan.
The operators are the ones of [chapter 1](#course-databases-ch1-built): selection σ (keep rows), projection π (keep columns) and join ⋈.
The student's question, written as the English reads, is

$$
\sigma_{\text{comunidad} = \text{Andalucía} \,\wedge\, \text{tmax} > 44}\big( (O \bowtie S) \bowtie_{\text{date} \in [\text{start}, \text{stop}]} E \big),
$$ (eq-course-databases-ch11-built-joinfirst)

where $O$ is the observations, $S$ the stations and $E$ the events.
Intuitively, it joins everything and throws most of it away at the end.

Relational algebra has **equivalence rules** that let the planner rewrite this tree without changing its answer, and the most useful one is **predicate push-down**: a selection that mentions only one table's columns can move below the join, onto that table.
Pushed down, the same question becomes

$$
\big(\sigma_{\text{tmax} > 44}(O) \bowtie \sigma_{\text{comunidad} = \text{Andalucía}}(S)\big) \bowtie_{\text{date} \in [\text{start}, \text{stop}]} E,
$$ (eq-course-databases-ch11-built-filterfirst)

which filters each table first and joins only what is left.
**Projection push-down** does the same for columns, so a scan reads only the columns the query uses, which in a columnar file is most of the saving.

(course-databases-ch11-built-plans)=
## Reading a plan

We wrote both versions in SQL, the join-first one as the student had, and asked DuckDB for its plan with `EXPLAIN`:

```python
# Shapes: N_o = 9,935,200 observations; N_s = 800 stations; N_e = 1,172 events

# σ_{Andalucía ∧ tmax > 44}((O ⋈ S) ⋈ E), written join-first   [rows]
join_first = """
    SELECT o.* FROM tmax o JOIN stations s USING (station_id)
    JOIN events e ON o.station_id = e.station_id
                 AND o.date BETWEEN e.start AND e.stop
    WHERE s.comunidad = 'Andalucía' AND o.tmax > 44"""
plan = duckdb.sql("EXPLAIN " + join_first)
```

Both versions returned the same 121 rows in about 38 ms, and their plans were the same apart from one extra projection, because the planner had pushed both filters into the scans: the scan of `tmax` carried `tmax>44.0` and the scan of `stations` carried `comunidad='Andalucía'` ([the figure below](#fig-course-databases-ch11-built-plan)).
It also chose the join order itself, joining the 115 Andalucían stations to the events first (about 168 rows) and probing that small table with the filtered observations.
A plan is read from the leaves up: each box is an operator, its children feed it, and the number under it is the planner's **cardinality estimate**, how many rows it expects to come out.

(fig-course-databases-ch11-built-plan)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch11/plan-light.svg
:class: gs-only-light
:alt: On the left, the plan DuckDB chose for the question: scans of tmax filtered to above 44 °C, of events, and of stations filtered to Andalucía, with the stations joined to the events first and the result joined to the observations by hash joins, each box labelled with its estimated rows. On the right, the two orders written in pandas, with the largest intermediate of each on a logarithmic bar: 14.6 million rows joined first, 10 thousand filtered first, and their times.
```

```{image} ../images/course_databases_ch11/plan-dark.svg
:class: gs-only-dark
:alt: On the left, the plan DuckDB chose for the question: scans of tmax filtered to above 44 °C, of events, and of stations filtered to Andalucía, with the stations joined to the events first and the result joined to the observations by hash joins, each box labelled with its estimated rows. On the right, the two orders written in pandas, with the largest intermediate of each on a logarithmic bar: 14.6 million rows joined first, 10 thousand filtered first, and their times.
```
:::

:::{div}
:class: gs-figcap
The same question as DuckDB planned it (left), with the filters inside the scans and the smallest join first, and as pandas ran it in the two orders it was written (right). The estimates are DuckDB's; the row counts on the right are what pandas built.
:::
::::

pandas has no planner, so the order written is the plan.
We timed both orders: joined first, as the student wrote it, it built an intermediate of 14,555,068 rows (every observation paired with every event of its station) and took 4.3 s; filtered first, the largest intermediate was 10,044 rows and it took 101 ms.
So the student's fix was not SQL, it was to push the filters down by hand, which in pandas means filtering each frame before the merge.
I find it useful to write the algebra of a slow pandas pipeline on paper once; the expensive step is usually the one with the largest intermediate.

(course-databases-ch11-built-joins)=
## Three ways to join

A join can run three ways, and the planner picks one per join from its estimates.
A **nested loop** takes each row of one input and looks for matches in the other, which is cheap when the outer side is tiny or the inner side has an index on the key, and quadratic otherwise.
A **hash join** builds a hash table on the smaller input's key and streams the larger one past it, linear in both and hungry for memory.
A **sort-merge join** sorts both inputs on the key (or reads them sorted from an index) and walks them together, which suits inputs that are already in order.

PostgreSQL lets us switch algorithms off to see what each costs.
We loaded the observations from 2015 on (2,922,400 rows) with an index on `date`, and paired each July 2022 day with the day before at the same station:

```python
# Shapes: N_o = 2,922,400 observations from 2015; July 2022 = 24,800 of them

# O_a ⋈_{station, date − 1} O_b, three algorithms   [rows]
q = """SELECT count(*) FROM tmax a JOIN tmax b
         ON b.station_id = a.station_id AND b.date = a.date - 1
       WHERE a.date BETWEEN '2022-07-01' AND '2022-07-31'"""
pg.execute("SET enable_hashjoin = off")
pg.execute("EXPLAIN (ANALYZE) " + q)
```

The planner chose a parallel hash join (766 ms); with hash joins off it fell back to a merge join (546 ms), and with merge joins off too, to a nested loop (2,920 ms).
The planner's choice was not the fastest here, which is the honest lesson: it picks by estimated cost, and its estimates and cost model are approximations.
Switching algorithms off is for diagnosis only; the fix for a bad choice is usually better statistics or a better index, not a setting.

(course-databases-ch11-built-estimates)=
## Estimates come from statistics

The planner estimates cardinalities from **statistics** that `ANALYZE` gathers: per column, the number of distinct values, the most common values and a histogram.
When the data changes and the statistics do not, the estimates go wrong.
We made a table of 200,000 readings from 800 stations, analysed it, then streamed in 3 million readings from one new station, S999, and asked for its mean (with parallel workers off, to keep the plans simple):

```python
# Shapes: 200,000 readings analysed; 3,000,000 added for S999 afterwards

# avg(temp) over σ_{station = S999}(F), before and after ANALYZE   [°C]
plan = pg.execute(
    "EXPLAIN (ANALYZE) SELECT avg(temp) FROM feed WHERE station_id = 'S999'"
)
```

With the stale statistics the planner estimated 3,990 rows, chose a bitmap index scan built for a few thousand rows, and got 3,000,000 (266 ms); after `ANALYZE` it estimated 3,000,747 and chose a sequential scan (241 ms).
On this one table the wrong plan cost only 10 %, and the estimate was 750 times too small; inside a larger query the same estimate would have picked a nested loop over that station, which is where stale statistics hurt.
PostgreSQL's autovacuum analyses tables after enough changes, but a bulk load followed at once by queries can beat it, so a loading pipeline ends with `ANALYZE`.

(course-databases-ch11-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: pandas running in the written order, joining before filtering, 40 times slower than filtering first.

The classic one in SQL is a function on an indexed column.
`WHERE date_part('year', date) = 2022 AND date_part('month', date) = 7` asks the same thing as `WHERE date >= '2022-07-01' AND date < '2022-08-01'`, but the index is on `date`, not on `date_part('year', date)`, so the first form read the whole table in a parallel sequential scan (149 ms) and the second used the index in a bitmap heap scan (3 ms).
Write filters on the bare column, or build an index on the expression you filter by.

Stale statistics are the third, as above: a wrong estimate is invisible in the result and visible only in the plan.
And trusting `EXPLAIN` alone is the fourth, since it shows estimates; `EXPLAIN ANALYZE` runs the query and puts the actual rows beside them, and the first operator where the two disagree by orders of magnitude is where to look.

(course-databases-ch11-built-tradeoffs)=
## Declarative or explicit

SQL hands the order to a planner, which is usually better than us at choosing it and occasionally wrong in ways we have to read a plan to see; pandas hands it to us, which is predictable and as fast as our own order.
Polars' lazy frames and DuckDB on top of pandas frames sit between the two, writing pandas-like code and planning it.
For feature builds I prefer to write the joins in SQL (or a lazy frame) and keep pandas for the small result, and we end every bulk load with `ANALYZE`.

(course-databases-ch11-built-exercises)=
## Exercises

::::{exercise} Push it down by hand
:label: ex-course-databases-ch11-built-pandas
Rewrite the student's pandas pipeline filter-first, and say which intermediate decides its cost.
::::

::::{solution} ex-course-databases-ch11-built-pandas
:class: dropdown
Filter the stations to Andalucía, filter the observations to `tmax > 44` and to those stations (`isin`), merge with the events on `station_id`, then keep rows with `start ≤ date ≤ stop`. The merge with the events decides the cost, since each surviving observation pairs with every event of its station before the date filter: 10,044 rows in the build, against 14,555,068 when nothing was filtered first. This ran in the build (101 ms).
::::

::::{exercise} An index for the month filter
:label: ex-course-databases-ch11-built-expr
A dashboard insists on `WHERE date_part('month', date) = 7` for every July across years. What index serves it, and what does it cost?
::::

::::{solution} ex-course-databases-ch11-built-expr
:class: dropdown
An expression index, `CREATE INDEX ON tmax ((date_part('month', date)))`, which the planner can use when the query's expression matches it exactly. It costs space and slower inserts, and July is a twelfth of the table, so the planner may still prefer a sequential scan; a column `month` filled at load time, or a partition by month, are the alternatives. This was not run.
::::

::::{exercise} Where the estimate breaks
:label: ex-course-databases-ch11-built-correlated
The planner estimates `WHERE comunidad = 'Galicia' AND tmax > 40` by multiplying the two selectivities. Why is that wrong here, and what can PostgreSQL do about it?
::::

::::{solution} ex-course-databases-ch11-built-correlated
:class: dropdown
It assumes the two conditions are independent, and they are not: Galicia rarely reaches 40 °C, so the product overestimates the rows, possibly by orders of magnitude. PostgreSQL's extended statistics (`CREATE STATISTICS ... (dependencies, mcv) ON comunidad, ...`) capture correlations between columns of one table, though here the two columns sit in different tables, so the usual fix is a denormalised column or accepting the estimate after checking it with `EXPLAIN ANALYZE`. This was not run.
::::

(course-databases-ch11-built-gave)=
## What the chapter gave back

The student's pipeline now filters before it joins, in SQL, and takes 38 ms; the archive's loads end with `ANALYZE`, filters are written on bare columns, and slow queries are read with `EXPLAIN ANALYZE` from the leaves up, looking for the first estimate that is far from the actual.
[Chapter 12](#course-databases-ch12) builds the indexes that give the planner more choices, and [chapter 13](#course-databases-ch13-built) moves the same questions into columnar files, where projection push-down does most of the work.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch11)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with DuckDB 1.5, pandas 3.1 and PostgreSQL 16.15 on illustrative data (800 made-up stations with daily Tmax from 1991 to 2024, heatwave events derived from them, and a made-up feed table). Timings are from one run on the build machine and vary between runs; the plans and row counts do not. The figure is drawn by `docs/images/course_databases_ch11/make_svgs.py` from the build's plan and counts. The exercise solutions were not run unless they say so.
:::

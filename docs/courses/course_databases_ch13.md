---
title: "Analytical queries: windows, frames, cubes and views that go stale"
subtitle: "GeoStack · Databases · chapter 13, built · 11 December 2026"
short_title: "13 · Analytical queries, built"
description: "The thirteenth chapter of the databases course, built. It starts from a dashboard and a notebook that disagree about Andalucía's hottest summer and about how fast Sevilla is warming, and teaches analytical SQL on the Spanish station archive: window functions that rank a row among its neighbours, the window frame and its misleading default, cubes with subtotals, approximate aggregates and their error, and materialised views that answer instantly and go stale. Every step runs on DuckDB and PostgreSQL 16."
label: "course-databases-ch13-built"
date: "2026-12-11"
keywords: ["databases", "window functions", "frames", "cube", "materialised views", "approximate aggregates", "DuckDB", "PostgreSQL"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The thirteenth chapter of the [databases](#course-databases) course, built.
It takes the card for [analytical queries](#course-databases-ch13) and works through it on the course's station archive, starting from a dashboard and a notebook that give different answers to the same two questions.
Along the way we rank and smooth with window functions, find out what a window frame does when nobody writes one, add subtotals with a cube, put error bars on approximate answers, and see how a materialised view can be right and out of date at the same time.

+++

:::{important} TL;DR
- A window function computes something for each row from the rows around it (its rank within a partition, a lag, a moving average) without collapsing the rows the way `GROUP BY` does.
- The frame decides which neighbours a window sees, and its default is a trap: with `ORDER BY` and no frame, `avg()` averages everything from the first row to the current one. In the build, Sevilla's "30-year mean" maximum for 2025 is 42.53 °C with the default frame and 43.20 °C with `ROWS BETWEEN 29 PRECEDING AND CURRENT ROW`.
- `ROWS` counts rows and `RANGE` counts values, so with five years missing the same "30" reads 35 years in one and 25 in the other.
- `GROUP BY CUBE` adds subtotals for every combination of the grouping columns in one query, marked by NULLs that must be read as "all".
- Approximate aggregates are fast and must report their error: here the approximate 99th percentile is off by 0.04 °C, while the approximate count of distinct days is off by 6.7 %.
- A materialised view stores a query's answer and goes stale until refreshed; the dashboard said 2022 was Andalucía's hottest summer until the view was refreshed after August 2025 arrived, and then it said 2025.
:::

(course-databases-ch13-built-problem)=
## The problem: a dashboard and a notebook disagree

In September 2025 the regional health service's dashboard says that 2022 was Andalucía's hottest summer on record, with a maximum of 46.1 °C at Sevilla.
A colleague's notebook, reading the same archive the same afternoon, says 2025, with 46.6 °C.
The dashboard also shows Sevilla's 30-year mean of summer maxima at 42.53 °C, while the notebook says 43.20 °C, which is a lot of warming to disagree about.

Neither query has a typo, and both are reading the same tables.
The first disagreement comes from *when* the dashboard's answer was computed, and the second from *which rows* its average looked at, and both are very common in analytical SQL.
So the question for this chapter is how analytical queries decide what they are looking at, in rows and in time, and how to make two tools agree.

The station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 4 (*Events*) and stage 5 (*Return levels*) ([](#tbl-course-databases-stages)).
It builds on [chapter 1](#course-databases-ch1) (grouping) and [chapter 11](#course-databases-ch11) (how queries are planned).
The data is illustrative: daily summer maxima from 1951 to 2025 at four stations, generated with a warming trend and a fixed seed, with the 2022 and 2025 peaks at Sevilla placed by hand.

(course-databases-ch13-built-windows)=
## Window functions: a row and its neighbours

Most analytical questions compare a row with the rows around it: the rank of this summer among all summers, the change since last year, the average of the last thirty.
`GROUP BY` cannot answer them, because it collapses each group to one row, whereas a **window function** computes a value for every row from a set of rows related to it, its **window**, and keeps every row.
The window is described in an `OVER (...)` clause: `PARTITION BY` splits the rows into independent groups (one per station, say), and `ORDER BY` puts each group in order.

The first thing we need is each summer's maximum at each station, the index climatologists call **TXx**, which is an ordinary `GROUP BY`.
Then ranking summers is a window over the comunidad's yearly maxima:

```python
# Shapes: 4 stations × 75 summers × 92 days = 27,600 readings

# TXx(s, y) = max_d T_max(s, d), d in summer y   [°C]
con.execute("""
CREATE TABLE txx AS
SELECT station, year(date) AS year, max(tmax) AS txx FROM tmax GROUP BY ALL""")

# rank of each summer by Andalucía's maximum, hottest first   [–]
con.execute("""
SELECT year, max(txx) AS txx,
       rank() OVER (ORDER BY max(txx) DESC) AS rank
FROM txx JOIN station USING (station)
WHERE comunidad = 'Andalucía'
GROUP BY year ORDER BY rank LIMIT 3""")
```

Note that the window runs *after* the `GROUP BY`, so `rank()` orders the groups by their own aggregate.
On the full archive this gives 2025 (46.6 °C), then 2022 (46.1 °C), then 2023 (45.5 °C), which is the notebook's answer.
So the notebook is reading the complete data, and the dashboard's 2022 must come from somewhere else, which we will find in the last section.

(course-databases-ch13-built-frames)=
## The frame, and its misleading default

The second disagreement is the 30-year mean.
Inside a window, the **frame** says which of the ordered rows an aggregate like `avg()` actually uses for the current row, and SQL lets you write it out: `ROWS BETWEEN 29 PRECEDING AND CURRENT ROW` means this row and the 29 before it.
The trap is what happens when you do not write it.
With an `ORDER BY` and no frame, the standard (and DuckDB and PostgreSQL with it) uses `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, which is every row from the first one up to this one, so `avg()` becomes a running mean since 1951.

Write $\mathrm{TXx}_y$ for Sevilla's maximum in summer $y$.
The two frames compute

```{math}
:label: eq-course-databases-ch13-built-frames
\bar{x}^{\,\mathrm{default}}_y = \frac{1}{y - 1950} \sum_{y' = 1951}^{y} \mathrm{TXx}_{y'},
\qquad
\bar{x}^{\,30}_y = \frac{1}{30} \sum_{y' = y - 29}^{y} \mathrm{TXx}_{y'}
```

where the first sums every summer since the series began and the second only the last thirty.
Intuitively, the running mean keeps the cool 1950s in every average, so it rises far more slowly than the climate it describes.

```python
# x̄ᵈᵉᶠᵃᵘˡᵗ: the frame nobody wrote; x̄³⁰: the frame we meant   [°C]
con.execute("""
SELECT year,
       avg(txx) OVER (ORDER BY year) AS default_frame,
       avg(txx) OVER (ORDER BY year ROWS BETWEEN 29 PRECEDING AND CURRENT ROW) AS rolling_30
FROM txx WHERE station = '5783' ORDER BY year""")
```

The two agree in 1980, when the series is exactly thirty years long, and then drift apart: in 2000 they are 42.09 and 42.31 °C, and in 2025 they are 42.53 and 43.20 °C, so the default understates Sevilla's recent summers by 0.67 °C.
That is the dashboard's 42.53, and it is the kind of error nobody notices because the line still goes up.

(fig-course-databases-ch13-built-frames)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch13/frames-light.svg
:class: gs-only-light
:alt: Sevilla's annual maximum temperature from 1951 to 2025 as dots, with two lines. The average over the default window frame runs from 1951 to each year and reaches 42.53 °C in 2025; the average over the last 30 rows starts in 1980 and reaches 43.20 °C, 0.67 °C higher. Under the axis, a bar covering 1951 to 2025 for the default frame and one covering 1996 to 2025 for the 30-row frame.
```

```{image} ../images/course_databases_ch13/frames-dark.svg
:class: gs-only-dark
:alt: Sevilla's annual maximum temperature from 1951 to 2025 as dots, with two lines. The average over the default window frame runs from 1951 to each year and reaches 42.53 °C in 2025; the average over the last 30 rows starts in 1980 and reaches 43.20 °C, 0.67 °C higher. Under the axis, a bar covering 1951 to 2025 for the default frame and one covering 1996 to 2025 for the 30-row frame.
```
:::

:::{div}
:class: gs-figcap
The same `avg(txx)` with two frames, on the illustrative Sevilla series. The default frame (blue) averages every summer since 1951, so it lags the climate; the 30-row frame (orange) is the 30-year mean the dashboard meant. The bars under the axis are the years each frame reads for 2025.
:::
::::

There is a second, quieter difference between `ROWS` and `RANGE`.
`ROWS` counts rows, whereas `RANGE` counts values of the `ORDER BY` column, which matters as soon as years are missing.
In the build we deleted Sevilla's maxima for 1960 to 1964, and for 1985 the 30-row window then reached back to 1951 (thirty rows spanning 35 years), while `RANGE BETWEEN 29 PRECEDING AND CURRENT ROW` reached back to 1956 and held only 25 summers.
Neither is wrong, but they answer different questions ("the last 30 observations" against "the last 30 years"), so the frame should say which one you mean.

(course-databases-ch13-built-cube)=
## Cubes: subtotals in one query

Reports also need totals at several levels at once: hot days per comunidad and decade, per comunidad over all decades, per decade over all comunidades, and overall.
Four `GROUP BY` queries glued with `UNION ALL` would do it, whereas `GROUP BY CUBE (comunidad, decade)` computes every combination in one pass (`ROLLUP` gives only the hierarchical ones, and `GROUPING SETS` exactly the ones you list):

```python
# N₄₀(c, decade): days at or above 40 °C, with every subtotal   [days]
con.execute("""
SELECT comunidad, (year(date) // 10) * 10 AS decade, count(*) AS days_40
FROM tmax JOIN station USING (station)
WHERE tmax >= 40 AND year(date) >= 1991
GROUP BY CUBE (comunidad, decade)
ORDER BY comunidad NULLS LAST, decade NULLS LAST""")
```

The subtotal rows are marked by NULL in the columns they sum over, so `(Andalucía, NULL, 2058)` is all of Andalucía's 40 °C days since 1991 and `(NULL, NULL, 2069)` is everything.
In the build, Andalucía has 409, 552, 652 and 445 such days in the 1990s, 2000s, 2010s and the first six summers of the 2020s, and Madrid has 11 in all (Valencia, the coolest of the illustrative stations, has none, so it has no rows at all).
That last point is worth noticing: a cube only has rows for combinations that occur, so a comunidad with zero days is missing rather than zero, and a report that needs the zero has to join against the list of comunidades.

(course-databases-ch13-built-approx)=
## Approximate answers, with their error

On a big archive some aggregates are expensive to compute exactly: a percentile needs the values sorted, and a count of distinct values needs to remember every value seen.
**Approximate aggregates** trade a little accuracy for a lot of speed and memory, using sketches (t-digest for quantiles, HyperLogLog for distinct counts) that summarise the data in a fixed amount of space.
So I would report an approximate answer with its error, or compare it with the exact one on a sample, before anybody uses it.

```python
# q̂₀.₉₉ against q₀.₉₉; approximate against exact distinct days   [°C, days]
con.execute("""
SELECT quantile_cont(tmax, 0.99), approx_quantile(tmax, 0.99) FROM tmax""")
con.execute("""
SELECT count(DISTINCT date), approx_count_distinct(date) FROM tmax""")
```

On the build's 27,600 readings, the approximate 99th percentile of Tmax is 42.336 °C against an exact 42.300 °C, an error of 0.036 °C, which is far smaller than any instrument's.
The approximate count of distinct days, though, is 6,441 against an exact 6,900, which is 6.7 % low.
So the two sketches behave very differently on the same data, and the only way to know which one you can trust is to measure it.

(course-databases-ch13-built-views)=
## Materialised views go stale

Now the dashboard's 2022.
A dashboard that recomputed the yearly maxima from 27,600 readings (or, on the real archive, from tens of millions) on every page load would be slow, so its query was stored as a **materialised view**: a view whose result is computed once and kept as a table, so reading it is instant.
The cost is that it does not change when the tables underneath change, until someone refreshes it.

We built it in PostgreSQL with the readings loaded up to 31 July 2025, which is when the dashboard's view was last computed, and then loaded August:

```python
# the dashboard's view: TXx per comunidad and year, computed once   [°C]
with pg.cursor() as cur:
    cur.execute("""
    CREATE MATERIALIZED VIEW dash.txx_comunidad AS
    SELECT s.comunidad, extract(year FROM t.date)::int AS year, max(t.tmax) AS txx
    FROM dash.tmax t JOIN dash.station s USING (station)
    GROUP BY 1, 2""")

    # a unique index, so the view can be refreshed without blocking readers
    cur.execute("CREATE UNIQUE INDEX ON dash.txx_comunidad (comunidad, year)")
    cur.execute("REFRESH MATERIALIZED VIEW CONCURRENTLY dash.txx_comunidad")
```

Before the refresh, the view says Andalucía's hottest summer is 2022 at 46.1 °C, while a query on the table says 2025 at 46.6 °C, because 2025's record came on 11 August, after the view was computed.
After the refresh, the view says 2025 too.
`CONCURRENTLY` lets readers keep reading the old result while the new one is built, and it needs a unique index on the view to match old rows to new ones; in the build, trying it without the index is refused with a hint to create one.

So both of the health service's disagreements are explained: the dashboard's ranking was right for 31 July and stale since, and its 30-year mean was a running mean all along.
The fix for the first is a refresh after every load (or a "computed at" time shown next to the number), and for the second a frame written out in the query.

(course-databases-ch13-built-tradeoffs)=
## Choosing between fast and current

A materialised view answers instantly and is only as current as its last refresh, whereas a plain view is always current and costs a full query on every read.
Refreshing after each load (from the same pipeline that loads, so the two cannot drift) gets most of both for an archive that loads once a day.
Approximate aggregates are fast and small, whereas exact ones are slow on big data and always right; I would use approximate ones for exploration and dashboards, with their error stated, and exact ones for anything published.

Window functions are cheap compared with the self-joins they replace, but a window over a whole table sorts the whole table, so partitioning by station keeps each sort small.
And a cube is one pass instead of several, at the price of NULL-marked subtotal rows that every reader has to know how to read.

(course-databases-ch13-built-pitfalls)=
## Where it goes wrong

The default frame is the first pitfall, because it gives a plausible number.
With `ORDER BY` and no frame, `avg()`, `sum()` and friends run from the first row, so always write the frame you mean, and prefer `ROWS` or `RANGE` deliberately.

A stale materialised view is the second.
It is correct for the moment it was computed and wrong afterwards, with nothing on the page to say so; refresh it from the pipeline that loads the data, and show the refresh time beside any number read from it.

Approximate answers reported without their error are the third.
The same build gave an error of 0.1 % on one sketch and 6.7 % on another.

Lastly, a refresh that runs while the data is half written gives a view that matches no complete state of the archive, so the refresh belongs after the load's transaction commits ([chapter 17](#course-databases-ch17-built)), not on a timer that might fire in the middle of one.

(course-databases-ch13-built-exercises)=
## Exercises

::::{exercise} The change since last summer
:label: ex-course-databases-ch13-built-lag
Write a query that gives, for each station and summer, TXx and its change from the previous summer, and say what it returns for 1951 and for 1965 at Sevilla when 1960 to 1964 are missing.
::::

::::{solution} ex-course-databases-ch13-built-lag
:class: dropdown
`lag()` looks one row back within the partition:

```sql
SELECT station, year, txx,
       txx - lag(txx) OVER (PARTITION BY station ORDER BY year) AS change
FROM txx;
```

For 1951 there is no earlier row, so `lag()` returns NULL and so does the change. For 1965 with 1960 to 1964 missing, the previous *row* is 1959, so the "change from last summer" (+1.1 °C in the build) is really a change over six summers. If that matters, check the gap (`year - lag(year) OVER (...)`) and leave the change NULL when it is not 1.
::::

::::{exercise} The zero that is missing
:label: ex-course-databases-ch13-built-zero
The cube above has no rows for Valencia. Rewrite it so that every comunidad and decade appears, with 0 where there were no 40 °C days.
::::

::::{solution} ex-course-databases-ch13-built-zero
:class: dropdown
Build the full grid of comunidades and decades first, then left-join the counts onto it and turn NULL into 0:

```sql
WITH grid AS (
  SELECT c.comunidad, d.decade
  FROM (SELECT DISTINCT comunidad FROM station) c,
       (SELECT * FROM range(1990, 2030, 10) t(decade)) d
),
counts AS (
  SELECT comunidad, (year(date) // 10) * 10 AS decade, count(*) AS days_40
  FROM tmax JOIN station USING (station)
  WHERE tmax >= 40 AND year(date) >= 1991
  GROUP BY ALL
)
SELECT g.comunidad, g.decade, coalesce(c.days_40, 0) AS days_40
FROM grid g LEFT JOIN counts c USING (comunidad, decade)
ORDER BY 1, 2;
```

In the build it gives Valencia four rows of 0. Subtotals can then be added with `GROUP BY CUBE` over this result.
::::

::::{exercise} When to refresh
:label: ex-course-databases-ch13-built-refresh
The archive loads the previous day's readings at 06:00 every morning, and corrections arrive a few times a year. When should the dashboard's view be refreshed, and what should the dashboard show next to its numbers?
::::

::::{solution} ex-course-databases-ch13-built-refresh
:class: dropdown
Right after each load commits, from the same pipeline (so a load that fails does not trigger a refresh of half the data), and after each correction batch the same way. The dashboard should show the time of the view's last refresh, which a small table written by the refresh step can provide, so a reader can see what "now" the numbers belong to. A timer-based refresh (say every hour) is simpler, but it can fire during a load and it leaves the numbers up to an hour stale without saying so.
::::

(course-databases-ch13-built-second-case)=
## A second case: views as contracts, and what a number counts

The station archive has one dashboard.
A monitoring system has several apps reading the same records (a review app, a team grid, a public map), and the [plume watch](#course-databases-plume-watch) shows two things that changes.

The first is that apps should read **views**, not tables.
A view does the joins a person would otherwise do in their head, and if every app reads the same view, a count is the same in all of them; three apps writing three queries give three numbers, which is the health service's problem again.
Derived values like a pipeline's health are views over the rows other things own, not tables that something has to keep up to date:

```sql
CREATE VIEW app.pipeline_health AS
SELECT rec.name AS recipe, run.started_at::date AS day, run.status, count(*) AS runs
FROM lineage.run run
JOIN lineage.recipe rec ON rec.id = run.recipe_id
GROUP BY 1, 2, 3;
```

The second is to decide what a number counts.
The plume watch's "rejection rate" averages analysts' labels per detector, but a candidate labelled by three analysts then counts three times, so the rate is weighted by reviewers rather than by candidates.
Aggregating in two steps (one decision per candidate first, then the share) gives the number people think they are reading, which is the same care the cube's missing zeros and the frame's default asked for.

(course-databases-ch13-built-gave)=
## What the chapter gave back

The archive now has its yearly maxima and their ranks, 30-year means computed over the frame we meant, subtotals by comunidad and decade, approximate answers with measured errors, and a dashboard view that is refreshed when the data changes.
[Chapter 9](#course-databases-ch9) climbs the province hierarchy these cubes group by, and [chapter 17](#course-databases-ch17-built) makes sure a refresh never sees half a load.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch13)) and the concept docs folded into the course earlier the same day: "Relational records", chapter 8 (views as contracts), "ORMs and the data layer", chapter 8 (reading), and the plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
The window, frame, cube and approximate-aggregate blocks ran on DuckDB 1.5.6 and the materialised-view blocks on PostgreSQL 16.15, on illustrative data (seeded, with the 2022 and 2025 peaks placed by hand); the numbers quoted are their output. The figure is drawn by `docs/images/course_databases_ch13/make_svgs.py` from the same series. The first two exercises' queries ran on the same data; the second case's SQL was not run.
:::

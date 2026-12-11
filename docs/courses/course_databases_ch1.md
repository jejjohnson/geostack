---
title: "Tables and the core operations: five questions, two languages"
subtitle: "GeoStack · Databases · chapter 1, built · 11 December 2026"
short_title: "1 · Core operations, built"
description: "The second chapter of the databases course, built. It starts from a station-days count for 2022 that grew by 26,271 after joining a region lookup, and a ranking that came out three rows shorter in pandas than in SQL; and it teaches the handful of table operations that answer almost every question (filter, join, group, rank, window, anti-join) on 9.5 million Spanish Tmax rows, each written in SQL and in pandas, with the places the two disagree: NULL keys, NOT IN, duplicate join keys and index alignment. Every step runs with DuckDB and pandas."
label: "course-databases-ch1-built"
date: "2026-12-11"
keywords: ["databases", "SQL", "pandas", "joins", "window functions", "NULL", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The second chapter of the [databases](#course-databases) course, built.
It takes the card for [tables and the core operations](#course-databases-ch1) and works through it on the Spanish station archive, starting from two answers that should have agreed and did not.
Along the way we ask five questions (filter, join and group, rank, window, anti-join) in SQL and in pandas side by side, and find the four places where the two languages, or a careless join, quietly give a different number.

+++

:::{important} TL;DR
- Five questions on 9.5 million rows gave the same answers in SQL and in pandas; DuckDB took 29 to 151 ms and pandas 120 to 661 ms for the same work.
- A join on a key that is duplicated in the lookup multiplies rows: one province listed twice turned 280,260 station-days of 2022 into 306,531.
- SQL groups NULL keys and pandas drops them by default: ranking the three hottest days per province gave 27 rows in SQL and 24 in pandas until `groupby(dropna=False)`.
- `= NULL` matches nothing (0 rows where `IS NULL` found 12), and `NOT IN` against a list that contains a NULL returns nothing at all (0 stations, where `NOT EXISTS` returned 799).
- pandas aligns on the index: subtracting two stations' series gave 12,404 rows, 943 of them NaN, where each series had about 11,930.
- From Python, Core sends the SQL you write and the ORM tracks objects: walking a relationship lazily took 101 queries for 100 stations, and `selectinload` took 2.
:::

(course-databases-ch1-built-problem)=
## The problem: 280,260 or 306,531?

The archive now holds 800 stations from 1991 to 2024, 9,535,263 daily rows, and a small table saying which province each station is in.
In early 2023 a colleague wanted station-days by autonomous region, so she joined a region lookup onto the stations, and the count of station-days for 2022 went from 280,260 to 306,531.
On the same afternoon another colleague ranked the three hottest days of 2022 in each province in pandas, compared with the SQL version in the team's notebook, and found three rows missing.
Neither got an error.

The card calls a table a spreadsheet with rules, and the rules are what made the two answers differ: what a join does with a key that appears twice, and what each language does with a key that is missing.
So the question for this chapter is which handful of operations answer almost every question about the archive, how each is written in SQL and in pandas, and where they quietly disagree.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stages 1 (*Stations*) and 2 (*Records*) ([](#tbl-course-databases-stages)).
It builds on [chapter 0](#course-databases-ch0-built), and the operations table on the [course page](#course-databases) lines each operation up in algebra, SQL and pandas.
The data is illustrative (800 stations in eight provinces with their own climates, 4 % of days missing, 12 stations not yet located, two stations that never report in August), and every number below comes from running the queries with DuckDB 1.5 and pandas 3.1.

(course-databases-ch1-built-tables)=
## Tables, keys and NULL

A **relation** (a table) is a set of rows that share columns, each column with a type.
The observation table O has one row per station and day, with `station_id`, `date` and `tmax` in °C, and the station table S has one row per station with its `province` and elevation.
A **key** is a set of columns that identifies a row: (`station_id`, `date`) in O, `station_id` in S, and O's `station_id` is a **foreign key** pointing at S.

**NULL** is the value of a cell we do not know, such as the province of the 12 stations nobody has located yet, and SQL treats it with three-valued logic: a comparison with NULL is neither true nor false but unknown, and a `WHERE` keeps only rows where its condition is true.
So `WHERE province = NULL` found 0 stations, since nothing is ever equal to an unknown, and `WHERE province IS NULL` found 12.

(course-databases-ch1-built-five)=
## Five questions, two languages

The first question is a **filter**, σ in relational algebra: rows where a condition holds.

```python
# |σ_{tmax ≥ 40 ∧ year = 2022}(O)|   [station-days]
duckdb.sql("SELECT count(*) FROM obs WHERE tmax >= 40 AND year(date) = 2022")
((obs.tmax >= 40) & (obs.date.dt.year == 2022)).sum()
```

Both gave 86 station-days, in 29 ms and 120 ms.

The second is a **join** followed by a **group**: hot days per province and month, where the province comes from S.
A join, ⋈, pairs rows of two tables whose keys match, and a group, γ, collapses rows that share a key into one row per key with an aggregate.

```python
# γ_{province, month; count}(σ_{tmax ≥ 40, 2022}(O) ⋈ S)   [days]
duckdb.sql("""
    SELECT province, month(date) AS month, count(*) AS hot_days
    FROM obs JOIN stations USING (station_id)
    WHERE tmax >= 40 AND year(date) = 2022
    GROUP BY ALL ORDER BY province, month""")
hot = obs[(obs.tmax >= 40) & (obs.date.dt.year == 2022)].merge(
    stations, on="station_id"
)
hot.groupby(["province", hot.date.dt.month]).size()
```

Both gave the same 13 rows (Badajoz 7 in July and 6 in August, Córdoba 8 in June, and so on), in 33 ms and 153 ms.

The third is a **rank** inside groups, and SQL writes it with a **window function**: an aggregate computed over a window of rows related to the current one, without collapsing them.
`row_number() OVER (PARTITION BY province ORDER BY tmax DESC)` numbers each province's rows from the hottest down, and keeping numbers 1 to 3 keeps each province's top three.
Sevilla's were 43.2, 42.5 and 41.9 °C in both languages, and this is where the three missing rows appeared, which the pitfalls section explains.

The fourth is a window in time, the rolling three-day mean at one station, `avg(tmax) OVER (ORDER BY date ROWS 2 PRECEDING)` in SQL and `.rolling(3, min_periods=1).mean()` in pandas; the two series were equal to floating-point precision.

The fifth is an **anti-join**, S ▷ R: the rows of S with no match in R.
Stations that never reported in August are the stations with no August row in O:

```python
# S ▷ σ_{month = 8}(O)
duckdb.sql("""
    SELECT station_id FROM stations
    ANTI JOIN (SELECT station_id FROM obs WHERE month(date) = 8) USING (station_id)""")
stations[~stations.station_id.isin(obs.loc[obs.date.dt.month == 8, "station_id"])]
```

Both returned S017 and S233, the two stations we had made silent in August.

Across the five, DuckDB was three to five times faster on this machine, and the gap grows with size, as the annual mean and maximum per station over all 9.5 million rows showed: 151 ms against 661 ms.
pandas computes each step eagerly in memory, whereas DuckDB plans the whole query, reads only the columns it needs and runs in parallel.
The larger difference is portability: the SQL runs unchanged on PostgreSQL in [chapter 17](#course-databases-ch17-built), whereas the pandas runs only in pandas.

(fig-course-databases-ch1-built-joins)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch1/joins-light.svg
:class: gs-only-light
:alt: Four joins of a small station table with a small observation table, drawn as rows. The inner join keeps stations with matching observations, one row per match. The left join keeps every station, with empty cells where nothing matched. The semi-join keeps each station that has at least one match, once. The anti-join keeps the stations with no match. A fifth panel shows a lookup with one key twice, which doubles the rows of that key after the join.
```

```{image} ../images/course_databases_ch1/joins-dark.svg
:class: gs-only-dark
:alt: Four joins of a small station table with a small observation table, drawn as rows. The inner join keeps stations with matching observations, one row per match. The left join keeps every station, with empty cells where nothing matched. The semi-join keeps each station that has at least one match, once. The anti-join keeps the stations with no match. A fifth panel shows a lookup with one key twice, which doubles the rows of that key after the join.
```
:::

:::{div}
:class: gs-figcap
Four joins on three stations and their August rows, and the fan-out of a lookup with a duplicated key. Inner and left joins return one row per match; semi- and anti-joins return each left row at most once; a duplicated key on the right repeats every matching row on the left.
:::
::::

(course-databases-ch1-built-orm)=
## From rows to objects: Core and the ORM

Python code meets these tables through SQLAlchemy as often as through SQL strings, and SQLAlchemy offers two ways in, which the plume watch's review app uses side by side.
**Core** builds SQL from Python objects, `select(Flag.station_id, func.count()).group_by(Flag.station_id)`, and returns rows, with no state between statements.
The **ORM** maps a class to a table and an instance to a row, and a **session** keeps the instances it has loaded: within one session one row is one object (the **identity map**), and changing an attribute is recorded and written back at commit (the **unit of work**).

We gave 100 stations 300 quality flags in SQLite and counted the statements each style sent.
Counting flags per station with Core took 1 query and returned 95 rows.
Doing it with the ORM by walking `station.flags` for each station took 101 queries, one for the stations and one per station for its flags, because relationships load lazily the first time they are touched; adding `selectinload(Station.flags)` made it 2.
Loading station S001 twice in one session returned the same object, and changing its province then committing sent exactly one `UPDATE`.
The usual split follows from those numbers: pipelines and reports use Core (bulk inserts, upserts, aggregates), and apps where a person edits one object in steps use the ORM, with short sessions (one per request), since a session that lives for hours becomes a stale cache of what it loaded.
[Geo-apps chapter 13](#course-geo-apps-ch13-built-versions) adds the version check an ORM save needs when two people edit.

(course-databases-ch1-built-pitfalls)=
## Where the two disagree

The first surprise of the build was the ranking.
SQL's `PARTITION BY province` treats NULL as a group of its own, so the 12 unlocated stations formed a ninth "province" with its own top three, and the SQL result had 27 rows.
pandas' `groupby` drops NULL keys unless told otherwise, so its result had 24.
Neither is wrong, but they answer different questions, and the difference appears only when a key is missing; `groupby("province", dropna=False)` made pandas return 27.
I would decide explicitly what a missing key means in every grouped query, and filter it out or keep it on purpose.

The classic mistake is the duplicate key behind the opening problem.
The region lookup had Valencia twice, once as "C. Valenciana" and once as "Comunitat Valenciana", left over from a renaming, and a join repeats each matching row once per match.
So every 2022 station-day in Valencia appeared twice, 30,483 rows under each name, and the total grew from 280,260 to 306,531.
A key is a promise that the column identifies a row, and a lookup that breaks it breaks every join it is in; checking `GROUP BY key HAVING count(*) > 1` before a join, or declaring the key as a primary key so the database refuses the second row ([chapter 2](#course-databases-ch2-built-identity)), catches it.

`NOT IN` is the quiet one.
We kept a small table of flagged stations, one id and one NULL, and asked for every station not in it: `NOT IN` returned 0 rows, because for each station the test "not equal to S005 and not equal to NULL" is unknown, never true.
`NOT EXISTS` (or the anti-join) returned 799, the answer we meant.

The last is pandas' index alignment.
Subtracting one station's Tmax series from another's, both indexed by date, aligned them on the date before subtracting, so the result had 12,404 rows, the union of the two indexes, and 943 of them were NaN where one station was missing a day.
That is often what we want and is never what we said; an explicit `merge` on the date makes the choice of inner or outer join visible.

(course-databases-ch1-built-tradeoffs)=
## Choosing SQL or pandas

pandas is eager and in memory, convenient up to a few gigabytes, and the natural partner of plotting and modelling, whereas its code runs only in pandas and its defaults (dropped NULL groups, index alignment) differ from SQL's.
DuckDB plans the whole query and streams it, faster here by three to five times and able to work beyond memory, whereas a long chain of transformations can be easier to debug step by step in a dataframe.
SQL carries over between engines, from DuckDB on a laptop to PostgreSQL on a server, whereas pandas does not.
For the station archive I would do selection, joins and aggregation in SQL, hand the small result to pandas for plotting and modelling, and keep one language per question rather than mixing them mid-query.

(course-databases-ch1-built-exercises)=
## Exercises

::::{exercise} The silent stations, the other way
:label: ex-course-databases-ch1-built-left
Find the stations that never reported in August with a left join instead of an anti-join, in SQL. Why does the version with `WHERE o.station_id IS NULL` work, and what goes wrong if you write the August filter in the `WHERE` clause instead of the join condition?
::::

::::{solution} ex-course-databases-ch1-built-left
:class: dropdown
A left join keeps every station and fills the observation columns with NULL where nothing matched, so the stations with no August row are those where the joined key is NULL.

```sql
SELECT s.station_id
FROM stations s
LEFT JOIN obs o ON o.station_id = s.station_id AND month(o.date) = 8
WHERE o.station_id IS NULL;
```

The August condition must be in the `ON` clause: in the `WHERE` clause, `month(o.date) = 8` is unknown for the unmatched rows (their date is NULL), so it removes exactly the rows we are looking for and the query returns nothing. This query was not run.
::::

::::{exercise} Heatwave days by window
:label: ex-course-databases-ch1-built-window
A heatwave day, for this exercise, is a day at or above 40 °C that is part of three consecutive such days at one station. Write it with window functions.
::::

::::{solution} ex-course-databases-ch1-built-window
:class: dropdown
Flag each hot day, then look at the flags of the two days before and after it with `lag` and `lead`, partitioned by station and ordered by date. A day is a heatwave day if it and both neighbours on one side are hot, or it sits in the middle of three. Missing days break runs, which this version handles only if the rows are consecutive dates; [chapter 8](#course-databases-ch8-built) builds the robust version with islands and `dense_rank`.
::::

::::{exercise} Which join?
:label: ex-course-databases-ch1-built-which
For each question, name the join and say how many rows per station it returns: (a) every station with its province's name; (b) the stations with at least one day at 45 °C; (c) every station with its hottest day of 2022, including stations with no data in 2022.
::::

::::{solution} ex-course-databases-ch1-built-which
:class: dropdown
(a) An inner (or left) join of stations to provinces: one row per station, provided the province key is unique, and a left join keeps the unlocated ones. (b) A semi-join (`WHERE EXISTS` or `SEMI JOIN`): each such station once, however many hot days it had; an inner join would repeat it per hot day. (c) A left join of stations to a grouped subquery of 2022 maxima: one row per station, with NULL for stations without 2022 data.
::::

(course-databases-ch1-built-gave)=
## What the chapter gave back

We can now ask the archive the handful of operations that answer almost every question (filter, join, group, rank, window, anti-join) in SQL and in pandas, get the same answers in both, and know the four places where they quietly differ: NULL keys in groups, `NOT IN` with a NULL, duplicate keys in a join, and index alignment.
[Chapter 2](#course-databases-ch2-built) designs the tables so the duplicate key behind the opening problem cannot be written in the first place.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch1)) and its plume-watch dropdown "What an ORM maps", which this page absorbs. The format is [](#design-built-chapters).
Every code block in the chapter's body ran with DuckDB 1.5 and pandas 3.1 on 9,535,263 illustrative rows (800 made-up stations in eight real provinces); the times are from one run on one machine. The Core and ORM counts ran with SQLAlchemy 2.1 on an in-memory SQLite database of 100 stations and 300 flags. The figure is drawn by `docs/images/course_databases_ch1/make_svgs.py`. The exercise solutions were not run.
:::

---
title: "Fixed sites, changing values: a July mean with eleven days missing"
subtitle: "GeoStack · Databases · chapter 4, built · 11 December 2026"
short_title: "4 · Time series, built"
description: "The fifth chapter of the databases course, built. It starts from a station's July 2022 mean that came out 1.5 °C too cool because its logger dropped the eleven hottest days, and a daily minimum assigned to the wrong day because an hourly feed's time zone was dropped on import; and it teaches time series on the station archive: long against wide tables, composite keys of site and time, buckets that carry their counts, time zones kept on import, and retention with roll-ups. Every step runs with DuckDB and pandas on 19.9 million illustrative rows."
label: "course-databases-ch4-built"
date: "2026-12-11"
keywords: ["databases", "time series", "composite keys", "time buckets", "time zones", "retention", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The fifth chapter of the [databases](#course-databases) course, built.
It takes the card for [fixed sites, changing values](#course-databases-ch4) and works through it on the Spanish station archive, starting from a monthly mean that was wrong because of which days were missing.
Along the way we choose a long table over a wide one, key it by station and date, bucket it into months and summers with counts beside every mean, keep time zones from the moment of import, and decide what raw data to keep.

+++

:::{important} TL;DR
- A long table (one row per station, date and variable) took a second variable as 9.9 million more rows and no schema change; a wide table needs a new column for every station or variable.
- The composite key (station, date, variable) refused a reload of one station's 2022 at the first duplicate, which is the cheapest protection against double counting there is.
- A July at station S042 with its 11 hottest days missing averaged 29.30 °C over 20 days, against 30.84 °C over 31; a mean reported without its count and coverage (0.65) hides that.
- An hourly feed in UTC put the daily minimum on a different day from the local one on 96 of 365 days (and the maximum on 2), and dropping the zone on import created two local hours that do not exist or repeat.
- One year of hourly data at 50 stations took 438,000 rows and 1.4 MB; its daily roll-up took 18,250 rows and 0.22 MB.
:::

(course-databases-ch4-built-problem)=
## The problem: a cool July that wasn't

In the summer report for 2022, station S042 showed a July mean Tmax of 29.30 °C, cooler than its neighbours by more than a degree.
Someone asked whether the station sat in a valley.
It did not; its logger had overheated in the two heatwaves of that July and stopped recording on the hottest days, eleven of them, and the monthly mean was computed from the twenty days it kept.
The table had no rows for the missing days, so the mean had nothing to warn about, and the report printed it like any other.

The card describes time-series data as a few places and very many times, a table that is long, narrow and almost always read by place and time range.
Those reads are simple, and the ways they go wrong are about time itself: which days are missing, which day an hour belongs to, and how much of the past to keep at full detail.
So the question for this chapter is how to lay out, key and summarise a station series so that every summary says how much data stands behind it, and every hour lands on the right day.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 2 (*Records*) ([](#tbl-course-databases-stages)).
It builds on [chapter 2](#course-databases-ch2-built) for keys, and on [chapter 1](#course-databases-ch1-built) for grouping.
The data is illustrative (800 stations from 1991 to 2024, daily Tmax and Tmin, and one year of an hourly feed at 50 stations), and every number below comes from running the steps with DuckDB 1.5 and pandas 3.1.

(course-databases-ch4-built-layout)=
## Long or wide

A **long** (or tidy) table has one row per observation: station, date, variable, value and a quality flag.
A **wide** table has one row per date and one column per station (or per variable).
We loaded 800 stations' daily Tmax both ways.
The long table had 9,935,200 rows; the wide one had 12,419 rows and 800 columns.

The difference shows when something is added.
Adding Tmin to the long table added 9,935,200 rows and changed nothing about the table's shape, its key or the queries that read Tmax.
The wide layout needs a second table of 800 columns for Tmin, and a new station is a new column in every wide table, which is an `ALTER TABLE` on a shared database and a broken script for everyone who selected columns by position.
Long tables pay for that flexibility in bytes, since the station id and the variable repeat on every row: as Parquet the long table with both variables took 41.1 MB, and the wide table with Tmax alone took 12.8 MB.
For an archive that grows by stations and variables I would store long and pivot to wide at the edge, for a plot or a model that wants a matrix.

(course-databases-ch4-built-key)=
## Keyed by site and time

The long table's key is **composite**: no single column identifies a row, but (`station_id`, `date`, `variable`) does.
Declaring it makes the database refuse a second row for the same station, day and variable:

```python
# Shapes: N_o rows keyed by (station, date, variable)
duckdb.sql("""
CREATE TABLE tmax (station_id VARCHAR, date DATE, variable VARCHAR, value DOUBLE, flag VARCHAR,
                   PRIMARY KEY (station_id, date, variable))""")
```

We reloaded station S001's 2022 into the table by mistake and the insert failed at the first row, *Duplicate key "station_id: S001, date: 2022-01-01, variable: tmax" violates primary key constraint*, with nothing written.
Without the key the reload would have doubled 365 days of one station and every count and mean that touched them.
A **quality flag** column beside the value keeps a value that a check doubts (a spike, a stuck sensor) together with the doubt, so a query can include or exclude flagged rows on purpose, which [chapter 19](#course-databases-ch19-built) builds on.

(course-databases-ch4-built-buckets)=
## Buckets that carry their counts

Summaries of a series are **buckets**: rows grouped by a coarser unit of time, a month or a summer, and aggregated.
DuckDB writes them with `date_trunc` (or `time_bucket` for arbitrary widths) and pandas with `resample`, and on our archive the two gave the same 326,400 monthly rows.
The opening problem is what a bucket hides.
Write N_b for the number of days in bucket b with a value and D_b for the number of days in the bucket; then the **coverage** of the bucket is

```{math}
:label: eq-course-databases-ch4-built-coverage
c_b = \frac{N_b}{D_b}
```

where c_b runs from 0 to 1.
Intuitively, a mean over a bucket is a statement about the days that are there, and c_b says how much of the bucket that is.
So every bucket keeps its count beside its mean:

```python
# per month: mean tmax, N_b and c_b = N_b / D_b   [°C, days, –]
duckdb.sql("""
    SELECT station_id, date_trunc('month', date) AS month,
           avg(value) AS tmax_mean, count(*) AS n_days,
           count(*) / max(day(last_day(date))) AS coverage
    FROM tmax WHERE variable = 'tmax' GROUP BY ALL""")
```

For S042's July the true mean over 31 days was 30.84 °C; with the 11 hottest days missing the bucket gave 29.30 °C over 20 days, a coverage of 0.65.
The missing days were not random, which is the usual case for sensors (a logger fails in heat, a gauge freezes in cold), so the mean was biased as well as noisier, by 1.5 °C.
A rule on coverage (report a monthly mean only when at least 80 % of its days are present, say, and flag it otherwise) would have kept S042's July out of the report, or at least put its coverage next to it.

(fig-course-databases-ch4-built-july)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch4/july-light.svg
:class: gs-only-light
:alt: Daily maximum temperature at station S042 for the 31 days of July 2022 as bars. Eleven bars, the hottest days, are drawn hollow and dashed because the logger did not record them. Two horizontal lines show the mean over all 31 days, 30.84 °C, and the mean over the 20 recorded days, 29.30 °C, with the coverage of 0.65 beside them.
```

```{image} ../images/course_databases_ch4/july-dark.svg
:class: gs-only-dark
:alt: Daily maximum temperature at station S042 for the 31 days of July 2022 as bars. Eleven bars, the hottest days, are drawn hollow and dashed because the logger did not record them. Two horizontal lines show the mean over all 31 days, 30.84 °C, and the mean over the 20 recorded days, 29.30 °C, with the coverage of 0.65 beside them.
```
:::

:::{div}
:class: gs-figcap
S042's July as the build drew it. The days the logger lost were the hottest, so the mean of the days it kept is low, and only the count beside the mean says so.
:::
::::

Summers are buckets too.
June to August is 92 days, and every station-summer in the build had all 92, but the same query with a count makes that a checked fact rather than an assumption.

(course-databases-ch4-built-time)=
## Which day does an hour belong to?

Daily Tmax at AEMET is a value per local day, but many feeds (automatic stations, reanalyses) are hourly and in UTC, and a daily value has to be built from them.
Spain is UTC+1 in winter and UTC+2 in summer, so a local day runs from 22:00 or 23:00 UTC the day before.
We built a year of hourly temperature for one station, peaking at 16:00 local time, and took the daily maximum and minimum by local day and by UTC day.

The maximum differed on only 2 days of 365, because the afternoon peak is far from midnight in either zone.
The minimum differed on 96 days, because it falls in the small hours, right where the two days disagree.
The rule is to keep the time zone from the moment of import: store instants as `TIMESTAMP WITH TIME ZONE` (or UTC with the zone recorded), and derive the local day with an explicit conversion.

We also dropped the zone on purpose, loading the UTC timestamps as naive values and then treating them as local time.
That produced 2 rows that cannot be placed: one hour that does not exist (the spring change skips 02:00 to 03:00) and one that happens twice (the autumn change repeats 02:00), besides shifting every reading by one or two hours.

(course-databases-ch4-built-retention)=
## Retention and roll-ups

Raw data at fine time steps is large and mostly read as summaries.
A **retention policy** keeps the raw rows for a while and the roll-ups for ever, which makes a pyramid in time: hours for the last two years, days for the record, months for the overview.
One year of hourly data at 50 stations took 438,000 rows and 1.4 MB of Parquet; its daily roll-up (max, min, mean and count per station and day) took 18,250 rows and 0.22 MB.
The count column is what makes the roll-up trustworthy after the raw rows are gone, since it is the coverage of every day.
For the station archive I would keep raw hourly feeds for as long as corrections can still arrive (a few years), the daily values for ever, and never delete raw data whose roll-up has not been checked against it.

(course-databases-ch4-built-tradeoffs)=
## Choosing a layout

Long tables are flexible (a new variable is rows) and verbose (ids repeat), whereas wide tables are compact and break when a station or variable is added.
Keeping raw data for ever answers every future question and costs storage, whereas rolling it up is cheap and loses what the roll-up did not keep.
A general database (DuckDB, PostgreSQL with range partitions by year) handles daily series of thousands of stations comfortably, whereas a time-series engine (TimescaleDB, InfluxDB) earns its place with high-rate streams and built-in retention, which a daily archive rarely needs.
For the station archive I would use a long table keyed by station, date and variable, partitioned by year, with counts in every roll-up.

(course-databases-ch4-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: a mean over a bucket with missing days, reported without its count, which was 1.5 °C too cool because the missing days were the hottest.

The classic mistake is the time zone dropped on import, which moved the daily minimum to another day on 96 days of 365 and created hours that do not exist.

Another is the wide table that breaks when a variable or a station is added.

The last is a reload without a key, which doubles a station's year silently, where the key refused it at the first row.

(course-databases-ch4-built-exercises)=
## Exercises

::::{exercise} A coverage rule
:label: ex-course-databases-ch4-built-rule
Write a query that returns monthly mean Tmax per station only for months with at least 80 % of days present and no more than 5 consecutive missing days, and flags the others.
::::

::::{solution} ex-course-databases-ch4-built-rule
:class: dropdown
Coverage is a count over a bucket. Consecutive missing days are gaps between consecutive present dates: compute `date - lag(date) OVER (PARTITION BY station_id ORDER BY date)` and take the largest gap minus one per month, also counting the gaps at the start and end of the month. Then select the mean with a `CASE` that sets it to NULL (or a flag column to 'insufficient') when coverage is below 0.8 or the longest run of missing days is above 5. This query was not run; WMO guidance uses rules of this shape with its own thresholds.
::::

::::{exercise} Hourly to daily, honestly
:label: ex-course-databases-ch4-built-hourly
An automatic station reports every 10 minutes in UTC. Write the steps that turn it into daily Tmax per local day, with a count, and say what to do on the two days a year when the local day has 23 or 25 hours.
::::

::::{solution} ex-course-databases-ch4-built-hourly
:class: dropdown
Convert each instant to Europe/Madrid, take its local date, group by station and local date, and keep `max(temp)` and `count(*)`. The expected count is 144 on most days, 138 on the spring change and 150 on the autumn one, so coverage divides by the expected count for that local day rather than by 144. Store the expected count with the daily row, or compute it from the zone, so the coverage rule does not flag the two change days as incomplete.
::::

::::{exercise} Wide for a model
:label: ex-course-databases-ch4-built-wide
A model wants a matrix of 365 days by 800 stations for 2022. Produce it from the long table without storing a wide table, and say what happens to missing days.
::::

::::{solution} ex-course-databases-ch4-built-wide
:class: dropdown
Pivot at the edge: `PIVOT (SELECT station_id, date, value FROM tmax WHERE variable = 'tmax' AND year(date) = 2022) ON station_id USING first(value)` in DuckDB, or `pivot` in pandas. Missing days become NULL (NaN) cells, which the model must handle (masking, or imputation it records); a wide table built once and stored would have to be rebuilt whenever a correction arrives, which is why it is built per use.
::::

(course-databases-ch4-built-gave)=
## What the chapter gave back

The archive's observations are now a long table keyed by station, date and variable, summarised in buckets that carry their counts and coverage, built from hourly feeds by local day with the time zone kept, and rolled up under a retention policy whose counts make the roll-ups trustworthy.
[Chapter 5](#course-databases-ch5-built) puts the gridded products beside the stations, and [chapter 8](#course-databases-ch8-built) builds heatwave events from these days.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch4)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with DuckDB 1.5 and pandas 3.1 on illustrative series (800 made-up stations, one made-up hourly station repeated with noise at 50 sites); the July at S042 had its 11 hottest days removed on purpose. The figure is drawn by `docs/images/course_databases_ch4/make_svgs.py` from the build's July. The exercise solutions were not run.
:::

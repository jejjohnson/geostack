---
title: "Hierarchies: the national figure built from regional summaries"
subtitle: "GeoStack · Databases · chapter 9, built · 11 December 2026"
short_title: "9 · Hierarchies, built"
description: "The tenth chapter of the databases course, built. It starts from a national heatwave summary assembled from five regional ones, which put Spain at 11.8 heatwave days per station when the stations said 13.9, and a median of 44 when it was 9; and it teaches hierarchies on the station archive: station, province, comunidad and Spain as a table, ROLLUP and GROUPING SETS, drill-down, additive and non-additive measures, multiscale keys, and roll-ups left stale after a correction. Every step runs with DuckDB on illustrative stations."
label: "course-databases-ch9-built"
date: "2026-12-11"
keywords: ["databases", "hierarchies", "ROLLUP", "GROUPING SETS", "drill-down", "non-additive measures", "quadkeys", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The tenth chapter of the [databases](#course-databases) course, built.
It takes the card for [hierarchies](#course-databases-ch9) and works through it on the Spanish station archive, starting from a national summary that was assembled from regional ones and came out wrong.
Along the way we store the hierarchy from station to Spain as columns, roll heatwave days up every level in one query and drill back down, separate what can be summed from what cannot, give cells keys whose prefix is their parent, and see a stored roll-up go stale after a correction.

+++

:::{important} TL;DR
- A hierarchy (station → province → comunidad → Spain) is a few columns of the station table, and `GROUP BY ROLLUP` computes every level in one query: 28 rows for 22 provinces, 5 comunidades and Spain.
- Counts and sums roll up: the five comunidad totals of heatwave days add to Spain's 7,075.
- Means do not: the mean of comunidad means gave 11.80 heatwave days per station, the pooled mean 13.85, because the Comunitat Valenciana's 49 stations counted as much as Andalucía's 198.
- Medians and percentiles do not either: the sum of comunidad medians was 44, Spain's median 9.0; the 90th percentiles summed to 115.2 against 31.0.
- Carry the additive parts (sums and counts) up the hierarchy and divide at the level you are asked about; a stored roll-up must be refreshed after a correction, or Andalucía keeps 4,406 days when the stations say 4,397.
:::

(course-databases-ch9-built-problem)=
## The problem: a national figure from regional summaries

In September the ministry asked for a national summary of the summer's heatwave days.
Each of the five comunidades in the archive's pilot had already sent its own summary (heatwave days per station, the median station, the 90th percentile), so someone built Spain from those five rows: the mean of the five means, and, for the median, the five medians added up, since "Spain is the sum of its regions".
The summary said 11.8 heatwave days per station and a median station of 44 days.
A climatologist who knew the stations replied that no Galician station had more than 13 heatwave days, that a median station of 44 days would sit level with Andalucía's own 90th percentile (44.3), and asked which numbers came from the stations themselves.

The card says hierarchies make rolling up and drilling down a query instead of a spreadsheet exercise.
That summary was a spreadsheet exercise, so the question for this chapter is how we store a hierarchy so that every level is computed from the stations, and which measures may be combined across levels at all.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stages 4 (*Events*) and 5 (*Return levels*) ([](#tbl-course-databases-stages)).
It builds on [chapter 2](#course-databases-ch2-built) for the station dimension and [chapter 3](#course-databases-ch3-built) for the reference tables that hold province and comunidad.
The 511 stations, 22 provinces and 5 comunidades are illustrative (the provinces are real names, the stations are not), and every number below comes from running the steps with DuckDB 1.5.

(course-databases-ch9-built-hierarchy)=
## A hierarchy is columns

A **hierarchy** is a chain of levels where each member has one parent: a station sits in one province, a province in one comunidad, and every comunidad in Spain.
The simplest way to store it is as columns of the lowest level, so each station row carries its province and its comunidad (the denormalised dimension of [chapter 2](#course-databases-ch2-built)), and the reference table of provinces says which comunidad each belongs to.
A deeper or ragged hierarchy (basins inside basins, administrative units that skip a level) needs a **parent–child table**, one row per member with its parent's key, or a **path column** that spells the whole chain (`ES/AN/SE/S000`); for a fixed four levels, columns are enough and the queries stay plain.

The pilot's stations are spread very unevenly, from 9 to 38 stations per province, which matters below.
We counted heatwave days per station for summer 2022 (a day inside a heatwave event of [chapter 8](#course-databases-ch8-built)) and kept, per station, its summer mean Tmax and its number of days with data.

(course-databases-ch9-built-rollup)=
## Every level in one query

`GROUP BY ROLLUP (comunidad, province)` groups by both columns, then by comunidad alone, then by nothing, and returns all three in one result; `GROUPING(...)` says which level a row belongs to, since the rolled-up column is NULL in a subtotal row:

```python
# Shapes: N_s = 511 stations; 22 provinces; 5 comunidades

# Σ hw_days at (comunidad, province), (comunidad) and () in one pass   [days]
rollup = duckdb.sql("""
    SELECT comunidad, province, sum(hw_days) AS hw_days,
           GROUPING(comunidad, province) AS level
    FROM stations GROUP BY ROLLUP (comunidad, province)""").df()
```

It returned 28 rows: 22 provinces, 5 comunidades and one for Spain, with 7,075 heatwave days in total and 4,406 in Andalucía.
The five comunidad rows added up to Spain exactly, which is the property a count has and a mean does not.
`GROUPING SETS ((comunidad), ())` asks for chosen levels only (6 rows here), and `CUBE` for every combination of the columns, which for a hierarchy is mostly nonsense (Sevilla without Andalucía).

**Drill-down** is the opposite move, from a total to the members behind it, and in a table it is a filter one level down: the stations of Sevilla ordered by heatwave days gave S000 with 32, S016 with 27 and S001 with 24.
I like to keep the roll-up and its drill-down side by side in a notebook, since a surprising total is usually one station.

(course-databases-ch9-built-additive)=
## What can be summed, and what cannot

A measure is **additive** if the value for a parent is the sum of the values for its children: counts, sums, totals of days or of emissions.
A mean is not, because it is a ratio, and a parent's mean is its children's means weighted by how much each contributes, which a list of means has forgotten.
With heatwave days per station:

$$
\bar{h}_{\text{Spain}} = \frac{\sum_c H_c}{\sum_c n_c} \neq \frac{1}{C} \sum_c \frac{H_c}{n_c},
$$ (eq-course-databases-ch9-built-pooled)

where $H_c$ is the total of heatwave days in comunidad $c$, $n_c$ its number of stations and $C$ the number of comunidades.
Intuitively, the left side gives every station one vote, and the right side gives every comunidad one vote, however many stations it has.

The pooled mean was 13.85 days per station; the mean of the five comunidad means was 11.80, and the mean of the 22 province means 13.37.
So the gap comes from the counts: Andalucía had 198 stations at 22.3 days each, Galicia 101 at 1.7, the Comunitat Valenciana 49 at 7.6, so averaging the averages gave the Comunitat Valenciana's 49 stations as much weight as Andalucía's 198 ([the figure below](#fig-course-databases-ch9-built-means)).
The same happened, more mildly, to the summer mean Tmax: day-weighted 33.91 °C, the mean of stations 33.89, the mean of province means 33.85.

(fig-course-databases-ch9-built-means)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch9/means-light.svg
:class: gs-only-light
:alt: Heatwave days per station in summer 2022 for five illustrative comunidades, as bars whose height is the mean and whose width is the number of stations; Andalucía is wide and tall, Galicia wide and short. A line at 13.85 marks the pooled mean over all 511 stations, a dashed line at 11.80 the mean of the five comunidad means.
```

```{image} ../images/course_databases_ch9/means-dark.svg
:class: gs-only-dark
:alt: Heatwave days per station in summer 2022 for five illustrative comunidades, as bars whose height is the mean and whose width is the number of stations; Andalucía is wide and tall, Galicia wide and short. A line at 13.85 marks the pooled mean over all 511 stations, a dashed line at 11.80 the mean of the five comunidad means.
```
:::

:::{div}
:class: gs-figcap
Each bar is a comunidad, as wide as its number of stations and as tall as its mean. The pooled mean weighs each bar by its area; the mean of means weighs each bar by one, so the small, cool ones pull Spain down.
:::
::::

Medians and percentiles are worse, because they cannot be recovered from the children's values at all, weighted or not.
The median station of Spain had 9.0 heatwave days; the sum of the five comunidad medians, the summary's 44, was nearly five times that, and the 90th percentiles summed to 115.2 against Spain's 31.0.
A median needs the stations themselves (or a sketch of their distribution, such as a t-digest, that does combine).

So the rule I follow is to carry the additive parts up the hierarchy and divide only at the level that was asked for.
For the mean Tmax, that means each comunidad keeps the sum of Tmax times days and the sum of days, and Spain divides the totals: rebuilt this way from five rows, Spain came out at 33.91 °C, the same as from the stations.

(course-databases-ch9-built-keys)=
## Multiscale keys

Administrative levels are one hierarchy; grids give another, where each cell splits into finer cells.
A **hierarchical key** writes the path from the coarsest cell to a fine one as a string, so a cell's parent is its key with the last character dropped.
We gave each station a **quadkey** at level 12 (each character picks one of four quarters of the cell above it, as map tiles do); H3 and geohash work the same way, and DuckDB's H3 extension computes H3 cells directly, though we could not install it for this build.

```python
# Shapes: N_s = 511 stations; one key of 12 characters each

# parent at level z = the first z characters of the key   [–]
duckdb.sql("""
    SELECT left(qk, 8) AS cell, sum(hw_days) AS hw_days
    FROM stations GROUP BY 1 ORDER BY 2 DESC LIMIT 1""")
```

At level 6 the stations fell into 8 cells, at level 8 into 70, at level 10 into 395, so rolling up a grid is shortening a string and grouping by it, and the hottest level-8 cell ('03111211') held 307 heatwave days.
The same rules about additive measures hold for cells as for comunidades.

(course-databases-ch9-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: averaging averages and summing medians across levels, which put Spain at 11.80 days per station instead of 13.85 and its median at 44 instead of 9.

The other is a stored roll-up left stale.
Pre-aggregating a level into a table of its own (a **materialised aggregate**) makes dashboards fast, and it is a copy.
We stored the comunidad totals, then corrected S000 in Sevilla from 32 heatwave days to 23 after a sensor fault was found; the stored Andalucía total stayed at 4,406 while the stations said 4,397.
A materialised aggregate needs a refresh tied to the corrections (a materialised view refreshed by the pipeline, or a trigger), or it must carry the version of the data it was built from, as [chapter 18](#course-databases-ch18-built) does for snapshots.

A quieter one is a grouped total that silently drops rows: a station with no province falls into a NULL group, which `ROLLUP`'s own NULLs can hide unless you read `GROUPING(...)` ([chapter 1](#course-databases-ch1-built) met the same NULL group in pandas).

(course-databases-ch9-built-tradeoffs)=
## Computing on the fly or storing each level

Computing every level on the fly with `ROLLUP` is always current, and for 511 stations it takes milliseconds, whereas storing each level is fast at a million stations and must be refreshed.
For the archive we compute on the fly and store only the levels a dashboard reads every minute, rebuilt by the pipeline after each correction.
Columns hold a fixed hierarchy simply, whereas a parent–child table or a path column holds a ragged one at the price of recursive queries.
Whatever we store, we keep it additive (sums and counts), so any level can be divided out later.

(course-databases-ch9-built-exercises)=
## Exercises

::::{exercise} The right national median
:label: ex-course-databases-ch9-built-median
The ministry asks again for Spain's median heatwave days, and Galicia will only send its summary, not its stations. What can you send?
::::

::::{solution} ex-course-databases-ch9-built-median
:class: dropdown
Not an exact median: it cannot be built from regional medians. Ask Galicia for its histogram of heatwave days per station (counts per number of days, which is additive), add it to the other comunidades' histograms, and read the median off the combined one; with integer days this is exact. A t-digest or another mergeable quantile sketch does the same for continuous values, approximately. This was not run.
::::

::::{exercise} Heatwave days per 1,000 km²
:label: ex-course-databases-ch9-built-area
A report wants heatwave station-days per 1,000 km² per comunidad, and then for Spain. Which parts do you carry up?
::::

::::{solution} ex-course-databases-ch9-built-area
:class: dropdown
Carry the sum of heatwave days and the area (both additive) for each comunidad, and divide at each level: Spain is the total days over the total area, not the mean of the comunidad rates. A rate per area is non-additive for the same reason as a mean, and averaging it would weight a small comunidad as much as a large one. This was not run.
::::

::::{exercise} Grouped splits
:label: ex-course-databases-ch9-built-splits
A model predicts heatwave days at a station from its neighbours. Why split train and test by province rather than by station, and how does the hierarchy help?
::::

::::{solution} ex-course-databases-ch9-built-splits
:class: dropdown
Neighbouring stations share weather, so a test station next to a training station leaks its answer and flatters the score. Assigning whole provinces (or whole quadkey cells at a chosen level) to train or test keeps neighbours together, and the hierarchy's columns make that a `GROUP BY` and a random draw per group, seeded. Splitting by comunidad is stricter still and leaves fewer groups.
::::

(course-databases-ch9-built-gave)=
## What the chapter gave back

The archive keeps its hierarchy as columns, computes every level with one `ROLLUP`, drills down with a filter, carries sums and counts so any level can be divided out, keys grid cells by their path, and refreshes stored roll-ups when a correction lands.
The national summary now comes from the stations: 13.85 heatwave days per station, and a median station of 9.
[Chapter 12](#course-databases-ch12) indexes the levels and keys for speed, and [chapter 11](#course-databases-ch11-built) looks at how the planner runs such a query.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch9)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with DuckDB 1.5 on illustrative data (511 made-up stations with Poisson heatwave-day counts, in real provinces and comunidades). The H3 extension could not be downloaded in the build environment, so the multiscale keys are quadkeys computed in Python. The figure is drawn by `docs/images/course_databases_ch9/make_svgs.py` from the build's per-comunidad counts. The exercise solutions were not run.
:::

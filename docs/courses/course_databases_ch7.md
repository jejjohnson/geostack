---
title: "Moving objects: the station that climbed 240 m"
subtitle: "GeoStack · Databases · chapter 7, built · 11 December 2026"
short_title: "7 · Moving objects, built"
description: "The eighth chapter of the databases course, built. It starts from a warming trend that came out anywhere between −0.90 and +1.32 °C per decade at stations that had moved, because every reading was joined to the station's current site; and it teaches moving objects on the station archive: positions valid over intervals, satellite footprints as polygons with start and end times, space–time boxes, points against segments, and the antimeridian. Every step runs with DuckDB, GeoPandas and Shapely on illustrative stations, granules and a drifter."
label: "course-databases-ch7-built"
date: "2026-12-11"
keywords: ["databases", "moving objects", "validity intervals", "footprints", "trajectories", "antimeridian", "GeoPandas"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The eighth chapter of the [databases](#course-databases) course, built.
It takes the card for [moving objects](#course-databases-ch7) and works through it on the Spanish station archive, starting from warming trends that made no sense at the stations that had moved.
Along the way we give each site a validity interval so a reading joins the site it was taken at, store satellite granules as footprints with times, ask which of them passed over a station and when, and keep trajectories in time order and footprints whole across the antimeridian.

+++

:::{important} TL;DR
- A station that moves is a sequence of sites, each valid over an interval: 59 of 820 stations moved once, and joined only to their current site, 346,473 readings got the wrong elevation.
- With the wrong elevation the sea-level-reduced trend at the moved stations ranged from −0.90 to +1.32 °C per decade around a true 0.35; joined by interval it was 0.35 ± 0.02.
- A satellite granule is one row with a footprint polygon and a start and end time, not a million pixel rows; "which granules passed over Sevilla between 10 and 19 July" found 12 of 2,000 with a space and time filter.
- A footprint across the antimeridian written naively spans 356° of longitude and 1,068 square degrees, covering places it never saw; split at 180° it is 12 square degrees.
- A drifter's 400 positions joined in time order make a path of 15.3°; joined in storage order, 161.4°.
:::

(course-databases-ch7-built-problem)=
## The problem: trends that made no sense

For a paper on summer warming, the team reduced every station's Tmax to sea level with a standard lapse rate (0.65 °C per 100 m) and fitted a trend per station from 1991 to 2024.
At most stations the trend was close to the regional 0.35 °C per decade.
At about sixty it was wild, from −0.9 to +1.3 °C per decade, and a reviewer asked whether those stations had moved.
They had: each had been relocated once (a new building, a new mast), most by a few hundred metres in height, and the archive's station table held only the current site, so every reading since 1991 had been reduced with the elevation of a site that did not exist when most of them were taken.

The card says a moving object's data is a path through space and time, and the first question is which object was where, and when.
A station that moves once is the simplest case of that, and a satellite that crosses Spain twice a day is the most common.
So the question for this chapter is how we store things whose position changes over time so that every measurement meets the position it was taken at.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stages 1 (*Stations*) and 3 (*Grids*) ([](#tbl-course-databases-stages)).
It builds on [chapter 3](#course-databases-ch3-built) for geometries and [chapter 4](#course-databases-ch4-built) for series keyed by site and time.
Stations, granules and the drifter are illustrative, and every number below comes from running the steps with DuckDB 1.5, GeoPandas 1.2 and Shapely 2.

(course-databases-ch7-built-sites)=
## Sites valid over intervals

A station that moves keeps its identifier and changes its site, so the site belongs in a table of its own with a **validity interval**: each row says where the station was, at what elevation, from `valid_from` (included) until `valid_to` (excluded).
A station that never moved has one row open until a far-future date; a station that moved once has two, the first closed on the day of the move.
We then join each reading to the site whose interval contains its date:

```python
# Shapes: N_v = 879 site versions for 820 stations; N_o = 10,183,580 readings

# the site of station i on day d: valid_from ≤ d < valid_to
duckdb.sql("""
    SELECT o.station_id, o.date, o.tmax, s.elev_m
    FROM tmax o JOIN station_site s
      ON o.station_id = s.station_id
     AND o.date >= s.valid_from AND o.date < s.valid_to""")
```

Both versions of the join returned 10,183,580 rows, one per reading, so nothing in the row count gave the mistake away.
Joined by interval, every reading got the elevation it was taken at; joined to the current site only, 346,473 readings at the 59 moved stations got the elevation of a site they were not taken at.

The trend makes the cost concrete, so we fitted it both ways.
The sea-level reduction adds the lapse rate times the elevation, T₀ = T + Γ z, where Γ is 0.0065 °C per metre and z the site's elevation, so a reading reduced with the wrong z is off by Γ times the height of the move.
Station 0000 moved on 3 November 2013 from 931 m to 691 m, 240 m down; reduced with its current elevation, its readings from before the move were 1.56 °C too cool, which a trend fit reads as warming.
Over the 59 moved stations, the trend by interval was 0.35 ± 0.02 °C per decade, the true value, and by current site 0.20 ± 0.71, anywhere from −0.90 to +1.32.

(fig-course-databases-ch7-built-move)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch7/move-light.svg
:class: gs-only-light
:alt: Annual mean sea-level-reduced Tmax at illustrative station 0000 from 1991 to 2024, computed two ways. Joined to the site valid at each date, the series rises smoothly. Joined to the current site only, every year before the 2013 move is about 1.6 °C cooler, so the series jumps at the move and its fitted trend is far steeper (0.96 against 0.36 °C per decade).
```

```{image} ../images/course_databases_ch7/move-dark.svg
:class: gs-only-dark
:alt: Annual mean sea-level-reduced Tmax at illustrative station 0000 from 1991 to 2024, computed two ways. Joined to the site valid at each date, the series rises smoothly. Joined to the current site only, every year before the 2013 move is about 1.6 °C cooler, so the series jumps at the move and its fitted trend is far steeper (0.96 against 0.36 °C per decade).
```
:::

:::{div}
:class: gs-figcap
One station that moved 240 m down in 2013, as the build reduced it to sea level. Joined by validity interval, the series is continuous; joined to the current site, the move becomes a step that a trend fit reads as warming.
:::
::::

Detecting moves that nobody recorded is homogenisation (we do not attempt it here), a statistical subject of its own; what the database owes it is a place to record the moves that are known, and a join that uses them.

(course-databases-ch7-built-footprints)=
## Footprints: where and when a sensor looked

A satellite moves on every scene, which is the other extreme.
Its data arrives as **granules**, a few minutes of a swath each, and a granule's pixels stay in its file; what the database keeps is one row per granule, with its **footprint** (the polygon it covers) and its start and end times.
"Which granules passed over Sevilla between 10 and 19 July 2022?" is then a filter in space and time on that table:

```python
# Shapes: N_g = 2,000 granule footprints, each a polygon with [t_start, t_end)

# footprint ∩ point ≠ ∅  and  t ∈ [10 Jul, 20 Jul)
over = footprints[
    footprints.intersects(Point(-5.88, 37.42))
    & (footprints.t_start >= "2022-07-10")
    & (footprints.t_end < "2022-07-20")
]
```

It found 12 of the 2,000 granules of July. So we never touched a pixel to answer it.
One granule at 1 km is about a million pixels, so storing pixels as rows would have turned 2,000 granules into two billion rows to answer a question the footprints answer from 2,000.
A footprint with its times is a **space–time box** in the coarsest sense, and at scale the table gets a spatial index on the footprint and an ordinary index (or a partition) on time, so the filter reads only candidates ([chapter 12](#course-databases-ch12)); matching each selected granule's pixels to the station is then work for the files, as in [chapter 5](#course-databases-ch5-built-extract).

(course-databases-ch7-built-trajectories)=
## Trajectories: points or segments

A drifter, an aircraft or an Argo float leaves a **trajectory**, a sequence of positions with times.
Stored as one row per point (time, longitude, latitude), it is easy to append and query by time, and it says nothing about the path between points; stored as one line per segment or per track, it is compact and draws well, and its geometry has no times unless the type carries them (moving-object types such as MobilityDB's do).
For most work I would keep points as the record and build lines from them, ordered by time, when they are needed.

The order matters more than it looks.
We built a drifter's 400 positions, six hours apart, and joined them into a line twice: in time order the path was 15.3° long; in the order the rows happened to be stored, 161.4°, a scribble across the basin.
A table has no order, so every query that builds a line sorts by time first.
Argo floats add **profiles**, a column of measurements at each surfacing, which belong in their own table keyed to the trajectory point, not as columns of it.

(course-databases-ch7-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: keeping only a station's current site, which put 346,473 readings at the wrong elevation and turned the trend at moved stations into noise.

The classic mistake is a footprint across the antimeridian.
A granule over Fiji from 178° E to 178° W, written as one polygon with those longitudes, is read as running the other way round the planet: it spanned 356° of longitude and 1,068 square degrees, and it intersected a box at 5° W on the same latitude, half a world away.
Split into two polygons at 180°, it covered 12 square degrees and intersected nothing it should not.
GeoJSON's standard requires that split, and a global footprint table should check every polygon's longitude span.

Another is pixels stored as rows, which multiplied the granule table a millionfold for no question it answers better.

The last is a trajectory without time order, ten times too long in the build.

(course-databases-ch7-built-tradeoffs)=
## Choosing a representation

Sites with validity intervals cost a second table and an interval join, whereas a single current site is simpler and silently wrong for every reading before a move.
One row per trajectory point is easy to append and large, whereas one geometry per track is compact and needs interpolation to answer "where was it at 14:00".
Footprints answer coverage questions from one row per granule, whereas the pixels answer value questions and stay in the files.
For the station archive we keep sites with validity intervals, granule footprints with times in GeoParquet (or PostGIS for a shared catalogue), and trajectories as ordered points.

(course-databases-ch7-built-exercises)=
## Exercises

::::{exercise} Recording a move
:label: ex-course-databases-ch7-built-move
Station 3195 moves on 1 March 2027 to a new mast 40 m higher. Write the two statements that record it, and the check that no station ever has two sites valid on the same day.
::::

::::{solution} ex-course-databases-ch7-built-move
:class: dropdown
Close the open row (`UPDATE station_site SET valid_to = DATE '2027-03-01' WHERE station_id = '3195' AND valid_to = DATE '9999-12-31'`) and insert the new one from that date, in one transaction. The check is a self-join looking for overlapping intervals of one station (`a.valid_from < b.valid_to AND b.valid_from < a.valid_to` with a different row id), which should return nothing; PostgreSQL can enforce it with an exclusion constraint on (`station_id`, `daterange(valid_from, valid_to)`) using `btree_gist`, as [chapter 18](#course-databases-ch18-built) does for valid time. These statements were not run.
::::

::::{exercise} Clear-sky granules for a station
:label: ex-course-databases-ch7-built-clear
The granule table gains a column with each footprint's cloud fraction. Write the query for land-surface-temperature granules over station 5783 in July 2022 with less than 20 % cloud, and say what the cloud fraction of a whole granule does and does not tell you about the station.
::::

::::{solution} ex-course-databases-ch7-built-clear
:class: dropdown
Filter by intersection with the station's point, by time, and by `cloud_fraction < 0.2`. A granule's cloud fraction is a summary of the whole footprint, so a mostly clear granule can still be cloudy over the station and a mostly cloudy one clear there; the filter narrows the candidates, and the pixel's own cloud mask, read from the file at the station, decides. The query was not run.
::::

::::{exercise} Where was the drifter?
:label: ex-course-databases-ch7-built-where
Given the drifter's points every six hours, estimate its position at 14:00 on 3 July, and say what this assumes.
::::

::::{solution} ex-course-databases-ch7-built-where
:class: dropdown
Take the points just before and after 14:00 (by time order), and interpolate linearly between them by the fraction of the interval elapsed. It assumes straight, constant-speed motion over six hours, which is wrong in an eddy; the uncertainty grows with the gap, so a positions table that records its sampling interval lets a user judge it.
::::

(course-databases-ch7-built-gave)=
## What the chapter gave back

The archive now keeps stations as sites valid over intervals, so every reading meets the site it was taken at, satellite granules as footprints with times, so coverage questions are filters on one row per granule, and trajectories as points ordered in time, with footprints kept whole across the antimeridian.
[Chapter 12](#course-databases-ch12) indexes these geometries and intervals for speed, and [chapter 18](#course-databases-ch18-built) generalises validity intervals to every fact that changes.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch7)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with DuckDB 1.5, GeoPandas 1.2 and Shapely 2 on illustrative data (820 made-up stations of which 59 moved once, 2,000 made-up granule footprints over July 2022, one made-up drifter). The lapse rate is the standard-atmosphere 0.0065 °C per metre. The figure is drawn by `docs/images/course_databases_ch7/make_svgs.py` from the build's station 0000. The exercise solutions were not run.
:::

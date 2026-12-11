---
title: "Spatial queries: the neighbours that were measured in degrees"
subtitle: "GeoStack · Databases · chapter 12, built · 11 December 2026"
short_title: "12 · Spatial queries, built"
description: "The thirteenth chapter of the databases course, built. It starts from a gap-filling run that picked the wrong nearest neighbours for 222 of 800 stations, because distances were measured in degrees; and it teaches spatial and spatiotemporal queries on the station archive: predicates and units, filter and refine with a spatial index, projected geometry against distances on the spheroid, nearest neighbours, points in polygons, and as-of joins in time. Every step runs with GeoPandas, Shapely, pyproj and DuckDB on illustrative stations and an ERA5-Land-like grid."
label: "course-databases-ch12-built"
date: "2026-12-11"
keywords: ["databases", "spatial queries", "spatial joins", "nearest neighbours", "geography", "projections", "as-of joins", "GeoPandas", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The thirteenth chapter of the [databases](#course-databases) course, built.
It takes the card for [spatial and spatiotemporal queries](#course-databases-ch12) and works through it on the Spanish station archive, starting from a gap-filling run whose neighbours were measured in degrees.
Along the way we see why a degree is not a distance, match stations to grid cells by filtering with an index and refining with exact distances, compare a projected plane with the spheroid, find nearest neighbours and points in polygons, and join readings to calibrations "as of" their time.

+++

:::{important} TL;DR
- At 40° N a degree of longitude is 85.4 km and a degree of latitude 111.0 km, so a distance in degrees is not a distance: ranked that way, 222 of 800 stations got a different set of three nearest neighbours.
- "Within 25 km" written as "within 0.25°" put 925 station–cell pairs in that were outside and left 1,800 out that were inside, of 16,242.
- Filter and refine: a spatial index proposed 20,517 candidate pairs from bounding boxes, exact distances kept 16,210, in 69 ms; measuring every station against every cell took 5.1 s.
- A projected plane (ETRS89 / UTM 30N) is accurate near its centre and drifts away from it: a 25 km distance was 4 parts in 10,000 off near Madrid and 43 in Menorca, so 32 pairs on the edge of 25 km flipped.
- An as-of join gives each reading the latest calibration at or before it; joining on equal times matched 2 of 365 days.
:::

(course-databases-ch12-built-problem)=
## The problem: neighbours by the wrong ruler

The archive fills short gaps in a station's record from its three nearest neighbours, weighted by distance.
A hydrologist checking a filled series in Soria noticed that one of the three neighbours was 70 km to the north while a station 55 km to the east had been skipped.
The query had ranked neighbours by `sqrt((lon₁ − lon₂)² + (lat₁ − lat₂)²)`, which treats a degree east and a degree north as the same length, and they are not.
Rerun with distances in metres, 222 of the 800 stations got a different set of three nearest neighbours, so more than a quarter of the gap-filling had leaned on the wrong stations.

The card says spatial queries are filter, then refine.
They are also queries in units, so the question for this chapter is how we ask "near", "nearest" and "inside" of a database so that the answer is in metres and arrives fast.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stages 1 (*Stations*) and 3 (*Grids*) ([](#tbl-course-databases-stages)).
It builds on [chapter 3](#course-databases-ch3-built) for geometries and coordinate reference systems and [chapter 11](#course-databases-ch11-built) for joins and plans.
The 800 stations are illustrative, scattered over mainland Spain's box, and the grid is ERA5-Land-like (0.1°, 9,828 cell centres); every number below comes from running the steps with GeoPandas 1.2, Shapely 2.2, pyproj 3.8 and DuckDB 1.5.
DuckDB's spatial extension could not be installed in the build environment, so the spatial joins ran in GeoPandas; DuckDB and PostGIS express them as `ST_DWithin` and `ST_Intersects`.

(course-databases-ch12-built-units)=
## Predicates and units

A spatial query asks a **predicate** of two geometries: do they intersect, is one within the other, is one within a distance of the other, and which are nearest.
The predicate is exact geometry; the trouble is the units it measures in.
Longitude and latitude are angles, and on the ellipsoid the length of a degree of longitude shrinks with the cosine of latitude:

$$
\Delta x \approx R \cos\varphi \, \Delta\lambda, \qquad \Delta y \approx R \, \Delta\varphi,
$$ (eq-course-databases-ch12-built-degree)

where λ is longitude, φ latitude and R the Earth's radius (both angles in radians).
Intuitively, the meridians converge towards the poles, so at Spain's latitudes a degree east is about three quarters of a degree north.
pyproj measured it on the WGS84 ellipsoid: at 40° N, one degree of longitude is 85.4 km and one of latitude 111.0 km.

So a circle of 0.25° drawn in degrees is an ellipse on the ground, 43 km wide and 56 km tall, whereas the question was a circle of 25 km.
We matched every grid cell to the stations within 25 km both ways ([the figure below](#fig-course-databases-ch12-built-units)): of the 16,242 pairs truly within 25 km, the degree version missed 1,800 to the east and west, where the ellipse is narrower than the circle, and wrongly included 925 to the north and south, where it is taller.
Nearest-neighbour ranking inherits the same distortion, which is the opening problem.

(fig-course-databases-ch12-built-units)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch12/units-light.svg
:class: gs-only-light
:alt: Stations around ERA5-Land-like cell centres, plotted in kilometres east and north of the cell, from a sample of 1,600 station–cell pairs. A circle of radius 25 km is drawn with an ellipse 43 km wide and 56 km tall, which is 0.25 degrees on the ground at 40 degrees north. Stations inside both are filled, stations inside only the ellipse are marked as wrongly in, near the poles of the ellipse, and stations inside only the circle are marked as missed, east and west.
```

```{image} ../images/course_databases_ch12/units-dark.svg
:class: gs-only-dark
:alt: Stations around ERA5-Land-like cell centres, plotted in kilometres east and north of the cell, from a sample of 1,600 station–cell pairs. A circle of radius 25 km is drawn with an ellipse 43 km wide and 56 km tall, which is 0.25 degrees on the ground at 40 degrees north. Stations inside both are filled, stations inside only the ellipse are marked as wrongly in, near the poles of the ellipse, and stations inside only the circle are marked as missed, east and west.
```
:::

:::{div}
:class: gs-figcap
"Within 0.25°" against "within 25 km", seen from the cell. Every station is placed in kilometres east and north of its cell, so the 25 km question is a circle and the 0.25° answer is an ellipse; the two disagree in four crescents.
:::
::::

(course-databases-ch12-built-filter)=
## Filter, then refine

Measuring every station against every cell is 9,828 × 800, about 7.9 million geodesic distances, and it took 5.1 s.
A spatial join instead runs in two steps.
The **filter** step asks a spatial index which stations' bounding boxes overlap each cell's 25 km buffer, a cheap rectangle test that returns a superset; the **refine** step computes the exact distance for those candidates only.
The index is an R-tree (here Shapely's STRtree, in PostGIS a GiST index, in DuckDB an R-tree from the spatial extension), which [chapter 15](#course-databases-ch15-built) builds and times.

```python
# Shapes: N_c = 9,828 cell centres; N_s = 800 stations; EPSG:25830 (metres)

# filter: bbox(buffer(c, 25 km)) ∩ bbox(s) ≠ ∅   [candidate pairs]
tree = shapely.STRtree(stations_m.geometry.values)
candidates = tree.query(cells_m.geometry.buffer(25_000).values)

# refine: ‖c − s‖ ≤ 25 km on the projected plane   [m]
dist = shapely.distance(
    cells_m.geometry.values[candidates[0]], stations_m.geometry.values[candidates[1]]
)
near = candidates[:, dist <= 25_000]
```

The filter returned 20,517 candidate pairs and the refine kept 16,210, in 69 ms for both steps, seventy times faster than the brute force, with the box test throwing away more than 99.7 % of the pairs before any distance was computed.
The card puts it as two scales: the bounding box is the coarse test, the geometry the fine one.
In SQL the same join is one line, `ON ST_DWithin(c.geom, s.geom, 25000)` on projected geometries, and the planner does the filter and the refine for you when an index exists.

(course-databases-ch12-built-geography)=
## Geometry on a plane, or geography on the spheroid

The join above ran in metres on a **projected** plane, ETRS89 / UTM zone 30N (EPSG:25830), Spain's usual choice, which makes distances fast Euclidean arithmetic.
A projection stretches the surface to flatten it, though, and the stretch grows away from the projection's central meridian (3° W for zone 30).
We measured the same 0.3° east–west step, about 25 km, in three places: near Madrid UTM was 4 parts in 10,000 short of the distance on the ellipsoid, in Galicia 20 long and in Menorca 43 long.
Across the 16,210 pairs kept, UTM disagreed with the geodesic distance by a median of 8 m and at most 83 m, which flipped 32 pairs on the edge of 25 km (16,210 against 16,242).

The alternative is **geography**: coordinates stay in longitude and latitude, and distances are computed on the spheroid (`geography` in PostGIS, `ST_DWithin_Spheroid` in DuckDB, `pyproj.Geod` in Python).
It is right everywhere and slower, and for Spain-sized work a national projection is usually good enough, whereas for anything continental or global I would use geography or measure in the projection that fits each region.
What never works is the third option, geometry in degrees, which is the opening problem.

(course-databases-ch12-built-nearest)=
## Nearest neighbours and points in polygons

A **k-nearest-neighbour** query has no distance threshold, so a plain filter cannot bound it; an index answers it by visiting tree nodes in order of their distance to the query point and stopping once k results are closer than any remaining node.
GeoPandas wraps this as `sjoin_nearest`:

```python
# Shapes: N_s = 800 stations in EPSG:25830

# for each station s, argmin_{s' ≠ s} ‖s − s'‖   [m]
nn = gpd.sjoin_nearest(stations_m, stations_m, distance_col="dist_m", exclusive=True)
```

It returned the nearest other station for all 800 in 15 ms, a median of 16.4 km away; in PostGIS the same query is `ORDER BY a.geom <-> b.geom LIMIT 3` in a lateral join, which a GiST index answers without a full scan.
A **point in polygon** query (stations within a comunidad) is a spatial join with the `within` predicate; on a made-up polygon over western Andalucía it found 81 stations, and it runs through the same filter-and-refine with the polygon's bounding box first.

(course-databases-ch12-built-asof)=
## Joins in time: as of

Spatiotemporal questions add a time axis, and the commonest time join is not equality but **as of**: give each reading the latest record at or before its time.
Station S000's sensor was recalibrated three times (November 2021, March 2022, August 2022), and each daily reading of 2022 must use the offset in force that day:

```python
# Shapes: 365 daily readings; 3 calibrations

# offset(t) = offset of the latest calibration with t_cal ≤ t   [°C]
duckdb.sql("""
    SELECT o.t, o.raw + c.offset AS tmax, c.t AS cal_t
    FROM obs o ASOF JOIN cal c
      ON o.station_id = c.station_id AND o.t >= c.t""")
```

It returned 365 rows: 73 days under the 2021 calibration, 139 under March's and 153 under August's, and pandas' `merge_asof` gave the same offsets.
An equality join on time matched 2 rows, the two days a calibration happened to fall on, and joining on station alone then filtering `t >= cal_t` returned 810 rows, each day once for every earlier calibration.
A space–time window (stations within 25 km of a fire, within six hours of its detection) is a spatial predicate and an interval condition in one join, and it uses both an index on the geometry and one on time.

(course-databases-ch12-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: distances in degrees, which changed the nearest neighbours of 222 stations and the 25 km matchups of 2,725 pairs.

The second is geometry where geography is needed, a projection used far from its centre; in Spain it moved 32 pairs across a 25 km threshold, and on a continental grid in one projection it would move many more.

The third is a spatial join with no index on either side, which is a nested loop of exact distances, seventy times slower here and quadratic as both sides grow.

(course-databases-ch12-built-tradeoffs)=
## Choosing a representation

Geography is right on the sphere and slower; projected geometry is fast and right only near its projection centre; degrees are fast and wrong.
For the archive we store longitude and latitude (EPSG:4326) as the record, keep a projected column in EPSG:25830 for the mainland joins, and use geodesic distances for anything that crosses zones or reaches the Canaries.
An as-of join needs both sides sorted by time within each key, which the engines do for you, and pandas' `merge_asof` asks you to sort first.

(course-databases-ch12-built-exercises)=
## Exercises

::::{exercise} The Canaries
:label: ex-course-databases-ch12-built-canaries
The archive adds 60 stations in the Canary Islands, near 28° N, 16° W. What happens to the EPSG:25830 column there, and what would you use instead?
::::

::::{solution} ex-course-databases-ch12-built-canaries
:class: dropdown
They lie about 13° west of zone 30's central meridian, far outside the zone, so UTM 30N distances there are badly stretched (the scale error grows roughly with the square of the distance from the central meridian). Use REGCAN95 / UTM zone 28N (EPSG:4083) for the islands, or geodesic distances for any query that mixes the islands with the mainland. This was not run.
::::

::::{exercise} Three nearest in SQL
:label: ex-course-databases-ch12-built-knn
Write the three-nearest-neighbours query for every station in PostGIS so that it uses a GiST index, and say why the card's version with a window function over a self-join does not.
::::

::::{solution} ex-course-databases-ch12-built-knn
:class: dropdown
`SELECT a.station_id, n.station_id, n.d FROM stations a CROSS JOIN LATERAL (SELECT b.station_id, a.geom <-> b.geom AS d FROM stations b WHERE b.station_id <> a.station_id ORDER BY a.geom <-> b.geom LIMIT 3) n`. The `ORDER BY ... <-> ... LIMIT` inside the lateral subquery is what the GiST index answers by walking its tree in distance order; a self-join ranked with `row_number()` computes all 800 × 799 distances first and sorts them, which no index can shortcut. With geometry in EPSG:25830 the distances are metres. This was not run.
::::

::::{exercise} A space–time matchup
:label: ex-course-databases-ch12-built-matchup
For each satellite land-surface-temperature granule footprint, find the stations inside it with a reading within 30 minutes of the overpass. Which indexes does the join use?
::::

::::{solution} ex-course-databases-ch12-built-matchup
:class: dropdown
Join footprints to stations with `ST_Intersects(f.geom, s.geom)` (a spatial index on the stations, or on the footprints), then join the station's hourly readings with `r.t BETWEEN f.t − 30 min AND f.t + 30 min` (an index or sort on `(station_id, t)`). Filtering footprints to the time window first, and stations to the footprint's box second, keeps both intermediate results small, which is [chapter 11](#course-databases-ch11-built)'s push-down. This was not run.
::::

(course-databases-ch12-built-gave)=
## What the chapter gave back

The archive's gap-filling now ranks neighbours in metres, matches stations to grid cells by filtering with an index and refining with exact distances, keeps a projected column for the mainland and geodesic distances for the rest, and gives readings their calibration as of their time.
[Chapter 15](#course-databases-ch15-built) builds the indexes behind the filter step, and [chapter 14](#course-databases-ch14-built) looks at how the rows they point to are stored.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch12)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with GeoPandas 1.2, Shapely 2.2, pyproj 3.8 and DuckDB 1.5 on illustrative data (800 made-up stations uniformly over mainland Spain's box, a 0.1° grid of cell centres, three made-up calibrations). Geodesic distances are pyproj's on the WGS84 ellipsoid. The western-Andalucía polygon is made up. The figure is drawn by `docs/images/course_databases_ch12/make_svgs.py` from a random sample of 1,600 of the build's station–cell pairs. The exercise solutions were not run.
:::

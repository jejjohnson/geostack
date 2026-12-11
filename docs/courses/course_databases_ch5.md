---
title: "Fields over time: a grid beside the stations"
subtitle: "GeoStack · Databases · chapter 5, built · 11 December 2026"
short_title: "5 · Datacubes, built"
description: "The sixth chapter of the databases course, built. It starts from a comparison of stations against a gridded Tmax product in which three quarters of the stations disagreed with the grid by twice the usual spread, because the cube's longitudes ran from 0 to 360 and every station west of Greenwich was matched to the grid's first column; and it teaches datacubes on the station archive: arrays as storage and coordinates as index, slicing by coordinate ranges, extracting a cube at points, reductions along axes, and why the cube stays an array while only the extract becomes a table. Every step runs with xarray and Zarr on an illustrative E-OBS-like cube."
label: "course-databases-ch5-built"
date: "2026-12-11"
keywords: ["databases", "datacubes", "xarray", "Zarr", "extraction", "collocation", "E-OBS"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The sixth chapter of the [databases](#course-databases) course, built.
It takes the card for [fields over time](#course-databases-ch5) and works through it on the Spanish station archive, starting from a station-against-grid comparison that went wrong because two datasets disagreed about where longitude starts.
Along the way we keep a gridded Tmax product as an array indexed by its coordinates, slice and reduce it there, extract it at every station and date, and join only that small extract back to the station table.

+++

:::{important} TL;DR
- A cube of 365 days on an 80 × 140 grid holds 4.1 million values in 13.8 MB of Zarr; flattened, the same values are 4.1 million rows, and the cube answered a box's summer mean in 7 ms against 23 ms for the flattened table.
- Extraction is a join between a table and a cube: 299,300 station-days took 0.10 s as one vectorised nearest-cell selection, and station minus grid had a mean of 0.35 °C and a spread of 1.15 °C.
- With the cube's longitudes in 0 to 360 and the stations in −180 to 180, the 606 stations west of Greenwich were all matched to the column at 0.05° and their spread doubled to 1.96 °C, without an error.
- Matching the grid one day off raised the spread from 1.15 to 1.48 °C, which looks like a worse product rather than a mistake.
- Reductions along axes stay in the cube too.
The summer mean map ranged from 24.1 to 35.1 °C, computed without leaving the array.
:::

(course-databases-ch5-built-problem)=
## The problem: three quarters of the stations disagree

The team wanted to know how well a gridded daily Tmax product (E-OBS-like, 0.1°) agreed with its own station archive in 2022, before using the grid to fill gaps.
The comparison came back alarming: most stations disagreed with the grid by twice the usual spread, and the disagreement had no geographic pattern a meteorologist could explain.
The cause was not meteorological.
The grid file stored longitude from 0 to 360, as many global products do, and the stations stored it from −180 to 180.
A nearest-cell lookup with a negative longitude in a cube whose smallest longitude is 0.05 picked that first column for every station west of Greenwich, which in Spain is most of them.

The card says a gridded product is not rows but a block of numbers over latitude, longitude and time, kept as an array, with only the small extracts becoming tables.
The extract is where the two worlds meet, and where their conventions (longitude ranges, time steps, the cell a point falls in) have to agree.
So the question for this chapter is how to store a gridded field, ask it questions, and join it to station data without silently comparing the wrong cells.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 3 (*Grids*) ([](#tbl-course-databases-stages)).
It builds on [chapter 2](#course-databases-ch2-built) and [chapter 4](#course-databases-ch4-built); the stores themselves, chunks and object storage, are [chapter 21](#course-databases-ch21)'s.
The cube and the stations are illustrative (a smooth climate with a seasonal cycle and day-to-day weather on a 0.1° grid over Iberia, and 820 stations that see their own site with a small offset from their cell), and every number below comes from running the steps with xarray 2026.12 and Zarr 3.4.

(course-databases-ch5-built-cube)=
## The array is the storage, the coordinates are the index

A **datacube** stores values on a regular grid of dimensions, here time, latitude and longitude.
A **coordinate** array along each dimension says which day, which latitude and which longitude each index is.
xarray holds the cube with its coordinates and attributes, and Zarr stores it on disk as compressed chunks:

```python
# Shapes: (T = 365, N_lat = 80, N_lon = 140) = 4,088,000 values
cube = xr.Dataset(
    {"tx": (("time", "latitude", "longitude"), tx)},
    coords={"time": days, "latitude": lat, "longitude": lon},
)
cube.tx.attrs.update(units="degC", long_name="daily maximum temperature")
cube.to_zarr("eobs_tmax.zarr", encoding={"tx": {"chunks": (366, 20, 20)}})
```

The year took 13.8 MB.
The coordinates make it an index: asking for the summer mean over a one-degree box around Sevilla is a selection by coordinate ranges, which xarray turns into array slices without looking at the rest of the cube.

```python
# mean over t ∈ JJA, φ ∈ [37°, 38°], λ ∈ [−6°, −5°]   [°C]
box = cube.tx.sel(
    time=cube.time.dt.month.isin([6, 7, 8]),
    latitude=slice(37, 38),
    longitude=slice(-6, -5),
).mean()
```

It gave 34.541 °C in 7 ms.
We also flattened the cube into a table, one row per cell and day, to compare: 4,088,000 rows, 19 MB of Parquet, and the same summer mean from DuckDB in 23 ms.
At this size both are fast, and the card's warning is about scale: a decade of ERA5-Land at 0.1° hourly over Europe flattened is tens of billions of rows, every query a scan, whereas the cube's slices still touch only the chunks they need.
Reductions along axes stay in the cube too; the summer mean map, a reduction over time, ranged from 24.1 °C in the north-west to 35.1 °C in the Guadalquivir valley.

(course-databases-ch5-built-extract)=
## Extraction: the join between a table and a cube

Comparing stations with the grid needs the grid's value at each station and date, which is a join between a table (station, date, latitude, longitude) and a cube.
Write x_i for station-day i, with date t_i and position (φ_i, λ_i); its extract is the value of the cell that contains it,

```{math}
:label: eq-course-databases-ch5-built-extract
g_i = T\big(t_i,\; \mathrm{nearest}(\varphi_i),\; \mathrm{nearest}(\lambda_i)\big)
```

where T is the cube and nearest picks the closest coordinate on each axis.
Intuitively, each row of the table points at one value of the cube.
xarray's vectorised indexing fetches all of them at once when the indexers share a dimension:

```python
# Shapes: N_o = 299,300 station-days; cube (365, 80, 140)
# g_i = T(t_i, nearest φ_i, nearest λ_i)   [°C]
# (T, N_lat, N_lon) → (N_o,)
on_obs = dict(dims="obs")
g = cube.tx.sel(
    time=xr.DataArray(obs.date.values, **on_obs),
    latitude=xr.DataArray(obs.lat.values, **on_obs),
    longitude=xr.DataArray(obs.lon.values, **on_obs),
    method="nearest",
).values
obs = obs.assign(tmax_grid=g, diff=obs.tmax - g)
```

The 299,300 values came out in 0.10 s, and station minus grid had a mean of 0.35 °C and a standard deviation of 1.15 °C, which is what a station seeing its own site against a 10 km cell should look like.
The extract is now an ordinary column of the station table.
Every question about agreement (by station, by month, by elevation) is a query from here on, which is the card's rule: keep the cube as an array, extract at the boundary, and join there.
Nearest-cell is the simplest collocation; interpolating between cells, or averaging the cells within a radius, are choices of [algorithms chapter 14](#course-algorithms-ch14), and whichever we use belongs in the extract's metadata.

(fig-course-databases-ch5-built-extract)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch5/extract-light.svg
:class: gs-only-light
:alt: A map of the illustrative 2022 summer mean of the gridded Tmax over Iberia, coloured from about 24 °C in the north-west to 35 °C in the south, coarsened to half a degree, with 300 stations drawn as dots coloured by their mean station minus grid difference.
```

```{image} ../images/course_databases_ch5/extract-dark.svg
:class: gs-only-dark
:alt: A map of the illustrative 2022 summer mean of the gridded Tmax over Iberia, coloured from about 24 °C in the north-west to 35 °C in the south, coarsened to half a degree, with 300 stations drawn as dots coloured by their mean station minus grid difference.
```
:::

:::{div}
:class: gs-figcap
The cube reduced along time (the summer mean, coarsened for drawing) and the table extracted from it at the stations, as the build made them. The map is a reduction inside the array; the dots are a join between the array and a table.
:::
::::

(course-databases-ch5-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem.
We relabelled the cube's longitudes to run from 0 to 360 and repeated the extraction.
xarray did what it was asked: for a station at −4.38° the nearest longitude in a coordinate that starts at 0.05 is 0.05, so all 606 stations west of Greenwich were compared with the same column of cells near the Mediterranean coast.
Their station minus grid spread went from 1.16 to 1.96 °C and their mean from 0.36 to 0.63, with no error anywhere.
Check the coordinate ranges of both sides before any join (`cube.longitude.min()`, `stations.lon.min()`), and convert one to the other's convention explicitly; `method="nearest"` will always find something.

The classic mistake is flattening a cube into a table, which turns every question into a scan and every slice into a filter over billions of rows.

Another is extracting at the wrong time step.
We matched each station-day to the grid's next day instead of its own, and the spread rose from 1.15 to 1.48 °C.
That is easy to read as "the grid is worse than we thought" rather than "we matched the wrong day".
It happens whenever products define the day differently (E-OBS days are station days, ERA5 hourly values must be turned into local days as in [chapter 4](#course-databases-ch4-built-time)).

The last is extracting without recording how: which product version, which collocation (nearest, bilinear, radius), and which longitude and time conventions, so that a later reader cannot tell what the extract column means.

(course-databases-ch5-built-tradeoffs)=
## Choosing array or table

Keeping a field as an array makes slicing and reductions cheap and stores it compactly, whereas joining it to tables is awkward until the values are extracted.
Flattening it into a table makes joins trivial, whereas every other question becomes a scan of one row per cell and time step.
Array databases (TileDB, rasdaman) offer queries on arrays with database guarantees, whereas Zarr behind xarray is simpler and is what most geoscience data now arrives in.
For the station archive I would keep E-OBS and ERA5-Land as Zarr cubes, catalogue them in a table of metadata (product, version, path, time range), extract at stations once per product version, and keep the extracts as tables joined on station and date.

(course-databases-ch5-built-exercises)=
## Exercises

::::{exercise} Fixing the longitudes
:label: ex-course-databases-ch5-built-lon
Write the two lines that convert a cube from 0–360 to −180–180 longitudes, and the assertion you would put before every extraction.
::::

::::{solution} ex-course-databases-ch5-built-lon
:class: dropdown
`cube = cube.assign_coords(longitude=((cube.longitude + 180) % 360) - 180).sortby("longitude")`, sorting so that slices by range keep working. Before extracting, assert that every station's longitude lies within the cube's longitude range (and the same for latitude and time), e.g. `assert cube.longitude.min() <= obs.lon.min() and obs.lon.max() <= cube.longitude.max()`, so that a convention mismatch fails instead of snapping to the edge. This was not run.
::::

::::{exercise} A radius instead of a cell
:label: ex-course-databases-ch5-built-radius
Change the extraction to average the grid cells within 15 km of each station. What changes in the cost and in what the extract means?
::::

::::{solution} ex-course-databases-ch5-built-radius
:class: dropdown
For each station, find the cells whose centres lie within 15 km (a small neighbourhood of a few cells at 0.1°), then average them per date, for instance by building a weight array per station and taking a weighted sum over latitude and longitude. The cost grows with the number of cells per station, still small. The extract now means "the area-average around the station", smoother than nearest-cell and closer to what a grid can represent, so the station-minus-grid spread will be different; the choice and the radius go into the extract's metadata.
::::

::::{exercise} Where the extract lives
:label: ex-course-databases-ch5-built-where
A new E-OBS version is released. What happens to the extract column, and how do you keep both versions' extracts?
::::

::::{solution} ex-course-databases-ch5-built-where
:class: dropdown
The extract depends on the product version, so a new version is a new extract, not an update of the old one. Keep extracts in their own table keyed by (station, date, product, version, collocation), never as a column of the observation table, so both versions coexist and each analysis names the one it used, as the releases of [chapter 3](#course-databases-ch3-built-releases) do for boundaries.
::::

(course-databases-ch5-built-gave)=
## What the chapter gave back

The archive now keeps gridded products as cubes indexed by their coordinates, answers slices and reductions inside the array, and extracts the cube at every station and date into a table that joins like any other, with the longitude, time and collocation conventions checked at the boundary.
[Chapter 6](#course-databases-ch6-built) treats forecasts as families of such cubes and pairs them with the stations, and [chapter 21](#course-databases-ch21) stores the cubes for many readers.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch5)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with xarray 2026.12, Zarr 3.4, NumPy and DuckDB 1.5 on an illustrative cube and 820 illustrative stations (the grid follows E-OBS's 0.1° spacing; the values are made up). The times are from one run on one machine. The figure is drawn by `docs/images/course_databases_ch5/make_svgs.py` from the build's summer mean and extracts. The exercise solutions were not run.
:::

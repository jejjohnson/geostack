---
title: "Snapshots: reference data that moved under the counts"
subtitle: "GeoStack · Databases · chapter 3, built · 11 December 2026"
short_title: "3 · Reference data, built"
description: "The fourth chapter of the databases course, built. It starts from a report whose province counts changed because a new release of the province boundaries moved 17 stations, while a GeoJSON written in the wrong reference system and a Shapefile that cut column names to ten characters waited in the same folder; and it teaches reference data on the station archive: feature tables, rasters referenced by path, versioned releases, simplified copies and the exchange formats (GeoJSON, GeoPackage, FlatGeobuf, Shapefile, GeoParquet) compared on size, speed and the ways each fails. Every step runs with GeoPandas, pyogrio and rasterio."
label: "course-databases-ch3-built"
date: "2026-12-11"
keywords: ["databases", "reference data", "GeoParquet", "GeoPackage", "GeoJSON", "CRS", "versioning", "GeoPandas"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The fourth chapter of the [databases](#course-databases) course, built.
It takes the card for [snapshots: reference data](#course-databases-ch3) and works through it on the Spanish station archive, starting from province counts that changed between two reports although no station had moved.
Along the way we store reference layers to be read, compare the exchange formats on size, speed and failure, keep releases as versions, use simplified copies only where they are safe, and sample a DEM at the stations without mixing up its coordinates.

+++

:::{important} TL;DR
- Reference data is looked up far more often than it changes, so it is stored to be read, and every release is a version: a redrawn border in the 2024 boundaries moved 17 of 860 stations to another province.
- A copy simplified at a 10 km tolerance cut 4,830 vertices to 150 and put 27 stations in the wrong province; simplified copies are for maps and coarse questions, never for joins that count.
- For 600 province polygons, GeoJSON took 4.3 MB, GeoPackage 2.6, FlatGeobuf 1.6, Shapefile 1.7 and GeoParquet 0.85; reading one attribute column took 1.4 ms from GeoParquet and 4.5 ms from GeoPackage.
- GeoJSON is WGS 84 by definition, but GDAL wrote our stations in EPSG:25830 with a non-standard `crs` member, and a reader that followed the standard put them at longitudes in the hundreds of thousands.
- A Shapefile cut `province_id` and `province_name_official` to `province_i` and `province_n`; sampling a DEM with longitude and latitude instead of its own projected coordinates returned 0 m at all 860 stations.
:::

(course-databases-ch3-built-problem)=
## The problem: the same stations, different provinces

In March 2024 the team reran its count of heatwave days per province for 2022, for a report to the health service, and four provinces came out different from the same table in the 2023 report.
No observation had changed and no station had moved.
The province boundaries had: the team's script read `provinces.gpkg` from the shared folder, and someone had replaced it with the 2024 release, in which one border had been redrawn along a smoother line, so the stations near it were now in the neighbouring province.
Beside it in the same folder sat a GeoJSON export of the stations that a colleague's web map showed in the Gulf of Guinea, and a Shapefile whose province column had been renamed `province_n` by the format itself.

The card says reference data is looked up and joined against far more often than it is changed, so it is stored to be read.
That is true, and it hides the other half: when reference data does change, every count that joined against it changes too, unless we can say which version a count used.
So the question for this chapter is how to store the slow-changing layers (stations, provinces, elevation) so they are fast to read, correct to join, and identifiable by release.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 1 (*Stations*) ([](#tbl-course-databases-stages)).
It builds on [chapter 2](#course-databases-ch2-built), where the station and province tables got their keys.
The provinces and the DEM are illustrative (a grid of 30 provinces with ragged borders in EPSG:25830, ETRS89 / UTM zone 30N, and a smooth synthetic DEM), and every number below comes from running the steps with GeoPandas 1.2, pyogrio 0.13 and rasterio 1.5.

(course-databases-ch3-built-features)=
## Feature tables and rasters by path

A **feature table** is a table with a geometry column: one row per station or province, its attributes, and its shape.
GeoPandas holds one in memory as a GeoDataFrame, and every format below stores one on disk.
The geometry column has a **coordinate reference system** (CRS), the rule that turns its numbers into places on the Earth; for Spain the usual projected one is EPSG:25830, in metres, and the usual geographic one is EPSG:4326, WGS 84, in degrees.

Rasters (a DEM, a land-cover map) are not stored in tables.
A table row refers to the raster by path or URL, the raster stays a Cloud-Optimised GeoTIFF that readers open a window of ([chapter 20](#course-databases-ch20)), and what the table keeps is what we derive from the raster for each feature, such as each station's elevation:

```python
# Shapes: N_s = 860 stations; DEM 300 × 400 cells in EPSG:25830

# z_i = DEM(x_i, y_i), sampled at the station in the DEM's own CRS   [m]
# (N_s, 2) → (N_s,)
with rasterio.open("dem.tif") as dem:
    xy = zip(stations.geometry.x, stations.geometry.y)
    stations["dem_elev_m"] = [v[0] for v in dem.sample(xy)]
```

The elevations ranged from 5 to 999 m.
We then made the mistake on purpose, sampling with the stations' longitudes and latitudes instead of their UTM coordinates, and every one of the 860 stations got 0 m, because a point at (−3.7, 40.4) in a raster whose coordinates run in the hundreds of thousands of metres falls outside it, and rasterio returns the fill value without an error.
A column of zeros in an elevation table is easy to miss.

(course-databases-ch3-built-formats)=
## Exchange formats, compared

The same layer can be written in several formats, and they differ in more than speed.
We wrote 600 province polygons (thirty provinces, twenty slightly shifted copies) in each, and read them back.

:::{table} 600 province polygons written and read back with GeoPandas, warm reads, one run.
:label: tbl-course-databases-ch3-built-formats
| Format | Size [MB] | Read all [ms] | What it is |
| --- | --- | --- | --- |
| GeoJSON | 4.3 | 75 | text, readable, WGS 84 only |
| GeoPackage | 2.6 | 9 | one SQLite file, many layers, spatial index |
| FlatGeobuf | 1.6 | 7 | binary, streaming, spatial index |
| Shapefile | 1.7 | 12 | four or more files, legacy limits |
| GeoParquet | 0.85 | 39 | columnar, compressed |
:::

GeoParquet was the smallest by far and the slowest to read whole into GeoPandas here, because it decodes every geometry from WKB; its strength is reading part of a table, and reading only the `province_id` column took 1.4 ms from GeoParquet against 4.5 ms from GeoPackage.
For analytics, where a query touches a few columns of millions of rows, that is the number that matters, and DuckDB reads GeoParquet directly.
GeoPackage and FlatGeobuf read whole layers fastest and carry a spatial index, which makes them good for exchange and for desktop GIS.

The two old formats fail in ways the table cannot show.
The Shapefile cut both attribute names to ten characters, `province_id` to `province_i` and `province_name_official` to `province_n`, so any code that reads it by name breaks, and two long names that share ten characters collide.
GeoJSON is defined (RFC 7946) to be WGS 84 longitude and latitude, but GDAL will write it in another CRS if asked, with a `crs` member the standard dropped; our stations written in EPSG:25830 had a first point of (136367, 4510435), and reading the file as the standard says put the layer between 56,091 and 1,004,813 "degrees" of longitude.
A web map does the same, which is how stations end up in the Gulf of Guinea.
I would write GeoJSON only in WGS 84, only for small layers going to a browser, and retire Shapefiles on sight.

(course-databases-ch3-built-releases)=
## Releases are versions

Reference layers come in releases: the 2023 and the 2024 province boundaries, the AEMET station list of each year.
A release is a version, and every count that joins against a layer should name the release it used.
We built two releases that differ in one border, redrawn 4 km north along part of its length, and joined 860 stations to each:

```python
# province_i = the polygon of release r that contains station i
in_2023 = gpd.sjoin(stations, provinces_2023, predicate="within")
in_2024 = gpd.sjoin(stations, provinces_2024, predicate="within")
moved = in_2023.province_id != in_2024.province_id  # 17 stations
```

Seventeen stations changed province, all within a few kilometres of the redrawn border, which is the opening problem: the counts per province of 2022 heatwave days depend on the release as much as on the observations.
The fix is in how the layer is stored.
Keep each release as its own file or as rows with a release column (`provinces_2023.parquet`, or a `release` key in a table), never overwrite the file in place, and record the release in every derived table, which is [chapter 18](#course-databases-ch18-built)'s versioning applied to the slowest data we have.

(fig-course-databases-ch3-built-release)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch3/release-light.svg
:class: gs-only-light
:alt: A map of part of the illustrative provinces with their ragged 2023 borders, the redrawn stretch of the 2024 border between two of them drawn as a dashed line about four kilometres to the north, and the stations as dots. Seventeen stations near the redrawn border are highlighted, because the join puts them in a different province under the two releases.
```

```{image} ../images/course_databases_ch3/release-dark.svg
:class: gs-only-dark
:alt: A map of part of the illustrative provinces with their ragged 2023 borders, the redrawn stretch of the 2024 border between two of them drawn as a dashed line about four kilometres to the north, and the stations as dots. Seventeen stations near the redrawn border are highlighted, because the join puts them in a different province under the two releases.
```
:::

:::{div}
:class: gs-figcap
Two releases of the same boundaries and the stations whose province depends on which one a join reads, as the build drew them. Every count per province inherits the release.
:::
::::

(course-databases-ch3-built-simplified)=
## Simplified copies

Detailed boundaries are heavy (our 30 provinces had 4,830 vertices, real ones have far more), and a map of Spain at national scale does not need them.
A **simplified copy** keeps the shape at a coarser tolerance, and at 10 km ours kept 150 vertices.
Joining the stations to it put 27 of them in a different province from the full boundaries, because simplification moves borders by up to the tolerance.
Simplified copies are for drawing and for coarse questions such as "which provinces does this storm touch", whereas any join that counts features must use the full release, and the simplified copy should say in its name which release and tolerance it came from.

(course-databases-ch3-built-tradeoffs)=
## Choosing a format

GeoJSON is readable and universal, whereas it is large, slow and only correct in WGS 84.
A GeoPackage is one portable file with many layers and a spatial index, readable by every GIS, whereas it is a SQLite database and wants care when shared for writing.
FlatGeobuf streams and indexes well, whereas it holds one layer per file and is less known.
GeoParquet is the smallest and fastest for analytics on a few columns, whereas whole-layer reads into GeoPandas are slower and older tools cannot open it.
For the station archive I would keep reference layers as GeoParquet, one file per release, for analysis, export GeoPackage for colleagues with desktop GIS, write GeoJSON in WGS 84 only for the web, and keep shared, edited layers in PostGIS once more than one person edits them.

(course-databases-ch3-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: reference data with no version, overwritten in place, which changed the province of 17 stations under every count that joined against it.

The classic mistake is a GeoJSON written in a CRS other than WGS 84, which a careful reader puts in the wrong place.

Another is the Shapefile, which cut both of our long column names and would have collided two names that share their first ten characters.

The last is sampling a raster in the wrong CRS, which returned 0 m for every station without an error, and a simplified copy used for a join, which moved 27 stations.

(course-databases-ch3-built-exercises)=
## Exercises

::::{exercise} Which release?
:label: ex-course-databases-ch3-built-release
Design how the heatwave-days-per-province table records which boundary release it used, and how a report from 2023 can be recomputed exactly in 2026.
::::

::::{solution} ex-course-databases-ch3-built-release
:class: dropdown
Keep releases as separate, never-edited files or as rows keyed by `release`, and give the derived table a `boundary_release` column filled when it is built. A 2023 report names its release in its record, so recomputing it in 2026 means joining the same observations (as of their recorded time, [chapter 18](#course-databases-ch18-built)) to the same release. Changing release is then a deliberate rebuild with a new value in that column, and both versions of the counts can coexist.
::::

::::{exercise} Which format, for whom?
:label: ex-course-databases-ch3-built-format
A layer of 820 stations with 40 attributes goes to (a) a colleague using QGIS, (b) a web map, (c) an analysis joining it to 9.5 million rows in DuckDB, and (d) a partner who only accepts Shapefiles. What do you send each, and what do you check in (d)?
::::

::::{solution} ex-course-databases-ch3-built-format
:class: dropdown
(a) GeoPackage, one file with a spatial index. (b) GeoJSON in WGS 84, perhaps with only the attributes the map shows. (c) GeoParquet, read directly by DuckDB. (d) A Shapefile, after renaming every attribute to ten characters or fewer yourself, so the format does not do it for you, and with a `.cpg` file declaring UTF-8 so station names with accents survive; check that no two names collide and that the `.prj` is there.
::::

::::{exercise} A DEM in another CRS
:label: ex-course-databases-ch3-built-dem
The DEM is in EPSG:3035 (ETRS89-LAEA) and the stations in EPSG:4326. Write the sampling step so it cannot silently return the fill value.
::::

::::{solution} ex-course-databases-ch3-built-dem
:class: dropdown
Reproject the stations to the DEM's CRS before sampling (`stations.to_crs(dem.crs)`), sample with `masked=True` so cells outside the raster come back masked rather than as a number, and assert that no station is masked and that the elevations fall in a plausible range for Spain (−10 to 3,500 m). The mistake in the build was a CRS mismatch that the reader could not see; reading the CRS from the raster rather than assuming it removes the possibility.
::::

(course-databases-ch3-built-gave)=
## What the chapter gave back

The archive's reference layers are now feature tables stored to be read, rasters kept by path with derived values in the table, releases kept as versions that every count names, and simplified copies used only for drawing, in formats chosen for who reads them and checked for the ways each one fails.
[Chapter 4](#course-databases-ch4) turns to the observations themselves, the fixed stations whose values change every day.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch3)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with GeoPandas 1.2, pyogrio 0.13 (GDAL drivers GeoJSON, GPKG, FlatGeobuf and ESRI Shapefile), pyarrow 26 and rasterio 1.5, on illustrative provinces, stations and DEM; the sizes and times are from one run on one machine. The figure is drawn by `docs/images/course_databases_ch3/make_svgs.py` from the build's geometry. The exercise solutions were not run.
:::

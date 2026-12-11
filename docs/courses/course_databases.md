---
title: "Databases for geoscience: how many people and jobs ask questions of data that keeps changing, and get the right answer"
subtitle: "GeoStack · course 9 of 13 · 5 December 2026"
short_title: "9 · Databases for geoscience"
description: "The third course after data structures and algorithms. Data structures asked how one program lays out data and what an operation costs; this course asks how data is shared, queried, changed and found. It is taught with the tools most engineers actually meet: pandas and GeoPandas, DuckDB and SQL, PostgreSQL with PostGIS when many writers share one store, object storage, Zarr and Icechunk for arrays, and STAC for catalogues, with the formats they read and write. Chapters marked core make up a standard databases course with a geoscience tinge. Every card is tagged with the stages of the running example it serves, and its sketch builds the table, store or catalogue that stage needs. The running example is a Spanish weather-station archive for heat extremes."
label: "course-databases"
date: "2026-12-05"
keywords: ["databases", "SQL", "DuckDB", "formats", "heat extremes"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The third course after data structures and algorithms. Data structures asked how one program lays out data and what an operation costs; this course asks how data is shared, queried, changed and found. It is taught with the tools most engineers actually meet: pandas and GeoPandas, DuckDB and SQL, PostgreSQL with PostGIS when many writers share one store, object storage, Zarr and Icechunk for arrays, and STAC for catalogues, with the formats they read and write. Chapters marked core make up a standard databases course with a geoscience tinge. Every card is tagged with the stages of the running example it serves, and its sketch builds the table, store or catalogue that stage needs. The running example is a Spanish weather-station archive for heat extremes.

+++

(course-databases-running-example)=
## The running example: heat extremes across Spain

Spain keeps about 800 stations measuring the day's maximum temperature, some since the 1950s. Stations move, instruments change, and corrections arrive years after the reading. Beside them sit gridded products (E-OBS, ERA5-Land), and on top of them the questions that matter in a summer like 2022: how many heatwave days did each province have, how hot is a 50-year day now, and how much hotter per degree of global warming? This course keeps every reading with where it came from, so that a planner, a health service and a scientist asking the same question get the same answer, today and five years from now.

:::{figure} ../images/course_databases/scene.svg
:label: fig-course-databases-scene
:alt: Spain with its weather stations on a gridded temperature field, one station that moved, a summer of daily maximum temperature with heatwave events, the database tables, return-level curves now and at +1 °C, and served tiles
:width: 100%

Spain with its weather stations on a gridded temperature field, one station that moved, a summer of daily maximum temperature with heatwave events, the database tables, return-level curves now and at +1 °C, and served tiles.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The six stages of the running example, and the chapters that serve each.
:label: tbl-course-databases-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Stations | About 800 thermometers across Spain, some moved, some replaced | [1](#course-databases-ch1), [2](#course-databases-ch2), [3](#course-databases-ch3), [7](#course-databases-ch7), [10](#course-databases-ch10), [12](#course-databases-ch12) |
| 2 · Records | Daily Tmax since 1950, with corrections arriving years later | [0](#course-databases-ch0), [1](#course-databases-ch1), [2](#course-databases-ch2), [4](#course-databases-ch4), [14](#course-databases-ch14), [15](#course-databases-ch15), [16](#course-databases-ch16), [17](#course-databases-ch17), [18](#course-databases-ch18), [19](#course-databases-ch19), [22](#course-databases-ch22) |
| 3 · Grids | E-OBS and ERA5-Land cubes beside the stations | [5](#course-databases-ch5), [6](#course-databases-ch6), [7](#course-databases-ch7), [12](#course-databases-ch12), [20](#course-databases-ch20), [21](#course-databases-ch21), [23](#course-databases-ch23) |
| 4 · Events | Heatwave days and the annual maximum at every station | [8](#course-databases-ch8), [9](#course-databases-ch9), [11](#course-databases-ch11), [13](#course-databases-ch13) |
| 5 · Return levels | How hot a 50-year day is now, and per °C of warming | [9](#course-databases-ch9), [13](#course-databases-ch13), [18](#course-databases-ch18) |
| 6 · Served | Maps, tiles and an API for planners and health services | [0](#course-databases-ch0), [23](#course-databases-ch23), [24](#course-databases-ch24), [25](#course-databases-ch25) |
:::

Running-example data: [AEMET OpenData](https://opendata.aemet.es/) stations; [ECA&D](https://www.ecad.eu/) blended series and E-OBS; ERA5-Land on the Copernicus Climate Data Store. GeoBench cards: lnd.tx.extremes, lnd.tx.derive. The methane story that began the set is told at the top of the [methane campaign](#campaign-methane).

(course-databases-plume-watch)=
:::{note} A second, smaller example: the plume watch
:class: dropdown
Some chapters carry a dropdown titled "The plume watch", a worked case for the records side of a monitoring system: the small, edited tables that sit beside the arrays.
A small team watches the Permian basin for methane plumes. Every morning a pipeline reads the new EMIT scenes, computes a methane enhancement map, and a detector flags candidate plumes. An analyst labels each candidate; a confirmed one becomes a plume; a plume is attributed to the asset that most likely emitted it, and the asset's operator is notified. Months later, someone asks how a number in a report was made.

| Stage | What happens | Records it needs |
| --- | --- | --- |
| Ingest | new scenes are found and read | scenes, the files behind them |
| Detect | a model flags candidates | runs, model versions, candidates |
| Review | analysts label candidates | labels, plumes |
| Attribute | a plume is tied to an asset and its operator | assets, who operated them when |
| Notify | the operator is told, and replies | notifications and their states |
| Report | numbers go out, and are questioned later | views, history |

SQL is PostgreSQL 16 with PostGIS 3; Python uses SQLAlchemy 2.0 with GeoAlchemy2 and Alembic. The same example runs through the orchestration, geo-apps and engineering courses; the full schema it grows into is geoapps' data model ([geoapps](https://github.com/jejjohnson/geoapps), `docs/design/03-data-model.md`).
:::

(course-databases-contents)=
## Twenty-six chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-databases-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-databases-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Why databases: from files to shared, changing data</span><span class="gs-co-lshort">the toolbox ladder</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-databases-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Tables and the core operations: SQL and pandas side by side</span><span class="gs-co-lshort">select, filter, join, group, window</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-databases-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Schema design: keys, normalisation and star schemas</span><span class="gs-co-lshort">facts, dimensions, units and CRS</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-databases-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Snapshots: reference data</span><span class="gs-co-lshort">static space, static time; exchange formats</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-databases-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Fixed sites, changing values: time series</span><span class="gs-co-lshort">static space, dynamic time; buckets and retention</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-databases-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Fields over time: datacubes and arrays behind queries</span><span class="gs-co-lshort">gridded data, extraction, metadata plus arrays</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-databases-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Model runs and states: forecasts, ensembles, analyses and matchups</span><span class="gs-co-lshort">runs, members, lead times, model–observation pairs</span></span><span class="gs-co-lneeds">builds on 4, 5</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-databases-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Moving objects: trajectories, swaths and footprints</span><span class="gs-co-lshort">dynamic space, dynamic time; space–time boxes</span></span><span class="gs-co-lneeds">builds on 3, 4</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-databases-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Events and detections: marked events and lineage</span><span class="gs-co-lshort">append-only events, sources, provenance keys</span></span><span class="gs-co-lneeds">builds on 2, 7</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-databases-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Hierarchies: roll-up, drill-down and multiscale keys</span><span class="gs-co-lshort">nested regions, hierarchical keys, ROLLUP</span></span><span class="gs-co-lneeds">builds on 2, 3</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-databases-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Networks: rivers, pipelines and ownership</span><span class="gs-co-lshort">node and edge tables, recursive queries</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-databases-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Query processing: algebra, joins and plans</span><span class="gs-co-lshort">push-down, join algorithms, EXPLAIN</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-databases-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Spatial and spatiotemporal queries</span><span class="gs-co-lshort">filter and refine, spatial joins, as-of joins</span></span><span class="gs-co-lneeds">builds on 3, 11</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-databases-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Analytical queries: windows, cubes and materialised views</span><span class="gs-co-lshort">ranks, lags, roll-ups, approximate answers</span></span><span class="gs-co-lneeds">builds on 1, 11</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-databases-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Storage engines: pages, rows, columns and logs</span><span class="gs-co-lshort">row vs column stores, WAL, LSM vs B-tree</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-databases-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Indexes in practice</span><span class="gs-co-lshort">B+-tree, hash, GiST, BRIN, composite, partial</span></span><span class="gs-co-lneeds">builds on 14</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-databases-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Partitioning and physical layout</span><span class="gs-co-lshort">time and space partitions, Hilbert sorting, file sizes</span></span><span class="gs-co-lneeds">builds on 14, 15</span></a>
<a class="gs-co-layer gs-co-int" href="#course-databases-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Transactions and concurrency</span><span class="gs-co-lshort">ACID, isolation levels, MVCC, idempotent writes</span></span><span class="gs-co-lneeds">builds on 1, 14</span></a>
<a class="gs-co-layer gs-co-int" href="#course-databases-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Versioning, time travel and lineage</span><span class="gs-co-lshort">valid vs transaction time, snapshots, provenance</span></span><span class="gs-co-lneeds">builds on 8, 17</span></a>
<a class="gs-co-layer gs-co-int" href="#course-databases-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Data quality, constraints and schema evolution</span><span class="gs-co-lshort">CHECK and keys, QC as rows, migrations</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-par" href="#course-databases-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Object storage: buckets, keys and range requests</span><span class="gs-co-lshort">the key–value store under everything</span></span><span class="gs-co-lneeds">builds on 14</span></a>
<a class="gs-co-layer gs-co-par" href="#course-databases-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Array stores: Zarr, virtual references and Icechunk</span><span class="gs-co-lshort">arrays as a database: commits, branches, time travel</span></span><span class="gs-co-lneeds">builds on 17, 20</span></a>
<a class="gs-co-layer gs-co-par" href="#course-databases-ch22"><span class="gs-co-n">22</span><span class="gs-co-lt"><span class="gs-co-lname">Lakehouse: columnar tables on object storage</span><span class="gs-co-lshort">Parquet and GeoParquet, table formats, metadata plus files</span></span><span class="gs-co-lneeds">builds on 14, 16, 20</span></a>
<a class="gs-co-layer gs-co-par" href="#course-databases-ch23"><span class="gs-co-n">23</span><span class="gs-co-lt"><span class="gs-co-lname">Catalogues and discovery</span><span class="gs-co-lshort">STAC, source and product catalogues, search</span></span><span class="gs-co-lneeds">builds on 7, 22</span></a>
<a class="gs-co-layer gs-co-par" href="#course-databases-ch24"><span class="gs-co-n">24</span><span class="gs-co-lt"><span class="gs-co-lname">Distributed and cloud-native databases</span><span class="gs-co-lshort">replication, sharding, consistency, query engines</span></span><span class="gs-co-lneeds">builds on 17, 22</span></a>
<a class="gs-co-layer gs-co-par" href="#course-databases-ch25"><span class="gs-co-n">25</span><span class="gs-co-lt"><span class="gs-co-lname">Hand-off to serving: query targets and write sinks</span><span class="gs-co-lshort">what the database owes Geo-Apps &amp; Serving</span></span><span class="gs-co-lneeds">builds on 20, 23</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-databases-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">a Spanish heat archive you can trust</span><span class="gs-co-lshort">The capstone</span></span><span class="gs-co-lneeds">builds on every chapter</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Foundations</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Spatiotemporal data models</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Querying</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Storage and indexing</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Change and correctness</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · Storage containers, catalogues and serving</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-databases-chain)=
## The chain

(fig-course-databases-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Station metadata` {span .gs-lvl}`ch. 3, 7` {span .gs-q}`sites, elevations, validity intervals`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Provinces and comunidades` {span .gs-lvl}`ch. 3` {span .gs-q}`GeoPackage → GeoParquet`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Daily Tmax: the fact table` {span .gs-lvl}`ch. 2, 4` {span .gs-q}`observation ⋈ station, date, provider`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Grids beside stations` {span .gs-lvl}`ch. 5` {span .gs-q}`E-OBS and ERA5-Land extracted at each site`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Forecast matchups` {span .gs-lvl}`ch. 6` {span .gs-q}`valid time = run time + lead`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Neighbours and cells` {span .gs-lvl}`ch. 10, 12` {span .gs-q}`within 25 km; k nearest`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Heatwave events` {span .gs-lvl}`ch. 8` {span .gs-q}`runs above the 95th percentile, with their definition`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Roll-ups` {span .gs-lvl}`ch. 9, 13` {span .gs-q}`station → province → comunidad`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Partitioned observations` {span .gs-lvl}`ch. 14, 16, 22` {span .gs-q}`decade / station-sorted files`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Feeds and corrections` {span .gs-lvl}`ch. 17` {span .gs-q}`concurrent, idempotent`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Corrections years later` {span .gs-lvl}`ch. 18, 19` {span .gs-q}`valid time and recorded time`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Grids committed` {span .gs-lvl}`ch. 20, 21` {span .gs-q}`one snapshot per update`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Catalogued and served` {span .gs-lvl}`ch. 23, 25` {span .gs-q}`STAC, tiles, EDR`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and once others depend on it</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Serve many users` {span .gs-lvl}`ch. 24` {span .gs-q}`a replica for the heat dashboard`
:::
::::

:::{div}
:class: gs-figcap
Each box is one table, query or policy of the station archive, coloured by its part and labelled with the chapter that teaches it.
The dashed box is where this course hands over.
:::
:::::

(course-databases-how-to-read)=
## How to read a chapter

The chain above is the Spanish station archive, from station metadata to served return levels. Each box names the chapter that teaches it.

Every chapter below has the same parts.

Heading line
: Whether the chapter is **core** or *elective*, its one-line gist, and the {term}`stages <stage>` of the running example it serves.

Lead
: One plain paragraph on what the chapter is for.

Builds on
: The chapters to read first.

Concepts, trade-offs, geoscience, ML
: What the chapter teaches, what each choice costs, and where it is used on real data and in machine learning.

Toolbox, the other courses, transitions and scales
: Folded: the libraries to use, the chapters of the other courses it touches, the data-level transitions it serves, and how it changes across scales.

Pitfall
: What goes wrong on real data.

Build and sketch
: The {term}`build step` that adds the chapter's piece to the running example, and its {term}`sketch` in code, folded until you open it: a sentence defining the symbols, then a shapes header and, above each line, its equation in Unicode with its units in brackets, then its shape.
This is where the maths lives.

**core** chapters form a standard databases course; the rest are electives.

Every card carries concepts, trade-offs, the toolbox, the data-structures and algorithms chapters it builds on, how scale shows up in it, pitfalls and a build step.

(course-databases-toolbox)=
## The reference toolbox

The engines and libraries every chapter is taught with. Anything else (TimescaleDB, Neo4j, Iceberg, Trino and the rest) is named where it fits, never toured.

:::{table} The reference toolbox.
:label: tbl-course-databases-toolbox
| Tool | Model | Use when | Reads and writes |
| --- | --- | --- | --- |
| **pandas and GeoPandas** | Dataframes in memory | Data fits in memory; exploration; glue between steps. Polars is the faster alternative with the same model. | CSV, Parquet and GeoParquet, GeoJSON, GeoPackage, Shapefile |
| **DuckDB with spatial** | Embedded analytical SQL, columnar | Analytics over files, larger than memory, one writer; the default engine of the course. | Parquet and GeoParquet, CSV, JSON, GeoPackage and GeoJSON through ST_Read, .duckdb files, object storage |
| **SQLite and GeoPackage** | Embedded transactional SQL, row store | Small apps and portable GIS layers in one file, one writer. | .sqlite, .gpkg |
| **PostgreSQL with PostGIS** | Client–server transactional SQL | Many concurrent users and writers; shared catalogues and reference layers. | A server; .sql dumps; imports from every format above |
| **xarray with Zarr and Icechunk** | Labelled arrays over an array store | Gridded fields and datacubes; Icechunk when writes must be atomic and versioned. | .zarr, Icechunk repositories, .nc, COG through rioxarray |
| **Object storage through fsspec or obstore** | Key–value store of immutable objects | Where every file above actually lives; range reads for COG and Zarr. | Any object: s3://, az://, gs://, https:// |
| **STAC and the GeoStack catalogues** | Catalogue records as tables | Finding granules (search) and publishing products; geocatalog for the working catalogue. | STAC JSON, stac-geoparquet, pgstac in PostgreSQL |
:::

(course-databases-formats)=
## The formats they read and write

The files and stores that cover almost every case an engineer meets, and when each is the wrong choice.

:::{table} The formats they read and write.
:label: tbl-course-databases-formats
| Format | What it is | Best for | Avoid when |
| --- | --- | --- | --- |
| **CSV** | Rows, as text | Small exchanges, people | Types matter; more than ~100 MB; geometry |
| **GeoJSON** | Nested features, text, WGS 84 only | Web maps, small vector sets, APIs | Large data; any other CRS |
| **GeoPackage (.gpkg)** | One SQLite file: vector layers, tiles, spatial index | Portable GIS layers | Analytics at scale; many writers |
| **Shapefile** | Legacy set of files | Reading old data | Anything new: ten-character names, 2 GB limit |
| **Parquet and GeoParquet** | Columnar, typed, compressed | Analytics, lakehouse tables, large exports | Frequent small updates |
| **FlatGeobuf** | Streamable vector with an index | Streaming vector over HTTP | Analytics |
| **.duckdb and .sqlite files** | A whole database in one file | Single-user databases you can copy | Many writers |
| **SQL dump (.sql)** | Schema and data as statements | Moving a server database; schemas under version control | Analytics |
| **NetCDF, Zarr, COG** | Arrays (data-structures course) | Gridded fields | Tables |
| **Icechunk repository** | Zarr chunks plus versioned manifests and snapshots | Arrays written by several jobs, with history | Data that is never rewritten |
| **Virtual references (Kerchunk, VirtualiZarr)** | An index of chunks inside existing files | Reading archives of NetCDF or HDF5 as one store without copying | Files that move or change |
| **STAC (JSON or GeoParquet)** | Catalogue items with asset links | Finding granules and products | Holding the data itself |
:::

(course-databases-ops)=
## The core operations, side by side

A dozen operations answer almost every question. Each is written once in relational algebra, once in SQL as DuckDB speaks it, and once in pandas.

:::{table} The core operations, side by side.
:label: tbl-course-databases-ops
| Operation | Algebra | SQL (DuckDB) | pandas |
| --- | --- | --- | --- |
| **Filter rows** | $\sigma_p$ | `WHERE p` | `df[mask], df.query(...)` |
| **Pick columns** | $\pi_a$ | `SELECT a, b` | `df[["a", "b"]]` |
| **Join** | $\bowtie_k$ | `JOIN … USING (k)` | `df.merge(other, on="k")` |
| **Anti-join** | $\triangleright$ | `ANTI JOIN, or WHERE NOT EXISTS` | `merge(indicator=True), keep "left_only"` |
| **Group and aggregate** | $\gamma_{g; \text{agg}}$ | `GROUP BY g` | `df.groupby("g").agg(...)` |
| **Window** | — | `agg() OVER (PARTITION BY … ORDER BY …)` | `groupby().rank(), .shift(), .rolling()` |
| **Sort and top-k** | $\tau$ | `ORDER BY … LIMIT k` | `sort_values, nlargest` |
| **Union** | $\cup$ | `UNION ALL` | `pd.concat` |
| **Pivot** | — | `PIVOT` | `pivot_table` |
| **Time bucket** | — | `time_bucket, date_trunc` | `resample, pd.Grouper` |
| **As-of join** | — | `ASOF JOIN` | `pd.merge_asof` |
| **Spatial join** | $\bowtie_{\cap}$ | `JOIN … ON ST_Intersects(a, b)` | `gpd.sjoin` |
| **Roll-up** | — | `GROUP BY ROLLUP (…)` | `several groupby calls, concatenated` |
:::

(course-databases-steps)=
## Where the GeoStack data-engineering steps meet this course

The ten steps of the [data-engineering lens](#lens-data-engineering) (Find, Process, Deliver), with the chapters that teach the storage and database side of each.

:::{table} Where the GeoStack data-engineering steps meet this course.
:label: tbl-course-databases-steps
| Group | Step | Chapters | What this course adds |
| --- | --- | --- | --- |
| I · Find | **1 Search** | [23](#course-databases-ch23) | STAC search and other source APIs return items, not pixels. |
| I · Find | **2 Catalog** | [23](#course-databases-ch23), [6](#course-databases-ch6), [16](#course-databases-ch16), [14](#course-databases-ch14) | geocatalog: a GeoParquet table sorted by time and Hilbert key, queried by DuckDB; state catalogues and model–observation matchups. |
| I · Find | **3 Save** | [20](#course-databases-ch20) | Staging only the data needed into object storage, and syncing local copies; keys, prefixes and costs. |
| II · Process | **4 Stream** | [20](#course-databases-ch20), [21](#course-databases-ch21) | Range reads of COG and Zarr chunks; virtual references. |
| II · Process | **5–7 Split, Apply, Combine** | — | Taught in the orchestration course, with the operators in algorithms and the carriers in data structures. |
| III · Deliver | **8 Write** | [21](#course-databases-ch21), [22](#course-databases-ch22) | COG, Zarr and GeoParquet written with sensible chunks and partitions. |
| III · Deliver | **9 Commit** | [17](#course-databases-ch17), [21](#course-databases-ch21), [18](#course-databases-ch18) | Icechunk commits and table transactions: all or nothing, with history. |
| III · Deliver | **10 Publish** | [23](#course-databases-ch23), [18](#course-databases-ch18) | The product catalogue: one record as STAC item, SQL row and Parquet row, with lineage. |
:::

(course-databases-trad)=
## From a traditional course to our chapters

Where each topic of a standard databases course lands here, with a free resource to read alongside. The last row lists the chapters with no counterpart in a traditional course: they are what geoscience data adds.

:::{table} From a traditional course to our chapters.
:label: tbl-course-databases-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| The relational model and SQL | [1](#course-databases-ch1) | [CMU 15-445 Database Systems](https://15445.courses.cs.cmu.edu/) |
| Schema design and normalisation | [2](#course-databases-ch2) | [CMU 15-445 Database Systems](https://15445.courses.cs.cmu.edu/) |
| Query processing and optimisation | [11](#course-databases-ch11) | [CMU 15-445 Database Systems](https://15445.courses.cs.cmu.edu/) |
| Spatial queries | [12](#course-databases-ch12) | [PostGIS introduction workshop](https://postgis.net/workshops/postgis-intro/) |
| Window functions and analytical queries | [13](#course-databases-ch13) | [Winand, Use The Index, Luke](https://use-the-index-luke.com/) |
| Storage engines, row and column stores | [14](#course-databases-ch14), [22](#course-databases-ch22) | [CMU 15-721 Advanced Database Systems](https://15721.courses.cs.cmu.edu/) |
| Indexes | [15](#course-databases-ch15) | [Winand, Use The Index, Luke](https://use-the-index-luke.com/) |
| Transactions and concurrency | [17](#course-databases-ch17) | [CMU 15-445 Database Systems](https://15445.courses.cs.cmu.edu/) |
| Distributed databases and replication | [24](#course-databases-ch24) | [MIT 6.5840 Distributed Systems](https://pdos.csail.mit.edu/6.824/) |
| Catalogues and metadata | [23](#course-databases-ch23) | [The STAC specification](https://stacspec.org/) |
| Snapshots, time series, datacubes, model runs, trajectories, events, hierarchies, networks, versioning, quality, object storage, array stores | none: geoscience-specific |  |
:::

(course-databases-code-conventions)=
## Code conventions

Each card's sketch is its build step on the Spanish station archive, in Python with SQL in DuckDB's dialect (spatial extension loaded) inside `duckdb.sql` calls, unless it says PostgreSQL. A paragraph defines every symbol; then a shapes header, then above each line the relational-algebra or plain equation it computes with its units in brackets, as in `# Σ_k = Σ Q [kg h⁻¹]`, and how the rows change. Library calls use the public APIs of the packages imported below, unchecked against any version; helpers the sketches name but do not define are left for the student to write. No GeoStack name is used and nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import hashlib
import os
import sqlite3

import boto3
import duckdb
import geopandas as gpd
import icechunk
import numpy as np
import pandas as pd
import psycopg
import pyarrow as pa
import pyarrow.parquet as pq
import pystac
import rasterio
import xarray as xr
from pystac_client import Client
from rasterio.windows import Window
from shapely.geometry import mapping

duckdb.sql("INSTALL spatial; LOAD spatial;")
s3 = boto3.client("s3")
sqlite = sqlite3.connect("tmax.sqlite")
postgres = psycopg.connect(postgres_dsn)
```

(course-databases-part-1)=
## Part I · Foundations

Why a database at all, the handful of table operations that answer almost every question (in SQL and in pandas side by side), and how to design tables so each fact lives once.

(course-databases-ch0)=
### 0 · Why databases: from files to shared, changing data

**Core** · the toolbox ladder · stages 2 · Records, 6 · Served

A field notebook works for one scientist. When a whole team writes in it, asks it questions and corrects old entries, it needs rules: where things go, who may change what, and how to find anything fast. A database is a notebook with those rules.

Builds on
: nothing: start here

Concepts
: files versus databases; declarative versus imperative access; data independence; the toolbox ladder: files (CSV, GeoJSON, GeoParquet), dataframes (pandas, GeoPandas), embedded SQL (DuckDB, SQLite), server SQL (PostgreSQL with PostGIS), lakehouse tables over object storage; transactional versus analytical workloads.

Trade-offs
: Files are simple until two people edit them; a server is robust and one more thing to run. Most geoscience work is analytical, read-heavy and append-mostly, which is why embedded columnar engines fit so often.

Geoscience
: Station series arrive as one CSV per station from AEMET OpenData and ECA&D. They need a database when several jobs load them, corrections arrive years later, and analysts ask questions across all of Spain.

ML
: Feature stores, experiment trackers and label stores are databases; a training set is a query.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: The whole toolbox, introduced as the ladder; see the toolbox table below the chapters.

Data structures
: [0 · Geoscience data](#course-data-structures-ch0); [19 · Chunked formats](#course-data-structures-ch19)

Algorithms
: [0 · Cost models](#course-algorithms-ch0)

Transitions
: all five

Across scales
: Each rung of the ladder handles more volume; the right rung depends on size and on how many writers there are.
:::

:::{caution} Pitfall
Building a server before the questions need one; a CSV file as the system of record.
:::

::::{exercise} Build
:label: course-databases-build-0
:nonumber:
Load ten stations' CSVs into one GeoParquet file, answer three questions with DuckDB, and list what breaks when corrections arrive.
::::

::::{solution} course-databases-build-0
:class: dropdown
Ten stations' CSV files into one table. Tmax is the daily maximum temperature in °C.

```python
# Shapes: N_s = 10 stations; N_d daily rows each

# one table from ten files: ⋃ᵢ station_i   [°C]
# (N_s files) → (N_s · N_d rows)
daily = pd.concat(
    [pd.read_csv(f, parse_dates=["date"]).assign(station_id=f.stem) for f in files]
)
daily.to_parquet("tmax.parquet")

# three questions without a server
hottest = duckdb.sql("SELECT station_id, max(tmax) FROM 'tmax.parquet' GROUP BY 1").df()
days_40 = duckdb.sql("SELECT count(*) FROM 'tmax.parquet' WHERE tmax >= 40").df()
august = duckdb.sql(
    "SELECT station_id, avg(tmax) FROM 'tmax.parquet' WHERE month(date) = 8 GROUP BY 1"
).df()
```
::::

(course-databases-ch1)=
### 1 · Tables and the core operations: SQL and pandas side by side

**Core** · select, filter, join, group, window · stages 1 · Stations, 2 · Records

A table is a spreadsheet with rules: every row is one thing, every column one property, and a handful of operations (pick rows, pick columns, join, group, sort) answer almost every question.

Builds on
: [0 · Why databases: from files to shared, changing data](#course-databases-ch0)

Concepts
: relations, rows, columns and types; primary, foreign and candidate keys; NULL and three-valued logic; select, filter, project; inner, left, semi and anti joins; group and aggregate; sort; union; distinct; window functions; pivot. The operations table below the chapters lines up each one in algebra, SQL and pandas.

Trade-offs
: pandas is eager and in memory, convenient up to a few gigabytes; DuckDB plans the whole query and streams it, often faster and beyond memory; SQL carries over between engines, pandas code does not.

Geoscience
: Stations joined to provinces; days above 40 °C filtered; heatwave days grouped by month; a rolling three-day mean by window; an anti-join finds stations that never reported in August.

ML
: Feature engineering is projections, joins and window aggregates; a label table joined to a feature table is a training set.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: pandas, DuckDB and SQL, with the same question in each.

Data structures
: [1 · Memory and layout](#course-data-structures-ch1); [17 · Time structures](#course-data-structures-ch17)

Algorithms
: [4 · Ordering and selection](#course-algorithms-ch4)

Transitions
: derive

Across scales
: GROUP BY on a coarser key is a coarser scale: the same query rolls up by changing one column.
:::

:::{caution} Pitfall
Comparing with NULL by = instead of IS NULL; a join that silently multiplies rows on duplicate keys; pandas index alignment surprises.
:::

::::{exercise} Build
:label: course-databases-build-1
:nonumber:
Answer the same five questions about Spanish Tmax (filter, join, group, rank, anti-join) in SQL and in pandas.
::::

::::{solution} course-databases-build-1
:class: dropdown
The core operations on Spanish Tmax. O is the observation table, S stations.

```python
# Shapes: N_o observations; N_s stations

# σ_{tmax ≥ 40}(O): filter   [°C]
hot_sql = duckdb.sql("SELECT * FROM obs WHERE tmax >= 40").df()
hot_pandas = obs[obs.tmax >= 40]

# γ_{province, month; count}(σ(O) ⋈ S): group and aggregate   [days]
by_month = duckdb.sql("""
    SELECT province, date_trunc('month', date) AS month, count(*) AS hot_days
    FROM obs JOIN stations USING (station_id) WHERE tmax >= 40 GROUP BY ALL
""").df()

# rolling three-day mean:
# avg() OVER (PARTITION BY station ORDER BY date ROWS 2 PRECEDING)   [°C]
rolling = obs.sort_values("date").groupby("station_id").tmax.rolling(3).mean()

# S ▷ σ_{August}(O): stations that never reported in August (anti-join)
silent = duckdb.sql("""
    SELECT * FROM stations ANTI JOIN (SELECT * FROM obs WHERE month(date) = 8)
    USING (station_id)
""").df()
```
::::

(course-databases-pw-o2)=
::::::{dropdown} The plume watch · What an ORM maps

*An ORM maps rows to objects; Core maps SQL to Python* · plume-watch stages: all stages

An interpreter can translate sentence by sentence, or can sit with you through a meeting, remember who said what, and summarise the decisions at the end. SQLAlchemy offers both. Core translates one statement at a time; the ORM keeps a session of objects, tracks what changed and writes it back when you commit.

**Concepts**

- **Core** represents tables and SQL as Python objects: `select(candidate).where(candidate.c.score > 0.5)`. It returns rows. There is no state between statements; what you write is what runs.
- **ORM** maps a class to a table and an instance to a row. A **session** holds the instances you loaded or added.
- **Identity map.** Within one session, one row is one object: loading candidate 42 twice returns the same instance, so two pieces of code cannot hold conflicting copies.
- **Unit of work.** You change attributes; the session records what changed and, at `flush` or `commit`, emits the `INSERT`s and `UPDATE`s in dependency order.
- **Relationships and loading.** `label.candidate` follows a foreign key. By default it is loaded the first time you touch it (lazy), which is convenient and, in loops, slow ([Reading](#course-databases-pw-o8)).

**Trade-offs**

| Tool | Best for | Weak at |
| --- | --- | --- |
| raw SQL strings | one-off analysis; database-only objects | reuse, refactoring, type checks |
| Core | pipelines: bulk inserts, upserts, set-based updates, reporting queries | editing one object over several steps |
| ORM | apps: load an object, change it in steps, save with checks | bulk writes (object overhead per row) |
| a query builder only (no ORM) | small services | no identity map or unit of work when you need them |

The usual split in a monitoring system: pipelines use Core, people-facing apps use the ORM, both on the same models.

**Example**

The same question, "candidates above 0.5 in a scene", three ways.

```python
# raw SQL: a string the database parses
rows = conn.execute(
    text(
        "SELECT id, score FROM obs.candidate c "
        "JOIN obs.retrieval r ON r.id = c.retrieval_id "
        "WHERE r.scene_id = :s AND c.score > 0.5"
    ),
    {"s": scene_id},
)

# Core: the same SQL, built from Python objects; returns rows
stmt = (
    select(Candidate.id, Candidate.score)
    .join(Retrieval, Retrieval.id == Candidate.retrieval_id)
    .where(Retrieval.scene_id == scene_id, Candidate.score > 0.5)
)
rows = conn.execute(stmt).all()

# ORM: the same statement, but returns objects tracked by a session
with Session(engine) as session:
    candidates = session.scalars(
        select(Candidate)
        .join(Candidate.retrieval)
        .where(Retrieval.scene_id == scene_id, Candidate.score > 0.5)
    ).all()
    candidates[0].extras = {"note": "edge of swath"}  # tracked change
    session.commit()  # emits one UPDATE
```

:::{caution} Pitfall
A session that lives for the whole life of a process becomes a stale cache: its identity map keeps returning the objects it loaded an hour ago. Sessions are short: one per request in an app, one per unit of work in a script. Pipelines usually need no session at all.
:::

::::{exercise} Plume watch
:label: course-databases-pw-o2-ex
:nonumber:
For each operation, choose Core or ORM and say why: (a) write 3,000 candidates for a scene; (b) an analyst changes a label's decision and comment; (c) count plumes per site per month for a dashboard; (d) promote a model version (two updates that must commit together).
::::

::::{solution} course-databases-pw-o2-ex
:class: dropdown
(a) Core: one `INSERT ... ON CONFLICT` with many rows; 3,000 ORM objects would be slow for nothing. (b) ORM: one object edited, with a version check on save ([Editing from apps](#course-geo-apps-pw-o7)). (c) Core: a set-based aggregate returning rows, not objects. (d) Core: two `UPDATE` statements in one transaction; nothing is loaded or edited in steps.
::::

::::::

(course-databases-ch2)=
### 2 · Schema design: keys, normalisation and star schemas

**Core** · facts, dimensions, units and CRS · stages 1 · Stations, 2 · Records

If a facility's name is typed into every detection row, renaming it means editing a thousand rows and missing one. Normalisation stores each fact once; a star schema then arranges the facts around the questions people ask.

Builds on
: [1 · Tables and the core operations: SQL and pandas side by side](#course-databases-ch1)

Concepts
: entities and relationships; primary and foreign keys; surrogate versus natural keys; functional dependencies and the first three normal forms; denormalisation for reads; star and snowflake schemas; metadata columns for units, CRS and provenance; naming conventions.

Trade-offs
: Normalised schemas are safe to change and slower to read; wide denormalised tables are fast to scan and easy to corrupt; analytical stores usually settle on a star.

Geoscience
: A star: daily observations as the fact table; station, date, variable, provider and province as dimensions; units (°C) and flags on every row.

ML
: Label, feature and prediction tables form a star around the sample id.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: DDL in DuckDB and PostgreSQL; pandas categoricals for dimension columns.

Data structures
: [0 · Geoscience data](#course-data-structures-ch0); [1 · Memory and layout](#course-data-structures-ch1)

Algorithms
: —

Transitions
: all five

Across scales
: Dimension tables carry the hierarchy (station, province, comunidad) that roll-ups climb.
:::

:::{caution} Pitfall
Station names as keys (they change); units in nobody's schema; one wide table per station.
:::

::::{exercise} Build
:label: course-databases-build-2
:nonumber:
Design the observation star schema with units, flags and provider, and draw it.
::::

::::{solution} course-databases-build-2
:class: dropdown
The observation star schema: one fact row per station, date and variable.

```python
# Shapes: one fact table, five dimensions

# fact: one row per (station, date, variable); dimensions by key   [–]
# → DDL
duckdb.sql("""
CREATE TABLE station  (station_id VARCHAR PRIMARY KEY, name VARCHAR, province_id INT);
CREATE TABLE provider (provider_id INT PRIMARY KEY, name VARCHAR, licence VARCHAR);
CREATE TABLE variable (variable_id INT PRIMARY KEY, name VARCHAR, unit VARCHAR);
CREATE TABLE obs (
    station_id VARCHAR REFERENCES station, date DATE,
    variable_id INT REFERENCES variable, provider_id INT REFERENCES provider,
    value DOUBLE, flag VARCHAR,
    PRIMARY KEY (station_id, date, variable_id)
)""")
```
::::

(course-databases-pw-r1)=
::::::{dropdown} The plume watch · What Postgres holds, and what it doesn't

*Postgres holds records and pointers; files stay files* · plume-watch stages: Ingest, Report

A library catalogue does not store the books; it stores a card per book with the shelf it is on. A monitoring database works the same way. The enhancement map of one EMIT scene is 1,280 × 1,242 floats; the fact that it exists, which run made it and where it lives is one row.

**Concepts**

- **Records vs. arrays.** Records are small, many, queried by attribute and edited by people: a scene, a label, a notification. Arrays are large, few per record, written once and read by region: radiance cubes, enhancement maps, masks. Postgres is good at the first and poor at the second.
- **Pointers, not payloads.** A row about an array holds what identifies it: a STAC item ID, an href, an Icechunk snapshot ID. The array stays in object storage, its metadata in a STAC catalogue (pgSTAC can be a schema in the same database).
- **Schemas as namespaces.** A Postgres schema is a folder of tables. Splitting by the question a table answers (`lineage`: where it came from; `obs`: what was seen; `attr`: what was done about it) keeps grants and ownership simple, because a role can be given a whole schema.
- **One source of truth.** When the same fact lives in two databases, they will disagree. Pick one database for records and let every app read it.

**Trade-offs**

| Choice | Gains | Costs |
| --- | --- | --- |
| Arrays as files, rows as pointers | cheap storage, array tools read them directly | two stores to keep consistent; a row can point at a deleted file |
| Arrays inside Postgres (`bytea`, raster) | one transaction for both | big backups, slow scans, no chunked reads |
| One schema for everything | simple to start | grants table by table; names collide |
| Schemas by question | grants by folder; readable | cross-schema keys to manage |

**Example**

The Ingest stage records a scene as one row that points at two things it does not hold: the provider's file and our materialised enhancement map.

```sql
CREATE SCHEMA obs;

CREATE TABLE obs.scene (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  sensor        text        NOT NULL,              -- 'EMIT'
  granule_id    text        NOT NULL,              -- the provider's id
  acquired_at   timestamptz NOT NULL,
  footprint     geometry(Polygon, 4326) NOT NULL,
  radiance_href text        NOT NULL,              -- the provider's file
  enhancement_snapshot text,                       -- Icechunk snapshot of our map
  UNIQUE (sensor, granule_id)
);
CREATE INDEX ON obs.scene USING gist (footprint);
```

:::{caution} Pitfall
A pointer to a mutable path is not a pointer. `az://maps/latest/scene_0713.zarr` names whatever is there today; if the map is regenerated, the row silently describes different pixels. Point at something immutable: a snapshot ID, a content hash, a versioned STAC item.
:::

::::{exercise} Plume watch
:label: course-databases-pw-r1-ex
:nonumber:
The team also keeps ERA5 wind fields (hourly, 0.25°, a few terabytes a year) and reads the wind at each plume. Decide what goes in Postgres and what stays out, and write the table for what goes in.
::::

::::{solution} course-databases-pw-r1-ex
:class: dropdown
The fields stay in Zarr or Icechunk; each field version is a pointer row. Postgres keeps only the value read for a plume, because that is what a person queries and what an emission estimate depends on.

```sql
CREATE TABLE obs.wind_sample (
  id         uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  plume_id   uuid NOT NULL,                   -- the plume it was read for
  dataset    text NOT NULL,                   -- 'ERA5-SL'
  snapshot   text NOT NULL,                   -- the field version that was read
  at         timestamptz NOT NULL,
  u_m_s      real NOT NULL,
  v_m_s      real NOT NULL
);
```

The `snapshot` column is the pointer; without it, a reprocessed reanalysis would change the wind behind an old estimate.
::::

::::::

(course-databases-pw-r2)=
::::::{dropdown} The plume watch · Keys and identity

*Every row needs an identity that outlives the process that made it* · plume-watch stages: Ingest, Detect

A cloakroom ticket names your coat without describing it, and the cloakroom can print tickets without asking you. A database row needs the same: a key anyone can mint, plus, where the outside world names the thing, the name the outside world uses.

**Concepts**

A row in a monitoring system often carries three identities, each with its own job.

| Identity | Example | Job |
| --- | --- | --- |
| Surrogate key | `uuid` from `gen_random_uuid()` | joins; any worker can mint one without a round trip |
| Natural key | `(sensor, granule_id)`, `(candidate_id, reviewer)` | says when two rows are the same thing; makes writes idempotent |
| Public ID | `P-2026-0713-17` | what people say in letters and reports; stable, readable, never reused |

- **Readable text keys** suit small reference tables people type: sensors (`EMIT`), datasets (`ERA5-SL`).
- **Content keys** name a thing by what it is: a SHA-256 of a model's weights, of a pipeline's configuration. Two equal hashes are the same thing by construction.
- **The natural key is what makes a rerun safe.** With `UNIQUE (sensor, granule_id)`, writing the same scene twice is an upsert, not a duplicate.

**Trade-offs**

| Key | Gains | Costs |
| --- | --- | --- |
| `uuid` | mint anywhere; no hot spot; safe to expose | 16 bytes; random order fragments B-tree indexes (`uuidv7` helps) |
| `bigint` identity | small, ordered | needs the database to mint; leaks counts |
| natural key as primary key | no extra column | keys change (a provider renames a granule) and every foreign key follows |
| content hash | identity is the content; deduplicates | long; only for immutable things |

**Example**

The Detect stage writes candidates. Re-running a morning must not double them, so the natural key is (the retrieval, the detector, the component in its label image), and the write is an upsert on it.

```sql
CREATE TABLE obs.candidate (
  id                uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  retrieval_id      uuid NOT NULL REFERENCES obs.retrieval,
  model_version_id  uuid NOT NULL REFERENCES lineage.model_version,
  component         integer NOT NULL,     -- k in the detector's label image
  score             real NOT NULL CHECK (score BETWEEN 0 AND 1),
  outline           geometry(MultiPolygon, 4326) NOT NULL,
  UNIQUE (retrieval_id, model_version_id, component)
);

INSERT INTO obs.candidate (retrieval_id, model_version_id, component, score, outline)
VALUES ($1, $2, $3, $4, $5)
ON CONFLICT (retrieval_id, model_version_id, component)
DO UPDATE SET score = EXCLUDED.score, outline = EXCLUDED.outline
RETURNING id;
```

:::{caution} Pitfall
A surrogate key alone makes every rerun a duplicate. If the only unique column is `id`, the database cannot tell that today's second write of scene `EMIT_L1B_RAD_001_20261014T172530` is the same scene. Every table a pipeline writes needs a natural key.
:::

::::{exercise} Plume watch
:label: course-databases-pw-r2-ex
:nonumber:
A model version is identified three ways in practice: a name and version people use (`emit-unet 2026.12`), the MLflow run that trained it, and a hash of its weights. Choose the primary key, the unique constraints and which identity other tables should reference.
::::

::::{solution} course-databases-pw-r2-ex
:class: dropdown
A `uuid` primary key for joins; `UNIQUE (name, version)` for people; `UNIQUE (registry_hash)` for the weights, so the same weights cannot be registered twice under two names. Other tables reference the `uuid`. The MLflow run ID is a plain column: it points at a record another system owns, so it is not an identity of this row.

```sql
CREATE TABLE lineage.model_version (
  id             uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name           text NOT NULL,
  version        text NOT NULL,
  registry_hash  char(64) UNIQUE,     -- SHA-256 of state and weights
  mlflow_run_id  text,
  UNIQUE (name, version)
);
```
::::

::::::

(course-databases-pw-o3)=
::::::{dropdown} The plume watch · Declaring models

*The models are the schema, written once* · plume-watch stages: all stages

An architect's drawing is the building's source of truth; the builders work from it, and a change starts on the drawing. Models play that part for the database: each table, column, key and constraint is declared once, in Python, and the DDL is derived from them ([Migrations](#course-databases-pw-o5)).

**Concepts**

- **Typed columns.** `score: Mapped[float]` is a `NOT NULL` column of the mapped type; `Mapped[float | None]` is nullable. Type checkers see the same types the database enforces.
- **A type map** fixes Python-to-Postgres types once (`datetime` → `timestamptz`, `dict` → `jsonb`, `uuid.UUID` → `uuid`), so models do not repeat them.
- **Naming conventions** give every constraint and index a predictable name. Without them, the database invents names that differ between machines, and a later migration cannot drop a constraint by name.
- **Constraints live in the model.** `CheckConstraint`, `UniqueConstraint`, partial indexes (`postgresql_where`), exclusion constraints and `NULLS NOT DISTINCT` all have model-level spellings.
- **Server-side defaults** (`server_default=func.now()`, `gen_random_uuid()`) belong to the database, so a row written by any client gets them. Python-side defaults only apply to rows the ORM writes.
- **Extension types** come from add-on packages: GeoAlchemy2 for `geometry`, the `postgresql` dialect for `tstzrange` and `jsonb`.

**Trade-offs**

| Source of truth | Gains | Costs |
| --- | --- | --- |
| models, DDL generated | one definition; typed code; migrations from diffs | database-only objects need a separate home ([What stays SQL](#course-databases-pw-o4)) |
| SQL files, models written to match | DBAs read plain SQL | two definitions that drift |
| SQL files, models generated (`sqlacodegen`) | SQL stays primary | generated code is hard to extend; regenerate on every change |
| no models, Core table reflection at runtime | zero declarations | no static types; errors at runtime |

**Example**

```python
# watchdb/base.py
NAMING = {
    "ix": "%(table_name)s_%(column_0_N_name)s_idx",
    "uq": "%(table_name)s_%(column_0_N_name)s_key",
    "ck": "%(table_name)s_%(constraint_name)s_check",
    "fk": "%(table_name)s_%(column_0_name)s_fkey",
    "pk": "%(table_name)s_pkey",
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING)
    type_annotation_map = {
        uuid.UUID: UUID(as_uuid=True),
        datetime: TIMESTAMP(timezone=True),
        dict: JSONB,
    }


# watchdb/models/obs.py
class Candidate(Base):
    """What a detector flagged in a retrieval; upserted by component."""

    __tablename__ = "candidate"
    __table_args__ = (
        CheckConstraint("score BETWEEN 0 AND 1", name="score"),
        UniqueConstraint("retrieval_id", "model_version_id", "component"),
        {"schema": "obs"},
    )
    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, server_default=func.gen_random_uuid()
    )
    retrieval_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("obs.retrieval.id", ondelete="CASCADE"), index=True
    )
    model_version_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("lineage.model_version.id")
    )
    component: Mapped[int]
    score: Mapped[float] = mapped_column(REAL)
    outline = mapped_column(Geometry("MULTIPOLYGON", srid=4326), nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    retrieval: Mapped["Retrieval"] = relationship()
```

:::{caution} Pitfall
A Python-side `default=` on a column is invisible to the database. A row inserted by `psql`, a bulk Core insert without that column, or another language gets `NULL` (or fails). Use `server_default=` for anything that must hold for every writer, and keep Python defaults for values only the app can compute.
:::

::::{exercise} Plume watch
:label: course-databases-pw-o3-ex
:nonumber:
Declare the model for `infra.asset_role` from [Constraints are rules](#course-databases-pw-r3): a validity range, a role checked against a list, and the rule that an asset has one operator at a time.
::::

::::{solution} course-databases-pw-o3-ex
:class: dropdown
```python
class AssetRole(Base):
    __tablename__ = "asset_role"
    __table_args__ = (
        CheckConstraint("role IN ('operator', 'owner')", name="role"),
        ExcludeConstraint(
            ("asset_id", "="),
            ("valid", "&&"),
            using="gist",
            where=text("role = 'operator'"),
        ),
        {"schema": "infra"},
    )
    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True, server_default=func.gen_random_uuid()
    )
    asset_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("infra.asset.id"))
    organisation_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("infra.organisation.id")
    )
    role: Mapped[str]
    valid: Mapped[Range[datetime]] = mapped_column(TSTZRANGE)
```

The exclusion constraint needs `btree_gist`, an extension: that is database-only, and [What stays SQL](#course-databases-pw-o4) puts it in the migration.
::::

::::::

(course-databases-part-2)=
## Part II · Spatiotemporal data models

One chapter per pattern of how space and time behave, each with one schema and one query: static reference data, fixed sites, gridded fields, moving platforms, events, hierarchies and networks.

(course-databases-ch3)=
### 3 · Snapshots: reference data

**Core** · static space, static time; exchange formats · stages 1 · Stations

Coastlines, basins, facility locations and elevation change slowly. Reference data is looked up and joined against far more often than it is changed, so it is stored to be read.

Builds on
: [2 · Schema design: keys, normalisation and star schemas](#course-databases-ch2)

Concepts
: feature tables of geometry plus attributes; rasters referenced by path rather than stored in tables; versioned releases; simplified copies for coarse queries; exchange formats compared: GeoJSON, GeoPackage, GeoParquet, FlatGeobuf, and Shapefile as legacy.

Trade-offs
: GeoJSON is readable, slow and only in WGS 84; a GeoPackage is one portable SQLite file with a spatial index; GeoParquet is columnar and fast for analytics; Shapefile cuts names to ten characters and should be retired.

Geoscience
: Station metadata, province and comunidad polygons, and a DEM as COG tiles for station elevation.

ML
: Static covariates (land cover, elevation) joined to every sample.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: GeoPandas `read_file` and `to_parquet`; DuckDB spatial ST_Read; GeoPackage through SQLite; PostGIS for shared layers.

Data structures
: [8 · Vector geometry](#course-data-structures-ch8); [15 · Spatial trees](#course-data-structures-ch15)

Algorithms
: [8 · Geometry](#course-algorithms-ch8)

Transitions
: derive

Across scales
: Reference layers come at several resolutions, such as simplified coastlines; join at the one the question needs.
:::

:::{caution} Pitfall
GeoJSON written in a CRS other than WGS 84; Shapefile names cut to ten characters; reference data with no version.
:::

::::{exercise} Build
:label: course-databases-build-3
:nonumber:
Load stations and provinces from GeoPackage, convert to GeoParquet, and add each station's DEM elevation.
::::

::::{solution} course-databases-build-3
:class: dropdown
Reference data: station locations, province polygons and DEM elevations.

```python
# Shapes: N_s stations; N_p provinces

# GeoPackage → GeoParquet, both in EPSG:4326   [°]
stations = gpd.read_file("aemet_stations.gpkg").to_crs(4326)
provinces = gpd.read_file("provinces.gpkg").to_crs(4326)

# elevation from the DEM at each station   [m]
# (N_s, 2) → (N_s,)
with rasterio.open("copernicus_dem.tif") as dem:
    coords = list(zip(stations.geometry.x, stations.geometry.y))
    stations["dem_elev_m"] = [v[0] for v in dem.sample(coords)]

# province by spatial join, then one portable file
stations = gpd.sjoin(stations, provinces[["province_id", "geometry"]])
stations.to_parquet("stations.parquet")
```
::::

(course-databases-ch4)=
### 4 · Fixed sites, changing values: time series

**Core** · static space, dynamic time; buckets and retention · stages 2 · Records

A tide gauge stays put and reports every few minutes for decades. Time-series data is a few places and very many times, so the table is long, narrow and almost always read by place and time range.

Builds on
: [2 · Schema design: keys, normalisation and star schemas](#course-databases-ch2)

Concepts
: long (tidy) versus wide layouts; composite keys of site and time; time buckets and downsampling; retention and roll-up policies; gaps and QC flags as columns; time-series engines named only (TimescaleDB, InfluxDB).

Trade-offs
: Long tables are flexible and verbose; wide tables are compact and break when a variable is added; keeping raw data forever is expensive, rolling it up loses detail.

Geoscience
: Daily Tmax keyed by (station, date), bucketed into months and summers, with a retention policy for raw feeds.

ML
: Forecasting datasets are windowed queries over long tables.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: pandas resample and groupby with Grouper; DuckDB `time_bucket` and `date_trunc`; PostgreSQL range partitions.

Data structures
: [17 · Time structures](#course-data-structures-ch17); [2 · Linear structures](#course-data-structures-ch2)

Algorithms
: [10 · Irregular time](#course-algorithms-ch10)

Transitions
: forecast, derive

Across scales
: Retention keeps fine time steps briefly and coarse aggregates for ever: a time pyramid made of tables.
:::

:::{caution} Pitfall
Wide tables that break when a variable is added; time zones dropped on import; averages over gaps reported without counts.
:::

::::{exercise} Build
:label: course-databases-build-4
:nonumber:
Build the daily Tmax table keyed by (station, date), with monthly buckets and summer means.
::::

::::{solution} course-databases-build-4
:class: dropdown
A time-series table keyed by (station, date), with monthly and summer (June–August) summaries.

```python
# Shapes: N_o rows keyed by (station, date)

# daily Tmax as a long table with a composite key   [°C]
duckdb.sql("""
CREATE TABLE tmax (station_id VARCHAR, date DATE, tmax DOUBLE, flag VARCHAR,
                   PRIMARY KEY (station_id, date))""")

# monthly buckets and summer (JJA) means per station   [°C]
monthly = duckdb.sql("""
    SELECT station_id, date_trunc('month', date) AS month, avg(tmax) AS tmax_mean
    FROM tmax GROUP BY ALL
""").df()
summer = duckdb.sql("""
    SELECT station_id, year(date) AS year, avg(tmax) AS jja_mean
    FROM tmax WHERE month(date) IN (6, 7, 8) GROUP BY ALL
""").df()
```
::::

(course-databases-ch5)=
### 5 · Fields over time: datacubes and arrays behind queries

**Core** · gridded data, extraction, metadata plus arrays · stages 3 · Grids

A wind reanalysis is not rows: it is a block of numbers over latitude, longitude, height and time. Datacubes keep that block as an array and answer questions about slices of it; only the small extracts become tables.

Builds on
: [2 · Schema design: keys, normalisation and star schemas](#course-databases-ch2)

Concepts
: arrays as the storage and coordinates as the index; slicing by coordinate ranges; extracting values at points, the join between a table and a cube; reductions along axes; array databases named only (TileDB, rasdaman); Zarr and NetCDF behind xarray, with the stores themselves in chapter 21; metadata in tables, arrays in object storage.

Trade-offs
: Flattening a cube makes every query a scan of billions of rows; keeping it as an array makes slicing cheap and joins awkward; extract to a table at the boundary and join there.

Geoscience
: E-OBS and ERA5-Land Tmax cubes in Zarr, extracted at every station's location and date.

ML
: Training patches are cube slices; datacubes feed loaders, tables feed evaluation.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: xarray with Zarr and NetCDF; pandas for the extract; DuckDB to join the extract back.

Data structures
: [3 · Arrays](#course-data-structures-ch3); [4 · Labelled arrays](#course-data-structures-ch4); [19 · Chunked formats](#course-data-structures-ch19)

Algorithms
: [14 · Collocation](#course-algorithms-ch14); [21 · Interpolation](#course-algorithms-ch21)

Transitions
: grid, map, forecast

Across scales
: Cubes are read at the pyramid level the question needs; extracts are made at native resolution.
:::

:::{caution} Pitfall
Flattening a cube into a table; extracting at the wrong time step; longitudes in 0 to 360 joined to −180 to 180.
:::

::::{exercise} Build
:label: course-databases-build-5
:nonumber:
Extract E-OBS Tmax at every station and date from a Zarr cube, and join it back as a column.
::::

::::{solution} course-databases-build-5
:class: dropdown
Extracting a gridded cube at station locations. tx is the E-OBS daily maximum temperature.

```python
# Shapes: E-OBS cube (time, lat, lon); N_o station-days

# nearest cell at each station and date: Tmax_grid(t, φ, λ)   [°C]
# (T, N_lat, N_lon) → (N_o,)
cube = xr.open_zarr("eobs_tmax.zarr")
grid_at_obs = cube.tx.sel(
    time=xr.DataArray(obs.date.values, dims="obs"),
    latitude=xr.DataArray(obs.lat.values, dims="obs"),
    longitude=xr.DataArray(obs.lon.values, dims="obs"),
    method="nearest",
).values

# joined back as a column; station minus grid   [°C]
obs = obs.assign(tmax_eobs=grid_at_obs, diff=obs.tmax - grid_at_obs)
```
::::

(course-databases-ch6)=
### 6 · Model runs and states: forecasts, ensembles, analyses and matchups

**Core** · runs, members, lead times, model–observation pairs · stages 3 · Grids

A forecast is not one map but a family: every run, every ensemble member, every lead time. And a model is only checked by pairing its states with what was observed at the same place and time.

Builds on
: [4 · Fixed sites, changing values: time series](#course-databases-ch4); [5 · Fields over time: datacubes and arrays behind queries](#course-databases-ch5)

Concepts
: run, member and lead-time dimensions; initialisation versus valid time; analyses, reanalyses and forecasts as kinds of run; state catalogues with one row per run and variable and the arrays kept elsewhere; matchup tables of model–observation pairs with their windows; runs on several grids; verification queries.

Trade-offs
: Indexing by initialisation time suits archiving, indexing by valid time suits verification; wider matchup windows give more pairs and more representativeness error.

Geoscience
: Seasonal and medium-range forecasts by run, member and lead, and matchups of forecast Tmax against stations.

ML
: Training pairs for emulators and bias correction are matchup tables.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: xarray for the states; DuckDB tables for the state catalogue and the matchups.

Data structures
: [3 · Arrays](#course-data-structures-ch3); [4 · Labelled arrays](#course-data-structures-ch4); [17 · Time structures](#course-data-structures-ch17)

Algorithms
: [12 · Recursions over time](#course-algorithms-ch12); [14 · Collocation](#course-algorithms-ch14)

Transitions
: forecast

Across scales
: Lead time is a scale of its own: skill falls with it, and verification is done lead by lead.
:::

:::{caution} Pitfall
Confusing initialisation and valid time; averaging ensemble members before verifying; matchup windows chosen after seeing the scores.
:::

::::{exercise} Build
:label: course-databases-build-6
:nonumber:
Build a forecast-run catalogue and a matchup table of forecast against observed Tmax.
::::

::::{solution} course-databases-build-6
:class: dropdown
Forecast runs and matchups. Each run has members and leads; valid time is run time plus lead.

```python
# Shapes: N_r runs × M members × L leads; N_s stations

# valid time = run time + lead   [–]
# → table
duckdb.sql("""
CREATE TABLE forecast AS
SELECT run_time, member, lead_hours, run_time + to_hours(lead_hours) AS valid_time,
       station_id, tmax_fc
FROM read_parquet('forecasts/*.parquet')""")

# matchup: forecast ⋈ observation on (station, valid date); error e = f − o   [°C]
matchup = duckdb.sql("""
    SELECT f.*, o.tmax, f.tmax_fc - o.tmax AS error
    FROM forecast f JOIN tmax o
      ON f.station_id = o.station_id AND CAST(f.valid_time AS DATE) = o.date
""").df()
```
::::

(course-databases-ch7)=
### 7 · Moving objects: trajectories, swaths and footprints

**Core** · dynamic space, dynamic time; space–time boxes · stages 1 · Stations, 3 · Grids

A drifter, an aircraft and a satellite all move while they measure. Their data is a path through space and time, and the first question is nearly always: which of them passed here, and when?

Builds on
: [3 · Snapshots: reference data](#course-databases-ch3); [4 · Fixed sites, changing values: time series](#course-databases-ch4)

Concepts
: one row per point versus one line per segment; granule footprints as polygons with start and end times; space–time boxes and their indexes; profile tables keyed to trajectory points (Argo); moving-object types named only (MobilityDB).

Trade-offs
: One row per point is easy to append and large; one geometry per segment is compact and needs interpolation; footprints answer coverage questions, and pixels never belong in a table.

Geoscience
: Stations that moved: positions valid over intervals, so a 1990 reading joins the 1990 site; satellite land-surface temperature footprints matched to stations.

ML
: Choosing training scenes by coverage and time; trajectory datasets for movement models.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: GeoParquet footprints queried by DuckDB spatial; PostGIS for a shared catalogue; GeoPandas for small sets.

Data structures
: [8 · Vector geometry](#course-data-structures-ch8); [6 · Ragged data](#course-data-structures-ch6); [17 · Time structures](#course-data-structures-ch17)

Algorithms
: [14 · Collocation](#course-algorithms-ch14); [15 · Tracking](#course-algorithms-ch15)

Transitions
: retrieve, grid

Across scales
: A footprint is the coarse summary of a swath; its pixels stay in the files.
:::

:::{caution} Pitfall
Footprints that cross the antimeridian; pixels stored as rows; trajectories without time order.
:::

::::{exercise} Build
:label: course-databases-build-7
:nonumber:
Store station positions with validity intervals, and join every observation to the site it was taken at.
::::

::::{solution} course-databases-build-7
:class: dropdown
Stations that moved, as sites valid over date intervals.

```python
# Shapes: N_v site versions per station; N_o observations

# a station's site valid on [valid_from, valid_to)   [–]
duckdb.sql("""
CREATE TABLE station_site (station_id VARCHAR, geom GEOMETRY, elev_m DOUBLE,
                           valid_from DATE, valid_to DATE)""")

# each observation joined to the site it was taken at
obs_sited = duckdb.sql("""
    SELECT o.*, s.geom, s.elev_m FROM tmax o JOIN station_site s
      ON o.station_id = s.station_id
     AND o.date >= s.valid_from AND o.date < s.valid_to
""").df()
```
::::

(course-databases-ch8)=
### 8 · Events and detections: marked events and lineage

**Core** · append-only events, sources, provenance keys · stages 4 · Events

An earthquake, a lightning strike and a heatwave are events: a place, a time and a size. Event data is mostly appended, and every event should say where it came from.

Builds on
: [2 · Schema design: keys, normalisation and star schemas](#course-databases-ch2); [7 · Moving objects: trajectories, swaths and footprints](#course-databases-ch7)

Concepts
: event tables with marks; foreign keys to the granule, the algorithm version and the processing run; tables that map events to entities (detections to sources); append-only design; verdicts as new rows.

Trade-offs
: Keeping every event, false positives included with a flag, preserves the evidence a reviewer needs; deleting rows is cheaper and loses it.

Geoscience
: Heatwave events: runs of days above a station's 95th percentile, marked by peak and duration, with the definition version that produced them.

ML
: Labels are events with provenance; a reviewer's verdict is a new row, not an edit.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: DuckDB or PostgreSQL tables; pandas for review exports.

Data structures
: [17 · Time structures](#course-data-structures-ch17); [6 · Ragged data](#course-data-structures-ch6)

Algorithms
: [9 · Clustering](#course-algorithms-ch9); [15 · Tracking](#course-algorithms-ch15)

Transitions
: derive

Across scales
: Hot days cluster into events and events into seasons: events at three scales.
:::

:::{caution} Pitfall
Deleting flagged days instead of flagging them; events stored without the threshold and definition that made them.
:::

::::{exercise} Build
:label: course-databases-build-8
:nonumber:
Detect heatwave events per station and store them with the definition version that made them.
::::

::::{solution} course-databases-build-8
:class: dropdown
Heatwave events by gaps and islands. $p_{95}$ is each station's 95th percentile of summer Tmax over 1981–2010.

```python
# Shapes: N_o station-days; N_e events

# hot day: Tmax > p₉₅(station, JJA 1981–2010)   [°C]
# events: runs of ≥ 3 consecutive hot days, by gaps-and-islands
events = duckdb.sql("""
WITH hot AS (
  SELECT t.*, date - CAST(row_number() OVER (PARTITION BY station_id ORDER BY date)
                          AS INT) AS run_key
  FROM tmax t JOIN p95 USING (station_id) WHERE tmax > p95)
SELECT station_id, min(date) AS start, max(date) AS stop,
       count(*) AS duration_days, max(tmax) AS peak, 'hw-def-v2' AS definition
FROM hot GROUP BY station_id, run_key HAVING count(*) >= 3
""").df()
```
::::

(course-databases-pw-r5)=
::::::{dropdown} The plume watch · Lineage as a graph in tables

*Provenance is a graph you can store in two tables* · plume-watch stages: Ingest, Detect, Report

A family tree is people and parent links; you never store "great-grandparent" because you can walk the links. Lineage is the same: runs and products, plus which products each run read and wrote. Every question of the form "what was this made from" is a walk.

**Concepts**

- **Nodes of two kinds.** A *product* is a thing that exists (a file, a snapshot, a STAC item). A *run* is a thing that happened (one execution of one recipe). Lineage is a bipartite graph between them.
- **Edges with a role.** `run_io (run_id, product_id, role)` with role `input` or `output`. A run with no inputs is an ingest; a product with no producing run came from outside.
- **Recipes.** A run executes a *recipe*: the pipeline's configuration, stored as data and identified by a hash of it. Two runs of the same recipe on the same inputs should give the same outputs.
- **Upstream is a recursive query.** From a product, step to the run that wrote it, then to that run's inputs, and repeat.
- **"Done" is a query, not a flag.** A scene is processed under a recipe when a succeeded run of that recipe has the scene's product as an input. Late arrivals, backfills and new model versions all reduce to the same question.

Write P for products, R for runs, and E ⊆ R × P × {in, out} for the edges. The products upstream of p are the smallest set U(p) with:

```{math}
U(p) = \{\, q : \exists\, r \in R,\ (r, p, \mathrm{out}) \in E,\ (r, q, \mathrm{in}) \in E \,\} \;\cup \bigcup_{q \in U(p)} U(q)
```

**Trade-offs**

| Where lineage lives | Gains | Costs |
| --- | --- | --- |
| two tables in the records database | joins with everything else; one backup | recursive SQL for deep walks |
| a graph database | fast deep traversal | a second source of truth |
| the orchestrator's metadata | free | pruned, tool-specific, not joinable with observations |
| OpenLineage events to a collector | a standard | a pipeline of its own to run |

**Example**

```sql
CREATE TABLE lineage.recipe (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name          text NOT NULL,
  content_hash  char(64) NOT NULL UNIQUE,   -- hash of definition and params
  definition    jsonb NOT NULL,
  params        jsonb NOT NULL DEFAULT '{}'
);
CREATE TABLE lineage.run (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  recipe_id   uuid NOT NULL REFERENCES lineage.recipe,
  status      text NOT NULL CHECK (status IN ('running', 'succeeded', 'failed')),
  started_at  timestamptz, finished_at timestamptz
);
CREATE TABLE lineage.product (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  kind          text NOT NULL,              -- 'radiance', 'enhancement'
  stac_item_id  text NOT NULL UNIQUE,
  href          text NOT NULL,
  snapshot_id   text                        -- Icechunk, when it is an array store
);
CREATE TABLE lineage.run_io (
  run_id      uuid NOT NULL REFERENCES lineage.run ON DELETE CASCADE,
  product_id  uuid NOT NULL REFERENCES lineage.product,
  role        text NOT NULL CHECK (role IN ('input', 'output')),
  PRIMARY KEY (run_id, product_id, role)
);

-- U(p): everything a product was made from, however many runs back
WITH RECURSIVE up (product_id, depth) AS (
  SELECT $1::uuid, 0
  UNION
  SELECT i.product_id, up.depth + 1
  FROM up
  JOIN lineage.run_io o ON o.product_id = up.product_id AND o.role = 'output'
  JOIN lineage.run_io i ON i.run_id = o.run_id AND i.role = 'input'
  WHERE up.depth < 50
)
SELECT product_id, min(depth) FROM up WHERE depth > 0 GROUP BY product_id;
```

:::{caution} Pitfall
A `processed boolean` column on the scene table answers "done" for one recipe only. The day the detector changes, every scene is still marked done, and nothing reruns. Keep the answer in the graph (a succeeded run of *this* recipe read *this* scene) and it stays right as recipes change.
:::

::::{exercise} Plume watch
:label: course-databases-pw-r5-ex
:nonumber:
Write the query that returns the scenes in a list of granule IDs that have *not* been processed by a given recipe, using only `run`, `run_io` and `product`.
::::

::::{solution} course-databases-pw-r5-ex
:class: dropdown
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

`NOT EXISTS` rather than `NOT IN`: if the subquery ever returns a NULL, `NOT IN` returns nothing at all.
::::

::::::

(course-databases-ch9)=
### 9 · Hierarchies: roll-up, drill-down and multiscale keys

**Core** · nested regions, hierarchical keys, ROLLUP · stages 4 · Events, 5 · Return levels

Facilities sit in basins, basins in countries, and a country's emissions are the sum of its facilities'. Hierarchies make rolling up and drilling down a query instead of a spreadsheet exercise.

Builds on
: [2 · Schema design: keys, normalisation and star schemas](#course-databases-ch2); [3 · Snapshots: reference data](#course-databases-ch3)

Concepts
: parent–child tables and path columns; hierarchical keys (H3, geohash, administrative codes); roll-up and drill-down; GROUPING SETS, ROLLUP and CUBE; materialised aggregates per level; additive versus non-additive measures.

Trade-offs
: Pre-aggregating each level is fast and must be refreshed; computing on the fly is always current and slower; non-additive measures (medians, rates per area) cannot be summed from children.

Geoscience
: Station → province → comunidad → Spain: heatwave days rolled up, with drill-down back to the station.

ML
: Grouped splits (by basin, not by row) to avoid leakage; hierarchical labels.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: DuckDB ROLLUP; an H3 extension, named only; pandas groupby over several levels.

Data structures
: [18 · Multiscale structures](#course-data-structures-ch18); [10 · Meshes and global grids](#course-data-structures-ch10); [13 · Search trees](#course-data-structures-ch13)

Algorithms
: [2 · Scale and resolution](#course-algorithms-ch2)

Transitions
: map, derive

Across scales
: The theme itself, in tables: roll-up and drill-down across levels.
:::

:::{caution} Pitfall
Summing percentiles or means across stations; roll-ups left stale after a correction.
:::

::::{exercise} Build
:label: course-databases-build-9
:nonumber:
Roll heatwave days up from station to province to comunidad with ROLLUP, and drill back down.
::::

::::{solution} course-databases-build-9
:class: dropdown
Roll-up and drill-down over the station → province → comunidad hierarchy.

```python
# Shapes: station → province → comunidad → Spain

# heatwave days rolled up at every level: GROUP BY ROLLUP   [days]
rollup = duckdb.sql("""
    SELECT comunidad, province, count(*) AS heatwave_days
    FROM event_days JOIN stations USING (station_id)
    GROUP BY ROLLUP (comunidad, province)
""").df()

# drill down: the stations behind one province's total
drill = duckdb.sql("""
    SELECT station_id, count(*) FROM event_days JOIN stations USING (station_id)
    WHERE province = 'Sevilla' GROUP BY 1 ORDER BY 2 DESC
""").df()
```
::::

(course-databases-ch10)=
### 10 · Networks: rivers, pipelines and ownership

*Elective* · node and edge tables, recursive queries · stages 1 · Stations

Water flows downstream, gas flows through pipelines, and a facility belongs to an operator that belongs to a parent company. Networks are tables of nodes and edges, queried by following the edges.

Builds on
: [2 · Schema design: keys, normalisation and star schemas](#course-databases-ch2)

Concepts
: node and edge tables; recursive common table expressions; depth limits and cycle guards; graph extensions and graph databases named only (pgRouting, Neo4j); exporting to a graph library for heavy analysis.

Trade-offs
: Recursive SQL handles reachability and short paths well and centrality badly; export to NetworkX or a graph engine for analytics.

Geoscience
: Station networks (AEMET, regional networks such as Meteocat) and the neighbour graph used to homogenise series.

ML
: Graph datasets for graph neural networks are node and edge tables.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: Recursive CTEs in DuckDB and PostgreSQL; pandas with NetworkX for analysis.

Data structures
: [16 · Graphs and union-find](#course-data-structures-ch16)

Algorithms
: [7 · Graphs](#course-algorithms-ch7)

Transitions
: derive

Across scales
: Networks coarsen too: stations into networks into providers.
:::

:::{caution} Pitfall
Recursive queries with no depth limit on graphs with cycles; ownership that changes over time stored as if fixed.
:::

::::{exercise} Build
:label: course-databases-build-10
:nonumber:
Load the homogenisation neighbour graph and list every neighbour of one station within two hops.
::::

::::{solution} course-databases-build-10
:class: dropdown
The homogenisation neighbour graph, walked by recursion.

```python
# Shapes: N_s stations; N_e neighbour edges

# neighbours within two hops of one station, by recursion   [–]
two_hops = duckdb.sql("""
WITH RECURSIVE hop(station_id, depth) AS (
    SELECT '8416Y', 0
    UNION
    SELECT n.neighbour_id, h.depth + 1 FROM hop h
    JOIN neighbours n ON n.station_id = h.station_id WHERE h.depth < 2)
SELECT DISTINCT station_id, min(depth) AS depth FROM hop GROUP BY 1
""").df()
```
::::

(course-databases-part-3)=
## Part III · Querying

How an engine turns a declarative question into a plan, then the two kinds of query geoscience asks most: spatial and temporal joins, and analytical windows and roll-ups.

(course-databases-ch11)=
### 11 · Query processing: algebra, joins and plans

**Core** · push-down, join algorithms, EXPLAIN · stages 4 · Events

You say what you want; the database decides how to get it, the way a taxi driver picks the route. Reading the route it chose, the plan, is how you find out why a query is slow.

Builds on
: [1 · Tables and the core operations: SQL and pandas side by side](#course-databases-ch1)

Concepts
: parsing, planning and execution; equivalence rules (predicate and projection push-down); join algorithms (nested loop, hash, sort-merge, index); statistics and cardinality estimates; vectorised and pipelined execution; EXPLAIN and EXPLAIN ANALYZE.

Trade-offs
: Planners guess from statistics, and stale statistics or correlated columns give bad plans. In pandas you are the planner: operations run exactly in the order written.

Geoscience
: "Stations in Andalucía above 44 °C during a heatwave event": the same question filter-first and join-first, with its plans.

ML
: Feature pipelines that join before filtering are the usual reason a training-set build takes hours.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: EXPLAIN ANALYZE in DuckDB and PostgreSQL; pandas, where the written order is the plan.

Data structures
: [12 · Hash tables](#course-data-structures-ch12); [13 · Search trees](#course-data-structures-ch13)

Algorithms
: [0 · Cost models](#course-algorithms-ch0); [4 · Ordering and selection](#course-algorithms-ch4)

Transitions
: all five

Across scales
: Cardinality estimates are scale estimates; a plan that is right at a thousand rows can be wrong at a billion.
:::

:::{caution} Pitfall
Stale statistics; functions on indexed columns that disable the index; trusting a plan without EXPLAIN ANALYZE.
:::

::::{exercise} Build
:label: course-databases-build-11
:nonumber:
Write the Andalucía question filter-first and join-first and compare plans.
::::

::::{solution} course-databases-build-11
:class: dropdown
One question, two plans. E is the events table.

```python
# Shapes: N_o observations; N_e events; N_s stations

# σ_{Andalucía}(S) ⋈ σ_{tmax > 44}(O) ⋈ E, two ways; compare plans   [–]
filter_first = """
    SELECT o.* FROM (SELECT * FROM stations WHERE comunidad = 'Andalucía') s
    JOIN (SELECT * FROM tmax WHERE tmax > 44) o USING (station_id)
    JOIN events e ON o.station_id = e.station_id AND o.date BETWEEN e.start AND e.stop
"""
join_first = """
    SELECT o.* FROM tmax o JOIN stations s USING (station_id)
    JOIN events e ON o.station_id = e.station_id AND o.date BETWEEN e.start AND e.stop
    WHERE s.comunidad = 'Andalucía' AND o.tmax > 44
"""
plans = [duckdb.sql("EXPLAIN ANALYZE " + q).df() for q in (filter_first, join_first)]
```
::::

(course-databases-ch12)=
### 12 · Spatial and spatiotemporal queries

**Core** · filter and refine, spatial joins, as-of joins · stages 1 · Stations, 3 · Grids

To find stations near a grid cell you do not measure the exact distance to every station; you first keep the ones whose boxes come close, then measure only those. Spatial queries are filter, then refine.

Builds on
: [3 · Snapshots: reference data](#course-databases-ch3); [11 · Query processing: algebra, joins and plans](#course-databases-ch11)

Concepts
: spatial predicates (intersects, within, contains, within a distance); spatial joins; k-nearest-neighbour queries; geography versus geometry, and units; space–time windows; as-of and interval joins.

Trade-offs
: Geography types are right on the sphere and slower; projected geometry is fast and right only near its projection centre; distances in degrees are the classic bug.

Geoscience
: Stations within 25 km of each ERA5-Land cell; nearest neighbours for gap-filling; stations inside a comunidad.

ML
: Spatially aware splits; matchups that build training pairs.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: DuckDB spatial (ST_Intersects, ST_DWithin) and ASOF JOIN; PostGIS with GiST; GeoPandas sjoin and `sjoin_nearest`; pandas `merge_asof`.

Data structures
: [8 · Vector geometry](#course-data-structures-ch8); [15 · Spatial trees](#course-data-structures-ch15); [17 · Time structures](#course-data-structures-ch17)

Algorithms
: [5 · Spatial search](#course-algorithms-ch5); [8 · Geometry](#course-algorithms-ch8); [14 · Collocation](#course-algorithms-ch14)

Transitions
: grid, derive

Across scales
: A bounding box is the coarse test before the exact one: filter and refine is two scales.
:::

:::{caution} Pitfall
Distances in degrees; geometry where geography is needed; spatial joins with no index on either side.
:::

::::{exercise} Build
:label: course-databases-build-12
:nonumber:
Find stations within 25 km of each grid cell with a spatial index, and each station's three nearest neighbours.
::::

::::{solution} course-databases-build-12
:class: dropdown
Spatial joins with distances on the spheroid.

```python
# Shapes: N_c grid cells; N_s stations

# stations within 25 km of each cell centre: d(s, c) ≤ 25 km   [m]
near = duckdb.sql("""
    SELECT c.cell_id, s.station_id
    FROM cells c JOIN stations s
      ON ST_DWithin_Spheroid(c.centre, s.geom, 25000)
""").df()

# three nearest neighbours of every station (for gap-filling)   [m]
knn = duckdb.sql("""
    SELECT a.station_id, b.station_id AS neighbour,
           ST_Distance_Spheroid(a.geom, b.geom) AS dist_m,
           row_number() OVER (PARTITION BY a.station_id ORDER BY dist_m) AS k
    FROM stations a JOIN stations b ON a.station_id <> b.station_id
    QUALIFY k <= 3
""").df()
```
::::

(course-databases-ch13)=
### 13 · Analytical queries: windows, cubes and materialised views

*Elective* · ranks, lags, roll-ups, approximate answers · stages 4 · Events, 5 · Return levels

A running total, the rank of a source within its basin, the change since last month: analytical questions look at a row together with its neighbours, and window functions let one query see them.

Builds on
: [1 · Tables and the core operations: SQL and pandas side by side](#course-databases-ch1); [11 · Query processing: algebra, joins and plans](#course-databases-ch11)

Concepts
: window functions (`row_number`, rank, lag, moving averages over frames); GROUPING SETS and CUBE; pivot and unpivot; materialised views and incremental refresh; approximate aggregates (`approx_count_distinct`, `approx_quantile`); sampling.

Trade-offs
: A materialised view answers instantly and goes stale; approximate answers are fast and must state their error.

Geoscience
: The hottest day per station per summer, 30-year rolling percentiles, a cube of heatwave days by province and decade, and a materialised view of annual maxima.

ML
: Lag features and rolling statistics for forecasting are window functions.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: Window functions in DuckDB and PostgreSQL; pandas rank, shift and rolling.

Data structures
: [17 · Time structures](#course-data-structures-ch17); [12 · Hash tables](#course-data-structures-ch12)

Algorithms
: [10 · Irregular time](#course-algorithms-ch10); [23 · Sketching](#course-algorithms-ch23)

Transitions
: derive

Across scales
: Materialised views are precomputed coarse levels; approximate aggregates trade resolution for speed.
:::

:::{caution} Pitfall
Window frames left at their defaults; approximate answers reported without their error; views refreshed while data is half written.
:::

::::{exercise} Build
:label: course-databases-build-13
:nonumber:
Rank the hottest summers per province, compute 30-year rolling percentiles, and materialise annual maxima.
::::

::::{solution} course-databases-build-13
:class: dropdown
Annual maxima (TXx), ranks and rolling windows.

```python
# Shapes: N_s stations × 70 summers

# annual maximum per station, as a materialised table   [°C]
duckdb.sql("""
CREATE TABLE annual_max AS
SELECT station_id, year(date) AS year, max(tmax) AS txx FROM tmax GROUP BY ALL""")

# rank summers within each province; 30-year rolling mean of TXx   [°C]
ranked = duckdb.sql("""
    SELECT province, year, avg(txx) AS txx,
           rank() OVER (PARTITION BY province ORDER BY avg(txx) DESC) AS rank,
           avg(avg(txx)) OVER (PARTITION BY province ORDER BY year
                               ROWS BETWEEN 29 PRECEDING AND CURRENT ROW) AS txx_30y
    FROM annual_max JOIN stations USING (station_id) GROUP BY province, year
""").df()
```
::::

(course-databases-pw-r8)=
::::::{dropdown} The plume watch · Views as contracts

*Apps read views, so the views are the contract* · plume-watch stages: Report

A shop window shows what is for sale without letting customers into the stockroom; the stockroom can be rearranged without changing the window. Views are the window. The review app, a dashboard and the public site each read a view shaped for them, and the tables behind can change as long as the views keep their columns.

**Concepts**

- **A view does the joins a person would do in their head.** One row per plume, with its scene, its reported rate, the model versions that found it, its accepted attribution, and the operator at the time of the overpass.
- **One number, everywhere.** If the review app, the team grid and the dashboard read the same view, a plume count is the same in all three. Three apps with three queries give three numbers.
- **Derived values are views, not tables.** "How healthy is the pipeline" and "is this scene done" are computed from rows other things own; storing them creates a second copy that drifts.
- **Materialised views** store a view's result for heavy aggregates (monthly counts per country) and are refreshed on a schedule. A unique index lets `REFRESH ... CONCURRENTLY` run without blocking readers.
- **Views carry access.** A view can be granted to a role that cannot read its tables ([Who may do what](#course-geo-apps-pw-r7)): the narrowest public contract is one view.

**Trade-offs**

| Reading from | Gains | Costs |
| --- | --- | --- |
| views | stable contract; joins in one place; access per view | a slow view slows every app; changing columns needs care |
| tables directly | no indirection | every app re-implements joins; schema changes break apps |
| materialised views | fast aggregates | stale between refreshes; refresh cost |
| an API layer only | full control | every reader needs the API; SQL tools cannot read it |

**Example**

The Report stage counts runs per recipe, day and status, read straight from the lineage tables; nothing maintains a separate health table.

```sql
CREATE VIEW app.pipeline_health AS
SELECT rec.name             AS recipe,
       run.started_at::date AS day,
       run.status,
       count(*)             AS runs
FROM lineage.run run
JOIN lineage.recipe rec ON rec.id = run.recipe_id
GROUP BY 1, 2, 3;

-- a heavy aggregate for dashboards, refreshed after each run
CREATE MATERIALIZED VIEW app.monthly_country AS
SELECT date_trunc('month', s.acquired_at) AS month, f.country,
       count(*) AS confirmed_plumes
FROM obs.plume p
JOIN obs.scene s ON s.id = p.scene_id
JOIN infra.facility f ON ST_Intersects(f.geom, p.origin)
WHERE p.status = 'confirmed'
GROUP BY 1, 2;
CREATE UNIQUE INDEX ON app.monthly_country (month, country);
REFRESH MATERIALIZED VIEW CONCURRENTLY app.monthly_country;
```

:::{caution} Pitfall
`CREATE VIEW v AS SELECT * FROM t` fixes the column list when the view is created; a column added to `t` later does not appear. And `CREATE OR REPLACE VIEW` may add columns at the end but may not drop or rename them, so a contract change is a new view (or a versioned name), not an edit. List the columns explicitly.
:::

::::{exercise} Plume watch
:label: course-databases-pw-r8-ex
:nonumber:
The review app needs, for each candidate awaiting review, its score, outline, scene time, detector version, and how many labels it already has. Write the view, and say which role reads it.
::::

::::{solution} course-databases-pw-r8-ex
:class: dropdown
```sql
CREATE VIEW app.review_queue AS
SELECT c.id, c.score, c.outline, s.acquired_at,
       mv.name || ' ' || mv.version AS detector,
       (SELECT count(*) FROM obs.label l WHERE l.candidate_id = c.id) AS labels
FROM obs.candidate c
JOIN obs.retrieval r ON r.id = c.retrieval_id
JOIN obs.scene s ON s.id = r.scene_id
JOIN lineage.model_version mv ON mv.id = c.model_version_id
LEFT JOIN obs.plume p ON p.candidate_id = c.id
WHERE p.id IS NULL;

GRANT SELECT ON app.review_queue TO labeller;
```

The labeller reads the queue through the view and writes labels to the table: reads through the contract, writes to the owner.
::::

::::::

(course-databases-pw-o8)=
::::::{dropdown} The plume watch · Reading

*Reads are named functions, not ad hoc queries* · plume-watch stages: Report

The questions a monitoring system answers repeat: what is left to process, what did a plume come from, how often do analysts reject the detector. Each is a function with a name, a test and one implementation, so the same question gets the same answer in a pipeline, an audit script and a dashboard.

**Concepts**

- **Reads return rows, not objects,** unless the caller will edit them. A report query in Core returns tuples; loading ORM objects for it costs memory and time for nothing.
- **The N+1 problem.** Loading 200 candidates and touching `candidate.retrieval.scene` on each issues 1 + 200 + 200 queries. Either join in one statement, or tell the ORM to load the relationship eagerly (`selectinload`, `joinedload`).
- **Views are readable through Core** without a model: `table("pipeline_health", column(...), schema="app")` names the view, and the database does the joins ([Views as contracts](#course-databases-pw-r8)).
- **Functions in the database** are callable too: `func.lineage.upstream(product_id).table_valued("product_id", "depth")` reads a set-returning SQL function as a table.
- **Reads get their own role.** Dashboards and auditors connect as read-only roles, so a reporting bug cannot write.

**Trade-offs**

| Read path | Gains | Costs |
| --- | --- | --- |
| query function in the data layer | named, tested, one answer | each new question needs a function |
| a database view | readable by non-Python tools | schema change to add one |
| ORM objects with relationships | convenient navigation | N+1 risk; memory |
| raw SQL in a notebook | fast exploration | the answer may differ from the function's |

**Example**

```python
# watchdb/queries/audit.py
def rejection_rate(conn: Connection):
    """Share of reviewed candidates that were not plumes, per detector."""
    # r = (1/N) ∑ᵢ 𝟙[decisionᵢ ≠ plume], over the N reviewed candidates
    rejected = (Label.decision != "plume").cast(Integer)
    stmt = (
        select(
            ModelVersion.registry_hash,
            func.avg(rejected).label("rejection_rate"),
            func.count().label("reviewed"),
        )
        .join(Candidate, Candidate.id == Label.candidate_id)
        .join(ModelVersion, ModelVersion.id == Candidate.model_version_id)
        .group_by(ModelVersion.registry_hash)
    )
    return list(conn.execute(stmt))


def review_queue(session, scene_id) -> list[Candidate]:
    """Candidates to review, with their retrieval and scene loaded up front."""
    return session.scalars(
        select(Candidate)
        .join(Candidate.retrieval)
        .where(Retrieval.scene_id == scene_id)
        .options(selectinload(Candidate.retrieval).selectinload(Retrieval.scene))
    ).all()
```

:::{caution} Pitfall
An average over labels counts reviewers, not candidates: a candidate labelled by three people counts three times. Decide which unit the number is about, and aggregate in two steps if needed (one decision per candidate, then the share).
:::

::::{exercise} Plume watch
:label: course-databases-pw-o8-ex
:nonumber:
Write `score_drift(conn)`: the weekly 99th percentile of candidate scores per detector version, by the scene's acquisition week. Which table supplies the week, and why not the candidate's `created_at`?
::::

::::{solution} course-databases-pw-o8-ex
:class: dropdown
```python
def score_drift(conn: Connection):
    week = func.date_trunc("week", Scene.acquired_at).label("week")
    stmt = (
        select(
            ModelVersion.registry_hash,
            week,
            func.percentile_cont(0.99).within_group(Candidate.score).label("q99"),
        )
        .join(ModelVersion, ModelVersion.id == Candidate.model_version_id)
        .join(Retrieval, Retrieval.id == Candidate.retrieval_id)
        .join(Scene, Scene.id == Retrieval.scene_id)
        .group_by(ModelVersion.registry_hash, week)
    )
    return list(conn.execute(stmt))
```

The week comes from `obs.scene.acquired_at`. `created_at` is when the row was written, so a backfill of last summer's scenes would all land in this week and look like a spike.
::::

::::::

(course-databases-part-4)=
## Part IV · Storage and indexing

What is underneath: row and column stores, the indexes that let a query jump, and the partitioning and sorting that decide which files a query never opens.

(course-databases-ch14)=
### 14 · Storage engines: pages, rows, columns and logs

**Core** · row vs column stores, WAL, LSM vs B-tree · stages 2 · Records

A library can shelve whole books together, or put every first chapter together, every second chapter together. One is quick for reading a book, the other for comparing chapters across all of them: row stores and column stores.

Builds on
: [1 · Tables and the core operations: SQL and pandas side by side](#course-databases-ch1)

Concepts
: pages and the buffer pool; row versus column stores; per-column compression (dictionary, run-length, delta); the write-ahead log and crash recovery; B-tree versus log-structured merge engines; row groups and column statistics in Parquet; embedded versus client–server engines.

Trade-offs
: Row stores suit many small reads and writes; column stores suit scans and aggregates; log-structured engines write fast and do more work on reads.

Geoscience
: Seventy years × 800 stations × daily is about 20 million rows: the same summary on a row store and a column store.

ML
: Parquet as the training-set format: columns projected, row groups skipped.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: DuckDB (columnar, embedded); SQLite and PostgreSQL (row stores); Parquet as column storage on disk.

Data structures
: [1 · Memory and layout](#course-data-structures-ch1); [13 · Search trees](#course-data-structures-ch13); [19 · Chunked formats](#course-data-structures-ch19)

Algorithms
: [0 · Cost models](#course-algorithms-ch0); [24 · Parallel and streaming](#course-algorithms-ch24)

Transitions
: all five

Across scales
: Row groups and pages are the storage scales a query skips by.
:::

:::{caution} Pitfall
Row stores for analytics and column stores for many tiny writes; forgetting that DuckDB and SQLite files allow one writer.
:::

::::{exercise} Build
:label: course-databases-build-14
:nonumber:
Run the same decade-mean query on SQLite and DuckDB and compare time and bytes read.
::::

::::{solution} course-databases-build-14
:class: dropdown
Row store against column store on about 20 million rows; `tmax_dec` carries a decade column.

```python
# Shapes: ≈ 20 million rows (800 stations × 70 years × 365 days)

# the same decade mean on a row store and a column store   [°C]
query = "SELECT decade, avg(tmax) FROM tmax_dec GROUP BY decade"
t0 = time.perf_counter()
sqlite.execute(query).fetchall()
row_store_s = time.perf_counter() - t0

t0 = time.perf_counter()
duckdb.sql(query).fetchall()
column_store_s = time.perf_counter() - t0
```
::::

(course-databases-ch15)=
### 15 · Indexes in practice

**Core** · B+-tree, hash, GiST, BRIN, composite, partial · stages 2 · Records

An index is a second, smaller copy of the data, sorted so that a question can jump straight to its answer. Every index speeds some reads and slows every write.

Builds on
: [14 · Storage engines: pages, rows, columns and logs](#course-databases-ch14)

Concepts
: B+-tree and hash indexes; GiST and R-trees for geometry; SP-GiST and quadtrees; BRIN block-range indexes for naturally ordered data such as time; composite, partial and covering indexes; zone maps and min–max statistics in columnar files; choosing and dropping indexes.

Trade-offs
: Indexes cost space and slow inserts; low-selectivity predicates ignore them; columnar engines lean on sorted data and zone maps more than on B-trees.

Geoscience
: A B-tree on (station, date), BRIN on date, and a spatial index on station locations.

ML
: Vector indexes for embedding search (HNSW) are the same idea for similarity.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: PostgreSQL and PostGIS (B-tree, GiST, BRIN); the R-tree inside SQLite and GeoPackage; DuckDB's ART indexes and zone maps.

Data structures
: [13 · Search trees](#course-data-structures-ch13); [15 · Spatial trees](#course-data-structures-ch15); [12 · Hash tables](#course-data-structures-ch12)

Algorithms
: [4 · Ordering and selection](#course-algorithms-ch4); [5 · Spatial search](#course-algorithms-ch5)

Transitions
: all five

Across scales
: A B+-tree's levels are scales: the root splits the keys coarsely, the leaves finely.
:::

:::{caution} Pitfall
An index on every column; indexes no query uses; BRIN on data that is not ordered by its key.
:::

::::{exercise} Build
:label: course-databases-build-15
:nonumber:
Add B-tree, BRIN and GiST indexes in PostgreSQL and time three queries with and without them.
::::

::::{solution} course-databases-build-15
:class: dropdown
Indexes in PostgreSQL. 8416Y is one station's identifier (Valencia, as an example).

```python
# Shapes: N_o rows in PostgreSQL

# B-tree for one station's record; BRIN for date ranges; GiST for location
with postgres.cursor() as cur:
    cur.execute("CREATE INDEX ON tmax (station_id, date)")
    cur.execute("CREATE INDEX ON tmax USING brin (date)")
    cur.execute("CREATE INDEX ON stations USING gist (geom)")
    cur.execute(
        "EXPLAIN ANALYZE SELECT * FROM tmax "
        "WHERE station_id = '8416Y' AND date >= '2022-06-01'"
    )
    plan = cur.fetchall()
```
::::

(course-databases-ch16)=
### 16 · Partitioning and physical layout

*Elective* · time and space partitions, Hilbert sorting, file sizes · stages 2 · Records

An archive sorts its boxes by year so a question about 2023 opens one shelf. Partitioning and sorting decide which files a query never has to open.

Builds on
: [14 · Storage engines: pages, rows, columns and logs](#course-databases-ch14); [15 · Indexes in practice](#course-databases-ch15)

Concepts
: range partitions by time; list and hash partitions; Hive-style partitioned folders; sorting and clustering by Hilbert or Z-order keys; file and row-group sizes (roughly 100 MB to 1 GB per file); the small-file problem; compaction.

Trade-offs
: Too many partitions mean tiny files and slow planning; too few mean no pruning; partition on what queries filter by, usually time first and space second.

Geoscience
: Observations partitioned by decade and sorted by station, so one station's record is a few contiguous reads.

ML
: Training sets sharded into files sized for parallel loading.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: DuckDB COPY with PARTITION_BY, and `hive_partitioning` when reading; PostgreSQL declarative partitions; GeoPandas `to_parquet`.

Data structures
: [19 · Chunked formats](#course-data-structures-ch19); [18 · Multiscale structures](#course-data-structures-ch18)

Algorithms
: [4 · Ordering and selection](#course-algorithms-ch4); [24 · Parallel and streaming](#course-algorithms-ch24)

Transitions
: all five

Across scales
: Partition, file, row group, page: the physical hierarchy that pruning walks down.
:::

:::{caution} Pitfall
Partitioning by a column no query filters on; millions of tiny files; sorting by latitude alone.
:::

::::{exercise} Build
:label: course-databases-build-16
:nonumber:
Partition observations by decade, sort by station, and count files read for one station's record.
::::

::::{solution} course-databases-build-16
:class: dropdown
Partitioning by decade and sorting by station.

```python
# Shapes: N_o rows → files by decade, sorted by station

# hive partitions decade=1950/…/2020, rows sorted by (station_id, date)
duckdb.sql("""
COPY (SELECT *, 10 * (year(date) // 10) AS decade FROM tmax
      ORDER BY station_id, date)
TO 'obs' (FORMAT parquet, PARTITION_BY (decade), ROW_GROUP_SIZE 100000)""")

# files and row groups read for one station's record   [–]
profile = duckdb.sql("""
    EXPLAIN ANALYZE SELECT * FROM read_parquet('obs/*/*.parquet', hive_partitioning=1)
    WHERE station_id = '8416Y'
""").df()
```
::::

(course-databases-part-5)=
## Part V · Change and correctness

Data that many jobs write and that gets reprocessed: transactions, versions in valid and transaction time, and the constraints that keep bad rows out.

(course-databases-ch17)=
### 17 · Transactions and concurrency

**Core** · ACID, isolation levels, MVCC, idempotent writes · stages 2 · Records

Two people booking the last seat must not both get it. Transactions make each change all-or-nothing and stop changes made at the same moment from trampling each other.

Builds on
: [1 · Tables and the core operations: SQL and pandas side by side](#course-databases-ch1); [14 · Storage engines: pages, rows, columns and logs](#course-databases-ch14)

Concepts
: transactions, commit and rollback; isolation levels and their anomalies; locking versus multiversion concurrency control; single-writer files (SQLite, DuckDB) versus multi-writer servers (PostgreSQL); idempotent writes and upserts; optimistic concurrency on object storage.

Trade-offs
: Stronger isolation is safer and slower; single-writer files are simple and serialise every write; idempotent upserts make retries safe.

Geoscience
: The daily feed and a batch of corrections loading at once, without losing or doubling a day.

ML
: Concurrent label annotation; experiment trackers written by many workers.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: PostgreSQL transactions and isolation levels; single-writer DuckDB and SQLite files; INSERT … ON CONFLICT upserts in both.

Data structures
: [1 · Memory and layout](#course-data-structures-ch1); [20 · Distributed arrays](#course-data-structures-ch20)

Algorithms
: [24 · Parallel and streaming](#course-algorithms-ch24)

Transitions
: all five

Across scales
: Transactions have a size: one reading, one day's feed, one correction batch.
:::

:::{caution} Pitfall
Retries that insert duplicates; long transactions that block ingestion; assuming serialisable when the default is read committed.
:::

::::{exercise} Build
:label: course-databases-build-17
:nonumber:
Load the daily feed and a correction batch concurrently and show the result is the same as loading them in turn.
::::

::::{solution} course-databases-build-17
:class: dropdown
Concurrent loads made safe by an idempotent upsert keyed by (station, date).

```python
# Shapes: one day's feed; one correction batch; overlapping keys

# idempotent upsert: insert, or replace if the key exists and the row is newer
upsert = """
    INSERT INTO tmax SELECT * FROM {batch}
    ON CONFLICT (station_id, date) DO UPDATE
    SET tmax = excluded.tmax, flag = excluded.flag
    WHERE excluded.loaded_at > tmax.loaded_at
"""
with ThreadPoolExecutor(2) as pool:
    list(
        pool.map(
            lambda b: postgres.execute(upsert.format(batch=b)),
            ["feed_2026_07_14", "corrections_2026_q2"],
        )
    )

# same result as loading them in turn   [–]
assert snapshot("tmax") == snapshot_sequential("tmax")
```
::::

(course-databases-pw-o6)=
::::::{dropdown} The plume watch · Writing from pipelines

*Pipelines write rows in bulk, idempotently* · plume-watch stages: Ingest, Detect

A pipeline is not a person: it writes thousands of rows, it is retried, and it is re-run on old days when a model changes. Its writes must give the same database whether a scene is processed once or five times, and a failed scene must leave nothing behind.

**Concepts**

- **Upsert on the natural key.** `INSERT ... ON CONFLICT (natural key) DO UPDATE ... RETURNING id` writes a new row or updates the existing one and returns the id either way. One helper serves every table.
- **One transaction per unit of work.** Everything for one scene (snapshot, products, run inputs and outputs, scene, retrieval, candidates, the run's status) commits together. A failure rolls it all back, and the next run picks the scene up again.
- **The caller owns the transaction.** Query functions take a connection; they never commit. The pipeline opens the transaction, so it decides what belongs together.
- **Bytes before rows.** Write the array to object storage and get its snapshot ID first; then write the rows that point at it. A row never points at something that does not exist yet. An orphaned file from a failed scene is harmless.
- **The actor.** Each transaction sets `app.actor` (the flow's name) so the audit trail and `created_by` record which pipeline wrote it.

**Trade-offs**

| Write pattern | Gains | Costs |
| --- | --- | --- |
| upsert per row, one transaction per scene | simple; idempotent; failure isolated per scene | one round trip per row |
| multi-row upsert (`VALUES (...), (...)`) | fewer round trips | one bad row fails the batch |
| `COPY` into a staging table, then merge | fastest for millions of rows | more steps; staging to clean up |
| ORM objects and `session.add_all` | familiar | object overhead; harder idempotence |

**Example**

```python
# watchdb/queries/_upsert.py
def upsert(conn: Connection, model, values: dict, keys: list[str]) -> uuid.UUID:
    """Insert `values`, or update the row with the same `keys`; return its id."""
    stmt = insert(model).values(**values)
    changed = {k: stmt.excluded[k] for k in values if k not in keys}
    stmt = stmt.on_conflict_do_update(
        index_elements=keys,
        set_=changed or {keys[0]: stmt.excluded[keys[0]]},
    )
    return conn.scalar(stmt.returning(model.id))


# watchdb/engine.py
@contextmanager
def transaction(engine, actor: str):
    """One unit of work; app.actor names who wrote it."""
    with engine.begin() as conn:
        conn.execute(text("SELECT set_config('app.actor', :a, true)"), {"a": actor})
        yield conn


# in the pipeline: one scene, one transaction
with transaction(engine, actor="plume-watch/daily") as conn:
    scene_id = db.monitoring.upsert_scene(conn, sensor="EMIT", granule_id=g, ...)
    retrieval_id = db.monitoring.upsert_retrieval(conn, scene_id=scene_id, ...)
    for k, candidate in enumerate(candidates, start=1):
        db.monitoring.upsert_candidate(conn, retrieval_id=retrieval_id,
                                       component=k, **candidate)
    db.lineage.close_run(conn, run_id, "succeeded")
```

:::{caution} Pitfall
`ON CONFLICT DO NOTHING ... RETURNING id` returns nothing when the row already exists, so a rerun gets `None` for every scene and writes candidates with a NULL foreign key (or fails). Either update a column on conflict so `RETURNING` fires, as the helper does, or select the id afterwards.
:::

::::{exercise} Plume watch
:label: course-databases-pw-o6-ex
:nonumber:
A wind sample is keyed by (scene, plume, source, dataset, height), where plume or source may be NULL. Will the upsert helper above update an existing sample on rerun? What does the table need for it to?
::::

::::{solution} course-databases-pw-o6-ex
:class: dropdown
Only if the unique constraint treats NULLs as equal. With a plain `UNIQUE`, a sample with `plume_id = NULL` never conflicts, so every rerun inserts a duplicate. Declare the constraint `NULLS NOT DISTINCT` (`UniqueConstraint(..., postgresql_nulls_not_distinct=True)`, PostgreSQL 15+); then `ON CONFLICT` on those columns matches and updates.
::::

::::::

(course-databases-ch18)=
### 18 · Versioning, time travel and lineage

**Core** · valid vs transaction time, snapshots, provenance · stages 2 · Records, 5 · Return levels

A rate estimated in 2024 may be re-estimated in 2026 with a better algorithm. You need both answers: what is believed now, and what was believed then. Versioning keeps both.

Builds on
: [8 · Events and detections: marked events and lineage](#course-databases-ch8); [17 · Transactions and concurrency](#course-databases-ch17)

Concepts
: append-only history tables; slowly changing dimensions; valid time and transaction time, bitemporal tables; snapshots and time travel in table formats (Iceberg, Delta, chapter 22) and array stores (Icechunk, chapter 21); releases and DOIs; lineage from product to granule, code version and parameters.

Trade-offs
: Keeping every version costs storage and query complexity; overwriting is cheap and destroys reproducibility.

Geoscience
: Corrections and homogenisation adjustments arrive years later: valid time and recorded time, so last year's report can be reproduced exactly.

ML
: Reproducible training sets are snapshots; model cards cite data versions.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: History tables in DuckDB and PostgreSQL; Icechunk snapshots for arrays (chapter 21); table-format time travel, named only.

Data structures
: [17 · Time structures](#course-data-structures-ch17); [19 · Chunked formats](#course-data-structures-ch19)

Algorithms
: —

Transitions
: all five

Across scales
: Versions come at several scales: a row, a table snapshot, a release.
:::

:::{caution} Pitfall
Overwriting readings in place; confusing valid time with recorded time; no way to rebuild last year's report.
:::

::::{exercise} Build
:label: course-databases-build-18
:nonumber:
Apply a homogenisation adjustment as a bitemporal update and reproduce the pre-adjustment report.
::::

::::{solution} course-databases-build-18
:class: dropdown
Bitemporal history: valid time $t$ and recorded time $\tau$.

```python
# Shapes: rows valid in t, recorded in τ

# bitemporal: valid [t₀, t₁) and recorded [τ₀, τ₁)   [–]
duckdb.sql("""
CREATE TABLE tmax_history (station_id VARCHAR, date DATE, tmax DOUBLE,
    version VARCHAR, recorded_from TIMESTAMPTZ,
    recorded_to TIMESTAMPTZ DEFAULT 'infinity')""")

# a homogenisation adjustment: close old rows, insert adjusted ones
duckdb.sql("""
    UPDATE tmax_history SET recorded_to = now()
    WHERE station_id = '8416Y' AND recorded_to = 'infinity';
    INSERT INTO tmax_history SELECT *, now(), 'infinity' FROM adjusted_8416Y;
""")

# last year's report, reproduced: rows as recorded on 2025-12-31   [°C]
as_of = duckdb.sql("""
    SELECT * FROM tmax_history
    WHERE recorded_from <= '2025-12-31' AND recorded_to > '2025-12-31'
""").df()
```
::::

(course-databases-pw-r4)=
::::::{dropdown} The plume watch · Two kinds of time

*When it was true and when we knew it are two different times* · plume-watch stages: Attribute, Report

In March 2027 an operator disputes a notification sent on 14 Oct 2026. Two questions follow, and they are about different clocks: who operated the asset on the day of the overpass, and what did we believe about that on the day we wrote the letter? An ownership registry may have been corrected since. A schema that keeps only the latest row can answer neither.

**Concepts**

- **Valid time** is when a fact was true in the world: Company A operated asset 7 from 2019 to June 2026. It is data, stored as a range column, usually named `valid`, and kept consistent with an exclusion constraint ([Constraints are rules](#course-databases-pw-r3)).
- **Recorded time** is when the database held a version of a row. It is not data anyone enters; a trigger records it. Each change appends the row before and after, with who made it and when.
- **Bitemporal** means keeping both. Then "who operated asset 7 on 14 Oct 2026, as we knew it on 20 Oct 2026" has an answer.
- **Immutable outputs need no history.** Pipeline outputs are never edited: a new model version writes new rows beside the old ones. History is for what people edit: labels, plumes, attributions, ownership.

The row as it stood at time t is the last recorded change to it at or before t. Write c₁, …, cₙ for the changes to one row, each with a recorded time τᵢ and the row after it, rᵢ:

```{math}
\mathrm{row}(t) = r_{i^*}, \qquad i^* = \arg\max_i \{\, \tau_i : \tau_i \le t \,\}
```

If cᵢ\* is a delete, the row did not exist at t.

**Trade-offs**

| Approach to recorded time | Gains | Costs |
| --- | --- | --- |
| one generic history table, filled by a trigger | one table for every audited table; nothing to remember in app code | rows stored as `jsonb`; queries need `audit.as_of` |
| a `_history` table per table | typed columns | one more table per table; schema changes twice |
| system-versioned tables (`temporal_tables`, SQL:2011) | standard | extension needed in Postgres; less control |
| event sourcing (store changes, derive rows) | history is primary | every read is a fold; heavy for a team database |

**Example**

One trigger function serves every audited table; `as_of` reads a row as it stood.

```sql
CREATE TABLE audit.row_change (
  id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  table_name   text NOT NULL,
  row_id       text NOT NULL,
  op           char(1) NOT NULL CHECK (op IN ('I', 'U', 'D')),
  old_row      jsonb,
  new_row      jsonb,
  actor        text NOT NULL DEFAULT audit.actor(),
  recorded_at  timestamptz NOT NULL DEFAULT clock_timestamp()
);

-- τᵢ ≤ t, latest first; a delete means the row did not exist
CREATE FUNCTION audit.as_of(p_table text, p_row_id text, p_at timestamptz)
RETURNS jsonb LANGUAGE sql STABLE AS $$
  SELECT CASE WHEN op = 'D' THEN NULL ELSE new_row END
  FROM audit.row_change
  WHERE table_name = p_table AND row_id = p_row_id AND recorded_at <= p_at
  ORDER BY recorded_at DESC, id DESC
  LIMIT 1
$$;

-- valid time: who operated the asset at the overpass
-- recorded time: as we knew it when the letter went out
SELECT audit.as_of('infra.asset_role', ar.id::text, '2026-10-20')
FROM infra.asset_role ar
WHERE ar.asset_id = $1 AND ar.role = 'operator'
  AND ar.valid @> '2026-10-14T17:25Z'::timestamptz;
```

:::{caution} Pitfall
`now()` is the start of the transaction, so every change in one transaction gets the same time and `ORDER BY recorded_at` cannot order them. Use `clock_timestamp()` for recorded time, and break ties with the identity column. And the last query above has a gap: it finds today's rows whose valid range covers the overpass, so a role row deleted since 20 Oct is missed; a full answer searches `audit.row_change` itself.
:::

::::{exercise} Plume watch
:label: course-databases-pw-r4-ex
:nonumber:
The team corrects an ownership record: Company B, not Company A, operated asset 7 from March to June 2026. Should the correction update the row's `valid` range or end it and insert a new row? What does each choice leave in `audit.row_change`, and which one lets a report say what was believed before the correction?
::::

::::{solution} course-databases-pw-r4-ex
:class: dropdown
Both leave the earlier belief in `audit.row_change`, so both let a report show what was believed. They differ in valid time. Updating A's range to end in March and inserting a row for B is right when A really stopped in March: valid time now says what was true. Editing A's row to name B instead would rewrite who held the role, which is a correction of identity, not of time, and breaks every link that pointed at A's row. The rule: corrections to *when* change ranges; corrections to *who* end one row and start another.
::::

::::::

(course-databases-ch19)=
### 19 · Data quality, constraints and schema evolution

*Elective* · CHECK and keys, QC as rows, migrations · stages 2 · Records

A negative emission rate, a detection dated 1970 and a facility in the middle of the ocean are all bugs that a database can refuse at the door, if it has been told the rules.

Builds on
: [2 · Schema design: keys, normalisation and star schemas](#course-databases-ch2)

Concepts
: NOT NULL, CHECK, UNIQUE and foreign keys; QC flags as columns versus QC tables; validating dataframes in pipelines; schema evolution and migrations; NULL versus sentinel values; data contracts between producers and consumers.

Trade-offs
: Constraints in the database catch every writer but are rigid; checks in code are flexible and every writer must run them; additive changes are safe, renames and type changes are not.

Geoscience
: Constraints $T_{\max} \geq T_{\min}$ and plausible ranges; quality flags kept, not deleted; a Tmean column added without breaking readers.

ML
: Label noise is a data-quality problem; validation schemas catch skew between training and serving.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: CHECK and foreign keys in DuckDB and PostgreSQL; dataframe validation libraries, named only; Parquet schema evolution.

Data structures
: [5 · Masks and flags](#course-data-structures-ch5)

Algorithms
: [1 · Quantities](#course-algorithms-ch1)

Transitions
: all five

Across scales
: Constraints at the row, table and dataset level catch different errors.
:::

:::{caution} Pitfall
Sentinels such as −999 that pass a CHECK; renaming a column a dashboard reads; QC verdicts that overwrite the original value.
:::

::::{exercise} Build
:label: course-databases-build-19
:nonumber:
Add range and $T_{\max} \geq T_{\min}$ constraints, flag violations, and add Tmean as a nullable column.
::::

::::{solution} course-databases-build-19
:class: dropdown
Constraints, flags and schema evolution.

```python
# Shapes: N_o rows

# constraints: −30 ≤ Tmax ≤ 50 °C and Tmax ≥ Tmin   [°C]
with postgres.cursor() as cur:
    cur.execute("""ALTER TABLE obs_daily
        ADD CONSTRAINT tmax_range CHECK (tmax BETWEEN -30 AND 50),
        ADD CONSTRAINT tmax_ge_tmin CHECK (tmax >= tmin) NOT VALID""")
    # flag, do not delete, the rows that break them
    cur.execute("UPDATE obs_daily SET flag = 'suspect' WHERE tmax < tmin")
    # schema evolution: a nullable column readers can ignore
    cur.execute("ALTER TABLE obs_daily ADD COLUMN tmean DOUBLE PRECISION")
```
::::

(course-databases-pw-r3)=
::::::{dropdown} The plume watch · Constraints are rules

*If a rule matters, the database enforces it* · plume-watch stages: Detect, Review, Attribute

A rule written only in application code holds until the first script, notebook or `psql` session that skips the application. A rule written as a constraint holds for every client, forever, and fails loudly at the moment it is broken instead of quietly in a report months later.

**Concepts**

Postgres gives a ladder of constraints, from one value to rows that must not overlap in time.

| Rule | Constraint | Running-example use |
| --- | --- | --- |
| a value is in range | `CHECK (score BETWEEN 0 AND 1)` | a detector score |
| columns agree | `CHECK (decision <> 'plume' OR mask IS NOT NULL)` | a 'plume' label must draw its mask |
| exactly one of several is set | `CHECK (num_nonnulls(plume_id, source_id) = 1)` | an attribution is about a plume or a source |
| a thing exists once | `UNIQUE (sensor, granule_id)` | one row per scene |
| one of a kind per group | partial unique index `... WHERE is_reported` | one reported emission rate per plume |
| NULLs count as equal | `UNIQUE NULLS NOT DISTINCT (...)` | one wind sample per plume or source, dataset and height |
| no overlap in time | `EXCLUDE USING gist (asset_id WITH =, valid WITH &&)` | one operator per asset at any moment |
| a reference exists | `REFERENCES` (foreign key) | a label's candidate exists |

Two of these need a word more.

- **Partial unique indexes** say "at most one" for a subset of rows: at most one `production` model per name, at most one `accepted` attribution per plume. A plain `UNIQUE` would forbid the second `retired` version too.
- **Exclusion constraints** generalise `UNIQUE` from "equal" to any operator. With a time range column and `&&` (overlaps), "two operators never overlap on one asset" becomes one line. They need the `btree_gist` extension for the `=` part.

**Trade-offs**

| Where the rule lives | Gains | Costs |
| --- | --- | --- |
| constraint | holds for every client; documents itself | errors surface as database errors the app must translate |
| trigger | can express anything, including other tables | hidden behaviour; slower; harder to test |
| application code only | friendly messages; easy to change | broken by the first client that skips it |

The usual answer is both: the constraint guarantees, and the application checks first so the person sees a helpful message.

**Example**

The Attribute stage needs to know who operated an asset when a plume was seen. Operators change by sale, so each role is a row with a validity range, and the exclusion constraint keeps the history consistent.

```sql
CREATE EXTENSION IF NOT EXISTS btree_gist;

CREATE TABLE infra.asset_role (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id         uuid NOT NULL REFERENCES infra.asset,
  organisation_id  uuid NOT NULL REFERENCES infra.organisation,
  role             text NOT NULL CHECK (role IN ('operator', 'owner')),
  valid            tstzrange NOT NULL,
  -- one operator at a time
  EXCLUDE USING gist (asset_id WITH =, valid WITH &&) WHERE (role = 'operator')
);

-- who operated asset a when scene s was acquired
SELECT organisation_id FROM infra.asset_role
WHERE asset_id = $1 AND role = 'operator' AND valid @> $2::timestamptz;
```

:::{caution} Pitfall
`UNIQUE (scene_id, plume_id, source_id, dataset)` does not stop duplicates when `plume_id` or `source_id` is NULL, because by default NULL is not equal to NULL. Two identical wind samples for a source slip in. PostgreSQL 15 added `UNIQUE NULLS NOT DISTINCT` for exactly this; before it, the workaround was a partial index per case.
:::

::::{exercise} Plume watch
:label: course-databases-pw-r3-ex
:nonumber:
Write the constraints for emission estimates: a rate is non-negative; its interval, when given, contains it; an estimate comes from our model or from a provider's record but not both; and each plume has at most one reported estimate.
::::

::::{solution} course-databases-pw-r3-ex
:class: dropdown
```sql
CREATE TABLE obs.emission_estimate (
  id                 uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  plume_id           uuid NOT NULL REFERENCES obs.plume ON DELETE CASCADE,
  model_version_id   uuid REFERENCES lineage.model_version,
  external_plume_id  uuid REFERENCES obs.external_plume,
  q_kg_h             real NOT NULL CHECK (q_kg_h >= 0),
  q_lo_kg_h          real,
  q_hi_kg_h          real,
  is_reported        boolean NOT NULL DEFAULT false,
  CHECK (q_lo_kg_h IS NULL OR q_hi_kg_h IS NULL
         OR (q_lo_kg_h <= q_kg_h AND q_kg_h <= q_hi_kg_h)),
  CHECK (model_version_id IS NULL OR external_plume_id IS NULL)
);
CREATE UNIQUE INDEX ON obs.emission_estimate (plume_id) WHERE is_reported;
```

The last rule is a partial unique index, not a `CHECK`: a `CHECK` sees one row, and "at most one per plume" is about many.
::::

::::::

(course-databases-pw-o4)=
::::::{dropdown} The plume watch · What stays SQL

*Some of the schema is code the database runs* · plume-watch stages: Review, Notify, Report

A model describes data at rest. But part of a good schema is behaviour: a trigger that records history, a function that walks lineage, a view other tools read, a policy that hides private notes, a grant. None of these is a table, so no ORM model describes them. They stay SQL, and the question is only where that SQL lives so migrations can see it.

**Concepts**

| Object | Why it is not a model | Example in the plume watch |
| --- | --- | --- |
| extension | installs code into the database | `postgis`, `btree_gist`, `pgcrypto` |
| function | code the database runs | `audit.actor()`, `lineage.upstream(product)` |
| trigger | binds a function to table events | `audit_capture` on every table people edit |
| view, materialised view | a query other tools read as a table | `app.review_queue`, `app.monthly_country` |
| grant | access, not structure | `labeller` may update four columns of a label |
| policy | row-level access | a private note is its author's |
| reference rows | data the schema depends on | the notification state machine's allowed moves |

- **Register them as objects.** `alembic_utils` gives each kind a Python class (`PGFunction`, `PGTrigger`, `PGView`, `PGMaterializedView`, `PGGrantTable`, `PGPolicy`, `PGExtension`). Registered objects are diffed and migrated like tables.
- **Keep long bodies as `.sql` files** and load them (`PGFunction.from_sql(path.read_text())`), so they keep SQL tooling and review.
- **Generate repetitive objects from the models.** "A `touch` trigger on every table with `updated_at`" becomes a loop over the model metadata, so a new table gets its trigger without anyone remembering.
- **Reference rows are data migrations**, written once in a migration, not declared on every start.

**Trade-offs**

| Where database-only objects live | Gains | Costs |
| --- | --- | --- |
| registered Python objects (`alembic_utils`) | diffed and migrated with the tables | one more library; some objects diff noisily |
| hand-written `op.execute(...)` in migrations | no extra library | the current definition is spread across migration history |
| a separate SQL repo run after migrations | DBA-friendly | two deploy steps that can disagree |

**Example**

The audit trigger, generated for every table that needs one:

```python
# watchdb/sql/triggers.py
AUDITED = ["obs.label", "obs.plume", "infra.asset_role", "attr.notification"]


def audit_trigger(table: str) -> PGTrigger:
    schema, _ = table.split(".")
    return PGTrigger(
        schema=schema,
        signature="audit_capture",
        on_entity=table,
        definition=(
            f"AFTER INSERT OR UPDATE OR DELETE ON {table} "
            "FOR EACH ROW EXECUTE FUNCTION audit.capture()"
        ),
    )


def touch_triggers() -> list[PGTrigger]:
    """updated_at is set by the database on every table that has it."""
    return [
        PGTrigger(
            schema=t.schema,
            signature="touch",
            on_entity=t.fullname,
            definition=(
                f"BEFORE UPDATE ON {t.fullname} "
                "FOR EACH ROW EXECUTE FUNCTION audit.touch()"
            ),
        )
        for t in Base.metadata.sorted_tables
        if "updated_at" in t.c
    ]


TRIGGERS = [audit_trigger(t) for t in AUDITED] + touch_triggers()
```

:::{caution} Pitfall
A trigger the models do not know about can surprise the ORM. If a trigger changes a column on `UPDATE` (`updated_at`, `lock_version`), the session's object still holds the old value until it is refreshed, and a version check built on the old value fails. Tell the ORM which columns the database owns (`server_default`, `server_onupdate`, `eager_defaults`) so it reads them back.
:::

::::{exercise} Plume watch
:label: course-databases-pw-o4-ex
:nonumber:
The plume watch's materialised view `app.monthly_country` must be refreshed after each daily run, and `REFRESH ... CONCURRENTLY` needs a unique index on it. Where does each piece live: the view, its index, the grant, and the refresh?
::::

::::{solution} course-databases-pw-o4-ex
:class: dropdown
The view is a registered `PGMaterializedView`. Its unique index is part of the same migration: `alembic_utils` creates the view, and the index is an `op.create_index` after it (or part of the view's registered definition if the library version supports it). The grant is a registered `PGGrantTable`. The refresh is not schema at all: it is an operation, so it is a data-layer function (`refresh_dashboards(conn)`) that the orchestrator calls after each run.
::::

::::::

(course-databases-pw-o5)=
::::::{dropdown} The plume watch · Migrations

*Migrations are generated, then reviewed* · plume-watch stages: all stages

A migration is a commit for the database: a small, ordered, reviewable change from one schema version to the next, applied the same way on a laptop, in CI and in production. The models say where the schema should be; the migration says how to get there from where it is.

**Concepts**

- **Versions in a chain.** Each migration has an ID and points at its parent; the database records which one it is at. `upgrade head` applies the missing ones in order.
- **Autogenerate.** Alembic compares the models (and registered objects) with the live database and writes a draft migration of the difference. It is a draft: a person reads and edits it before it is committed.
- **What autogenerate cannot know.** A renamed column looks like a drop and an add, and dropping loses data. Changed enum values, data backfills and constraint rewrites on big tables need hand edits.
- **Baseline.** An existing database starts with one migration that creates everything as it is, checked against the database it replaces.
- **Schema migrations vs. data migrations.** Adding a nullable column is schema; filling it from other columns is data. Keep them in separate steps so a long backfill cannot hold a lock on a busy table.
- **Expand, then contract.** For a change the running apps would notice, first add the new shape beside the old, move the code, then remove the old shape in a later migration.

**Trade-offs**

| Migration style | Gains | Costs |
| --- | --- | --- |
| autogenerated, reviewed | fast; matches the models | blind spots (renames, data); review is a must |
| hand-written | every step intended | slow; drifts from the models |
| declarative diff tools (`migra`, Atlas) | compare any two databases | not a history; need care for data |
| no migrations, recreate the database | simple in tests | impossible once data matters |

**Example**

Adding the vetting p-value to candidates, as a reviewed autogenerated migration:

```python
# watchdb/migrations/versions/0007_candidate_vet_p.py
"""candidate: add vet_p_value

Revision ID: 0007
Revises: 0006
"""

from alembic import op
import sqlalchemy as sa


def upgrade() -> None:
    # expand: nullable first, so writes from the old pipeline still succeed
    op.add_column(
        "candidate", sa.Column("vet_p_value", sa.REAL(), nullable=True), schema="obs"
    )
    op.create_check_constraint(
        "candidate_vet_p_check",
        "candidate",
        "vet_p_value BETWEEN 0 AND 1",
        schema="obs",
    )


def downgrade() -> None:
    op.drop_constraint("candidate_vet_p_check", "candidate", schema="obs")
    op.drop_column("candidate", "vet_p_value", schema="obs")
```

In CI, two checks keep the chain honest: `alembic upgrade head` on an empty database, then `alembic check` (or `migra`) to confirm no difference remains between that database and the models.

:::{caution} Pitfall
Renaming `score` to `detector_score` in a model produces a migration that drops `score` and adds an empty `detector_score`. Autogenerate cannot tell a rename from a replacement. Edit the draft into `op.alter_column(..., new_column_name=...)`, and never apply a migration nobody has read.
:::

::::{exercise} Plume watch
:label: course-databases-pw-o5-ex
:nonumber:
The team already has a production database built from hand-written SQL files and wants to move to models and Alembic without losing anything. Describe the steps, and how they will know the models are right.
::::

::::{solution} course-databases-pw-o5-ex
:class: dropdown
1. Write the models and register the database-only objects.
2. Generate a baseline migration on an empty database: `upgrade head` builds database B.
3. Build database A from the SQL files on another empty database.
4. Diff A and B (`migra`, or normalised `pg_dump --schema-only`); fix the models until only expected differences (constraint names) remain. Run the old seed tests on B.
5. On production, do not run the baseline: `alembic stamp` it, recording that the database is already at that version.
6. From then on, every change is a new migration on top.
::::

::::::

(course-databases-part-6)=
## Part VI · Storage containers, catalogues and serving

The containers geoscience data actually lives in, treated as the databases they are: object storage as a key–value store, array stores with transactions and versions (Zarr, Icechunk), columnar tables on buckets, the catalogues that make all of it findable (STAC, the working and product catalogues), and what changes when one machine is no longer enough.

(course-databases-ch20)=
### 20 · Object storage: buckets, keys and range requests

**Core** · the key–value store under everything · stages 3 · Grids

A cloud bucket is an enormous cloakroom: hand over a file, get a key, ask for the key later. It holds anything, at any size, for little money, but it cannot rename, cannot change part of a file, and cannot make two hand-overs happen together.

Builds on
: [14 · Storage engines: pages, rows, columns and logs](#course-databases-ch14)

Concepts
: buckets, keys and prefixes; PUT, GET, LIST and DELETE; staging only the data a run needs and syncing local copies, the Save step; immutable objects, rewritten to change; range requests; read-after-write consistency on the major clouds; conditional writes (if-match, if-none-match) as the building block of every transaction layered on top; the cost of listing; lifecycle rules and storage tiers; access through fsspec or obstore.

Trade-offs
: Cheap, durable and close to limitless, with no rename, no partial update and no transaction across objects; latency, not bandwidth, limits small reads.

Geoscience
: E-OBS and ERA5-Land files in a bucket, read one window by range request.

ML
: Training data streamed from buckets; checkpoints written as many objects.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: S3, Azure Blob and Google Cloud Storage through fsspec or obstore; DuckDB httpfs reading objects directly; geocatalog staging and geocloud download and sync.

Data structures
: [19 · Chunked formats](#course-data-structures-ch19)

Algorithms
: [24 · Parallel and streaming](#course-algorithms-ch24)

Transitions
: all five

Across scales
: Bucket, prefix, object, byte range: a hierarchy of storage scales, with a latency paid per request at every one.
:::

:::{caution} Pitfall
Millions of tiny objects; renaming by copy-then-delete; listing a whole bucket to find one product; assuming a write of several objects is atomic.
:::

::::{exercise} Build
:label: course-databases-build-20
:nonumber:
Upload a year of E-OBS to a bucket and read one window of Andalucía by range request.
::::

::::{solution} course-databases-build-20
:class: dropdown
Object storage and range requests over E-OBS files.

```python
# Shapes: one NetCDF per year; one window over Andalucía

# upload, then read one window by HTTP range requests   [bytes]
s3.upload_file("tx_ens_mean_2022.nc", "climate-grids", "eobs/tx/2022.nc")
with rasterio.open("/vsis3/climate-grids/eobs/tx/2022.tif") as src:
    window = rasterio.windows.from_bounds(-7.5, 36.0, -1.6, 38.7, src.transform)
    andalucia = src.read(window=window)

# bytes read against the whole file   [–]
fraction = (
    andalucia.nbytes
    / s3.head_object(Bucket="climate-grids", Key="eobs/tx/2022.tif")["ContentLength"]
)
```
::::

(course-databases-ch21)=
### 21 · Array stores: Zarr, virtual references and Icechunk

**Core** · arrays as a database: commits, branches, time travel · stages 3 · Grids

A Zarr store is a datacube cut into chunks, one object per chunk, with a little metadata saying how they fit. Icechunk adds a ledger: each change to the cube is a commit, readers see a whole version or nothing, and old versions stay readable.

Builds on
: [17 · Transactions and concurrency](#course-databases-ch17); [20 · Object storage: buckets, keys and range requests](#course-databases-ch20)

Concepts
: Zarr stores and their metadata (Zarr v3, consolidated metadata); why writes to plain Zarr on object storage are not transactional; virtual references (Kerchunk, VirtualiZarr) that index existing NetCDF, HDF5 or GRIB files as one store without copying; Icechunk repositories: sessions, commits, branches, tags, time travel and conflict detection between writers; manifests, snapshot expiry and garbage collection.

Trade-offs
: Plain Zarr is simple, and readers can catch an update half written; Icechunk adds atomic commits and history for a manifest layer; virtual references avoid copying and tie you to the original files' layout and location.

Geoscience
: ERA5-Land Tmax in an Icechunk repository, one commit per monthly update.

ML
: Versioned training cubes; data loaders that pin a snapshot id for reproducibility.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: xarray with Zarr; Icechunk; VirtualiZarr and Kerchunk, named only.

Data structures
: [19 · Chunked formats](#course-data-structures-ch19); [3 · Arrays](#course-data-structures-ch3); [4 · Labelled arrays](#course-data-structures-ch4)

Algorithms
: [24 · Parallel and streaming](#course-algorithms-ch24)

Transitions
: grid, map

Across scales
: Chunks are the unit of reading and of change; pyramid levels can live as separate arrays in one repository.
:::

:::{caution} Pitfall
Two writers on plain Zarr with no coordination; chunk shapes that fight the access pattern (data-structures chapter 19); virtual references to files that later move; snapshots never expired.
:::

::::{exercise} Build
:label: course-databases-build-21
:nonumber:
Commit monthly ERA5-Land updates to Icechunk and read the cube as it was before a reprocessing.
::::

::::{solution} course-databases-build-21
:class: dropdown
An Icechunk repository of ERA5-Land Tmax.

```python
# Shapes: ERA5-Land Tmax (time, lat, lon), one commit per month

# commit each monthly update as a snapshot
repo = icechunk.Repository.open(icechunk.s3_storage(bucket="climate", prefix="era5l"))
session = repo.writable_session("main")
monthly.to_zarr(session.store, append_dim="time")
snapshot_id = session.commit("ERA5-Land 2026-06")

# the cube as it was before a reprocessing commit
before = xr.open_zarr(repo.readonly_session(snapshot_id=old_snapshot).store)
```
::::

(course-databases-pw-v4)=
::::::{dropdown} The plume watch · Versioned arrays

*An array is named by a snapshot, not a path* · plume-watch stages: Ingest, Detect

A library that lends out a book and later swaps its pages has broken every citation to it. Array stores on object storage do this by default: write to the same Zarr path and yesterday's run now points at today's pixels. Versioned array stores add commits, so a path plus a snapshot ID names bytes that never change.

**Concepts**

- **Commits and snapshots.** Icechunk turns a Zarr store into a repository: writes happen in a session and become visible together at `commit`, which returns a snapshot ID. Reading at that ID gives the same bytes forever; branches and tags are names that point at snapshots.
- **Atomic per unit of work.** Commit once per scene. A scene that fails before its commit leaves nothing half-written, and every downstream record can name exactly one snapshot.
- **Virtual references.** VirtualiZarr writes chunk references ("bytes 4,096–8,191 of this NetCDF") instead of copying the data. Cheap for large provider archives, but the snapshot then versions the *references*, not the bytes.
- **Materialise what you act on.** If a provider reprocesses a file in place, a virtual chunk silently points at new bytes. Evidence behind a notification (ΔX, p, masks) is written as real chunks; source radiance can stay virtual, with Icechunk's modification check turned on so a changed file fails loudly.
- **Snapshot IDs cross task boundaries, paths do not.** Steps hand each other snapshot IDs, so a later step reads exactly what an earlier one wrote, even if another run has committed since.

**Trade-offs**

| Array versioning | Gains | Costs |
| --- | --- | --- |
| Icechunk commits | chunk-level, atomic, Zarr-native | one more library; snapshots to expire |
| new path per version (`.../v3/`, content-hashed paths) | no tool | full copies; no atomicity across arrays |
| DVC over a Zarr store | ties data to git commits | hashes thousands of chunk files; slow |
| lakeFS over the bucket | any format, branches | a service to run; file-level, not chunk-level |

**Example**

```python
# not pinned (icechunk, virtualizarr)
def load_scene(l1b_repo, item) -> str:
    session = l1b_repo.writable_session("main")
    # references only: no pixel bytes copied
    vds = open_virtual_dataset(item.assets["radiance"], parser=HDFParser())
    vds.vz.to_icechunk(session.store, group=item.id)
    # atomic: readers see the whole scene or nothing
    return session.commit(f"L1B {item.id}")


def write_evidence(products_repo, scene_id, arrays: dict) -> str:
    session = products_repo.writable_session("main")
    # ΔX, p, labels as real chunks: evidence must not change under us
    # {name: (H, W)} → one group per scene
    xr.Dataset(arrays).to_zarr(session.store, group=scene_id, mode="w")
    return session.commit(f"evidence {scene_id}")
```

:::{caution} Pitfall
Committing once per day instead of once per scene. One failed scene then forces a choice between losing the day's other scenes and committing a partial day, and every record from that day points at a snapshot that mixes good and bad scenes.
:::

::::{exercise} Plume watch
:label: course-databases-pw-v4-ex
:nonumber:
The products repository grows by about 2,000 commits a month. What does keeping all of them cost, which ones must never be expired, and how would you find them?
::::

::::{solution} course-databases-pw-v4-ex
:class: dropdown
Each snapshot keeps the chunks it references alive, so storage grows with every rewritten array, and listing history slows. Snapshots that any record points at (a product row, a notification's evidence) must never be expired; the records database knows them all, because every product stores its snapshot ID. Expire the rest on a schedule: a query over the records gives the keep-list, and Icechunk's expiry and garbage collection remove the others.
::::

::::::

(course-databases-ch22)=
### 22 · Lakehouse: columnar tables on object storage

**Core** · Parquet and GeoParquet, table formats, metadata plus files · stages 2 · Records

Put the data in cheap cloud buckets as well-organised files, keep a small record of which files make up the table right now, and query it with whatever engine you like. That is a lakehouse.

Builds on
: [14 · Storage engines: pages, rows, columns and logs](#course-databases-ch14); [16 · Partitioning and physical layout](#course-databases-ch16); [20 · Object storage: buckets, keys and range requests](#course-databases-ch20)

Concepts
: Parquet and GeoParquet as storage; table formats (Iceberg, Delta) as the metadata layer with snapshots and schema evolution, named only; engines over object storage (chapter 20); metadata in a database and bulk data in files; Icechunk as the array counterpart (chapter 21); reading remote files by HTTP range requests.

Trade-offs
: Files plus a catalogue scale cheaply and stay open to many engines; small updates and many concurrent writers are harder than in a server database.

Geoscience
: The observation table as partitioned GeoParquet (or Iceberg) on object storage, queried in place.

ML
: Training data lakes read by many jobs; feature tables as Parquet.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: DuckDB with httpfs and spatial; GeoParquet through GeoPandas; Iceberg and Delta, named only.

Data structures
: [19 · Chunked formats](#course-data-structures-ch19); [20 · Distributed arrays](#course-data-structures-ch20)

Algorithms
: [24 · Parallel and streaming](#course-algorithms-ch24)

Transitions
: derive

Across scales
: Metadata is the coarse layer an engine reads first; files are read only when it cannot rule them out.
:::

:::{caution} Pitfall
Too many small files; listing millions of objects to plan one query; one table written by two engines with different format versions.
:::

::::{exercise} Build
:label: course-databases-build-22
:nonumber:
Move observations to partitioned GeoParquet on object storage and query them in place with DuckDB.
::::

::::{solution} course-databases-build-22
:class: dropdown
A lakehouse table queried in place.

```python
# Shapes: N_o rows on object storage

# observations as partitioned GeoParquet in a bucket, queried in place
duckdb.sql("""
COPY (SELECT o.*, s.geom FROM tmax o JOIN stations s USING (station_id))
TO 's3://climate-obs/tmax' (FORMAT parquet, PARTITION_BY (decade))""")
summer_2022 = duckdb.sql("""
    SELECT station_id, max(tmax) FROM read_parquet('s3://climate-obs/tmax/*/*.parquet')
    WHERE date BETWEEN '2022-06-01' AND '2022-08-31' GROUP BY 1
""").df()
```
::::

(course-databases-ch23)=
### 23 · Catalogues and discovery

**Core** · STAC, source and product catalogues, search · stages 3 · Grids, 6 · Served

A library catalogue tells you a book exists, where it is and what it is about, before you fetch it. Data catalogues do the same for granules and products, so searches run on metadata, not on data.

Builds on
: [7 · Moving objects: trajectories, swaths and footprints](#course-databases-ch7); [22 · Lakehouse: columnar tables on object storage](#course-databases-ch22)

Concepts
: STAC items, collections and catalogues; static catalogues versus search APIs; searching across source APIs beyond STAC (CMR, earthaccess, Earth Engine, CMEMS, CDS), as geocatalog's sources do; a working catalogue built once and queried fast (geocatalog: GeoParquet sorted by start time and Hilbert key) versus a published product catalogue; metadata standards (CF, ISO 19115), named only; one product record with three encodings (STAC item, SQL row, Parquet row); links for discovery, access and lineage; catalogues kept in PostgreSQL (pgstac, written through its functions) or GeoParquet (stac-geoparquet); licences, DOIs and access rules recorded in the catalogue beside each product (serving them is chapter 25).

Trade-offs
: A static catalogue is free to host and hard to search; an API searches well and must be run; keep the catalogue small and leave the assets where they are.

Geoscience
: A STAC catalogue of the station dataset and the gridded products, so one search finds both.

ML
: Dataset cards and catalogues for finding training data.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: STAC clients, named only; STAC as GeoParquet queried by DuckDB; PostgreSQL for a searchable catalogue.

Data structures
: [4 · Labelled arrays](#course-data-structures-ch4); [0 · Geoscience data](#course-data-structures-ch0); [15 · Spatial trees](#course-data-structures-ch15)

Algorithms
: [3 · Strings and hashing](#course-algorithms-ch3)

Transitions
: all five

Across scales
: Collections, items and assets are three levels of a catalogue.
:::

:::{caution} Pitfall
Asset links that rot; products with no link back to their inputs; searching data that should be searched by metadata.
:::

::::{exercise} Build
:label: course-databases-build-23
:nonumber:
Publish the station dataset and the grids as STAC collections and find both with one search.
::::

::::{solution} course-databases-build-23
:class: dropdown
STAC collections for stations and grids.

```python
# Shapes: two collections: stations, grids

# STAC collections for the station dataset and the gridded products
stations_col = pystac.Collection(
    id="es-tmax-stations",
    description="Daily Tmax, Spanish stations",
    extent=spain_extent,
    license="other",
)
grids_col = pystac.Collection(
    id="es-tmax-grids",
    description="E-OBS and ERA5-Land Tmax",
    extent=spain_extent,
    license="other",
)

# one search finds both   [–]
found = (
    Client.open(catalogue_url)
    .search(bbox=[-9.5, 36.0, 3.3, 43.8], datetime="2022-07-01/2022-07-31")
    .item_collection()
)
```
::::

(course-databases-ch24)=
### 24 · Distributed and cloud-native databases

*Elective* · replication, sharding, consistency, query engines · stages 6 · Served

When one librarian cannot keep up, you hire more and give each a section (sharding) or a copy of the whole library (replication). Then they have to agree on what the books say.

Builds on
: [17 · Transactions and concurrency](#course-databases-ch17); [22 · Lakehouse: columnar tables on object storage](#course-databases-ch22)

Concepts
: primary–replica and multi-primary replication; sharding by hash, range or region; strong and eventual consistency; distributed query engines over object storage; serverless query services; streaming ingestion through message logs; caches and read replicas. Engines named only: Trino, Spark, BigQuery, Athena.

Trade-offs
: Distribution buys capacity and availability with complexity; most geoscience teams need a read replica and a lakehouse long before a distributed database.

Geoscience
: A read replica behind the heat-alert dashboard, so a summer of traffic does not slow ingestion.

ML
: Online feature stores need low-latency replicas; offline feature stores are lakehouses.

:::{dropdown} Toolbox, the other courses, transitions and scales
Toolbox
: PostgreSQL replicas; DuckDB on one machine for most analytics; distributed engines named only.

Data structures
: [20 · Distributed arrays](#course-data-structures-ch20); [12 · Hash tables](#course-data-structures-ch12)

Algorithms
: [24 · Parallel and streaming](#course-algorithms-ch24)

Transitions
: all five

Across scales
: Shards and replicas are the coarsest layer of the physical hierarchy.
:::

:::{caution} Pitfall
Distributing before measuring; eventual consistency where alerts need the latest value; hash sharding that breaks range queries.
:::

::::{exercise} Build
:label: course-databases-build-24
:nonumber:
Add a read replica for the dashboard and show ingestion latency unchanged under load.
::::

::::{solution} course-databases-build-24
:class: dropdown
A read replica for the dashboard.

```python
# Shapes: one primary, one replica

# reads to the replica, writes to the primary   [–]
primary = psycopg.connect(primary_dsn)
replica = psycopg.connect(replica_dsn)


def dashboard_query(province):
    with replica.cursor() as cur:
        cur.execute("SELECT * FROM heatwave_today WHERE province = %s", (province,))
        return cur.fetchall()


# replication lag, the price of the split   [s]
lag_s = replica.execute("SELECT now() - pg_last_xact_replay_timestamp()").fetchone()[0]
```
::::

(course-databases-ch25)=
### 25 · Hand-off to serving: query targets and write sinks

*Elective* · what the database owes Geo-Apps & Serving · stages 6 · Served

A web app needs two things from the database: fast answers to the questions people ask on a map, and a safe place to write what people decide. This chapter builds those; serving them is the next course.

Builds on
: [20 · Object storage: buckets, keys and range requests](#course-databases-ch20); [23 · Catalogues and discovery](#course-databases-ch23)

Concepts
: views and materialised views shaped for the app's queries; tables for decisions and an append-only audit log; version columns for optimistic locking; row-level security as a backstop; what moves to Geo-Apps & Serving (HTTP, tiles, APIs, identity, licences).

Trade-offs
: Shaping the schema for the app makes it fast and couples the two; a generic schema stays clean and makes the app do more work.

Geoscience
: For the heat archive: a materialised view of return levels by station and province for maps, and tables for a planner's annotations with an audit log. Tiles, the API, identity and licences are taught in Geo-Apps & Serving.

ML
: Model predictions served as tiles over a map are how most users meet a model.

:::{dropdown} Toolbox, the other courses and scales
Toolbox
: PostgreSQL views, DuckDB.

Data structures
: [18 · Multiscale structures](#course-data-structures-ch18)

Algorithms
: [2 · Scale and resolution](#course-algorithms-ch2)

Across scales
: Materialised views keep app queries fast as the archive grows; refresh them on update.
:::

:::{caution} Pitfall
An app writing straight into analysis tables; no audit log; no version column, so concurrent edits overwrite each other.
:::

::::{exercise} Build
:label: course-databases-build-25
:nonumber:
Create the views the app will query and the tables it will write to, with version columns and an audit log, and hand them to Geo-Apps & Serving.
::::

::::{solution} course-databases-build-25
:class: dropdown
What the database hands to Geo-Apps & Serving: views to read, tables to write, an audit log.

```python
# Shapes: views for reads; tables for writes

# a materialised view shaped for the map: one row per station, ready to draw   [°C]
postgres.execute("""
CREATE MATERIALIZED VIEW station_return_levels AS
SELECT s.station_id, s.geom, s.province, r.z50_now, r.z50_plus1c, r.z50_sd
FROM stations s JOIN return_levels r USING (station_id)""")

# where people write: annotations with a version column, and an audit log
postgres.execute("""
CREATE TABLE annotation (id UUID PRIMARY KEY, station_id TEXT, note TEXT,
                         author TEXT, version INT NOT NULL DEFAULT 1);
CREATE TABLE audit (at TIMESTAMPTZ, author TEXT, action TEXT, row_id UUID,
                    before JSONB, after JSONB)""")
```
::::

(course-databases-pw-o1)=
::::::{dropdown} The plume watch · Why a data layer

*One package writes; everything else calls it* · plume-watch stages: all stages

A hospital keeps one pharmacy: wards ask it for drugs, and nobody keeps a private cupboard. When every pipeline and notebook keeps its own SQL, the database has as many pharmacies as files, and a schema change is a search through all of them. A data layer is the single pharmacy.

**Concepts**

- **One writer.** Exactly one package issues `INSERT`, `UPDATE` and `DELETE`. Pipelines and apps call its functions. The database enforces it too: only the data layer's roles have write grants.
- **The data layer owns three things:** the table definitions (models), how they change (migrations), and the operations on them (query functions).
- **Named operations.** `upsert_candidate(conn, ...)`, `scenes_done(conn, recipe_id, ids)`, `promote(conn, model, hash)`: each has a docstring, a test and one implementation. A reviewer reads names, not SQL.
- **Callers own transactions.** A function takes a connection; the caller decides what commits together, so one scene's rows commit or roll back as a unit.

**Trade-offs**

| Approach | Gains | Costs |
| --- | --- | --- |
| SQL strings where needed | nothing to build | duplication; rules re-implemented; refactors by grep |
| a data layer of query functions | one place to change, test and review | a package to maintain; callers wait for new functions |
| an HTTP API as the only writer | language-neutral; access in one place | latency; bulk pipeline writes get awkward |
| a data layer behind the API | both | two layers; worth it once several apps exist |

**Example**

Before and after, for the Detect stage writing one candidate:

```python
# Today: in the pipeline
conn.execute(
    text("""
    INSERT INTO obs.candidate (retrieval_id, model_version_id, component, score, outline)
    VALUES (:r, :m, :k, :s, ST_GeomFromText(:o, 4326))
    ON CONFLICT (retrieval_id, model_version_id, component)
    DO UPDATE SET score = EXCLUDED.score, outline = EXCLUDED.outline
"""),
    dict(r=retrieval_id, m=detector_id, k=k, s=score, o=outline.wkt),
)

# After: the pipeline names the operation; the data layer owns the SQL
from watchdb import queries as db

db.monitoring.upsert_candidate(
    conn,
    retrieval_id=retrieval_id,
    model_version_id=detector_id,
    component=k,
    score=score,
    outline=outline,
    origin=origin,
)
```

:::{caution} Pitfall
A data layer that every app imports but that also exposes `execute(sql)` is a pharmacy with an open back door. If callers need raw SQL, the missing function is the bug; add it to the layer.
:::

::::{exercise} Plume watch
:label: course-databases-pw-o1-ex
:nonumber:
List the write operations the plume watch needs for the Ingest, Detect and Review stages, as function names with their natural key. Which ones must run in the same transaction?
::::

::::{solution} course-databases-pw-o1-ex
:class: dropdown
| Function | Natural key |
| --- | --- |
| `upsert_snapshot` | (repo, snapshot\_id) |
| `upsert_product` | (catalog, collection, item\_id) |
| `add_run_io` | (run\_id, product\_id, role) |
| `upsert_scene` | (sensor, granule\_id) |
| `upsert_retrieval` | (scene\_id, model\_version\_id) |
| `upsert_candidate` | (retrieval\_id, model\_version\_id, component) |
| `open_run`, `close_run` | the run's id |
| `save_label` | (candidate\_id, reviewer), with a version check |

Everything for one scene, from `upsert_snapshot` to `close_run(..., 'succeeded')`, runs in one transaction, so a failed scene leaves no rows and is picked up again. `save_label` is its own transaction, opened by the review app.
::::

::::::

(course-databases-paths)=
## Connections and paths

The table lists what each chapter builds on; nothing depends on a later chapter, so reading in order always works. The first route is the standard course; the others serve particular readers, one of them following the GeoStack storage series.

Standard databases, geoscience tinge
: The core chapters in order. [0](#course-databases-ch0) → [1](#course-databases-ch1) → [2](#course-databases-ch2) → [3](#course-databases-ch3) → [4](#course-databases-ch4) → [5](#course-databases-ch5) → [6](#course-databases-ch6) → [7](#course-databases-ch7) → [8](#course-databases-ch8) → [9](#course-databases-ch9) → [11](#course-databases-ch11) → [12](#course-databases-ch12) → [14](#course-databases-ch14) → [15](#course-databases-ch15) → [17](#course-databases-ch17) → [18](#course-databases-ch18) → [20](#course-databases-ch20) → [21](#course-databases-ch21) → [22](#course-databases-ch22) → [23](#course-databases-ch23)

Analyst with pandas and DuckDB
: From files to fast analytical answers, no server needed. [0](#course-databases-ch0) → [1](#course-databases-ch1) → [2](#course-databases-ch2) → [3](#course-databases-ch3) → [4](#course-databases-ch4) → [9](#course-databases-ch9) → [12](#course-databases-ch12) → [13](#course-databases-ch13) → [14](#course-databases-ch14) → [16](#course-databases-ch16) → [22](#course-databases-ch22)

Data engineer
: Ingestion, correctness and storage for a shared product system. [0](#course-databases-ch0) → [1](#course-databases-ch1) → [2](#course-databases-ch2) → [8](#course-databases-ch8) → [11](#course-databases-ch11) → [15](#course-databases-ch15) → [17](#course-databases-ch17) → [18](#course-databases-ch18) → [19](#course-databases-ch19) → [20](#course-databases-ch20) → [21](#course-databases-ch21) → [22](#course-databases-ch22) → [23](#course-databases-ch23)

Storage containers
: The GeoStack storage series as a route: bucket, arrays, tables, catalogue. [14](#course-databases-ch14) → [17](#course-databases-ch17) → [18](#course-databases-ch18) → [20](#course-databases-ch20) → [21](#course-databases-ch21) → [22](#course-databases-ch22) → [23](#course-databases-ch23)

Platform and scale
: Serving many users and many jobs. [14](#course-databases-ch14) → [15](#course-databases-ch15) → [16](#course-databases-ch16) → [17](#course-databases-ch17) → [20](#course-databases-ch20) → [22](#course-databases-ch22) → [24](#course-databases-ch24)

:::{table} What each chapter builds on and what builds on it.
:label: tbl-course-databases-dependencies
| Chapter | Builds on | Feeds |
| --- | --- | --- |
| [0 · Why databases: from files to shared, changing data](#course-databases-ch0) | — | 1 |
| [1 · Tables and the core operations: SQL and pandas side by side](#course-databases-ch1) | 0 | 2, 11, 13, 14, 17 |
| [2 · Schema design: keys, normalisation and star schemas](#course-databases-ch2) | 1 | 3, 4, 5, 8, 9, 10, 19 |
| [3 · Snapshots: reference data](#course-databases-ch3) | 2 | 7, 9, 12 |
| [4 · Fixed sites, changing values: time series](#course-databases-ch4) | 2 | 6, 7 |
| [5 · Fields over time: datacubes and arrays behind queries](#course-databases-ch5) | 2 | 6 |
| [6 · Model runs and states: forecasts, ensembles, analyses and matchups](#course-databases-ch6) | 4, 5 | — |
| [7 · Moving objects: trajectories, swaths and footprints](#course-databases-ch7) | 3, 4 | 8, 23 |
| [8 · Events and detections: marked events and lineage](#course-databases-ch8) | 2, 7 | 18 |
| [9 · Hierarchies: roll-up, drill-down and multiscale keys](#course-databases-ch9) | 2, 3 | — |
| [10 · Networks: rivers, pipelines and ownership](#course-databases-ch10) | 2 | — |
| [11 · Query processing: algebra, joins and plans](#course-databases-ch11) | 1 | 12, 13 |
| [12 · Spatial and spatiotemporal queries](#course-databases-ch12) | 3, 11 | — |
| [13 · Analytical queries: windows, cubes and materialised views](#course-databases-ch13) | 1, 11 | — |
| [14 · Storage engines: pages, rows, columns and logs](#course-databases-ch14) | 1 | 15, 16, 17, 20, 22 |
| [15 · Indexes in practice](#course-databases-ch15) | 14 | 16 |
| [16 · Partitioning and physical layout](#course-databases-ch16) | 14, 15 | 22 |
| [17 · Transactions and concurrency](#course-databases-ch17) | 1, 14 | 18, 21, 24 |
| [18 · Versioning, time travel and lineage](#course-databases-ch18) | 8, 17 | — |
| [19 · Data quality, constraints and schema evolution](#course-databases-ch19) | 2 | — |
| [20 · Object storage: buckets, keys and range requests](#course-databases-ch20) | 14 | 21, 22, 25 |
| [21 · Array stores: Zarr, virtual references and Icechunk](#course-databases-ch21) | 17, 20 | — |
| [22 · Lakehouse: columnar tables on object storage](#course-databases-ch22) | 14, 16, 20 | 23, 24 |
| [23 · Catalogues and discovery](#course-databases-ch23) | 7, 22 | 25 |
| [24 · Distributed and cloud-native databases](#course-databases-ch24) | 17, 22 | — |
| [25 · Hand-off to serving: query targets and write sinks](#course-databases-ch25) | 20, 23 | — |
:::

(course-databases-boundary)=
## Where data structures stop and databases start

Data structures: how one program lays out data and what each operation costs. Databases: how many users and jobs ask questions of data that keeps changing, and how the answer stays correct and findable. The one deliberate overlap is the B-tree, taught as a tree there and as an index on disk pages here; chunked formats are the other seam, with their layout there and their containers here.

:::{table} Where data structures stop and databases start.
:label: tbl-course-databases-boundary
| Topic | Data structures (built) | Databases (this course) |
| --- | --- | --- |
| **Tables** | struct of arrays and event tables in one program (ch. 1, 17) | relations, keys, schemas and SQL (ch. 1, 2) |
| **Indexes** | hash tables, search trees and spatial trees, and what each operation costs (ch. 12, 13, 15) | indexes on disk pages, under writes, chosen by a planner (ch. 15) |
| **Files and stores** | chunked array formats and their layout: HDF5, NetCDF, Zarr, COG (ch. 19) | the containers they live in and their guarantees: object storage, Zarr stores, Icechunk commits and versions, Parquet tables (ch. 14, 20, 21, 22) |
| **Arrays** | arrays in memory and on disk (ch. 3 to 7) | arrays as queryable datacubes, joined to tables (ch. 5) |
| **Time** | time indexes, intervals and event tables (ch. 17) | time-series stores, retention, valid and transaction time (ch. 4, 18) |
| **Hierarchy** | pyramids and global grids (ch. 18, 10) | roll-ups and materialised aggregates (ch. 9, 13) |
| **Graphs** | adjacency and union-find (ch. 16) | recursive queries and graph stores (ch. 10) |
| **Geometry** | layouts in memory and validity (ch. 8) | spatial predicates and spatial joins (ch. 12) |
| **Metadata** | attributes and CRS on an array (ch. 4) | catalogues, search and lineage: STAC, the working and product catalogues (ch. 23) |
| **Change** | immutable arrays and pytrees (ch. 1) | transactions, MVCC and versioning, for tables and arrays (ch. 17, 18, 21) |
| **Distribution** | sharded arrays across devices for computing (ch. 20) | sharding and replication of stored data for many clients (ch. 24) |
:::

(course-databases-capstone)=
## Capstone: a Spanish heat archive you can trust

Your {term}`capstone` is this course's row in the [land-extremes campaign](#campaign-land-extremes): six pieces, one per phase, from the station archive to return-level change per degree, each built on the phase before. The project below is where the row ends up. The course also has a row in the methane {term}`campaign`(#campaign-methane) and the [ocean-surface campaign](#campaign-ocean-surface).

::::{exercise} a Spanish heat archive you can trust
:label: course-databases-capstone-project
:nonumber:
Build the database behind seventy years of Spanish daily maximum temperature, from station metadata to served return levels, and show that a report made last year can be reproduced exactly after this year's corrections. It is this course's cell in the [capstone bank](#course-capstone-bank) (card lnd.tx.extremes).

- **Stations.** The observation star schema (2), stations that moved as sites valid over time (3, 7), the neighbour graph (10), spatial joins to grids (12).
- **Records.** Daily Tmax keyed by (station, date) (4), partitioned and indexed (14–16, 22), loaded concurrently and idempotently (17), constrained and flagged (19).
- **Grids.** E-OBS and ERA5-Land extracted at stations (5), committed by update in Icechunk (20, 21), catalogued beside the stations (23).
- **Events and return levels.** Heatwave events with their definition (8), roll-ups to province and comunidad (9, 13), corrections as bitemporal history (18).
- **Served.** Return-level maps as tiles and station series behind OGC API EDR, each with a licence and DOI (25).

Deliverable: the database, its schema diagram, the plans and timings of five questions, and last year's report reproduced from the bitemporal history. Data: AEMET OpenData, ECA&D and E-OBS, ERA5-Land.
::::

(course-databases-further-reading)=
## Further reading in GeoStack

- **The storage series:** [Storage formats](#bg-storage-formats), [Databases and Catalogs](#bg-databases-catalogs) (measured indexes, row and column stores, STAC and pgstac) and [Versions and identity](#bg-versions-identity).
- **Designs:** the [GeoStack product catalog](../design/product_catalog.md) and [Level 2 collections](../design/l2_collections.md).
- **The docs:** the [data-engineering lens](#lens-data-engineering) of the GeoStack site.
- **The whole set:** [Maths for Earth Scientists](#course-maths), [geospatial foundations](#course-geospatial), [operators](#course-operators), [numerical methods](#course-numerical-methods), [mathematical modelling](#course-modelling), [scientific ML](#course-scientific-ml), [data structures](#course-data-structures), [algorithms](#course-algorithms), **databases**, [orchestration](#course-orchestration), [engineering](#course-engineering), [visualisation & communication](#course-visualisation) and [geo-apps & serving](#course-geo-apps); all of them on the [course overview](#course-hub).

:::{admonition} Sources and status
:class: dropdown
From the artifact "Databases for geoscience: how many people and jobs ask questions of data that keeps changing, and get the right answer", draft of 5 December 2026, converted on 8 December 2026.
Every section, chapter, table and sketch of the artifact is here, in the artifact's order; the chapter cards' fields keep their wording.
Changed in conversion: the stage track and chapter chips became text and cross-references; the running-example scene became an SVG file with its own light and dark colours, its maths labels set as SVG text; "How to read a chapter card" describes this page's layout; the build steps became exercises and their sketches folded solutions.
Left out: the artifact's notes on how it changed from its draft (its changes section and each chapter's line on the draft), which record its editing, not the course.
Not linked, because their pages are not on this site yet: nothing.
The sketches' library calls are unchecked against any version and nothing in them was run, as the artifact says.
The plume-watch dropdowns come from the concept docs of 9–11 December 2026, folded in on 11 December 2026 ([](#am-group-h)): Relational records (`VPqGGPbUN6eUsVTizK13Mc`), chapters 1–5 and 8; ORMs and the data layer (`JCBngkqHfm8px9ztrPNDPY`), chapters 1–6 and 8; Versioning, provenance and observability (`NZoeEKq2HWV8Q2t8TPxnVm`), chapter 4. Each chapter of a doc became one dropdown, with its concepts, trade-offs, example, pitfall and exercise in the doc's wording; its "builds on" line and the doc's introduction, tools list and capstone were left out, and its references to other chapters became links to the dropdowns they now live in.
:::

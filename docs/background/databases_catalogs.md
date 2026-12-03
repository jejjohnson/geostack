---
title: "Which of 100 000 scenes cover my site in June?"
subtitle: "GeoStack · background · question → rows"
short_title: "Databases and catalogs"
description: "Pictures first. A catalog answers “which files do I need?” before any pixel is read. This page covers what sits under one: tables, indexes, row and column storage, transactions, where a database lives, and what STAC and pgstac add. One question runs through all of it, with measured times."
label: "bg-databases-catalogs"
date: "2026-11-12"
---

+++ {"part": "abstract"}

Pictures first. A catalog answers “which files do I need?” before any pixel is read. This page covers what sits under one: tables, indexes, row and column storage, transactions, where a database lives, and what STAC and pgstac add. One question runs through all of it, with measured times.

+++

:::{important} TL;DR: A table, an index, and a promise about writes
- **A catalog is a table:** one row per scene, typed columns, a unique id, and a column pointing at the data.
- **An index** is a sorted or grouped copy of a column that lets a query skip most rows: a B-tree for time and ids, a spatial tree for footprints.
- **Row stores** (PostgreSQL, SQLite) are built for finding and changing single rows. **Column stores** (Parquet, DuckDB) are built for reading a few columns of many rows.
- **A transaction** makes several changes succeed or fail together. An **upsert** makes a write safe to repeat.
- **A database can be** a server, a library inside your program, or just a file. The SQL is nearly the same; who may write is not.
- **STAC** is a shared vocabulary for catalog rows; **pgstac** stores STAC in PostgreSQL. The test: the June query drops from 6.7 ms to 0.16 ms with one index.
:::

(bg-databases-catalogs-the-running-example)=
## The running example

:::{admonition} Running example: **A catalog of 100 000 Sentinel-2 scenes over Iberia**
:class: seealso
The B12 band from the other background pages is one asset of one scene. Here it is one row among many. The catalog is synthetic: footprints of about 110 km placed at random over Iberia, acquisition times spread over 2023 to 2026. The question: which scenes cover the site (0.40° W, 39.45° N) in June 2026?

| Quantity | Value | Source |
|---|---|---|
| Rows | 100 000 | synthetic |
| Rows in June 2026 | 2 120 | measured |
| Rows covering the site, any date | 1 178 | measured |
| Rows that match both (the answer) | 23 | measured |
| Same table as SQLite / as Parquet (zstd) | 24.1 MB / 5.18 MB | measured |
| Parquet row groups | 10 of 10 000 rows, sorted by time | as written |
:::

(bg-databases-catalogs-table)=
## A table

:::{figure} ../images/background/databases_catalogs/fig01.svg
:label: fig-bg-databases-catalogs-1
:alt: A table of scenes with columns id, datetime, bbox, cloud and href; one row per scene; the highlighted row is a June scene over the site.

A catalog is a table: one row per scene, a few typed columns, and a column that says where the data lives. The page's table has 100 000 such rows.
:::

A **schema** is the list of columns and their types. A **primary key** is a column whose value is unique per row; it is how a product record, a STAC item and a file on disk all refer to the same scene. Nothing else on this page works without one.

```text
-- the catalog
CREATE TABLE scenes (
    id        TEXT PRIMARY KEY,
    datetime  TIMESTAMP NOT NULL,
    geometry  GEOMETRY(Polygon, 4326) NOT NULL,   -- PostGIS type
    cloud     REAL,
    href      TEXT NOT NULL
);
CREATE INDEX scenes_time ON scenes (datetime);              -- B-tree
CREATE INDEX scenes_geom ON scenes USING GIST (geometry);   -- spatial

-- scenes over the site in June 2026
SELECT id, href FROM scenes
WHERE datetime >= '2026-06-01' AND datetime < '2026-07-01'
  AND ST_Intersects(geometry, ST_SetSRID(ST_Point(-0.40, 39.45), 4326));
```

(bg-databases-catalogs-index)=
## Indexes: how a query skips rows

:::{figure} ../images/background/databases_catalogs/fig02.svg
:label: fig-bg-databases-catalogs-2
:alt: A full scan checks every row; a B-tree index on datetime finds the start of June in about 17 halving steps and reads only the June rows.

An index is a second, sorted copy of one column with pointers back to the rows. It makes reads on that column fast and every write a little slower, since the index must be updated too.
:::

:::{figure} ../images/background/databases_catalogs/fig03.svg
:label: fig-bg-databases-catalogs-3
:alt: A spatial index groups scene bounding boxes into larger boxes; a point query skips every group that cannot contain the point.

A B-tree sorts along one line, and a map has two. Spatial indexes (R-tree in SQLite, GiST in PostGIS) group nearby footprints into boxes, and boxes into bigger boxes, so a query discards whole regions at once. The index works on bounding boxes; the exact geometry test runs on the few rows that survive.
:::

:::{figure} ../images/background/databases_catalogs/fig04.svg
:label: fig-bg-databases-catalogs-4
:alt: Measured query times over 100 000 rows: 9.06 ms scanning in SQLite down to 0.28 ms with a B-tree on datetime.

“Scenes over the site in June 2026” (23 hits) on 100 000 rows, best of five, one laptop-class core. PostgreSQL + PostGIS was not available in the sandbox and is not measured.
:::

The time index wins here because June is the more selective filter (2 120 rows against 1 178). The database's **query planner** makes that choice for you when both indexes exist. At 100 000 rows every method answers in milliseconds; the gap grows with the table, since a scan grows with the row count and an index lookup with its logarithm.

:::{tip} When to add an index
- **Columns you filter or join on**: time, geometry, ids, a collection name.
- **Tables that are read far more than written**: a catalog is exactly that.

*Skip indexes on columns you only ever display, and on small tables: below a few thousand rows a scan is as fast.*
:::

(bg-databases-catalogs-rowcol)=
## Row stores and column stores

:::{figure} ../images/background/databases_catalogs/fig05.svg
:label: fig-bg-databases-catalogs-5
:alt: The same table laid out on disk by rows and by columns; averaging one column reads everything in the row store and one stripe in the column store.

Same 100 000 rows, measured: mean cloud cover by month takes 30 ms in SQLite (rows) and 4.1 ms in DuckDB over Parquet (columns); the files are 24 MB and 5.2 MB. Fetching one scene by id takes 4 µs in the row store.
:::

The two layouts suit two kinds of question. “Give me scene `S2_081302`” or “mark this scene processed” touches one row: a **row store** finds it through the primary key and changes it in place. “Mean cloud cover per month” touches one column of every row: a **column store** reads that column alone, and skips whole **row groups** whose min and max rule them out (the June query read 1 of 10).

```python
import duckdb

# the same question, asked of a file; no server, no load step
hits = duckdb.sql("""
    SELECT id, href FROM 'catalog.parquet'
    WHERE datetime >= TIMESTAMP '2026-06-01' AND datetime < TIMESTAMP '2026-07-01'
      AND x0 <= -0.40 AND x1 >= -0.40 AND y0 <= 39.45 AND y1 >= 39.45
""").fetchall()                                             # → 23 rows
```

:::{tip} When to use which
- **Row store (PostgreSQL, SQLite)**: records that change, many small reads and writes, several writers, a service behind an API.
- **Column store (Parquet + DuckDB)**: write once, read many; scans and statistics; a catalog you ship as a file next to the data.

*Parquet has no update: changing one row means rewriting a file. That is the price of the 5× smaller size and the faster scans.*
:::

(bg-databases-catalogs-txn)=
## Transactions and upserts

:::{figure} ../images/background/databases_catalogs/fig06.svg
:label: fig-bg-databases-catalogs-6
:alt: Two statements run inside one transaction; a commit applies both, a crash applies neither.

Measured on the page's SQLite file: an error raised between two writes left the first one undone. Compare the four PUTs on the object storage page, where the first two stay.
:::

Databases promise four things about a transaction, known as ACID: it is **atomic** (all or nothing), leaves the data **consistent** with its rules (types, unique keys), is **isolated** from other transactions running at the same time, and is **durable** once committed. Atomic and isolated are the two the storage designs lean on.

```text
-- insert, or update if the id is already there: safe to run twice
INSERT INTO scenes (id, datetime, geometry, cloud, href)
VALUES (:id, :datetime, :geometry, :cloud, :href)
ON CONFLICT (id) DO UPDATE
SET href = EXCLUDED.href, cloud = EXCLUDED.cloud;
```

An **upsert** inserts a row or updates the one with the same key. Running it twice gives the same table as running it once, which is what a retried or restarted pipeline needs.

(bg-databases-catalogs-where)=
## Where the database lives

:::{figure} ../images/background/databases_catalogs/fig07.svg
:label: fig-bg-databases-catalogs-7
:alt: Three places a catalog can live: a database server such as PostgreSQL, an in-process engine such as SQLite or DuckDB, or a plain GeoParquet file.

The same table and the same SQL in three homes. They differ in who may write, and in what you have to operate.
:::

|  | PostgreSQL + PostGIS | SQLite / DuckDB | GeoParquet file |
|---|---|---|---|
| Writers at once | many | one | none: rewrite to change |
| Readers | anything with a driver, over the network | the process that opened the file | any Parquet reader, straight from a bucket |
| Spatial index | GiST | R-tree / spatial extension | bbox column statistics per row group |
| You operate | a server, users, migrations, backups | a file | a file |
| Best at | a live service many people write to | analysis on one machine | publishing and archiving a catalog |

(bg-databases-catalogs-orm)=
## SQL, drivers and ORMs

You reach a database through a **driver** that sends SQL. A toolkit such as SQLAlchemy lets you describe tables in Python and builds the SQL for you; its ORM layer goes further and maps rows to objects. Two rules keep that safe.

```python
import sqlalchemy as sa

metadata = sa.MetaData()
# map only the columns this program uses; the table may have more
scenes = sa.Table(
    "scenes", metadata,
    sa.Column("id", sa.Text, primary_key=True),
    sa.Column("datetime", sa.DateTime, nullable=False),
    sa.Column("href", sa.Text, nullable=False),
)
# half-open: BETWEEN would stop at 30 June 00:00 and drop that day's scenes
query = sa.select(scenes.c.id, scenes.c.href).where(
    scenes.c.datetime >= "2026-06-01",
    scenes.c.datetime < "2026-07-01",
)
```

- **A Python model may describe a subset of a table's columns.** Reads work as they are. Inserts work as long as every column the model leaves out is nullable or has a default.
- **One tool owns the table definitions.** Either your migrations create and alter the tables, or another system does (pgstac owns its own schema). Two owners drift apart.

(bg-databases-catalogs-stac)=
## STAC and pgstac

:::{figure} ../images/background/databases_catalogs/fig08.svg
:label: fig-bg-databases-catalogs-8
:alt: STAC nests catalog, collection, item and asset; items can be served as static JSON, through a STAC API backed by pgstac in PostgreSQL, or as a stac-geoparquet file.

STAC is a vocabulary, not a database: it fixes the names (`datetime`, `bbox`, `assets`) so any client can search any catalog. A STAC API is usually stac-fastapi in front of pgstac, which is a schema and a set of SQL functions inside PostgreSQL.
:::

A STAC **item** is one row of the catalog written as GeoJSON, with agreed names. The mapping to this page's table is direct: `id` is the primary key, `geometry` and `bbox` the footprint, `properties.datetime` the time, and each **asset** an `href` to a file such as the B12 COG.

:::{tip} When to use STAC, and pgstac
- **STAC** when anyone outside your code will search the catalog: other teams, QGIS, pystac-client, a web map.
- **pgstac** when you need a live STAC API over millions of items. Write to it through its functions (`pgstac.upsert_items`), not with an ORM over its tables: it stores items in a compacted form across partitions, and the functions are its interface.
- **stac-geoparquet** when the catalog is published in bulk and read for analysis.

*A working catalog inside one pipeline does not need STAC; it needs the table. Add STAC at the boundary where others read.*
:::

(bg-databases-catalogs-stack)=
## In your stack

Checked at geotoolz `640670c`.

| Where | What it is, in this page's terms |
|---|---|
| geocatalog catalogs | a table saved as GeoParquet and queried with DuckDB: a column store in a file. Reserved columns `filepath`, `start_time`, `end_time`, `geometry`, `bbox` |
| `build_raster_catalog` | writes rows sorted by `(start_time, geometry_hilbert)`, so row-group statistics can skip by time and by place |
| `GeoCatalog.query` | the June question as a method: bbox and interval in, rows out |
| Product catalog design ([F, K, L](../design/product_catalog.md)) | one record with three encodings (STAC item, SQL row, Parquet row); adapters for GeoParquet, PostGIS, pgstac and a STAC API; a sync into pgstac through its functions |

(bg-databases-catalogs-where-this-goes-next)=
## Where this goes next

| Idea here | Shows up as |
|---|---|
| Primary key | one product id across STAC, SQL and Parquet ([product catalog](../design/product_catalog.md), K) |
| Upsert | publish and sync that are safe to rerun (product catalog, F and L) |
| Row store against column store | PostGIS for the live product table, GeoParquet for the working catalog |
| A transaction | catalog rows committed with their chunks ([Level 2 collections](../design/l2_collections.md), B); next page: [versions and identity](#bg-versions-identity) |

:::{admonition} Sources and status
:class: dropdown
Sources: the PostgreSQL and PostGIS documentation, the SQLite R\*Tree documentation, the DuckDB and Apache Parquet documentation, the [STAC specification](https://stacspec.org/), and the pgstac and stac-fastapi documentation, as I know them and not re-checked online for this page; the entries are in `references.bib` and cited from the page's MyST stub. Every measured number comes from `notebooks/background/databases.py`, whose recorded output is `docs/images/background_databases/results.json`. Timings: 100 000 synthetic rows, SQLite 3.53, DuckDB 2.0, best of five on one machine; PostgreSQL was not measured. Stack rows read from geotoolz at `640670c`.
:::

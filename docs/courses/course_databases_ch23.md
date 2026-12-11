---
title: "Catalogues: one search for stations and grids"
subtitle: "GeoStack · Databases · chapter 23, built · 11 December 2026"
short_title: "23 · Catalogues, built"
description: "The twenty-fourth chapter of the databases course, built. It starts from a researcher who needed every dataset covering Sevilla in July 2022 and had to ask three people; and it teaches catalogues on the station archive: STAC catalogues, collections, items and assets, a static catalogue walked file by file, the same items as stac-geoparquet queried with DuckDB, a searchable catalogue in PostgreSQL with an index on footprint and time, one record in three encodings, a time-zone mistake that added two wrong items, asset links that rot, and links back to inputs. Every step runs with pystac, stac-geoparquet, DuckDB and PostgreSQL 16 on an illustrative catalogue."
label: "course-databases-ch23-built"
date: "2026-12-11"
keywords: ["databases", "catalogues", "STAC", "stac-geoparquet", "metadata", "search", "lineage", "PostgreSQL", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The twenty-fourth chapter of the [databases](#course-databases) course, built.
It takes the card for [catalogues and discovery](#course-databases-ch23) and works through it on the station archive, starting from a researcher who could not find out which datasets covered one city in one month.
Along the way we describe stations and grids as STAC collections and items, search a static catalogue by walking it, put the same items in one GeoParquet file and in a PostgreSQL table, see three searches agree once a time zone is spelled out, and follow links to assets and to inputs.

+++

:::{important} TL;DR
- A catalogue describes data (where, when, what, where the bytes are) so that searches run on metadata; STAC organises it as catalogues, collections, items and assets.
- The archive as a static STAC catalogue was 1,619 JSON files (800 station items, 816 monthly grid items): a search for Sevilla in July 2022 had to open all 1,616 items and found 5, in 0.4 s locally and a round trip per file from a bucket.
- The same items as one stac-geoparquet file were 120 kB, and DuckDB found the same 5 in 4 ms from the bbox and time columns.
- In PostgreSQL, a row per item with a GiST index on footprint and time range answered in 0.1 ms, but first returned 7: the query's dates had no time zone and the server read them in Europe/Madrid, which pulled in June; with UTC spelled out it returned the same 5.
- Links are the fragile part: when a provider moved 1991 to 1995 to cold storage, 120 asset links pointed at nothing and the catalogue could not tell; a product with `derived_from` links names its inputs.
:::

(course-databases-ch23-built-problem)=
## The problem: who has data for Sevilla in July 2022?

A health researcher studying the July 2022 heatwave in Sevilla asked the archive team what data existed for the city that month.
The station table lived in PostgreSQL, the E-OBS-like and ERA5-Land-like grids in a bucket as monthly files, and their descriptions in two READMEs and someone's memory.
It took three people and a day to answer "three stations and two gridded products", and the researcher asked whether there was a place to search instead.

The card compares a data catalogue to a library catalogue, which tells you a book exists, where it is and what it is about before you fetch it.
So the question for this chapter is how to describe the archive's datasets so that one search, on metadata alone, finds all of them.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stages 3 (*Grids*) and 6 (*Served*) ([](#tbl-course-databases-stages)).
It builds on [chapter 7](#course-databases-ch7-built) for footprints with times and on [chapter 22](#course-databases-ch22-built) for tables of files.
The catalogue is illustrative (800 made-up stations and monthly items for two made-up gridded products from 1991 to 2024), and every number below comes from running the steps with pystac 1.16, stac-geoparquet, DuckDB 1.5 and PostgreSQL 16.

(course-databases-ch23-built-stac)=
## STAC: collections, items and assets

**STAC** (SpatioTemporal Asset Catalog) is a small JSON vocabulary for describing geospatial data.
An **item** is one unit of data with a footprint (a GeoJSON geometry and its bbox), a time (a `datetime`, or a `start_datetime` and `end_datetime`) and **assets**, links to the actual files with their media types and roles.
A **collection** groups items of one kind and carries what they share, such as the licence, the extent and a description, and a **catalogue** links collections into a tree.

We described the archive as two collections.
`es-tmax-stations` had one item per station, a point valid from 1991 to 2024, with an asset pointing at the station's Parquet file; `es-tmax-grids` had one item per product and month, a box over Europe (the E-OBS-like product) or over Spain (the ERA5-Land-like one) valid for that month, with an asset pointing at the month's NetCDF file.

```python
# Shapes: 800 station items + 2 products × 408 months = 1,616 items

# one item per product and month: footprint, time span, asset   [–]
item = pystac.Item(
    id=f"era5l-tx-{month}",
    geometry=mapping(box(*spain)),
    bbox=spain,
    datetime=None,
    start_datetime=month_start,
    end_datetime=month_end,
    properties={"product": "era5l"},
)
item.add_asset(
    "data",
    pystac.Asset(
        href=f"s3://climate-grids/era5l/tx/{month}.nc", media_type="application/netcdf"
    ),
)
grids.add_item(item)
```

Saved as a **static catalogue**, one JSON file per item plus the collections and the root, it was 1,619 files and 2.0 MB, which can be hosted as plain objects in a bucket at no cost beyond storage.

(course-databases-ch23-built-search)=
## Searching: walk, file or index

A static catalogue has no search; a client walks it, opening every item and testing its bbox and time.
Our walk for Sevilla (a box around the city) in July 2022 opened all 1,616 item files and found 5: three stations (S027, S177, S622) and the two July grid items, in 0.4 s from the local disk.
From a bucket each of those 1,616 opens is a request ([chapter 20](#course-databases-ch20-built-small)), so a static catalogue is free to host and slow to search.

**stac-geoparquet** puts the same items in one GeoParquet file, one row per item, with the bbox as a struct of four numbers and the times as timestamp columns, so any engine that reads Parquet can search it.
Our 1,616 items became one file of 120 kB:

```python
# Shapes: 1,616 rows; bbox = (xmin, ymin, xmax, ymax); times in UTC

# bbox ∩ Sevilla ≠ ∅  and  [start, end] ∩ July 2022 ≠ ∅   [items]
duckdb.sql("""
    SELECT collection, id FROM 'items.parquet'
    WHERE bbox.xmin <= -5.7 AND bbox.xmax >= -6.2
      AND bbox.ymin <= 37.6 AND bbox.ymax >= 37.1
      AND start_datetime <= TIMESTAMPTZ '2022-07-31 23:59:00+00'
      AND end_datetime   >= TIMESTAMPTZ '2022-07-01 00:00:00+00'""")
```

It found the same 5 items in 4 ms, and for a catalogue of millions of granules the file's row groups, sorted by time and by a space-filling key such as a Hilbert curve, let a query skip most of it, as geocatalog's working catalogues do.

A **search API** serves the same question over HTTP, and behind it is usually a database.
We loaded the items into PostgreSQL as one row each (identifier, collection, footprint as a box, validity as a `tstzrange`, properties and assets as JSONB) with a GiST index on footprint and time together, which is what pgstac does at larger scale through its own functions.
The query used the index (a bitmap scan) and took 0.1 ms ([the figure below](#fig-course-databases-ch23-built-search)).

(fig-course-databases-ch23-built-search)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch23/search-light.svg
:class: gs-only-light
:alt: One item, station S177, shown in three encodings side by side: as a STAC JSON item with geometry, properties and an asset link; as a row of a stac-geoparquet file with bbox and time columns; and as a row of a PostgreSQL table with a box, a time range and JSONB. Below, the same search for Sevilla in July 2022 three ways: walking the static catalogue opened 1,616 files and took 0.4 seconds; the GeoParquet file took 4 milliseconds; the PostgreSQL table with a GiST index took 0.1 milliseconds. All three found the same 5 items once the time zone was written out.
```

```{image} ../images/course_databases_ch23/search-dark.svg
:class: gs-only-dark
:alt: One item, station S177, shown in three encodings side by side: as a STAC JSON item with geometry, properties and an asset link; as a row of a stac-geoparquet file with bbox and time columns; and as a row of a PostgreSQL table with a box, a time range and JSONB. Below, the same search for Sevilla in July 2022 three ways: walking the static catalogue opened 1,616 files and took 0.4 seconds; the GeoParquet file took 4 milliseconds; the PostgreSQL table with a GiST index took 0.1 milliseconds. All three found the same 5 items once the time zone was written out.
```
:::

:::{div}
:class: gs-figcap
One record, three encodings, and one search run against each. The JSON item is the exchange format; the Parquet row and the database row are the same fields laid out for searching.
:::
::::

(course-databases-ch23-built-timezone)=
## The time zone that added June

The first PostgreSQL search returned 7 items, not 5: the two extra were the June 2022 grid items.
STAC times are in UTC, and the items' ranges were stored as UTC timestamps, but the query wrote its range as `tstzrange('2022-07-01', '2022-08-01')`, with no offset.
PostgreSQL reads a timestamp without an offset in the session's time zone, which on this server was Europe/Madrid, so the query began at 22:00 UTC on 30 June and overlapped the end of June's items.
With the range written as `'2022-07-01 00:00+00'` to `'2022-08-01 00:00+00'` it returned the same 5 items as the walk and the GeoParquet file, and the three searches agreed.
So a catalogue's queries should write every time with its offset, and a search API should state that its times are UTC and reject times without one.

(course-databases-ch23-built-links)=
## Links: to the data, and back to the inputs

A catalogue stores links, not data, so it is only as good as its links.
An asset link that stops resolving makes an item a promise the catalogue cannot keep, and nothing in a static catalogue notices.
When the provider moved its 1991 to 1995 files to a cold-storage prefix, 120 grid items' asset links pointed at nothing; a scheduled check that issues a `HEAD` on every asset (or a catalogue updated by the same job that moves the files) is the remedy.

Links also carry **lineage**.
A derived product, such as a map of heatwave days in 2022, is an item with `derived_from` links to the items it was made from, here the June, July and August 2022 E-OBS-like items, so anyone who finds the product can walk back to its inputs and, from them, to their providers and licences.
A product with no link back answers "what is this" and not "how was it made", which is the question someone asks months later ([chapter 18](#course-databases-ch18-built)).
Licences, DOIs and access rules belong beside each collection in the catalogue, and serving them is [chapter 25](#course-databases-ch25).

(course-databases-ch23-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is a quiet one: times without a time zone, which turned a search for July into July plus the end of June.

The card's pitfalls follow.
Asset links rot when files move, as 120 did here, and nothing in a static catalogue notices.
Products with no link back to their inputs cannot be explained later.
And searching data that should be searched by metadata (opening every NetCDF file to see what it covers) does by brute force what the 120 kB file did in 4 ms.

(course-databases-ch23-built-tradeoffs)=
## Choosing a catalogue

A static catalogue is free to host and hard to search; an API searches well and must be run; a stac-geoparquet file sits between them, one object that any engine can search, rewritten when the catalogue changes.
Whichever it is, the catalogue stays small and the assets stay where they are.
For the archive I would keep the items in PostgreSQL behind a search API for the team and the researchers, publish a nightly stac-geoparquet snapshot of it in the bucket for bulk queries and the partner institute, and keep a working catalogue of provider granules (from CMR, the CDS and other sources beyond STAC) as GeoParquet sorted by time and Hilbert key, as geocatalog builds it.

(course-databases-ch23-built-exercises)=
## Exercises

::::{exercise} One station's item
:label: ex-course-databases-ch23-built-station
Suppose station S177 moves to a new site, as station 0000 did in [chapter 7](#course-databases-ch7-built). How should its STAC item describe that, given that an item has one geometry?
::::

::::{solution} ex-course-databases-ch23-built-station
:class: dropdown
Make one item per site version, each with its own point and its own `start_datetime` and `end_datetime` (the site's validity interval), both pointing at the station's data file and linked to each other, or keep one item whose geometry is a MultiPoint of both sites and record the intervals in its properties. The first keeps "where was it in July 2010" a plain spatial and temporal search. This was not run.
::::

::::{exercise} A search API's contract
:label: ex-course-databases-ch23-built-api
Write three rules for the archive's search API that would have prevented the June items appearing in a July search.
::::

::::{solution} ex-course-databases-ch23-built-api
:class: dropdown
Every time in a request must carry an offset (or be an RFC 3339 `Z` time), and a time without one is rejected, not guessed; every time in the database is stored as `timestamptz` and returned in UTC; the API's integration tests include a search at a month boundary that must return only that month's items. The build reproduced the failure, not these rules.
::::

::::{exercise} Link rot
:label: ex-course-databases-ch23-built-rot
Design the check that finds dead asset links in a catalogue of 2 million items without 2 million requests every night.
::::

::::{solution} ex-course-databases-ch23-built-rot
:class: dropdown
List the buckets that hold the assets (a few thousand `LIST` requests return millions of keys, [chapter 20](#course-databases-ch20-built-small)) and anti-join the catalogue's asset hrefs against the listing in DuckDB, which finds every missing key at once; check assets outside the team's buckets with `HEAD` requests on a rotating sample. Better still, have the job that moves or deletes files update the catalogue in the same run. This was not run.
::::

(course-databases-ch23-built-gave)=
## What the chapter gave back

The researcher's question is now one search: stations and grids are STAC collections, searchable in PostgreSQL behind an API and in a nightly GeoParquet snapshot, with times in UTC, asset links checked against the buckets, and derived products linked back to their inputs.
[Chapter 25](#course-databases-ch25) serves the catalogue, its licences and its data to others.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch23)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with pystac 1.16, stac-geoparquet, DuckDB 1.5 and PostgreSQL 16.15 on an illustrative catalogue (800 made-up stations and 816 monthly items of two made-up gridded products); pgstac was not installed, so the PostgreSQL catalogue is a plain table with a GiST index on footprint and validity. The figure is drawn by `docs/images/course_databases_ch23/make_svgs.py` from the build's results. The exercise solutions were not run unless they say so.
:::

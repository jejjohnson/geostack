---
title: "Schema design: keys, identity and the star"
subtitle: "GeoStack · Databases · chapter 2, built · 11 December 2026"
short_title: "2 · Schema design, built"
description: "The second chapter of the databases course, built. It takes the card for schema design and teaches it on the Spanish station archive: what belongs in the database and what stays in files, the three identities a row carries, normal forms as one fact in one place, the star schema around daily readings, and reloads that cannot duplicate. The build runs on DuckDB; a second case, a methane plume watch, adds identities for things that are made rather than observed."
label: "course-databases-ch2-built"
date: "2026-12-11"
keywords: ["databases", "schema design", "keys", "normalisation", "star schema", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The second chapter of the [databases](#course-databases) course, built.
It takes the card for [schema design](#course-databases-ch2) and teaches it on the course's running example, the Spanish station archive: which data belongs in a database at all, the identities every row needs, normal forms as "one fact, one place", and the star schema that the rest of the course queries.
The build creates that star in DuckDB, loads it twice to show a reload cannot duplicate, and keeps the gridded products outside with a pointer to the exact version that was read.

+++

:::{important} TL;DR
- **A database holds records and pointers; arrays stay in files.** A station, a reading and a correction are rows. The E-OBS cube is a store in object storage; the database keeps which version was read and the values read from it.
- **A row carries up to three identities:** a surrogate key for joins, a natural key that says when two rows are the same thing, and a public id people quote. They do different jobs; collapsing them causes the classic bugs.
- **The natural key is what makes a reload safe.** With `UNIQUE (provider, indicativo)` and a primary key on (station, day, variable), loading the same file twice is an update, not a duplicate.
- **Normal forms say one thing: each fact is stored once.** A station's name lives on the station row, so renaming it touches one row, not 25,000.
- **The star is the shape the questions take:** readings in the middle, station, province, variable and provider around them, units and flags on the rows.
- **The build ran** on DuckDB 1.5 with illustrative values; the numbers below are its output.
:::

(course-databases-ch2-built-where)=
## Where the chapter sits

The course follows about 800 stations measuring the day's maximum temperature across Spain since 1950, with gridded products (E-OBS, ERA5-Land) beside them ([](#course-databases-running-example)).
This chapter designs the tables of stages 1 and 2, *Stations* and *Records*; every later chapter queries them.

It builds on [chapter 1](#course-databases-ch1) (tables, select, filter, join, group).
[Chapter 18](#course-databases-ch18-built) adds time to the same tables (stations move, readings are corrected), [chapter 19](#course-databases-ch19-built) adds the rules they must obey, and [chapter 9](#course-databases-ch9) climbs the province hierarchy built here.

The card also names snowflake schemas and naming conventions; they get a paragraph each, not a build.

(course-databases-ch2-built-concepts)=
## Concepts

(course-databases-ch2-built-records)=
### Records and pointers

A library catalogue does not store the books; it stores one card per book with the shelf it is on.
A monitoring database works the same way.

**Records versus arrays.**
Records are small, many, queried by attribute and edited by people: a station, a day's reading, a correction, a quality verdict.
Arrays are large, few per record, written once and read by region: the E-OBS daily cube is 0.1° over Europe for seventy years.
Relational databases are good at the first and poor at the second, so the cube stays in Zarr or Icechunk ([chapter 21](#course-databases-ch21)) and the database keeps a row about it.

**Pointers, not payloads.**
A row about an array holds what identifies it: the dataset, its version, the store and an immutable snapshot id.
When a value read from the array matters to a question (the grid's Tmax at a station on a heatwave day), that value is stored as a row too, next to the version it came from.

**Schemas as namespaces.**
A PostgreSQL schema is a folder of tables.
Splitting by the question a table answers (`archive` for what was measured, `qc` for what was judged about it, `report` for what was published) keeps access simple, because a role can be granted a whole schema.

**One source of truth.**
When the same fact lives in two databases, they will disagree.
Pick one database for the records and let every app read it.

(course-databases-ch2-built-identity)=
### Identity

A cloakroom ticket names your coat without describing it, and the cloakroom can print tickets without asking you.
A row needs the same: a key anyone can mint, and, where the outside world already names the thing, the name the outside world uses.

:::{table} The three identities of a station.
:label: tbl-course-databases-ch2-built-identities
| Identity | Example | Its job |
| --- | --- | --- |
| Surrogate key | `station_key = 1`, minted by the database | joins; never changes, never seen by people |
| Natural key | `(provider, indicativo) = ('AEMET', '8416Y')` | says when two rows are the same thing; makes loads idempotent |
| Public id | `8416Y` in AEMET's catalogue, or `ES-VLC-0001` in a report | what people quote; stable, readable, never reused |
:::

**Surrogate keys** are integers or UUIDs with no meaning.
Because they mean nothing, nothing ever forces them to change, and every foreign key can point at them safely.

**Natural keys** come from the world: AEMET's *indicativo*, a granule id, a date.
They change more often than people expect (a provider renumbers its network; a station keeps its number after moving), so they are constraints, not the key other tables point at.

**Content keys** name a thing by what it is: the SHA-256 of a provider's download, or of a model's weights.
Two equal hashes are the same thing by construction, which makes them ideal for immutable things and useless for anything people edit.

**A moved station keeps its identity.**
Suppose, as this course does from here on, that Valencia's station moved in 1998 and kept `8416Y`.
Its position is therefore not part of its identity but an attribute with a validity range, the subject of [chapter 18](#course-databases-ch18-built).

(course-databases-ch2-built-normal)=
### Normal forms: one fact, one place

A *functional dependency* A → B says that knowing A fixes B: a station key fixes the station's name; (station, day, variable) fixes the reading.
The normal forms are rules that follow from writing them down.

- **First normal form**: one value per cell. Not `"36.1;34.0;39.9"` for three days.
- **Second normal form**: no column depends on part of a composite key. The station's name depends on the station alone, so it does not belong in a table keyed by (station, day).
- **Third normal form**: no column depends on another non-key column. A province's comunidad depends on the province, not on the station, so it lives on the province row.

The payoff is updates.
If the name is typed into every reading, renaming a station means editing 25,000 rows and missing one; normalised, it is one row.

**Denormalising for reads** is the deliberate opposite: a wide table of readings with the station name, province and comunidad copied in, rebuilt from the normalised tables.
It is fast to scan and safe only if nothing ever writes to it directly.

(course-databases-ch2-built-star)=
### The star

Analytical questions have the same shape: *how many days above 40 °C, per comunidad, per summer*.
A star schema arranges the tables around that shape.

```text
           province ── comunidad
              │
           station ── provider
              │
   variable ─ OBS ─ date
              │
            flags, unit
```

- **The fact table** holds one row per measurement: (station, day, variable) and the value, with its flag.
- **The dimension tables** hold what the facts are about: station, province, variable (with its unit), provider (with its licence).
- **A snowflake** normalises the dimensions further (province into comunidad into country). It saves little space and adds joins; most analytical stores settle on the star.

**Metadata on the rows.**
Units, CRS, flags and the provider are columns, not comments.
A Tmax in °C and one in tenths of °C (as some archives store it) look the same until a heatwave count doubles.

(course-databases-ch2-built-tradeoffs)=
## Trade-offs

:::{table} Shapes for the same data.
:label: tbl-course-databases-ch2-built-shapes
| Choice | Gains | Costs |
| --- | --- | --- |
| Normalised (3NF) | each fact once; safe to change | more joins to read |
| Star | the joins the questions need, and no more | dimensions duplicate a little |
| One wide table | fast scans; one file to share | updates are slow and easy to get wrong |
| One table per station | easy to load | every question is a union of 800 tables |
| Arrays as files, rows as pointers | cheap storage; array tools read them | two stores to keep consistent |
| Arrays inside the database | one transaction for both | huge backups; no chunked reads |
:::

:::{table} Kinds of key.
:label: tbl-course-databases-ch2-built-keys
| Key | Gains | Costs |
| --- | --- | --- |
| integer identity | small, ordered | minted by the database; leaks counts |
| UUID | minted anywhere without a round trip | 16 bytes; random order fragments B-tree indexes (UUIDv7 helps) |
| natural key as primary key | no extra column | when it changes, every foreign key follows |
| content hash | identity is the content; deduplicates | long; only for immutable things |
:::

(course-databases-ch2-built-build)=
## The build

::::{exercise} Build
:label: course-databases-ch2-built-build-step
:nonumber:
Design the observation star schema for the station archive, with units, flags and provider; load a file of readings twice and show the row count does not change; count days at or above 40 °C per comunidad; keep E-OBS outside with a pointer to the version read.
::::

::::{solution} course-databases-ch2-built-build-step
:class: dropdown
Write $s$ for a station, $d$ for a day and $v$ for a variable.
The fact table has one row per $(s, d, v)$ with the value $x_{s,d,v}$ and its flag; the dimensions are station, province, variable and provider.
$N_{40}(c)$ is the number of station-days with $T_{\max} \geq 40$ °C in comunidad $c$.

```python
# Shapes: N_s stations, N_p provinces; one fact row per (s, d, v)

# dimensions: one row each   [–]
duckdb.sql("""
CREATE TABLE province (
    province_id INTEGER PRIMARY KEY,         -- INE code
    name        VARCHAR NOT NULL,
    comunidad   VARCHAR NOT NULL
);
CREATE TABLE provider (
    provider_id VARCHAR PRIMARY KEY,         -- 'AEMET'
    name        VARCHAR NOT NULL,
    licence     VARCHAR NOT NULL
);
CREATE TABLE variable (
    variable_id VARCHAR PRIMARY KEY,         -- 'tmax'
    unit        VARCHAR NOT NULL,            -- '°C'
    description VARCHAR NOT NULL
);
CREATE SEQUENCE station_seq;
CREATE TABLE station (
    station_key INTEGER PRIMARY KEY DEFAULT nextval('station_seq'),
    provider_id VARCHAR NOT NULL REFERENCES provider,
    indicativo  VARCHAR NOT NULL,            -- the provider's id, '8416Y'
    name        VARCHAR NOT NULL,
    province_id INTEGER NOT NULL REFERENCES province,
    UNIQUE (provider_id, indicativo)         -- the natural key
)""")

# fact: x_{s,d,v}, keyed by (s, d, v)   [unit of v]
duckdb.sql("""
CREATE TABLE obs (
    station_key INTEGER NOT NULL REFERENCES station,
    date        DATE    NOT NULL,
    variable_id VARCHAR NOT NULL REFERENCES variable,
    value       DOUBLE  NOT NULL,
    flag        VARCHAR NOT NULL DEFAULT 'ok',
    PRIMARY KEY (station_key, date, variable_id)
)""")


# upsert on the natural key: loading a file twice leaves N rows, not 2N   [°C]
def load(rows):
    for indicativo, day, tmax in rows:
        duckdb.execute(
            """
            INSERT INTO obs (station_key, date, variable_id, value)
            SELECT station_key, ?::DATE, 'tmax', ?
            FROM station WHERE provider_id = 'AEMET' AND indicativo = ?
            ON CONFLICT (station_key, date, variable_id)
            DO UPDATE SET value = excluded.value
            """,
            [day, tmax, indicativo],
        )


# N_40(c) = |{(s, d) : T_max ≥ 40 °C, s in c}|   [days]
# obs ⋈ station ⋈ province, grouped by comunidad
days_40 = duckdb.sql("""
SELECT p.comunidad, count(*) AS days_40
FROM obs o
JOIN station  s USING (station_key)
JOIN province p USING (province_id)
WHERE o.variable_id = 'tmax' AND o.value >= 40
GROUP BY p.comunidad
ORDER BY days_40 DESC
""")

# the grid stays out: one pointer per version, one value per station and day   [°C]
duckdb.sql("""
CREATE TABLE grid_version (
    dataset     VARCHAR NOT NULL,            -- 'E-OBS'
    version     VARCHAR NOT NULL,            -- 'v30.0e'
    store_uri   VARCHAR NOT NULL,            -- where the cube lives
    snapshot_id VARCHAR NOT NULL,            -- what was read, immutable
    PRIMARY KEY (dataset, version)
);
CREATE TABLE grid_sample (
    station_key INTEGER NOT NULL REFERENCES station,
    date        DATE    NOT NULL,
    dataset     VARCHAR NOT NULL,
    version     VARCHAR NOT NULL,
    tmax        DOUBLE  NOT NULL,            -- °C, the cell around the station
    PRIMARY KEY (station_key, date, dataset, version),
    FOREIGN KEY (dataset, version) REFERENCES grid_version (dataset, version)
)""")
```
::::

What the run shows, on nine illustrative readings at three stations (Valencia, Madrid Retiro, Sevilla San Pablo) in July and August 2022:

:::{table} The build, in numbers.
:label: tbl-course-databases-ch2-built-run
| Check | Result |
| --- | --- |
| rows after loading the file once, then again | 9, then 9 |
| days at or above 40 °C | Andalucía 3, Comunidad de Madrid 2 |
| renaming Valencia's station to *València* | one row updated |
| Madrid Retiro on 14 July 2022, station against E-OBS cell | 40.7 °C against 39.1 °C, a difference of 1.6 °C |
| a second station row for `AEMET 8416Y` | refused by the unique constraint |
:::

The station is warmer than its grid cell, as an urban station in a heatwave usually is; a question about that difference needs both values and the grid version, which is why the sample keeps all three.

(course-databases-ch2-built-pitfalls)=
## Pitfalls

:::{caution} Station names as keys
Names change (a city's spelling, a site renamed after its airport), and two stations can share one. Key on the surrogate, constrain on the natural key, show the name.
:::

:::{caution} A surrogate key alone
If the only unique column is `station_key`, the database cannot tell that the second load of a file is the same data, and every rerun duplicates it. Every table a pipeline writes needs a natural key.
:::

:::{caution} Units in nobody's schema
A column called `tmax` with no unit is read as °C by one script and tenths of °C by another. Put the unit on the variable dimension, and convert on load.
:::

:::{caution} A pointer to a mutable path
`s3://grids/eobs/latest/` names whatever is there today. If E-OBS is reissued, the row silently describes different values. Point at something immutable: a version and a snapshot id.
:::

(course-databases-ch2-built-exercises)=
## Exercises

::::{exercise} What goes in, what stays out
:label: ex-course-databases-ch2-built-era5
ERA5-Land adds hourly 2 m temperature at 0.1° for Spain, a few hundred gigabytes. The heat report needs each station's daily maximum from ERA5-Land, beside the station's own. Decide what goes into the database and what stays out, and write the table for what goes in.
::::

::::{solution} ex-course-databases-ch2-built-era5
:class: dropdown
The hourly field stays in Zarr or Icechunk; its version is one `grid_version` row. The database keeps only the daily maximum at each station's cell, because that is what the report compares and queries. `grid_sample` already has the shape: one row per (station, day, dataset, version). A reprocessed ERA5-Land is a new version with new rows, so last year's comparison still reads the old ones.
::::

::::{exercise} A station that moved, and one that was renumbered
:label: ex-course-databases-ch2-built-identity
Valencia's station moved 2 km in 1998 and kept `8416Y` (the course's illustrative move). Another station kept its place but was given a new *indicativo* when its instrument was replaced in 2004. Which of the three identities changes in each case, and what does each do to the tables?
::::

::::{solution} ex-course-databases-ch2-built-identity
:class: dropdown
For Valencia nothing about identity changes: same station key, same natural key. Its position changes, so position belongs in a table with a validity range ([chapter 18](#course-databases-ch18-built)), not on the station row. For the renumbered station the natural key changes. Either it stays one station (update `indicativo`, keep the old one in an alias table so old files still load), or the instrument change is treated as a new series (a new station row and a link between the two). It is a scientific choice, homogenisation's to make, and the schema must be able to record either.
::::

::::{exercise} Normal form, or not
:label: ex-course-databases-ch2-built-nf
A colleague's table is `readings(indicativo, station_name, province, comunidad, date, tmax, tmax_unit)`. List its functional dependencies, say which normal form each breaks, and split it.
::::

::::{solution} ex-course-databases-ch2-built-nf
:class: dropdown
indicativo → station_name, province; province → comunidad; (indicativo, date) → tmax; and tmax_unit depends on the variable, not the row. `station_name` and `province` depend on part of the key (second normal form); `comunidad` depends on `province`, a non-key column (third normal form). Split into `station(indicativo, name, province_id)`, `province(province_id, comunidad)`, `variable(variable_id, unit)` and `obs(station, date, variable, value)`. That is the star of the build.
::::

(course-databases-ch2-built-second-case)=
## A second case: things that are made, not measured

The station archive only records things that are observed.
A monitoring pipeline also records things it *makes*: model versions, runs, detections. Their identities need one more idea, which the [plume watch](#course-databases-plume-watch) shows.

**A model version is known three ways:** a name people use (`emit-unet 2026.12`), the training run that made it, and a hash of its weights.
The hash is the identity that cannot lie: equal weights, equal hash.

```sql
CREATE TABLE lineage.model_version (
  id             bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  name           text NOT NULL,
  version        text NOT NULL,
  registry_hash  char(64) UNIQUE,     -- SHA-256 of state and weights
  training_run   text,                -- a record another system owns
  UNIQUE (name, version)
);
```

**A detection's natural key is what produced it.**
A candidate plume is identified by the retrieval it was found in, the detector version that found it and its component number in the detector's label image.
Rerunning a morning with the same detector upserts the same rows; running a new detector adds new rows beside the old, each naming its version.

```sql
INSERT INTO obs.candidate (retrieval_id, model_version_id, component, score)
VALUES ($1, $2, $3, $4)
ON CONFLICT (retrieval_id, model_version_id, component)
DO UPDATE SET score = EXCLUDED.score
RETURNING id;
```

The training-run id is a plain column, not an identity of this row: it points at a record another system owns.

(course-databases-ch2-built-gave)=
## What the chapter gave back

The archive now has its star: provinces, providers, variables and stations as dimensions, readings as facts, units and flags on the rows, and a reload that cannot duplicate.
The gridded products are pointed at, not copied.
[Chapter 18](#course-databases-ch18-built) gives the same tables time; [chapter 19](#course-databases-ch19-built) gives them rules.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch2)) and two concept docs folded into the course earlier the same day: "Relational records", chapters 1 and 2 (records and pointers; keys and identity), and the plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
The build ran on DuckDB 1.5.6 with the nine illustrative readings shown, not AEMET's record; the second case's SQL is PostgreSQL and was not run here.
:::

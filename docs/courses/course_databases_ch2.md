---
title: "Schema design: keys, identity and the star"
subtitle: "GeoStack · Databases · chapter 2, built · 11 December 2026"
short_title: "2 · Schema design, built"
description: "The second chapter of the databases course, built. It starts from a heatwave count that came out double because a month of readings was loaded twice into a table that could not tell a reload from new data, and teaches schema design on the Spanish station archive: what belongs in a database and what stays in files, the identities a row carries, one fact in one place, and the star schema the rest of the course queries. Every step runs on DuckDB."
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
It takes the card for [schema design](#course-databases-ch2) and works through it on the course's station archive, starting from a heatwave count that came out twice too high.
Along the way we decide what goes into the database and what stays in files, give every row the identities it needs, store each fact once, and arrange the tables into the star that every later chapter queries.

+++

:::{important} TL;DR
- A database holds records and pointers, and arrays stay in files: a station, a reading and a correction are rows, while the E-OBS cube stays in object storage and the database keeps which version was read and the values read from it.
- A row can carry three identities with different jobs: a surrogate key for joins, a natural key that says when two rows are the same thing, and a public id that people quote.
- The natural key is what makes a reload safe. With a primary key on (station, day, variable), loading the same file twice updates rows instead of duplicating them.
- Storing each fact once (the point of the normal forms) means a station's name lives on one row, so renaming it cannot leave readings behind.
- The star puts the readings in the middle and what they are about (station, province, variable, provider) around them. In the build a file loaded twice leaves 9 rows, not 18, and the count of days at or above 40 °C comes out right.
:::

(course-databases-ch2-built-problem)=
## The problem: a heatwave counted twice

In August 2022 a colleague counts the days at or above 40 °C in Andalucía for the July heatwave and gets twice the number the weather service publishes.
After an afternoon of searching, the reason turns out to be mundane: the July file was loaded twice, once by the nightly job and once by hand after the job seemed to fail, and the table had no way of telling that the second load was the same data.
While searching, the colleague also finds that a station renamed in the spring appears under both names, so a count by station name would have split its days in two.

Neither problem is about SQL or about the heatwave.
Both are about the schema: what a row is, what makes two rows the same thing, and where each fact lives.
So the question for this chapter is how to design the archive's tables so that a count comes out right however many times a file is loaded and however often a name changes.

The station archive is the course's running example ([](#course-databases-running-example)): about 800 stations measuring the daily maximum temperature across Spain since 1950, with gridded products (E-OBS, ERA5-Land) beside them.
This chapter designs the tables of stage 1 (*Stations*) and stage 2 (*Records*) ([](#tbl-course-databases-stages)), and every later chapter queries them.
It builds on [chapter 1](#course-databases-ch1), which introduced selecting, filtering, joining and grouping on single tables.

(course-databases-ch2-built-records)=
## What goes in, and what stays out

A library catalogue does not store the books; it stores one card per book with the shelf the book is on.
A monitoring database works the same way, and the first design decision is which of our data are cards and which are books.

The readings are cards.
They are small and very many (about 800 stations times 365 days times seventy years), they are queried by attribute (this station, this summer, above this threshold), and people correct them.
These are **records**, and a relational database is built for them.
The gridded products are books.
The E-OBS daily cube covers Europe at 0.1° for seventy years, it is written once by its provider and read by region, and a relational database is a poor place for it (it would make backups huge and could not read one chunk of it efficiently).
So the cube stays in Zarr or Icechunk ([chapter 21](#course-databases-ch21)), and the database keeps a row about it.

That row is a **pointer**: the dataset, its version, the store it lives in and an immutable snapshot id, which is enough to read exactly the same values again later.
When a value read from the grid matters to a question (the grid's Tmax at a station during a heatwave, for comparison with the station's own), that value is stored as a row too, next to the version it came from.
We build both tables at the end of the chapter.

(course-databases-ch2-built-identity)=
## Identity: when are two rows the same thing?

The double count happened because the table could not answer one question: is this row the same reading as one we already have?
Answering it is the job of identity, and a row in this archive can carry up to three kinds of it.

The first is a **surrogate key**, a number the database mints (`station_key = 1`) that means nothing and is never shown to people.
Because it means nothing, nothing ever forces it to change, so every other table can point at it safely.

The second is a **natural key**, the name the outside world already uses.
For a station that is the provider plus its own id (`AEMET`, `8416Y`); for a reading it is the station, the day and the variable.
Natural keys are what tell two rows apart, so they are where the database enforces uniqueness, but they change more often than people expect (a provider renumbers part of its network, or a station keeps its number after moving), which is why other tables point at the surrogate rather than at them.

The third is a **public id**, the id people quote in reports and letters.
Here it is the same as AEMET's id, `8416Y`, but it could be our own (`ES-VLC-0001`), and the rule for it is simply that it is stable and never reused.

There is also a fourth kind worth knowing, the **content key**, which names a thing by what it is: the SHA-256 of a provider's download file, say.
Two equal hashes are the same file by construction, which makes content keys ideal for things that never change and useless for anything people edit.

With identities in place the fix for the double count is one clause.
The readings table gets a primary key on (station, day, variable), and the loader writes with `ON CONFLICT … DO UPDATE`, so a second load of the same file updates rows that already exist instead of adding new ones (the province, provider and variable tables these point at are created with the other dimensions in the next section but one, and have to exist first when you run it):

```python
# Shapes: one fact row per (s, d, v): station, day, variable

# the station, with its natural key (provider, indicativo) enforced   [–]
duckdb.sql("""
CREATE SEQUENCE station_seq;
CREATE TABLE station (
    station_key INTEGER PRIMARY KEY DEFAULT nextval('station_seq'),
    provider_id VARCHAR NOT NULL REFERENCES provider,
    indicativo  VARCHAR NOT NULL,            -- the provider's id, '8416Y'
    name        VARCHAR NOT NULL,
    province_id INTEGER NOT NULL REFERENCES province,
    UNIQUE (provider_id, indicativo)
)""")

# the readings x_{s,d,v}, one row per (s, d, v)   [unit of v]
duckdb.sql("""
CREATE TABLE obs (
    station_key INTEGER NOT NULL REFERENCES station,
    date        DATE    NOT NULL,
    variable_id VARCHAR NOT NULL REFERENCES variable,
    value       DOUBLE  NOT NULL,
    flag        VARCHAR NOT NULL DEFAULT 'ok',
    PRIMARY KEY (station_key, date, variable_id)
)""")


# load = upsert on (s, d, v): a second load of the same file changes nothing   [°C]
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
```

Notice that the loader looks the station up by its natural key (`AEMET`, `8416Y`) but stores the surrogate, which is the division of labour described above.
Loading nine illustrative readings from three stations gives 9 rows, and loading the same nine again still gives 9.
Trying to insert a second station row for `AEMET 8416Y` is refused by the unique constraint, so the station cannot be duplicated either.

(course-databases-ch2-built-normal)=
## One fact, one place

The renamed station is the other half of the problem, and the normal forms are the classic answer to it.
They sound more abstract than they are, so it helps to start from what they protect against.

A *functional dependency* $A \to B$ says that knowing $A$ fixes $B$: the station key fixes the station's name, and (station, day, variable) fixes the reading.
The normal forms are rules that follow from writing these down.
First normal form asks for one value per cell (not `"36.1;34.0;39.9"` for three days in one field).
Second normal form asks that no column depends on only part of a composite key, so the station's name, which depends on the station alone, does not belong in a table keyed by (station, day).
Third normal form asks that no column depends on another non-key column, so a province's comunidad, which depends on the province and not on the station, lives on the province row.

All three say the same thing in different words: each fact is stored once.
If the station's name were typed into every reading, as it was in the colleague's table, renaming it would mean updating 25,000 rows (seventy years of days) and missing one would split the station in two.
With the name on the station row alone, the rename is one update, and every reading follows it automatically because readings only hold the station key.
In the build, renaming Valencia's station touches exactly one row.

There is a deliberate exception, **denormalising for reads**: a wide table of readings with the station's name, province and comunidad copied in, which is very fast to scan.
It is fine as long as it is rebuilt from the normalised tables and nobody ever writes to it directly, which is the rule the colleague's table broke.

(course-databases-ch2-built-star)=
## The star

Now we can arrange the tables around the questions people actually ask, which almost always have the same shape: *how many days above 40 °C, per comunidad, per summer*.
A **star schema** puts the measurements in the middle, in a **fact table** with one row per reading, and puts what the readings are about around them, in **dimension tables**: station, province, variable and provider.

(fig-course-databases-ch2-built-star)=
::::{div}
:class: gs-figure

<div class="gs-co-star" aria-label="The star schema of the station archive: the obs fact table in the middle, joined to the station, variable and date; the station joined to its province and provider">
<div class="gs-co-star-box gs-co-star-dim" style="grid-area: 1 / 3"><span class="gs-co-star-role">dimension</span><span class="gs-co-star-name">province</span><span class="gs-co-star-cols"><span class="gs-co-star-key">province_id</span> · name · comunidad</span></div>
<div class="gs-co-star-v" style="grid-area: 2 / 3"></div>
<div class="gs-co-star-box gs-co-star-dim" style="grid-area: 3 / 3"><span class="gs-co-star-role">dimension</span><span class="gs-co-star-name">station</span><span class="gs-co-star-cols"><span class="gs-co-star-key">station_key</span> · provider_id · indicativo · name · province_id</span></div>
<div class="gs-co-star-h" style="grid-area: 3 / 4"></div>
<div class="gs-co-star-box gs-co-star-dim" style="grid-area: 3 / 5"><span class="gs-co-star-role">dimension</span><span class="gs-co-star-name">provider</span><span class="gs-co-star-cols"><span class="gs-co-star-key">provider_id</span> · name · licence</span></div>
<div class="gs-co-star-v" style="grid-area: 4 / 3"></div>
<div class="gs-co-star-box gs-co-star-dim" style="grid-area: 5 / 1"><span class="gs-co-star-role">dimension</span><span class="gs-co-star-name">variable</span><span class="gs-co-star-cols"><span class="gs-co-star-key">variable_id</span> · unit · description</span></div>
<div class="gs-co-star-h" style="grid-area: 5 / 2"></div>
<div class="gs-co-star-box gs-co-star-fact" style="grid-area: 5 / 3"><span class="gs-co-star-role">fact</span><span class="gs-co-star-name">obs</span><span class="gs-co-star-cols"><span class="gs-co-star-key">station_key · date · variable_id</span> · value · flag</span></div>
<div class="gs-co-star-h" style="grid-area: 5 / 4"></div>
<div class="gs-co-star-box gs-co-star-dim gs-co-star-planned" style="grid-area: 5 / 5"><span class="gs-co-star-role">dimension, not built here</span><span class="gs-co-star-name">date</span><span class="gs-co-star-cols">day · month · summer</span></div>
</div>

:::{div}
:class: gs-figcap
The star of the station archive. The fact table, `obs`, holds one row per station, day and variable, keyed by all three (highlighted); the dimensions around it hold what the readings are about, and the station carries its own province and provider. The date is a plain column in this chapter, so its dimension is dashed: it is the first one an analytical store adds, for months and summers.
:::
::::

The dimensions are small, and they carry the metadata that keeps numbers honest.
The unit of each variable lives on the variable row (°C), the licence on the provider row, and the province hierarchy that later roll-ups climb ([chapter 9](#course-databases-ch9)) on the province rows:

```python
# the dimensions: one row per province, provider and variable   [–]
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
)""")

# N₄₀(c) = |{(s, d) : T_max(s, d) ≥ 40 °C, s in comunidad c}|   [days]
# obs ⋈ station ⋈ province, grouped by comunidad
duckdb.sql("""
SELECT p.comunidad, count(*) AS days_40
FROM obs o
JOIN station  s USING (station_key)
JOIN province p USING (province_id)
WHERE o.variable_id = 'tmax' AND o.value >= 40
GROUP BY p.comunidad
ORDER BY days_40 DESC
""")
```

where $N_{40}(c)$ is the number of station-days in comunidad $c$ with a maximum of at least 40 °C.
On the nine illustrative readings it gives 3 days for Andalucía and 2 for the Comunidad de Madrid, and it gives the same answer after the file is loaded a second time, which is the question we started from.
You may also meet the **snowflake** schema, which normalises the dimensions further (province into comunidad into country); it saves very little space for a lot of extra joins, and most analytical stores settle on the star.

(course-databases-ch2-built-pointers)=
## Pointers to the grids

The last piece keeps the gridded products out while letting questions use them.
One table holds a pointer per grid version, and another holds the values we read from the grid at each station, keyed by the version they came from:

```python
# one pointer per grid version; one value per (s, d, version) read from it   [°C]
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
    tmax        DOUBLE  NOT NULL,            -- the cell around the station
    PRIMARY KEY (station_key, date, dataset, version),
    FOREIGN KEY (dataset, version) REFERENCES grid_version (dataset, version)
)""")
```

In the build, Madrid Retiro recorded 40.7 °C on 14 July 2022 against 39.1 °C for its E-OBS cell (an illustrative value), so the station was 1.6 °C warmer than its grid cell, as an urban station in a heatwave often is.
A question about that difference needs both values and the grid version, and because the version is part of the sample's key, a reissued E-OBS adds new rows beside the old ones instead of changing them.

(course-databases-ch2-built-tradeoffs)=
## Choosing a shape and a key

The normalised tables are safe to change, whereas they need joins to read; a single wide table is fast to scan and easy to share as one file, whereas every update is slow and easy to get wrong.
The star sits in between, with exactly the joins the questions need, which is why analytical stores settle on it.
One table per station, which is how many archives arrive, is easy to load, but then every question becomes a union of 800 tables.

For keys, an integer identity is small and ordered but has to be minted by the database, whereas a UUID can be minted anywhere (a pipeline worker, an app) without asking, at the price of 16 bytes and a random order that fragments indexes (time-ordered UUIDv7 helps).
Using the natural key as the primary key saves a column until the natural key changes, at which point every foreign key has to change with it.
For this archive I would use integer surrogates, minted by the database, with the natural keys as unique constraints: there is one writer, the ids never leave the database, and the natural keys are exactly the ones that change.

(course-databases-ch2-built-pitfalls)=
## Where it goes wrong

A surrogate key alone is the mistake behind the double count.
If the only unique column is `station_key` or an auto-incremented row id, the database cannot tell that a second load is the same data, so every table a pipeline writes needs a natural key with a constraint on it.

Station names as keys come next.
Names change (a city's spelling, a site renamed after its airport) and two stations can share one, so key on the surrogate, constrain on the natural key, and only show the name.

Units in nobody's schema are a quieter version of the same problem.
A column called `tmax` with no unit is read as °C by one script and as tenths of a degree by another, as some archives store it, and the heatwave count doubles for a completely different reason; the unit belongs on the variable row, and the loader converts.

Lastly, a pointer to a mutable path is not a pointer.
`s3://grids/eobs/latest/` names whatever is there today, so when E-OBS is reissued the row silently describes different values, whereas a version and a snapshot id always name the same bytes.

(course-databases-ch2-built-exercises)=
## Exercises

::::{exercise} What goes in, what stays out
:label: ex-course-databases-ch2-built-era5
ERA5-Land adds hourly 2 m temperature at 0.1° for Spain, a few hundred gigabytes. The heat report needs each station's daily maximum from ERA5-Land beside the station's own. Decide what goes into the database and what stays out, and write the table for what goes in.
::::

::::{solution} ex-course-databases-ch2-built-era5
:class: dropdown
The hourly field stays in Zarr or Icechunk, and its version becomes one `grid_version` row. The database keeps only the daily maximum at each station's cell, because that is what the report compares and queries, and `grid_sample` already has the right shape: one row per (station, day, dataset, version). A reprocessed ERA5-Land is a new version with new rows, so last year's comparison can still read the old ones.
::::

::::{exercise} A station that moved, and one that was renumbered
:label: ex-course-databases-ch2-built-identity
Suppose Valencia's station moved 2 km in 1998 and kept `8416Y`, and another station kept its place but was given a new id when its instrument was replaced in 2004. Which of the identities changes in each case, and what does each do to the tables?
::::

::::{solution} ex-course-databases-ch2-built-identity
:class: dropdown
For Valencia nothing about identity changes: it keeps its surrogate key and its natural key, and only its position changes, so position belongs in a table with a validity range ([chapter 18](#course-databases-ch18-built)) rather than on the station row. For the renumbered station the natural key changes. Either it stays one station (update `indicativo`, and keep the old id in an alias table so old files still load) or the instrument change starts a new series (a new station row, linked to the old one). That is a scientific choice, homogenisation's to make, and the schema has to be able to record either.
::::

::::{exercise} Normal form, or not
:label: ex-course-databases-ch2-built-nf
The colleague's table is `readings(indicativo, station_name, province, comunidad, date, tmax, tmax_unit)`. List its functional dependencies, say which normal form each breaks, and split it.
::::

::::{solution} ex-course-databases-ch2-built-nf
:class: dropdown
The dependencies are indicativo → station_name, province; province → comunidad; (indicativo, date) → tmax; and the unit depends on the variable, not on the row. `station_name` and `province` depend on part of the key, which breaks second normal form, and `comunidad` depends on `province`, a non-key column, which breaks third. Splitting gives `station(indicativo, name, province_id)`, `province(province_id, comunidad)`, `variable(variable_id, unit)` and `obs(station, date, variable, value)`, which is the star of this chapter.
::::

(course-databases-ch2-built-second-case)=
## A second case: things that are made, not measured

Everything in the station archive is observed.
A monitoring pipeline also records things it *makes*, such as model versions and detections, and their identities need the content key from above, which the [plume watch](#course-databases-plume-watch) shows.

A detector's model version is known in three ways: by a name people use (`emit-unet 2026.12`), by the training run that made it, and by a hash of its weights.
The hash is the identity that cannot lie, since equal weights give equal hashes, so it gets a unique constraint and the same weights can never be registered twice under two names:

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

A detection's natural key is then what produced it: the retrieval it was found in, the model version that found it and its component number in the detector's label image.
Rerunning a morning with the same detector upserts the same rows, exactly like reloading a station file, while a new detector adds new rows beside the old ones, each naming its version.
So the reload rule carries over unchanged; what is new is that one of the keys is a hash.

(course-databases-ch2-built-gave)=
## What the chapter gave back

The archive now has its star: provinces, providers, variables and stations as dimensions, readings as facts with units and flags, natural keys that make every load safe to repeat, and pointers to the gridded products instead of copies.
[Chapter 18](#course-databases-ch18-built) gives these tables time (stations move, readings are corrected), and [chapter 19](#course-databases-ch19-built) gives them rules.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch2)) and two concept docs folded into the course earlier the same day: "Relational records", chapters 1 and 2 (records and pointers; keys and identity), and the plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran on DuckDB 1.5.6 with nine illustrative readings (not AEMET's record) and an illustrative E-OBS value; the numbers quoted are its output. The second case's SQL is PostgreSQL and was not run here.
:::

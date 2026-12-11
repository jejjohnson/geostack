---
title: "Data quality, constraints and schema evolution: rules at the door"
subtitle: "GeoStack · Databases · chapter 19, built · 11 December 2026"
short_title: "19 · Constraints, built"
description: "The nineteenth chapter of the databases course, built. It teaches the rules a database can enforce for every writer, on the Spanish station archive: the ladder of constraints from a range check to one primary series per station-day, NULL against sentinel values, quality verdicts kept as rows beside the data, and schema changes made in expand-then-contract steps behind a view that readers rely on. The build runs on PostgreSQL 16, and found a pitfall of its own."
label: "course-databases-ch19-built"
date: "2026-12-11"
keywords: ["databases", "constraints", "data quality", "migrations", "schema evolution", "PostgreSQL"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The nineteenth chapter of the [databases](#course-databases) course, built.
It takes the card for [data quality, constraints and schema evolution](#course-databases-ch19) and teaches it on the station archive: which rules belong in the database, the constraint that states each one, how to record a quality verdict without touching the reading, and how to change the schema without breaking the people who read it.
The build runs every rung of the ladder on PostgreSQL, and a backfill in it fails on a rule added months before, which is the chapter's last pitfall.

+++

:::{important} TL;DR
- **If a rule matters, the database enforces it.** A rule in application code holds until the first script or notebook that skips the application; a constraint holds for every writer and fails at the moment it is broken.
- **The ladder:** a range (`CHECK`), columns that agree (`CHECK` on two columns), a thing that exists once (`UNIQUE`), one of a kind per group (a partial unique index), NULLs counted as equal (`NULLS NOT DISTINCT`), no overlap in time (an exclusion constraint, [chapter 18](#course-databases-ch18-built)).
- **Missing is NULL, never −999.** A sentinel looks like data to every aggregate; a range check refuses it. But a `CHECK` passes NULL, so `NOT NULL` is a separate decision.
- **Quality verdicts are rows beside the reading,** with the test, the verdict and who decided. The reading stays as it was measured.
- **Change the schema in steps:** expand (add beside the old), backfill, move readers, then contract. Readers depend on a view with named columns: the contract.
- **A rule added `NOT VALID` still checks every old row you update,** so a backfill can fail on data from 1963. The build hit this.
:::

(course-databases-ch19-built-where)=
## Where the chapter sits

Seventy years of readings from 800 stations arrive from several providers, transcribed from paper, converted from tenths of degrees, merged.
Some are wrong in ways a database can see: a Tmax of −999, a Tmax below the day's Tmin, two providers both claiming to be the station's reference series.
This chapter serves stage 2 · *Records* ([](#tbl-course-databases-stages)).

It builds on the tables of [chapter 2](#course-databases-ch2-built) and the history of [chapter 18](#course-databases-ch18-built).
Its rules protect every later chapter's queries; [chapter 25](#course-databases-ch25) hands the contract views to the apps that serve them.

(course-databases-ch19-built-concepts)=
## Concepts

(course-databases-ch19-built-ladder)=
### The ladder of constraints

PostgreSQL gives a ladder of rules, from one value to rows that must not overlap in time.

:::{table} The ladder, on the station archive.
:label: tbl-course-databases-ch19-built-ladder
| Rule | Constraint | On the archive |
| --- | --- | --- |
| a value is in range | `CHECK (tmax BETWEEN -30 AND 50)` | a plausible Tmax in Spain, in °C |
| columns agree | `CHECK (tmax >= tmin)` | the day's maximum is not below its minimum |
| a thing exists once | `UNIQUE (station_key, date, provider, height_m)` | one reading per provider, day and sensor height |
| NULLs count as equal | `UNIQUE NULLS NOT DISTINCT (…)` | the same, when the height was not reported |
| one of a kind per group | partial unique index `… WHERE is_primary` | one reference series per station-day, whatever the provider |
| a reference exists | `REFERENCES` | a reading's station exists |
| no overlap in time | `EXCLUDE USING gist (station_key WITH =, valid WITH &&)` | one site per station per day ([chapter 18](#course-databases-ch18-built)) |
:::

**Partial unique indexes** say "at most one" for a subset of rows.
AEMET and ECA&D both publish Valencia's series; at most one of them is the reference (`is_primary`) on any day, while any number may be stored.

**NULLs are not equal to each other** in a plain `UNIQUE`, so two rows with the height unreported both get in.
PostgreSQL 15 added `NULLS NOT DISTINCT` for exactly this.

**Where a rule lives.**
The constraint guarantees; the application checks first, so a person sees a helpful message instead of a database error.
Both, not either.

(course-databases-ch19-built-missing)=
### Missing values: NULL, not a sentinel

Old archives write a missing day as −999 or 99.9.
Every aggregate then treats it as a temperature: one −999 in a month of 30 °C days drags the mean below zero.

**NULL means "no value".**
Aggregates skip it, comparisons with it are unknown, and a range check refuses the sentinel.

**But `CHECK` passes NULL.**
A check is violated only when it is false, and a comparison with NULL is unknown, not false.
Whether a column may be missing is a separate decision, written as `NOT NULL` or not.

(course-databases-ch19-built-qc)=
### Quality as rows

A quality test is a judgement about a reading, made by someone (a script, a curator) at some time, and it may change.
Overwriting the reading with a corrected value, or deleting it, destroys the evidence and the ability to change one's mind.

**Verdicts are rows**: the reading's key, the test, the verdict (`pass`, `suspect`, `fail`), who decided and when.
Queries choose their own rule ("exclude `fail`", "flag `suspect`"), and a reprocessed QC adds new verdicts beside the old.
A flag column on the reading is the simple version of the same idea, for one test with no history.

(course-databases-ch19-built-evolution)=
### Schema evolution

A schema is used by people who did not write it: a dashboard, a colleague's notebook, the health service's monthly extract.
Changing it is a release, and the safe way is in steps.

**Expand, then contract.**
Add the new shape beside the old (a nullable `tmean` column, a new view); backfill it in its own step; move the readers; only then remove the old shape, in a later change.
Each step is safe for the code running at that moment.

**Views are the contract.**
Readers query `tmax_daily`, a view with named columns, not the table.
The table can be split, renamed or re-keyed as long as the view keeps its columns.
`CREATE OR REPLACE VIEW` may add columns at the end but may not rename or drop one, so a breaking change is a new view (`tmax_daily_v2`), not an edit.

**Migrations.**
Each change is a small, ordered, reviewed script that takes the database from one version to the next, applied the same way on a laptop, in CI and in production.
A tool such as Alembic generates a draft from the difference between the code's models and the live database; a person reads it, because no tool can tell a renamed column from a dropped one and a new empty one.

**What stays SQL.**
Some of the schema is behaviour, not structure: triggers, functions, views, grants, policies, extensions.
No model describes them, so they are registered beside the models and migrated with them, or they silently differ between machines.

(course-databases-ch19-built-tradeoffs)=
## Trade-offs

:::{table} Where a rule lives.
:label: tbl-course-databases-ch19-built-where
| Where | Gains | Costs |
| --- | --- | --- |
| a constraint | holds for every writer; documents itself | errors must be translated for people; rigid |
| a trigger | can express anything, other tables included | hidden behaviour; slower; harder to test |
| application code only | friendly messages; easy to change | broken by the first writer that skips it |
| a validation step in the pipeline | checks whole files and distributions | only the writers that run it |
:::

:::{table} How to change a schema.
:label: tbl-course-databases-ch19-built-change
| Change | Safe as one step? | Do instead |
| --- | --- | --- |
| add a nullable column | yes | — |
| add a column `NOT NULL` | no, old writers fail | add nullable, backfill, then set `NOT NULL` |
| add a rule old rows break | no, it fails | add it `NOT VALID`, record verdicts, fix or exclude, then `VALIDATE` |
| rename a column readers use | no | add the new name in a new view, move readers, drop the old later |
| change a type | rarely | a new column, backfilled |
:::

(course-databases-ch19-built-build)=
## The build

::::{exercise} Build
:label: course-databases-ch19-built-build-step
:nonumber:
Put the ladder on the station archive's daily readings; refuse sentinels; record a quality verdict for an old row that breaks a new rule without changing it; and add Tmean as an expand-then-contract change behind a contract view.
::::

::::{solution} course-databases-ch19-built-build-step
:class: dropdown
Each reading has a station $s$, a day $d$, a provider $p$ and a sensor height $h$ (possibly unreported), with $T_{\max}$ and $T_{\min}$ in °C.
The rules: $-30 \le T_{\max} \le 50$, $-40 \le T_{\min} \le 45$, one row per $(s, d, p, h)$ with unreported heights equal, at most one primary series per $(s, d)$, and, added later, $T_{\max} \ge T_{\min}$.
$\bar T = (T_{\max} + T_{\min}) / 2$ is the new column.

```python
# Shapes: one row per (s, d, p, h)

# the ladder, on the table   [°C]
with postgres.cursor() as cur:
    cur.execute("""
    CREATE TABLE qc.obs_daily (
        station_key integer NOT NULL,
        date        date    NOT NULL,
        provider    text    NOT NULL,                    -- 'AEMET', 'ECAD'
        height_m    real,                                -- NULL: not reported
        tmax        real,                                -- NULL: missing
        tmin        real,
        is_primary  boolean NOT NULL DEFAULT false,
        CONSTRAINT tmax_range CHECK (tmax BETWEEN -30 AND 50),
        CONSTRAINT tmin_range CHECK (tmin BETWEEN -40 AND 45),
        UNIQUE NULLS NOT DISTINCT (station_key, date, provider, height_m)
    );
    -- at most one primary series per (s, d)
    CREATE UNIQUE INDEX obs_daily_one_primary
        ON qc.obs_daily (station_key, date) WHERE is_primary;
    """)

    # T_max ≥ T_min, added once old rows exist: checked for new and updated rows only   [°C]
    cur.execute("""ALTER TABLE qc.obs_daily
        ADD CONSTRAINT tmax_ge_tmin CHECK (tmax >= tmin) NOT VALID""")

    # verdicts are rows; the reading is not touched   [–]
    cur.execute("""
    CREATE TABLE qc.verdict (
        station_key integer NOT NULL,
        date        date    NOT NULL,
        provider    text    NOT NULL,
        test        text    NOT NULL,                    -- 'tmax_ge_tmin'
        verdict     text    NOT NULL CHECK (verdict IN ('pass', 'suspect', 'fail')),
        decided_by  text    NOT NULL,                    -- a run or a person
        decided_at  timestamptz NOT NULL DEFAULT now(),
        PRIMARY KEY (station_key, date, provider, test, decided_at)
    );
    INSERT INTO qc.verdict (station_key, date, provider, test, verdict, decided_by)
    SELECT station_key, date, provider, 'tmax_ge_tmin', 'suspect', 'qc-run-2026-12-11'
    FROM qc.obs_daily WHERE tmax < tmin;
    """)

    # the contract readers use: named columns   [°C]
    cur.execute("""CREATE VIEW qc.tmax_daily AS
        SELECT station_key, date, tmax FROM qc.obs_daily WHERE is_primary""")

    # expand: T̄ nullable, so old writers keep working   [°C]
    cur.execute("ALTER TABLE qc.obs_daily ADD COLUMN tmean real")

    # backfill T̄ = (T_max + T_min) / 2, leaving rows with an open verdict NULL   [°C]
    cur.execute("""
    UPDATE qc.obs_daily o SET tmean = (tmax + tmin) / 2
    WHERE tmean IS NULL AND NOT EXISTS (
        SELECT 1 FROM qc.verdict v
        WHERE (v.station_key, v.date, v.provider) = (o.station_key, o.date, o.provider)
          AND v.verdict <> 'pass')""")

    # the contract grows at its end; renaming a column it names is refused   [°C]
    cur.execute("""CREATE OR REPLACE VIEW qc.tmax_daily AS
        SELECT station_key, date, tmax, tmean FROM qc.obs_daily WHERE is_primary""")
```
::::

What the run shows:

:::{table} The build, in numbers.
:label: tbl-course-databases-ch19-built-run
| Write | Result |
| --- | --- |
| a plausible day, 40.7 / 24.3 °C | accepted |
| Tmax −999 | refused: `CHECK` violation |
| Tmax NULL | accepted: a `CHECK` passes NULL |
| a second primary series for the same station-day, from ECA&D | refused: the partial unique index |
| an ECA&D row with the height unreported | accepted |
| the same row again | refused: `NULLS NOT DISTINCT` |
| adding `tmax >= tmin` with a 1963 row at 18.0 / 21.0 °C | refused |
| adding it `NOT VALID` | accepted; a new bad row is then refused |
| the 1963 reading after its verdict | unchanged, 18.0 / 21.0 °C, verdict `suspect` |
| an old writer that knows nothing of `tmean` | accepted |
| backfilling `tmean` on every row | refused, by the `NOT VALID` rule, on the 1963 row |
| backfilling rows without an open verdict | accepted |
| renaming `tmax` to `tmax_c` in the contract view | refused: `cannot change name of view column` |
:::

The refused backfill was not planned: a rule added `NOT VALID` skips the old rows only until one of them is updated, and a backfill updates all of them.

(course-databases-ch19-built-pitfalls)=
## Pitfalls

:::{caution} Sentinels that pass
−999 is refused by a range check, but 99.9, a common sentinel for a missing Tmax, is inside an unguarded range of −50 to 100. Make the range physical, and load missing as NULL.
:::

:::{caution} QC verdicts that overwrite the value
Replacing a suspect reading with an interpolated one, or deleting it, leaves no evidence of what was measured. Keep the reading; put the verdict beside it.
:::

:::{caution} Renaming a column a dashboard reads
The dashboard breaks at the next refresh, and nobody knows until someone asks why the map is empty. Rename behind a new view, and remove the old one only when nothing reads it.
:::

:::{caution} A backfill against a rule added `NOT VALID`
`NOT VALID` means "not yet checked on old rows", not "never checked on them". Updating an old row checks it. Record verdicts and exclude or fix the rows that break the rule before a backfill touches them, then `VALIDATE CONSTRAINT`.
:::

(course-databases-ch19-built-exercises)=
## Exercises

::::{exercise} Which constraint?
:label: ex-course-databases-ch19-built-which
State each rule as a constraint, and say which rung of the ladder it is: (a) a reading's provider is one of the providers table's rows; (b) at most one homogenised version is current for each station-day; (c) a station's elevation is between −10 and 3,500 m; (d) a reading's flag is `ok` unless its quality verdict is `fail`.
::::

::::{solution} ex-course-databases-ch19-built-which
:class: dropdown
(a) a foreign key, `REFERENCES provider`. (b) a partial unique index on (station, date) `WHERE is_current`, or, with recorded ranges, the exclusion constraint of [chapter 18](#course-databases-ch18-built-build). (c) a `CHECK` on one column. (d) is about two tables, so no `CHECK` can state it; it is a view that derives the flag from the verdicts, which is better than storing it twice anyway.
::::

::::{exercise} Tenths of a degree
:label: ex-course-databases-ch19-built-tenths
An older provider file stores Tmax in tenths of °C (`407` for 40.7 °C). Which constraint catches a file loaded without conversion, and which does not? What would you add so the unit is checked at the door?
::::

::::{solution} ex-course-databases-ch19-built-tenths
:class: dropdown
`tmax_range` catches most of it: 407 is above 50. Winter days do not: 12 tenths (1.2 °C) passes as 12 °C. A range cannot tell units apart when the ranges overlap. Store the unit with the load (a `source_unit` on the provider or on the loaded file's row), convert in the load step, and validate the file's distribution before it is loaded (a pipeline check of the median against the station's climatology), since a constraint sees one row at a time.
::::

::::{exercise} Make Tmean required
:label: ex-course-databases-ch19-built-required
After the build, `tmean` is nullable and the 1963 row has none. Plan the steps to make `tmean` `NOT NULL`, and say what happens to the suspect row.
::::

::::{solution} ex-course-databases-ch19-built-required
:class: dropdown
`NOT NULL` needs every row to have a value, so the suspect 1963 row needs a decision first. A curator either corrects it, as a new reading version with its history ([chapter 18](#course-databases-ch18-built)), or confirms the verdict as `fail`. A failed reading has no meaningful Tmean, so in that case `tmean` stays nullable and the contract view leaves failed rows out instead. Once every row that should have a value has one: `VALIDATE CONSTRAINT tmax_ge_tmin`, then `SET NOT NULL`, each in a migration of its own.
::::

(course-databases-ch19-built-second-case)=
## A second case: rules in the code that writes

The station archive is loaded by a few scripts.
A monitoring system is written by many: a daily pipeline, a review app, analysts' notebooks.
The [plume watch](#course-databases-plume-watch) adds what that changes: the schema is declared once, in a data layer that is the only code allowed to write, and its rules are generated from the declarations.

**The models are the schema.**
Each table, column, key and constraint is declared once in Python; the DDL and the migrations are derived from it.

```python
class Candidate(Base):
    """What a detector flagged in a retrieval; upserted by component."""

    __tablename__ = "candidate"
    __table_args__ = (
        CheckConstraint("score BETWEEN 0 AND 1", name="score"),
        UniqueConstraint("retrieval_id", "model_version_id", "component"),
        {"schema": "obs"},
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    retrieval_id: Mapped[int] = mapped_column(ForeignKey("obs.retrieval.id"))
    model_version_id: Mapped[int] = mapped_column(
        ForeignKey("lineage.model_version.id")
    )
    component: Mapped[int]
    score: Mapped[float] = mapped_column(REAL)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
```

**Naming conventions** give every constraint a predictable name, so a later migration can drop it by name on every machine.
**Server defaults** (`server_default=`) hold for every writer; a Python-side `default=` only for rows the ORM writes.

**A migration is reviewed, then tested.**
Autogenerate turns a renamed `score` into a dropped column and an empty new one; a person edits the draft into a rename.
In CI, the migrations run on an empty database and the result is compared with the models, so the two cannot drift: geoapps does this as its gate A1 ([geoapps' data model](https://github.com/jejjohnson/geoapps/blob/main/docs/design/03-data-model.md)).

(course-databases-ch19-built-gave)=
## What the chapter gave back

The archive's tables now refuse what is impossible, keep what is doubtful with a verdict beside it, and change behind a contract readers can rely on.
[Chapter 13](#course-databases-ch13) builds the analytical views on top of the contract; [chapter 25](#course-databases-ch25) hands them to the apps.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch19)) and the concept docs folded into the course earlier the same day: "Relational records", chapter 3 (constraints are rules), "ORMs and the data layer", chapters 3–5 (declaring models, what stays SQL, migrations), and the plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
The build ran on PostgreSQL 16.15 with illustrative readings; the table in the build section is its output. The exercise solutions and the second case's Python (SQLAlchemy 2.0, not checked against a version) were not run.
:::

---
title: "Data quality, constraints and schema evolution: rules at the door"
subtitle: "GeoStack · Databases · chapter 19, built · 11 December 2026"
short_title: "19 · Constraints, built"
description: "The nineteenth chapter of the databases course, built. It starts from three accidents in one year of the station archive (a monthly mean of −65 °C, a quality check that deleted the evidence, and a dashboard broken by a renamed column) and teaches the rules a database can enforce for every writer: constraints from a range check to one reference series per station-day, NULL instead of sentinels, quality verdicts kept as rows, and schema changes made in steps behind a view that readers rely on. Every step runs on PostgreSQL 16, and one of them failed in a way worth teaching."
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
It takes the card for [data quality, constraints and schema evolution](#course-databases-ch19) and works through it on the course's station archive, starting from three accidents that each came from a rule nobody had written down.
Along the way we put those rules into the database as constraints, keep quality judgements as rows beside the readings, and change the schema in steps that never break the people reading it.

+++

:::{important} TL;DR
- A rule that lives only in application code holds until the first script or notebook that skips the application, whereas a constraint holds for every writer and fails at the moment it is broken.
- Missing values are NULL, never −999. A sentinel looks like a temperature to every average, and a range check refuses it; a `CHECK` lets NULL through, so whether a column may be missing is a separate decision.
- A quality verdict is a row beside the reading (the test, the verdict, who decided and when), and the reading stays as it was measured.
- The schema changes in steps (add the new shape, fill it, move the readers, then remove the old shape), and readers depend on a view with named columns, which is the contract.
- A rule added `NOT VALID` still checks every old row you update, so in the build a backfill failed on a reading from 1963 until the rows with an open verdict were left out.
:::

(course-databases-ch19-built-problem)=
## The problem: three accidents in one year

In one year of the station archive, three things go wrong.
In February a monthly mean Tmax for July 1971 at one station comes out at −65 °C, because three missing days in an old file had been written as −999 and loaded as temperatures (28 days near 35 °C and three at −999 average to about −65).
In May a well-meant quality script finds a 1963 reading whose maximum is below its minimum, decides it is a transcription error, and overwrites it with an interpolated value, so nobody can later check what the paper record actually said.
And in October somebody renames the column `tmax` to `tmax_c` to make the unit clear, and the health service's dashboard, which reads `tmax`, shows an empty map until someone asks why.

These look like three different problems, but they have one cause.
Each was a rule that everybody knew (temperatures are physical, the original reading is evidence, readers depend on column names) and that nobody had told the database.
So the question for this chapter is which rules the database can enforce for every writer, how to judge a reading without destroying it, and how to change a schema without breaking the people who read it.

The station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 2 (*Records*) ([](#tbl-course-databases-stages)).
It builds on the tables of [chapter 2](#course-databases-ch2-built) and the history of [chapter 18](#course-databases-ch18-built), and its rules protect every later chapter's queries.

(course-databases-ch19-built-rules)=
## Rules at the door

A rule written only in application code holds until the first script, notebook or `psql` session that skips the application, and then it fails quietly, months later, in a report.
A rule written as a **constraint** holds for every writer, forever, and fails loudly at the moment it is broken, which is the moment somebody can still fix it.
So the first move is to give the readings table the rules we already believe:

```python
# Shapes: one row per (s, d, p, h): station, day, provider, sensor height

# the rules on the table   [°C]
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
    -- at most one reference series per (s, d), whatever the provider
    CREATE UNIQUE INDEX obs_daily_one_primary
        ON qc.obs_daily (station_key, date) WHERE is_primary;
    """)
```

The two `CHECK` constraints are the simplest rung: a plausible daily maximum in Spain is between −30 and 50 °C, so the −999 that broke February's mean is refused at the door, and in the build the insert fails with a check violation.
A missing day is written as NULL instead, and that is accepted, because a `CHECK` only fails when its condition is false and a comparison with NULL is neither true nor false.
This surprises people, and it means that whether a value may be missing is a separate decision, written as `NOT NULL` or not; here we allow it, since old archives do have missing days.

The `UNIQUE` constraint says that a station, day, provider and sensor height identify one reading.
The height is often not reported, though, and in a plain `UNIQUE` two NULLs are not equal to each other, so two identical rows with no height would both get in.
PostgreSQL 15 added `NULLS NOT DISTINCT` for exactly this case, and in the build the second copy of an ECA&D reading with no height is refused.

The last rule is subtler.
AEMET and ECA&D both publish many of the same series, and we keep both, but on any day at most one of them is the reference series that reports use.
A plain `UNIQUE` cannot say "at most one of a kind", whereas a **partial unique index** can, since it only applies to the rows that match its `WHERE`.
In the build a second primary series for the same station-day is refused while any number of non-primary ones are accepted.

There are two more rungs we have already met: a foreign key (a reading's station exists) and an exclusion constraint (one site per station per day, in [chapter 18](#course-databases-ch18-built-valid)).
Together they cover most of what an archive needs, and the usual practice is to have both the constraint and a friendly check in the application, so that a person sees a helpful message before they ever see a database error.

(fig-course-databases-ch19-built-ladder)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch19/ladder-light.svg
:class: gs-only-light
:alt: The ladder of constraints, from a check on one value at the bottom to an exclusion constraint over time ranges at the top, each with its SQL and what the build tried: a −999 refused and a NULL accepted by the range check; a new row with its maximum below its minimum refused and the 1963 row kept with a suspect verdict; a duplicate row with no height refused; a second primary series refused; a reading for a missing station refused by the foreign key; an overlapping site refused by the exclusion constraint.
```

```{image} ../images/course_databases_ch19/ladder-dark.svg
:class: gs-only-dark
:alt: The ladder of constraints, from a check on one value at the bottom to an exclusion constraint over time ranges at the top, each with its SQL and what the build tried: a −999 refused and a NULL accepted by the range check; a new row with its maximum below its minimum refused and the 1963 row kept with a suspect verdict; a duplicate row with no height refused; a second primary series refused; a reading for a missing station refused by the foreign key; an overlapping site refused by the exclusion constraint.
```
:::

:::{div}
:class: gs-figcap
The ladder of constraints on the readings table. Each rung sees more of the data than the one below it, from one value, to one row, to other rows, to a subset of rows, to another table, to ranges over time, and the chips are what the build tried at that rung and what the database did. Rung 6 ran in [chapter 18](#course-databases-ch18-built-valid); rung 5 is shown as the rule it enforces.
:::
::::

(course-databases-ch19-built-verdicts)=
## Judging a reading without destroying it

The May accident needs a different idea, because the 1963 reading is not impossible in the way −999 is.
A maximum below the minimum is almost certainly a transcription error, but "almost certainly" is a judgement, made by someone at some time, and it may be revised.
So we want two things at once: a rule that stops new readings like it, and a record of our doubt about the old one that leaves the reading itself alone.

The rule is `tmax >= tmin`.
Adding it to a table that already holds the 1963 row fails, because PostgreSQL checks every existing row when a constraint is added.
Adding it as `NOT VALID` succeeds, and then only rows written from that moment on are checked:

```python
# T_max ≥ T_min for every new or updated row; old rows not yet checked   [°C]
with postgres.cursor() as cur:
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
```

After this, a new reading with its maximum below its minimum is refused, and the 1963 reading has a verdict of `suspect` from the QC run of 11 December, while the reading itself is still 18.0 °C and 21.0 °C, exactly as it was loaded.
Queries now choose their own policy ("leave out `fail`", "flag `suspect`"), a curator can confirm or overturn the verdict with a new row, and the evidence is never lost.
A `flag` column on the reading is the simple version of the same idea, and it is fine for one test with no history; once there are several tests, or verdicts that change, a table of verdicts is much easier to live with.

(course-databases-ch19-built-evolution)=
## Changing the schema without breaking readers

The October accident is about the schema itself.
A schema is used by people who did not write it (a dashboard, a colleague's notebook, the health service's monthly extract), so changing it is a release, and the safe way to make one is in steps, often called **expand, then contract**.
First we add the new shape beside the old one, then we fill it, then we move the readers, and only in a later change do we remove the old shape, so that every step is safe for whatever code is running at that moment.

The readers' side of this is a **contract**: they query a view with named columns, not the table.
Here the contract is `tmax_daily`, and the change we want is a new daily mean $\bar T = (T_{\max} + T_{\min})/2$, where $T_{\max}$ and $T_{\min}$ are the day's maximum and minimum:

```python
# the contract readers use: named columns   [°C]
with postgres.cursor() as cur:
    cur.execute("""CREATE VIEW qc.tmax_daily AS
        SELECT station_key, date, tmax FROM qc.obs_daily WHERE is_primary""")

    # expand: T̄ nullable, so writers that know nothing of it keep working   [°C]
    cur.execute("ALTER TABLE qc.obs_daily ADD COLUMN tmean real")

    # backfill T̄ = (T_max + T_min) / 2, leaving rows with an open verdict alone   [°C]
    cur.execute("""
    UPDATE qc.obs_daily o SET tmean = (tmax + tmin) / 2
    WHERE tmean IS NULL AND NOT EXISTS (
        SELECT 1 FROM qc.verdict v
        WHERE (v.station_key, v.date, v.provider) = (o.station_key, o.date, o.provider)
          AND v.verdict <> 'pass')""")

    # the contract grows at its end
    cur.execute("""CREATE OR REPLACE VIEW qc.tmax_daily AS
        SELECT station_key, date, tmax, tmean FROM qc.obs_daily WHERE is_primary""")
```

The nullable column means an old writer that knows nothing about `tmean` keeps working, and in the build its insert is accepted.
The backfill is where the build surprised us.
The first version updated every row, and it failed with a check violation on the 1963 reading: a constraint added `NOT VALID` skips old rows only until one of them is updated, and a backfill updates all of them.
So the backfill above leaves out the rows that still have an open verdict, and those keep a NULL mean until a curator decides about them.

The view then grows at its end, which `CREATE OR REPLACE VIEW` allows.
What it does not allow is renaming or dropping a column that is already there, and in the build trying to rename `tmax` to `tmax_c` in place is refused (`cannot change name of view column`), which is precisely the protection the October dashboard needed.
A breaking change is therefore a new view (`tmax_daily_v2`) that readers move to in their own time, and the old one is removed only when nothing reads it.

Each of these steps is a **migration**: a small, ordered and reviewed script that takes the database from one version to the next, applied in the same way on a laptop, in CI and in production.
A tool like Alembic can draft migrations from the difference between the code's models and the live database, but a person has to read every draft, since no tool can tell a renamed column from a dropped column and a new empty one.
Some of the schema is also behaviour rather than structure (triggers, functions, views, grants), and those objects have to be registered and migrated with the tables, or they slowly differ between machines.

(course-databases-ch19-built-tradeoffs)=
## Choosing where a rule lives

A constraint holds for every writer and documents itself, whereas its errors are database errors that an app must translate for people, and it is rigid when the rule is still being worked out.
A trigger can express anything (including rules about other tables), whereas it is hidden behaviour that is slower and harder to test.
A check in application code gives friendly messages and is easy to change, whereas it is broken by the first writer that skips the application.
And a validation step in the pipeline can check whole files and distributions, which no constraint can, but only for the writers that run it.

For a shared archive I would put every rule about a single row into a constraint, check the same rules in the loader so people get good messages, and keep the validation of whole files (distributions, units, completeness) in the pipeline, where it belongs.

(course-databases-ch19-built-pitfalls)=
## Where it goes wrong

The backfill is the first pitfall, because it is the one this chapter actually hit.
`NOT VALID` means "not yet checked on old rows", not "never checked on them".
So before a backfill touches old rows, record verdicts for the ones that break the rule and either fix them or leave them out, and finish with `VALIDATE CONSTRAINT` once they are resolved.

Sentinels that pass are the second.
−999 is refused by a sensible range, but 99.9, another common sentinel for a missing maximum, sits inside a careless range like −50 to 100, so make the range physical and load missing values as NULL.

Overwriting a suspect value is the third, and it is the May accident.
Replacing a reading with an interpolated one, or deleting it, leaves no evidence of what was measured, whereas a verdict beside it keeps both the doubt and the data.

Renaming a column readers use is the last, and it is the October one.
The dashboard breaks at its next refresh and nobody notices until someone asks why the map is empty, so rename behind a new view and remove the old one only when nothing reads it.

(course-databases-ch19-built-exercises)=
## Exercises

::::{exercise} Which constraint?
:label: ex-course-databases-ch19-built-which
State each rule as a constraint and say which rung it is: (a) a reading's provider is one of the providers table's rows; (b) at most one homogenised version is current for each station-day; (c) a station's elevation is between −10 and 3,500 m; (d) a reading's flag is `ok` unless its quality verdict is `fail`.
::::

::::{solution} ex-course-databases-ch19-built-which
:class: dropdown
(a) is a foreign key, `REFERENCES provider`. (b) is a partial unique index on (station, date) `WHERE is_current`, or, when versions carry recorded ranges, the exclusion constraint of [chapter 18](#course-databases-ch18-built-recorded). (c) is a `CHECK` on one column. (d) is about two tables, so no `CHECK` can state it; it is better as a view that derives the flag from the verdicts, which also avoids storing the same fact twice.
::::

::::{exercise} Tenths of a degree
:label: ex-course-databases-ch19-built-tenths
An older provider file stores Tmax in tenths of a degree (`407` for 40.7 °C). Which constraint catches a file loaded without conversion, and which does not? What would you add so the unit is checked at the door?
::::

::::{solution} ex-course-databases-ch19-built-tenths
:class: dropdown
`tmax_range` catches most of it, since 407 is above 50. Winter days slip through, though: 12 tenths (1.2 °C) passes as 12 °C, and a range cannot tell units apart where their ranges overlap. So the unit has to travel with the data (a `source_unit` on the provider or on the loaded file's row), the loader converts, and the pipeline validates each file's distribution before loading (its median against the station's climatology, say), since a constraint only ever sees one row.
::::

::::{exercise} Make Tmean required
:label: ex-course-databases-ch19-built-required
After the build, `tmean` is nullable and the 1963 row has none. Plan the steps to make `tmean` `NOT NULL`, and say what happens to the suspect row.
::::

::::{solution} ex-course-databases-ch19-built-required
:class: dropdown
`NOT NULL` needs every row to have a value, so the 1963 row needs a decision first. A curator either corrects it, as a new reading version with its history ([chapter 18](#course-databases-ch18-built)), or confirms the verdict as `fail`. A failed reading has no meaningful mean, so in that case `tmean` stays nullable and the contract view leaves failed rows out instead. Once every row that should have a value has one, run `VALIDATE CONSTRAINT tmax_ge_tmin` and then `SET NOT NULL`, each in a migration of its own.
::::

(course-databases-ch19-built-second-case)=
## A second case: rules in the code that writes

The station archive is loaded by a few scripts.
A monitoring system is written by many (a daily pipeline, a review app, analysts' notebooks), and the [plume watch](#course-databases-plume-watch) shows what that changes: the schema is declared once, in a data layer that is the only code allowed to write, and the constraints and migrations are generated from those declarations.

In that style each table is a model, and its rules sit on it:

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

Two details matter as much as the constraints.
A naming convention gives every constraint a predictable name, so a later migration can drop it by name on every machine, and a server-side default (`server_default=`) holds for every writer, whereas a Python-side `default=` only applies to rows the ORM itself writes.
The migrations are then tested in CI by running them on an empty database and comparing the result with the models, so the two cannot drift apart; geoapps does exactly this as its gate A1 ([geoapps' data model](https://github.com/jejjohnson/geoapps/blob/main/docs/design/03-data-model.md)).
So the rules are the same as for the station archive, and the difference is only that they are written once, in code, where every writer has to pass through them.

(course-databases-ch19-built-gave)=
## What the chapter gave back

The archive's tables now refuse what is impossible, keep what is doubtful with a verdict beside it, and change behind a contract that readers can rely on.
[Chapter 13](#course-databases-ch13) builds the analytical views on top of that contract, and [chapter 25](#course-databases-ch25) hands them to the apps.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch19)) and the concept docs folded into the course earlier the same day: "Relational records", chapter 3 (constraints are rules), "ORMs and the data layer", chapters 3 to 5 (declaring models, what stays SQL, migrations), and the plume-watch example ([](#course-databases-plume-watch)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran on PostgreSQL 16.15 with illustrative readings, and the results quoted are its output (including the failed backfill). The exercise solutions and the second case's Python (SQLAlchemy 2.0, not checked against a version) were not run.
:::

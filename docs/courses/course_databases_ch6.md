---
title: "Model runs and states: verifying a summer of forecasts"
subtitle: "GeoStack · Databases · chapter 6, built · 11 December 2026"
short_title: "6 · Model runs, built"
description: "The seventh chapter of the databases course, built. It starts from a verification of a summer of ensemble Tmax forecasts whose one-day error came out at 1.89 °C instead of 1.10 °C because forecasts were joined to observations on their run date rather than their valid date; and it teaches model runs on the station archive: runs, members and lead times as dimensions, initialisation against valid time, a run catalogue with the arrays kept elsewhere, matchup tables, verification lead by lead, ensembles verified as ensembles, and matchup windows fixed before the scores are seen. Every step runs with DuckDB on 460,000 illustrative forecast rows."
label: "course-databases-ch6-built"
date: "2026-12-11"
keywords: ["databases", "forecasts", "ensembles", "lead time", "valid time", "matchups", "verification", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The seventh chapter of the [databases](#course-databases) course, built.
It takes the card for [model runs and states](#course-databases-ch6) and works through it on the Spanish station archive, starting from a forecast verification whose errors looked plausible and were measuring the wrong thing.
Along the way we catalogue runs, give every forecast value its valid time, pair forecasts with observations in a matchup table, verify lead by lead, treat the ensemble as an ensemble, and fix the matchup window before looking at any score.

+++

:::{important} TL;DR
- A forecast value has a run (initialisation) time, a member and a lead time, and its **valid time** is run time plus lead; on any day of the summer, 10 different runs forecast it.
- Joining forecasts to observations on the run date instead of the valid date gave a one-day error of 1.89 °C instead of 1.10 °C, and a curve that still rose with lead, so nothing looked wrong.
- Verified lead by lead, the member error grew from 1.10 °C at one day to 5.15 °C at ten, and the ensemble mean's from 0.92 to 4.25 °C.
- The ensemble's spread (1.66 °C at five days) was well below the ensemble mean's error (2.33 °C), so it is under-dispersive; averaging members before verifying hides that and makes the forecast look 1.22 times better than any member.
- Widening the matchup window from the same day to ±1 and ±2 days tripled and quintupled the pairs at three days' lead and raised the error from 1.98 to 2.36 and 2.45 °C, which is why the window is fixed before the scores are seen.
:::

(course-databases-ch6-built-problem)=
## The problem: a plausible error that measured the wrong thing

In autumn 2022 the team verified a summer of ensemble forecasts of daily Tmax at 50 stations, to decide whether the forecasts could warn health services of heatwaves.
The first table of results looked reasonable: an error of about 1.9 °C at one day's lead, rising steadily to 5.6 °C at ten days.
A colleague who knew the model said its one-day error should be nearer 1 °C.
We looked at the verification query.
It had joined each forecast to the observation on its run date, so a forecast issued on 14 July for 15 July was compared with what happened on 14 July.
What the table measured was roughly how much the weather changes from one day to the next plus the forecast's error.

The card puts it plainly: a forecast is not one map but a family (every run, every member, every lead time), and a model is only checked by pairing its states with what was observed at the same place and time.
Getting "the same time" right is the whole difficulty, because each forecast value has two times, and a verification that uses the wrong one produces numbers that look like skill.
So the question for this chapter is how to store a family of forecasts so that every value knows when it is for, and how to pair and score them honestly.

The Spanish station archive is the course's running example ([](#course-databases-running-example)), and this chapter serves stage 3 (*Grids*) ([](#tbl-course-databases-stages)).
It builds on [chapter 4](#course-databases-ch4-built) for station series and [chapter 5](#course-databases-ch5-built) for cubes and extraction.
The forecasts are illustrative (92 daily runs from June to August 2022, 10 members, leads of 1 to 10 days, already extracted at 50 stations, with an error that grows with lead and a part shared by all members), and every number below comes from running the queries with DuckDB 1.5.

(course-databases-ch6-built-runs)=
## Runs, members, leads and valid time

A **run** is one execution of a model from one initialisation time; a **member** is one of the ensemble's perturbed copies of that run; a **lead time** is how far ahead of the initialisation a value is.
So a forecast value is indexed by (run time r, member m, lead ℓ), and the time it describes is its **valid time**,

```{math}
:label: eq-course-databases-ch6-built-valid
v = r + \ell
```

where v, r and ℓ are times (ℓ a duration).
Intuitively, the run time says when the forecast was made and the valid time says what day it is about; many runs are about the same day, made from further and further away.
In the build, every summer day was forecast by 10 different runs, from 1 to 10 days ahead.

Analyses and reanalyses fit the same scheme: an analysis is a run at lead zero, a reanalysis is a long series of analyses made later with one fixed model, and a forecast is a run with leads.
The arrays themselves (each run's fields over the grid) stay in array storage as in [chapter 5](#course-databases-ch5-built).
The database keeps a **run catalogue**, one row per run and variable with its path, members and leads, so "which runs forecast 15 July?" is a query on a small table rather than a search through files.

```python
# Shapes: N_r = 92 runs × M = 10 members × L = 10 leads × N_s = 50 stations

# one row per run and variable; the arrays stay where they are
duckdb.sql(
    "CREATE TABLE run AS SELECT run_time, variable, path, n_members, n_leads FROM cat_df"
)

# v = r + ℓ, computed once and stored with every value
duckdb.sql("""
    CREATE TABLE forecast AS
    SELECT *, run_time + to_hours(lead_hours) AS valid_time FROM fc_df""")
```

The catalogue had 92 rows and the forecast table 460,000, the extracts of every run, member and lead at the 50 stations.

(course-databases-ch6-built-matchup)=
## Matchups and verification by lead

A **matchup** pairs a model value with an observation of the same quantity at the same place and valid time, and a **matchup table** stores those pairs, with the forecast's run, member and lead and the error e = f − o.
Verification is then aggregation over the matchup table.
We do it lead by lead, because skill falls with lead and an average over all leads describes no forecast anyone uses:

```python
# matchup: forecast ⋈ observation on (station, valid date); e = f − o   [°C]
duckdb.sql("""
    CREATE TABLE matchup AS
    SELECT f.run_time, f.member, f.lead_hours // 24 AS lead_d, f.station_id,
           f.tmax_fc, o.tmax, f.tmax_fc - o.tmax AS err
    FROM forecast f JOIN tmax o
      ON o.station_id = f.station_id AND o.date = CAST(f.valid_time AS DATE)""")

# RMSE_ℓ = √( mean over pairs at lead ℓ of e² )   [°C]
duckdb.sql(
    "SELECT lead_d, sqrt(avg(err * err)) AS rmse, avg(err) AS bias FROM matchup GROUP BY 1"
)
```

Each lead had 46,000 pairs (92 runs, 10 members, 50 stations).
The members' root-mean-square error grew from 1.10 °C at one day to 2.84 °C at five and 5.15 °C at ten, with a warm bias near 0.3 °C at every lead.
When we joined on the run date instead, the same query gave 1.89 °C at one day and 5.61 °C at ten: worse everywhere, still rising with lead, and plausible enough to have gone into a report.

(fig-course-databases-ch6-built-skill)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_databases_ch6/skill-light.svg
:class: gs-only-light
:alt: Error against lead time from 1 to 10 days for four series. The member root-mean-square error rises from 1.10 to 5.15 °C. The ensemble mean's error is lower, from 0.92 to 4.25 °C. The ensemble spread is lower still, from 0.61 to 2.98 °C. The error from joining on the run date instead of the valid date starts at 1.89 °C and rises to 5.61 °C, above the members everywhere.
```

```{image} ../images/course_databases_ch6/skill-dark.svg
:class: gs-only-dark
:alt: Error against lead time from 1 to 10 days for four series. The member root-mean-square error rises from 1.10 to 5.15 °C. The ensemble mean's error is lower, from 0.92 to 4.25 °C. The ensemble spread is lower still, from 0.61 to 2.98 °C. The error from joining on the run date instead of the valid date starts at 1.89 °C and rises to 5.61 °C, above the members everywhere.
```
:::

:::{div}
:class: gs-figcap
A summer of forecasts verified lead by lead, as the build computed it. The wrong join looks like a slightly worse forecast, not like a mistake; the spread below the ensemble mean's error says the ensemble is too confident.
:::
::::

(course-databases-ch6-built-ensemble)=
## An ensemble is verified as an ensemble

An ensemble says two things: its mean is the best single guess, and its **spread** (the members' standard deviation) is how uncertain the model thinks that guess is.
We check both against the observations, and separately.
At five days the ensemble mean's error was 2.33 °C, smaller than a member's 2.84 °C.
Averaging the members cancels the parts they disagree on.
Its spread was 1.66 °C, well below 2.33, so the ensemble was **under-dispersive**: the real outcome fell outside the members more often than their spread suggests, which is common and is what calibration corrects.

Averaging the members before storing or verifying throws the second message away.
The averaged forecast has no spread to check.
Verifying it as if it were a single model run makes it look 1.22 times better than any member, which it is not, since nobody can issue a forecast that is the average of a future they did not know.
So the matchup table keeps every member, and the ensemble mean and spread are aggregates computed from it, never stored instead of it.

(course-databases-ch6-built-window)=
## The matchup window is fixed first

Pairing a forecast with an observation on exactly the same day is the strict choice.
A wider **matchup window** (the observation within ±1 day of the valid time, say) gives more pairs, which matters for sparse observations such as satellite overpasses, and adds error from comparing different moments.
At three days' lead, the same-day window gave 46,000 pairs and an error of 1.98 °C, ±1 day gave 138,000 pairs and 2.36 °C, and ±2 days gave 230,000 pairs and 2.45 °C.
Each choice is defensible, and each gives a different score, so the window, like the collocation in [chapter 5](#course-databases-ch5-built-extract), is decided and written down before the scores are seen; choosing it after is picking the answer.

(course-databases-ch6-built-tradeoffs)=
## Choosing how to index

Indexing forecasts by initialisation time suits archiving, since a run is written once and read as a unit, whereas indexing by valid time suits verification, since every question pairs values for one day.
Storing valid time beside run time on every row costs a column and makes both queries direct.
Keeping every member in the matchup table keeps the ensemble's information, whereas it multiplies the rows by the ensemble size.
For the station archive I would keep the arrays by run in Zarr, a run catalogue in the database, and an extracted forecast table at stations with run time, member, lead and valid time on every row, verified lead by lead with windows fixed in advance.

(course-databases-ch6-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: joining on initialisation time instead of valid time, which raised the one-day error from 1.10 to 1.89 °C and still produced a curve that rose with lead, so nothing looked broken.

The classic mistake is averaging ensemble members before verifying, which hides the spread and makes the forecast look 1.22 times better than any member.

Another is a matchup window chosen after seeing the scores, since the window moved the three-day error between 1.98 and 2.45 °C.

The last is verifying over all leads at once, which averages a forecast that is good at one day with one that is poor at ten into a number that describes neither.

(course-databases-ch6-built-exercises)=
## Exercises

::::{exercise} The forecasts for one day
:label: ex-course-databases-ch6-built-day
Write the query that returns, for station S07 and 15 July 2022, every run's ensemble mean and spread, ordered from the longest lead to the shortest. What should the result look like for a good forecast system?
::::

::::{solution} ex-course-databases-ch6-built-day
:class: dropdown
Filter the forecast table on station and `CAST(valid_time AS DATE) = DATE '2022-07-15'`, group by `run_time` and `lead_hours`, and select `avg(tmax_fc)` and `stddev_samp(tmax_fc)`, ordered by `lead_hours DESC`. For a good system the means converge towards the observed value and the spreads shrink as the lead shortens, and the observation falls within the members at most leads. This query was not run.
::::

::::{exercise} Persistence as a baseline
:label: ex-course-databases-ch6-built-persistence
Persistence forecasts that tomorrow equals today. Compute its RMSE by lead from the observation table alone, and say how it relates to the wrong join in this chapter.
::::

::::{solution} ex-course-databases-ch6-built-persistence
:class: dropdown
For lead ℓ days, pair each observation with the same station's observation ℓ days later: a self-join of `tmax` on station and `o2.date = o1.date + ℓ`, then the RMSE of `o1.tmax − o2.tmax`. The wrong join compared each forecast with the observation on its run date, which is the persistence comparison with the forecast's own error added, which is why its numbers looked like a plausible but weaker forecast. Any forecast worth issuing should beat persistence at short leads.
::::

::::{exercise} Satellite matchups
:label: ex-course-databases-ch6-built-satellite
A land-surface temperature product is available once a day at about 10:30 local time, and the forecasts are of daily maximum. What should the matchup table record, and what window would you choose?
::::

::::{solution} ex-course-databases-ch6-built-satellite
:class: dropdown
The two quantities differ (a morning skin temperature against a daily maximum air temperature), so the matchup records both, with the overpass time and the forecast's valid day, and the analysis models the relation rather than calling the difference an error. The window should be the forecast's valid local day, and the choice (and any clear-sky filter on the satellite side) is fixed before scoring, since cloudy days are hot days less often and filtering them changes the sample.
::::

(course-databases-ch6-built-gave)=
## What the chapter gave back

The archive now keeps forecasts as families of runs, members and leads, with a catalogue of runs, a valid time on every value, and a matchup table that pairs them with the stations, verified lead by lead, with the ensemble kept whole and the matchup window decided in advance.
[Chapter 7](#course-databases-ch7) turns to data that moves (trajectories, swaths and footprints), and [chapter 13](#course-databases-ch13-built) has the window functions that verification queries lean on.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-databases-ch6)). The format is [](#design-built-chapters).
Every code block in the chapter's body ran with DuckDB 1.5 on illustrative forecasts and observations (92 runs, 10 members, 10 leads, 50 stations; the error model is made up so that error grows with lead and members share part of it). The figure is drawn by `docs/images/course_databases_ch6/make_svgs.py` from the build's scores. The exercise solutions were not run.
:::

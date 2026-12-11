---
title: "Observability and cost: four green days with nothing processed"
subtitle: "GeoStack · Orchestration · chapter 17, built · 11 December 2026"
short_title: "17 · Observability, built"
description: "The seventeenth chapter of the orchestration course, built. It starts from four days in October when the plume watch's catalogue credential had expired, discovery found nothing, and every dashboard stayed green because nothing had failed; and it teaches observability on the methane pipeline: health as views over the run records, coverage against an independent count, failure rate, latency, score drift before labels and rejection rate after them, alerts as rows of a rule table, structured logs that can be counted, and cost attributed to steps and products. Every step runs on 60 illustrative days of records in DuckDB."
label: "course-orchestration-ch17-built"
date: "2026-12-11"
keywords: ["orchestration", "observability", "monitoring", "alerts", "drift", "cost", "DuckDB"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The seventeenth chapter of the [orchestration](#course-orchestration) course, built.
It takes the card for [observability and cost](#course-orchestration-ch17) and works through it on the plume watch, starting from four days when the pipeline processed nothing and reported no failures.
Along the way we compute health as views over the run records, measure coverage against a count the pipeline did not make, watch the detector's scores drift before anyone labels them, write alerts as rows, count failures from structured logs, and put a price on every step and every detection.

+++

:::{important} TL;DR
- Counting only what the pipeline processed misses the failure that matters most: from 1 to 4 October discovery returned nothing, the failure rate was 0 and coverage was 0, and only a rule on coverage fired, on the first day.
- Health belongs in views over the run records, which are permanent and join with results, not in a table someone maintains.
- Score drift warns before labels do: after a provider's new processing baseline, the weekly 99th percentile of scores crossed its alarm in the first week, and the rejection rate on analysts' labels crossed its own 11 days later.
- Logs written as prose cannot be counted: grep found 9 of 26 timeouts, 2 of 9 corrupt granules and 1 of 4 out-of-memory errors that a structured `cause` field counted exactly.
- Cost attributed to steps shows where the money goes: the detector took 79 % of 103 € over 60 days, or 0.18 € per confirmed detection.
:::

(course-orchestration-ch17-built-problem)=
## The problem: green dashboards, empty archive

The plume watch runs every morning over the scenes the provider published for its sites, about two dozen a day.
On 1 October 2026 the service account it uses to search the provider's catalogue expired.
The search returned an empty list, which is a perfectly valid answer, so the flow processed nothing, failed nothing, and reported success.
The dashboard showed runs by status and a failure rate, and for four days both were reassuring: no failures.
On 5 October someone renewed the credential for an unrelated reason, the flow caught up a backlog, and the team only learned of the gap when an operator asked why a plume seen by another group on 2 October was not in the watch's records.

The card compares a pipeline's telemetry to a pilot's instruments, and the point of this story is that the instruments were working; they were measuring the wrong thing.
Everything on the dashboard was computed from what the pipeline did, and a pipeline that does nothing produces nothing to compute from.
So the question for this chapter is which signals tell us that the system is healthy, where they should live, how an alert should be written, and what each run costs.

The plume watch is the course's second example ([](#course-orchestration-plume-watch)), and this chapter serves stage 6 (*Serve*) ([](#tbl-course-orchestration-stages)).
It builds on [chapter 12](#course-orchestration-ch12) for schedules, on [chapter 16](#course-orchestration-ch16-built) for run records with one owner per value, and on [databases chapter 13](#course-databases-ch13-built) for the windows and quantiles the views use.
The 60 days of records are illustrative (24 scenes a day on average, a 2 % failure rate, the outage, a bad release on 15 and 16 October and a provider baseline change on 10 October), and every number below comes from querying them with DuckDB.

(course-orchestration-ch17-built-views)=
## Health is a view over the records

A system has two kinds of observation.
**Product observations** describe one result, its provenance from [chapter 16](#course-orchestration-ch16-built-ingredients).
**System observations** describe many runs: counts, failures, durations, distributions.
The orchestrator shows the live picture of the second kind (retries, logs, timings) and prunes it, whereas the records database keeps the permanent one, and following [chapter 16](#course-orchestration-ch16-built-owners)'s third rule, health is derived, a view over runs, never a table someone keeps up to date.

The view that would have caught October joins the runs to a count the pipeline did not make: the number of scenes the provider's catalogue lists for the watch's sites each day, queried separately (or estimated from the overpass schedule).

```sql
CREATE VIEW health AS
SELECT c.day, c.n_found,
       count(r.id)                                   AS n_runs,
       count(r.id) FILTER (WHERE r.status = 'failed') AS n_failed,
       -- failure rate = failed / runs   [–]
       coalesce(count(r.id) FILTER (WHERE r.status = 'failed') / nullif(count(r.id), 0), 0) AS failure_rate,
       -- coverage = runs / scenes the catalogue lists   [–]
       count(r.id) / c.n_found                       AS coverage,
       quantile_cont(r.latency_h, 0.9)               AS latency_p90_h,
       sum(r.cost_eur)                               AS cost_eur
FROM catalogue c LEFT JOIN run r USING (day)
GROUP BY c.day, c.n_found;
```

For 1 to 4 October the view gave a failure rate of 0 and a coverage of 0, with the catalogue listing 30, 26, 20 and 25 scenes.
The first number is what the team's dashboard showed and the second is what was true.
**Coverage** asks "did we see what was there?", **failure rate** "is something broken?", and **latency**, the time from acquisition to record, "how late are results?"; on 5 October, the day the flow caught up, the 90th percentile of latency crossed a day, which is the outage's other footprint.

(fig-course-orchestration-ch17-built-health)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_orchestration_ch17/health-light.svg
:class: gs-only-light
:alt: Two daily series over 60 days from 1 September 2026. The failure rate stays near zero apart from a spike to about 40 % on 15 and 16 October, and it is zero from 1 to 4 October. Coverage stays at one except from 1 to 4 October, when it drops to zero. Markers show the first day two alert rules fired - coverage on 1 October and failures on 16 October.
```

```{image} ../images/course_orchestration_ch17/health-dark.svg
:class: gs-only-dark
:alt: Two daily series over 60 days from 1 September 2026. The failure rate stays near zero apart from a spike to about 40 % on 15 and 16 October, and it is zero from 1 to 4 October. Coverage stays at one except from 1 to 4 October, when it drops to zero. Markers show the first day two alert rules fired - coverage on 1 October and failures on 16 October.
```
:::

:::{div}
:class: gs-figcap
Sixty days of the plume watch as two signals from the same view. The outage is invisible in the failure rate and unmissable in coverage, while the bad release in mid-October shows in the failure rate as it should.
:::
::::

(course-orchestration-ch17-built-drift)=
## Is the model still right? Drift and rejection

The pipeline can be healthy and the results wrong.
On 10 October the provider moved to a new processing baseline, the detector began to produce more candidates, and most of the new ones were not plumes.
Two signals catch this, one fast and one sure.

The fast one needs no labels.
Write Q₀.₉₉(w) for the 99th percentile of candidate scores in week w; a shift in Q₀.₉₉ at constant coverage hints at a change in the inputs or the model before anyone has looked at a single candidate.
In the build it was 0.59 to 0.66 for the first five weeks, 0.85 in the week of 5 October and above 0.92 after.
A rule "Q₀.₉₉ above 1.15 times its level over the first four weeks" fired in the week of 5 October, the week of the change.

The sure one needs labels.
For a detector version with N reviewed candidates and analyst decision dᵢ for candidate i, the **rejection rate** is

```{math}
:label: eq-course-orchestration-ch17-built-rejection
\hat{r} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{1}[d_i \neq \mathrm{plume}]
```

where 𝟙[·] is 1 when its condition holds and 0 otherwise.
Intuitively, r̂ rising against the same model's own first month is the clearest sign that it is degrading, since it is what the people who check its work say.
Its baseline in the build was 0.55, and labels arrive 5 to 14 days after the scene.
We wrote a rule over the last 14 days of candidates whose labels were known on the day it ran, firing at baseline + 0.15, fired on 22 October, at 0.71 on 126 labels.
That is 11 or more days after the drift rule, and it shows the trade between the two. Drift is early and ambiguous (a real change in emissions would move it too), whereas rejection is late and unambiguous, so I would alert on the first and act on the second.

(course-orchestration-ch17-built-alerts)=
## Alerts as rules

An alert is a rule: a signal, a threshold, a window and a channel.
Keeping rules as rows in a table, rather than as code in each dashboard, means they are reviewed, versioned and evaluated by one job after each daily flow.
An alert fires once per rule and window, keyed so that a rerun does not send it twice ([chapter 15](#course-orchestration-ch15-built-idempotent)).
We evaluated three rules on the 60 days of the view, each with a window of consecutive days:

```python
# Shapes: 60 days of the health view; three rules
rules = [
    ("coverage_low", "coverage < 0.8", 1),  # one day is enough
    ("failures_high", "failure_rate > 0.10", 2),  # two days running
    ("latency_late", "latency_p90_h > 24", 1),
]
```

Coverage fired on 1 October, the first day of the outage, and latency on 5 October, the day of the catch-up.
The failure rule, with its two-day window, ignored single bad days at the 2 % background and fired on 16 October, the second day of the bad release.
That is the point of a window: one bad day is noise, two in a row is a page.

(course-orchestration-ch17-built-logs)=
## Logs that can be counted

Logs are the third instrument, and the card's pitfall is logs written as prose.
Our failures were logged both ways, once as a sentence chosen by whichever code raised the error ("read timed out after 60 s", "deadline exceeded on GET", "CUDA out of memory") and once as a **structured** event, a JSON object with a fixed `cause` field.
Counting failures by cause from the structured events gave 26 timeouts, 9 corrupt granules and 4 out-of-memory errors.
Searching the prose for the obvious words found 9 timeouts, 2 corrupt granules and 1 out-of-memory error, because the same failure was worded five different ways by three libraries.
A dashboard built on the prose would have said timeouts were a third of what they were.

```python
# one event per scene outcome, with fields a query can group by
log.info(
    json.dumps(
        {
            "run": run_id,
            "event": "scene_failed",
            "cause": "timeout",
            "scene": scene_id,
            "recipe": h_chain,
        }
    )
)
```

Telemetry has a cost of its own, and it grows with the tasks.
One event per scene is about 10 kB a day for the watch; one debug line per pixel of a 1,000 × 1,000 scene is about 2 GB a day, for information nobody reads.
Log per scene and per step, sample anything finer (1 % of patches, say), and keep the per-pixel detail in the products themselves, where it belongs.

(course-orchestration-ch17-built-cost)=
## What it costs, and where

Cost is one more signal, and it should be attributed when it is spent rather than discovered when the bill arrives.
Each run records what it used (here a price per scene for each step: reading, retrieval, the detector on a GPU, and post-processing), so cost becomes a column of the health view and can be grouped by day, step, recipe or product.
Over the 60 days the watch spent 103.07 €: the detector 80.94 €, retrieval 13.88 €, reading 5.55 € and post-processing 2.70 €, with 0.55 € on runs that failed.
Divided by the 586 confirmed detections, that is 0.18 € per detection.

The breakdown is what makes a decision possible.
With the detector at 79 % of the spend, halving the retrieval's cost would save a few euros a month, whereas skipping the detector on scenes the cloud mask rejects outright would save a good fraction of the bill, and only a per-step attribution says so.

(course-orchestration-ch17-built-tradeoffs)=
## Choosing where observations live

Views over the records database join with results and are permanent, whereas dashboards then query the production database, which wants care with indexes or a replica.
The orchestrator's UI is live and free, whereas it is pruned and knows only about its own runs.
A metrics stack (Prometheus, OpenTelemetry) is real-time and standard, whereas it is another system with little domain context, so it cannot say what a plume or a site is.
An experiment tracker has familiar plots, whereas it is built for training, not operations.
For the plume watch I would keep health, drift and cost as views over the records and evaluate the rules after each flow.
I would send structured logs and the few real-time gauges (queue depth, in-flight scenes) to a metrics stack, and keep the orchestrator's UI for debugging today's run.

(course-orchestration-ch17-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: counting only what the pipeline processed.
If discovery silently returns nothing (an expired credential, a renamed collection), the failure rate is zero and every dashboard is green.
Coverage needs an independent count of what *should* have been found, the provider's catalogue queried separately or the historical overpass rate per site.

The classic mistake is logs written as prose, which the build showed counting a third of the timeouts.
Give every log line that someone will want to count a fixed event name and fixed fields.

Another is alerts without windows, which page on every blip of the 2 % background until people stop reading them, and alerts without keys, which page twice when a flow reruns.

The last is no cost attribution until the bill arrives, by which point a backfill that ran the detector on every cloudy scene of a year has already been paid for.

(course-orchestration-ch17-built-exercises)=
## Exercises

::::{exercise} Two alerts as rows
:label: ex-course-orchestration-ch17-built-rules
Design the failure and rejection-rate alerts as rows of a rule table: what each row stores, which query evaluates it, and when it is evaluated.
::::

::::{solution} ex-course-orchestration-ch17-built-rules
:class: dropdown
A rule row stores a name, the signal (`failure_rate`, `rejection_rate`), a scope (a recipe, a detector version), a threshold, a window (two days, fourteen days) and a channel. A data-layer function per signal evaluates it: the failure rate from the health view; the rejection rate from labels joined to candidates and model versions, over candidates whose labels are known on the evaluation day, compared with the same model's first-month rate. The orchestrator runs the evaluation after each daily flow, and an alert fires once per rule and window, keyed so that a rerun does not send it twice.
::::

::::{exercise} Coverage without a catalogue
:label: ex-course-orchestration-ch17-built-coverage
A provider has no searchable catalogue you can query independently. How else can the watch know how many scenes it should have found?
::::

::::{solution} ex-course-orchestration-ch17-built-coverage
:class: dropdown
From the orbit: a sun-synchronous sensor revisits each site on a known schedule, so the expected number of acquisitions per site and day follows from the orbit and the swath, and the historical rate per site (scenes found per week over the last year) is an empirical version of the same. Coverage is then runs over expected acquisitions, and a ratio far below its usual value (cloud aside, since a cloudy scene is still a scene) is the alarm. The point is that the denominator must come from somewhere the pipeline's own search cannot silence.
::::

::::{exercise} Cost per detection, honestly
:label: ex-course-orchestration-ch17-built-cost
Cost per detection fell from 0.18 € to 0.11 € in the week after the baseline change. Is the pipeline cheaper, and what should the dashboard show instead?
::::

::::{solution} ex-course-orchestration-ch17-built-cost
:class: dropdown
Probably not: the baseline change added candidates, and if "detections" counts candidates rather than confirmed plumes, the denominator grew with false positives and the ratio fell for the wrong reason. The dashboard should divide by confirmed detections (analysts' labels), shown with how many are still unlabelled, and show cost per scene beside it, which does not depend on what the detector thinks.
::::

(course-orchestration-ch17-built-gave)=
## What the chapter gave back

The plume watch now has health, drift and cost as views over its run records, coverage measured against a count it did not make, a drift signal that warns within a week and a rejection rate that confirms within two, alerts as windowed, keyed rows, logs that can be counted, and a price on every step and every detection.
[Chapter 21](#course-orchestration-ch21-built) adds the record of where the watch looked and saw nothing, which coverage and persistence both need.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-orchestration-ch17)) and its plume-watch dropdown "Observing the system", which this page absorbs. The format is [](#design-built-chapters).
Every query in the chapter's body ran on DuckDB 1.5 over 60 days of illustrative records drawn with NumPy (scenes, failures, latencies, scores, labels and prices are all made up for the build); the rule evaluation and the log counting ran in Python over the same records. The figure is drawn by `docs/images/course_orchestration_ch17/make_svgs.py` from the health view. The exercise solutions were not run.
:::

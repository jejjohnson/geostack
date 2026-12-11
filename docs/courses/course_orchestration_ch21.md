---
title: "Pipelines that read their own records: the looks where nothing was there"
subtitle: "GeoStack · Orchestration · chapter 21, built · 11 December 2026"
short_title: "21 · Own records, built"
description: "The twenty-first chapter of the orchestration course, built. It starts from a persistence estimate that said the basin's sources emit about a quarter of the time when they emit about a fifth, because the monitoring record counted the detection that discovered each source; and it teaches pipelines that read their own records on the methane pipeline: targets as a pinned, versioned table, every overpass written as a measurement whether anything was seen or not, discovery kept as the selection it is, and a new source's past backfilled from stored results. Every step runs on 400 simulated sources and a SQLite watchlist."
label: "course-orchestration-ch21-built"
date: "2026-12-11"
keywords: ["orchestration", "monitoring", "persistence", "selection bias", "watchlists", "backfill"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The twenty-first chapter of the [orchestration](#course-orchestration) course, built.
It takes the card for [pipelines that read their own records](#course-orchestration-ch21) and works through it on the plume watch's monitoring flow, starting from a persistence estimate that was too high for a reason nobody had written down.
Along the way we record every look at a known source, detected or not, condition the estimate on the look that discovered the source, pin the watchlist a run reads, and backfill a new source's past from what was already stored.

+++

:::{important} TL;DR
- A record of detections alone cannot estimate how often a source emits: every recorded look is a detection, so the naive rate is 1.0, and there is no denominator to fix it with later.
- Recording every overpass of every watched source (21,799 rows for a year, against 3,039 detections) gives the denominator, the valid looks, and an estimate of each source's duty cycle.
- Counting the discovery biases that estimate high: over 367 discovered sources the mean was 0.258 counting it and 0.225 conditioning on it, against a true 0.219; for sources discovered late in the year it was 0.287 against 0.071 and a true 0.063.
- A watchlist edited mid-run and read per scene gave a morning of 143 overpass rows that a rerun the next day gave as 147; pinned at the run's start it gave 138 both times.
- A source founded today has a past: 294 archived scenes covered it, and their overpass rows come from stored results, without running detection again.
:::

(course-orchestration-ch21-built-problem)=
## The problem: a persistence that was too high

Every week the plume watch estimates each known source's **duty cycle**, the fraction of looks on which it is emitting, and the analysis lane turns duty cycles and rates into annual totals.
In November an analyst compared the watch's duty cycles with a campaign that had flown the same sources with an aircraft every day for a month.
The watch's numbers were consistently higher, by about a fifth on average and by a factor of several for some recently discovered sources.
Nothing in the detection was wrong.
The difference came from which looks the estimate counted, and in particular from one look in every source's history: the one that discovered it.

The card's ship's lookout records "nothing sighted" as carefully as "smoke on the headland", and a log with only the sightings could not say how often the headland smokes.
A monitoring pipeline is not only a writer: it decides where to look from a table people edit, it records where it looked and saw nothing, and what it finds changes where it looks next.
So the question for this chapter is what a monitoring pipeline must record about its own looks, and how it must read that record back, for its estimates to mean what they say.

The plume watch is the course's second example ([](#course-orchestration-plume-watch)), and this chapter serves stages 2 (*Monitoring*), 4 (*Analysis*) and 5 (*Reprocess*) ([](#tbl-course-orchestration-stages)).
It builds on [chapter 12](#course-orchestration-ch12), on [chapter 15](#course-orchestration-ch15-built) for one transaction per scene, and on [chapter 16](#course-orchestration-ch16-built) for pinned identities; the statistics are those of [plumax's persistency page](#plumax-persistency), and the full case is the methane campaign's [monitoring flow](#campaign-methane-monitoring).
The sources are simulated (400 of them, each with its own true duty cycle, 72 looks a year, 65 % of looks clear enough to see, and an 80 % chance of detecting a source that is emitting on a clear look), and every number below comes from running the steps.

(course-orchestration-ch21-built-misses)=
## A miss is a measurement

A **look** (an overpass) at source k in scene s has three possible outcomes: the scene was not valid there (cloud, outside the swath, saturated), it was valid and nothing was detected, or it was valid and the source was detected.
Only the third produces a candidate, so a pipeline that writes only candidates keeps only the third.
For a duty cycle that is fatal.
With detections alone every recorded look is a detection, so the obvious rate is 1.0 for every source, and no later analysis can recover how many clear, empty looks there were, because they were never written down.

So monitoring writes one row per scene and covered source, whatever happened: whether the scene was valid there, why not if it was not, and the candidate it detected, if any.
Whether a source was detected on a look is then derived by joining to confirmed plumes, never stored, since a verdict can change ([databases chapter 8](#course-databases-ch8-built-verdicts)).
For the 367 sources the simulation discovered, a year of these rows came to 21,799, against 3,039 detections, about seven times as many rows, which is the card's trade-off: a row per scene and source buys the denominator.

With the rows in place, a source's duty cycle is estimated from its valid looks.
We write n_k for the number of valid looks at source k and d_k for the number of them with a detection.
Write q for the probability of detecting the source on a valid look when it is emitting; then

```{math}
:label: eq-course-orchestration-ch21-built-duty
\hat{p}_k = \frac{d_k}{q \, n_k}
```

where p̂_k estimates p_k, the fraction of looks on which source k emits.
Intuitively, the detections per clear look, corrected for the looks on which it was emitting and we missed it.
(A cloudy look says nothing either way, which is why the validity column matters as much as the detection column; plumax's thinned point process is the full version, with q depending on the conditions of each look.)

(course-orchestration-ch21-built-discovery)=
## The discovery is a selection

Now the bias.
A source enters the watch because a discovery scan detected it, so every watched source has at least one detection, the one that founded it, and that detection is there *because* the source was detected, not as a random look.
Counting it in d_k and n_k adds one success to a record that was guaranteed to have one.
That pushes p̂_k up, and it pushes it up most for sources with few looks after their discovery.
The card's example is the extreme case.
A source found on its only detection and then seen clear and empty on ten later looks has 1 detection in 11 if the discovery counts (about one day in eleven) and 0 in 10 if it does not (perhaps a one-off).

The fix is to **condition on the discovery**: estimate from the looks after the one that founded the source, which is why each source keeps the id of its discovery detection.
Over the 367 discovered sources, counting the discovery gave a mean duty cycle of 0.258, conditioning on it gave 0.225, and the true mean of the same sources was 0.219, so the bias fell from 18 % to 3 %.
For the 9 sources discovered late in the year, with 10 or fewer valid looks after their discovery, counting it gave 0.287, conditioning gave 0.071, and the truth was 0.063.
There is a second selection underneath.
The discovered sources' true mean (0.218) is above the whole population's (0.202), because frequent emitters are found first.
No estimate made only from discovered sources can see the 33 that were never found; that is a question for the discovery lane's own record of where it looked.

(fig-course-orchestration-ch21-built-looks)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_orchestration_ch21/looks-light.svg
:class: gs-only-light
:alt: A year of 72 looks at three simulated sources, one cell per look - grey for a cloudy look, white for a clear look with nothing detected, orange for a detection, and a ring around the detection that discovered the source. Looks before the discovery are faded, since the watch was not yet looking. Beside each row, the duty cycle estimated counting the discovery and conditioning on it, and the source's true duty cycle.
```

```{image} ../images/course_orchestration_ch21/looks-dark.svg
:class: gs-only-dark
:alt: A year of 72 looks at three simulated sources, one cell per look - grey for a cloudy look, white for a clear look with nothing detected, orange for a detection, and a ring around the detection that discovered the source. Looks before the discovery are faded, since the watch was not yet looking. Beside each row, the duty cycle estimated counting the discovery and conditioning on it, and the source's true duty cycle.
```
:::

:::{div}
:class: gs-figcap
Three sources' years of looks, as the simulation drew them. The watch's record starts at the ringed discovery; counting that look adds a detection the record was bound to contain, which matters little for a frequent emitter and a great deal for a source found late.
:::
::::

(course-orchestration-ch21-built-targets)=
## The watchlist is an input, so pin it

The flow decides where to look from the watchlist, a table that operators edit: a site's radius is widened, a source is retired, a new one is added after a discovery.
That makes the watchlist an input like the data and the model, and [chapter 16](#course-orchestration-ch16-built-ingredients)'s rule applies: a run must record exactly what it read.
Two designs do that.
Targets in git are reviewed by pull request and pinned by the commit, whereas every change needs a deploy.
Targets in a table are edited by operators directly, whereas the table must be versioned (rows with a validity range, closed and reopened on every change, as in [databases chapter 18](#course-databases-ch18-built)) and the flow must read it as of one moment.

We ran a morning of 30 scenes over a watchlist of 60 sources in SQLite, and at the sixteenth scene an operator widened eight sources' radius from 2 km to 6 km.
Read per scene, the morning wrote 143 overpass rows: the first fifteen scenes saw the old radii and the rest the new ones, so the run's rows came from two watchlists.
A rerun of the same morning the next day, reading the table as it now stood, wrote 147, so the archive could not say which version was right.
Read once at the start of the run, as of that moment, the morning wrote 138 rows, and a rerun pinned to the same moment wrote the same 138.
The pinned moment goes into the run's record, and tomorrow's run picks up the wider radii.

(course-orchestration-ch21-built-backfill)=
## A new source has a past

When a confirmed plume appears far from every known source, it founds a new one, which keeps the plume's id as its discovery.
The new source has a past: the archive holds every scene the watch processed before today, and some of them covered the new position.
Its overpass rows for those scenes can be written now, because the scenes' validity masks and candidates are already stored; nothing has to be detected again, only joined.

```python
# a confirmed plume far from every known source founds a new one
new_source = found_source(plume, discovery_plume_id=plume.id)

# backfill: past scenes that covered it, from stored masks and candidates
for past_scene in scenes_covering(new_source.position, before=plume.observed_at):
    write_overpasses(session, run_id, [overpass_row(past_scene, new_source)])
```

In the simulated archive of 5,000 scenes, 294 covered the new source's position.
Their rows are a spatial join over scene footprints and a lookup of stored masks, cheap next to detection.
They give the source a history from the start instead of from its discovery, which is what lets its first persistence estimate condition on the discovery and still have looks before it.
The weekly persistence fit itself is a run like any other: it reads the source's overpasses, conditions on the discovery, and writes its estimate with the window and the model version it used, so a plume retracted later lists the estimates to refit.

(course-orchestration-ch21-built-tradeoffs)=
## Choosing what to record

Recording detections only keeps tables small, whereas it biases rates and duty cycles high with no way to fix them later.
Recording every overpass costs a row per scene and source (seven times the rows here), whereas it gives unbiased inputs for persistence and the denominator a detector's recall needs.
Targets in git are reviewed and need a deploy to change, whereas targets in a table are edited by operators and must be versioned and pinned.
For the plume watch I would record every overpass with its validity and reason, keep the discovery id on every source, keep the watchlist as a versioned table read once per run, and backfill new sources from stored results.

(course-orchestration-ch21-built-pitfalls)=
## Where it goes wrong

The pitfall the build measured first is counting the discovery, which raised the mean duty cycle by 18 % and a late-found source's more than fourfold.
Keep the discovery's id and estimate from the looks after it.

The classic mistake is recording detections only, which no later analysis can undo.

Another is reading targets per scene, which mixes two watchlists in one run and makes a rerun disagree with the original.

The last is the training set built from detections alone.
It is selected on the outcome, so a detector trained and evaluated on it never sees the clear, empty looks, and its recall cannot be measured, since recall needs the looks where something was there and nothing was found.

(course-orchestration-ch21-built-exercises)=
## Exercises

::::{exercise} A retracted plume
:label: ex-course-orchestration-ch21-built-retract
A plume that founded source src-147 is retracted by an analyst three weeks later. What has to change in the records, and what has to be recomputed?
::::

::::{solution} ex-course-orchestration-ch21-built-retract
:class: dropdown
The verdict on the plume is a new row ([databases chapter 8](#course-databases-ch8-built-verdicts)), so the plume's history stays. The source's discovery id now points at a retracted plume: either the source is retired as of the retraction (a versioned row), or, if a later confirmed detection exists, that detection becomes its discovery and the conditioning moves to it. Every persistence estimate that conditioned on the retracted plume is listed by its stored inputs and refitted, and overpass rows stay as they are, since a look is a fact whatever it saw.
::::

::::{exercise} Recall from the record
:label: ex-course-orchestration-ch21-built-recall
Using only overpass rows and analysts' labels, how would you estimate the detector's recall on the watched sources, and why can a table of detections not do it?
::::

::::{solution} ex-course-orchestration-ch21-built-recall
:class: dropdown
Recall is detected emitting looks over all emitting looks, so it needs looks where the source was emitting and the detector missed it. A second source of truth supplies those (an aircraft overflight, another satellite on the same day, or an analyst reviewing a sample of valid looks without candidates); joined to the overpass rows by scene and source, each such look is a hit or a miss. A detections table has only the hits, so its recall is 1 by construction.
::::

::::{exercise} A new radius
:label: ex-course-orchestration-ch21-built-radius
An operator widens a site's radius from 2 km to 6 km. Which past overpass rows should change, and how does the pipeline produce them?
::::

::::{solution} ex-course-orchestration-ch21-built-radius
:class: dropdown
None of the past rows change, since they record what the watch looked at under the watchlist it read; the new version of the site's row starts now. If the team wants the wider radius applied to the past too, that is a backfill under a new watchlist version: the same spatial join over stored scenes as for a new source, writing rows that name the new version, so both histories exist and every estimate says which one it used.
::::

(course-orchestration-ch21-built-gave)=
## What the chapter gave back

The plume watch now records every look at every watched source with its validity, keeps each source's discovery as the selection it is, estimates duty cycles from the looks after it, reads a versioned watchlist once per run, and gives a new source its past from stored results.
These are the inputs [plumax's persistency page](#plumax-persistency) needs, and the methane campaign's [monitoring flow](#campaign-methane-monitoring) puts them into production.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-orchestration-ch21)), which already carried the concept doc's chapter 10. The format is [](#design-built-chapters).
Every number in the chapter's body comes from a NumPy simulation of 400 sources over 72 looks (duty cycles drawn from Beta(1.2, 5), validity 0.65, detection 0.8) and a SQLite watchlist of 60 sources over a morning of 30 scenes; the code block above is a sketch of the same steps, with helpers named but not shown. The figure is drawn by `docs/images/course_orchestration_ch21/make_svgs.py` from three of the simulated sources. The exercise solutions were not run.
:::

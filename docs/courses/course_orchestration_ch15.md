---
title: "Failure: a year of scenes, one corrupt granule and a hundred timeouts"
subtitle: "GeoStack · Orchestration · chapter 15, built · 11 December 2026"
short_title: "15 · Failure, built"
description: "The fifteenth chapter of the orchestration course, built. It starts from a basin study of 730 scenes that never once finished cleanly, because some read always timed out, and that counted nine scenes twice on the day it did; and it teaches failure on the methane pipeline: transient against permanent errors, retries with backoff and jitter, dead letters, atomic outputs, idempotent writes, and a schedule whose idea of done is a query over run records, so reruns, lookbacks and backfills are the same operation. Every step runs with pipekit-ops' Retry, SQLite and the file system."
label: "course-orchestration-ch15-built"
date: "2026-12-11"
keywords: ["orchestration", "failure", "retries", "backoff", "idempotence", "dead letters", "atomic outputs", "pipekit"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The fifteenth chapter of the [orchestration](#course-orchestration) course, built.
It takes the card for [failure: retries, idempotence and partial runs](#course-orchestration-ch15) and works through it on the methane basin study, starting from a study of 730 scenes that some timeout always broke and that double-counted the day it finished.
Along the way we sort errors into transient and permanent, retry the first with backoff and jitter, park the second in a dead-letter list, make outputs atomic and writes idempotent, and let a lineage query decide what is done.

+++

:::{important} TL;DR
- With a 1 % chance of a transient error per read, every one of 200 simulated studies of 730 scenes had at least one failure without retries, and none did with three attempts, since a scene then fails only with probability 0.01³ = 10⁻⁶.
- Retry what is transient (a timeout) and never what is permanent (a corrupt granule): the corrupt scene goes to a dead-letter list on its first attempt while the other 729 finish.
- A worker that dies after writing and before reporting success is retried, so its output is written twice: appending rows counted 9 scenes twice (738 rows for 729 scenes), and an upsert keyed by scene kept 729.
- A product written chunk by chunk leaves 3 of 8 chunks behind when the node dies; written to a temporary name and renamed, it is either all there or not there.
- Backoff without jitter sent all 200 rate-limited retries in the same 100 ms. Full jitter spread them over 62 windows, with at most 32 in any one.
:::

(course-orchestration-ch15-built-problem)=
## The problem: the study that never finished

The basin study covers ten Sentinel-2 tiles over the Permian for a year, 730 scenes, and each scene task reads its granule, runs the detection chain and writes its products.
Reads from the archive time out now and then, about one in a hundred, and one granule from tile 04 in August is truncated on the provider's side.
For its first month the study failed every single night.
It was never the same scene twice, and rerunning by hand always fixed it, so the team added a blanket retry around every task, and from then on the study finished, but the basin's total for August came out higher than the sum of its scenes.
A worker had died after writing a scene's rates and before telling the scheduler, the scheduler had retried the scene, and the rates were added again.

The card's sentence is that good systems expect failure, retry what is worth retrying and never count anything twice.
Each half is easy to get wrong in the direction the team did: no retries make every blip a failed study, and careless retries make the study finish with the wrong numbers.
So the question for this chapter is how a run of thousands of tasks survives failures without hiding them and without counting anything twice.

The basin study is the course's running example ([](#course-orchestration-running-example)), and this chapter serves stages 1 (*Discovery*) and 5 (*Reprocess*) ([](#tbl-course-orchestration-stages)).
It builds on [chapter 12](#course-orchestration-ch12) for schedules and backfills, on [chapter 13](#course-orchestration-ch13-built) for the content keys that make reruns cheap, and on [databases chapter 17](#course-databases-ch17-built), where retried loads met upserts.
The failure rates, delays and ids are illustrative, and every number below comes from running the steps with `pipekit_ops.Retry`, SQLite and the file system.

(course-orchestration-ch15-built-kinds)=
## Two kinds of failure

A **transient** failure goes away if you try again: a timeout, a dropped connection, a node pre-empted by the cloud, a rate limit.
A **permanent** failure does not: a truncated granule, a scene outside the study area, a bug that raises on every input of a certain shape.
The difference decides everything that follows.
So our first job is to make errors say which kind they are, as types rather than as strings, which pipekit's `Retry` then reads:

```python
# Shapes: 730 scene tasks; P(transient) = 0.01 per attempt; one corrupt granule


class Transient(ConnectionError): ...  # worth another attempt


class Corrupt(ValueError): ...  # never will be


# retry on Transient only, up to 3 attempts; wait = base · 2^(k−1) before attempt k   [s]
sturdy = pk.Retry(process_scene, attempts=3, base_delay=2.0, on=(Transient,))
```

Without retries, one run finished 723 scenes and failed 7: 6 timeouts and the corrupt granule.
That is not bad luck.
With failure probability p per task and N tasks, the chance that a study has at least one failure is

```{math}
:label: eq-course-orchestration-ch15-built-any
P(\text{any failure}) = 1 - (1 - p)^N
```

where p = 0.01 and N = 730, which gives 0.9993.
Intuitively, at this scale "something failed" is the normal state of a run, and the card's *scaling out* line follows from it: failure probability grows with the task count, so reliability has to grow with it.
We ran the study 200 times with different seeds, and all 200 had at least one transient failure without retries.

With three attempts on transient errors only, the same run finished 729 scenes after 736 attempts, and the only failure was the corrupt granule, tried once.
A scene now fails only if all three attempts fail, with probability p³ = 10⁻⁶, so a study of 730 expects 0.0007 transient failures, and none of the 200 seeded studies had one.
Retrying everything instead (`on=(Exception,)`) also finished 729 scenes, but tried the corrupt granule three times and waited through two backoffs for an answer that was never going to change; with real reads and minutes of backoff, a few hundred such granules in a backfill cost hours.

(course-orchestration-ch15-built-dead)=
## Dead letters: one failure is one scene

A permanent failure still has to go somewhere.
A **dead-letter list** records each task that failed for good, with its error, and lets the rest of the run carry on, so the corrupt granule from tile 04 becomes one row (`S2_04_051`, `Corrupt`, "truncated JP2 tile") while the other 729 scenes finish.
The run then ends as *succeeded with dead letters*, which is a different state from *failed*, and the dead letters are what a person looks at in the morning.

Two habits make the list useful.
Record the failure as a run of its own in the same records as the successes ([chapter 16](#course-orchestration-ch16-built)), with its error, so that "which scenes have never been processed" is the same query whatever went wrong.
And give each dead letter an owner and an exit.
We report a corrupt granule to the provider and retry it when they republish it, and a bug fix reruns the dead letters it caused.
pipekit's `Quarantine` is the soft version of the same idea inside one pipeline, returning a sentinel and logging instead of raising, so one bad patch does not abort a scene.

(course-orchestration-ch15-built-atomic)=
## Atomic outputs: all of it or none of it

A retry is only safe if the failed attempt left nothing behind that the retry, or a reader, could mistake for a result.
Products are often many objects (a Zarr array is a directory of chunks), and a node that dies part-way through writing leaves some of them.
We wrote a product of 8 chunks and killed the writer after the third: written in place, the product existed with 3 of its 8 chunks visible, and a reader that opened it got an array with holes and no error.

An **atomic** write makes the whole product appear at once or not at all.
On a file system that means writing to a temporary name and renaming it into place in one step, which is what pipekit's `DirectoryStore` does for every cache entry.
In object storage, where there is no rename, the equivalent is a commit in a transactional store such as Icechunk ([databases chapter 21](#course-databases-ch21)), or a manifest written last that readers trust instead of the listing.

```python
# readers see the old product or the new one, never part of one
temporary = path.with_name(path.name + ".tmp-7f3a")
write_chunks(temporary, chunks)
os.replace(temporary, path)  # one rename
```

Killed at the same point, the atomic writer left no product at all, only a temporary directory that the retry overwrites and a cleanup job deletes, which is the outcome a retry can handle.

(course-orchestration-ch15-built-idempotent)=
## Idempotent writes: retried, counted once

The August total was the harder failure, because nothing failed.
A task is **idempotent** when running it twice has the same effect as running it once, and a retry is only harmless for idempotent tasks.
Appending rows is not: a worker that writes and then dies before reporting success is retried by a scheduler that cannot know the write happened.

In the build, 9 of the 729 scenes crashed after writing on their first attempt.
Appending, the emissions table ended with 738 rows whose rates summed to 221,400 kg/h; upserting on the scene's key, it ended with 729 rows summing to 218,700 kg/h, the right answer (each illustrative scene carries 300 kg/h).

```sql
-- the write is keyed by what it is about, so a second write replaces the first
INSERT INTO emission (scene, rate) VALUES (?, ?)
ON CONFLICT (scene) DO UPDATE SET rate = excluded.rate;
```

Side effects need the same treatment, and they are the ones people notice.
A notification about plume P-2026-0412, sent by a task whose response timed out and that was retried, went out twice when sent plainly; recorded first in a table keyed by the plume (`INSERT … ON CONFLICT DO NOTHING`) and sent only when that insert added a row, it went out once.
I would keep every side effect (emails, alerts, webhooks) in a step of its own, after the work, keyed by the thing it is about, so that retrying the work never repeats the effect.

(course-orchestration-ch15-built-backoff)=
## Backoff and jitter

When a retry is worth making, it should not be made at once.
**Exponential backoff** waits longer after each failure (2 s, then 4 s, then 8 s), which gives a struggling service time to recover and keeps a permanently broken one from being hammered.
But a rate limit hits many tasks at the same instant, and tasks that fail together and back off by the same schedule retry together, which hits the limit again.

**Jitter** randomises each wait, and the usual form, full jitter, draws the wait uniformly between zero and the backoff:

```{math}
:label: eq-course-orchestration-ch15-built-jitter
w_k \sim \mathcal{U}\big(0,\; b \cdot 2^{k-1}\big)
```

where w_k is the wait before attempt k + 1 and b the base delay, 1 s here.
Intuitively, the retries of tasks that failed together are spread over the whole backoff window instead of arriving at its end.
We rate-limited 200 tasks at time zero and counted their retries in 100 ms windows.
Without jitter, all 200 retried in the same window, three times (at 1 s, 3 s and 7 s); with full jitter, they used 62 windows and no window held more than 32.

(fig-course-orchestration-ch15-built-jitter)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_orchestration_ch15/jitter-light.svg
:class: gs-only-light
:alt: Two histograms of retries per 100 millisecond window over 7 seconds, for 200 tasks rate-limited at time zero with three retries each. Without jitter, three spikes of 200 retries at 1, 3 and 7 seconds. With full jitter, the 600 retries spread over 62 windows, the highest holding 32.
```

```{image} ../images/course_orchestration_ch15/jitter-dark.svg
:class: gs-only-dark
:alt: Two histograms of retries per 100 millisecond window over 7 seconds, for 200 tasks rate-limited at time zero with three retries each. Without jitter, three spikes of 200 retries at 1, 3 and 7 seconds. With full jitter, the 600 retries spread over 62 windows, the highest holding 32.
```
:::

:::{div}
:class: gs-figcap
Retries of 200 tasks that hit a rate limit together, per 100 ms window, as the build drew them. Backoff alone moves the stampede later; jitter breaks it up.
:::
::::

pipekit's `Retry` backs off exponentially but does not jitter, so for anything that talks to a shared service I would wrap the read in a retry that does (tenacity's `wait_random_exponential`, or the orchestrator's own retry with jitter), and keep `Retry` for retries inside one worker against its own resources.
A retry also needs a **timeout**, or a read that hangs never fails and is never retried; pipekit has a `Timeout` operator for that.

(course-orchestration-ch15-built-done)=
## Done is a query: reruns, lookbacks and backfills

The last piece is the schedule.
The plume watch runs every morning over the scenes of the last few days, and the same scenes are handed to it again and again: a retry after a timeout, tomorrow's window overlapping today's, a backfill after a model change.
If "have I done this scene?" has one exact answer, all of these are the same operation.

The unit of work is a scene.
Its key is the scene plus the identity of everything that would change its result, combined into one recipe hash from [chapter 13](#course-orchestration-ch13-built-identity)'s pipeline hashes, the model's hash and the configuration's:

```{math}
:label: eq-course-orchestration-ch15-built-chain
h_\mathrm{chain} = \mathrm{SHA256}\big(h_\mathrm{pre} \,\Vert\, h_\mathrm{model} \,\Vert\, h_\mathrm{post} \,\Vert\, h(\kappa)\big)
```

where h_pre and h_post hash the steps before and after the model, h_model its weights, and κ the deployment's configuration (sites, thresholds, lookback).
Intuitively, "done" means a succeeded run of the recipe h_chain read this scene, which is a lineage query ([databases chapter 8](#course-databases-ch8-built-lineage)), so it stays right after crashes, redeploys and runs started outside the scheduler.

```python
# not pinned (prefect)
@flow
def daily(day: date):
    recipe = db.upsert_recipe(h_chain)  # one row per h_chain
    items = stac_search(site, day - timedelta(days=7), day)  # the lookback
    todo = [i for i in items if i.id not in db.scenes_done(recipe, items)]
    process_scene.map(todo, recipe, return_state=True)  # failures stay per scene
```

In the build, the first run over 100 scenes processed 100, the same run again processed 0, a window overlapping the first by half processed the 50 new ones, and a new model (a new h_chain) processed all 100 again.
A backfill is therefore the same flow over past dates, and it does only missing work.

The lookback has to be longer than the provider's publication delay, or some scenes are never seen.
We drew a year of publication delays with a median of one day and a tail to seven (4.4 % over three days), and replayed the daily search.
With a three-day lookback, 32 of 730 scenes were published after their acquisition date had left the window and were never processed, and with seven days, none were.
Measure the delay from the catalogue (acquisition time against first-seen time) and set the lookback above its tail.

(course-orchestration-ch15-built-tradeoffs)=
## Choosing how hard to try

Retrying everything wastes time on permanent failures and hides bugs behind backoffs, whereas retrying nothing turns every blip into a failed study, as the 200 of 200 showed.
More attempts make transient failures vanishingly rare, whereas each attempt adds a backoff to the slowest task, and a run is as long as its slowest task.
Keeping "done" in lineage records is exact and survives everything, whereas the orchestrator's result cache is free with the tool and is pruned, tool-bound and blind to runs outside it; a `processed` flag on the input is simplest and is wrong the day the recipe changes.
For the basin study I would retry transient errors three times with jittered backoff and a timeout, send permanent errors to dead letters on the first attempt, make every output atomic and every write an upsert, and let the run records decide what is done.

(course-orchestration-ch15-built-pitfalls)=
## Where it goes wrong

The pitfall the build hit first was the double count, because it needed no error to happen: 9 crashed-after-writing scenes turned into 9 extra rows, and nothing in the run's status said so.
Any write a retry can repeat should be keyed by what it is about.

The classic mistake is retrying permanent errors, usually by catching `Exception`; the corrupt granule was tried three times, and in a real backfill a whole batch of bad granules costs hours of backoff before anyone sees the error.

Another is a retry without a timeout.
A read that hangs neither fails nor succeeds, so it is never retried, and the run waits on it until the job's wall-clock limit kills everything else as well.

The last is a lookback shorter than the publication delay, which loses scenes without a failure ever being recorded: the 32 lost scenes of the three-day lookback never appear in any error log, because no task was ever created for them.
A daily check that compares the catalogue's scenes for a period with the run records for the same period is the only place they show up.

(course-orchestration-ch15-built-exercises)=
## Exercises

::::{exercise} A library upgrade
:label: ex-course-orchestration-ch15-built-upgrade
A library upgrade fixes a bug inside the matched filter. No operator's parameters change, so h_chain does not change, and the schedule reruns nothing. When is that wrong, and how should the pipeline notice?
::::

::::{solution} ex-course-orchestration-ch15-built-upgrade
:class: dropdown
Whenever the fix changes results, since h_pre is computed from the chain's configuration, not its code ([chapter 13](#course-orchestration-ch13-built-pitfalls)). Two defences: include the versions of the packages that compute the numbers in the chain's identity (at the cost of rerunning on every upgrade), or keep them out and run a regression check in CI that compares outputs on a fixed set of scenes before and after; a difference is then a deliberate decision to bump the recipe, which the schedule then backfills.
::::

::::{exercise} How many attempts?
:label: ex-course-orchestration-ch15-built-attempts
A reprocessing of 50,000 scenes runs against an archive whose reads fail transiently with probability 3 %. How many attempts per read make the expected number of transient dead letters below one, and what does each extra attempt cost?
::::

::::{solution} ex-course-orchestration-ch15-built-attempts
:class: dropdown
The expected number is N·p^a for a attempts: 50,000 × 0.03³ = 1.35, and 50,000 × 0.03⁴ = 0.04, so four attempts. Each extra attempt adds one more backoff to the scenes that need it (with b = 2 s and doubling, the fourth attempt waits up to 8 s, or on average 4 s with full jitter), which matters only for the slowest tasks, since about 3 % of reads ever retry. The remaining expected 0.04 dead letters still go to the dead-letter list, not to a fifth attempt.
::::

::::{exercise} Exactly one alert
:label: ex-course-orchestration-ch15-built-alert
The alert step posts to a team chat webhook, then inserts a row in `alert`. A timeout between the two makes the step retry. What happens, and how do you reorder or change the step so the team gets exactly one message?
::::

::::{solution} ex-course-orchestration-ch15-built-alert
:class: dropdown
The webhook fires, the insert never happens, the retry finds no row and fires the webhook again: two messages. Insert the row first, keyed by the plume, in a transaction with a `sent_at` of NULL; post only if the insert added the row (or the row exists with `sent_at` NULL); then set `sent_at`. A crash between the post and the update can still repeat the message once, which is the most any external system without its own idempotency key allows; if the chat API accepts an idempotency key, send the plume's id as it, and the duplicate is dropped on their side.
::::

(course-orchestration-ch15-built-gave)=
## What the chapter gave back

The basin study now finishes when its tasks can finish: transient errors are retried with jittered backoff and a timeout, permanent ones become dead letters with their errors, outputs appear whole or not at all, writes and side effects are keyed so a retry counts once, and a lineage query decides what is done, which makes reruns, overlapping windows and backfills one operation.
[Chapter 16](#course-orchestration-ch16-built) gives every run, failed or not, a record that names exactly what it ran, and [chapter 17](#course-orchestration-ch17) watches those records for the failures and the cost.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-orchestration-ch15)) and its plume-watch dropdown "Scheduling that is safe to repeat", which this page absorbs. The format is [](#design-built-chapters).
Every code block in the chapter's body ran, except the Prefect flow, which is marked not pinned: the retries with pipekit-ops 0.4.2's `Retry` over 730 simulated scene tasks (and 200 seeded studies), the double count and the keyed alert on SQLite, the atomic write on the local file system, the jitter and the lookback with NumPy draws. The failure rates and delays are illustrative. The figure is drawn by `docs/images/course_orchestration_ch15/make_svgs.py` from the same draws. The exercise solutions were not run.
:::

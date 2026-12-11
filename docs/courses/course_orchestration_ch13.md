---
title: "Caching and incremental recompute: rerun only what changed"
subtitle: "GeoStack · Orchestration · chapter 13, built · 11 December 2026"
short_title: "13 · Caching, built"
description: "The thirteenth chapter of the orchestration course, built. It starts from a basin study where changing one detection threshold should cost seconds and instead reran a year of Sentinel-2 scenes, and it teaches caching on the methane pipeline: memoising pure steps under keys built from exactly what produced them, content hashes of pipelines with pipekit's pipeline_hash, keys that propagate so a change reruns only what it touches, and the three ways a key lies (it misses an input, it misses the code, or it hashes a summary of the data). Every step runs with pipekit-ops' Cache on a year of illustrative scenes."
label: "course-orchestration-ch13-built"
date: "2026-12-11"
keywords: ["orchestration", "caching", "memoisation", "content addressing", "pipekit", "incremental recompute"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The thirteenth chapter of the [orchestration](#course-orchestration) course, built.
It takes the card for [caching and incremental recompute](#course-orchestration-ch13) and works through it on the methane basin study, starting from a threshold change that reran a whole year of scenes.
Along the way we cache each step under a key built from its inputs, its code and its parameters, name pipelines by a hash of what they are, and measure what reruns when the threshold, the cloud mask or the data change, and what goes wrong when a key misses something.

+++

:::{important} TL;DR
- A cache keyed by a hash of a step's input and of the step itself reruns only what a change touches: changing the detection threshold τ reran 73 of the 292 step calls of a year (the threshold step only), and a new scene reran 4.
- Keys propagate, since a step's output is the next step's input. A change upstream reruns what is downstream of it and nothing else, and a change that leaves an output unchanged stops there (25 cloud-free scenes kept their cached statistics when the cloud threshold moved).
- A pipeline built from operators that serialise can be named by a content hash, `pipeline_hash`, which is equal for equal configurations anywhere and changes with any parameter.
- A key lies when it misses an input: keying steps by scene id alone, a cloud-threshold change left 48 of 73 results stale without a word.
- A key also lies when it hashes a summary. At the pinned pipekit, a dict of arrays is keyed by its `repr`, which NumPy truncates, so 27 of 73 results came back wrong after a cloud-mask change until the key hashed the arrays' bytes.
:::

(course-orchestration-ch13-built-problem)=
## The problem: one threshold, a year of reruns

The basin study runs a year of Sentinel-2 over one tile of the Delaware sub-basin of the Permian, 73 scenes at a five-day revisit, through four steps: a cloud mask, background statistics of the clear pixels, a matched filter that scores every pixel for methane, and a threshold τ that turns the score into plume pixels.
In October the team wanted to try τ = 0.04 instead of 0.05, to see how many weaker plumes appeared.
The pipeline had no memory, so the rerun read every scene again, masked it again, estimated its background again and ran the matched filter again, and an afternoon went into producing 73 masks and statistics identical to the ones from the day before.
Only the last step had anything new to do.

The card puts it as a student who keeps solved homework and redoes only the problems whose questions changed.
The difficulty is in the word *changed*: the pipeline has to know, for every step and every scene, whether anything that step depends on is different from last time, including things nobody thinks of as inputs, such as the step's own code.
So the question for this chapter is how to key a step's result so that a rerun does exactly the new work, no more, and never returns an old answer to a new question.

The basin study is the course's running example ([](#course-orchestration-running-example)), and this chapter serves stage 5 (*Reprocess*) ([](#tbl-course-orchestration-stages)).
It builds on [chapter 11](#course-orchestration-ch11), where a pipeline became a composition of operators, and on hashing from [algorithms chapter 3](#course-algorithms-ch3).
The scenes are illustrative (synthetic radiance of 6 bands on 96 × 96 pixels, clouds in two scenes out of three and a plume in some), and every count below comes from running the steps with `pipekit_ops.Cache` at the pinned pipekit.

(course-orchestration-ch13-built-memo)=
## Keep the answer, keyed by the question

**Memoisation** stores a function's result under its arguments, so a second call with the same arguments returns the stored result instead of computing it.
It is only safe for a **pure** step, one whose output depends on nothing but its inputs and parameters (no clock, no global state, no unseeded randomness).
That is why [chapter 11](#course-orchestration-ch11) insisted that operators keep their parameters in their configuration and their data in their arguments.
For a pipeline step the key has three parts, and the card names them: the input, the step's code, and its parameters.
Written as a formula, the key of step f with parameters θ on input x is

```{math}
:label: eq-course-orchestration-ch13-built-key
k = \mathrm{SHA256}\big(\, \mathrm{bytes}(x) \,\Vert\, h(f, \theta) \,\big)
```

where bytes(x) is the input's content, h(f, θ) a hash of the step's class and parameters, and ‖ concatenation.
Intuitively, two calls share a key exactly when they would compute the same thing. A key is then a name for an answer, and it does not depend on when or where we computed it.

pipekit's `Cache` does this for any operator, and stores the results in a named store, so the same pipeline can cache in memory on a laptop and in a directory or a bucket on a cluster:

```python
# Shapes: 73 scenes of (6, 96, 96) radiance; four steps per scene

steps = [
    CloudMask(threshold=0.4),
    BackgroundStats(),
    MatchedFilter(),
    Threshold(tau=0.05),
]
# k = SHA256(bytes(x) ‖ h(step))   [256 bit]
cached = [pk.Cache(step, store="cache") for step in steps]

with pk.store_scope(cache=pk.DirectoryStore("cache/")):
    for scene in scenes:
        x = scene
        for step in cached:
            x = step(x)
```

The first run missed every key, 73 calls per step, and filled the store.
Running the same pipeline again, from fresh operator instances as a new process would, missed nothing and hit all 292 calls.
Changing τ from 0.05 to 0.04 missed exactly the 73 threshold calls and hit the other 219, and a new scene added to the year missed one call per step.
That is the afternoon from the opening problem reduced to the one step that had new work, and the counts say why: the threshold's key contains τ, and no other step's key does.

(course-orchestration-ch13-built-identity)=
## A pipeline named by what it is

The second half of the key, h(f, θ), needs the step to have an identity that changes when, and only when, what it computes changes.
A Git commit has that property, since it is named by a hash of its contents, so two people with the same commit hash have the same code whatever they called their branches.
A pipeline can be named the same way if it is data: a graph of operators whose state is their class, module and JSON-able parameters, which pipekit serialises with `dumps` and rebuilds with `loads`.
Its **content hash** is then

```{math}
:label: eq-course-orchestration-ch13-built-pipeline-hash
h(p) = \mathrm{SHA256}\big(\mathrm{json}(s_p)\big)
```

where s_p is the state of pipeline p (every operator's class, module and parameters, and the graph's wiring) and json the serialisation with sorted keys.
Intuitively, changing one threshold changes h(p), and building the same graph on another machine gives the same h(p).

```python
# h(p) = SHA256(json(s_p))
pk.pipeline_hash(CloudMask(0.4))  # 9763cb1be44e…
pk.pipeline_hash(CloudMask(0.5))  # c80b4458d09a…
# a round trip through the stored definition gives the same hash
pk.pipeline_hash(pk.loads(pk.dumps(CloudMask(0.4))))  # 9763cb1be44e…
```

Two things keep that hash honest.
Estimates are outputs, not state: the matched filter's background mean μ and covariance Σ are computed from each scene, and if the operator stored them in its configuration, its hash would change every scene and identify nothing.
And whatever does not serialise, a neural network's weights above all, is hashed separately by a model registry ([chapter 19](#course-orchestration-ch19)), so a detection chain is identified by three hashes, the steps before the model, the model, and the steps after it.
[Chapter 16](#course-orchestration-ch16-built) puts those hashes on every output; here they make the cache's keys.

(course-orchestration-ch13-built-incremental)=
## Incremental recompute: changes flow downstream

Because each step's key includes its input, and its input is the previous step's output, keys propagate along the pipeline.
A change upstream changes the upstream step's output, which changes the next step's key, and so on down, whereas a step upstream of the change keeps its key and hits.
Nothing has to declare "the statistics depend on the mask"; the dependency is in the data.

We changed the cloud threshold from 0.4 to 0.5, which moves the mask in the cloudy scenes, and keyed every step on the bytes of its input.
The cloud mask missed all 73 calls, since its parameter changed, but the three steps below it missed only 48 each, and all 48 results matched a fresh run.
The other 25 scenes were cloud-free, so their mask came out exactly as before, the background statistics saw identical bytes, and everything below the mask hit.
This is called **early cutoff**: a change that does not change an output stops at that output, which only a cache keyed on content can do, since a cache keyed on "which step changed" would have rerun all 73.

(fig-course-orchestration-ch13-built-reruns)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_orchestration_ch13/reruns-light.svg
:class: gs-only-light
:alt: A grid of what reran, with four steps as columns (cloud mask, background statistics, matched filter, threshold) and five changes as rows. Running again: 0 of 73 for every step. Threshold 0.05 to 0.04: 0, 0, 0 and 73. Cloud threshold 0.4 to 0.5 keyed on bytes: 73, 48, 48, 48, all correct. A new scene: 1 in each step. The same cloud change keyed by scene id: 73, 0, 0, 0, with 48 results stale.
```

```{image} ../images/course_orchestration_ch13/reruns-dark.svg
:class: gs-only-dark
:alt: A grid of what reran, with four steps as columns (cloud mask, background statistics, matched filter, threshold) and five changes as rows. Running again: 0 of 73 for every step. Threshold 0.05 to 0.04: 0, 0, 0 and 73. Cloud threshold 0.4 to 0.5 keyed on bytes: 73, 48, 48, 48, all correct. A new scene: 1 in each step. The same cloud change keyed by scene id: 73, 0, 0, 0, with 48 results stale.
```
:::

:::{div}
:class: gs-figcap
What reran, step by step, for five changes to the year of 73 scenes, as the build counted it. A change reruns its own step and whatever is downstream of an output that actually changed; the last row is the same change with a key that missed the mask, and its cheap rerun is wrong.
:::
::::

The same mechanism makes a study **incremental over partitions**.
A new scene is a new input, so it misses every step once and leaves the others alone, which is how a nightly run extends a year of results by one day without touching the year.
The same holds for a baseline change at the provider: reprocessed granules have new bytes, so they miss, and only they do.

(course-orchestration-ch13-built-where)=
## Where the cache lives, and how big it gets

A cache needs a place, and each place has a reach.
An in-memory cache (`functools.cache`, or `Cache` with no store) lives as long as the process and helps within one run.
A directory on a shared file system, pipekit's `DirectoryStore`, survives the process and serves every worker on that file system, and it writes each entry to a temporary file and renames it into place, so a reader never sees half an entry.
Object storage reaches every machine of a cloud batch run, at the price of a request per entry ([databases chapter 20](#course-databases-ch20)).

Caches grow, and ours grew faster than the data.
After the five runs above the directory held 505 entries and 159 MB for a year of scenes that are 3 MB of radiance in all, because each step's output carried the whole scene dict forward, radiance included, and every step stored its own copy.
Two habits keep that in check.
Cache what the next step needs, not the whole carrier (the threshold step needs the score, not the radiance).
And give the store a policy: delete by age, or keep the most recently used entries up to a size (**LRU**, least recently used, eviction), knowing that an evicted entry is not wrong, only recomputed.
The card's *scaling out* line is the reason to care: the hit rate decides how much of a rerun is free, and a cache evicted to make room for itself has a hit rate of zero.

(course-orchestration-ch13-built-tradeoffs)=
## Choosing what to cache

Caching saves reruns, whereas it costs storage and the discipline of pure steps, and a step that reads the clock or an unseeded generator cannot be cached at all without lying.
Caching every step makes any change cheap, whereas caching only the expensive ones (here the matched filter, and in the real study the read and the retrieval) gets most of the benefit for a fraction of the storage.
Keys from content are exact, whereas keys from names (a scene id, a file path) are cheap to compute and wrong the day the content behind the name changes.
I would cache the read and the retrieval by content in object storage, and cache nothing that takes less time to compute than to load.
I would also keep the pipeline's identity in every key through its content hash, so that a configuration change can never be served an old result.

(course-orchestration-ch13-built-pitfalls)=
## Where it goes wrong

The pitfall the build hit first was in the key of the cache itself.
pipekit's `Cache` keys an array by its dtype, shape and bytes, but our carrier was a dict holding arrays, and at the pinned commit a dict is keyed by its `repr`.
NumPy truncates the `repr` of a large array (a 96 × 96 mask prints a few corners and `...`), so two masks that differed in 207 pixels had identical reprs and therefore identical keys.
After the cloud-threshold change the default key missed only 21 calls below the mask instead of 48, and 27 of 73 results came back from the cache wrong, with no error.
A key operator that hashes every array's bytes, passed as `Cache(step, key=ContentKey())`, fixed it: 48 misses and no wrong results.
The lesson is general (a key must be built from the content, never from a summary of it), and this one belongs upstream in pipekit, so that a nested array is hashed like a top-level one ([pipekit#441](https://github.com/jejjohnson/pipekit/issues/441)).

The classic mistake is a key that misses an input.
Keying every step by the scene id, as `Cache(step, key=Get("id"))`, is tempting because the id is short and stable, but the mask's output depends on the cloud threshold and the id does not.
After the same cloud change, only the mask step missed; the three steps below hit on the old entries, and 48 of the 73 results were stale.
A key by name is safe only for the first step, whose input really is named by the id, and only if the provider never reprocesses a granule under the same id.

The quietest mistake is a key that misses the code.
`pipeline_hash` covers an operator's class and parameters, not the body of its methods, so a bug fix inside the matched filter changes every result and no key.
We patched the filter's code and reran: 0 misses, and all 73 cached results now disagreed with what the fixed code computes.
We can put a version parameter on operators whose numbers can change and bump it with the fix.
Or we can compare outputs on a fixed set of scenes in CI before and after a change ([chapter 16](#course-orchestration-ch16-built) does that), so a changed number becomes a deliberate decision to change the recipe.

Last, a parameter's type can change its hash.
`CloudMask(0.4)` and `CloudMask(np.float64(0.4))` hashed alike, since `np.float64` is a Python float, but `CloudMask(np.float32(0.4))` hashed differently, because its JSON is its `repr`, `np.float32(0.4)`, which also changed between NumPy versions.
Keep operator parameters to plain JSON types, and test the round trip `h(loads(dumps(p))) = h(p)` for every operator a pipeline uses.

(course-orchestration-ch13-built-exercises)=
## Exercises

::::{exercise} τ per site
:label: ex-course-orchestration-ch13-built-tau
The team wants the threshold τ to differ per site. Should τ be a parameter of the threshold step (so each site has its own pipeline hash) or an input passed at run time (so one hash serves all sites)? What does each choice mean for the cache, and for reprocessing when one site's τ changes?
::::

::::{solution} ex-course-orchestration-ch13-built-tau
:class: dropdown
A parameter of the step. Then each site's post chain has its own hash, and changing one site's τ changes only that site's keys, so only that site's threshold calls miss. Passed at run time, τ is still in the cache key if it is part of the step's input, but it is invisible to the pipeline's identity, so the run records of [chapter 16](#course-orchestration-ch16-built) would have to store it separately (another ingredient to version), and a change could go unnoticed in an audit. Anything that changes outputs belongs inside what is hashed.
::::

::::{exercise} A baseline change
:label: ex-course-orchestration-ch13-built-baseline
ESA reprocesses the year's Sentinel-2 under a new processing baseline, and the granules keep their names but get new bytes. Which steps rerun under a content key, under a key by scene id, and under a key by file path?
::::

::::{solution} ex-course-orchestration-ch13-built-baseline
:class: dropdown
Under a content key, every reprocessed granule has new bytes, so every step misses for those scenes, which is right: new radiance, new results. Under a key by scene id or by file path, the read step and everything below hit on the old entries, and the study silently keeps the old baseline's results. If reading by content is too expensive to hash on every run, key the read step by the provider's own version (the baseline number and the granule's checksum from the catalogue), which changes exactly when the bytes do.
::::

::::{exercise} Is it worth caching?
:label: ex-course-orchestration-ch13-built-worth
The threshold step takes 2 ms per scene and its cached output, a mask, takes 9 ms to load from object storage. The matched filter takes 4 s and its score loads in 60 ms. Which should be cached, and what hit rate makes each worthwhile?
::::

::::{solution} ex-course-orchestration-ch13-built-worth
:class: dropdown
A cache pays when the expected cost with it, h·t_load + (1 − h)·(t_compute + t_store), is below t_compute, where h is the hit rate. For the threshold, loading (9 ms) already costs more than computing (2 ms), so no hit rate helps: never cache it. For the matched filter, ignoring the write, h·0.06 + (1 − h)·4 < 4 holds for any h > 0, so even a modest hit rate pays; with the write included, it pays once h·(4 − 0.06) exceeds (1 − h)·t_store, which for any reasonable write time is a few per cent. Measure the times before deciding; a cache in the wrong place is a slower pipeline with more storage.
::::

(course-orchestration-ch13-built-gave)=
## What the chapter gave back

The basin study now keeps every step's result under a key built from its input's bytes and the step's content hash, so a rerun does only new work, a change propagates exactly as far as it changes outputs, and a new scene or a reprocessed granule costs one pass of its own.
[Chapter 15](#course-orchestration-ch15-built) relies on these keys to make retries and backfills cheap, and [chapter 16](#course-orchestration-ch16-built) puts the same hashes on every output so a result can be traced to what produced it.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-orchestration-ch13)) and its plume-watch dropdown "Pipelines with a content address", which this page absorbs. The format is [](#design-built-chapters).
Every code block in the chapter's body ran with pipekit-ops 0.4.2 at the pinned pipekit (`Cache`, `DirectoryStore`, `store_scope`, `pipeline_hash`, `dumps`, `loads`) and NumPy 2.5, on 73 illustrative scenes; the counts quoted are its output. The steps are small stand-ins for the real ones, so the times are not quoted. The figure is drawn by `docs/images/course_orchestration_ch13/make_svgs.py` from the same counts. The exercise solutions were not run.
:::

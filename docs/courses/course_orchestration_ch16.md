---
title: "Reproducibility and provenance: the rate that came back 7 % higher"
subtitle: "GeoStack · Orchestration · chapter 16, built · 11 December 2026"
short_title: "16 · Provenance, built"
description: "The sixteenth chapter of the orchestration course, built. It starts from a reviewer who reran one October scene of the basin study a month later and got a methane rate 7 % higher than the published one, because the run had recorded the model's tag rather than its hash; and it teaches reproducibility on the methane pipeline: the five ingredients of a run and an identity for each, the run record, rerunning from it, what seeds and floating point can and cannot promise, one owner per value, and an audit that re-derives every identity instead of trusting it. Every step runs with pipekit-ops' pipeline_hash, dumps and loads on an illustrative scene."
label: "course-orchestration-ch16-built"
date: "2026-12-11"
keywords: ["orchestration", "reproducibility", "provenance", "run records", "content hashes", "audit", "pipekit"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The sixteenth chapter of the [orchestration](#course-orchestration) course, built.
It takes the card for [reproducibility and provenance](#course-orchestration-ch16) and works through it on the methane basin study, starting from a rerun a month later that did not give the published rate.
Along the way we name the five ingredients of a run, give each an identity that changes only when its content does, write them into a run record, rerun from it, measure what seeds and floating point change, give every value one owner, and audit a result by re-deriving its identities.

+++

:::{important} TL;DR
- A run has five ingredients (the data, the chain before the model, the model, the chain after it, and the configuration), plus the code and environment it ran with, and each needs an identity that changes when, and only when, its content does.
- A name is not an identity: rerun from the recorded model *hash*, the October scene gave the published 115.44 kg/h exactly; rerun from the recorded *tag* `production`, which had moved to a retrained model, it gave 123.52 kg/h, 7.0 % higher.
- An unseeded background sample made 20 reruns of the same scene range from 108.0 to 122.3 kg/h; seeded, they were identical.
- Floating point is not a ground for blame: summing the same float32 values in two orders changed the rate by 8 × 10⁻⁶ kg/h, which a record of the environment explains and nobody should chase.
- An audit re-derives instead of trusting. The stored chain definition re-hashed to the recorded `h_pre`, and the same definition edited after the run did not.
:::

(course-orchestration-ch16-built-problem)=
## The problem: same scene, different rate

On 14 October 2026 the basin study published a rate of 115.44 kg/h for a plume in the Sentinel-2 scene of tile 13SGR, and the plume went into the monthly report.
In November a reviewer asked the team to rerun that scene and check the number, and the rerun gave 123.52 kg/h.
Nothing about the scene had changed, and the team spent two days suspecting a GPU, a library and a corrupted granule before finding that the run log said `"model": "production"`, and that a retrained model had been promoted to `production` on 3 November.
The log had recorded a label that pointed at the right model on the day and at a different one a month later, so it described the run truthfully and identified nothing.

The card compares a run record to a lab notebook, which records the recipe, the batch of reagents and the date so anyone can repeat the experiment.
The hard part is the word *batch*: the notebook has to name each ingredient precisely enough that a stranger could fetch exactly it, a year later, from systems that have moved on.
So the question for this chapter is what a run must record about itself so that any result can be rerun, any difference explained, and any claim about where a number came from checked rather than believed.

The basin study is the course's running example ([](#course-orchestration-running-example)), and this chapter serves stage 5 (*Reprocess*) ([](#tbl-course-orchestration-stages)).
It builds on [chapter 13](#course-orchestration-ch13-built) for content hashes of pipelines, and on [databases chapter 18](#course-databases-ch18-built) and [chapter 8](#course-databases-ch8-built-lineage) for the versioned records and lineage a run record joins.
The scene, the model and the numbers are illustrative, and every result below comes from running the steps with pipekit-ops at the pinned pipekit.

(course-orchestration-ch16-built-ingredients)=
## The five ingredients of a run

Write one run on scene s as a function of five ingredients:

```{math}
:label: eq-course-orchestration-ch16-built-run
r : (\mathcal{D}_s,\; p_\mathrm{pre},\; \theta,\; p_\mathrm{post},\; \kappa) \mapsto \big(\Delta X,\; p,\; \{\hat{y}_k\}_{k=1}^{K}\big)
```

where 𝒟_s is the scene's data (radiance and quality flags), p_pre the chain before the model (masks and the matched filter), θ the detector's weights, p_post the chain after it (threshold, labelling, vetting), and κ the deployment's configuration (sites, thresholds, lookback); the outputs are the enhancement map ΔX, the probability map p and the K candidate masks ŷ_k.
Intuitively, if the five inputs are the same, the outputs should be, up to what floating point allows, and if an output differs, one of the five did.
Code and library versions are a sixth, quieter ingredient, recorded rather than chosen.

**Versioning** gives each ingredient an identity that changes when, and only when, its content changes, and **provenance** stores those identities on every output.
For the chains that identity is the content hash of [chapter 13](#course-orchestration-ch13-built-identity), `pipeline_hash`.
For the model it is a hash of the weights' bytes, which a content-addressed registry stores them under ([chapter 19](#course-orchestration-ch19)), for the data a snapshot of the array store it was read from ([databases chapter 21](#course-databases-ch21)), and for the configuration a hash of the composed configuration ([engineering's configuration as data](#course-engineering-pw-v6)).
The rule that the October log broke is that **a name is not an identity**: a path (`patches.zarr`), a tag (`production`) or a file (`conf.yaml`) can point at different contents tomorrow, whereas an identity cannot.
Tool-issued ids (a run id, a snapshot id) are fine as long as everyone who needs them can resolve them, and timestamps are useful and identify nothing, since they say when, not what.

(course-orchestration-ch16-built-record)=
## The run record

The record a run writes about itself follows directly from the five ingredients.
We wrote one for the October scene, with each identity computed by the code that owns it:

```python
# Shapes: one scene of (6, 96, 96) radiance; five identities

record = {
    "scene": "S2B_MSIL1C_20261014T172529_T13SGR",
    "data": {"snapshot": sha256(radiance.tobytes())},  # not a path
    "chain": {
        "h_pre": pk.pipeline_hash(pre),  # not a version tag
        "h_post": pk.pipeline_hash(post),
        "definition": {"pre": pk.dumps(pre), "post": pk.dumps(post)},
    },
    "model": {"h_model": sha256(weights.tobytes())},  # not 'production'
    "config": {
        "h_kappa": sha256(stable_json(kappa)),
        "kappa": kappa,
    },  # not 'conf.yaml'
    "code": {"numpy": np.__version__, "pipekit-ops": version("pipekit-ops")},
    "output": {"rate_kg_h": rate, "n_px": int(mask.sum())},
}
```

The run gave a plume of 434 pixels and 115.44 kg/h, and the record named the data snapshot `8a952fe7…`, the chains `87b2b176…` and `4cc37cf3…`, the model `e00e5eb9…`, the configuration `0b373c48…`, NumPy 2.5.5 and pipekit-ops 0.4.2.
It also keeps the chain's definition itself, the JSON `{"class": "MatchedFilter", "config": {"n_background": 2000, "seed": 16}, …}`, and the composed configuration, since a hash says *whether* two things are equal and the stored value says *what* they were.
In the plume watch these records are rows in the records database, one per run, joined to the products they made, which is what turns "where did this number come from" into a query.

(course-orchestration-ch16-built-rerun)=
## Rerunning from the record

A month later, with `production` moved to the retrained model, we rebuilt the chains from the stored definitions with `pk.loads`, fetched the weights by the recorded hash, and reran the scene.
The rate came back as 115.4394 kg/h, the stored value to every printed digit.
Loading the weights by the tag instead gave 123.5202 kg/h, 7.0 % higher, which is the opening problem reproduced on purpose: the record of a tag is a record of a question whose answer has since changed.

Not every difference has a bug behind it, and the record is what lets us tell which is which.
The matched filter estimates its background from a random sample of 2,000 pixels, and with the seed left out (`seed=None`) 20 reruns of the same scene ranged from 108.0 to 122.3 kg/h, a spread of 14.3 kg/h from nothing but the sample.
With the seed in the operator's configuration, and so in its hash and the record, five reruns were identical.
A seed that lives in the configuration is recorded with no extra work.
A seed set by a call at the top of a script is invisible to the record, and the card's pitfall, a seed set in one place and not another, is exactly a seed the record cannot see.

Floating point is the other source, and it is small.
Summing the plume's 434 float32 values one by one gave 115.439398 kg/h, summing them pairwise (as `np.sum` does) gave 115.439390, 8 × 10⁻⁶ kg/h apart, and float64 gave 115.439389.
On GPUs the order of a reduction can change between runs, and between devices.
So the card's warning stands: bitwise reproducibility across hardware is expensive and often impossible, whereas recording enough to explain a difference of this size (the environment, the device, the dtype) is cheap.
I would promise reruns that agree to a stated tolerance, here far below anything a methane rate is reported to, and keep bitwise equality for the CPU regression tests that guard the code.

(fig-course-orchestration-ch16-built-provenance)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_orchestration_ch16/provenance-light.svg
:class: gs-only-light
:alt: A provenance graph for the 14 October plume. The plume's rate of 115.44 kg/h points to its run, and the run points to six identities: the data snapshot, the pre chain hash, the model hash, the post chain hash, the configuration hash and the code versions. Under each identity, the check an audit runs: open the snapshot, re-hash the stored definition, let the registry re-hash the weights, re-hash the post chain, re-hash the stored configuration, and compare the versions. A side note contrasts the tag production, which moved on 3 November, with the model hash, which did not.
```

```{image} ../images/course_orchestration_ch16/provenance-dark.svg
:class: gs-only-dark
:alt: A provenance graph for the 14 October plume. The plume's rate of 115.44 kg/h points to its run, and the run points to six identities: the data snapshot, the pre chain hash, the model hash, the post chain hash, the configuration hash and the code versions. Under each identity, the check an audit runs: open the snapshot, re-hash the stored definition, let the registry re-hash the weights, re-hash the post chain, re-hash the stored configuration, and compare the versions. A side note contrasts the tag production, which moved on 3 November, with the model hash, which did not.
```
:::

:::{div}
:class: gs-figcap
Walking the 14 October plume back to what made it. Each identity is computed from content and can be computed again, which is what an audit does; the tag beside the model shows why a name in its place would have pointed at the November model.
:::
::::

(course-orchestration-ch16-built-owners)=
## One owner per value

A team with two shared calendars soon has two different meeting times, and a pipeline stack has the same risk at every layer.
The orchestrator records whether a run succeeded, so does the experiment tracker, so does the records database; the registry has a `production` tag, so does the model table.
Each copy is written by different code, and eventually one is wrong, which is a provenance failure of its own: two places claim to know what ran, and they disagree.

Three rules remove most of the duplication.
Each value has **one writer**, the one place it is written and the one to trust when two copies disagree.
A system that needs another's value keeps the owner's **identity**, never a copy of the value.
And a value computable from owned values (is a scene done, is the pipeline healthy, how many scenes ran today) is **derived**, a query or a view, never a stored field.
We tried both: a dashboard counter that the flow incremented whenever it started a scene said 76 at the end of a day, while the query over the run records said 73 distinct scenes had succeeded, because three scenes had been retried and the counter counted attempts.

For the plume watch the ownership is a table worth writing before any code:

| Value | Owner | Others keep |
| --- | --- | --- |
| radiance bytes | the provider's files | array store references; snapshot id |
| enhancement and probability maps | the products array store | snapshot id; STAC item id |
| chain definition and h(p) | the pipeline library computes; the records database stores | h(p) |
| configuration κ | the config store in git | h(κ), the composed value |
| weights and h_model | the model registry | h_model |
| which model is in production | a status column in the records database | nothing |
| that a run happened, and how it ended | the records database | the orchestrator's run id |
| retries, logs, timings | the orchestrator | nothing |
| whether a scene is done; pipeline health | derived: a query, a view | nothing |

Some copies are deliberate and should be named as such: the orchestrator's run history for operators (pruned, never the record), a tracker's logged model for comparing runs (never served), a public catalogue beside the internal records (a contract for other tools).

(course-orchestration-ch16-built-audit)=
## The audit: walk the identities back

An audit is where the identities pay off.
A regulator, or the team itself, asks of one published number: which data, which pipeline, which model, and was the system healthy that day?
With every ingredient identified, owned once and recorded on every output, the answer is a walk along identities (plume → candidate → run → recipe and products → snapshots), ending in checks that compare what is stored with what it claims to be.
The important word is *re-derive*: a stored hash is a claim, and a hash computed again from the stored content is evidence.

```python
# 2 · pipeline: rebuild from the stored definition and re-hash
assert (
    pk.pipeline_hash(pk.loads(record["chain"]["definition"]["pre"]))
    == record["chain"]["h_pre"]
)
# 3 · model: the registry returns only bytes that hash to h_model
weights = registry.load_weights(record["model"]["h_model"])
```

The stored definition re-hashed to the recorded `h_pre`.
We then edited the stored definition, as someone tidying the records table might, changing `n_background` from 2,000 to 4,000, and the re-derived hash no longer matched, so the audit caught a record that had been changed after the run.
Audits come in three depths.
Reading the stored identities gives what the system claims, verifying hashes and snapshots gives that the claims are true (at the cost of keeping the original bytes), and recomputing the result gives the result itself again (at the cost of compute, and of every dependency still being installable).
For a number that goes into a notification to an operator, I would do the second for every audit and the third for a random result each month, done by someone who did not build the pipeline; what they cannot answer is the next fix.

(course-orchestration-ch16-built-tradeoffs)=
## Choosing identities

Content hashes give equal content an equal identity everywhere and deduplicate for free, whereas they are long and require everything to serialise deterministically.
Version numbers set by people are readable, whereas two versions can share content and one number can name two contents, because nobody bumps it.
Tool-issued ids are free and unique, whereas they mean something only inside that tool, so a record that holds only an orchestrator's run id dies with the orchestrator's retention.
For the basin study I would use content hashes for the chains, the model and the configuration, snapshot ids for the data, recorded versions for the code, and keep readable names (tags, file names) beside them as labels, never instead of them.

(course-orchestration-ch16-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is the opening problem: recording the tag `production` instead of the hash it pointed to.
On the day of the run the two meant the same thing; after the next promotion they do not, and every old record now claims the new model made it, which the rerun showed as a 7.0 % difference.

The classic mistake is unpinned dependencies, so that the code ingredient is "whatever pip installed".
Record the lockfile's hash and the container image's digest from the engineering course with every run, and a rerun a year later can install exactly that environment, or at least explain why it cannot.

Another is a seed set in one place and not another: the background sample is seeded but the patch sampler is not, or the seed is set by a global call that a worker process never runs.
Seeds belong in the configuration of the operator that draws, where the hash and the record see them.

The last is promising bitwise reproducibility across hardware, then losing days to a difference of 10⁻⁵ kg/h.
Promise a tolerance, record the device and the dtype, and keep bitwise equality for CPU tests.

(course-orchestration-ch16-built-exercises)=
## Exercises

::::{exercise} A colleague's run log
:label: ex-course-orchestration-ch16-built-log
A colleague's run log says `{"model": "emit-unet-latest", "data": "az://emit/patches.zarr", "config": "configs/permian.yaml", "date": "2026-10-14"}`. For each field, say why it is not an identity and what should replace it, and name what is missing.
::::

::::{solution} ex-course-orchestration-ch16-built-log
:class: dropdown
`emit-unet-latest` is a tag that moves; replace it with the model's content hash. `az://emit/patches.zarr` is a mutable path; replace it with the repository and the snapshot id read. `configs/permian.yaml` is a file that can be edited; replace it with the hash of the composed configuration, and keep the composed configuration itself in the record. `date` is when, not what; keep it, but it identifies nothing. Missing entirely: the chains' hashes and the code version.
::::

::::{exercise} Scenes processed today
:label: ex-course-orchestration-ch16-built-tile
The team wants a dashboard tile "scenes processed today". Three proposals: a counter the flow increments, a field in the orchestrator's run metadata, a query over the run records. Which one follows the rules, and what goes wrong with the other two?
::::

::::{solution} ex-course-orchestration-ch16-built-tile
:class: dropdown
The query: "processed today" is derived from runs, so it is computed, never stored. The counter is a second copy that drifts on every retry or crash between the work and the increment, which is how the build's counter said 76 for 73 scenes. The orchestrator's metadata is owned by the orchestrator, pruned on its schedule, and unknown to work done outside it.
::::

::::{exercise} The hash that does not match
:label: ex-course-orchestration-ch16-built-mismatch
An audit finds that re-hashing the stored chain definition does not give the recorded `h_pre`. List three causes, and what each says about the pipeline.
::::

::::{solution} ex-course-orchestration-ch16-built-mismatch
:class: dropdown
(1) The serialiser or a library changed how a parameter is written (a float's format, a renamed module, `np.float32`'s `repr`): the hash depended on more than the content, so pin and test the round trip ([chapter 13](#course-orchestration-ch13-built-pitfalls)). (2) An operator kept non-JSON state, such as an array or a closure, so the stored definition is lossy and rebuilds a different operator: the round-trip test was missing. (3) The record was edited after the run, as in the build: the records were not immutable, and recorded-time history ([databases chapter 18](#course-databases-ch18-built)) should show who changed it. In each case the recorded hash, not the re-derived one, is the evidence of what ran.
::::

(course-orchestration-ch16-built-gave)=
## What the chapter gave back

Every run of the basin study now writes a record that names its five ingredients and its environment by identities computed from content, a rerun from that record reproduces the published number to the last printed digit, differences from seeds and floating point are measured and explained rather than chased, each value has one owner, and an audit re-derives the identities instead of trusting them.
[Chapter 17](#course-orchestration-ch17) watches these records for failures and cost, and [chapter 19](#course-orchestration-ch19) gives the model's hash its registry.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-orchestration-ch16)) and three plume-watch dropdowns, "The five ingredients of a run", "One owner per value" and "Audit: walking a result back", which this page absorbs. The format is [](#design-built-chapters).
Every code block in the chapter's body ran with pipekit-ops 0.4.2 (`pipeline_hash`, `dumps`, `loads`) and NumPy 2.5.5 on one illustrative scene and a toy rate, except `registry.load_weights`, which stands for chapter 19's registry and was replaced in the build by a dictionary keyed by the weights' hash. The figure is drawn by `docs/images/course_orchestration_ch16/make_svgs.py`. The exercise solutions were not run.
:::

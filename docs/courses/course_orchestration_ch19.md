---
title: "Training at scale: a detector that scored 80 % and met a new site"
subtitle: "GeoStack · Orchestration · chapter 19, built · 11 December 2026"
short_title: "19 · Training, built"
description: "The nineteenth chapter of the orchestration course, built. It starts from a plume detector whose validation said 80 % and whose first weeks on two new sites said 60 %, trained by a job that was pre-empted twice and resumed with a fresh optimiser; and it teaches training at scale on the methane pipeline: splits that respect space and time, a loader that keeps the device fed, checkpoints that hold everything a run needs to continue exactly, data parallelism as averaged gradients, and a model registry that separates the bytes, the promotion and the training record. Every step runs with JAX, optax, pipekit's Prefetch and pipekit-experiment's registry on illustrative patches."
label: "course-orchestration-ch19-built"
date: "2026-12-11"
keywords: ["orchestration", "training", "checkpoints", "data loaders", "leakage", "model registry", "JAX", "pipekit"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

The nineteenth chapter of the [orchestration](#course-orchestration) course, built.
It takes the card for [training at scale](#course-orchestration-ch19) and works through it on the basin study's plume detector, starting from a validation score that did not survive two new sites.
Along the way we split patches by site instead of at random, keep the device fed with a prefetching loader, checkpoint everything a run needs to continue exactly, show that data parallelism is an average of gradients, and store the trained model under its content hash with its promotion as a separate decision.

+++

:::{important} TL;DR
- A random split of overlapping patches leaks: the detector scored 0.80 balanced accuracy on a random validation set and 0.60 on two sites it had never seen, which is what a split by site measured from the start.
- A checkpoint must hold the weights, the optimiser state, the step and the data position: resumed with all four, the run's parameters were bitwise equal to an uninterrupted run; resumed with a fresh optimiser, the loss over the next 20 steps was 15 times higher.
- Restarting the data from the beginning after a stop at batch 30 of 56 showed 1,664 patches twice and 1,680 never, in the same epoch.
- A loader that reads in line starved the device (busy 41 % of each step); `pipekit_ops.Prefetch` with a depth of 2 raised it to 64 %.
- Data parallelism over 4 devices with 16 patches each gave the gradient of one batch of 64 to within 10⁻⁷, so the effective batch is the global one, and the learning rate belongs to it.
:::

(course-orchestration-ch19-built-problem)=
## The problem: 80 % on paper, 60 % in the field

In November the team trained a new plume detector for the basin study on patches from eight sites, held out a random 20 % of the patches for validation, and got a balanced accuracy of 0.80.
The training job ran on pre-emptible GPUs and was stopped twice; each time it resumed from the last saved weights with a freshly built optimiser, and the loss curve showed two bumps nobody looked at closely.
The detector went into a shadow deployment on two new sites, and over its first weeks it agreed with analysts about 60 % of the time.
The number on paper and the number in the field were measuring different things, and the training run could not be reproduced to check which.

The card describes training as a factory that runs for days: it must be fed steadily, survive a power cut and leave a record of everything it did.
Each of those three, done carelessly, produced part of November.
So the question for this chapter is how to run a training job so that its validation score means what it says, an interruption changes nothing, the device is busy, and the result can be found, verified and promoted without confusion.

The basin study is the course's running example ([](#course-orchestration-running-example)), and this chapter serves stage 5 (*Reprocess*) ([](#tbl-course-orchestration-stages)).
It builds on [chapter 3](#course-orchestration-ch3) for streaming reads, on [chapter 8](#course-orchestration-ch8) for devices and sharding, and on [chapter 16](#course-orchestration-ch16-built) for identities.
The patches are illustrative (8 sites, 24 scenes each, 16 × 16-pixel patches of 4 bands cut with a stride of 8 so that neighbours overlap by half, a plume in half the scenes), the model is a small multilayer perceptron in JAX, and every number below comes from running the steps.

(course-orchestration-ch19-built-leakage)=
## Splits that respect space and time

Patches cut from the same scene are not independent.
Neighbouring patches share half their pixels, every patch of a scene shares its surface texture, and every scene of a site shares its background spectrum, so a model can do well on a held-out patch by recognising the scene it came from.
A random split puts each scene's patches on both sides, and the validation score then measures memory as well as skill.
This is **leakage**, and in geoscience its usual source is space and time: the training set and the validation set are close in one or the other.

We trained the same network twice for 1,500 steps.
With a random 80/20 split of the 4,800 patches, it reached 1.00 on its training patches and 0.80 on its validation patches.
With a split by site (sites 0 to 5 for training, 6 and 7 for validation), it reached 1.00 on training and 0.60 on validation.
The first model, evaluated on sites 6 and 7 as well, scored 0.97, but only because their patches had been in its training set; on genuinely new sites the only honest estimate is the second, 0.60, which is what the field reported.
I would split by site for a detector meant to find plumes at new sites, by time for one meant to keep watching the same sites, and by both when there is enough data, and write the split's rule into the run record so the number says what it measured.

(course-orchestration-ch19-built-checkpoints)=
## Checkpoints that resume exactly

A training run is a sequence of states, and a checkpoint is one of them written down.
The state is more than the weights.
Adam keeps a running mean and variance of each parameter's gradient, so the **optimiser state** is as large as the weights and as much a part of the run; the **step** decides the learning-rate schedule; and the **data position** decides which batch comes next.
A run resumed from all four continues exactly where it stopped, provided the data order is a function of the seed and the step rather than of how long the loader has been running:

```python
# Shapes: TR training patches; batches of B = 64; n = |TR| // B batches per epoch


def batch(b: int, seed: int) -> np.ndarray:
    # batch b = slice i of a shuffle seeded by (seed, epoch e), where b = e·n + i
    e, i = divmod(b, n)
    order = np.random.default_rng([seed, e]).permutation(TR)
    return order[i * B : (i + 1) * B]


checkpoint = {"params": params, "opt_state": opt_state, "step": b, "seed": seed}
```

We ran 600 steps without a stop, then the same 600 stopped at step 300, checkpointed and resumed.
With the weights, the optimiser state and the step restored, the parameters at step 600 were bitwise equal to the uninterrupted run's.
Restoring only the weights and building a fresh optimiser, as November's job did, the loss over steps 301 to 320 averaged 0.0119 against 0.0008, fifteen times higher, because Adam's step sizes started again from scratch.
The run recovered by step 600, so the damage here was a bump, but it is a bump in every pre-empted run, and it makes the run impossible to reproduce.

(fig-course-orchestration-ch19-built-resume)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-co-er-scroll

```{image} ../images/course_orchestration_ch19/resume-light.svg
:class: gs-only-light
:alt: Training loss, averaged over 5 steps, against step from 250 to 400 for three runs, on a log scale. The uninterrupted run and the run resumed from a full checkpoint at step 300 lie exactly on top of each other. The run resumed with a fresh optimiser jumps by about an order of magnitude at step 300 and takes tens of steps to come back down.
```

```{image} ../images/course_orchestration_ch19/resume-dark.svg
:class: gs-only-dark
:alt: Training loss, averaged over 5 steps, against step from 250 to 400 for three runs, on a log scale. The uninterrupted run and the run resumed from a full checkpoint at step 300 lie exactly on top of each other. The run resumed with a fresh optimiser jumps by about an order of magnitude at step 300 and takes tens of steps to come back down.
```
:::

:::{div}
:class: gs-figcap
Three runs around a stop at step 300, as the build trained them. A checkpoint with the optimiser state continues the uninterrupted curve exactly; one without it starts Adam again and the loss jumps.
:::
::::

The data position matters in the same way.
We stopped a run at batch 30 of a 56-batch epoch and resumed it from batch 0, as a loader that does not record its position would.
By the end of the epoch, 1,664 patches had been seen twice and 1,680 not at all, whereas the uninterrupted epoch saw each patch once (bar the 16 left over by the last partial batch).
A checkpoint is also only useful if it is whole, so write it atomically as in [chapter 15](#course-orchestration-ch15-built-atomic) (Orbax does this for JAX), and keep the last few, since the latest is the one most likely to be half written when the node dies.

(course-orchestration-ch19-built-loader)=
## Keeping the device fed

A training step has two halves, getting the next batch and computing on it, and a device waiting for data is a device being paid for to do nothing.
We gave each batch a read-and-decode time of 12 ms and each step 10 ms of device work.
Read in line, a step took 24.4 ms and the device was busy 41 % of it.
With `pipekit_ops.Prefetch`, which runs the read in a thread up to `depth` items ahead of the consumer, a step took 15.6 ms and the device was busy 64 % of it.

```python
# read up to 2 batches ahead, in input order, while the device computes
for xb, yb in pk.Prefetch(Load(), depth=2)(range(n_steps)):
    params, opt_state, loss = step(params, opt_state, xb, yb)
```

The rest of the gap is the read itself: at 12 ms per batch against 10 ms of compute, one reader cannot keep up, and more readers (Prefetch's `executor="process"`, or a loader with several workers such as Grain) or cheaper reads (patches stored in the training layout, [databases chapter 21](#course-databases-ch21)) are the next steps.
The rule of thumb is to measure the device's busy fraction before buying a bigger device.

(course-orchestration-ch19-built-parallel)=
## Data parallelism is an average

With several devices, the usual first step is **data parallelism**: each device holds a copy of the weights, computes the gradient on its share of the batch, and the gradients are averaged before the update.
Because the loss is a mean over examples, the average of the shards' gradients is the gradient of the whole batch:

```{math}
:label: eq-course-orchestration-ch19-built-dp
\nabla_\theta \mathcal{L}_B(\theta) = \frac{1}{K} \sum_{k=1}^{K} \nabla_\theta \mathcal{L}_{B_k}(\theta)
```

where B is the global batch, B_k the shard on device k of K, all of equal size, and ℒ the mean loss.
Intuitively, four devices with 16 patches each take exactly the step one device would take with 64.
We checked it on the detector: the averaged gradient of four shards of 16 matched the gradient of the batch of 64 to within 8.9 × 10⁻⁸.

The consequence is the card's trade-off.
Adding devices at a fixed batch per device grows the **effective batch**, and a larger batch gives a less noisy gradient, so the learning rate that worked for 64 is usually too small for 256; the common starting point is to scale it with the batch and warm it up, then tune.
Model and pipeline parallelism, which split the network rather than the batch, matter for models too large for one device, which the basin study's detectors are not.

(course-orchestration-ch19-built-registry)=
## The model: bytes, promotion and record

"The model" means three things, and they deserve three owners.
The **bytes** are the weights and the operator they configure, stored under a content hash in a registry.
The **promotion** is the decision that this hash is in production for the detector, a row with who decided and when.
The **training record** (curves, the data and labels used, the split) belongs to an experiment tracker, which points at the hash.

pipekit-experiment's registry stores a model operator and its weights under

```{math}
:label: eq-course-orchestration-ch19-built-hmodel
h_\mathrm{model} = \mathrm{SHA256}\big(\mathrm{json}(s) \,\Vert\, \mathtt{0x00} \,\Vert\, w\big)
```

where s is the operator's state (class and configuration) and w the weight bytes.
Intuitively, the same weights stored twice are one entry, and bytes that no longer hash to h_model are refused on load.

```python
# h_model = SHA256(json(s) ‖ 0x00 ‖ w)
h_model = registry.store(PlumeMLP(hidden=128, patch=16, bands=4), weights=weights)
weights = registry.load_weights(h_model)  # re-hashed on every load
```

The build stored the detector as `e5b88baf…`; storing it again returned the same hash, and after one byte of `weights.bin` was changed on disk, `load_weights` raised `HashMismatchError`.
Promotion then moves a pointer, never the bytes, and a run resolves it once.
We promoted a retrained model halfway through a morning of 40 scenes: resolving the tag `production` per scene split the morning 20 and 20 across two models, whereas resolving it once at the start of the run used one model for all 40, and the run's record named it ([chapter 16](#course-orchestration-ch16-built-rerun) showed what a record of the tag costs).
A new h_model then gives a new recipe identity ([chapter 15](#course-orchestration-ch15-built-done)), so promotion and reprocessing are the same event.

(course-orchestration-ch19-built-tradeoffs)=
## Choosing how to train

Bigger effective batches use more devices and finish sooner, whereas they may need a new learning rate and more warm-up.
Frequent checkpoints make pre-emption cheap, whereas each costs time and storage (an optimiser state as large as the weights, written atomically); every few minutes of work is the usual balance for pre-emptible machines.
A content-addressed registry with a promotion row verifies bytes and audits promotion, whereas a tracker's built-in registry is one tool with a good interface that does not verify bytes on load and ties promotion to the tool.
For the basin study I would split by site and time, train on pre-emptible devices with full checkpoints every few minutes and a prefetching loader, store models in a content-addressed registry, and keep promotion as a row in the records database.

(course-orchestration-ch19-built-pitfalls)=
## Where it goes wrong

The pitfall the build reproduced first is leakage across space: a random split of overlapping patches gave 0.80 where new sites gave 0.60, and no amount of training fixes a validation set that shares scenes with the training set.

The classic mistake is a checkpoint without the optimiser state, which turns every pre-emption into a loss spike (fifteen times, here) and makes the run irreproducible; close behind it is a checkpoint without the data position, which skews an epoch.

Another is a loader that starves the device, which is invisible in the loss and obvious in the device's busy fraction.

The last is loading by tag inside each task (`registry.load("production")` per scene): scenes before a promotion use the old model, scenes after use the new one, and the run's record names neither correctly.

(course-orchestration-ch19-built-exercises)=
## Exercises

::::{exercise} A shadow deployment
:label: ex-course-orchestration-ch19-built-shadow
A retrained detector scores better on the benchmark, but analysts suspect it misses small plumes. Describe a shadow deployment that runs it beside production for two weeks without notifying anyone from its outputs, using only the identities in this chapter.
::::

::::{solution} ex-course-orchestration-ch19-built-shadow
:class: dropdown
Store the new weights (a new h_model) with status `candidate`. Run the daily flow twice, once with the production hash and once with the candidate's. The candidate's recipe identity differs, so its runs and candidates are separate rows naming the candidate model, and the notification step reads only outputs of the production recipe. After two weeks, compare per scene the candidates found by one model and not the other, with analysts' labels on both, and look at small plumes in particular. Promote only if the comparison holds; nothing has to be deleted either way.
::::

::::{exercise} What a split should hold out
:label: ex-course-orchestration-ch19-built-split
The detector will be used for three jobs: discovery at sites never seen, monitoring known sites next year, and reprocessing last year's archive. Which split estimates its skill for each?
::::

::::{solution} ex-course-orchestration-ch19-built-split
:class: dropdown
Discovery: hold out whole sites, as in the build, since the question is how it does somewhere new. Monitoring next year: hold out the most recent months at the same sites, since the question is how it does later where it was trained. Reprocessing last year: the sites and the period are both in the training data, so a held-out set of scenes (whole scenes, never patches) from that period is the right estimate, and it will be the most optimistic of the three. Report each number with the split that produced it.
::::

::::{exercise} Four times the devices
:label: ex-course-orchestration-ch19-built-scale
Training moves from one GPU with batches of 64 to four GPUs with 64 each. What changes in the run, what must the checkpoint now hold, and what has to be recorded for the run to be reproducible?
::::

::::{solution} ex-course-orchestration-ch19-built-scale
:class: dropdown
The effective batch becomes 256, so the learning rate and warm-up probably need changing (a scaled rate is the usual start). The checkpoint still holds one copy of the weights and the optimiser state (they are replicated), the step, the seed and the global data position, from which each device's shard is derived. The record needs the device count and the per-device batch as well as the global one, since the same seed with a different device count gives a different sharding of the data and, through reduction order, slightly different numbers.
::::

(course-orchestration-ch19-built-gave)=
## What the chapter gave back

The basin study's detector now trains on splits that say what they measure, resumes exactly from checkpoints that hold its whole state, keeps its device busier with a prefetching loader, scales across devices as an averaged gradient, and leaves the registry a verified, content-addressed model whose promotion is a separate, recorded decision.
[Chapter 18](#course-orchestration-ch18) scores it on the benchmark cards, and [chapter 20](#course-orchestration-ch20) serves it.

:::{admonition} Sources and status
:class: dropdown
Built on 11 December 2026 from the chapter card ([](#course-orchestration-ch19)) and its plume-watch dropdown "Models: bytes, promotion and training records", which this page absorbs. The format is [](#design-built-chapters).
Every code block in the chapter's body ran with JAX 0.12 on CPU, optax 0.2.9, pipekit-ops 0.4.2 (`Prefetch`) and pipekit-experiment's `LocalModelRegistry` at the pinned pipekit, on illustrative patches; the read and device times in the loader section are stand-in sleeps, so the busy fractions are from one run on one machine. The figure is drawn by `docs/images/course_orchestration_ch19/make_svgs.py` from the build's loss curves. The exercise solutions were not run.
:::

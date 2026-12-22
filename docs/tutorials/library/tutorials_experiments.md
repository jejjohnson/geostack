---
title: "Running experiments: the tutorial map"
subtitle: "GeoStack · library tutorials · 22 December 2026"
short_title: "Running experiments"
description: "One loop, fit, score, store: pipekit's own list of 68 notebooks in 26 chapters, each with its level, its role and what you call in it, with what is owned elsewhere and what is missing."
label: "tutorials-exp"
date: "2026-12-22"
keywords: ["tutorials", "experiments", "training loops", "hyperparameter sweeps", "benchmarks", "model registry", "content hash", "JAX", "scan", "pipekit-train", "pipekit-evaluate", "pipekit-experiment", "pipekit-jax"]
---

+++ {"part": "abstract"}

An experiment compares what a model predicts with a reference and decides what to run next, so every experiment is the same loop: fit a model, score it against the reference, and store it with its score.
This page shows that loop, and then lists pipekit's 68 notebooks, on simulations, analyses, reanalyses, training and learning as experiments that can be run again.

+++

Each library's list was copied from its own contents page on 22 December 2026, so its chapters, numbers and tags are the ones you find there.
[Levels, roles and what you call](#library-tutorials-tags) says what the tags mean, and most of the text around the lists is from 8 December.
The list this page had before, with the key equations and the sources, is [in the history](https://github.com/jejjohnson/geostack/blob/e27578d/docs/tutorials/library/tutorials_experiments.md).

Ownership notes.

- The `pipekit` distribution is an umbrella that installs the seven packages and holds no code. Since 0.2.0 the core is `pipekit_ops`, so the `pipekit.Sequential` named on the variational and filtering pages is `pipekit_ops.Sequential`.
- pipekit owns the loops and the seams, not the algorithms. A model, a loss or a sampler is taught by the library that writes it, and a pipekit tutorial uses a few lines of toy code in its place.
- The metrics that pipekit-evaluate tags and collects live in the carrier libraries (`xrops.metrics`, diagnostix), and the probabilistic models that pipekit-train fits through NumPyro and BlackJAX are taught by pyrox.
- pipekit-cycle (assimilation cycles) is the other stateful loop of the workspace, in chapters [6](#tutorials-exp-pipekit-6), [13](#tutorials-exp-pipekit-13) and [14](#tutorials-exp-pipekit-14); `ScanCycle` of pipekit-jax compiles its contract.

(tutorials-exp-frame)=
## One loop: fit, score, store

A step that remembers where it is between calls (an optimiser step, a sweep point, a time step) takes the stateful form of a pipekit operator,

$$
(x_t, s_t) = o(x_{t-1}, s_{t-1})
$$ (eq-exp-stateful)

where $x_t$ is the carrier after call $t$ and $s_t$ a `CarryState` (the step and optimiser state of `TrainerCarryState`), and it chains with the pipe like any other step.
A training run is $o$ with an optimiser step: $x$ is the model and $s$ the step count and optimiser state, and the run returns the trained operator together with an artifact that pins what it used.
Every step records its class and its arguments, so a pipeline $p$ has a content hash over its state $s_p$ written with sorted keys,

$$
h(p) = \mathrm{SHA256}(\mathrm{json}(s_p))
$$ (eq-exp-hash)

and two pipelines share $h$ exactly when they are configured the same.
The modeling cycle of the GeoStack exists to compare predictions with references and decide the next loop; on this page that comparison is a score, and a stored model with its score is what the decision reads.
Each step of the curriculum changes one thing in this loop.

| Step | What changes | Examples | Owner |
| --- | --- | --- | --- |
| A fit is an operator | the state is a model and an optimiser | `TrainingLoop`, `TrainingArtifact` | [pipekit chapter 16](#tutorials-exp-pipekit-16) |
| Data has a hash | what the fit read is recorded | `ArrayDataset`, `CachedDataset`, `content_hash` | [pipekit chapter 16](#tutorials-exp-pipekit-16) |
| Losses, callbacks, sweeps | what is minimised, and the loop around it | `MSE`, `EarlyStopping`, `HyperSweep` | [pipekit chapter 17](#tutorials-exp-pipekit-17) |
| Bayesian backends | the objective is a model, not a loss | `NumpyroTask`, `BlackjaxTask` | [pipekit chapter 18](#tutorials-exp-pipekit-18) |
| Other trainers and devices | the same config, another backend | `KerasTask`, `ShardingSpec` | [pipekit chapter 19](#tutorials-exp-pipekit-19) |
| The output is scored | tagged values against a reference | `MetricScorer`, `evaluate`, `EvaluationReport` | [pipekit chapter 11](#tutorials-exp-pipekit-11) |
| Scored against a ladder | each rung against the one below | `Benchmark`, `Cell`, `rank` | [pipekit chapter 12](#tutorials-exp-pipekit-12) |
| The model is stored | a model under its hash | `LocalModelRegistry`, `tag` | [pipekit chapter 23](#tutorials-exp-pipekit-23) |
| The run is recorded | config, metrics and files of a run | `ExperimentTracker`, `InferenceArtifact` | [pipekit chapter 24](#tutorials-exp-pipekit-24) |
| The operator is a pytree | `jit` and `grad` through the loop | `JaxOperator`, `ScanCycle` | [pipekit chapter 7](#tutorials-exp-pipekit-7) |
| A trained pytree is stored | weights by hash, skeleton in code | `JaxModelOp`, `from_registry` | [pipekit chapter 20](#tutorials-exp-pipekit-20) |

The packages split along the stateful form, and pipekit-jax joins them.

| | Stateful (fit) | Stateless (score and store) |
| --- | --- | --- |
| Call | (carrier, state) in and out | carrier in, carrier out |
| What it remembers | a step count, an optimiser state | nothing between calls |
| Typical job | train, sweep, roll out | score, rank, store, load |
| Packages | pipekit-train, pipekit-jax's scans | pipekit-evaluate, pipekit-experiment |
| Resuming | call again on the returned state | rerun on the same input |

**The fit, read off the stateful form.** A training loop is [](#eq-exp-stateful) with an optimiser step as $o$, a sweep is a loop over training loops, and the Bayesian and Keras backends change what $o$ does inside while the loop and its artifact stay the same.

**The ends of a pipeline.** pipekit-evaluate turns an output and a reference into tagged values, and pipekit-experiment stores the pipeline that made it under $h(p)$ of [](#eq-exp-hash), so a score, a model and its configuration point at each other by hash.

**The loop as one program.** pipekit-jax makes the operators pytrees, so a rollout of $n$ steps compiles to one `jax.lax.scan` and `jax.grad` goes through it, and a trained model travels as weights in the registry.

(tutorials-exp-pipekit)=
## pipekit: Run it again (68 notebooks)

These are pipekit's own chapters and notebooks, with pipekit's numbers, so 1.1 is the same notebook here and there.
[pipekit's page](https://jejjohnson.github.io/pipekit/tutorials/) is the source: it also gives each chapter's objectives and equations, and lists what has to be built first.
★ marks its core path, and ⚒ a notebook that needs code we don't have yet.

:::{dropdown} The contents as a tree
```text
L1    sentence                Run it again (68)        ★ = core path, ⚒ = needs new code

                              I · One step                                                  pipekit-ops, pipekit-array
L2    noun                      1  A step is an operator
L3  ✓ noun         structure       1.1 ★ An operator: a function with a config, a name and a record
L3  ◐ noun         structure       1.2 ★ Pipes, graphs and branches
L3  ○ verb         structure       1.3   Seeing inside a pipeline: summaries, diagrams, taps and timings
L2    adjective                 2  The same config, the same name
L3  ○ noun         primitive       2.1 ★ The record and its hash
L3  ○ adverb       strategy        2.2 ★ Cache by hash: a rerun reads instead of computing
L3  ○ verb         primitive       2.3   Loading a pipeline you did not write: the sandbox
L3  ○ verb         primitive       2.4   Your own operator: the round-trip and hash tests
L2    adjective                 3  Arrays by dim name
L3  ◐ adjective    structure       3.1 ★ Dims by name on NumPy, JAX and xarray
L3  ○ adjective    structure       3.2   One kernel on every carrier
L3  ◐ adverb       strategy        3.3   NumPy or JAX, and the guard that reports a move

                              II · Many runs                                                pipekit-ops
L2    verb                      4  One input, then a thousand
L3  ◐ verb         structure       4.1 ★ Map over regions with a bounded window
L3  ○ adverb       strategy        4.2 ★ Failures that do not stop the run
L3  ○ verb         structure       4.3   Fold and Prefetch: forty years of files in one pass
L2    verb                      5  Loops that stop and resume
L3  ○ verb         structure       5.1 ★ Until, Stop and a run that resumes
L3  ○ adverb       strategy        5.2   When a stage is due: schedules and their combinations
L3  ○ adverb       strategy        5.3   Deadlines and signals: a job that is killed and picks up

                              III · Simulation                                              pipekit-cycle, pipekit-jax, sesmax-experiment
L2    noun phrase               6  A simulation is a cycle
L3  ○ noun phrase  model           6.1 ★ A model step as a forward model, a run as a cycle
L3  ○ noun         model           6.2   Composite models and the history a run keeps
L2    adverb                    7  The whole run under one jit
L3  ○ adverb       model           7.1 ★ ScanCycle and Rollout: n steps in one scan
L3  ○ adverb       strategy        7.2 ★ Gradients through a rollout: store, checkpoint or truncate
L3  ○ noun         structure       7.3   JaxOperator and its contract check
L2    noun phrase               8  Ensembles and perturbed parameters
L3  ○ noun phrase  model           8.1 ★ An ensemble of initial states, looped and vmapped
L3  ○ noun phrase  structure       8.2 ★ A perturbed-parameter ensemble: a grid, a map and a cache
L2    adverb                    9  Long runs
L3  ○ adverb       algorithm       9.1 ★ Years in chunks: monitors, checkpoints and a restart
L3  ○ noun         structure       9.2   A scenario as a spec file, and the command line

                              IV · Analysis                                                 pipekit-ops, pipekit-array, pipekit-evaluate
L2    noun                      10 An analysis is a graph
L3  ◐ noun         structure       10.1 ★ Anomalies, a climatology and a trend as one pipeline
L3  ✓ adverb       structure       10.2   Patches in padded batches, and a scikit-learn model over named dims
L3  ✓ verb                         10.3   A trained model over a region, as a pipeline
L2    verb                      11 Scores you can diff
L3  ◐ verb         primitive       11.1 ★ Scorers, tags and the evaluation report
L3  ○ verb         structure       11.2 ★ Two runs compared: filter, diff, rank and the report's hash
L2    verb                      12 The benchmark ladder
L3  ○ noun         model           12.1 ★ Tasks, rungs and the oracle: the benchmark cube
L3  ○ noun         strategy        12.2   Which reference each rung is scored against

                              V · Reanalysis                                                pipekit-cycle
L2    verb                      13 Forecast, then analysis
L3  ◐ verb         model           13.1 ★ A DA cycle: forward model, observation operator, analysis step
L3  ◐ adverb       model           13.2 ★ Ensembles, with inflation and localisation as protocols
L3  ○ adverb       model           13.3   Windows: smoothers, sliding windows and back-and-forth nudging
L2    noun phrase               14 A reanalysis production run
L3  ○ noun phrase  model           14.1 ★ Thirty years in windows: cached, stored and restartable
L3  ○ noun         primitive       14.2   What was assimilated: the provenance of a reanalysis
L3  ○ verb         primitive       14.3   Two versions of a reanalysis: diff the pipelines, diff the scores
L2    verb                      15 Observing-system experiments
L3  ○ noun                         15.1 ★ A nature run, synthetic observations and a free run              ⚒
L3  ○ verb                         15.2   Irregular observations aligned to windows                        ⚒
L3  ○ verb                         15.3   Does a new buoy array help? The OSSE benchmark                   ⚒

                              VI · Training                                                 pipekit-train
L2    verb                      16 A fit is an operator
L3  ✓ verb         strategy        16.1 ★ The training loop: an MLP, an emulator and the artifact
L3  ○ noun         structure       16.2 ★ Datasets and their hashes: arrays, iterables, mixtures, a cache
L3  ○ noun                         16.3   Splits that do not leak, by year and by region                   ⚒
L3  ✓ adverb       strategy        16.4   Feeding the loop from Grain, and resuming mid-epoch
L2    adverb                    17 Losses, callbacks and sweeps
L3  ○ noun         structure       17.1 ★ Losses, callbacks and the run's history
L3  ◐ verb         strategy        17.2 ★ A sweep over the learning rate and the width
L2    noun phrase               18 Bayesian backends
L3  ✓ noun phrase  strategy        18.1 ★ SVI and NUTS through the loop, with NumPyro
L3  ✓ adverb       strategy        18.2   NUTS from BlackJAX on the same model
L2    adverb                    19 Other trainers, more devices
L3  ✓ adverb       strategy        19.1   One config on Keras
L3  ○ adverb       strategy        19.2   A batch over a mesh of devices

                              VII · Learning                                                pipekit-train, pipekit-cycle
L2    noun                      20 Simulate, train, swap in
L3  ◐ noun         model           20.1 ★ An emulator trained on simulations replaces the model in the cycle
L3  ◐ noun phrase  structure       20.2   The same simulations read backwards: an amortised posterior
L2    verb                      21 Learning from the cycle
L3  ○ verb         model           21.1 ★ The model's error, learned from thirty years of analysis increments
L3  ○ verb         structure       21.2   Retraining as new years arrive: a growing dataset and a moving tag
L2    verb                      22 The experiment that chooses its next run
L3  ○ verb         model           22.1 ★ Fit, choose, simulate, refit: a loop of experiments
L3  ○ adverb       model           22.2   Stopping when the answer stops changing

                              VIII · Keep it                                                pipekit-experiment, pipekit-jax
L2    verb                      23 Models stored under their hash
L3  ◐ verb         structure       23.1 ★ Store, tag and load: the registry
L3  ◐ noun         model           23.2 ★ Weights by hash, the skeleton in code
L3  ✓ verb         structure       23.3   Train, register, forecast
L2    noun                      24 The record of a run
L3  ○ noun         structure       24.1 ★ Run, metrics, artifacts and provenance
L3  ○ adverb       strategy        24.2   Writers and trackers: JSON lines, MLflow, a fan-out
L3  ○ adjective    structure       24.3   Steps a crash cannot corrupt
L2    adverb                    25 Outside orchestrators
L3  ○ adverb       strategy        25.1   Configs from Hydra, steps in Metaflow
L3  ○ noun         structure       25.2   Data versions with DVC, recorded in the run

                              IX · Capstones
L1    sentence                  26 Capstones
L1  ○ sentence     primitive       26.1 ★ The basin end to end: simulate, reanalyse, train, score, store, rerun from one hash
L1  ○ sentence     model           26.2   A gyre's perturbed-parameter ensemble, scored on the ladder
L1  ○ sentence     structure       26.3 ★ An emulator benchmark: three rungs, two reanalyses, one report
```
:::

### Part I · One step

*What is one step of an experiment, and how do you know it is the same step next time?*

(tutorials-exp-pipekit-1)=
#### 1 · A step is an operator

**Level 2 · noun.** One step, and the pipeline it belongs to. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch1).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1 ★ | An operator: a function with a config, a name and a record | noun | `Operator` (structure) | sea temperature of one basin | `Operator`, `get_config`, `Lambda`, printing | exists, quickstart, tour |
| 1.2 ★ | Pipes, graphs and branches | noun | `Graph` (structure) | sea temperature of one basin | `Sequential`, `Graph`, `Fanout`, `Switch`, `When` | rework, a bigger graph |
| 1.3 | Seeing inside a pipeline | verb | `Profile` (structure) | sea temperature of one basin | `summary`, `plot`, `Tap`, `Snapshot`, `Profile`, `ShapeTrace` | new |

(tutorials-exp-pipekit-2)=
#### 2 · The same config, the same name

**Level 2 · adjective.** Named by its config, so equal steps have equal names. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch2).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 2.1 ★ | The record and its hash | noun | `pipeline_hash` (primitive) | sea temperature of one basin | `dumps`, `loads`, `pipeline_hash`, `fingerprints`, sorted JSON | new |
| 2.2 ★ | Cache by hash: a rerun reads instead of computing | adverb | `Cache` (strategy) | sea temperature of one basin | `Cache`, `DirectoryStore`, `store_scope`, hits and misses | new |
| 2.3 | Loading a pipeline you did not write: the sandbox | verb | `loads_sandboxed` (primitive) | sea temperature of one basin | `loads_sandboxed`, `register`, the allowlist | new |
| 2.4 | Your own operator: the round-trip and hash tests | verb | `assert_round_trip` (primitive) | sea temperature of one basin | `assert_round_trip`, `assert_hash_sees`, `model_digest` | new |

(tutorials-exp-pipekit-3)=
#### 3 · Arrays by dim name

**Level 2 · adjective.** Labelled: a step that names its dims runs on any array. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch3).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 3.1 ★ | Dims by name on NumPy, JAX and xarray | adjective | `DimArray` (structure) | sea temperature of one basin | `DimArray`, `Sel`, `Reduce`, `Coarsen`, `Window`, `from_xarray` | rework, tour |
| 3.2 | One kernel on every carrier | adjective | `KernelOp` (structure) | sea temperature of one basin | `KernelSpec`, `KernelOp`, `elementwise`, the einx bridge | new |
| 3.3 | NumPy or JAX, and the guard that reports a move | adverb | `guard` (strategy) | sea temperature of one basin | `guard`, `backend_of`, `to_backend`, `jit_report` | rework, guards |

### Part II · Many runs

*How do you run one step a thousand times, and keep going when some of them fail?*

(tutorials-exp-pipekit-4)=
#### 4 · One input, then a thousand

**Level 2 · verb.** Repeat the step over a thousand inputs. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch4).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 ★ | Map over regions with a bounded window | verb | `Map` (structure) | regions of the basin | `Map`, executors, `max_in_flight`, input order | rework, ETL over many regions |
| 4.2 ★ | Failures that do not stop the run | adverb | `Retry` (strategy) | regions of the basin | `on_error="collect"`, `MapError`, `Retry`, `Timeout`, `Quarantine` | new |
| 4.3 | Fold and Prefetch: forty years of files in one pass | verb | `Fold` (structure) | sea temperature of one basin | `Fold`, associativity, `Prefetch`, a running climatology | new |

(tutorials-exp-pipekit-5)=
#### 5 · Loops that stop and resume

**Level 2 · verb.** Stop the loop, and pick it up again. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch5).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 5.1 ★ | Until, Stop and a run that resumes | verb | `Until` (structure) | sea temperature of one basin | `Until`, `Stop(resumable=…, complete=…)`, resuming | new |
| 5.2 | When a stage is due: schedules and their combinations | adverb | `EveryN` (strategy) | sea temperature of one basin | `EveryN`, `EveryInterval`, `EveryWallSeconds`, `AnyOf`, `AllOf` | new |
| 5.3 | Deadlines and signals: a job that is killed and picks up | adverb | `Deadline` (strategy) | sea temperature of one basin | `Deadline`, `StopOnSignal`, `opened` | new |

### Part III · Simulation

*How do you run a model forward in time, fast, many times, and for years?*

(tutorials-exp-pipekit-6)=
#### 6 · A simulation is a cycle

**Level 2 · noun phrase.** A simulation, as a step and the state it threads through time. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch6).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1 ★ | A model step as a forward model, a run as a cycle | noun phrase | `Cycle` (model) | Hasselmann's stochastic climate model | `ForwardModel`, `CallableForward`, `Cycle`, red noise | new |
| 6.2 | Composite models and the history a run keeps | noun | `CompositeForward` (model) | Hasselmann's stochastic climate model | `CompositeForward`, `save_history`, `history_stride` | new |

(tutorials-exp-pipekit-7)=
#### 7 · The whole run under one jit

**Level 2 · adverb.** Compiled as one scan, with a price for the gradient. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch7).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 7.1 ★ | ScanCycle and Rollout: n steps in one scan | adverb | `ScanCycle` (model) | Hasselmann's stochastic climate model | `ScanCycle`, `Rollout`, `run` with a history, compile time | new |
| 7.2 ★ | Gradients through a rollout: store, checkpoint or truncate | adverb | `RecursiveCheckpointAdjoint` (strategy) | Hasselmann's stochastic climate model | reverse mode, `checkpoint`, `truncate`, the five adjoint records | new |
| 7.3 | JaxOperator and its contract check | noun | `JaxOperator` (structure) | Hasselmann's stochastic climate model | `JaxOperator`, pytree fields, `check_jax_operator`, `jit_report` | new |

(tutorials-exp-pipekit-8)=
#### 8 · Ensembles and perturbed parameters

**Level 2 · noun phrase.** Many simulations at once. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch8).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 8.1 ★ | An ensemble of initial states, looped and vmapped | noun phrase | `EnsembleScanCycle` (model) | Hasselmann's stochastic climate model | `EnsembleCycle`, `EnsembleScanCycle`, spread against time | new |
| 8.2 ★ | A perturbed-parameter ensemble: a grid, a map and a cache | noun phrase | `ParameterGrid` (structure) | Hasselmann's stochastic climate model | `ParameterGrid`, `Map`, `Cache`, a grid that grows | new |

(tutorials-exp-pipekit-9)=
#### 9 · Long runs

**Level 2 · adverb.** In chunks, for runs that take years. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch9).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 9.1 ★ | Years in chunks: monitors, checkpoints and a restart | adverb | `sesmax_experiment.run.run_chunks` (algorithm) | a wind-driven gyre | `run_chunks`, monitors, schedules, `StepStore`, restart | new, with sesmax-experiment |
| 9.2 | A scenario as a spec file, and the command line | noun | `sesmax_experiment.sim.RunSpec` (structure) | a wind-driven gyre | `RunSpec`, `ScenarioSpec`, YAML, the command line | new, with sesmax-experiment |

### Part IV · Analysis

*How do you turn forty years of maps into an answer that someone can check, and compare it with last year's?*

(tutorials-exp-pipekit-10)=
#### 10 · An analysis is a graph

**Level 2 · noun.** An analysis, as a graph with shared nodes. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch10).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 10.1 ★ | Anomalies, a climatology and a trend as one pipeline | noun | `Graph` (structure) | sea temperature of one basin | `Graph`, `Input`, a node used twice | rework, a bigger graph |
| 10.2 | Patches in padded batches, and a scikit-learn model over named dims | adverb | `BatchAlong` (structure) | sea temperature of one basin | `BatchAlong`, `Pad`, `Estimator`, `sample_dims` | exists, padded batches, scikit-learn |
| 10.3 | A trained model over a region, as a pipeline | verb | — | sea temperature of one basin | a model operator inside a pipeline, reading and writing | exists, run inference |

(tutorials-exp-pipekit-11)=
#### 11 · Scores you can diff

**Level 2 · verb.** Score a run, and compare it with another. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch11).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 11.1 ★ | Scorers, tags and the evaluation report | verb | `evaluate` (primitive) | sea temperature of one basin | `MetricScorer`, `Unit`, `Lens`, `Stage`, `evaluate`, `EvaluationReport` | rework, quickstart |
| 11.2 ★ | Two runs compared: filter, diff, rank and the report's hash | verb | `EvaluationReport` (structure) | sea temperature of one basin | `filter`, `diff`, `rank`, `content_hash` | new |

(tutorials-exp-pipekit-12)=
#### 12 · The benchmark ladder

**Level 2 · verb.** Rank methods, each against the simplest truth it has. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch12).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 12.1 ★ | Tasks, rungs and the oracle: the benchmark cube | noun | `Benchmark` (model) | Hasselmann's stochastic climate model | `Task`, `Estimator`, `Oracle`, `Benchmark`, levels and rungs | new |
| 12.2 | Which reference each rung is scored against | noun | `ReferenceRule` (strategy) | Hasselmann's stochastic climate model | `ReferenceRule`, staged and complexity axes, further references | new |

### Part V · Reanalysis

*How do you combine a model and decades of observations into one consistent record, and test an observing system before it is built?*

(tutorials-exp-pipekit-13)=
#### 13 · Forecast, then analysis

**Level 2 · verb.** Forecast, then correct. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch13).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 13.1 ★ | A DA cycle: forward model, observation operator, analysis step | verb | `DACycle` (model) | buoys and a satellite | `DACycle`, `LinearObs`, `AnalysisStep`, `DAState` | rework, run a DA cycle |
| 13.2 ★ | Ensembles, with inflation and localisation as protocols | adverb | `EnsembleDACycle` (model) | buoys and a satellite | `EnsembleDACycle`, `EnsembleInflator`, `CovarianceLocalizer` | rework, ensemble DA |
| 13.3 | Windows: smoothers, sliding windows and back-and-forth nudging | adverb | `SmootherCycle` (model) | buoys and a satellite | `SmootherCycle`, `WindowedCycle`, `BFNCycle`, a backward model | new |

(tutorials-exp-pipekit-14)=
#### 14 · A reanalysis production run

**Level 2 · noun phrase.** Thirty years of analyses, from one frozen system. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch14).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 14.1 ★ | Thirty years in windows: cached, stored and restartable | noun phrase | `DACycle` (model) | buoys and a satellite | a cycle of windows, `Cache`, `StepStore`, `Deadline`, resume | new |
| 14.2 | What was assimilated: the provenance of a reanalysis | noun | `provenance` (primitive) | buoys and a satellite | `provenance`, `Run`, `InferenceArtifact`, observation hashes | new |
| 14.3 | Two versions of a reanalysis: diff the pipelines, diff the scores | verb | `fingerprints` (primitive) | buoys and a satellite | `fingerprints`, `dumps`, `EvaluationReport.diff` | new |

(tutorials-exp-pipekit-15)=
#### 15 · Observing-system experiments

**Level 2 · verb.** Test an observing system where the truth is known. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch15).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 15.1 ★ | A nature run, synthetic observations and a free run | noun | — | buoys and a satellite | a nature run, an observing plan, a noise model, the free run | new ⚒ |
| 15.2 | Irregular observations aligned to windows | verb | — | buoys and a satellite | windows of one shape, a validity mask, the analysis time | new ⚒ |
| 15.3 | Does a new buoy array help? The OSSE benchmark | verb | — | buoys and a satellite | the impact of a system, a sweep of counts and noise, the free-run baseline | new ⚒ |

### Part VI · Training

*How do you fit a model so that the run records what it read, what it minimised and what it made?*

(tutorials-exp-pipekit-16)=
#### 16 · A fit is an operator

**Level 2 · verb.** Fit a model, and record what it read. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch16).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 16.1 ★ | The training loop: an MLP, an emulator and the artifact | verb | `TrainingLoop` (strategy) | a plume from one source | `TrainingLoop`, `EquinoxModelOp`, `MSE`, `TrainingArtifact` | exists, MLP regression, train an emulator |
| 16.2 ★ | Datasets and their hashes: arrays, iterables, mixtures, a cache | noun | `ArrayDataset` (structure) | sea temperature of one basin | `ArrayDataset`, `IterableDataset`, `MixtureDataset`, `CachedDataset`, `content_hash` | new |
| 16.3 | Splits that do not leak, by year and by region | noun | — | sea temperature of one basin | blocked splits, a gap, statistics from training years only | new ⚒ |
| 16.4 | Feeding the loop from Grain, and resuming mid-epoch | adverb | `TrainingLoop` (strategy) | sea temperature of one basin | an iterable of batches, `get_state`, `set_state`, workers | exists, Grain |

(tutorials-exp-pipekit-17)=
#### 17 · Losses, callbacks and sweeps

**Level 2 · adverb.** With another loss, other callbacks or other settings. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch17).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 17.1 ★ | Losses, callbacks and the run's history | noun | `Composite` (structure) | sea temperature of one basin | `Composite`, `NLL`, `EarlyStopping`, `Checkpoint`, `History`, `JSONLWriter` | new |
| 17.2 ★ | A sweep over the learning rate and the width | verb | `HyperSweep` (strategy) | sea temperature of one basin | `HyperSweep`, `ParameterGrid`, `select_metric`, the winner's optimism | rework, quickstart |

(tutorials-exp-pipekit-18)=
#### 18 · Bayesian backends

**Level 2 · noun phrase.** A posterior in place of one fitted model. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch18).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 18.1 ★ | SVI and NUTS through the loop, with NumPyro | noun phrase | `NumpyroTask` (strategy) | Hasselmann's stochastic climate model | `NumpyroTask`, `numpyro-svi`, `numpyro-mcmc`, `NumpyroPredictiveOp` | exists, SVI, NUTS |
| 18.2 | NUTS from BlackJAX on the same model | adverb | `BlackjaxTask` (strategy) | Hasselmann's stochastic climate model | `BlackjaxTask`, `BlackjaxPredictiveOp`, the log-density bridge | exists, BlackJAX |

(tutorials-exp-pipekit-19)=
#### 19 · Other trainers, more devices

**Level 2 · adverb.** With another trainer, or on more devices. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch19).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 19.1 | One config on Keras | adverb | `KerasTask` (strategy) | a plume from one source | `KerasTask`, `KerasModelOp`, the shared optimiser config | exists, Keras |
| 19.2 | A batch over a mesh of devices | adverb | `ShardingSpec` (strategy) | sea temperature of one basin | `ShardingSpec`, `shard_train_state`, a mesh | new |

### Part VII · Learning

*How does an experiment learn from what it has run, and choose what to run next?*

(tutorials-exp-pipekit-20)=
#### 20 · Simulate, train, swap in

**Level 2 · noun.** The model, replaced by one trained on its own runs. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch20).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 20.1 ★ | An emulator trained on simulations replaces the model in the cycle | noun | `NeuralForward` (model) | Hasselmann's stochastic climate model | `SimulationDataset`, `CachedDataset`, `NeuralForward`, `DACycle` | rework, cycle handoff |
| 20.2 | The same simulations read backwards: an amortised posterior | noun phrase | `SimulationDataset` (structure) | a plume from one source | `SimulationDataset(invert=True)`, an amortised posterior | rework, train an emulator |

(tutorials-exp-pipekit-21)=
#### 21 · Learning from the cycle

**Level 2 · verb.** Learn from the corrections the cycle made. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch21).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 21.1 ★ | The model's error, learned from thirty years of analysis increments | verb | `DACycle` (model) | buoys and a satellite | increments as data, a learned correction, a corrected cycle | new |
| 21.2 | Retraining as new years arrive: a growing dataset and a moving tag | verb | `LocalModelRegistry` (structure) | buoys and a satellite | a growing dataset, a model per hash, a tag that moves on held-out years | new |

(tutorials-exp-pipekit-22)=
#### 22 · The experiment that chooses its next run

**Level 2 · verb.** Choose the next run from the runs so far. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch22).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 22.1 ★ | Fit, choose, simulate, refit: a loop of experiments | verb | `Recurrence` (model) | Hasselmann's stochastic climate model | `Recurrence`, a surrogate, expected improvement, `Cache` | new |
| 22.2 | Stopping when the answer stops changing | adverb | `Recurrence` (model) | Hasselmann's stochastic climate model | a stopping condition, resuming and replaying a loop | new |

### Part VIII · Keep it

*What does a run leave behind, so that someone else can load its model, check its numbers and run it again?*

(tutorials-exp-pipekit-23)=
#### 23 · Models stored under their hash

**Level 2 · verb.** Store a model under its hash. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch23).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 23.1 ★ | Store, tag and load: the registry | verb | `LocalModelRegistry` (structure) | sea temperature of one basin | `LocalModelRegistry`, `tag`, `HashMismatchError` | rework, quickstart |
| 23.2 ★ | Weights by hash, the skeleton in code | noun | `JaxModelOp` (model) | sea temperature of one basin | `JaxModelOp`, `from_registry`, `tree_signature` | rework, quickstart |
| 23.3 | Train, register, forecast | verb | `LocalModelRegistry` (structure) | sea temperature of one basin | a fit, a registry and a forecast in one pipeline | exists, train, register, forecast |

(tutorials-exp-pipekit-24)=
#### 24 · The record of a run

**Level 2 · noun.** The record a run leaves behind. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch24).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 24.1 ★ | Run, metrics, artifacts and provenance | noun | `Run` (structure) | sea temperature of one basin | `Run`, `RunMetrics`, `RunArtifacts`, `provenance`, `reload_model` | new |
| 24.2 | Writers and trackers: JSON lines, MLflow, a fan-out | adverb | `FanoutWriter` (strategy) | sea temperature of one basin | `JSONLWriter`, `MLflowTracker`, `FanoutWriter`, `LogToExperiment` | new |
| 24.3 | Steps a crash cannot corrupt | adjective | `StepStore` (structure) | a wind-driven gyre | `StepStore`, `keep_last`, `keep_every`, partial files | new |

(tutorials-exp-pipekit-25)=
#### 25 · Outside orchestrators

**Level 2 · adverb.** Through tools outside pipekit. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch25).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 25.1 | Configs from Hydra, steps in Metaflow | adverb | `HydraConfigLoader` (strategy) | sea temperature of one basin | `HydraConfigLoader`, `MetaflowStepAdapter`, the sandbox | new |
| 25.2 | Data versions with DVC, recorded in the run | noun | `DVCDatasetVersioning` (structure) | sea temperature of one basin | `DVCDatasetVersioning`, `record_hash_in` | new |

### Part IX · Capstones

*Can the whole experiment be run again from one hash, and give the same answer?*

(tutorials-exp-pipekit-26)=
#### 26 · Capstones

**Level 1 · sentence.** A whole experiment, rerun from one hash. [The chapter in pipekit](https://jejjohnson.github.io/pipekit/tutorials/#ra-ch26).

| # | Tutorial | Role | You call | Runs on | Key concepts | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 26.1 ★ | The basin end to end: simulate, reanalyse, train, score, store, rerun from one hash | sentence | `pipeline_hash` (primitive) | sea temperature of one basin | the whole loop, a rerun, report hashes compared | new |
| 26.2 | A gyre's perturbed-parameter ensemble, scored on the ladder | sentence | `Benchmark` (model) | a wind-driven gyre | chunked members, `Cache`, `Benchmark` | new |
| 26.3 ★ | An emulator benchmark: three rungs, two reanalyses, one report | sentence | `EvaluationReport` (structure) | sea temperature of one basin | rungs, two references, `rank` | new |

(tutorials-exp-elsewhere)=
## Owned elsewhere

- **Variational models in a loop**: vardax's tasks, in [vardax chapter 22](#tutorials-var-vardax-22), run in the loop of [pipekit chapter 16](#tutorials-exp-pipekit-16).
- **The analysis inside an assimilation cycle**: the cycle is pipekit's ([chapter 13](#tutorials-exp-pipekit-13)), and its analysis algorithms (EnKF, ETKF, OI, 3D-Var and 4D-Var) are filterax's and vardax's, on [the filtering page](#tutorials-filter) and [the variational page](#tutorials-var).
- **Adjoint execution**: integrix (`to_diffrax_adjoint`, `truncated_scan`, `DiffraxForwardModel`) and argminax (`to_optimistix_adjoint`). pipekit-jax implements truncation inside `ScanCycle`, nothing more.
- **Metrics and scores**: diagnostix and `xrops.metrics`. pipekit-evaluate wraps them in `MetricScorer` and collects them in a report.
- **Probabilistic models** fitted by the Bayesian backends: pyrox, on [the GP page](#tutorials-gp) and [the Bayesian-NN page](#tutorials-bnn).
- **Window datasets of xarray cubes**: `XarrayWindowDataset` moved to geotoolz-patcher, as `geopatcher.integrations.train.XarrayWindowDataset`, and is taught there, on [the data page](#tutorials-data).

(tutorials-exp-missing)=
## Missing

Reported, not written. Each is listed as not built in pipekit's own quickstarts or design pages.

- pipekit-train: the Keras backend with `sharding=` and with losses that need a PRNG key (pipekit#330), `CatalogDataset`, cache formats other than zarr (parquet and tfrecord raise `NotImplementedError`), BlackJAX samplers other than NUTS (MCLMC, HMC, SGLD, SGHMC), parallel sweeps and Optuna or Ray Tune samplers, taking a model from an earlier stage of a `Sequential`, and stateful layers, asynchronous logging and an online trainer.
- pipekit-evaluate: probabilistic scorers (simulation-based calibration ranks, coverage, CRPS), posterior distances to the oracle (C2ST, MMD, sliced Wasserstein), physical-constraint scorers, a pluggable `Oracle` that `Benchmark` consumes, a `Run` per benchmark cell, and the four pilot tasks of the design docs.
- pipekit-experiment: any concrete `ExperimentTracker`, including MLflow and W&B adapters (their extras pin the libraries, but no tracker ships).
- pipekit-jax: interpreters for the inner-solve and cycle layers of the adjoint specs, and pytree registration of `Fanout`, `Branch`, `Switch`, `Cache`, `Try` and the parallel maps.

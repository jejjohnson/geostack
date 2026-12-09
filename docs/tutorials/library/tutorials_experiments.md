---
title: "Running experiments: the tutorial map"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "Running experiments"
description: "The experiment master list rebuilt around one loop, fit, score, store, with a fit as a stateful operator and the whole loop as a JAX pytree: 26 notebooks across pipekit-train, pipekit-evaluate, pipekit-experiment and pipekit-jax, with what is owned elsewhere and what is missing."
label: "tutorials-exp"
date: "2026-12-08"
keywords: ["tutorials", "experiments", "training loops", "hyperparameter sweeps", "benchmarks", "model registry", "content hash", "JAX", "scan", "pipekit-train", "pipekit-evaluate", "pipekit-experiment", "pipekit-jax"]
---

+++ {"part": "abstract"}

An experiment compares what a model predicts with a reference and decides what to run next, so every experiment is the same loop: fit a model, score it against the reference, and store it with its score.
This page follows that loop and places each step in the pipekit package that owns it: a fit is a stateful operator, a score is a tagged value, a stored model is addressed by its hash, and the operators are JAX pytrees so the whole loop runs under `jit` and `scan`.
pipekit-train owns 13 notebooks here (the loop, its data, its losses and sweeps, the Bayesian backends and the Keras and multi-device backends), pipekit-evaluate 4, pipekit-experiment 4 and pipekit-jax 5, 26 in all.
pipekit-train Part 5 (two notebooks) is on [the variational page](#tutorials-var-pipekit-train-5), and the foundation, pipekit-ops and pipekit-array, is on [the data page](#tutorials-data).
The algorithms the loops call, the metrics they collect and the probabilistic models they fit are owned elsewhere, and the features pipekit's own docs list as not built are listed as missing.

+++

The sources are the pipekit docs.
pipekit `origin/main` at `974bcf6` (6 December 2026): the `__all__` of each package's `__init__.py` and of its areas, the class docstrings, the README, the quickstarts, the guides, the tutorials, the notebooks and the design pages.
pipekit has no master list in the research notebook, so no row has a master-list ID; the IDs column is `—` throughout.

Status marks (port, new, exists, missing; `(part)` means a source covers only part of the row) are defined on [the map](#library-tutorials).
The source codes are by folder of pipekit's docs: T for `docs/tutorials/`, N for `docs/notebooks/`, Q for `docs/quickstart/`, and G for the guide pages (`docs/guides/` and the top-level `concepts.md`, `core-tour.md`, `tour-array.md`, `patterns.md`, `guards.md`).
The design pages under `packages/<package>/docs/design/` are cited by their ADR numbers in the notes.

Ownership notes.

- The `pipekit` distribution is an umbrella that installs the seven packages and holds no code. Since 0.2.0 the core is `pipekit_ops`, so the `pipekit.Sequential` named on the variational and filtering pages is `pipekit_ops.Sequential`.
- Before this page: pipekit-ops (the operator, the pipe, the state record and the hash, Parts 0 to 5) and pipekit-array (arrays by dim name, Parts 0 to 3) are on [the data page](#tutorials-data), and every notebook here assumes the operator and the state record of [pipekit-ops Parts 0 to 4](#tutorials-data-pipekit-ops-0).
- pipekit owns the loops and the seams, not the algorithms. A model, a loss or a sampler is taught by the library that writes it, and a pipekit tutorial uses a few lines of toy code in its place.
- The metrics that pipekit-evaluate tags and collects live in the carrier libraries (`xrops.metrics`, diagnostix), and the probabilistic models that pipekit-train fits through NumPyro and BlackJAX are taught by pyrox.
- pipekit-cycle (assimilation cycles) is the other stateful loop of the workspace and is on [the variational page](#tutorials-var-pipekit-cycle); `ScanCycle` of pipekit-jax compiles its contract.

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
| A fit is an operator | the state is a model and an optimiser | `TrainingLoop`, `TrainingArtifact` | pipekit-train Part 0 |
| Data has a hash | what the fit read is recorded | `ArrayDataset`, `CachedDataset`, `content_hash` | pipekit-train Part 1 |
| Losses, callbacks, sweeps | what is minimised, and the loop around it | `MSE`, `EarlyStopping`, `HyperSweep` | pipekit-train Part 2 |
| Bayesian backends | the objective is a model, not a loss | `NumpyroTask`, `BlackjaxTask` | pipekit-train Part 3 |
| Other trainers and devices | the same config, another backend | `KerasTask`, `ShardingSpec` | pipekit-train Part 4 |
| The output is scored | tagged values against a reference | `MetricScorer`, `evaluate`, `EvaluationReport` | pipekit-evaluate Part 0 |
| Scored against a ladder | each rung against the one below | `Benchmark`, `Cell`, `rank` | pipekit-evaluate Part 1 |
| The model is stored | a model under its hash | `LocalModelRegistry`, `tag` | pipekit-experiment Part 0 |
| The run is recorded | config, metrics and files of a run | `ExperimentTracker`, `InferenceArtifact` | pipekit-experiment Part 1 |
| The operator is a pytree | `jit` and `grad` through the loop | `JaxOperator`, `ScanCycle` | pipekit-jax Parts 0–1 |
| A trained pytree is stored | weights by hash, skeleton in code | `JaxModelOp`, `from_registry` | pipekit-jax Part 2 |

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

(tutorials-exp-pipekit-train)=
## pipekit-train: a fit as a stateful operator (13 notebooks)

(tutorials-exp-pipekit-train-0)=
### Part 0 · A fit as an operator (pipekit-train)

A training run minimises a loss over a dataset and returns two things, the trained model as an operator for the next pipeline and an artifact that pins what the run used; the part trains an MLP, then an emulator of a toy plume simulator, and reads the same simulations the other way round for an amortised posterior.

**Key equations**
- Training: $\hat{\gvect{\theta}} = \mathrm{argmin}_{\gvect{\theta}} \mathcal{L}(\gvect{\theta}; \mathcal{D})$, with $\mathcal{L}(\gvect{\theta}; \mathcal{D}) = \frac{1}{N} \sum_{n=1}^{N} \ell(g(\vect{x}_n; \gvect{\theta}), \vect{y}_n)$
- Mean squared error over a batch: $\mathcal{L}_{\mathrm{MSE}} = \frac{1}{N_{\mathrm{batch}} D_y} \sum_{n} \Vert g(\vect{x}_n; \gvect{\theta}) - \vect{y}_n \Vert_2^2$
- Toy plume simulator: $y_d = Q / (u (1 + d))$ at distance $d$ downwind, for emission rate $Q$ and wind speed $u$
- Loop contract: `TrainingLoop(...).run()` returns the trained operator and a `TrainingArtifact` with the dataset hash and the model hash

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `TrainingLoop` end to end: an MLP regression | — | exists N `pipekit_train_quickstart` | `ArrayDataset`, `MSE`, `EquinoxModelOp`, `TrainingLoop`, the artifact |
| 01 | An emulator from a simulator, and a posterior read the other way | — | exists T `train-emulator.md`, Q `quickstart-train.md` | `SimulationDataset`, a seed per sample, `invert=True` for an amortised posterior |

(tutorials-exp-pipekit-train-1)=
### Part 1 · Training data and its hash (pipekit-train)

A dataset yields input–target pairs and has a content hash, so a run records exactly what it trained on, a simulation is cached by that hash instead of being run again, and splits never share a seed.

**Key equations**
- Seeds per split: sample $n$ of a split has seed $s_0 + o + n$, so training is $[0, \lfloor 8N/10 \rfloor)$, validation runs to $\lfloor 9N/10 \rfloor$ and test to $N$
- Dataset contract: `__iter__`, `content_hash()` and `with_split(name)`, with the hash written into the artifact
- Cache: `CachedDataset` writes the pairs to zarr under the source's hash, so the second run reads instead of simulating

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Datasets and their hashes: arrays, iterables and a cache | — | new | `ArrayDataset`, `IterableDataset`, `CachedDataset`, `content_hash`, `simulator_version` |
| 01 | From a forward model to training pairs, and back into the cycle | — | exists N `pipekit_train_cycle_handoff` | `SimulationDataset` over a `ForwardModel`, the emulator as a `NeuralForward` |
| 02 | Feeding the loop from a Grain pipeline | — | exists T `train-grain.md` | an iterable of batches, resuming, worker processes |

(tutorials-exp-pipekit-train-2)=
### Part 2 · Losses, callbacks and sweeps (pipekit-train)

The loss says what is minimised, the callbacks say what happens around each step (validation, early stopping, checkpoints, logging), and a sweep runs one loop per point of a search space and ranks them on a validation metric.

**Key equations**
- Composite loss: $\mathcal{L} = \sum_j \lambda_j \mathcal{L}_j$, with each part reported
- Negative log-likelihood of a distribution-shaped prediction: $\mathcal{L}_{\mathrm{NLL}} = -\frac{1}{N} \sum_n \log p(\vect{y}_n \mid g(\vect{x}_n; \gvect{\theta}))$, and $\mathrm{KL}(q \Vert p)$ analytic where the prediction has it and Monte Carlo otherwise
- Early stopping: stop once `patience` evaluations in a row fail to improve the monitored metric by `min_delta`
- Sweep: $\hat{\gvect{\lambda}} = \mathrm{argmin}_{\gvect{\lambda} \in \Lambda} \mathcal{L}_{\mathrm{val}}(\hat{\gvect{\theta}}(\gvect{\lambda}))$ over a grid $\Lambda$ of settings

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Losses, and objectives a `Loss` cannot say | — | new | `MSE`, `NLL`, `KL`, `Composite`, `call_loss` with a fresh key per batch, `TrainTask` |
| 01 | Callbacks, writers and the run record | — | new | `ValidationStep`, `EarlyStopping`, `Checkpoint`, `History`, `JSONLWriter`, `LogToExperiment` |
| 02 | Sweeping the learning rate and the width | — | exists (part) Q `quickstart-train.md` | `HyperSweep`, `ParameterGrid`, `SweepResult`, `select_mode` |

(tutorials-exp-pipekit-train-3)=
### Part 3 · Bayesian backends (pipekit-train)

The same loop fits a probabilistic model when the objective is a NumPyro model instead of a loss: SVI returns an approximate posterior, NUTS draws from the exact one, and BlackJAX samples the same model through NumPyro's log-density, so one Bayesian linear regression is fitted three ways.

**Key equations**
- Posterior: $p(\gvect{\theta} \mid \mathcal{D}) \propto p(\gvect{\theta}) \prod_{n} p(\vect{y}_n \mid \vect{x}_n, \gvect{\theta})$
- ELBO maximised by SVI: $\mathcal{L}_{\mathrm{ELBO}}(\gvect{\phi}) = \mathbb{E}_{q_{\gvect{\phi}}}[\log p(\mathcal{D}, \gvect{\theta}) - \log q_{\gvect{\phi}}(\gvect{\theta})]$
- Posterior predictive: $p(\vect{y}_* \mid \vect{x}_*, \mathcal{D}) = \int p(\vect{y}_* \mid \vect{x}_*, \gvect{\theta}) p(\gvect{\theta} \mid \mathcal{D}) \mathrm{d}\gvect{\theta}$, whose mean the predictive operator returns

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | SVI through the loop, with NumPyro | — | exists N `pipekit_train_numpyro_svi` | `NumpyroTask`, `backend="numpyro-svi"`, `NumpyroPredictiveOp`, the ELBO curve |
| 01 | NUTS through the loop, with NumPyro | — | exists N `pipekit_train_numpyro_mcmc` | `backend="numpyro-mcmc"`, posterior draws, `predictive_draws` |
| 02 | NUTS from another library, with BlackJAX | — | exists N `pipekit_train_blackjax` | `BlackjaxTask`, `BlackjaxPredictiveOp`, NumPyro as the log-density bridge |

(tutorials-exp-pipekit-train-4)=
### Part 4 · Keras and many devices (pipekit-train)

One optimiser config trains the same model under Equinox and under Keras 3's `compile` and `fit`, and the Equinox backend spreads a batch over a device mesh, so the part covers the two ways a run outgrows the reference backend on one device.

**Key equations**
- One config, two trainers: `optimizer_config` (for example `{"name": "adamw", "lr": 3e-4}`) is translated into the Keras optimiser optax would build
- Data parallelism: `model_pspec = PartitionSpec()` replicates the model and `data_pspec = PartitionSpec("data")` splits each batch along its leading axis over the mesh

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The Keras backend: one config, two trainers | — | exists N `pipekit_train_keras` | `KerasTask`, `KerasModelOp`, `EquinoxLayer` |
| 01 | Data-parallel training with a `ShardingSpec` | — | new | `ShardingSpec`, `shard_train_state`, a mesh of devices |

**Note on 01.** Multi-host training is in the docstring of `ShardingSpec` (ADR D12); whether the notebook can show it on one machine, rather than several local devices, is unverified.


**Part 5 · Variational models in a TrainingLoop (pipekit-train).**
The vardax training tasks run under a `TrainingLoop` with checkpoints and early stopping, and a sweep varies the solver depth and width.
Its two notebooks are on [the variational page](#tutorials-var-pipekit-train-5), where the vardax tasks they run are taught; they are not counted here.

**Links out (pipekit-train)**
- pyrox Part 1, on [the GP page](#tutorials-gp-pyrox-1), for writing the NumPyro programs that Part 3 fits.
- pyrox Part 18 The regression masterclass, on [the Bayesian-NN page](#tutorials-bnn-pyrox-18), for the Bayesian models themselves, of which Part 3's regression is the smallest.
- vardax Part 13 Training with pipekit-train, on [the variational page](#tutorials-var-vardax-13), for the tasks that Part 5 runs.
- geonnax Part 0, on [the fields page](#tutorials-nf-geonnax-0), for the networks that most training notebooks fit.
- [pipekit-experiment Part 1](#tutorials-exp-pipekit-experiment-1), for the tracker that `LogToExperiment` forwards to and the artifact that `run()` returns.
- [pipekit-jax Part 2](#tutorials-exp-pipekit-jax-2), for reloading a trained Equinox model from a registry, which `EquinoxModelOp` cannot do.


(tutorials-exp-pipekit-evaluate)=
## pipekit-evaluate: scores against a reference (4 notebooks)

(tutorials-exp-pipekit-evaluate-0)=
### Part 0 · A score is a tagged value (pipekit-evaluate)

An evaluation is a set of values, each tagged with what was scored, what kind of failure the scorer can see and where in a model's life it may run, so a report can be filtered, compared with a baseline and hashed.

**Key equations**
- An evaluation: $\mathcal{R}(\hat{\vect{y}}, \vect{y}_{\mathrm{ref}}) = \{(k, m, s_{k,m}(\hat{\vect{y}}, \vect{y}_{\mathrm{ref}}), \tau_k) : k \in \mathcal{K}, m \in \mathcal{M}_k\}$, with tags $\tau_k = (u_k, \ell_k, \mathcal{S}_k)$ of unit, lens and stages
- Scorer contract: a `name` and `__call__(prediction, reference)` that returns named floats
- Report hash: a sha256 over the entries, the references and the config, independent of entry order and timestamp

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Scorers and their tags: unit, lens and stage | — | exists Q `quickstart-evaluate.md` | `Scorer`, `MetricScorer`, `tags_of`, `ScorerTags`, `Unit`, `Lens`, `Stage` |
| 01 | The evaluation report: filter, diff and hash | — | exists (part) Q `quickstart-evaluate.md` | `evaluate`, `EvaluationReport`, `ReportEntry`, `Estimate` and `from_estimate` |

(tutorials-exp-pipekit-evaluate-1)=
### Part 1 · The benchmark ladder (pipekit-evaluate)

A benchmark scores every method of a task in a cell of data level, inference rung and complexity step, and scores each rung against the simpler thing below it, so a fast amortised method is judged both against the slow oracle it reproduces and against the truth its user gets.

**Key equations**
- A cell: $c = (L, r, j)$, a data level, an inference rung and a complexity step, labelled `"L4/r5/c0"`
- A benchmark value: $v_{c,\rho,k,m} = s_{k,m}(q_c, \vect{y}_\rho)$, for the estimate $q_c$ of cell $c$ and the reference source $\rho$
- The conjugate oracle of the worked example: $\sigma_{\mathrm{post}}^{-2} = \sigma_0^{-2} + N \sigma^{-2}$ and $\mu_{\mathrm{post}} = \sigma_{\mathrm{post}}^2 (\mu_0 \sigma_0^{-2} + \sigma^{-2} \sum_{n=1}^{N} y_n)$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Cells, rungs and references: an oracle and an amortised head | — | exists Q `quickstart-evaluate.md` | `Task`, `Estimator`, `Benchmark`, `Cell`, `ReferenceRule`, `ReferenceSource` |
| 01 | The complexity axis, and ranking methods | — | new | `Axis`, `BenchmarkReport`, `to_report`, `rank`, `CovarianceEstimate` |

**Links out (pipekit-evaluate)**
- diagnostix Part 0 Probabilistic skill scores, on [the filtering page](#tutorials-filter-diagnostix-0), for the ensemble scores a `MetricScorer` wraps.
- filterax Part 12 Benchmarks, on [the filtering page](#tutorials-filter-filterax-12), for benchmarking filters on their own terms.
- plumax Part 0, on [the variational page](#tutorials-var-plumax-0), for a plume model that a `Task` can take as its simulator.

(tutorials-exp-pipekit-experiment)=
## pipekit-experiment: a model stored under its hash (4 notebooks)

(tutorials-exp-pipekit-experiment-0)=
### Part 0 · A model stored under its hash (pipekit-experiment)

A stored model is the state of an operator and its weight bytes, addressed by their hash, so loading it re-hashes what was read and refuses anything that changed; a tag is the only mutable thing, so promotion and rollback move one tag.

**Key equations**
- Address: $h = \mathrm{SHA256}(\mathrm{json}(s) \Vert \mathrm{0x00} \Vert w)$, for the state record $s$, one zero byte and the weight bytes $w$
- Verify on load: $\mathrm{SHA256}(\mathrm{json}(s') \Vert \mathrm{0x00} \Vert w') = h$ for what was read back, else `HashMismatchError`
- Tags: `tag(hash, name, force=True)` moves a name; the stored models never change

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Store, load and verify: the content address | — | exists Q `quickstart-experiment.md`, T `inference.md` (part) | `LocalModelRegistry`, `store`, `load`, `load_weights`, `HashMismatchError`, `forbid_in_yaml` |
| 01 | Promotion and rollback by tag, locally and on an object store | — | exists (part) Q `quickstart-experiment.md`, G `patterns.md` (pattern 8) | `tag`, `resolve_tag`, `S3ModelRegistry`, `ModelRegistry` |

(tutorials-exp-pipekit-experiment-1)=
### Part 1 · Runs and their records (pipekit-experiment)

A run records its config, its metrics and its files, and the artifact of a training or inference run pins every model it used by hash; the bridges hand the same pipelines to DVC, Hydra and Metaflow without making any of them a dependency.

**Key equations**
- Tracker contract: `start_run(name, config)`, `log_metrics(run, metrics, step)`, `log_artifact(run, path, name)`, `end_run(run, status)`, structural and runtime-checkable
- Records: `TrainingArtifact` pins the dataset hash and the trained model hash, and `InferenceArtifact` pins every registry-resolved operator by hash
- Hydra round trip: `to_yaml(op)` writes `_target_` YAML from `op.state`, and `from_yaml_sandboxed` builds only registered classes

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Trackers, runs and the records of a run | — | exists (part) Q `quickstart-experiment.md`, T `train-emulator.md` | `ExperimentTracker`, `Run`, `RunMetrics`, `RunArtifacts`, `TrainingArtifact`, `InferenceArtifact`, `provenance`, `StepStore`, `FanoutWriter` |
| 01 | Bridges to DVC, Hydra and Metaflow | — | exists (part) Q `quickstart-experiment.md` | `DVCDatasetVersioning`, `HydraConfigLoader`, `MetaflowStepAdapter` |

**Note on 00.** No concrete tracker ships; the notebook writes an in-memory one, as the quickstart does, and that is the whole point of a structural protocol.

**Links out (pipekit-experiment)**
- pipekit-ops Part 3, on [the data page](#tutorials-data-pipekit-ops-3), for the state record and the hash the registry stores under.
- [pipekit-train Part 2.01](#tutorials-exp-pipekit-train-2), for `Checkpoint(registry=...)` and `LogToExperiment`, the two callbacks that write here.

(tutorials-exp-pipekit-jax)=
## pipekit-jax: operators as JAX pytrees (5 notebooks)

(tutorials-exp-pipekit-jax-0)=
### Part 0 · Operators that are pytrees (pipekit-jax)

A `JaxOperator` is both a pipekit operator and an Equinox module, so its config round-trips as JSON and its array fields are leaves that `jax.grad` reaches, even inside a `Sequential` or a `Graph`; `to_jax` does the same for a pipekit-array kernel that holds arrays.

**Key equations**
- An explicit diffusion step with a learnable leaf: $u_i \mapsto u_i + \kappa (u_{i+1} - 2 u_i + u_{i-1}) / \Delta x^2$, with $\Delta x$ static config and $\kappa$ a leaf
- Gradient through a pipeline: for $p = o_2 \circ o_1$ with $o_k(\vect{x}) = a_k \vect{x}$ and $\mathcal{L} = \sum_i a_2 a_1 x_i$, $\partial \mathcal{L} / \partial a_1 = a_2 \sum_i x_i$
- Kernel offset: for $\mathcal{L}(b) = \sum_{i=1}^{N} (x_i + b)$, $\partial \mathcal{L} / \partial b = N$ through a `JaxKernelOp`

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A `JaxOperator`: config as JSON, fields as leaves | — | exists Q `quickstart-jax.md` | `JaxOperator`, static fields, `converter=jnp.asarray`, `check_jax_operator` |
| 01 | Gradients through a `Sequential` and a `Graph`, and kernels on JAX | — | exists (part) Q `quickstart-jax.md`, T `pipekit-under-jit.md` | pytree registration on import, `to_jax`, `JaxKernelOp` |

(tutorials-exp-pipekit-jax-1)=
### Part 1 · A rollout under one scan (pipekit-jax)

A Python loop of $n$ steps unrolls under `jit`, so compile time and memory grow with $n$; `ScanCycle` keeps the `(carrier, state)` contract of a pipekit-cycle `Cycle` and compiles to one `jax.lax.scan`, with checkpointing and truncation as switches.

**Key equations**
- Scan cycle: $(\vect{c}_{t+1}, \vect{s}_{t+1}) = \mathrm{step}(\vect{c}_t, \vect{s}_t)$ for $t = 0, \ldots, n-1$, compiled once whatever $n$ is
- Gradient of the decay test case: $\partial \mathcal{J} / \partial \lambda = -n \Delta t D_x (1 - \lambda \Delta t)^{n-1}$ for $\vect{x}_{t+1} = (1 - \lambda \Delta t) \vect{x}_t$ and $\mathcal{J} = \sum_i x_{n,i}$
- Checkpointing: the carries stored for `grad` fall from $O(n)$ to $O(\sqrt{n})$ for one extra forward pass
- Truncation to the last $m$ steps: for the linear decay, $m / n$ of the full gradient

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | `ScanCycle`: one compiled rollout, checkpoints and truncated gradients | — | exists Q `quickstart-jax.md`, T `pipekit-under-jit.md` | `ScanCycle`, `run` and its history, `checkpoint=True`, `truncate=m` |
| 01 | Ensembles and trajectories: `EnsembleScanCycle` and `Rollout` | — | exists (part) T `pipekit-under-jit.md` | `vmap` over members, `state_axis`, `save_every` |

(tutorials-exp-pipekit-jax-2)=
### Part 2 · A trained JAX model in the registry (pipekit-jax)

An Equinox module carries Python objects that JSON cannot rebuild, so a trained model travels as a skeleton built in code plus a signed weight blob from the registry, and the blob's header refuses a skeleton of another shape instead of loading weights by position into the wrong leaves.

**Key equations**
- Round trip: `registry.store(op, weights=op.serialize_weights())`, then `skeleton.from_registry(registry, ref)` returns the skeleton holding the stored weights, byte for byte
- Weight header: node types and each array leaf's key path, shape and dtype, compared by `with_weights` before any leaf is read

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Train, register, forecast | — | exists T `train-register-forecast.md` | `JaxModelOp`, `serialize_weights`, `with_weights`, `from_registry`, the model as a `NeuralForward` |

**Links out (pipekit-jax)**
- integrix Part 14 Scans and checkpoints, on [the variational page](#tutorials-var-integrix-14), for `truncated_scan` and the diffrax adjoints that interpret pipekit-cycle's specs.
- argminax Part 5 Adjoint variants, on [the variational page](#tutorials-var-argminax-5), for the same memory trade-off inside a minimiser.
- sesmax Part 17, on [the variational page](#tutorials-var-sesmax-17), for physical models that step in a `ScanCycle`.
- pipekit-cycle [Part 0](#tutorials-var-pipekit-cycle-0) and [Part 1](#tutorials-var-pipekit-cycle-1), on the variational page, for the `ForwardModel` and the `Cycle` contract that `ScanCycle` keeps.
(tutorials-exp-elsewhere)=
## Owned elsewhere

- **The foundation**: pipekit-ops (operators, plumbing, maps, configuration as data, state across calls, carriers) and pipekit-array (arrays by dim name), on [the data page](#tutorials-data).
- **Variational models in a loop**: pipekit-train Part 5 and vardax's tasks, on [the variational page](#tutorials-var-pipekit-train-5) and [vardax Part 13](#tutorials-var-vardax-13).
- **Assimilation cycles**: pipekit-cycle, on [the variational page](#tutorials-var-pipekit-cycle). Its analysis algorithms (EnKF, ETKF, OI, 3D-Var and 4D-Var) are filterax's and vardax's, on [the filtering page](#tutorials-filter) and [the variational page](#tutorials-var).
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

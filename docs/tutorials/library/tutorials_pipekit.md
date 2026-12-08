---
title: "pipekit: the tutorial master list"
subtitle: "GeoStack · library tutorials · 8 December 2026"
short_title: "pipekit"
description: "The whole tutorial curriculum of the pipekit workspace, built on one idea, a pipeline as a composition of operators: 65 notebooks in seven series, one per package (pipekit-ops, pipekit-array, pipekit-cycle, pipekit-train, pipekit-evaluate, pipekit-experiment, pipekit-jax), with what is owned elsewhere and what is missing."
label: "tutorials-pipekit"
date: "2026-12-08"
keywords: ["tutorials", "curriculum", "master list", "pipekit", "operators", "pipelines", "named arrays", "data assimilation cycles", "training loops", "benchmarks", "model registry", "JAX"]
---

+++ {"part": "abstract"}

pipekit makes every step of a research workflow an operator, and every way of combining operators (a chain, a graph, a parallel map, a cache, a training loop, an assimilation cycle) an operator too, so a whole workflow is one composition.
This page is the curriculum of the seven packages of the workspace, each numbered as its own series from Part 0, in the order a reader meets them: the operator graph, named arrays, cycles, training, evaluation, the model registry and the JAX bridge.
pipekit-ops owns 15 notebooks, pipekit-array 9, pipekit-cycle 13, pipekit-train 15, pipekit-evaluate 4, pipekit-experiment 4 and pipekit-jax 5, 65 in all.
Eight of them were already placed by the subject pages (pipekit-cycle Part 0, and pipekit-train's variational part, renumbered here as Part 5), and most of the rest are new or rewritten from the existing docs pages.
The algorithms that plug into pipekit's seams, the metrics it collects and the adjoints it names are owned elsewhere, and the features its own docs list as not built are listed as missing.

+++

The curriculum was checked against pipekit's `origin/main` at `974bcf6` (6 December 2026): the `__all__` of each package's `__init__.py` and of its areas, the class docstrings, the README, the quickstarts, the guides, the tutorials, the notebooks and the design pages.
pipekit has no master list in the research notebook, so no row has a master-list ID; the IDs column is `—` throughout, except on the stubs of parts placed by the subject pages.

Status marks (port, new, exists, missing; `(part)` means a source covers only part of the row) are defined on [the map](#library-tutorials).
The source codes on this page are by folder of pipekit's docs: T for `docs/tutorials/`, N for `docs/notebooks/`, Q for `docs/quickstart/`, G for the guide pages (`docs/guides/` and the top-level `concepts.md`, `core-tour.md`, `tour-array.md`, `patterns.md`, `guards.md`), and D for the design pages under `packages/<package>/docs/design/`.
The filtering page calls all of pipekit's docs K; the letters here split that by folder.

Ownership notes.

- The `pipekit` distribution is an umbrella that installs the seven packages and holds no code. Since 0.2.0 the core is `pipekit_ops`, so the `pipekit.Sequential` named on the variational and filtering pages is `pipekit_ops.Sequential`.
- pipekit owns the loops and the seams, not the algorithms. An analysis step (filterax's `FilterAnalysisStep`, the `.as_analysis_step()` of each vardax method), a forward model (plumax's adapters) or a sampler is taught by the library that writes it, and a pipekit tutorial uses a few lines of toy code in its place.
- The adjoint specs of pipekit-cycle are names without behaviour; integrix (`to_diffrax_adjoint`, `truncated_scan`, `DiffraxForwardModel`) and argminax (`to_optimistix_adjoint`) interpret them.
- The metrics that pipekit-evaluate tags and collects live in the carrier libraries (`xrops.metrics`, diagnostix), and the probabilistic models that pipekit-train fits through NumPyro and BlackJAX are taught by pyrox.
- The getting-started guide, the patterns page and the two background pages (toolz, the array API standard) stay as guides: they are the tour that the series expands, not notebooks.

(tutorials-pipekit-frame)=
## One pipeline of operators

An operator is a step with one method, `_apply(carrier) -> carrier`, and a pipeline is their composition,

$$
p = o_K \circ \ldots \circ o_2 \circ o_1
$$ (eq-pipekit-composition)

where $o_k: \mathcal{X}_{k-1} \to \mathcal{X}_k$ is the $k$-th of $K$ steps, $\mathcal{X}_k$ the set of carriers it returns (a list of records, a NumPy or JAX array, an `xr.DataArray`, a model state, a class of your own), and $p: \mathcal{X}_0 \to \mathcal{X}_K$ the pipeline, which is an operator too.
A step that remembers where it is between calls (a time step, an optimiser step, a sweep) takes a second form,

$$
(x_t, s_t) = o(x_{t-1}, s_{t-1})
$$ (eq-pipekit-stateful)

where $x_t$ is the carrier after call $t$ and $s_t$ a `CarryState` (the clock of `DAState`, the step and optimiser state of `TrainerCarryState`), and it chains with the pipe like any other step.
Every step records its class and its arguments, so a pipeline has a content hash $h(p) = \mathrm{SHA256}(\mathrm{json}(s_p))$ over its state $s_p$ written with sorted keys, and two pipelines share $h$ exactly when they are configured the same.
Each package of the workspace supplies operators of one kind, so each series changes one thing in {eq}`eq-pipekit-composition`.

| Step | What changes | Examples | Owner |
| --- | --- | --- | --- |
| A step is an operator | one `_apply`, any carrier | `Operator`, `Sequential`, `Graph`, `Map` | pipekit-ops Parts 0–3 |
| A step carries state | (x, s) in, (x, s) out | `StatefulOperator`, `CarryState`, `EveryN`, `Stop` | pipekit-ops Part 4 |
| The carrier has named dims | arrays by dim name, any backend | `DimArray`, `Reduce`, `KernelOp`, `Estimator` | pipekit-array Parts 0–3 |
| The state is a clock | forecast and analysis, repeated | `Cycle`, `DACycle`, `EnsembleDACycle` | pipekit-cycle Parts 0–3 |
| The state is an optimiser | a fit that returns a model | `TrainingLoop`, `HyperSweep` | pipekit-train Parts 0–5 |
| The output is scored | tagged values against a reference | `MetricScorer`, `evaluate`, `Benchmark` | pipekit-evaluate Parts 0–1 |
| The pipeline is stored | a model under its hash | `LocalModelRegistry`, `TrainingArtifact` | pipekit-experiment Parts 0–1 |
| The operator is a pytree | `jit` and `grad` through p | `JaxOperator`, `ScanCycle`, `JaxModelOp` | pipekit-jax Parts 0–2 |

The two forms answer different questions, and the series split along them after the foundations.

| | Stateless operator | Stateful operator |
| --- | --- | --- |
| Call | carrier in, carrier out | (carrier, state) in and out |
| What it remembers | nothing between calls | a clock, a step count, an optimiser state |
| Typical job | read, clean, reshape, score, store | forecast, assimilate, train, sweep |
| Packages | pipekit-ops, pipekit-array, pipekit-evaluate, pipekit-experiment | pipekit-cycle, pipekit-train, pipekit-jax's scans |
| Resuming | rerun on the same input | call again on the returned state |

**The foundations, read off the composition.** pipekit-ops is the composition itself, in pure Python with no dependencies: the operator, the pipe and the graph, the plumbing between steps, the maps over many inputs, the JSON state and the hash. pipekit-array changes only the carrier: its operators say which dims they consume and run on any Array API array and on an `xr.DataArray`, so the same pipeline runs on NumPy, JAX, dask or xarray.

**The loops, read off the stateful form.** A cycle is {eq}`eq-pipekit-stateful` with the forecast–analysis map as the step and the model time as the state; a training loop is the same with an optimiser step and its state; a sweep is a loop over training loops. pipekit-jax makes the step a pytree, so a rollout of $n$ steps compiles to one `jax.lax.scan` and `jax.grad` goes through it.

**The ends of a pipeline.** pipekit-evaluate turns an output and a reference into tagged values, and pipekit-experiment stores the pipeline that made it under $h(p)$, so a score, a model and its configuration point at each other by hash.

(tutorials-pipekit-ops)=
## pipekit-ops: operators and their composition (15 notebooks)

(tutorials-pipekit-ops-0)=
### Part 0 · An operator and its composition (pipekit-ops)

A pipeline is built from one contract, so the part writes one step, chains steps, wires them into a graph and reads the shape of every step before any data arrives, all on toy carriers (a float, a list of scene records, an array).

**Key equations**
- One step: `_apply(self, carrier) -> carrier`, the map $o_k: \mathcal{X}_{k-1} \to \mathcal{X}_k$ of {eq}`eq-pipekit-composition`
- A chain: `o_1 | o_2 | o_3` is the `Sequential` $o_3 \circ o_2 \circ o_1$, and is itself an operator
- A graph: calling an operator on an `Input` builds a `Node`, and `Graph(inputs=..., outputs=...)` returns a dict of named outputs
- Shapes without data: $\sigma_K(\ldots \sigma_2(\sigma_1(\sigma_0)))$, with $\sigma_k$ the `compute_output_signature` of step $k$ and $\sigma_0$ the input `Signature`

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One step: an `Operator` and its config | — | exists G `concepts.md` | `_apply`, `get_config`, a carrier the framework never inspects |
| 01 | Chains: the pipe, `Sequential` and the toolz functions | — | exists (part) G `core-tour.md` | `Sequential`, `pipe`, `compose`, `compose_left`, `juxt` |
| 02 | Graphs: named inputs, fan-out and fan-in | — | exists (part) T `anomaly-graph.md` | `Graph`, `Input`, `Node`, `Fanout` |
| 03 | Shapes before data | — | exists G `concepts.md`, Q `quickstart-ops.md` | `Signature`, `compute_output_signature`, `AssertSignature`, `summary` |

**Note on 01.** The toolz functions are there for readers who think in toolz; G `background/toolz.md` says why operators are classes, and the notebook links to it rather than repeating it.

(tutorials-pipekit-ops-1)=
### Part 1 · Plumbing, control, checks and observers (pipekit-ops)

Most of a real pipeline is not the science step but what surrounds it: reshaping the dicts between steps, deciding, recovering from a failure, checking an input and looking at what flows, and each of these is an operator that round-trips, so none needs a `Lambda`.

**Key equations**
- Plumbing: `Get`, `Pick`, `Merge`, `Filter`, `GroupBy` and the rest each replace a `Lambda` with an operator whose config is JSON
- A loop with a bound: `Until(op, pred, max_iter)` applies $x \leftarrow o(x)$ until $\mathrm{pred}(x)$ holds, at most $m$ times
- A fallback chain: `Coalesce` returns the first source output $o_j(x)$ that satisfies `is_ok`, and `Try` runs the fallback on a caught exception
- Checks: an `Assert*` operator raises `QCError` on failure, and `Quarantine` logs and returns a sentinel instead

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Dict and list plumbing without a `Lambda` | — | exists (part) G `core-tour.md` | `Get`, `GetIn`, `Pick`, `Merge`, `Filter`, `GroupBy`, `SortBy` |
| 01 | Decisions and failures inside a pipeline | — | exists (part) T `etl-regions.md`, T `anomaly-graph.md` | `Branch`, `Switch`, `When`, `Try`, `Coalesce`, `Retry`, `Timeout`, `RateLimit`, `Until` |
| 02 | Checks that fail loudly, or set inputs aside | — | exists (part) T `etl-regions.md` | `AssertThat`, `AssertShape`, `AssertDType`, `Quarantine`, `QCError` |
| 03 | Looking without changing the flow | — | exists (part) G `core-tour.md` | `Tap`, `Snapshot`, `ShapeTrace`, `Profile`, `Histogram`, `Log` |

(tutorials-pipekit-ops-2)=
### Part 2 · Many inputs: maps, executors and caches (pipekit-ops)

One operator over many items is a map, and the executor that runs it (threads, processes, an event loop, a Dask or Ray client) is chosen per deployment, not written into the operator; an expensive step called twice on the same input is a cache hit.

**Key equations**
- Map: $[o(x_1), \ldots, o(x_N)]$ in input order, on any executor, with a bounded window of items in flight
- Fold: an associative $\oplus$ over chunks, $o(x_1) \oplus \ldots \oplus o(x_N)$, reduced in parallel through `Map`
- Cache key: a hash of the input and of the inner pipeline, so a hit needs both to match

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One operator over many items: `Map`, its executors, `Prefetch` and `Fold` | — | exists (part) T `etl-regions.md` | `Map`, `ThreadMap`, `ProcessMap`, `AsyncMap`, `BatchedMap`, `executor_scope`, `MapError`, `Failed` |
| 01 | Caches and stores | — | exists (part) T `anomaly-graph.md`, T `etl-regions.md` | `Cache`, `Memoize`, `Store`, `MemoryStore`, `DirectoryStore`, `store_scope` |

(tutorials-pipekit-ops-3)=
### Part 3 · Configuration is data (pipekit-ops)

Every operator records its class and arguments, so a pipeline is written as JSON, rebuilt from it and named by its hash, which is the key of a cache, an orchestrator task and a registered model; a pipeline from someone else is rebuilt from registered classes only.

**Key equations**
- Content hash: $h(p) = \mathrm{SHA256}(\mathrm{json}(s_p))$, with $s_p$ each step's class, module and arguments, nested operators as their own records
- Round trip: `loads(dumps(p))` rebuilds $p$ with the same $h(p)$, and an operator holding a closure sets `forbid_in_yaml` and refuses the rebuild
- Sandboxed load: `loads_sandboxed` builds only classes registered with `register`, and checks every class before building any

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A pipeline as JSON, and its content hash | — | exists G `concepts.md`, Q `quickstart-ops.md` | `dumps`, `loads`, `pipeline_hash`, `forbid_in_yaml`, `assert_round_trip` |
| 01 | Pipelines from users, and pipelines from older versions | — | exists (part) G `patterns.md` (pattern 9) | `loads_sandboxed`, `register`, `allowed`, `from_state_sandboxed`, `upgrade_state` |

**Note on 00.** `assert_round_trip` lives in `pipekit_ops.testing`, imported on its own; the notebook ends with it as the check a library runs on every operator it ships.

(tutorials-pipekit-ops-4)=
### Part 4 · State carried across calls (pipekit-ops)

A step that remembers where it is takes and returns a carry state, which is what lets a run that stops resume where it stopped; the schedules and stop signals of the same module decide when a loop acts and when it ends, and every loop of the workspace (cycles, training, sweeps) reads them.

**Key equations**
- Stateful step: $(x_t, s_t) = o(x_{t-1}, s_{t-1})$, {eq}`eq-pipekit-stateful`, with $s_t$ a `CarryState`
- Schedules: `EveryN(n)` is due on every $n$-th call, `EveryInterval` when `key(x)` passes a multiple of an interval, and `AnyOf`, `AllOf` combine them
- Early end: an operator that raises `Stop` ends the loop around it, and `Deadline` and `StopOnSignal` raise it after a time or a signal

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | State across calls: carry states, schedules and stops | — | new | `StatefulOperator`, `CarryState`, `EveryN`, `EveryInterval`, `EveryWallSeconds`, `AnyOf`, `AllOf`, `Deadline`, `StopOnSignal`, `Stop` |

(tutorials-pipekit-ops-5)=
### Part 5 · Carriers, backends and jit (pipekit-ops)

pipekit-ops reaches a carrier's named dims and its array backend without importing its library, through an adapter registered once, and it can report, on request, every step that moves data between NumPy and JAX and every step that cannot run under `jax.jit`.

**Key equations**
- Adapter contract: a `NamedArrayAdapter` gives a carrier's dims, raw data, labels, `isel`, `rewrap` and `Signature`
- Guard: `guard("warn")` gives a `BackendWarning` for each move between NumPy and JAX, naming the step, and `guard("raise")` a `BackendError` at the first
- Jit report: `jit_report(p)` lists each step of $p$ in the order it runs and whether it runs under `jax.jit`

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A carrier of your own: named-array adapters | — | new | `NamedArrayAdapter`, `LabelledAdapter`, `register_adapter`, `register_lazy_adapter`, `get_adapter`, `signature_of` |
| 01 | Where data moves: backends, guards and the jit report | — | exists G `guards.md` | `backend_of`, `to_backend`, `guard`, `report_move`, `jit_report`, `is_traced` |

**Note on 00.** The two model protocols of the core, `Predictor` and `FittableTransformer`, close the notebook: they are how a pipeline accepts a scikit-learn-style model without importing its library, the same structural idea as the adapters.

**Links out (pipekit-ops)**
- pipekit-array Part 0 (below), for operators on arrays by dim name, the most common carrier.
- geotoolz (no numbered series yet), for the geospatial operators (readers, patchers, band maths) written on this contract.

(tutorials-pipekit-array)=
## pipekit-array: arrays by dim name, on any backend (9 notebooks)

(tutorials-pipekit-array-0)=
### Part 0 · Arrays by dim name (pipekit-array)

An Earth-observation cube has axes with meanings (time, band, row, column), and naming them makes a formula independent of their order; each dim function has an operator twin with a JSON config, so a formula on a cube is also a pipeline step, and the same chain runs on NumPy, JAX, xarray and under `jit`.

**Key equations**
- A formula by label: $v_{t,i,j} = (x_{t,\mathrm{B08},i,j} - x_{t,\mathrm{B04},i,j}) / (x_{t,\mathrm{B08},i,j} + x_{t,\mathrm{B04},i,j} + \epsilon)$, the NDVI, the same for any order of the dims
- Reduce over named dims: $m_{t,b} = \frac{1}{Y X} \sum_{i} \sum_{j} x_{t,b,i,j}$
- Coarsen by $K$: $s_{q,b,i,j} = \frac{1}{K} \sum_{k=0}^{K-1} x_{Kq+k,b,i,j}$, and a difference along a dim, $\Delta s_{q} = s_{q+1} - s_{q}$
- Contraction over a named dim: `dot` gives $\sum_{d} a_{\ldots d} b_{\ldots d}$, the dim $d$ named rather than placed

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | A cube by dim name: `DimArray` and the core functions | — | exists Q `quickstart-array.md` | `DimArray`, `isel`, `sel`, `reduce`, `transpose`, `rename`, a band by its label |
| 01 | Windows, shifts and algebra along a dim | — | exists (part) G `tour-array.md` | `window`, `coarsen`, `diff`, `shift`, `roll`, `cumreduce`, `quantile`, `dot`, `where` |
| 02 | The operator twins: one chain on NumPy, JAX, xarray and under `jit` | — | exists Q `quickstart-array.md` | `Coarsen`, `Diff`, `Reduce`, `from_xarray`, `summary` before data |

**Note on 02.** `pipekit_array.Reduce` reduces over named dims and `pipekit_ops.Reduce` is a left fold over a list; the notebook imports both packages under their own names, as the quickstart does.

(tutorials-pipekit-array-1)=
### Part 1 · Formulas on plain arrays (pipekit-array)

A formula library (geophysix, radiomax, diagnostix) has no dims to name but wants one function for every array library, so the `arrays` area finds the namespace of a call, puts numbers on the inputs' device and fills the gaps of the standard: indexed updates, loops, and safe versions of functions whose gradient is infinite somewhere.

**Key equations**
- Dispatch: `xp = array_namespace(x)`, then `xp.mean`, `xp.stack` and the rest, so the result stays on the input's backend
- Scan: $(c_k, y_k) = f(c_{k-1}, r_k)$, as `jax.lax.scan` on JAX data and a Python loop elsewhere
- Weighted mean with a validity mask: $\bar{r} = \sum_n m_n w_n r_n / \sum_n m_n w_n$
- Safe square root: $\sqrt{0} = 0$ with a zero gradient where the plain function's gradient is infinite

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One formula for every array library | — | exists G `tour-array.md` | `floating_inputs`, `like`, `set_at`, `add_at`, `scan`, `vmap`, `safe_sqrt`, `divide_or_nan`, `weighted_mean`, `Groups` |

(tutorials-pipekit-array-2)=
### Part 2 · Kernels, chunks and estimators (pipekit-array)

A plain array function is wrapped once and runs on every carrier, a carrier too large for a device is cut into padded chunks along a dim so a jitted model compiles once, and a scikit-learn model sees a cube as a table of samples and gives it back as a cube.

**Key equations**
- Generalised-ufunc signature: `"(),()->()"` is element-wise and `"(c)->()"` consumes one core dim, with `core` mapping each letter to a carrier dim
- Padded batches: $N$ items in batches of $B$ give $\lceil N / B \rceil$ batches, the last padded to $B$ with a mask of the real items
- An estimator over named dims: each combination of the sample dims is a row $\vect{x} \in \mathbb{R}^{B}$, as in a PCA, $\vect{z} = \mat{W}^\top (\vect{x} - \gvect{\mu})$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | One kernel on every carrier: `KernelOp` and `elementwise` | — | exists (part) Q `quickstart-array.md` | `KernelSpec`, `KernelOp`, `elementwise`, `run_kernel` |
| 01 | Along a dim and in padded chunks | — | exists T `padded-batches.md` | `batch`, `Padded`, `ApplyAlong`, `BatchAlong`, `MapOver` |
| 02 | A scikit-learn model over named dims | — | exists T `sklearn-named-dims.md` | `Estimator`, `to_rows`, `from_rows`, the five NaN policies |

**Note on 02.** The einx bridge (`pipekit_array.bridges.einx`: `rearrange`, `reduce`, `einsum`, `repeat`, `Einx`) ends the notebook as the other way to write a table from a cube, by a pattern over dim names.

(tutorials-pipekit-array-3)=
### Part 3 · A library on pipekit-array (pipekit-array)

A library built on pipekit-array has to know what happens when backends meet and what its own tests should check, so this part reads the join rules and then the test kit, whose checks are the numerical tests of any operator: an adjoint, a Taylor remainder, an oracle.

**Key equations**
- Dot-product test of an adjoint: $\langle \mat{H} \vect{x}, \vect{r} \rangle = \langle \vect{x}, \mat{G} \vect{r} \rangle$ on random $\vect{x}$ and $\vect{r}$, with $\mat{G}$ the claimed adjoint
- Taylor test: $\Vert f(\vect{x} + \epsilon \vect{v}) - f(\vect{x}) - \epsilon \mat{J} \vect{v} \Vert$ falls as $\epsilon^2$ along a direction $\vect{v}$
- Oracle check: $\vert a - e \vert \le \mathrm{atol} + \mathrm{rtol} \vert e \vert$ for the actual $a$ and the expected $e$

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Carriers and backends: what joins, what moves, what stays lazy | — | exists G `guides/carriers-and-backends.md` | NumPy joins JAX, NaN as the caller's choice, dask stays lazy, PyTorch needs `compat` |
| 01 | The test kit of a library on pipekit-array | — | exists G `guides/library-on-pipekit-array.md` | `assert_backends_agree`, `assert_traces`, `check_kernel_op`, `check_adapter`, `assert_adjoint`, `assert_taylor`, `assert_matches_oracle` |

**Links out (pipekit-array)**
- pipekit-ops Part 5.00 (above), for the adapter a carrier of your own registers.
- pipekit-jax Part 0.01 (below), for `to_jax`, which turns a `KernelOp` holding arrays into one whose arrays are pytree leaves.
- geotoolz-patcher (no numbered series yet), for cutting a georeferenced scene into patches before Part 2.01.
- gridax, geophysix and radiomax (no numbered series yet), formula libraries built on the `arrays` area of Part 1.

(tutorials-pipekit-cycle)=
## pipekit-cycle: forecasts and assimilation on a clock (13 notebooks)

(tutorials-pipekit-cycle-0)=
### Part 0 · Protocols and adjoints (pipekit-cycle)

A cycle is built from three structural protocols (`ForwardModel`, `ObservationOperator`, `AnalysisStep`), and the adjoint of a forward model can be a VJP, a hand-coded model or a named adjoint spec; the part ends by composing a cycle in a `pipekit_ops.Sequential`.
Six notebooks (00 to 05), placed by the variational page; their table is on [the variational page](#tutorials-var-pipekit-cycle-0), and 05 (composing a cycle) is also on [the filtering page](#tutorials-filter-pipekit-cycle-0).

**Note on Part 0.** Notebook 05 claims T `da-cycle.md` and T `ensemble-da.md` for the composition half; Part 1 takes their cycle-and-analysis half, so the two parts share those sources and split them by question.

(tutorials-pipekit-cycle-1)=
### Part 1 · Assimilation cycles (pipekit-cycle)

The package is one equation applied once per cycle, the analysis of the forecast given the cycle's observations, and pipekit-cycle owns only the loop: it reads the observations on a clock, hands the forecast to the analysis and returns an advanced copy of the state, so a run can stop and resume.

**Key equations**
- The cycle: $\vect{x}_{t \mid t} = a(f(\vect{x}_{t-1 \mid t-1}), \vect{y}_t; h, \gmat{\Sigma}_\varepsilon)$, with forward model $f$, observation operator $h$ and analysis $a$
- The state-space model behind it: $\vect{x}_t = f(\vect{x}_{t-1}) + \gvect{\eta}_t$ and $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$, with $\gvect{\varepsilon}_t \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\varepsilon)$
- A perturbed-observation analysis (the notebook's own): $\vect{x}^{(e)} \leftarrow \vect{x}^{(e)} + \mat{G}(\vect{y}_t + \gvect{\varepsilon}^{(e)} - h(\vect{x}^{(e)}))$ with $\mat{G} = \gmat{\Sigma}_{xy} \gmat{\Sigma}_y^{-1}$
- A composite observation operator: $h = h_k \circ \ldots \circ h_1$, with tangent linear $\mat{H} = \mat{H}_k \ldots \mat{H}_1$ by the chain rule

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The cycle as one equation: a `DACycle` around a linear analysis | — | exists (part) Q `quickstart-cycle.md`, T `da-cycle.md` | `DACycle`, `DAState`, `obs_source`, forecast–analysis history |
| 01 | An ensemble cycle, resumed on the state's clock | — | exists (part) Q `quickstart-cycle.md`, T `ensemble-da.md` | `EnsembleDACycle`, `obs_clock="state"`, `obs_err_source`, a run in two calls equal to one |
| 02 | Observation and forward operators, and their tangent linears | — | new | `IdentityObs`, `LinearObs`, `CallableObs`, `CompositeObs`, `CompositeForward` |

**Note on 01.** The analysis is a toy perturbed-observation EnKF written in the notebook and never imports pipekit-cycle, which is the point: it is an `AnalysisStep` because the protocol is structural. The real filters are filterax's.

(tutorials-pipekit-cycle-2)=
### Part 2 · Other shapes of a cycle (pipekit-cycle)

Not every assimilation is one analysis per step: a smoother assimilates a window at once, an iterative method repeats a step until it converges, and back-and-forth nudging needs neither an adjoint nor an analysis step, so the part runs each shape on the same toy channel model.

**Key equations**
- Windows: a window of $W$ steps, with `SmootherCycle` handing the window's observations and covariances to one analysis
- Recurrence: $x \leftarrow o(x)$ until a condition operator holds, with the count in an `IterationState`
- Back-and-forth nudging: $\vect{x} \leftarrow \vect{x} + \mat{K}(\vect{y}_t - h(\vect{x}))$ on a forward pass with $\Delta t$ and a backward pass with $-\Delta t$, repeated until successive backward initial states agree
- Ensemble stepping: `EnsembleCycle` runs one `Cycle` on each of $N_{\mathcal{E}}$ member carriers

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Windows, smoothers and ensembles | — | new | `WindowedCycle`, `SmootherCycle`, `WindowState`, `EnsembleCycle` |
| 01 | Iterating to convergence: `Recurrence` | — | new | `Recurrence`, `IterationState`, an early `Stop`; `IterativeProcess` and `StepScheduler` as seams only |
| 02 | Back-and-forth nudging | — | exists (part) Q `quickstart-cycle.md` | `BFNCycle`, the gain as a function of the innovation, a model that takes a negative `dt` |

**Note on 01.** `IterativeProcess` and `StepScheduler` are protocols that no cycle drives yet; the notebook names them as the seam an ensemble Kalman inversion fills and leaves the loop to Missing.

(tutorials-pipekit-cycle-3)=
### Part 3 · The seams beyond the three (pipekit-cycle)

Eleven more protocols name the pieces that ensemble and reduced-space methods share, so a library such as filterax or vardax can supply one without importing pipekit; the part writes a toy object for each family and checks it with `isinstance`, as Part 0 does for the three main seams.

**Key equations**
- Error subspace: $\mat{B} \approx \mat{L} \mat{L}^\top$, with a low-rank factor $\mat{L}$ that `propagate` steps with the model
- Latent map: `encode(state)` and `decode(coords)`, with $\vect{x} \approx \mathrm{decode}(\mathrm{encode}(\vect{x}))$; a `ReducedOrderModel` adds `step(coords, dt)` in the latent space
- Reduced basis: `operg(t, X, state)` maps a reduced control to a state increment, and `prior_inv(X)` gives its prior
- Ensemble seams: `ObservationNoise` gives a covariance and samples, and `EnsembleInflator` and `CovarianceLocalizer` are applied by the analysis step itself

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | The ensemble and reduced-space seams | — | new | `ObservationNoise`, `EnsembleInflator`, `CovarianceLocalizer`, `ErrorSubspace`, `ReducedBasis`, `ReducedOrderModel`, `LatentMap` |

**Links out (pipekit-cycle)**
- filterax Part 3 Forecast–analysis loops and Part 11 Integration, on [the filtering page](#tutorials-filter-filterax-3), for the analysis steps that the cycles of Part 1 run.
- filterax Part 6 Localisation and inflation, on [the filtering page](#tutorials-filter-filterax-6), for what the seams of Part 3 do inside a real filter.
- vardax Part 12 `VarDACycle`, on [the variational page](#tutorials-var-vardax-12), for a cycle built from a variational method, the counterpart of `SmootherCycle`.
- integrix Part 0 Scans and checkpoints, on [the variational page](#tutorials-var-integrix-14), for the execution of the adjoint specs of Part 0.
- pipekit-train Part 1.01 (below), for a trained emulator dropped into a cycle as a `NeuralForward`.
- pipekit-jax Part 1 (below), for the same cycle under `jax.jit` as one `jax.lax.scan`.

(tutorials-pipekit-train)=
## pipekit-train: a fit as a stateful operator (15 notebooks)

(tutorials-pipekit-train-0)=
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

(tutorials-pipekit-train-1)=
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

(tutorials-pipekit-train-2)=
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

(tutorials-pipekit-train-3)=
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

(tutorials-pipekit-train-4)=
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

(tutorials-pipekit-train-5)=
### Part 5 · Variational models in a TrainingLoop (pipekit-train)

The vardax training tasks run under a `TrainingLoop` with checkpoints and early stopping, and a sweep varies the solver depth and width.
Two notebooks, placed by the variational page as pipekit-train Part 0 and renumbered here so that the series starts from the loop itself; their table is on [the variational page](#tutorials-var-pipekit-train-5).

**Links out (pipekit-train)**
- pyrox Part 1, on [the GP page](#tutorials-gp-pyrox-1), for writing the NumPyro programs that Part 3 fits.
- pyrox Part 18 The regression masterclass, on [the Bayesian-NN page](#tutorials-bnn-pyrox-18), for the Bayesian models themselves, of which Part 3's regression is the smallest.
- vardax Part 13 Training with pipekit-train, on [the variational page](#tutorials-var-vardax-13), for the tasks that Part 5 runs.
- geonnax Part 0, on [the fields page](#tutorials-nf-geonnax-0), for the networks that most training notebooks fit.
- pipekit-experiment Part 1 (below), for the tracker that `LogToExperiment` forwards to and the artifact that `run()` returns.
- pipekit-jax Part 2 (below), for reloading a trained Equinox model from a registry, which `EquinoxModelOp` cannot do.

(tutorials-pipekit-evaluate)=
## pipekit-evaluate: scores against a reference (4 notebooks)

(tutorials-pipekit-evaluate-0)=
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

(tutorials-pipekit-evaluate-1)=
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

(tutorials-pipekit-experiment)=
## pipekit-experiment: a model stored under its hash (4 notebooks)

(tutorials-pipekit-experiment-0)=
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

(tutorials-pipekit-experiment-1)=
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
- pipekit-ops Part 3 (above), for the state record and the hash the registry stores under.
- pipekit-train Part 2.01 (above), for `Checkpoint(registry=...)` and `LogToExperiment`, the two callbacks that write here.

(tutorials-pipekit-jax)=
## pipekit-jax: operators as JAX pytrees (5 notebooks)

(tutorials-pipekit-jax-0)=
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

(tutorials-pipekit-jax-1)=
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

(tutorials-pipekit-jax-2)=
### Part 2 · A trained JAX model in the registry (pipekit-jax)

An Equinox module carries Python objects that JSON cannot rebuild, so a trained model travels as a skeleton built in code plus a signed weight blob from the registry, and the blob's header refuses a skeleton of another shape instead of loading weights by position into the wrong leaves.

**Key equations**
- Round trip: `registry.store(op, weights=op.serialize_weights())`, then `skeleton.from_registry(registry, ref)` returns the skeleton holding the stored weights, byte for byte
- Weight header: node types and each array leaf's key path, shape and dtype, compared by `with_weights` before any leaf is read

| # | Tutorial | IDs | Status | Key concepts |
| --- | --- | --- | --- | --- |
| 00 | Train, register, forecast | — | exists T `train-register-forecast.md` | `JaxModelOp`, `serialize_weights`, `with_weights`, `from_registry`, the model as a `NeuralForward` |

**Links out (pipekit-jax)**
- integrix Part 0 Scans and checkpoints, on [the variational page](#tutorials-var-integrix-14), for `truncated_scan` and the diffrax adjoints that interpret pipekit-cycle's specs.
- argminax Part 1 Adjoint variants, on [the variational page](#tutorials-var-argminax-5), for the same memory trade-off inside a minimiser.
- sesmax Part 0, on [the variational page](#tutorials-var-sesmax-0), for physical models that step in a `ScanCycle`.
- pipekit-cycle Part 0 and Part 1 (above), for the `ForwardModel` and the `Cycle` contract that `ScanCycle` keeps.

(tutorials-pipekit-elsewhere)=
## Owned elsewhere

- **Analysis algorithms** (EnKF, ETKF, OI, 3D-Var and 4D-Var) that plug into the cycles: filterax and vardax, on [the filtering page](#tutorials-filter) and [the variational page](#tutorials-var). pipekit-cycle's tutorials use toy analyses written in the notebook.
- **Adjoint execution**: integrix (`to_diffrax_adjoint`, `truncated_scan`, `DiffraxForwardModel`) and argminax (`to_optimistix_adjoint`). pipekit-cycle names the specs and pipekit-jax implements truncation inside `ScanCycle`, nothing more.
- **Metrics and scores**: diagnostix and `xrops.metrics`. pipekit-evaluate wraps them in `MetricScorer` and collects them in a report.
- **Probabilistic models** fitted by the Bayesian backends: pyrox, on [the GP page](#tutorials-gp) and [the Bayesian-NN page](#tutorials-bnn).
- **Window datasets of xarray cubes**: `XarrayWindowDataset` moved to geotoolz-patcher, as `geopatcher.integrations.train.XarrayWindowDataset`, and is taught there.
- **Geospatial operators** (readers, catalogues, patchers, band maths): geotoolz.
- **Guides that stay guides**: `getting-started.md`, `patterns.md`, `background/toolz.md` and `background/array-api.md`, and the design pages (D), which the notebooks cite rather than repeat.

(tutorials-pipekit-missing)=
## Missing

Reported, not written. Each is listed as not built in pipekit's own quickstarts or design pages.

- pipekit-ops: no automatic parallelism inside a `Sequential` or a `Graph`, and no scheduler of whole pipelines across machines (left to Dask, Ray, Beam and orchestrators by design).
- pipekit-array: the numeric QC operators (`AssertClose`, `AssertValueRange`, `AssertNoNaN`, `AssertValidFraction`), the array-aware `Histogram`, and `ModelOp`, the framework-agnostic trained-model wrapper.
- pipekit-cycle: latent data assimilation (`LatentDACycle`, the `Encoder`, `Decoder` and `LatentForwardModel` protocols, `LatentDAState`; only `LatentMap` ships), a cycle that drives `IterativeProcess` and `StepScheduler`, and localisation and inflation applied by the cycles rather than inside an analysis step.
- pipekit-train: the Keras backend with `sharding=` and with losses that need a PRNG key (pipekit#330), `CatalogDataset`, cache formats other than zarr (parquet and tfrecord raise `NotImplementedError`), BlackJAX samplers other than NUTS (MCLMC, HMC, SGLD, SGHMC), parallel sweeps and Optuna or Ray Tune samplers, taking a model from an earlier stage of a `Sequential`, and stateful layers, asynchronous logging and an online trainer.
- pipekit-evaluate: probabilistic scorers (simulation-based calibration ranks, coverage, CRPS), posterior distances to the oracle (C2ST, MMD, sliced Wasserstein), physical-constraint scorers, a pluggable `Oracle` that `Benchmark` consumes, a `Run` per benchmark cell, and the four pilot tasks of the design docs.
- pipekit-experiment: any concrete `ExperimentTracker`, including MLflow and W&B adapters (their extras pin the libraries, but no tracker ships).
- pipekit-jax: interpreters for the inner-solve and cycle layers of the adjoint specs, and pytree registration of `Fanout`, `Branch`, `Switch`, `Cache`, `Try` and the parallel maps.

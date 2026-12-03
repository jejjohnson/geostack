---
title: "Where does a piece of code belong?"
subtitle: "GeoStack · background · the role ladder, read as grammar"
short_title: "The role ladder"
description: "A library is a small language: nouns, the verbs that act on them, the adverbs that say how, and sentences and paragraphs built from them. The role ladder names seven rungs of that language, from a structure to a recipe, with setup beside it and orchestration above it. This page gives the ladder and its rules; two worked examples climb it rung by rung, one for a trace-gas source, from one scene to how often it leaks, and one for an ocean data-assimilation window."
label: bg-role-ladder
date: "2026-12-03"
keywords: [role ladder, structure, primitive, strategy, model, algorithm, step, recipe, setup, orchestration]
---

+++ {"part": "abstract"}

A library is a small language: nouns, the verbs that act on them, the adverbs that say how, and sentences and paragraphs built from them. The role ladder names seven rungs of that language, from a ⓪ structure to a ⑥ recipe, with setup beside it and orchestration above it, and says what each rung may use. This page gives the ladder and its rules. Two worked examples climb it one rung at a time, on two different sciences: a [trace-gas source](#bg-role-ladder-trace-gas), from one scene to how often it leaks, and an [ocean data-assimilation window](#bg-role-ladder-ocean).

+++

:::{important} TL;DR: Seven rungs, one direction
- **The ladder is grammar.** ⓪ structures are nouns, ① primitives verbs, ② strategies adverbs, ③ models noun phrases, ④ algorithms sentences, ⑤ steps sentences with their own settings, ⑥ recipes paragraphs. Setup sits beside the ladder and orchestration above it; neither is a rung.
- **Calls go down only.** A rung is written with the rungs below it and knows nothing of those above, so the ladder is also the order to build, test and explain in.
- **The role fixes the kind.** ① and ④ are functions, ⓪ ② ③ Modules, ⑤ ⑥ Operators. So rungs ⓪ to ④ trace under one `jit`, and the ⑤ step is the seam where a carrier is unwrapped and rewrapped.
- **A name sits on one rung.** Answer from what it holds and does, not from a word in its name; a name that seems to sit on two is two things packaged together.
- **It pays three ways:** reuse a piece, swap a method, save a job. The worked examples show each, on a plume and on an ocean.
:::

(bg-role-ladder-problem)=
## The problem: code with no address

Most scientific code starts as one block that does the whole job: a notebook cell that turns radiance into an emission rate, or a script that runs one assimilation window from reading the background to writing the analysis. Every line in it can be right. What is missing is any answer to "where does each piece belong?", so every piece belongs to that one block. Three ordinary requests then become hard:

1. **Reuse.** Another script needs one piece, such as the noise level of a filter. It has to copy the block.
2. **Swap.** Someone wants to try another covariance estimator or another taper. They have to edit the middle of the block.
3. **Save.** Someone wants to rerun last month's settings exactly. Nothing records which version of the block, with which numbers, produced the result.

The ladder is the fix: give every piece a level, and a rule for what each level may touch. Each worked example opens with its own version of the block: the [trace-gas cell](#bg-role-ladder-trace-gas-problem) and the [assimilation script](#bg-role-ladder-ocean-problem).

(bg-role-ladder-colours)=
## Reading the figures

:::{admonition} One colour per execution context, on every page of the series
:class: tip
- **Blue · host I/O and data at rest:** files, catalogs, carriers as read; steps and recipes that move carriers outside the trace.
- **Amber · setup:** built once, outside `jit`, from geometry or data: plans, weights, masks, fitted statistics.
- **Teal · apply:** inside `jit`: kernels, pytrees, the state and its parameters, everything `grad` reaches.
- **Violet · parallelism:** split, batch, combine: patches, members, chunks, devices.
- **Grey · no role:** plain arrays, questions, labels.

Colour marks where a thing is in that diagram, not its type: a carrier is blue while it moves between steps and teal inside a kernel.
:::

:::{figure} ../images/background/role_ladder/fig01.svg
:label: fig-bg-role-ladder-marks
:alt: Line marks: the jit boundary as a dashed line, exact and lossy arrows, a dashed outline for a view or a floor, a hollow ring for where to look, and a filled dot for an observation
:width: 80%

The line marks used in the figures on this page and in both worked examples.
:::

(bg-role-ladder-ladder)=
## The ladder at a glance

Read it from the bottom: nouns, the verbs that act on them, the adverbs that say how, the noun phrases that carry fitted state, the sentence that does a method, and above the dashed line the sentence with its own settings and the paragraph that makes a job. The two columns are the two worked examples; the trace-gas column shows the retrieval names, and its page adds segmentation, quantification and persistency. Each rung holds a different science's names and the same kind of thing.

:::{figure} ../images/background/role_ladder/fig02.svg
:label: fig-bg-role-ladder-two-col
:alt: The role ladder with two columns of names: the trace-gas retrieval and the ocean DA window side by side on every rung, the jit boundary between step and algorithm, setup beside the ladder and orchestration above it
:width: 100%

Same rungs, same rules, two sciences. `matched_filter` and `local_etkf` are both ④ sentences; `Background` and the observation plan are both ③ noun phrases built once by setup.
:::

| Rung | Grammar | What it is | Trace gas: retrieval; persistency | Ocean |
|---|---|---|---|---|
| ⓪ structure | noun | a thing the others act on | the radiance cube, Σ; the event catalogue | the ensemble, a PSD operator |
| ① primitive | verb | one call on a noun, no state | `target_signature`; `compute_E_Pd` | `gather`, `eigh` |
| ② strategy | adverb | how to do it: settings, no data | `LedoitWolf`; `LognormalMark` | `GaspariCohn(c)` |
| ③ model | noun phrase | a noun with meaning and fitted state | `Background` (μ, Σ); `InstrumentPOD` | obs plan $\mat{W}_H, \mat{J}_H$ |
| ④ algorithm | sentence | a method over models, as a function | `matched_filter`; `fit_poisson_rate` | `local_etkf` |
| ⑤ step | sentence + settings | one transformation of a carrier, ready to chain | `MethaneRetrieval`; `Persistency` | `LocalETKF` |
| ⑥ recipe | paragraph | steps in order, making one job | `plume_recipe`; `persistency_recipe` | `DACycle` |
| setup | beside | builds a model's state once, outside `jit` | `Background.fit`; `load_pod_calibrations` | `interp_plan` |
| orchestration | above | runs recipes on a schedule or behind an API | every new scene; every facility | every window, nightly |

(bg-role-ladder-which)=
## Which rung is it?

Ask eight questions in order, top to bottom, and stop at the first yes. The order matters: a recipe also transforms data, and a step also holds settings, so the bigger question goes first.

:::{figure} ../images/background/role_ladder/fig03.svg
:label: fig-bg-role-ladder-which
:alt: Eight questions asked from the top of the ladder down; the first yes gives the rung
:width: 90%

Ask from the top. The first yes is the rung. What a name is called, or how much happens inside it, does not count; how it is built and what it takes does.
:::

:::{warning}
**A word in the name is not the role.** Answer from what a thing holds and does. An "observation operator" $\op{H}$ is a ① primitive over a ③ plan, not an Operator; a "forward model" with no fitted state is a function; `UnscentedIntegrator` is a ② strategy, not an algorithm; geoops' `RGBRecipe` is a ⑤ step, not a recipe. A name sits on exactly one rung; when it seems to sit on two, it is two things packaged together.
:::

| Name | Rung | Because |
|---|---|---|
| `Reproject` | ⑤ step | complex inside, but one closed block with settings |
| `RGBRecipe` | ⑤ step | despite its name, it does one thing to its input |
| `UnscentedIntegrator` | ② strategy | a choice of how to integrate, like `CGSolver` is a choice of how to solve |
| `DACycle`, `TrainingLoop` | ⑥ recipe | templates: compositions with slots for your steps |
| `GeoArray.crop` | ① primitive | a verb on a data noun; it moves data and georeference, and computes no new field |
| An Airflow task that runs a recipe nightly | not a rung | orchestration: it decides when and on what |

(bg-role-ladder-kinds)=
## The role fixes the kind

Each rung is packaged one way, so each contract is written once per kind. Here $\vect{x}$ is the data, $\vect{u}$ what a function needs to know about where the data sits (a transform, cell areas), $\gvect{\theta}$ parameters, $\gvect{\psi}$ fitted state and $\alpha$ a step's config.

| Kind | Rungs | Form | Contract |
|---|---|---|---|
| function | ① ④ | $\vect{y} = f(\vect{x}, \vect{u}; \gvect{\theta})$ | pure, arrays in and out; never sees a name, a CRS or a fill value, so it traces |
| Module | ⓪ ② ③ | $\gvect{\psi} = \op{setup}(\mat{X}, \vect{u}; \gvect{\theta})$, then $f(\vect{x}, \vect{u}; \gvect{\theta}, \gvect{\psi})$ | setup once, may be untraceable; the call is pure; never holds a carrier |
| Operator | ⑤ ⑥ | $h[f, \gvect{\theta}](\vect{x}_\text{geo}; \alpha)$ | unwrap, compute on arrays, rewrap; $\alpha$ is JSON and never reaches $f$ |

The cut between the compiled region and the carriers follows. A ⑤ step unwraps with $\pi_\alpha$, calls a ④ algorithm and rewraps with $\iota_\alpha$:

$$
h[f, \gvect{\theta}](\vect{x}_\text{geo}; \alpha) = \iota_\alpha(f(\pi_\alpha(\vect{x}_\text{geo}); \gvect{\theta}), \vect{x}_\text{geo})
$$ (eq-bg-role-ladder-step)

So the apply context is exactly rungs ⓪ to ④, and the step is the seam where the georeference leaves and comes back. Three invariants hold across the stack: arrays go everywhere; carriers stop at the step; configs stop at Operators. One entanglement is allowed and documented: a verb may take an adverb (`solve(A, b, solver=CGSolver())`), and some adverbs call verbs.

(bg-role-ladder-beside)=
## Beside and above the ladder

**Setup** builds state from data or geometry, once, outside `jit`: a model's state, or a structure such as a low-rank factor. It is not a rung because it is not called in the pipeline's flow; it runs before, and its output is shipped. It is the same thing as the setup execution context, under the same name. In the trace-gas example it fits each scene's background and loads the instruments' detection curves; in the ocean example it builds the observation plan and the regridding plans.

**Orchestration** runs recipes over many items, on a schedule or behind an API, with retries and storage. It decides when, where and how often, never what is computed: the maths was finished at the recipe. Its unit of work is one scene, and then one facility, in the trace-gas example, and one 10-day window in the ocean example.

:::{warning}
**Watch out: a setting in the scheduler.** If a threshold, a cutoff or an ensemble size is set in an Airflow variable and not in the recipe's config, two runs of "the same" recipe give different results and nothing saved says why. Every setting that changes the result belongs in the recipe.
:::

(bg-role-ladder-rules)=
## The rules that make it a ladder

| Rule | What it means | Why |
|---|---|---|
| Calls go down | a rung uses the rungs below it, never those above | anything can be tested without what is built on it; the ladder is the build order |
| Arrays below ⑤ | rungs ⓪ to ④ take arrays and numbers, never a georeferenced container | the maths runs on any container, under `jit`, in any library |
| Settings stop at ⑤ | configs build steps and recipes; lower rungs take plain values | one place where settings are named and saved |
| Composition is closed | a recipe of recipes is a recipe, so the ladder ends at ⑥ | what lies above is running, not composing |
| One name, one rung | a public name has exactly one role | the docs, the tests and the reader all know where to look |

(bg-role-ladder-tiers)=
## The ladder and the other axes

The ladder says how big a piece is. The execution context, the pipeline stage and the map properties say other things about the same pieces, and each meets the ladder at a fixed place:

| Axis | Meets the ladder at | How |
|---|---|---|
| execution context: apply | ⓪ to ④ | the compiled region; `vmap` and sharding wrap a ④ algorithm |
| execution context: setup | beside ③ | the same word in both: it builds a model's state, once, outside `jit` |
| execution context: host I/O | ① and ② too | `query` and `write_cog` are ① primitives, `LocalCache` a ② strategy, but on bytes, not arrays |
| execution context: parallelism | ④, ⑤, ⑥, above | `vmap` at ④, `map_blocks` at ⑤, orchestration over ⑥ |
| pipeline stage | ⑤ and ⑥ | each stage is one ⑤ step; the chain of stages is a ⑥ recipe |
| map properties | ① and ④ | a step inherits its algorithm's map kind, locality and linearity |

So the ladder is not an apply-only ladder. The lower rungs are grammar every context uses: host I/O has its own verbs and adverbs, and so does splitting a domain (`SphericalCap` is a strategy). What is apply-only is the compiled region, and that is ⓪ to ④.

(bg-role-ladder-who)=
## Who works where

Each kind of user works in a band of the ladder and treats one rung as atomic: their floor. A page for one band says what the floor guarantees in one line and does not open it.

:::{figure} ../images/background/role_ladder/fig04.svg
:label: fig-bg-role-ladder-who
:alt: Four bands of users on the ladder, each with its floor: data engineers at orchestration and recipes, geoscience researchers at steps and recipes, ML researchers from strategies to algorithms, numerics and computer science from structures to algorithms
:width: 90%

Filled: where each user works, coloured by the context of those rungs (blue outside the trace, teal inside). Dashed: their floor, the rung they treat as given (for data engineers and geoscientists, the bottom of their own band).
:::

| Who | Works at | Floor | Speaks in |
|---|---|---|---|
| data engineers | orchestration, ⑥ | recipes, often as data | carriers and files |
| geoscience researchers | ⑤, ⑥ | steps | band names, CRS, fill values |
| ML researchers | ②, ③, ④ | primitives | shapes |
| numerics and CS | ⓪ to ④ | JAX, lineax, diffrax | shapes |

This is why the top two rungs get the strictest stability promises and the friendliest errors: they are the surface most people touch. And since floors leak, every step's documentation names the algorithm it wraps, so a user can go one rung down without reading source.

(bg-role-ladder-elsewhere)=
## The same ladder in libraries you know

| Rung | In libraries you know | In the stack |
|---|---|---|
| ⓪ Structure | `np.ndarray`, `xr.DataArray`, a SciPy sparse matrix | `GeoArray`, `DimArray`, gaussx `Kronecker` |
| ① Primitive | `np.linalg.solve`, `scipy.ndimage.label` | gaussx `solve`, `logdet`; geoarray `crop` |
| ② Strategy | `method="L-BFGS-B"` in SciPy, an optax optimiser, `diffrax.Tsit5` | `CGSolver`, `NystromPreconditioner` |
| ③ Model | a fitted scikit-learn estimator, a `torch.nn.Module` with weights | `MultivariateNormal`, `LGSSM`, a sesmax model |
| ④ Algorithm | `scipy.optimize.minimize`, a training function | `kalman_filter`, `etkf_transform` |
| ⑤ Step | a scikit-learn transformer, a Keras layer, a torchvision transform | geoops `MatchedFilter`, `Reproject` |
| ⑥ Recipe | a scikit-learn `Pipeline`, a Keras `Sequential`, a Pangeo Forge recipe | pipekit `Sequential`, `Graph`; `DACycle` |
| Orchestration | Airflow, Prefect, a DVC pipeline, a FastAPI service | DVC stages, GeoApps |

The correspondences in the middle column are analogies, not claims about how those libraries describe themselves. The pattern is common; what the stack adds is naming the rungs and holding every library to them.

(bg-role-ladder-explain)=
## Explaining with the ladder

The ladder is also an order for explaining a method. Nouns before verbs, verbs before adverbs, then the model, then the sentence, and only then the rungs above, if the reader works there:

1. **Start from the sentence.** Say in one line what the method does.
2. **Name the nouns.** Each with its shape and unit.
3. **Name the verbs.** One equation each.
4. **Name the adverbs.** Each as a family and a trade: what swapping it changes and what it leaves alone.
5. **Name the noun phrases.** What each means, what state it holds, and what builds it.
6. **Return to the sentence.** Write the method using only the pieces above. If a line needs a piece not yet named, the explanation is missing one.
7. **Go up only if the reader works there.** The step and the recipe for a geoscientist; stop at move 6 for an ML reader.

Both worked examples end with this recipe applied: [the matched filter in seven moves](#bg-role-ladder-trace-gas-explain) and [the local ETKF in seven moves](#bg-role-ladder-ocean-explain).

(bg-role-ladder-examples)=
## Worked examples

Each example climbs the ladder on one application, with the same sections in the same order, so the two can be read side by side.

| Example | Application | The job | What it shows best |
|---|---|---|---|
| [Trace gas: from one scene to persistency](#bg-role-ladder-trace-gas) | [sources](#app-sources) | retrieve, segment and quantify one scene; then estimate how often the facility emits, from many | every rung filled in four stages; a model fitted once and used twice; a second recipe whose unit of work is a facility, not a scene |
| [Ocean: one data-assimilation window](#bg-role-ladder-ocean) | [ocean surface](#app-ocean-surface) | one 10-day local ETKF analysis over the North Atlantic | strategies as a family; setup building plans; a recipe that is a graph; parallelism at ④, ⑤ and above |

Sensor fusion, land extremes and calibration are the next candidates, one per application.

(bg-role-ladder-next)=
## Where this goes next

| Idea here | In the design pages |
|---|---|
| The ladder | defined for the whole stack, with the full EMIT example and each library's rungs ([kinds and roles](../design/kinds_and_roles.md)) |
| Function, Module, Operator | the kind axis: how each rung is packaged, in symbols (kinds and roles) |
| Arrays below ⑤, carriers above | the data axis and the rule that carriers stop at GeoStack (kinds and roles, rule 3) |
| Which library may hold which rung | layers and tiers ([layer map](../design/stack_layer_map.md)) |

:::{admonition} Sources and status
:class: dropdown
Source: the role ladder on the [kinds and roles](../design/kinds_and_roles.md) design page (6 November 2026) and the `role-ladder` skill, which this page introduces and does not replace. It merges two earlier pages: "Where does a piece of code belong?" (13 November 2026), whose methane example is now [the trace-gas page](#bg-role-ladder-trace-gas), and "Seven rungs, read as grammar" (24 November 2026), whose ocean example is now [its own page](#bg-role-ladder-ocean). The library names in the "in the stack" column are from the design page and were not re-checked for this page.
:::

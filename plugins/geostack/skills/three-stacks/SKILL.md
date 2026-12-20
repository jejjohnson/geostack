---
name: three-stacks
description: The three stacks of a geophysical model (model, inference, evaluation), each in three tiers (Spec, Execute, Replace), with eighteen levels and a ladder of choices at each. Use to place a method, paper or component on its levels, to explain a method in context on the sea-surface-height and methane-plume examples, or to check that a claim names the level it is about.
---

# The three stacks

Draft 1 · 20 Dec 2026 · from geoknowledge's mathematical-modelling lens: [three stacks, two routes](https://jejjohnson.github.io/geoknowledge/three-stacks/), the [membership tests](https://jejjohnson.github.io/geoknowledge/membership-tests/), and one page per level. The levels are knowledge-base entries in geoknowledge's `kb/core/levels.yaml` (part `level`), and a strategy says where it sits with `places: [{level, step}]`. Where this file and those disagree, the pages and the entries win.

A model is written down, fitted to data and judged. Each of the three is a stack, and each stack has three tiers: **Spec**, what is assumed before anything runs; **Execute**, the solve that runs every time; **Replace**, what is learned or chosen once to stand in for the solve. This skill places things on those levels and explains them there. It is one of the stack's ways of saying where something sits, beside `data-levels`, `modeling-cycle` and `six-step-cycle` in this plugin; section 6 says how they meet.

## 1. The tier test

Ask the three questions in this order. Replace comes first, because it fools the second question.

1. **Is it trained or chosen once on runs of a solve, and used in its place?** Then it is **Replace**: scored against the solve it replaced, not against the data.
2. **With unlimited compute at use time, would it still change the answer?** Then it is **Spec**, a commitment. If it stops mattering in that limit (more iterations, members, draws, a finer step), it is **Execute**: it only decides how close and how fast we get.
3. **Is it about the system, about what we ask of the data, or about how the result is judged?** Then it is in the **model**, **inference** or **evaluation** stack.

Training on simulations does not make something Replace. Standing in for a solve while keeping its Spec does.

## 2. The eighteen levels

Each level is tested given the ones above it. The level id is the knowledge base's; the ladder runs from the coarsest choice to the richest.

| Level id | Tier | Question | Belongs here if | Near miss, and where it goes | Ladder |
|---|---|---|---|---|---|
| `model_conservation` (H_CL) | Spec | What does the system conserve? | it would hold for every closure, grid and parameter value we would consider | a law only one closure respects: `model_process_law` | mass, energy, momentum, derived invariants |
| `model_architecture` (H_SA) | Spec | How are space and time carved up? | it decides what the state is: variables, cells, times, and over which index a parameter may vary | the time step: `model_solve`, unless the process lives at that step | lumped, layers, 2D field, 3D field |
| `model_process_law` (H_PP) | Spec | What form does the drift take where physics is silent? | it reads the state, and its form is ours to choose | a term that reads the state but whose form conservation fixes (advection): the resolved drift, not the closure | constant, closed form, fitted, learned, hybrid |
| `model_uncertainty` (H_UN) | Spec | What do we know we do not know? | it is a distribution over something we chose not to pin down | the shape of a state-dependent amplitude: `model_process_law` | deterministic, additive, state-dependent, integrate the unresolved, stochastic closure |
| `model_solve` | Execute | How is the model integrated? | its error goes to zero as the step and cells shrink, against the equations above | a correction that survives the limit: `model_process_law` | closed form, explicit, implicit, adaptive |
| `model_emulator` | Replace | Can the solve be learned once? | trained on runs of the solve, keeping the Spec it replaced | a learned model that changes the Spec (coarser grid, learned closure): a new rung of Spec | linear or GP, one step, rollout, neural operator |
| `inference_target` | Spec | Which unknowns does the data decide? | it sits left of the bar: informed by the data, not fixed | a parameter tuned elsewhere and fixed: model Spec | state, shared parameters, varying parameters, model error, a whole level |
| `inference_score` | Spec | How is a candidate judged against the data? | the function of a candidate and the data that says how good it is | the noise covariance inside it: written by `model_uncertainty` | diagonal Gaussian, correlated, heavy tail, non-Gaussian, scoring rule, simulator only |
| `inference_approximation` | Spec | How much of the posterior is kept? | the family the answer lives in, which unlimited compute would not change | ensemble size, chain length: `inference_solve` | point, Laplace, Gaussian family, flow, samples |
| `inference_solve` | Execute | How is the score driven down, or sampled? | more compute brings the answer closer to the approximation's | a fixed number of learned steps: `inference_amortized` | closed form, gradient descent, derivative-free ensemble, gradient sampler |
| `inference_amortized` | Replace | Can the inference be learned once? | trained once on simulated pairs, scored against the solve's posterior | a learned warm start the solve refines: `inference_solve` | warm start, regression, conditional density, conditional flow |
| `evaluation_quantity` | Spec | What is scored, and did the inference target it? | the functional of the answer the verdict rests on | the quantity the inference fitted: that is the target | targeted field, derived variable, statistic, extremes, behaviour |
| `evaluation_condition` | Spec | How far is the test from training? | which cases are drawn, and how far from the training ones | the number of cases: `evaluation_solve` | random split, blocked in time, held-out region, new regime, new instrument |
| `evaluation_reference` | Spec | What is it held against, and how wrong is that? | what the answer is held against and how that errs, fixed before scoring | a reference made by the method's own model: the inverse crime | identical twin, fraternal twin, hybrid, observed intervention, independent data |
| `evaluation_metric` | Spec | Which errors are punished, which forgiven? | per case, what counts as wrong | the training loss: `inference_score`, even when it is the same function | error, skill score, by scale, proper scoring rule, calibration, information gained |
| `evaluation_attribution` | Spec | Which level lost the information? | how the verdict is split across the model stack's levels, fixed before scoring | the maximum-entropy rule used as a probe: `model_uncertainty` | total loss, data versus model, per level, per process |
| `evaluation_solve` | Execute | How sure are we of the score? | more cases bring the estimate closer to its Spec's score | a short rollout used in place of a long one: `evaluation_proxy` | mean, mean with interval, paired contrast |
| `evaluation_proxy` | Replace | Can a cheap score stand in? | stands in for the evaluation solve, judged by rank agreement | an offline score used as the verdict with no check: `evaluation_metric` | offline score, short rollout, learned critic |

The three Execute tiers are nested: one evaluated design point runs M estimates, each estimate runs N iterations, and each iteration runs the model forward and, for a gradient method, its adjoint. Each Replace tier removes one factor of M × N × (forward + adjoint).

## 3. Placing something

1. **Split it into parts first.** A named method is usually several choices. 4D-Var is a target (the initial state of a window), a score (a Gaussian misfit with a background term), an approximation (a point, with a Laplace Gaussian at it) and a solve (Gauss–Newton with the adjoint).
2. **Run each part through the tier test, then the level test**, and name the ladder step it takes.
3. **Say the near miss** whenever a part could plausibly go elsewhere, and which test settled it.
4. **Flag what does not separate.** Some things land on several levels at once and cannot be blamed on one of them from outside.

The hard cases the lens has already settled:

| Case | Where it lands | Flag |
|---|---|---|
| 4DVarNet | learned prior: `inference_score`; learned descent with a fixed number of steps: `inference_amortized`; approximation: a point | prior and solver are trained end to end, so a wrong answer cannot be blamed on one |
| Stochastic closure | drift and amplitude form: `model_process_law`; the noise's distribution: `model_uncertainty` | a convention: every deterministic form is H_PP, every distribution H_UN |
| Learned coarse-graining | learned restriction: `model_architecture`; coarse model with a closure trained on subgrid residuals: new H_SA + H_PP, solved by a verified solver | a latent emulator is H_SA (encoder) around Replace (latent step), decided by how the step is scored |
| Neural closure in physics | the network is `model_process_law`, the physics `model_conservation` and `model_architecture` | a hard-constrained network passes the H_CL test; a correction that vanishes under refinement is `model_solve` |
| GP emulator | `model_emulator`; its predictive variance joins the score's covariance, Σ_ε + Σ_emu(θ) | "exact again" only where the unknowns enter linearly |
| EnKF, 4D-Var, NUTS | same score; differ in target (filter versus window), approximation (Gaussian update, point + Laplace, none in the limit) and solve | covariance inflation is Execute when it fixes ensemble collapse, `model_uncertainty` when it stands in for model error |

## 4. Explaining in context

To explain a method, place it first, then show it on the two running examples the lens uses on every page. Lead with where it sits, then what each level's choice commits to, then how it fails.

**Sea-surface height from altimeter tracks.** Rungs of the model: optimal interpolation (f₀), quasi-geostrophy (f₁), the primitive equations (f_K), then an emulator. OI is a statistical model: no H_CL, one surface field, a covariance form as its process law, and everything as a stationary GP at H_UN; it fails by over-constraining at H_UN, smoothing away eddies between tracks. QG conserves potential vorticity on one or two layers; strong-constraint 4D-Var on it over-constrains at the target, since every model error is blamed on the initial state. The emergent quantity is geostrophic velocity: OI can match QG on SSH at withheld tracks and lose on drifters.

**A methane plume from a hyperspectral scene.** Rungs: a steady Gaussian plume (f₀), puffs (f₁), large-eddy simulation (f_K), then a learned footprint ĝ (`plumax` `FootprintEmulator`). The emission rate Q is the target; with the footprint fixed, a Gaussian prior and likelihood, its posterior is closed form, so the exact rung of the approximation ladder is real here. The steady plume over-constrains at H_SA when the wind swings and drags Q with it; LES under-constrains at H_UN when the boundary layer is unknown. The emergent quantity is the concentration away from the observed pixels, where a plume model and an image-to-Q network part ways.

Pick the example nearer the reader's problem, and keep the other one to a sentence.

## 5. Checking a claim

A result says something about one level. Ask which.

- **The claim names its level.** "Our model is better" is about nothing until it says whether the gain came from the model, the inference or the evaluation.
- **One level changed at a time.** Two methods that differ in target, approximation and solve (EnKF against 4D-Var) cannot have a gain blamed on any one.
- **Replace is scored against what it replaced.** An emulator against the solve, an amortized posterior against the inference solve, a proxy against the full score by rank agreement, never against observations alone.
- **Execute is verified, not fitted.** A wrong adjoint or an unconverged solve looks like a wrong model; check the solve before revising a Spec level.
- **Gupta's two failures are named by level.** Over-constrained (narrow, misses the data, a floor more data does not lower) and under-constrained (too wide for the data to narrow) each sit at a Spec level.
- **The reference is not the method's own model.** If it is, only the computation was scored.

## 6. Where the stacks meet the other axes

- **With `six-step-cycle`:** step 1 is the model stack's Spec and solve; step 2, the oracle, keeps both solves at their richest rungs; step 3 is `model_emulator`; step 4 is the inference stack run on that emulator; step 5 is `inference_amortized`; "cheapen the inference" is a move down the `inference_approximation` or `inference_solve` ladder; step 6 is the evaluation stack. Use `six-step-cycle` for the route and what each step is trained and scored against; use this skill for which level a choice sits at.
- **With `modeling-cycle`:** its inner loop is the inference stack's Execute tier; its outer loop revises one Spec level of the model stack, and the evaluation stack's attribution says which.
- **With `data-levels`:** the three stacks are orthogonal to the L0–L5 levels; a retrieval into L2 and an assimilation into L4 each have all three stacks.

## Checklist

- [ ] A named method is split into its parts before it is placed.
- [ ] Each part is placed by the tier test in order (Replace, then Spec or Execute, then the stack), then by the level test.
- [ ] Each placement names the level id and its ladder step.
- [ ] A plausible near miss is named, with the test that settled it.
- [ ] Anything that lands on several levels and cannot be separated is flagged.
- [ ] An explanation leads with where the method sits, then shows it on the nearer running example.
- [ ] A claim names the level it is about, and changes one level at a time.
- [ ] Replace is scored against what it replaced; Execute is verified before a Spec level is blamed.
- [ ] The route and the training and scoring of learned steps come from `six-step-cycle`, not restated here.

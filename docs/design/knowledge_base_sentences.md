# A hundred and thirty sentences, worked

This page is the literature of [knowledge_base.md](knowledge_base.md).
The design says how a problem is parsed, selected and checked; this page shows that happening for a hundred and thirty problems, with the entries, the selection and the code as they stand.
Every table here can be reproduced, from the `knowledge/` folder:

```bash
python -m geokb validate   # every entry and every stored parse
python -m geokb select     # verdicts and plans for each sentence
```

What a bench measured for each sentence, variant by variant, is kept with the bench in the [geobench](https://github.com/jejjohnson/geobench) repository (`main` branch, `docs/kb/results.md`).
How the design came to its present form is in the repository's history and in the design doc's decision log, not here.

| Sentence | Clauses | What it exercises |
| --- | --- | --- |
| Estimate a methane flux | 4, in a chain | joins, named methods, declared error, and what the bench found against it, code links that run |
| Map sea level | 2, in two readings | parses that compete, moods that rule a method in or out, calibration |
| Detect a plume | 2, one shared with the first | a yes-or-no question, a mood with a parameter, an accuracy nobody can declare |
| Map a methane column | 2, the shape of the second | reuse: whether another application can use the general methods unchanged |
| Find heatwaves | 5, two of them inside groups | time in the nouns, groups the data defines, an answer that is a table |
| Estimate a return period | 3 or 5, by reading | two readings, four methods for one clause, methods ruled out by what is declared |
| Rank facilities | 5, one inside a group | records in place of fields, matching and ordering |
| Find a change in an emission rate | 2, in a chain | a series with no grid, a method that keeps a running state, the first seeds that a clause binds |
| Find the dominant tides | 3, in two readings | readings that are not evenly spaced, an answer in frequency, two readings that the gaps decide between |
| Estimate a sea level trend | 2, in a chain | a table operation ahead of a fit, an error that the plain fit states wrongly |
| Find the scenes over a site | 3, in a chain | a fourth application, and methods whose cost is what is read |
| Estimate a detection probability | 2, in a chain | a yes-or-no outcome fitted on a ratio, an answer another sentence is given |
| Estimate annual emissions from overpasses | 1 | an overpass with no plume as evidence, a model of a source that is not always on |
| Group detections into sources | 3, one inside a group | clustering, an anti-join, an answer judged on its latency |
| Invert a basin's emissions | 3, the first shared with the column map | a Jacobian of a transport model, an answer that says how much of it is the prior |
| Derive geostrophic currents | 1 | a sentence that starts from another's answer, a balance that fails at the equator |
| Track ocean eddies | 4, the last inside a group | the same feature on two days, the heatwave's steps in another application |
| Fill cloud gaps | 2, in a chain | gaps that are not random, an error measured where the data are missing |
| Forecast sea level | 2, in a chain | the first forecast, a reference forecast that costs nothing |
| Attribute a heatwave to warming | 2, in a chain | a climate never observed, the return period's fit with another covariate |
| Map a flood | 2, in a chain | a new sensor, a rare class that a threshold over the whole scene cannot see |
| Compare two detectors | 1 | evidence that is paired, a test that ignores the pairing |
| Measure labeller agreement | 1 | agreement that chance gives |
| Choose scenes to label | 1 | a cost that is a person's time, a sample that is no longer random |
| Seventeen sentences from the numerical methods and scientific ML courses | 1 each | steppers inside and past their limits, a spectral derivative, a spline, a variogram, particles, verification and twins, a Kalman update, sensitivity, minibatches, variational inference, blocked validation, a proper score, decisions |
| Sixteen sentences from the operators course | 1 each | solves, quadrature, convolutions direct and through the FFT, conservative fluxes, splitting, restriction and prolongation, Green's functions, regularisation, footprints by rows and by emulator, modes of variance and of frequency |
| Fifteen sentences from the courses' tables of contents | 1 or 2 each | joins on time and on intervals, spatial indexes, graph walks, flows, sketches, sliding windows, reductions over more than memory holds |

## 1. Estimating a methane flux

> Estimate the methane flux of a point source from one hyperspectral scene, given the wind.

### The parse

```text
hyperspectral scene
   │  retrieve_column        retrieve           matched filter
   ▼
column enhancement, ppm m
   │  convert_column_units   convert units      multiply by a constant
   ▼
column mass, kg m⁻²
   │  mask_plume             mask               threshold mask
   ▼
plume (field and mask)
   │  quantify_flux          quantify a source  given the wind
   ▼
flux, kg s⁻¹, with an interval
```

The sentence stores a second parse, marked rejected, without the conversion step.
The validator rejects it at the join:

```text
retrieve_column outputs column_enhancement_field (ppm m)
but mask_plume takes column_mass_field (kg m-2)
```

The conversion is a step of its own because it carries an assumption of its own, the temperature and pressure of the air.

The last step needs two things, the column mass and the mask, and "then" hands over one.
The noun `plume` holds both:

```yaml
id: plume
parts: {field: column_mass_field, mask: plume_mask}
main: field
```

### What the named methods stand for

Each name is an entry that lists its steps.

```text
matched filter
 ├─ sample_mean_covariance   estimate statistics   μ, Σ from the scene itself
 └─ linear_amplitude_fit     retrieve              α̂ = (y − μ)ᵀ Σ⁻¹ t / (tᵀ Σ⁻¹ t)

threshold mask
 ├─ threshold_above_background   mask        cells above median + k σ
 ├─ connected_components         traversal   groups of cells that touch
 └─ binary_dilation              transformation   the largest group, grown by a few cells

integrated mass enhancement (IME)
 ├─ masked_sum               integrate           m = A Σ_masked Ω      plume mass, kg
 ├─ extent_along_direction   integrate           L = downwind extent    plume length, m
 └─ steady_mass_balance      quantify a source   Q = U · m / L          source rate, kg s⁻¹

cross-sectional flux
 ├─ transect_integrals       integrate           λ_k = ∫ Ω(x_k, y) dy   mass per metre
 └─ steady_mass_balance      quantify a source   Q = U · mean λ_k
```

Here y is the spectrum of one pixel, μ and Σ the mean and covariance of the scene's spectra, t the target signature, α̂ the retrieved amount, Ω the column mass, A the pixel area, U the wind speed, and λ_k the mass per metre of plume on transect k.

Three things the trees make visible:

- The matched filter takes its background from the same pixels that hold the signal. The requirement "most pixels are free of methane" belongs to its first step, not to the fit.
- The two flux methods share their last step and differ only in how they get the mass per metre of plume.
- That last step is an inversion. It assumes a steady plume and solves for the source, which is why both methods are filed under `quantify_source` and not under `integrate`.

Each entry also says what its name hides.
For the mass enhancement: that the wind should be an effective speed for the whole plume, and how the plume length is defined.

### Selection

| Clause | Strategy | Verdict | Reason |
| --- | --- | --- | --- |
| retrieve_column | matched filter | admitted | |
| | iterative least squares | infeasible | declared time 4810 s is over the hour |
| | band ratio index | wrong answer | gives a relative index, not physical units |
| | linear amplitude fit | unbound | could run with a background from elsewhere; no binding |
| convert_column_units | scale by a constant | admitted | |
| mask_plume | threshold mask | admitted | |
| | learned segmentation | undetermined | no trained model declared |
| quantify_flux | mass enhancement | admitted | |
| | cross-sectional flux | admitted | |
| | steady mass balance | unbound | a step of the two above |

Two plans follow, and the tolerance is 25 %.

| Plan ends in | Declared error of the chain | Feasible | Bench caveat (`permian_point_source_v1`, referee rung) |
| --- | --- | --- | --- |
| cross-sectional flux | √(0.10² + 0.03² + 0² + 0.20² + 0.10²) = 0.25 | yes, chosen | relative error −0.18 to −0.06 over 8 seeds |
| mass enhancement | √(0.10² + 0.03² + 0² + 0.50² + 0.10²) = 0.52 | no | relative error −0.21 to −0.13 over 8 seeds |

The declared terms are the retrieval, the conversion, the mask, the flux method and the wind; the 0.50 for the mass enhancement is plumax's code default.
Selection ranks on the declared column and picks the cross-section.
The bench ran both whole chains with the wind exact, and what it found sits beside each plan as a caveat: the mass enhancement did better there than its declared ±50 %, but in a world built the way the matched filter assumes, so the number does not rescue the plan.

A chain can break a budget that every step meets.
With the wind's uncertainty set to 0.30, every clause still admits a strategy and no plan is feasible.

### In the code

| Strategy | GeoStack | Status |
| --- | --- | --- |
| matched filter, as its two steps | radtrax `estimate_mean`, `estimate_cov_empirical`, `apply_image`, `score_std` | run |
| matched filter, as one operator | radtrax `ColumnEnhancement`, which chains those pieces and a target builder | read |
| scale by a constant | plumax `convert_column_units` | run |
| threshold mask | plumax `plume_mask`, with `dilate` from its vetting module | run |
| mass enhancement | plumax `IMEEstimate`, `plume_length` | run |
| cross-sectional flux | plumax `CrossSectionalFlux` | run |

The bench runs every link marked run, in geobench's `kb_geostack` stage; how the GeoStack chain compares with the NumPy one is on its results page.
radtrax has the pieces of the matched filter and not the loop that re-estimates the background away from the plume, so the bench keeps that loop.

plumax's unit factor for one ppm m is 6.7848e-7, the clause's to 0.01 %.

Where the code and the entries choose differently:

| Step | Entry | Code |
| --- | --- | --- |
| Background of the matched filter | the whole scene | the whole scene, one per cluster of pixels, or one per local window |
| Plume length | extent along the wind | largest distance between plume pixels, or skeleton length |
| Threshold | k background standard deviations | absolute, Otsu or percentile |
| Groups kept | the largest | every group above a minimum area |
| Transects | relative to the mask | at a fixed spacing from a source position |

Each row is a setting the strategy should expose.

The entries say the two flux methods share `steady_mass_balance`.
In plumax the balance is written once inside each operator, and neither the mass sum nor the balance can be called on its own.
plumax issues 484 and 485 propose the split and a common result type.

### Limits

- The spectrometer is linear in the column, so the bench cannot show a matched filter underestimating a strong plume.
- The bench's errors are for one steady plume with a known wind, the easy case.

## 2. Mapping sea level

> Map the sea level anomaly on a regular grid from the along-track altimetry of several satellites, with a calibrated error in every cell.

### The parses

The sentence has two readings, both stored as accepted.

```text
interpolate                               assimilate

along-track data, 4 satellites            along-track data, 4 satellites
   │  for each satellite:                    │  for each satellite:
   │    select_valid_tracks (select)         │    select_valid_tracks (select)
   ▼                                         ▼
valid measurements                        valid measurements
   │  map_sla (map)                          │  assimilate_sla (assimilate)
   ▼                                         ▼
map with error variance                   map with error variance
```

Scattered data needs its positions, so the input noun is a compound, and so is the answer, which carries its own uncertainty:

```yaml
id: along_track_sla
parts: {values: sla_values, coordinates: track_coordinates, flags: track_flags}

id: sla_map_estimate
parts: {mean: sla_field, variance: sla_variance_field}
main: mean
```

### What the named methods stand for

```text
local optimal interpolation: for each grid cell
 ├─ nearest_observations     select   the m closest measurements
 └─ optimal_interpolation    map      x⋆ = G y,  Σ_x|y = Σ_x − G H Σ_x

4D-Var: repeat until the cost stops falling
 ├─ model_trajectory         forecast        x_t = M(x₀)
 ├─ observation_operator     observe         ŷ_t = H_t x_t
 ├─ weighted_misfit_cost     accumulation    𝒥 = background term + data misfit
 ├─ adjoint_gradient         transformation  ∇𝒥, carried back through the model
 └─ descent_update           inversion       x₀ ← x₀ − P ∇𝒥

4D-Var with a Laplace posterior
 ├─ variational_assimilation   assimilate   the best initial state
 └─ laplace_covariance         estimation   Σ_x|y ≈ (Jᵀ Σ_ε⁻¹ J + Σ_x⁻¹)⁻¹
```

Here y is the measurements, H the operator that samples the grid at their positions, Σ_x the prior covariance, Σ_ε the observation-error covariance, G = Σ_x Hᵀ (H Σ_x Hᵀ + Σ_ε)⁻¹ the gain, x⋆ the estimate and Σ_x|y its covariance; x₀ is the initial state, M the model, 𝒥 the cost, P a preconditioner and J the Jacobian of the observations with respect to x₀.

Of the five steps of 4D-Var only the last inverts.
The name hides four choices (the model, the background covariance, the window and the minimiser) and one fact: on its own it returns a best state and no error.

### Selection

| Clause | Strategy | Verdict | Reason |
| --- | --- | --- | --- |
| select_valid_tracks | flag predicate | admitted | runs once per satellite |
| map_sla | local optimal interpolation | admitted | |
| | optimal interpolation | infeasible | declared time 24 000 s is over the budget |
| | inverse distance weighting | wrong answer | gives no calibrated interval |
| | learned interpolator | undetermined | no trained model declared |
| assimilate_sla | 4D-Var with a Laplace posterior | infeasible | declared time 116 160 s is over the budget |
| | 4D-Var | wrong answer | gives a best estimate, not a calibrated interval |

One plan is feasible: the flag filter, then local optimal interpolation, at 321 s.
The two readings use different verbs, and a strategy has one verb, so the methods compete across parses, in one ranked list.

The question decides what is allowed.
Asked for a best estimate per cell, plain 4D-Var is admitted, at 960 s.
Asked for a calibrated error, it is a wrong answer, and its pairing with a Laplace posterior answers the question and is too costly here.
"Not possible" and "possible, and too costly here" are different things to tell someone.

The same holds inside one method: optimal interpolation needs a declared covariance to give a best linear estimate, and Gaussian noise as well only when its variance is read as an interval.

The plan's error reads "to be measured".
A matched filter can declare about 10 %; a map cannot, because its error depends on where the tracks fall.

### In the code

| Strategy | GeoStack | Status |
| --- | --- | --- |
| optimal interpolation | gaussx `conditional`, with kernellib `Matern` for the covariance | run |
| optimal interpolation, as an operator | vardax `OptimalInterpolation`, gaussx `linear_gaussian_update` | read |
| nearest observations | kernellib `nearest_neighbors`, which finds neighbours within one set | read |
| local optimal interpolation | not found: there is no neighbour-limited form | searched |
| flag predicate for along-track points | not found: geotoolz decodes quality bands of images only | searched |
| 4D-Var | vardax `StrongFourDVar`, `rollout`, `GridPointObs`, and its minimisers | read |
| Laplace posterior | vardax `LaplaceCovariance`, the default posterior of `StrongFourDVar`; also `EnsembleCovariance` | read |

Two things the code says that the names do not.
There is no hand-written adjoint model in vardax: the gradient comes from automatic differentiation through the rollout, with checkpointing to bound memory.
And the minimiser, "quasi-Newton" in the entry, is BFGS by default.

The method this sentence selects, local optimal interpolation, is the one with no GeoStack code.
With `--backend geostack` the bench assembles it from what exists: a SciPy neighbour search, then kernellib's Matérn covariance and gaussx's Gaussian conditional for each cell, mapped over the cells.
How it compares with the NumPy notation is on the bench's results page.

### Limits

- The truth is a random field at one instant, not an ocean model. It tests the statistics of mapping and nothing about dynamics or time.
- The `assimilate` parse has never been run on the bench, so no vardax code is run.
- After "for each satellite" the measurements of all satellites are treated as one set, and nothing in the parse says so.

## 3. Detecting a plume

> Decide whether one hyperspectral scene holds a methane plume from a point source, with at most one false alarm in a hundred empty scenes.

### The parse

```text
hyperspectral scene
   │  retrieve_column   retrieve   (the clause of the first sentence, unchanged)
   ▼
column enhancement, ppm m
   │  detect_plume      detect
   ▼
yes or no
```

The question is the first with a parameter:

```yaml
question: {kind: boolean, requirement: false_alarm_rate_at_most, params: {rate: 0.01}}
```

The sentence stores the tempting reading, "there is a plume if the flux is above zero", as a rejected parse made of the four clauses of the first sentence.
Two checks reject it.
The flux clause is given a wind that this sentence does not supply, and its answer is a rate with an interval, not a yes or no.
The reason behind both: a mask always marks something, so a flux can be computed from an empty scene.

### What it added to the vocabulary

| New | Entry | Why the existing words did not serve |
| --- | --- | --- |
| a verb | `detect`, a kind of classification | `mask` labels every cell; this labels the scene |
| a noun | `decision`, and `plume_detection` | no noun held one yes or no |
| two principles | `multiple_comparisons`, `detection_limit` | what goes wrong here is not an error of size |
| a step | `empirical_null_quantile` | a limit that comes from simulated noise, not from a formula |

The core lists did not change.

### Selection

| Strategy | What it looks at | Verdict |
| --- | --- | --- |
| peak exceedance test | the largest cell, against a threshold set for the whole scene | admitted |
| connected excess test | the largest group of touching cells above 2 σ, against a size limit from simulated noise | admitted |
| learned scene classifier | a fitted network | undetermined: no trained model declared |

```text
connected excess test
 ├─ threshold_above_background   mask                  cells above median + k σ
 ├─ connected_components         traversal             groups of cells that touch
 └─ empirical_null_quantile      estimate statistics   the size noise alone reaches in 1 scene of 100
```

Both plans are feasible, at 130 s and 136 s, and neither can declare an accuracy: the chance of seeing a source depends on its rate.
The sentence asks for no sensitivity, so selection ranks them by time and picks the peak test.

### In the code

| Strategy | GeoStack | Difference |
| --- | --- | --- |
| peak exceedance test | radtrax `detection_threshold` | a per-pixel threshold; the correction for the number of pixels is left to the caller |
| empirical null quantile | plumax `null_pvalue`, `null_masks` | a p-value, from rotated copies of a mask inside the scene, not from simulated noise |
| connected excess test | not found | the steps exist apart; nothing sets a size limit for a whole scene |
| learned scene classifier | not found | |

### Limits

- The scenes have white noise. Real retrieved fields have clutter that looks like plumes, which is what plumax's vetting is for, and which neither test here would survive.
- The reused clause asks for physical units in every cell, so the band ratio index is rejected, though an index would serve detection.
- The tests run in NumPy only.

## 4. Mapping a methane column

> Map the column-averaged methane over a basin on a regular grid from the soundings of several overpasses, with a calibrated error in every cell.

This sentence was written to test one claim: that the general layer is general.
It asks of methane what the second sentence asks of sea level, so every method it needs should already exist.

### The parse

```text
soundings, 3 overpasses
   │  for each overpass:
   │    select_valid_soundings (select)
   ▼
valid soundings
   │  map_xch4 (map)
   ▼
map with error variance
```

### What it reused, and what it had to bring

| | Count | Which |
| --- | --- | --- |
| General strategies reached | 5 | flag predicate, nearest observations, optimal interpolation and its local form, the learned interpolator |
| Of those, already used by the sea level sentence | 5 | all of them |
| Strategies added or edited | 0 | |
| Entries added | 9 | seven nouns and two clauses, all filed under methane |
| Entries moved | 1 | `regional_grid`, from the ocean's nouns to the nouns the field shares |

Selection gives the same answer as for sea level: one feasible plan, the flag filter then local optimal interpolation, at 15 s.
Dense optimal interpolation is infeasible here too, at 222 656 s for 60 000 soundings.

Two things did need changing, and neither was a strategy:

- **The bindings are a copy.** `map_xch4` binds the same three strategies as `map_sla`, with other nouns and `ppb` for `m`. Nothing lets two clauses share a binding.
- **A noun was in the wrong place.** The grid a map is asked on was filed under the ocean, and the rule that one application may not build on another refused it. It is now shared.

### Limits

- The reuse was chosen to succeed: the same verb, the same question, another unit. It shows the mapping methods are general and says nothing about the retrieval, the mask or the detection tests.
- Real soundings have errors that depend on surface brightness and aerosol, which a random field with white noise does not have.
- The bench runs the sea level backend on this scenario unchanged, in its `kb_geostack` stage.

## 5. Finding heatwaves

> From 40 years of daily maximum temperature on a regional grid, find every heatwave: when it started, how long it lasted, how far it reached and how hot it got.

The first sentence with time in it, from a third application, extremes.
It was chosen to break things: its fields run over time, it loops over groups that the data defines, and its answer is a table.

### The parse

```text
daily temperature, 14 610 days × 10 000 cells
   │  group by day of the year (and cell):
   │    estimate_heat_threshold (estimate statistics)
   │    mark_hot_days (mask)
   ▼
hot days
   │  keep_persistent_heat (select)
   ▼
runs of three days or more
   │  join_into_heatwaves (traversal)
   ▼
labelled heatwaves
   │  group by heatwave:
   │    summarise_heatwave (accumulation)
   ▼
a table, one record per heatwave
```

### What the name hides

"Heatwave" is a name for five steps, and each carries a choice.

| Step | Method | The choice it hides |
| --- | --- | --- |
| threshold | `empirical_quantile` | the quantile (90 %), the window of days, and whether the baseline is the whole record |
| comparison | `exceeds_reference` | where the reference comes from |
| persistence | `minimum_run_length` | the least number of days (3), and whether a short gap ends a run |
| joining | `connected_components` | what "touch" means: in space only, or from one day to the next as well |
| summary | `region_summary` | which numbers, and their units |

### What it changed in the grammar

| Change | Why the sentence needed it |
| --- | --- |
| A contract's dims may be symbols, filled by the binding | every strategy was written for `[cell]` or `[obs]`; an element here is a cell on a day |
| A binding may lift a strategy over dims its contract does not mention | a run of days is found in each cell alone |
| `group by`, a fifth connective, with `grouped` in the binding | "for each day of the year" and "for each heatwave" loop over groups the data defines, not over a count the sentence gives |
| Three general nouns: a field over time, labels over time, labels along time | no noun had time in it |
| A table as a compound of columns | the answer is one record per heatwave, and its fields have different units |

### What it reused, and what it had to bring

| | Count | Which |
| --- | --- | --- |
| General strategies reached | 5 | the five above |
| Of those, already there | 1 | `connected_components`, a step of the plume mask and of one detection test |
| Edited | 1 | the same: its dims became a symbol, and it gained an answer of its own, having only ever been a step |
| Added, general | 4 strategies, 3 nouns | none knows what a heatwave, a temperature or a calendar is |
| Added, extremes | 11 nouns, 5 clauses, 1 sentence | four of the nouns are the columns of the table |

Two of the new general words are now offered to older clauses and found unbound there: `exceeds_reference` to the plume mask, and `minimum_run_length` wherever something is selected.
No earlier sentence selects a different plan.

### Selection

One plan is feasible, and it is the only one: every clause has one method that fits.

| Clause | Repeats | Time |
| --- | --- | --- |
| estimate the threshold | 366 days of the year, in each of 10 000 cells | 91 s |
| mark the hot days | 366 days of the year, in each of 10 000 cells | under 1 s |
| keep persistent heat | in each of 10 000 cells | under 1 s |
| join into heatwaves | once | 1 s |
| summarise | 500 heatwaves | under 1 s |

The whole plan is 93 s against a budget of an hour, all on illustrative costs.
Its accuracy is left to be measured: how well a 90 % quantile is known from one group's days depends on the data.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| quantile | pyrox-xtreme `quantile_threshold` | read | over all of time in each cell; no grouping by day of the year |
| run length | pyrox-xtreme `decluster_runs` | read | finds runs and reduces each to one value; no minimum length, and a gap setting the entry does not have |
| joining | geotoolz `label_components` | read | a two-dimensional mask only, so it cannot join one day to the next |
| summary | geotoolz `RegionProps` | read | a two-dimensional label map; no start and no duration |
| comparison | none | searched, not found | pyrox-xtreme compares inside its block statistics and returns no marked field |

No link is run.

### Limits

- Nothing has computed a heatwave: the sentence is checked for its joins, its dims and its selection only.
- The table's first three columns are counts of steps and cells. Turning them into days and square kilometres is a conversion no clause does yet.
- The two comparisons inside the first group write their answer back to each day; the binding shows that by its dims and nothing names it.

## 6. Estimating a return period

> From 40 years of daily maximum temperature averaged over a region, say how often a given temperature is reached, at the start of the record and now, with an interval.

The second sentence from extremes.
The heatwave sentence had one method for each clause; this one was written to give selection something to decide.

### The parses

Two readings are accepted, and they are the two classical ways into extreme values.

```text
reading A, "block maxima"          reading B, "peaks over threshold"

daily temperature, 40 years        daily temperature, 40 years
   │ group by year:                    │ set_high_threshold
   │   take_annual_maximum             │ mark_exceedances
   ▼                                   │ keep_cluster_peaks
40 annual maxima                       ▼
   │ fit_annual_maxima              about 150 peaks
   ▼                                   │ fit_threshold_excesses
fitted distribution                    ▼
   │ read_block_return_period       fitted rate and excess
   ▼                                   │ read_exceedance_return_period
return period, then and now            ▼
                                    return period, then and now
```

### Selection

The fitting clause has four methods, and what the sentence declares about its data rules out three.

| Method | Verdict | Why |
| --- | --- | --- |
| posterior sampling | admitted | |
| maximum likelihood | wrong answer | its interval is a large-sample formula, and the sentence declares 40 values for four parameters |
| bootstrap | wrong answer | it draws years at random as if they were interchangeable, and the sentence declares a trend |
| L-moments | wrong answer | it gives a best estimate and no interval |

Change what is declared and the answer changes: with a long record, maximum likelihood is admitted and is faster; without a trend, the bootstrap is admitted.
Each reading is left with one feasible plan, both well under a second on illustrative costs.

**The interval comes from the draws.**
A fit is kept as draws of its parameters, not as a mean and a covariance.
The return period method reads one set of parameters and gives one number; the last clause applies it to every draw, which gives one return period per draw, and that is the interval.
No error formula is assumed, so the large-sample reasoning that ruled out maximum likelihood is not let back in one clause later.
Nothing ranks the two readings but time, which says nothing here: the choice between them rests on how many peaks a threshold leaves and how well each family holds, and neither is a cost the entries state.

### What it reused, and what it had to bring

| | Count | Which |
| --- | --- | --- |
| General strategies reached | 13 | |
| Already there, from another application | 2 | the downhill update and the error from the curvature, both steps of the ocean's assimilation |
| Already there, from the heatwave sentence | 2 | the quantile and the comparison, used here with no grouping |
| Edited | 2 | the two assimilation steps: their dims became a symbol |
| Added, general | 10 strategies, 3 nouns, 2 verbs, 2 principles, 2 properties | none knows what a heatwave is |
| Added, extremes | 16 nouns, 8 clauses, 1 sentence | |

`group by` served a second time, for "each year".
The grouping the heatwave sentence had to invent was not edited.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| annual maximum | pyrox-xtreme `temporal_block_maxima` | read | grouping and maximum in one call |
| declustering | pyrox-xtreme `decluster_runs` | read | returns an array as long as its input, with each peak at the end of its run |
| log-likelihood | pyrox-xtreme `gev_log_prob`, `gpd_log_prob`, `ipp_log_prob` | read | one family each, per value; the sum and the sign are the caller's |
| maximum likelihood | pyrox `EnsembleMAP` | read | several optimisations from different starts; whether it returns a covariance was not checked |
| posterior sampling | pyrox-xtreme's two NumPyro distributions | read | the model and the sampler are the caller's |
| return period, block maxima | pyrox-xtreme `nonstationary_return_period` | read | one effective period over a run of years, not one at each time asked |
| return period, peaks | pyrox-xtreme `gpd_return_level`, `hpp_return_period` | read | the two halves exist apart; nothing joins them or moves the rate with time |
| bootstrap, resampling, L-moments | none | searched, not found | |

The return-period functions are pure JAX, so applying them to every draw is a `vmap`.

So the stack has every ingredient of both readings and no recipe for either: nothing fits a distribution with a trend.

### Limits

- Nothing has fitted anything: the sentence is checked for its joins, its dims and its selection only.
- Maximum likelihood also returns draws, taken from the Gaussian its curvature gives. Its large-sample assumption is then inside the draws, and only its precondition says so.
- "A large enough sample" is a yes or no the sentence declares. It is really a number that depends on the family and on how far into the tail the level sits.
- The two readings tie.

## 7. Ranking facilities

> Rank the facilities of a basin by how far the methane detected over them in a year is above what they reported.

The first sentence with no field in it.
Its nouns are records: detected plumes, and a register of facilities.
It is filed under methane, because its plumes are what the flux sentence produces.

### The parse

```text
plumes detected in a year          facility register
   │  attribute_plumes (matching)  ◄──┘
   ▼
plumes, each with a facility
   │  group by facility:
   │    average_detected_rate (accumulation)
   ▼
average rate per facility, kg/h
   │  convert_rate_to_annual (convert units)
   ▼
yearly amount per facility, t/yr
   │  compute_excess_over_reported (combine)
   ▼
excess over reported
   │  rank_facilities (ordering)
   ▼
facilities in order
```

### What it used for the first time

| | |
| --- | --- |
| Two core verbs | matching and ordering had no clause until now; of the eleven, only flow and simulation are still unused |
| A question kind | an ordered list |
| A table as columns | `facility_register` is a compound of `facility_locations` in m and `reported_emissions` in t/yr, sharing the dim `[facility]` |
| A group key that is a column | the average groups the plumes by `attributed_plumes.facility` |

### Selection

The matching clause has three methods, and the basin decides.

| Method | Verdict | Why |
| --- | --- | --- |
| upwind weighted match | admitted | the wind direction is given |
| nearest neighbour | wrong answer | the sentence declares a dense basin, where the closest facility is not the likely one |
| containment join | wrong answer | no facility outlines are given, only points |

Declare the facilities well separated, and the nearest neighbour is admitted and faster.
Take the wind direction away, and nothing can attribute: no plan is feasible.

### What it reused, and what it had to bring

| | Count | Which |
| --- | --- | --- |
| General strategies reached | 7 | |
| Already there | 2 | the unit conversion of the flux sentence, and the neighbour search that is a step of local interpolation |
| Edited | 1 | the unit conversion: its dims became a symbol, so an element can be a facility |
| Added, general | 7 strategies, 1 verb, 2 properties | three ways to match, an average, a difference, a sort and a top-k |
| Added, methane | 13 nouns, 5 clauses, 1 sentence | |

`group by` served a third time with no edit, apart from letting its key be one part of a compound noun.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| nearest neighbour | kernellib `nearest_neighbors`, `radius_neighbors` | read | neighbours within one set, to build a graph; no pairing of two sets |
| sort, top-k | pipekit `SortBy`, `Take` | read | on lists of items, returning the items; top-k is a full sort |
| average per group | pipekit `GroupBy`, `Reduce` | read | the grouping and a general fold; the mean is the caller's |
| upwind match, containment join | none | searched, not found | nothing in the stack pairs a plume with a source |

Attribution, pairing what was detected with who emitted it, has no code in the stack.

### Limits

- The ranking is only as fair as the sampling. A facility looked at more often has more plumes, and one that emits below the detection limit has none. Both facts are in the residue, and the average's entry says so only in words.
- "Emits all year at the average rate of the days it was seen" is a setting of the unit conversion, and it is the largest assumption in the chain.
- No uncertainty is carried: the answer is an order with no statement of how sure it is.
- Nothing computes.

## 8 to 11. Four sentences from the seeds

The courses seeded 104 methods that no sentence used (see [Seeds from the courses](#design-knowledge-base-seeds)).
These four sentences are the first to bind some of them: eight seeds lost their mark, and each kept the courses that teach it.
They are short on purpose.
Each is a question that is asked every week, and each was written to find out what a seed's contract was missing once a noun had to fill it.

### 8. Finding a change in an emission rate

> From two years of emission rates estimated at one facility, one per overpass, say at which overpass its emission rate rose above what was usual in the year before.

```text
rates of the year before, kg/h
   │  estimate_baseline_flux (accumulation)
   ▼
usual rate and its variance
   │  detect_flux_change (detect)  ◄── rates of the two years
   ▼
alarm at each overpass
```

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| baseline | median and scaled median deviation | admitted | a few very large releases in the reference year cannot move it |
| baseline | running statistics (mean and variance) | wrong answer | it needs a sample with no outliers, and the sentence declares there are some |
| baseline | quantile, mean and covariance, periodogram | wrong answer | each gives another statistic than a usual level with its spread |
| change | summed excess (CUSUM) | admitted | |
| change | the three plume tests | wrong answer | they decide about one scene, at a stated false alarm rate, and not about a series |

A property, `free_of_outliers`, decides the baseline.
A facility that vents now and then has a few rates in its reference year that are many times the rest; a mean and a variance would be set by those few, and a later change would hide under them.
Declared true, both baselines are admitted and the mean comes first, at 3 n operations against 40 n.

Running statistics was seeded under the core verb `accumulation`, which says how it works and not what it is asked for.
Its verb is now `estimate_statistics`, the verb of the clause.

What the seed was missing: the detector's contract read a series and nothing else, with the reference level as a hidden setting.
It now reads the mean and the variance the first clause writes, and counts its slack and its limit in reference standard deviations.
With half a standard deviation of slack and a limit of five, rates that were independent and Gaussian would raise about one false alarm in 900 overpasses.

### 9. Finding the dominant tides

> From a year of readings of a tide gauge, with gaps of up to several days, name the five frequencies at which the sea level varies most.

The sentence has two readings.
The first takes a spectrum, so any frequency can come out, and it has to fill the gaps first:

```text
readings, with their times
   │  fill_gauge_gaps (estimation)  ◄── every hour of the year
   ▼
hourly sea level, m
   │  estimate_sea_level_spectrum (estimate statistics)
   ▼
variance per frequency, m²
   │  rank_tide_frequencies (ordering)
   ▼
five frequencies, strongest first
```

The second fits the tides whose frequencies are known, so only a listed tide can come out, and it uses the readings as they are:

```text
readings, with their times
   │  fit_tidal_harmonics (estimation)  ◄── basis: a cosine and a sine per listed tide
   ▼
weights, m, two per tide
   │  combine_harmonic_pairs (accumulation)  ◄── which tide each column belongs to
   ▼
amplitude of each listed tide, m
   │  rank_tides (ordering)
   ▼
five tides, strongest first
```

The gaps decide between them.
A new property, `well_sampled`, says that no gap between two samples is longer than the shortest variation asked about, and linear interpolation now needs it: a straight line across a gap of days holds no tide at all.

| The sentence declares | Fill, spectrum, rank | Fit listed tides, rank |
| --- | --- | --- |
| gaps of days (`well_sampled: false`, as stored) | no plan: linear interpolation gives the wrong answer | feasible, and the one plan |
| short gaps only (`true`) | feasible, and first, being faster | feasible |
| nothing (`unknown`) | no plan: undetermined | feasible, and the one plan |

With short gaps both readings are feasible and neither declares an error, so the count of operations alone puts the spectrum first.
That is the gap "Ranking feasible plans" of the design: the fit is what tide analysts use, and nothing here can say why.

The second reading added no strategy.
Least squares is the fit of the trend sentence below, with a sample that is a reading and not a month.
Group by and aggregate is the monthly mean of the same sentence, with another reduction: the root of the sum of squares of a tide's two weights is its amplitude.
The reduction became a setting of the method, which before said only "a reduction such as a sum".

The cubic spline has the contract of the straight line and is not judged at all: it is still a seed, and selection does not see a seed.

The setting that matters is the segment length of the periodogram.
The two main semidiurnal tides have periods of 12.42 h and 12.00 h and beat every 14.8 days, so a segment shorter than that shows them as one.
The binding sets segments of 30 days, which leaves 23 half-overlapping segments in a year.

### 10. Estimating a sea level trend

> From 30 years of hourly sea level at a tide gauge, say how fast the sea has been rising there, in metres per year, and how sure that is.

```text
hourly sea level, m
   │  average_sea_level_by_month (accumulation)  ◄── month of each hour
   ▼
monthly means, m
   │  fit_sea_level_trend (estimation)  ◄── basis: constant, time, yearly cycle
   ▼
weights, and draws of them; the weight of the time column is the rise per year
```

The sentence supplies the basis of the fit as a noun: a constant, the time in years from the middle of the record, and a cosine and a sine of the time of year.
The time is counted as a plain number of years, so that every column of the basis is a number and the weights are in metres.
That is a workaround: a contract has one unit for all the features, and a fit whose columns have different units cannot be written.

The sentence asks how sure the rate is, and two methods can say.
Least squares has a textbook error for its weights, which counts every month as new information.
The block bootstrap is a loop around the same fit: it draws the misfits again in runs of 24 neighbouring months, adds them back to the fitted values, and fits again, 1,000 times.

A new property, `independent_errors`, decides between them.
A warm year raises the sea level for months, so the sentence declares it false.

| The sentence declares | Least squares | Block bootstrap |
| --- | --- | --- |
| misfits alike from month to month (`false`, as stored) | wrong answer: its interval would be too narrow | admitted, the one plan |
| independent misfits (`true`) | admitted, and first | admitted, 1,000 times the cost of the fit |

The bootstrap is a named method with two steps, least squares and resampling with replacement, as the bootstrap of the return period sentence is a loop around a likelihood fit.
The stack has no block bootstrap; the search is recorded.

What it hides is the length of a run.
It has to be longer than the misfits remember and much shorter than the record, and nothing in the entries checks either.

### 11. Finding the scenes over a site

> From a catalogue of two million scenes, kept as files written in order of time, list the ones that were taken in one month and whose box meets a small box around one site, newest first.

```text
catalogue: time and box of each scene
   │  keep_scenes_in_month (select)
   ▼
catalogue, the month's rows
   │  keep_scenes_over_site (matching)  ◄── box around the site
   ▼
catalogue, the rows whose box meets it
   │  order_scenes_newest_first (ordering)
   ▼
scenes, newest first
```

This is the first sentence of a fourth application, `catalogue`: it is asked of the table that describes the data, and no pixel is read.
A clause that keeps rows gives the catalogue back with fewer rows, as the selection of altimeter tracks does.

Its methods live at rest, and their costs say what that means.
Two of them can keep the month, and a property, `indexed_on_key`, decides between them.

| The sentence declares | Scan of an index | Scan of the pieces left after pruning |
| --- | --- | --- |
| files with no index (`false`, as stored) | wrong answer: there is no index to scan | admitted: the bounds of 200 pieces, then the 30,000 rows of the three that meet the month |
| a database with an index on time (`true`) | admitted, and first: 20 + 2 H operations for the H = 28,000 rows returned | admitted |

In neither case do the two million rows of the table enter the cost.
The pruned scan is a named method whose first step is `range_pruning`, which was a seed and is now used.
What it hides is the order the files were written in: written in any other order than time, every piece spans every month and all of them are read.
The box search needed one more input than its seed had: the box that is asked about.

"Over the site" is weaker in the entries than in speech.
A box that meets the site's box may hold a footprint that misses the site, and the exact test is an alternative the sentence lists and does not run.

### What they reused, and what they had to bring

| | Count | Which |
| --- | --- | --- |
| Seeds bound | 9 | running statistics, summed excess, linear interpolation, periodogram, group by and aggregate, ordinary least squares, index range scan, R-tree search, range pruning (as a step) |
| Contracts edited on binding | 4 | the detector reads a mean and a variance; the box search reads a query box; the fit's sample dim became a symbol; interpolation's coordinate is no longer called a length |
| Edited on second use | 2 | group by and aggregate names its reduction as a setting; linear interpolation needs the samples to be close enough |
| Older strategies reused | 2 | the sort and the top-k of the ranking sentence |
| Added, domain | 32 nouns, 13 clauses, 4 sentences | 6 nouns and 2 clauses of methane, 18 and 8 of the ocean, 8 and 3 of the catalogue |
| Added, core | 4 properties | `well_sampled`, `independent_errors`, `free_of_outliers`, `indexed_on_key` |
| Added, general | 1 verb, 3 strategies | `regress`; the block bootstrap of the misfits of a fit, the median with its scaled deviation, the pruned scan |
| Added to the tool | 1 rule | a power after a unit symbol applies to the whole unit: the variance of a rate in kg/h is in (kg h-1)2 |

Half of the seeds that were bound needed their contract changed.
A contract written from a textbook says what the method computes, and leaves out what it has to be told.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| running statistics | radtrax `WelfordAccumulator`, `streaming_background` | read | a mean vector and a covariance matrix, not a scalar mean and variance |
| linear interpolation | functax `Linear` | read | a scheme for a regular grid, not a function of positions and queries |
| periodogram | xrtoolz `power_spectrum`, `cross_spectrum` | read | the first is one periodogram of the whole record; the second averages segments, and is written for two series |
| group by and aggregate | pipekit `GroupBy` | read | it returns the groups; the reduction is a second operator |
| ordinary least squares | functax `least_squares` | read | it has a ridge term, zero by default |
| median and scaled deviation | radtrax `estimate_mean`, `_huber_mean` | read | per band of a cube; the scaled deviation only starts a Huber mean, and no variance is returned |
| summed excess, index range scan, R-tree search, pruned scan, block bootstrap | none | searched, not found | nothing in the stack finds a change in a series, searches an index or resamples in blocks; geocatalog writes a catalogue in partitions so that a reader can prune |

None of the four chains has been run: no bench scenario exists for them, and every accuracy is "to be measured".

### Limits

- Each of the four sentences now has one clause where two methods compete and a declared property decides. The other clauses still have one admitted method each: the detector of a change, the spectrum, the box search.
- Every one of the four properties is declared by hand. Nothing looks at the reference year for outliers, at the misfits for memory, or at the gaps in a record.
- The fit of the tides takes its list of eight tides and their frequencies from the sentence, inside the basis. Nothing checks that a year of readings can tell the listed tides apart.
- A method whose verb is a core verb is judged for every clause of that core. Least squares and linear interpolation were seeded under `estimation` and turned up as rivals for a spectrum and a quantile. They now have narrower verbs (`regress`, which is new, and `map`, of which "interpolate" was already an alias), so a fit is judged only where a fit is asked for. Thirteen seeds still carry `estimation`, and each will need the same on binding.
- The change in an emission rate treats an overpass with no plume as no reading at all. It may be a rate under the detection limit, which is information the chain throws away.
- A table that is filtered keeps its dim's name, so nothing in the entries says that the rows after a clause are fewer than before it.

## 12 to 24. A batch from the applications

These thirteen came from the applications rather than from the courses: three or four questions each from MARS methane, ocean mapping and data assimilation, extreme events, and the labelling and review apps of geoapps.
Each was taken from a paper, so its method has a citation before any entry was written.
Two applications are new, `floods` and `geoapps`, each with its own folder under `domain/geoscience/`.
Every clause below has at least two methods that compete, and in each a declared property or the answer asked for decides; changing that one declaration changes the plan, and a test does exactly that.

### 12. Estimating a detection probability

> From a year of overpasses of sources whose rates are known, each with the wind and whether a plume was detected, give the probability of detecting a plume as a function of source rate over wind speed.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| scale | ratio, element by element | admitted | the detection depends on the rate and the wind only through their ratio |
| scale | difference, element by element | wrong answer | a difference, not a ratio |
| fit | logistic regression | admitted | |
| fit | share detected per bin | wrong answer | each bin needs enough overpasses, and the sentence declares the year is not `well_sampled` |
| fit | least squares, block bootstrap of a fit | wrong answer | a line through yes and no is not a probability |

From [Conrad, Tyner and Johnson (2023)](https://doi.org/10.1016/j.rse.2023.113499).
The principle it added is `dimensionless_scaling`: one curve on the ratio, in place of one curve per wind speed.

### 13. Estimating annual emissions from overpasses

> From a year of overpasses of one facility, some with a plume and its rate and some with none, estimate the facility's mean emission rate over the year with an interval, allowing for plumes the satellite missed.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| estimate | thinned marked point process | admitted | the detection curve of sentence 12 is given (`detection_probability_known`) |
| estimate | share of overpasses seen times the mean rate seen | wrong answer | one number, and an overpass with no plume counts as a zero |
| estimate | the other statistics of a sample | wrong answer | each gives another statistic than an interval on a total |

The first sentence whose given noun is another sentence's answer: the curve that sentence 12 fits.
Undeclared, the curve leaves the point process undetermined.
The persistence-weighted mean is [Cusworth et al. (2022)](https://doi.org/10.1073/pnas.2202338119)'s; the point process is in plumax's population package, and its Poisson process in pyrox's extremes subpackage.
Two principles came with it, `intermittency` and `detection_bias`.

### 14. Grouping detections into sources

> From a month of plume detections over a basin by several satellites, group them into sources, one per emitting location, and within a day of the last overpass list the sources not already on the watchlist.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| cluster | density clustering | admitted | it needs no number of sources, and leaves a lone detection alone |
| locate, per source | sample mean of the origins | admitted | |
| flag | anti-join within a radius | admitted | |
| flag | quality flag, run length | wrong answer | they keep what passes a test of its own values |

The verb `cluster` is new, and density clustering ([Ester et al. 1996](https://dl.acm.org/doi/10.5555/3001460.3001507)) left the seeds when this sentence bound it; k-means, still a seed, moved to the same verb.
The radius of the clustering and of the anti-join is one number, which `localisation_error` says has to cover the coarsest instrument's placing error.
"Within a day" is the first use of the criterion `latency`, stated on the anti-join; selection does not budget it yet.

### 15. Inverting a basin's emissions

> From a month of TROPOMI-like soundings over a basin and a prior inventory, estimate the emissions of each 25 km cell with its posterior error, and say how many independent pieces of information the soundings gave.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| select | quality flag | admitted | the column map's clause, used as it is |
| Jacobian | one transport run per cell | admitted | a forward model is declared available |
| invert | analytical Bayesian inversion | admitted | linear, with a prior covariance declared |
| invert | the plume flux methods | wrong answer | each gives one rate with an interval, not a value per cell |

From [Jacob et al. (2016)](https://doi.org/10.5194/acp-16-14371-2016) and the analytical inversion of [Varon et al. (2022)](https://doi.org/10.5194/gmd-15-5787-2022).
The Jacobian is 1000 transport runs, about 1000 s on the workstation, against 61 s for the inversion itself; the averaging kernel is part of the answer, and its trace is the number of independent pieces of information (`information_content`).
Declared not linear, the inversion is ruled out and nothing else answers.

### 16. Deriving geostrophic currents

> From a daily map of sea level anomaly on a regular grid, compute the surface geostrophic currents and their errors, except within a few degrees of the equator.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| balance | f-plane geostrophy | admitted | the cells are declared `away_from_equator` |
| balance | blended β-plane geostrophy | admitted | slower: a second derivative, and a blend near the equator |
| balance | centred difference alone | wrong answer | a derivative, without the balance or its error |

Its input is the map that sentence 2 writes.
Both forms of geostrophy are named methods whose step is the centred difference, under the new verb `differentiate`; the difference left the seeds.
Declared near the equator, only the blended form ([Lagerloef et al. 1999](https://doi.org/10.1029/1999JC900197)) is admitted: `dynamical_balance` says a balance fails where its leading term vanishes.

### 17. Tracking ocean eddies

> From a year of daily sea level anomaly maps, find every mesoscale eddy: when it was first seen, how long it lived, how large it grew and its peak anomaly, whose sign is its polarity.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| mark | above a reference, both signs | admitted | |
| label each day | connected components | admitted | |
| link | overlap with the day before | admitted | daily maps are declared `well_sampled`: an eddy overlaps itself from one day to the next |
| link | nearest centroid within a radius | admitted | slower; the only one left when the frames are too far apart |
| summarise, per eddy | region summary | admitted | |

The mark, the labelling and the summary are the heatwave sentence's general steps, used by another application; the link is the new verb `track`.
The heatwave sentence joined its days into one labelling of space and time; this one labels each day and links them, which is what [Chelton, Schlax and Samelson (2011)](https://doi.org/10.1016/j.pocean.2011.01.002) do, and what `identity_through_time` explains.

### 18. Filling cloud gaps

> Fill the cloud gaps in a month of daily sea surface temperature images of a coastal sea, and say how large the error is where clouds were.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| fill | EOF reconstruction (DINEOF) | admitted | |
| error | hold out values in the shapes of real clouds | admitted | |
| error | hold out values at random | wrong answer | the sentence declares the gaps not `missing_at_random` |

From [Beckers and Rixen (2003)](https://doi.org/10.1175/1520-0426(2003)020%3C1839:ECADFF%3E2.0.CO;2).
The reconstruction's step is the singular value decomposition, which left the seeds.
`missing_not_at_random` is the principle behind the verdict: clouds come with the weather under them, so scattered held-out pixels with clear neighbours give an error far too small.

### 19. Forecasting sea level

> Forecast the sea level anomaly map ten days ahead from the maps of the last month, and say whether such forecasts, made from each day of the past year, beat persisting the latest map.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| forecast | linear inverse model | admitted | |
| score | squared-error skill against persistence | admitted | |
| score | difference, ratio | wrong answer | not a decision |

The first sentence to use the verb `forecast`.
Persistence is a step of the score and offers no answer of its own: it is the forecast that costs nothing, against which [Murphy (1988)](https://doi.org/10.1175/1520-0493(1988)116%3C2417:SSBOTM%3E2.0.CO;2) scores the rest (`reference_forecast`).

### 20. Attributing a heatwave to warming

> From 70 years of a region's hottest day each year and the global mean temperature, say how much more likely last summer's hottest day has become than in a climate 1.2 °C cooler, with an interval.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| fit | posterior sampling | admitted | |
| fit | maximum likelihood | wrong answer | 70 maxima for four parameters are not `asymptotic_regime` |
| fit | bootstrap | wrong answer | the record warms, so the years are not interchangeable |
| fit | L-moments | wrong answer | no interval |
| ratio | probability ratio, on every draw | admitted | |

The return-period sentence's fit, with global warming as the covariate in place of time; the same three methods are ruled out for the same reasons.
The protocol is [Philip et al. (2020)](https://doi.org/10.5194/ascmo-6-177-2020)'s, of which this is the observational step only; `counterfactual` says the answer rests on a model of a climate never observed.

### 21. Mapping a flood

> From a SAR scene taken after a flood and one taken before, map the newly flooded area, and say how sure each cell is.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| difference | difference, element by element | admitted | |
| classify | two Gaussians fitted on tiles that hold both classes | admitted | |
| classify | two Gaussians fitted on the whole scene | wrong answer | a flood over a few per cent of the scene leaves no second peak (`bimodal_histogram` false) |
| classify | threshold mask, learned segmentation | wrong answer | a label, not a probability |

From [Martinis, Twele and Voigt (2009)](https://doi.org/10.5194/nhess-9-303-2009), and the first sentence of the `floods` application and of a radar sensor.
The principle is `bimodality`: a threshold separates two classes only where both are present.

### 22. Comparing two detectors

> From two detectors' decisions on the same labelled scenes, say whether the new one is right more often than the old one, with at most a 5 % chance of saying so wrongly.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| compare | McNemar's test | admitted | |
| compare | two-proportion test | wrong answer | it needs independent samples, and the two are scored on the same scenes (`paired_samples`) |
| compare | the plume tests, summed excess | wrong answer | each decides about one scene or one series |

[Dietterich (1998)](https://doi.org/10.1162/089976698300017197) found McNemar's test the only one with an acceptable type I error when each method can be run once; `paired_comparison` says why.

### 23. Measuring labeller agreement

> From two labellers' plume masks on the same two hundred scenes, say how far they agree beyond chance, with an interval.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| agreement | Cohen's kappa, scenes resampled | admitted | |
| agreement | share of pixels labelled alike | wrong answer | background covers most of every scene, so chance agreement is not negligible |

From [Cohen (1960)](https://doi.org/10.1177/001316446002000104); the principle is `chance_agreement`.

### 24. Choosing scenes to label

> From ten thousand unlabelled scenes and the detector's score on each, pick the two hundred whose labels would most improve the detector, within a day of one labeller's time.

| Clause | Method | Verdict | Why |
| --- | --- | --- | --- |
| pick | least confident first | admitted | |
| pick | quality flag, run length, the other selections | wrong answer | they keep what passes a test, not what teaches most |

From the survey of [Settles (2009)](https://minds.wisc.edu/handle/1793/60660).
The first cost in the criterion `human_effort`: two hundred scenes at 2.4 minutes each are eight hours.
`sampling_bias` is why the labelled set no longer says how often plumes occur.

### What they reused, and what they had to bring

| | Count | Which |
| --- | --- | --- |
| Seeds bound | 3 | density clustering, the centred difference (as a step of geostrophy), the singular value decomposition (as a step of the EOF reconstruction and the linear inverse model) |
| Seeds moved to a new verb | 2 | k-means to `cluster`, the spectral derivative to `differentiate` |
| Contracts edited on binding | 1 | density clustering reads coordinates, not features |
| Older strategies reused | 13, with their steps | the heatwave's mark, labelling and summary for the eddies; the return period's three fits and their steps for the attribution; the quality flag for the inversion; the sample mean for the sources; the difference for the flood |
| Added, domain | 61 nouns, 24 clauses, 13 sentences | methane 21, 8 and 4; ocean 21, 9 and 4; extremes 4, 2 and 1; floods 5, 2 and 1; geoapps 10, 3 and 3 |
| Added, core | 2 criteria, 6 properties | `latency`, `human_effort`; `away_from_equator`, `missing_at_random`, `bimodal_histogram`, `detection_probability_known`, `paired_samples`, `chance_agreement_negligible` |
| Added, general | 3 verbs, 14 principles, 26 strategies | `cluster`, `differentiate`, `track`; one or two principles per sentence (above) |

No new question kind was needed: the eleven there already were cover all thirteen.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| logistic regression | plumax `LogisticPOD`, `LogLogisticPOD` | read | a family of detection models sampled with NumPyro, not fitted by maximum likelihood |
| ratio, element by element | plumax `log_flux_wind_ratio` | read | the logarithm of the ratio |
| thinned marked point process | plumax `tmtpp_iw_model`, `total_emission` | read | more than the entry: per-event evidence, a registry of intensities, a union of instruments |
| f-plane geostrophy | xrops `geostrophic_velocities` | read | no error carried; nothing stops it at the equator |
| EOF reconstruction | xrops `eof`, `eof_reconstruct` | read | the steps of DINEOF without its loop |
| probability ratio | pyrox-xtreme `nonstationary_return_period` | read | return periods at given covariates; the ratio is the inverse ratio of two |
| analytical inversion | radtrax `gauss_newton_posterior`, `averaging_kernel`, `degrees_of_freedom_for_signal` | read | a per-scene 3D-Var retrieval with a lazy Hessian; the averaging kernel and its trace are the same quantities |
| skill score | xrops `rmse_skill_scores` | read | RMSE against the truth, with no reference forecast |
| mixture over the whole scene | geoops `otsu_threshold`, `PixelwiseGMM` | read | one cut with no probability, or a mixture on every pixel |
| the other 17 | none | searched, not found | nothing in the stack tracks features, anti-joins within a radius, holds out values to score a gap fill, compares two classifiers or raters, fits a linear inverse model, or chooses what to label |

### Limits

- Selection budgets only time, memory and accuracy. `latency` and `human_effort` are stated on strategies and in two sentences' budgets, and nothing compares them yet.
- Every accuracy of the batch is "to be measured": no bench scenario exists for any of the thirteen.
- Strategies whose verb is a core verb are judged for every clause of that core: the singular value decomposition, bound as a step, now shows as a wrong answer beside the methane flux's unit conversion and the return period's summary.
- The persistence mean, the binned detection share and the random holdout are in the knowledge base to be ruled out. They are what is often done, and the knowledge base says why not here.
- The attribution sentence is the observational step of the protocol only; the climate models it also asks for are in the residue.

## 25 to 39. Sentences from the courses' tables of contents

The first eleven sentences were written from the design, and the next thirteen from the applications' papers.
These fifteen were taken from the chapters of the algorithms, data structures, databases, orchestration and geospatial courses: for a chapter, the operation a monitoring system or an archive runs every day that the chapter teaches.
Each binds at least one method the course seeded, eighteen in all, and each keeps the course and chapter that teach it.
Where these sentences differ from the rest is in what decides: a method's answer type, the platform's memory, or one declared property, rarely a declared error.

| # | Sentence | From | Plan | What decides |
| --- | --- | --- | --- | --- |
| 25 | Give each plume detection the wind valid at or before its time, no older than an hour | databases ch. 4, algorithms ch. 10 | as-of join | exact-key joins (hash, sort-merge) give nothing, since no two times are equal |
| 26 | For each of 60 000 soundings, list the facilities within 5 km | algorithms ch. 5, data structures ch. 15 | ball tree, radius query | a fixed grid of cells needs points `evenly_spread`, and facilities crowd; declared even, the grid is cheaper and wins |
| 27 | List every node upstream of a leak on the pipeline network, nearest first by segments | algorithms ch. 7 | breadth-first search | depth-first search lists in the order it discovers, not by hops |
| 28 | Group the facilities of a basin into the networks pipelines join | data structures ch. 16 | union-find | the only method that answers with one group per joined set |
| 29 | Assign tomorrow's 8 overpass slots to 40 sites so the expected detections are most | algorithms ch. 7 and 16 | cheapest flow | maximum flow (still a seed) gives a throughput, not a plan |
| 30 | Count the distinct sources in twenty billion detections, within 2 % | algorithms ch. 23 | count-distinct sketch | an exact hash set needs 480 GB on a 16 GB workstation; the sketch's 2 % meets the tolerance |
| 31 | Give the variance of a plume's flux from the wind's error, when the effective wind is a logarithm of the wind | algorithms ch. 22, numerical methods ch. 29 | Monte Carlo propagation | the slope at the mean needs `linear_regime`, and the logarithm bends |
| 32 | For each detection, list the maintenance events whose window contains its time | data structures ch. 13, databases ch. 8 | interval tree | the as-of join of sentence 25 gives the latest event before, not the one that holds the moment |
| 33 | Keep one row per delivered detection, the one issued last | databases ch. 19 | deduplicate by key | the other selections keep what passes a test of its own values |
| 34 | Give the mean of a decade of soundings, a hundred billion values in a hundred thousand files | orchestration ch. 9 | map and reduce | the plain mean holds every value: 800 GB |
| 35 | Give each day the mean of the 31 days around it, at a Mediterranean buoy | algorithms ch. 12, databases ch. 13 | running totals | both admitted; one pass of running totals (3 n) beats reading each window again (31 n) |
| 36 | Give each day the highest maximum of the 7 days ending on it, at a Spanish station | databases ch. 13 | window aggregate | running totals need an `invertible_reduction`, and a maximum cannot be undone |
| 37 | Say which of five million offered scenes are certainly not among two billion archived | data structures ch. 12 | Bloom filter | an exact set needs 48 GB; the filter's false positives are allowed and its false negatives impossible |
| 38 | When the wind product changes, list the pipeline's steps to rerun, each after what it reads | orchestration ch. 12 and 13 | incremental recompute, then topological sort | the two clauses each have one method; the other walks and sorts answer another order |
| 39 | Give one cycle's along-track sea surface heights above the geoid, not the ellipsoid | geospatial ch. 2 | geoid correction | a scale by a constant changes units, and this is a subtraction of another field |

Sentences 35 and 36 are the same clause shape with one property changed: a sum can be undone by a subtraction, a maximum cannot, and the faster method follows.
Sentences 30, 34 and 37 are the first where the platform decides: the method that is right on a larger machine is ruled out by its memory here.
Two verbs were narrowed on binding, as the seeds' limits below foresaw: union-find moved to `cluster`, and the two ways of carrying an error, with the sampler they share, to a new `propagate_uncertainty`, so that neither is offered for every clause of its core verb.

### What they reused, and what they had to bring

| | Count | Which |
| --- | --- | --- |
| Seeds bound | 18 | as-of join, breadth- and depth-first search, grid index, union-find, cheapest flow, count-distinct sketch, linear error propagation, Monte Carlo estimate, prefix sum, window aggregate, Bloom filter, interval tree, deduplicate by key, topological sort, incremental recompute, map and reduce, geoid correction |
| Contracts edited on binding | 5 | the two walks read a start node; the interval tree reads the query times and answers per query; the grid index needs evenly spread points; linear error propagation answers the spread through a function, for a linear one; the window aggregate's cost counts the window |
| Verbs narrowed | 4 strategies, 1 new verb | union-find to `cluster`; linear error propagation, Monte Carlo estimate and Monte Carlo propagation to `propagate_uncertainty` |
| Older strategies reused | 1 | the sample mean, ruled out by memory in sentence 34 |
| Added, domain | 41 nouns, 16 clauses, 15 sentences | methane 28, 10 and 10; extremes 4, 2 and 2; geoapps 4, 2 and 1; ocean 3, 1 and 1; catalogue 2, 1 and 1 |
| Added, core | 2 properties | `evenly_spread`, `invertible_reduction` |
| Added, general | 1 verb, 6 strategies | `propagate_uncertainty`; the ball tree's radius query, the exact distinct count, Monte Carlo propagation, the running window by prefix sums, exact membership, the distributed mean |

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| ball tree radius query | xrops `_build_tree` | read | a private helper that builds a tree for nearest-neighbour interpolation; no radius query of its own |
| Monte Carlo propagation | integrix `monte_carlo` | read | an expectation from draws already made; drawing and pushing through the function are the caller's |
| distributed mean | pipekit `Map`, `Fold` | read | a general map and fold; the sum and count are the caller's |
| exact distinct count, exact membership, running window by prefix sums | none | searched, not found | |

The eighteen seeds kept the links or searches they had as seeds.

### Limits

- Most of these answers are exact, so their declared error is zero and selection ranks them by time and memory alone. Where two exact methods are both admitted (sentences 35, and 26 when the points are spread evenly) that is what the courses teach, and what the entries can say.
- Maximum flow, Dijkstra's shortest path, the KD-tree's nearest neighbour, the hash join and the sort-merge join stay seeds: they are the rivals these sentences name, and they are not offered until a clause binds them.
- A memory budget is the platform's: on a cluster, sentences 30, 34 and 37 would choose the exact methods. Nothing yet lets a sentence say it may run on more than one platform.
- The tasking sentence's chance of a detection per site is a given number; where it comes from (sentence 12's curve and a cloud forecast) is in the residue.

## 130. Storage and requests

Selection now budgets the four resource criteria it used to ignore: storage, requests, latency and human effort.
Each is read from the sentence's budgets, adds over the chain, and counts zero for a step that declares nothing (latency counts the step's run time instead); a request also takes the platform's seconds per request, 0.1 ms on the workstation's local disk and 50 ms on the cluster's object storage.
No earlier plan changes.
Two earlier sentences gain a rival, and one is new.

| # | App | Sentence | Rivals | What decides |
| --- | --- | --- | --- | --- |
| 128 | geoapps | store a plume mask of 1000 × 1000 cells in at most 50 kB | run lengths (8 r bytes), packed bits (n/8 bytes) | about 1000 runs take 8 kB and the bits 125 kB, so the runs win though they are three times slower; without the budget the bits win |
| 130 | floods | keep a speckled radar flood mask of 10 000 × 10 000 cells in at most 20 MB | the same pair | speckle ends a run every 20 cells, so runs take 40 MB and are ruled out; the bits take 12.5 MB |
| 127 | geoapps | return a day's 10 000 step results within ten minutes, keeping at most 20 GB | content-addressed cache (a lookup each, 1 MB kept each), running the step again (0.01 s each) | on the workstation 10 000 lookups take 1 s against 100 s of steps; on the cluster they take 500 s of object storage over 32 workers, 15.6 s, against 3.1 s, so running again wins; within 1 GB the cache is ruled out anywhere |

The two flood and plume masks are one clause shape with one size changed, the number of runs, the way sentences 35 and 36 were one shape with one property changed.
Packed bits are not in the stack: geotoolz reads quality flags out of packed bits, and nothing stores a mask that way.

The budgets that two sentences already stated are now enforced: choosing scenes to label needs exactly its 8 hours (200 scenes at 25 an hour), and grouping detections into sources is ready about a second after its inputs, within its day.

## 103 to 129. The last seeds

Thirty-one methods from eight courses were still seeds: most of the geospatial course's coordinate work, the visualisation course's three ways of drawing a field, and the leftovers of algorithms, data structures, orchestration, engineering, maths and geo apps. Most have no rival, which is why they were left for last: there is nothing for selection to choose between, only a word that no sentence had used. These twenty-seven sentences use every one of them, so that after them no strategy is a seed. Eight are ocean, five extremes, five geoapps, four methane, four floods and one catalogue.

| # | App | Sentence | Plan | From | Rival |
| --- | --- | --- | --- | --- | --- |
| 103 | methane | project 60 000 soundings into UTM metres | map projection | geospatial 5 | |
| 104 | methane | map coordinates of a plume's pixels | affine georeference | geospatial 8 | |
| 105 | methane | the parallax of an oblique scene over mountains | terrain parallax | geospatial 10 | |
| 106 | methane | the Sun's zenith and azimuth at each sounding | solar position | geospatial 13 | |
| 107 | ocean | tide-gauge benchmarks from ETRS89 to ITRF2014 | datum shift | geospatial 3 | |
| 108 | ocean | twenty years of a GNSS antenna's motion, east, north and up | Earth-centred, then local | geospatial 7 | a chain of two |
| 109 | ocean | altimeter times on TAI across a leap second | time-scale conversion | geospatial 12 | |
| 110 | ocean | distance and bearing from drifters to their eddies | geodesic | geospatial 6 | |
| 111 | ocean | a model's heights at the tracks by a stored sparse matrix | sparse product | data structures 7 | |
| 112 | ocean | contours of the Gulf Stream every 10 cm | marching squares | visualisation 3 | |
| 113 | ocean | the gauge hour at or before each of 50 passes | binary search | algorithms 4 | the as-of join; binary search needs `sorted_input` and costs 20 m against 20 (m + n) |
| 114 | ocean | follow a buoy with an average that forgets in a month | exponential smoothing | algorithms 12 | |
| 115 | extremes | the 99th percentile of fifty million daily maxima | quickselect | algorithms 4 | |
| 116 | extremes | eight climate regions of 2000 stations | k-means | algorithms 9 | density clustering answers by density |
| 117 | extremes | align the 2022 heatwave with 2003's | dynamic time warping | algorithms 11 | |
| 118 | extremes | count the summer maxima per 1 K bin | histogram | visualisation 7, maths 8 | |
| 119 | extremes | test the red-noise generator's variance | standard-error bound | engineering 7 | |
| 120 | floods | despeckle a basin mosaic too large for memory | patches, median, stitch, for each patch | orchestration 4, 6; algorithms 6 | |
| 121 | floods | remove specks of false water from a basin's mask | patches, opening, stitch, for each patch | orchestration 4, 6; algorithms 6 | |
| 122 | floods | each cell's distance to the nearest flooded cell | distance transform | algorithms 6 | |
| 123 | floods | hillshade a basin to lay under the flood map | hillshade | visualisation 3 | |
| 124 | geoapps | colour a methane column on the viewer's scale | colour mapping | visualisation 2 | |
| 125 | geoapps | serve the most urgent scene while new ones arrive | heap | data structures 14 | a sort answers in descending order once |
| 126 | geoapps | a fair sample of a stream of unknown length | reservoir sampling | algorithms 23 | |
| 127 | geoapps | reuse the stored result of the same inputs | content-addressed cache | orchestration 13 | |
| 128 | geoapps | store a label mask as runs | run-length encoding | data structures 1 | |
| 129 | catalogue | order an archive on disk along a Hilbert curve | space-filling key, then radix sort | data structures 15, geospatial 15, geo apps 7; algorithms 4 | a comparison sort; radix needs `integer_keys` and costs 8 n against 20 n |

Two of them meet a rival, each through one new property: a binary search needs `sorted_input` and beats the as-of join for a few queries in a long record (113), and a radix sort needs `integer_keys` and beats a comparison sort (129). Declared otherwise, each loses.

The two patch sentences (120, 121) are the first loops whose point is memory: the parse's `for each` runs the three steps once per patch, so the memory is one patch's (0.3 GB) and the time is six hundred patches'. Lifted over all the patches at once, the same filter holds 166 GB.

Five general verbs were needed, each used by at least two of these sentences: `transform_coordinates` (six), `visualise` (three), `encode` (two), `tile` (two) and `smooth` (two). Nineteen seeds moved off a core verb as they were bound, the coordinate work and the drawing among them, so that none is offered for every clause of its core; the stitching of patches moved to `aggregate`, and the opening and the reservoir to `select`. Two properties were added, `integer_keys` and `sorted_input`.

What remains of the seeds is their mechanism: the validator still reports a seed that a clause binds or that names no course, so a course that adds a method adds it as a seed again.

## 85 to 102. Balancing the applications

Of the 175 general strategies that are not seeds, 65 had only ever served methane, and floods and the catalogue had two sentences each. A method in the general layer is meant to be general, and the only test of that is to ask another application to use it. These eighteen sentences ask: none is methane, and each chosen plan is a method first written for methane.

| # | App | Sentence | Plan | First written for | What decides |
| --- | --- | --- | --- | --- | --- |
| 85 | floods | mark the cells whose backscatter fell by more than a threshold | threshold mask | the plume mask | a segmentation network needs `trained_model_available` |
| 86 | floods | number the river systems of 3000 reaches joined at confluences | union-find | the pipeline networks | density clustering answers by distance, not by joins |
| 87 | floods | list the reaches below a dam, nearest first by confluences | breadth-first search | the walk upstream of a leak | depth-first lists by discovery |
| 88 | floods | flag the first hour a gauge's rise is more than chance | CUSUM | when an emission rate changed | |
| 89 | extremes | the typical summer maximum of a record with sensor glitches | median and MAD | a scene's robust background | the running mean needs `free_of_outliers`; declared, it wins at 3 n against 40 n |
| 90 | extremes | the chance of a heatwave day given the soil moisture deficit | binned fraction | the detection probability curve | both admitted; 20 000 days are `well_sampled`, which methane's 300 overpasses were not, so the cheaper binned fraction wins where methane needed the logistic fit |
| 91 | extremes | the uncertainty of the 20-, 50- and 100-year return levels | Monte Carlo propagation | the wind's error carried to a flux | the slope needs `linear_regime`, and a return level is a power of the shape |
| 92 | extremes | the drought map in force when each of 400 heatwaves began | as-of join | the wind at each detection | |
| 93 | extremes | the five patterns of 70 European summers | principal components | the patterns of simulated plumes | |
| 94 | ocean | the Argo floats within 50 km of each altimeter crossover | grid index | the facilities near soundings | floats are `evenly_spread` and facilities crowd, so the grid wins here and the ball tree there |
| 95 | ocean | the mean of 40 years of daily SST, 2·10¹¹ values | distributed mean | the decade of soundings | the plain mean holds 1.6 TB |
| 96 | ocean | smooth a 4000 by 4000 SST map with a kernel 51 cells wide | FFT convolution | the line shape | 60 P against 2 P w, w = 2601 |
| 97 | ocean | the covariance of 50 members over 200 levels, to invert | shrinkage | the matched filter's background | the sample covariance needs `samples_per_feature` of ten; 0.25 |
| 98 | ocean | send 20 gliders to 50 eddies, fewest days in transit | cheapest flow | tomorrow's tasking | |
| 99 | catalogue | the last delivered granule of each scene | deduplicate by key | redelivered detections | |
| 100 | catalogue | count the scenes in fifty billion records, to 2 % | sketch; exact on the cluster | the distinct sources seen | the exact set holds 1.2 TB, 37.5 GB a node on the cluster |
| 101 | geoapps | candidate scenes with no labelled site within 20 km | distance anti-join | new detections far from known sources | |
| 102 | geoapps | the next zoom level of a mosaic | block mean | the coarsened plume | a reprojection answers a value per cell, not a block's mean |

Two of them are the point of the batch: the same pair of methods, asked by another application, chooses the other one, because the other application declares something methane does not. Floats spread evenly where facilities crowd (94 against 26), and a long station record is well sampled where overpasses are few (90 against 12). Nothing in the general strategies had to change for that: the choice was in the declarations all along.

One contract had to change. The sample and shrunk covariances were written with methane's dims, `[cell, channel]`, which no ensemble over levels has; they now take any `{sample}` and `{feature}`, and the matched filter's background binds them to cells and bands. That is the kind of methane-shaped assumption a general word should not carry, and it was found only because another application asked.

| | Before | After |
| --- | --- | --- |
| General strategies serving two or more applications | 26 of 175 | 59 of 175 |
| Serving methane alone | 65 | 32 |
| Reached by no plan | 11 | 11 |
| Sentences: methane / ocean / extremes / geoapps / floods / catalogue | 36 / 30 / 9 / 5 / 2 / 2 | 36 / 35 / 14 / 7 / 6 / 4 |
| Added, domain | | 55 nouns, 18 clauses, 18 sentences: ocean 18, 5, 5; extremes 16, 5, 5; floods 11, 4, 4; catalogue 5, 2, 2; geoapps 5, 2, 2 |

No general entry was added. The 32 strategies that still serve methane alone are mostly its own physics (the retrievals, the flux methods, the footprints) or rivals that only methane's clauses bind.

## 75 to 84. The courses' last chapters and seeds

The operators course's chapters 0, 12 and 15 had no sentence, and seven methods of the numerical methods, scientific ML and modelling courses were still seeds. These ten sentences close both: after them, no method of those four courses is a seed. Six are ocean, two methane and two extremes.

| # | Sentence | From | Plan | What decides |
| --- | --- | --- | --- | --- |
| 75 | The singular values of the 2500 by 400 unit-plume matrix | operators 0 | SVD | the symmetric eigensolver needs `symmetric_positive_definite`, and the matrix is not even square |
| 76 | The eigenvalues of the 85-band background covariance | operators 0, 8 | symmetric eigensolver | both admitted; 4 n³ / 3 against 4 m n² for the singular values |
| 77 | A thousand members of the quasi-geostrophic model a day ahead, within an hour | operators 12 | Fourier neural operator | stepping each member takes four hours on one node; untrained, the workstation has no plan and the cluster steps the members in eight minutes |
| 78 | How a 3D-Var analysis's held-out error changes with its two hyperparameters, on ten million cells | operators 15 | implicit differentiation | unrolling holds 500 iterates, 40 GB; stopped early, the implicit gradient is ruled out, and on a hundred thousand cells unrolling fits |
| 79 | A thousand synthetic centuries of red-noise anomaly at a buoy | numerical 22 | Euler–Maruyama | the only method that answers with a draw of the path |
| 80 | The probability of a record summer, about one in ten thousand, from 10 000 pushed draws | scientific ML 11, algorithms 22 | importance sampling | a plain average needs `draws_per_event` of ten, and gets one |
| 81 | A 90 % interval around a learned map in every cell, from held-out errors | scientific ML 18 | split conformal | it needs `exchangeable` errors |
| 82 | What a Gulf Stream box's heat budget leaves unexplained | modelling 3 | budget residual | the only method; the third use of `integrate` |
| 83 | The Gulf Stream's Rossby, Ekman, Reynolds and Burger numbers | modelling 2 | dimensionless groups | the only method; under `convert_units` |
| 84 | Map a model truth sampled where the altimeters passed, and say whether the error is only noise | modelling 7, 11 | twin, then a residual structure test | a chain: the twin's error is the test's input |

Three new strategies came with them, each in the stack: the Fourier neural operator (geonnax `FNO`), implicit differentiation (argminax `hypergradient`, over optimistix's implicit adjoint) and unrolled differentiation (argminax `KStep`, whose k can be every update). Four properties were added (`converged_to_optimum`, `draws_per_event`, `exchangeable`, and the symmetric eigensolver reuses `symmetric_positive_definite`), and three seeds moved off a core verb as they were bound: importance sampling to `propagate_uncertainty`, split conformal to `estimate_statistics` and the dimensionless groups to `convert_units`. The flop counts of the two decompositions were set to the singular values and eigenvalues alone, as Golub and Van Loan give them.

Still open: the neural operator's and the emulator's errors are properties of their training and are `data_dependent`, so a tolerance cannot rule them out; and 31 seeds remained, from the algorithms, geospatial, data structures, visualisation, orchestration, engineering, maths and geo apps courses, which sentences 103 to 129 bind.

## Closing the gaps the course batches left

The limits written under sentences 25 to 72 named gaps in the grammar as well as in the vocabulary. Six were closed together, on 11 Dec 2026, and two sentences came with them (73 and 74).

| Gap | What changed | What it does now |
| --- | --- | --- |
| A sentence ran on one platform, so memory decided by default (30, 34, 37, 52) | A platform's memory and rate are per worker, and a method spreads over the workers when it declares a dim it splits over or runs once per element of a lifted dim. A sentence may list other platforms under `also_on`; a second platform, `cluster_32_nodes`, has 32 nodes of 64 GB | the count of distinct sources (30) chooses the exact count on the cluster, at 15 GB a node; the backward footprints of a year (52) fit the day on it, though the emulator is still faster; least squares over two billion soundings (69) stays ruled out, since one solve does not spread. The decade's mean (34) had assumed 64 workers on one workstation through a size `W`; the workers are now the platform's |
| Integrals were offered every reduction as a wrong answer, and reductions every integral | a general verb `aggregate` (reduce to one value per group, window or set), and the eleven reductions and the clauses that asked for them moved to it from the core verb | an integral's clause judges only integration methods |
| The rule of second use was not checked | a test that every general verb is used by two sentences; `integrate` and `track` had one each | sentence 73 integrates an Argo profile through its spline, and sentence 74 tracks flooded areas six days apart |
| The decisions (70, 72) had no rival | `fixed_threshold_decision`: act above a probability of one half, which is the expected-loss decision only when `losses_symmetric` | both decisions declare the losses unequal and keep the expected loss; declared equal, the threshold wins at a fraction of the cost |
| The pages named rivals that were still seeds (hash join, sort-merge join, maximum flow, Dijkstra, KD tree) | they are no longer seeds, so selection judges them | each is a wrong answer where the page said it was: an exact key is not the latest time before, a throughput is not a plan, a least-cost path is not an order by hops, a nearest point is not every point within a radius |
| Rivals and capacities that the sentences assumed and nobody judged | sentences 30, 34, 37, 52 and 69 are asked on both platforms, and the strategy pages say where the plan changes | `python -m geokb select` prints the chosen plan on each platform |

| # | Sentence | Plan | What decides |
| --- | --- | --- | --- |
| 73 | From an Argo float's temperature at 60 levels, give its temperature integrated over the upper 2000 m, through a smooth profile | cubic spline, then trapezoids | Gauss points need `evaluable_anywhere`, and the integral reads the spline's 1 m grid |
| 74 | Across a season of Sentinel-1 acquisitions six days apart, give each flooded area one number for as long as it stays flooded | nearest-centroid tracking | overlap tracking needs `well_sampled`, and a flood's edge moves farther in six days than it overlaps itself; declared well sampled, overlap is cheaper and wins |

The spreading rule is the one the guarantees already declared: a method spreads only if it says which dim it splits over. Three declarations changed with it: the exact distinct count, the exact membership test and their sketches split by a hash of the key (the shuffle that sends each key to its worker is not costed), and map-and-reduce splits over its pieces.

Still open, and not closable inside the knowledge base: every cost constant is illustrative, which is the bench's to measure; and the five rivals judged here are reached by no plan, which is right for a rival, so the count of strategies no plan reaches rose from six to eleven.

## 56 to 72. Sentences from the numerical methods and scientific ML courses

Both courses follow the Gulf Stream: the numerical methods course builds a quasi-geostrophic model, verifies it against exact Rossby waves, steps it and runs it backwards against altimetry, and the scientific ML course maps sea surface height from altimetry and validates, calibrates and scores the map.
These seventeen sentences take an operation from a chapter of either: thirteen for the ocean, two for methane and two for extremes.
They bind seventeen methods the courses seeded and add none: every method they needed was already a seed, and every rival was already bound.

| # | Sentence | From | Plan | What decides |
| --- | --- | --- | --- | --- |
| 56 | Advance the quasi-geostrophic model ten days in five-minute steps, inside the explicit limit, to within 1 % | numerical 20 | fourth-order Runge–Kutta | both first-order schemes leave an error of h = 0.05; Runge–Kutta leaves h⁴ |
| 57 | Mix a 200-level column for a month in hourly steps, far past the explicit limit, to within 5 % | numerical 20, 23 | implicit Euler | the explicit steps need `step_within_stability_limit` |
| 58 | Carry an SST anomaly on a million cells for ten days in six-hour steps, four times the limit | numerical 21 | semi-Lagrangian | both stable steps admitted; 40 T P for the departure points against 30 K T N for the solves |
| 59 | The eastward derivative of a tracer on the doubly periodic channel, to within 5 % | numerical 12, 14 | spectral derivative | a centred difference misses a wave of eight cells by q² / 6 = 0.11; the spectral derivative needs `periodic_domain` |
| 60 | An Argo profile at every metre, through every value and smooth between them | numerical 3 | cubic spline | a straight line between neighbours is not smooth |
| 61 | The variogram of 20 000 along-track anomalies | numerical 7 | empirical variogram | the only method; at 100 000 points its n² pairs do not fit |
| 62 | The paths of 10 000 virtual drifters for thirty days | numerical 16 | particle advection | the only method that answers with paths |
| 63 | Does the model's error against a Rossby wave fall with the square of the spacing? | numerical 24 | grid convergence | a twin answers with an error, not an order |
| 64 | The error of a map made from a model truth sampled where the altimeters passed | modelling 11, scientific ML 16 | twin experiment | the convergence test answers with an order |
| 65 | Update today's forecast map on 40 000 cells with 2000 along-track points, with each cell's error | numerical 28, scientific ML 5 | Kalman update | both admitted; 168 s against 484 s; declared nonlinear, the variational analysis wins |
| 66 | The share of the eddy energy's variance each of six parameters explains, from 8000 runs | numerical 29 | variance-based sensitivity | the error propagations answer with a spread, not shares |
| 67 | A learned map's error on regions of the Gulf Stream it was not trained on | scientific ML 16 | blocked cross-validation | a random holdout answers for the gaps, not for unseen regions |
| 68 | Score a 50-member SSH forecast in every cell, rewarding a spread that matches the error | scientific ML 18, 19 | CRPS | the skill score answers whether a forecast beats a reference |
| 69 | Fit a linear background model of the methane column on 40 predictors over two billion soundings within an hour | scientific ML 9 | stochastic gradient descent | least squares in one solve takes 6400 s and would hold 640 GB; at a million soundings it wins again |
| 70 | Decide which of a day's 200 detections to notify | scientific ML 20 | expected loss | the only method |
| 71 | Fit 2000 stations' annual maxima together, 6000 parameters, within three hours | scientific ML 11 | variational inference | sampling the posterior takes four days; asked for a calibrated interval, variational inference is ruled out |
| 72 | Issue a heat warning level for each of 50 provinces | scientific ML 20 | expected loss | the only method |

A tolerance decides more often here than in any batch before: it rules out two admitted steppers in 56, and it is what the spectral derivative beats the difference by in 59.
A stability property sends the same steppers three ways: Runge–Kutta inside the limit (56), implicit Euler past it for diffusion (57), and the semi-Lagrangian step past it for advection (58).
In 65 an exact update and an approximate analysis are both admitted and the exact one is also the cheaper; in 71 the approximation is the only answer the budget allows, and the question has to ask for an approximate posterior for it to be admitted at all.
Two new verbs were needed: `verify` (63 and 64) and `decide` (70 and 72), each used by two sentences.
Five seeds moved off a core verb as they were bound, so that none is offered for every clause of its core: stochastic gradient descent to `regress`, variance-based sensitivity to `propagate_uncertainty`, blocked cross-validation to `estimate_statistics`, the convergence test and the twin experiment to `verify`, and the expected-loss decision to `decide`.

### What they reused, and what they had to bring

| | Count | Which |
| --- | --- | --- |
| Seeds bound | 17 | explicit Euler, Runge–Kutta, implicit Euler, semi-Lagrangian, the spectral derivative, the cubic spline, the empirical variogram, particle advection, grid convergence, the twin experiment, the Kalman update, variance-based sensitivity, blocked cross-validation, CRPS, stochastic gradient descent, the expected-loss decision, variational inference |
| Contracts edited on binding | 8 | the three steppers take any dims and, with the semi-Lagrangian step, are costed over T steps with an error in h; the Kalman update gives the variance too; variance-based sensitivity reads the draws of its inputs; stochastic gradient descent and variational inference take the contracts of least squares and of posterior sampling, so that each meets its rival |
| Moods added | 10 | the state after the steps (four steppers, the explicit two needing `step_within_stability_limit`), a derivative per cell (two), an interval per cell for the Kalman update, least squares for the minibatches, an approximate posterior (two) |
| Older strategies bound as rivals | 5 | least squares, the variational analysis with its Laplace variance, posterior sampling, the straight-line interpolation and the finite difference |
| Added, domain | 43 nouns, 17 clauses, 17 sentences | ocean 31, 13 and 13; methane 6, 2 and 2; extremes 6, 2 and 2 |
| Added, core | 2 properties | `step_within_stability_limit`, `periodic_domain` |
| Added, general | 2 verbs | `verify`, `decide` |

Two general strategies serve a second application through this batch: least squares (the ocean's trend and methane's background) and the expected-loss decision (methane and extremes).
The ocean now has 23 sentences, against methane's 34.

### In the code

Every method here was a seed, and each kept the link or the search it had. Most are in the stack: the steppers in integrix (`euler_step`, `rk4_step`, `semi_lagrangian_step`; its implicit step is an implicit–explicit pair, not a plain implicit Euler), the spectral derivative in spectraldiffx, the variogram in kernellib, particle steps in tracerax, the observed order in pipekit and sesmax, the twin in sesmax, the Kalman gain in gaussx, CRPS in geotoolz and filterax, a training step in vardax, an expected cost in gaussx and the ELBO in gaussx and pyrox. Variance-based sensitivity and blocked cross-validation were searched for when they were seeded and are not in the stack.

### Limits

- The errors of the steppers are the leading terms of their orders, with h the step over the time scale the answer must resolve; the constants in front are taken as one.
- The variance-based sensitivity is costed as its estimator alone, since the 8000 runs are given; the runs are what such a study costs.
- The two decisions have no rival: a fixed threshold on a probability is a mask, under another verb, and the knowledge base cannot yet say that it is the expected-loss decision for one table of costs.
- Still seeds from these courses: Euler–Maruyama, importance sampling, split conformal intervals, the eigendecomposition, and the modelling course's dimensionless groups, budget residual and residual structure test.

## 40 to 55. Sentences from the operators course

The operators course follows one methane plume from the rock to the annual total, and every chapter sets methods against each other on that plume.
These sixteen sentences take, for a chapter, the operation it is about, and bind the methods it compares: thirteen for methane, two for the ocean and one for the labelling app of geoapps.
They bind fourteen methods the courses seeded and add six the chapters teach that the knowledge base did not have.

| # | Sentence | From | Plan | What decides |
| --- | --- | --- | --- | --- |
| 40 | Divide the 85-band background covariance into the methane target signature | operators 1 | Cholesky solve | both admitted; a factor of n³ / 3 against 2 K n² for conjugate gradients on a dense matrix |
| 41 | Estimate the background mean and covariance from 400 pixels, well enough to invert | operators 8 | shrinkage covariance | the sample covariance needs `samples_per_feature` of at least 10, and 400 pixels for 85 bands give 4.7 |
| 42 | Give the column from methane's density at 50 retrieval levels | operators 3 | trapezoids | Gauss points need `evaluable_anywhere`; declared, they are cheaper and win |
| 43 | Blur a simulated scene of a million pixels by a 3 by 3 point spread function | operators 3 | direct convolution | both admitted; 2 P w with w = 9 taps against 60 P through the FFT |
| 44 | Convolve a 4096-point spectrum with a line shape 1001 taps wide | operators 3, 4 | FFT convolution | the same two, the other way round: the FFT's cost does not grow with the kernel |
| 45 | Give how fast methane changes in each cell from what the wind carries across its faces, without making or losing any | operators 2 | flux divergence | finite differences answer to second order and do not keep the total |
| 46 | Advance a plume an hour in 120 steps, advection and diffusion in turn, to within 1 % | operators 9 | symmetric (Strang) splitting | taking them in turn leaves an error of h = 0.05, over the tolerance; the symmetric order leaves h² |
| 47 | Put a large-eddy column on cells eight times wider, keeping the mass | operators 5, 10 | block mean | interpolation onto the new grid does not keep the total |
| 48 | Put a 20 m Sentinel-2 band on the tile's 10 m grid | operators 5 | reprojection | the block mean only coarsens; a value in every finer cell is asked for |
| 49 | Give the column at 2500 pixels from 400 source rates and their stored unit plumes | operators 7 | Green's function superposition | it needs `linear_regime`, which a site's plume over hours has |
| 50 | Recover the 400 source rates from the 2500 pixels, stably | operators 14 | Tikhonov | both admitted; the penalised normal equations cost a tenth of the full decomposition |
| 51 | Give a week of a tower's hourly footprints over 10 000 cells, within six hours | operators 6, 7 | backward footprint | one forward run per cell takes 28 hours; one backward run per measurement, 28 minutes |
| 52 | Give a year of footprints at four towers within a day, to within 10 % | operators 13 | footprint emulator | a backward run per measurement now takes four days; the emulator's stated 5 % meets the tolerance |
| 53 | Find the 12 patterns that hold most of the variation of 300 simulated plumes | operators 11 | principal components | dynamic modes answer with one frequency per mode, not with variance |
| 54 | Give the streamfunction of a basin from its vorticity on a million cells | operators 1, 2 | conjugate gradients | the Cholesky factor alone is a trillion numbers |
| 55 | Find the patterns of twenty years of weekly sea surface temperature that each oscillate at one frequency | operators 11 | dynamic mode decomposition | principal components answer with variance, not with one frequency per mode |

Several of these come in pairs that one change flips, and each flip is a test.
The same convolution chooses its method by the width of the kernel (43 and 44), the same solve by the size and storage of the matrix (40 and 54), and the same footprint clause, shared by 51 and 52, by how many measurements there are and whether an emulator has been trained.
Sentence 46 is the first where the declared error decides between two admitted methods: at a tolerance of 10 % the cheaper splitting wins again.
Three new verbs were needed, each with its aliases: `solve` (a linear system, or the nearest stable answer to one), `regrid` (put a field on another grid) and `decompose` (write a field or a record as a sum of modes).
The singular value decomposition, the Fourier transform and the eigendecomposition moved to `decompose`, and the convolution to `observe`, so that none of them is offered for every clause of their core verb.
A clause between two grid fields used to have to keep the grid; one that regrids now keeps only the frame.

### What they reused, and what they had to bring

| | Count | Which |
| --- | --- | --- |
| Seeds bound | 14 | Cholesky solve, conjugate gradients, trapezoids, Gauss quadrature, the FFT (as the step of FFT convolution), convolution, flux divergence, the symmetric splitting step, the block mean, reprojection, Green's function superposition, principal components, Tikhonov, truncated SVD |
| Contracts edited on binding | 5 | convolution and principal components take any dims, and principal components also gives its patterns; convolution's cost counts its taps; the splitting step is costed over T steps with an error of h²; Green's superposition needs a linear regime; Tikhonov's cost counts its factor |
| Moods added to bound methods | 9 | shared moods, so that rivals meet: a positive definite solve (two), an integral of a profile (two), a stable least squares (two), a total kept by the block mean, the state after the steps, and an invertible covariance on the sample covariance |
| Older strategies reused | 2 | the sample covariance and the perturbation Jacobian, as the rivals in 41, 51 and 52 |
| Added, domain | 40 nouns, 15 clauses, 16 sentences | methane 31, 12 and 13; ocean 7, 2 and 2; geoapps 2, 1 and 1 |
| Added, core | 4 properties | `evaluable_anywhere`, `symmetric_positive_definite`, `samples_per_feature`, `adjoint_available` |
| Added, general | 3 verbs, 6 strategies | `solve`, `regrid`, `decompose`; FFT convolution, the Lie–Trotter step, the backward footprint, the footprint emulator, shrinkage covariance, dynamic mode decomposition |

Four general strategies serve a second application through this batch: the two solves (methane and the ocean), reprojection (methane, as a rival, and geoapps) and the adjoint gradient, now a step of the backward footprint as well as of the ocean's variational analysis.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| FFT convolution | functax `fft_filter`; integrix `convolution` | read | functax correlates (the kernel is not flipped) and says it pays only for wide kernels; integrix goes through the FFT only for a translation-invariant kernel |
| shrinkage covariance | radtrax `estimate_cov_shrunk`, `shrink_covariance` | read | Ledoit–Wolf or the oracle approximating shrinkage, inside the matched filter's background; nothing in a lower layer |
| backward footprint | plumax `compute_footprint` | read | one receptor's footprint by particles released backwards; no model adjoint |
| footprint emulator | plumax `emulated_footprint`, `train_footprint_emulator` | read | trained through pipekit-train on particle footprints; its 5 % is the design's target, checked by `emulator_relative_error` |
| Lie–Trotter step, dynamic mode decomposition | none | searched, not found | integrix's split-explicit step sub-steps one model's fast terms; the reduced-order code is principal components only |

The fourteen seeds kept the links or searches they had as seeds.

### Limits

- The emulator's 5 % is plumax's target for its emulator, not a measurement, and the published emulator it follows was trained for each site; a measurement at a new tower may need training again.
- Three chapters have no sentence: operator properties (0), neural operators (12) and optimisation as an operator (15). geonnax's neural operators have no entry yet, and chapter 10 is here only as a restriction, without its closures.
- The eigendecomposition, the spectral derivative, the Kalman update and the explicit and implicit time steps stay seeds: the Kalman update needs a sentence where it and the variational analysis are both admitted, and its costs and theirs are not yet comparable.
- Costs are illustrative: the choice between the two convolutions and between the two solves turns on constants nobody has measured, and the bench is where they would be.

## Across the first seven sentences

**What was shared.**
The core lists, the cost criteria and the chain rules served all seven; the fifth added a connective and made dims bindable, and the sixth and seventh used both.
One clause, `retrieve_column`, is used by two sentences.
Three steps are used by more than one named method: `steady_mass_balance` (both flux methods), `observation_operator` (4D-Var and iterative least squares), and `threshold_above_background` with `connected_components` (the threshold mask and the group test).
The fourth sentence reuses whole methods across applications, the mapping ones.
The fifth reuses one step from another application, and adds four general methods of its own.
The sixth takes two steps from the ocean's assimilation and two methods from the fifth.
The seventh reuses the unit conversion and the neighbour search.
Of the 57 general strategies, nine now serve two applications, 24 only methane, 13 only extremes, five only the ocean and six are reached by no plan.

**Where the code is.**
Of 38 strategies, 33 have links to GeoStack code and five have a recorded search that found nothing.
Eight of the links are run by the bench: the whole methane plan, and the mapping step of the sea level plan.
Fourteen general strategies are implemented in radtrax and plumax, not in a Core library: the matched filter's two steps, the unit conversion, the masked sum and the mass balance among them.
Code that any field could use sits where only methane users will find it.

**What the pages showed.**
`python -m geokb render` writes a page per strategy from the entries.
Two steps of the iterative retrieval, `forward_jacobian` and `gauss_newton_update`, have a summary and an equation and no contract, and their pages say so.

**How far the numbers can be trusted.**
Every time and memory cost is a count of operations turned into seconds with one hand-picked rate per machine.
The bench has measured the accuracy of four chains, each on one scenario at the referee rung, the first of the three rungs of realism in [the design](knowledge_base.md) (a steady Gaussian plume seen through a linear spectrometer with white noise, the world the matched filter assumes); those numbers are claims in the encyclopedia, not costs the entries declare.

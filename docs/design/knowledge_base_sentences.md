# Eleven sentences, worked

This page is the evidence behind [knowledge_base.md](knowledge_base.md).
The design says how a problem is parsed, selected and checked; this page shows that happening for eleven problems, with the entries, the selection and the code as they stand.
Every table here can be reproduced, from the `knowledge/` folder:

```bash
python -m geokb validate   # every entry and every stored parse
python -m geokb select     # verdicts and plans for each sentence
```

What a bench measured for each sentence, variant by variant, is kept with the bench in the [geobench](https://github.com/jejjohnson/geobench) repository (`dev` branch, `kb_bench/docs/results.md`).
How the design came to its present form is in the repository's history and in the design doc's decision log, not here.

| Sentence | Clauses | What it exercises |
| --- | --- | --- |
| Estimate a methane flux | 4, in a chain | joins, named methods, measured against declared error, code links that run |
| Map sea level | 2, in two readings | parses that compete, moods that rule a method in or out, calibration |
| Detect a plume | 2, one shared with the first | a yes-or-no answer, a mood with a parameter, an accuracy nobody can declare |
| Map a methane column | 2, the shape of the second | reuse: whether another application can use the general methods unchanged |
| Find heatwaves | 5, two of them inside groups | time in the nouns, groups the data defines, an answer that is a table |
| Estimate a return period | 3 or 5, by reading | two readings, four methods for one clause, methods ruled out by what is declared |
| Rank facilities | 5, one inside a group | records in place of fields, matching and ordering |
| Find a change in an emission rate | 2, in a chain | a series with no grid, a method that keeps a running state, the first seeds that a clause binds |
| Find the dominant tides | 3, in two readings | readings that are not evenly spaced, an answer in frequency, two readings that the gaps decide between |
| Estimate a sea level trend | 2, in a chain | a table operation ahead of a fit, an error that the plain fit states wrongly |
| Find the scenes over a site | 3, in a chain | a fourth application, and methods whose cost is what is read |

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

| Plan ends in | Declared error of the chain | Measured | Feasible |
| --- | --- | --- | --- |
| mass enhancement | √(0.10² + 0.03² + 0² + 0.50² + 0.10²) = 0.52 | √(0.21² + 0.10²) = 0.23 | by measurement only |
| cross-sectional flux | √(0.10² + 0.03² + 0² + 0.20² + 0.10²) = 0.25 | √(0.18² + 0.10²) = 0.21 | both ways |

The declared terms are the retrieval, the conversion, the mask, the flux method and the wind.
The measured figure replaces all but the wind, because the bench ran the whole chain with the wind exact.
Selection uses the measured column and picks the mass enhancement, the faster plan by a small margin; `--evidence declared` picks the cross-section.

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

With the bench's `--backend geostack` (in geobench), every step of the plan is executed by radtrax and plumax in place of NumPy.
radtrax has the pieces of the matched filter and not the loop that re-estimates the background away from the plume, so the three passes stay in the bench.
Its column agrees with the NumPy one to a thousandth of the noise.
Every variant behaves as expected, and on the baseline the two backends agree:

| Method | NumPy, 4 draws | plumax, 4 draws |
| --- | --- | --- |
| mass enhancement | −0.21 to −0.13 | −0.16 to −0.15 |
| cross-sectional flux | −0.18 to −0.06 | −0.14 to −0.09 |

These ranges are the same to two digits whether the retrieval runs in NumPy or in radtrax.

plumax's unit factor for one ppm m is 6.7848e-7, the clause's to 0.01 %.

Where the code and the entries choose differently:

| Step | Entry | Code |
| --- | --- | --- |
| Background of the matched filter | the whole scene | the whole scene, one per cluster of pixels, or one per local window |
| Plume length | extent along the wind | largest distance between plume pixels, or skeleton length |
| Threshold | k background standard deviations | absolute, Otsu or percentile |
| Groups kept | the largest | every group above a minimum area |
| Transects | relative to the mask | at a fixed spacing from a source position |
| Error of the mass enhancement | measured, −0.21 to −0.13 on one scene | 50 % by default |

Each row is a setting the strategy should expose.

The entries say the two flux methods share `steady_mass_balance`.
In plumax the balance is written once inside each operator, and neither the mass sum nor the balance can be called on its own.
plumax issues 484 and 485 propose the split and a common result type.

### Limits

- The spectrometer is linear in the column, so the bench cannot show a matched filter underestimating a strong plume.
- The measured errors are for one steady plume with a known wind, the easy case.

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
Its mean and variance agree with the NumPy notation to nine decimal places, and every variant scores the same.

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

The answer is the first with a parameter:

```yaml
answer: {kind: boolean, criterion: false_alarm_rate_at_most, params: {rate: 0.01}}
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
| two concepts | `multiple_comparisons`, `detection_limit` | what goes wrong here is not an error of size |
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

Three things did need changing, and none of them was a strategy:

- **The bindings are a copy.** `map_xch4` binds the same three strategies as `map_sla`, with other nouns and `ppb` for `m`. Nothing lets two clauses share a binding.
- **A noun was in the wrong place.** The grid a map is asked on was filed under the ocean, and the rule that one application may not build on another refused it. It is now shared.
- **The bench runner had sea level in its names.** It read `noise_m` and `standard_deviation_m`, and spoke of satellites. Its keys now carry no units, and it speaks of groups.

### Limits

- The reuse was chosen to succeed: the same verb, the same question, another unit. It shows the mapping methods are general and says nothing about the retrieval, the mask or the detection tests.
- Real soundings have errors that depend on surface brightness and aerosol, which a random field with white noise does not have.
- No GeoStack code is run for this scenario yet, though the sea level backend would serve unchanged.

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
| Added, general | 10 strategies, 3 nouns, 2 verbs, 2 concepts, 2 properties | none knows what a heatwave is |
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
| An answer kind | an ordered list |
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

## Across the first seven sentences

**What was shared.**
The core lists, the cost axes and the chain rules served all seven; the fifth added a connective and made dims bindable, and the sixth and seventh used both.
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
Accuracy has been measured for four chains, each on one scenario at the lowest rung of realism that still has physics in it.

# Four sentences, worked

This page is the evidence behind [knowledge_base.md](knowledge_base.md).
The design says how a problem is parsed, selected and checked; this page shows that happening for four problems, with the entries, the selection and the bench results as they stand.
Every table here can be reproduced, from the `knowledge/` folder:

```bash
python -m geokb validate   # every entry and every stored parse
python -m geokb select     # verdicts and plans for each sentence
python -m geokb bench      # each selected plan against known truth
```

How the design came to its present form is in the repository's history and in the design doc's decision log, not here.

| Sentence | Clauses | What it exercises |
| --- | --- | --- |
| Estimate a methane flux | 4, in a chain | joins, named methods, measured against declared error, code links that run |
| Map sea level | 2, in two readings | parses that compete, moods that rule a method in or out, calibration |
| Detect a plume | 2, one shared with the first | a yes-or-no answer, a mood with a parameter, an accuracy nobody can declare |
| Map a methane column | 2, the shape of the second | reuse: whether another application can use the general methods unchanged |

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

### On the bench

The referee is a Gaussian plume from a source of 500 kg/h in a 3 m s⁻¹ wind.
A linear spectrometer turns it into a scene with noise, and the selected plan runs on that scene.
A variant passes when the flux is within 25 % of the truth.

| Variant | Flux error | Outcome | Expected | Tests |
| --- | --- | --- | --- | --- |
| baseline | −20.6 % | pass | pass | the sentence |
| wind estimate 10 % high | −12.6 % | pass | pass | accuracy |
| wind estimate 30 % low | −44.4 % | fail | fail | accuracy |
| wind estimate 30 % high | +3.3 % | pass | pass | accuracy |
| air 15 K colder than assumed | −19.2 % | pass | pass | units bookkeeping |
| cloud over the downwind half | −8.8 % | pass | pass | sampling adequacy |
| cloud over one side | −64.9 % | fail | fail | sampling adequacy |

What the numbers say:

- **The error is a bias, and it comes from the mask.** A threshold keeps pixels well above the noise and cuts the plume's faint edges. Growing the mask by three pixels (`dilate: 3`) brought the error from −26 % to between −21 % and −13 % over eight noise draws. It has the same sign every time, so averaging does not remove it.
- **A pass can be two errors cancelling.** A wind 30 % too high passes because the mask loses mass; the same error the other way fails. Both variants are kept.
- **The reported interval is wrong in kind.** The plan reports ±51 %, built from declared errors, and treats the mask's bias as if it were noise.
- **Where a transect sits matters more than which method is used.** With two of ten transects on the tips of the mask, the cross-section was −32 % to −25 %. With transects at the middles of ten equal stretches it is −18 % to −6 %.
- **The unit factor is testable only if the referee has its own air.** With truth 15 K colder than the clause assumes, the flux drops about four points on average over eight draws; the formula gives 5.5 %.

### In the code

| Strategy | GeoStack | Status |
| --- | --- | --- |
| matched filter, as its two steps | radtrax `estimate_mean`, `estimate_cov_empirical`, `apply_image`, `score_std` | run |
| matched filter, as one operator | radtrax `ColumnEnhancement`, which chains those pieces and a target builder | read |
| scale by a constant | plumax `convert_column_units` | run |
| threshold mask | plumax `plume_mask`, with `dilate` from its vetting module | run |
| mass enhancement | plumax `IMEEstimate`, `plume_length` | run |
| cross-sectional flux | plumax `CrossSectionalFlux` | run |

With `python -m geokb bench --backend geostack`, every step of the plan is executed by radtrax and plumax in place of NumPy.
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

### On the bench

The referee is a random field with a known Matérn covariance, sampled along the tracks of four simulated satellites.
With known truth there are two scores.
Skill is the share of the field's variance the map explains.
Calibration is the mean squared error divided by the variance the map states, and is 1 when the error bars are right.

| Variant | Skill | Calibration | Outcome | Expected | Tests |
| --- | --- | --- | --- | --- | --- |
| baseline | 0.80 | 1.09 | pass | pass | the sentence |
| length scale assumed twice too long | 0.78 | 4.25 | fail | fail | the declared covariance |
| one satellite withheld, scored at its points | 0.77 | 0.93 | pass | pass | sampling adequacy |
| 10 % outliers, flagged | 0.80 | 1.10 | pass | pass | the filter clause |
| 10 % outliers, not flagged | 0.72 | 3.30 | fail | fail | Gaussian noise |

What the numbers say:

- **A wrong covariance barely changes the map and ruins its error bars.** Skill alone would call the first two rows equally good; the second understates its errors fourfold.
- **One map cannot test calibration.** Errors in neighbouring cells move together, so a single draw scatters from 0.82 to 1.11 with exact error bars. The scores are averaged over four draws.
- **The filter clause earns its place.** Unflagged outliers also break the method's requirement of Gaussian noise, on purpose.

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

### On the bench

A yes-or-no answer cannot be scored on one scene.
Each variant is 200 scenes of 100 × 100 cells that differ only in their noise, and it passes when its share of "yes" is on the right side of a limit: at most 3 % when there is no source (the asked 1 %, with room for 200 scenes), at least 90 % when there is one.

| Variant | Scenes saying yes | Outcome | Expected | Tests |
| --- | --- | --- | --- | --- |
| no source | 0 of 200 | pass | pass | the sentence |
| 500 kg/h | 200 of 200 | pass | pass | the sentence |
| 60 kg/h | 200 of 200 | pass | pass | detection limit |
| 25 kg/h | 3 of 200 | fail | fail | detection limit |
| no source, four times the cells | 0 of 100 | pass | pass | multiple comparisons |

The variant at 25 kg/h is a real source reported as absent, and it is expected to fail.

The bench also measured what selection could not rank, over 100 scenes per rate:

| Source rate (kg h⁻¹) | 25 | 30 | 40 | 50 | 60 |
| --- | --- | --- | --- | --- | --- |
| peak test, scenes detected | 1 % | 9 % | 46 % | 89 % | 100 % |
| group test, scenes detected | 11 % | 30 % | 79 % | 98 % | 100 % |

The group test sees a source about a fifth fainter than the test selection chose.
It gave two false alarms in 200 empty scenes, and the peak test none.
These curves are for a 3 m s⁻¹ wind, 30 m cells and 40 ppm m of retrieval noise.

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

### On the bench

The referee is a random field with a Matérn covariance, 12 ppb in standard deviation over 60 km, sampled by 250 scattered soundings from each of three overpasses with 6 ppb of noise.
The runner and the scores are those of the sea level scenario.

| Variant | Skill | Calibration | Outcome | Expected |
| --- | --- | --- | --- | --- |
| baseline | 0.97 | 1.07 | pass | pass |
| length scale assumed twice too long | 0.96 | 3.05 | fail | fail |
| one overpass withheld, scored at its soundings | 0.76 | 1.04 | pass | pass |
| 10 % outliers, flagged | 0.97 | 1.06 | pass | pass |
| 10 % outliers, not flagged | 0.89 | 4.01 | fail | fail |

The pattern is the one the sea level scenario showed: a wrong covariance barely changes the map and ruins its error bars.

### Limits

- The reuse was chosen to succeed: the same verb, the same question, another unit. It shows the mapping methods are general and says nothing about the retrieval, the mask or the detection tests.
- Real soundings have errors that depend on surface brightness and aerosol, which a random field with white noise does not have.
- No GeoStack code is run for this scenario yet, though the sea level backend would serve unchanged.

## Across the four sentences

**What was shared.**
The core lists, the cost axes, the chain rules and the tools served all four.
One clause, `retrieve_column`, is used by two sentences.
Three steps are used by more than one named method: `steady_mass_balance` (both flux methods), `observation_operator` (4D-Var and iterative least squares), and `threshold_above_background` with `connected_components` (the threshold mask and the group test).
The fourth sentence reuses whole methods across applications, the mapping ones.
Of the 36 general strategies, six now serve both methane and the ocean, 20 only methane, seven only the ocean and three no sentence.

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

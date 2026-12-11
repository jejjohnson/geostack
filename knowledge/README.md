# The GeoStack knowledge base

A knowledge base built as a grammar.
A problem is a sentence: it is parsed into clauses, and a method is chosen for each clause from a small typed vocabulary.
The same entries are meant to serve four uses: document, learn, decipher and improve.

The design is in [docs/design/knowledge_base.md](../docs/design/knowledge_base.md).
The hundred and thirty sentences are worked in full in [docs/design/knowledge_base_sentences.md](../docs/design/knowledge_base_sentences.md).

This folder is self-contained: its own `pyproject.toml`, its own tests, and no import from the rest of the repository.
The tools in `geokb/` only load, check and exercise the entries; the methods themselves live in the stack's libraries, and the entries link to them.

## Layout

```text
kb/                          the knowledge base itself, as YAML entries
  core/                      closed lists: verbs, question kinds, noun kinds, properties, criteria, connectives
  general/                   words any scientific computing uses: nouns, strategies, principles
  domain/geoscience/         nouns that several applications share
    methane/                 one application: its nouns, strategies, clauses and sentences
    ocean/                   another
    extremes/                a third
    catalogue/               a fourth: questions asked of the table that describes the data
  platforms/                 where a sentence runs: memory, speed, languages
  implementation/            where GeoStack implements each strategy, by file, name and line
evidence/geobench/           the bench's metrics files, copied with the geobench commit they came from
pages/strategies/            one page per strategy, written from the entries
geokb/                       tools: load, validate, select, render, browse, reuse, evidence
tests/                       the hundred and thirty sentences: entries, joins, selection, reuse
```

An application may build on the core, the general layer and the field's shared nouns, and never on another application.
The validator enforces this, so what two applications have in common has to sit in the general layer.

## Running it

From this folder:

```bash
pip install -e ".[dev]"
python -m geokb validate   # references, layers, applications, bindings, and the joins of every parse
python -m geokb select     # one verdict per strategy per clause, then the joint plans
python -m geokb render     # one Markdown page per strategy, under pages/strategies/
python -m geokb lexicon    # the Lexicon: one HTML page of the four books and their progress, under _build/ (not committed)
python -m geokb reuse      # for each sentence, how much of what it reaches was already general
python -m geokb fragment matched_filter   # a MyST block of one strategy, for a course page to include
pytest
```

## Status

A hundred and thirty sentences are written, checked and selected: eleven from the first designs and the course seeds, thirteen from the applications (MARS methane, ocean, extreme events, geoapps), each from a paper, fifteen from the chapters of the algorithms, data structures, databases, orchestration and geospatial courses, sixteen from the chapters of the operators course, seventeen from the numerical methods and scientific ML courses, twelve that close gaps those batches left, eighteen that put methane's methods to work in the other applications, twenty-seven that use the last of the courses' seeds, and one whose choice the bytes it keeps decide. A sentence can be asked on more than one platform.

| Sentence | Application | What it exercises |
| --- | --- | --- |
| Estimate the methane flux of a point source from one hyperspectral scene, given the wind | methane | four clauses in a chain, named methods, measured against declared error |
| Decide whether one scene holds a methane plume, with at most one false alarm in a hundred empty scenes | methane | a yes-or-no answer scored as a rate over many scenes |
| Map the column-averaged methane over a basin from the soundings of several overpasses, with a calibrated error in every cell | methane | reuse: every method it needs came from the sea level sentence |
| Map the sea level anomaly from the along-track altimetry of several satellites, with a calibrated error in every cell | ocean | two readings that compete, a "for each", calibration |
| Find every heatwave in 40 years of daily temperature on a grid: when it started, how long it lasted, how far it reached, how hot it got | extremes | time in the nouns, groups the data defines, an answer that is a table |
| Say how often a given temperature is reached, at the start of a 40-year record and now, with an interval | extremes | two readings, four fitting methods for one clause, three ruled out by what the sentence declares |
| Rank the facilities of a basin by how far the methane detected over them in a year is above what they reported | methane | records in place of fields, matching and ordering, a table as columns |
| Say at which overpass the emission rate of one facility rose above what was usual in the year before | methane | a series with no grid, a method that keeps a running state |
| Name the five frequencies at which the sea level at a tide gauge varies most, from a year of readings with gaps of up to several days | ocean | readings that are not evenly spaced, two readings that the gaps decide between |
| Say how fast the sea has been rising at a tide gauge, and how sure that is, from 30 years of hourly sea level | ocean | a table operation ahead of a fit, an error that the plain fit states wrongly |
| List the scenes of a catalogue, kept as files, that were taken in one month and whose box meets a box around one site, newest first | catalogue | methods that live at rest, where the cost is what is read |
| Give the probability of detecting a plume as a function of source rate over wind speed | methane | a yes-or-no outcome fitted on a ratio |
| Estimate a facility's mean emission rate over a year of overpasses, allowing for plumes the satellite missed | methane | an overpass with no plume as evidence; the curve of the sentence above, given |
| Group a month of detections into sources and list those not on the watchlist, within a day | methane | clustering, an anti-join, a latency |
| Estimate the emissions of each cell of a basin from a month of soundings and an inventory, with the averaging kernel | methane | a transport Jacobian, an answer that says how much is the prior |
| Compute the surface geostrophic currents and their errors from a sea level map, away from the equator | ocean | a sentence that starts from another's answer, a balance that fails at the equator |
| Find every eddy in a year of daily sea level maps | ocean | the same feature on two days, the heatwave's steps in another application |
| Fill the cloud gaps of a month of sea surface temperature images, and say how large the error is under the clouds | ocean | gaps that are not random |
| Say whether ten-day forecasts of the sea level map beat persistence | ocean | the first forecast, a reference that costs nothing |
| Say how much more likely last summer's hottest day has become than in a climate 1.2 °C cooler | extremes | a climate never observed |
| Map a flood from two radar scenes, with how sure each cell is | floods | a rare class that a threshold over the whole scene cannot see |
| Say whether a new detector is right more often than the old one on the same scenes | geoapps | paired evidence |
| Say how far two labellers agree beyond chance | geoapps | agreement that chance gives |
| Pick the two hundred scenes whose labels would most improve the detector, within a day of labelling | geoapps | a cost that is a person's time |
| Storage and requests: masks kept as runs or as packed bits, results looked up or run again | geoapps, floods | bytes kept and requests made, which selection now budgets with latency and human effort; the platform's seconds per request |
| Twenty-seven operations that use the last seeds: projections, datums, frames, time scales and geodesics; drawing; sorting, searching, selecting and sampling; patches; caches and encodings | all six | mostly nothing to choose: two rivals, flipped by `sorted_input` and `integer_keys`; no seed left |
| Eighteen operations for floods, extremes, the ocean, the catalogue and geoapps, each answered by a method first written for methane | floods, extremes, ocean, catalogue, geoapps | the other application's declarations: even floats choose the grid, a long record chooses bins |
| The operators course's chapters 0, 12 and 15 and the last seeds of numerical methods, scientific ML and modelling: condition numbers, a neural operator, a hypergradient, red noise, a rare event, conformal intervals, a budget, dimensionless numbers, a residual test | ocean, methane, extremes | no method of those four courses is a seed any more |
| Integrate an Argo profile through its spline; follow flooded areas six days apart | ocean, floods | the second uses of `integrate` and `track`, which a test now asks of every general verb |
| Seventeen operations from the numerical methods and scientific ML courses: steppers inside and past their limits, a spectral derivative, a spline, a variogram, drifters, verification and a twin, a Kalman update, sensitivity, minibatches, variational inference, blocked validation, a proper score, two decisions | ocean, methane, extremes | a tolerance, a stability or periodicity property, memory, or the answer asked for; seventeen seeds bound and no strategy added |
| Sixteen operations from the operators course: a dense and a sparse solve, a column integral, convolutions narrow and wide, a conservative tendency, splitting, restriction and prolongation, unit plumes added and inverted, footprints by rows and by emulator, modes of variance and of one frequency | methane, ocean, geoapps | pairs that a kernel's width, a matrix's size, a tolerance or one declared property flips; fourteen seeds bound |
| Fifteen operations from the courses' chapters: joins on time and on intervals, radius queries, graph walks, a cheapest flow, a sketch, sliding windows, a reduction over files, a rerun order, heights above the geoid | methane, extremes, catalogue, geoapps, ocean | methods the platform's memory or one declared property decides between; eighteen seeds bound |

Not there yet:

- Most costs are illustrative. The bench has run the two flux methods and the two detection tests, each on one scenario at the referee rung; selection shows what it found beside a plan as a caveat and ranks on the declared costs.
- Of the links to GeoStack code (`kb/implementation/`), eight say the bench ran them (radtrax, plumax, gaussx, kernellib): geobench's `kb_geostack` stage runs that code at the commits the submodules here hold, and each points at the metrics file the run wrote (`exercised_in`, `evidence/geobench/geostack/`). The rest were made by reading the repositories at fixed commits.
- Only strategies have pages.
- Sixty-one of the 208 general strategies serve two or more applications, and none is a seed. Thirty-six have only ever served methane, and eleven are reached by no plan, five of them rivals that are judged and never chosen.
- Nothing computes for most sentences: they are checked for their joins, their dims and their selection, and no code runs them. No bench scenario exists for the thirteen from the applications.
- Selection budgets time, memory and accuracy only; `latency` and `human_effort` are stated and not compared.

## The bench is elsewhere

The scenarios with known truth that ran these plans, and their runners, are in [geobench](https://github.com/jejjohnson/geobench), where each scenario is a DVC stage that writes a metrics file.
The entries here point at the runs (`exercised_in`: scenario, rung of realism, evidence file) and hold none of their numbers; nothing here imports the bench.
Pages, selection's caveats and the Lexicon read the numbers from copies of the metrics files:

```bash
python -m geokb evidence --geobench ../../geobench   # copy the files, check every pointer
python -m geokb evidence                             # check every pointer against the copies here
```

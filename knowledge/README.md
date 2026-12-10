# The GeoStack knowledge base

A knowledge base built as a grammar.
A problem is a sentence: it is parsed into clauses, and a method is chosen for each clause from a small typed vocabulary.
The same entries are meant to serve four uses: document, learn, decipher and improve.

The design is in [docs/design/knowledge_base.md](../docs/design/knowledge_base.md).
The eleven sentences are worked in full in [docs/design/knowledge_base_sentences.md](../docs/design/knowledge_base_sentences.md).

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
tests/                       the eleven sentences: entries, joins, selection, reuse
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

Eleven sentences are written, checked and selected; the last four are the first to use methods seeded from the courses.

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

Not there yet:

- Most costs are illustrative. The bench has run the two flux methods and the two detection tests, each on one scenario at the referee rung; selection shows what it found beside a plan as a caveat and ranks on the declared costs.
- Of the links to GeoStack code (`kb/implementation/`), eight say the bench ran them (radtrax, plumax, gaussx, kernellib): geobench's `kb_geostack` stage runs that code at the commits the submodules here hold, and each points at the metrics file the run wrote (`exercised_in`, `evidence/geobench/geostack/`). The rest were made by reading the repositories at fixed commits.
- Only strategies have pages.
- Nine of the 57 general strategies serve two applications. Twenty-four have only ever served methane.
- Nothing computes: the last three sentences are checked for their joins, their dims and their selection, and no code runs them.

## The bench is elsewhere

The scenarios with known truth that ran these plans, and their runners, are in [geobench](https://github.com/jejjohnson/geobench), where each scenario is a DVC stage that writes a metrics file.
The entries here point at the runs (`exercised_in`: scenario, rung of realism, evidence file) and hold none of their numbers; nothing here imports the bench.
Pages, selection's caveats and the Lexicon read the numbers from copies of the metrics files:

```bash
python -m geokb evidence --geobench ../../geobench   # copy the files, check every pointer
python -m geokb evidence                             # check every pointer against the copies here
```

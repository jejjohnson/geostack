# The GeoStack knowledge base

A knowledge base built as a grammar.
A problem is a sentence: it is parsed into clauses, and a method is chosen for each clause from a small typed vocabulary.
The same entries are meant to serve four uses: document, learn, decipher and improve.

The design is in [docs/design/knowledge_base.md](../docs/design/knowledge_base.md).
The four sentences are worked in full in [docs/design/knowledge_base_sentences.md](../docs/design/knowledge_base_sentences.md).

This folder is self-contained: its own `pyproject.toml`, its own tests, and no import from the rest of the repository.
The tools in `geokb/` only load, check and exercise the entries; the methods themselves live in the stack's libraries, and the entries link to them.

## Layout

```text
kb/                          the knowledge base itself, as YAML entries
  core/                      closed lists: verbs, answer kinds, noun kinds, properties, cost axes, connectives
  general/                   words any scientific computing uses: nouns, strategies, concepts
  domain/geoscience/         nouns that several applications share
    methane/                 one application: its nouns, strategies, clauses, sentences and bench scenarios
    ocean/                   another
  contexts/                  where a sentence runs: memory, speed, languages
  implementation/            where GeoStack implements each strategy, by file, name and line
pages/strategies/            one page per strategy, written from the entries
geokb/                       tools: load, validate, select, bench, render, reuse
tests/                       the four sentences, end to end
```

An application may build on the core, the general layer and the field's shared nouns, and never on another application.
The validator enforces this, so what two applications have in common has to sit in the general layer.

## Running it

From this folder:

```bash
pip install -e ".[dev]"
python -m geokb validate   # references, layers, applications, bindings, and the joins of every parse
python -m geokb select     # one verdict per strategy per clause, then the joint plans
python -m geokb bench      # every scenario: the selected plan against a referee's truth
python -m geokb render     # one Markdown page per strategy, under pages/strategies/
python -m geokb reuse      # for each sentence, how much of what it reaches was already general
pytest

# to run the methane and sea level plans with GeoStack code in place of NumPy
pip install -e ".[geostack]"
python -m geokb bench --backend geostack
```

## Status

Four sentences run end to end.

| Sentence | Application | What it exercises |
| --- | --- | --- |
| Estimate the methane flux of a point source from one hyperspectral scene, given the wind | methane | four clauses in a chain, named methods, measured against declared error |
| Decide whether one scene holds a methane plume, with at most one false alarm in a hundred empty scenes | methane | a yes-or-no answer scored as a rate over many scenes |
| Map the column-averaged methane over a basin from the soundings of several overpasses, with a calibrated error in every cell | methane | reuse: every method it needs came from the sea level sentence |
| Map the sea level anomaly from the along-track altimetry of several satellites, with a calibrated error in every cell | ocean | two readings that compete, a "for each", calibration |

Not there yet:

- Most costs are illustrative. The accuracy of the two flux methods and of the two detection tests has been measured, each on one scenario.
- Selection uses the bench's measured error for a chain when it has one, and each measurement is from one easy scenario.
- The two mapping scenarios are toys: a random field at one instant. The assimilation reading has never been run.
- Of the links to GeoStack code (`kb/implementation/`), eight are run by the bench (radtrax, plumax, gaussx, kernellib). The rest were made by reading the repositories at fixed commits.
- Only strategies have pages.
- Six of the 36 general strategies serve both applications. Twenty have only ever served methane.

The `geostack` extra installs plumax from GitHub, which brings radtrax, gaussx and kernellib.
It does not use the submodules under `references/`.

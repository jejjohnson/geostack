---
title: "The GeoStack knowledge base"
short_title: "Knowledge base"
description: "A grammar for geoscience problems: a problem in plain words is parsed into steps, a method is chosen for each by rule, and the same entries document, learn, decipher and improve. It is kept as four books: grammar, dictionary, literature and encyclopedia. This page is the way in."
label: "knowledge-base-hub"
date: "2026-12-09"
keywords: ["knowledge base", "grammar", "sentences", "strategies", "selection"]
---

+++ {"part": "abstract"}

The knowledge base turns a geoscience problem written in plain words into steps someone can act on, and picks a method for each step by rule, keeping the reason for every method it turns down.
Every method, noun and step is stored once, as an entry, and pages are generated from entries.
This page is the way in: what to read, in what order, and how to look at the entries yourself.

+++

The knowledge base says what methods are and what they claim; the bench, in the geobench repository, tests a claim in a world it builds; neither speaks for the other.
The knowledge base is a language, true by definition, derivation or citation; the bench is an experiment, true of the world it built and no further.

## The idea in one picture

A problem is a **sentence**.
It is parsed into **clauses**, each a noun, a verb and a question.
**Selection** gives every method that could answer a clause one verdict, and costs the whole chain.

```mermaid
flowchart TD
  S["Sentence<br/>From a year of tide gauge readings, name the five strongest tides"] -->|parse| C["Clauses<br/>fit the listed tides, combine each pair, rank"]
  C -->|select| M["Methods<br/>least squares, group by, top-k"]
  M -.->|rewrite, a draft| P["Passes<br/>what is read, and in what order"]
  M --> U["Four uses<br/>document, learn, decipher, improve"]
```

## Four books

The knowledge base is a language, kept in four books.

| Book | Holds | Grows when |
| --- | --- | --- |
| Grammar | how concepts combine: verbs, nouns, properties, clauses, connectives and questions | a review changes it; it stays small |
| Dictionary | one entry per word and method: what the name hides, its notations, its links to the stack | a sentence or a course needs a word; an entry is attested once one uses it |
| Literature | what has been said: the sentences with their parses, the applications and the chapters that teach blocks | a new sentence is written; it drives the other two |
| Encyclopedia | claims about methods in the world (time, memory, accuracy, how they behaved on the bench), each with its source | a source says something new |

The bench is not a fifth book.
It is an experiment in the geobench repository, and its results enter the encyclopedia as claims labelled with their scenario.

## What to read

| Page | Holds | Read it when | State |
| --- | --- | --- | --- |
| [The Lexicon](#design-knowledge-base-lexicon) | the knowledge base read as four books, with a progress board each; [open it](./pages/lexicon.html) | you want to browse the entries, or see how far each book has come | built; written from the entries at every docs build |
| [The design](#design-knowledge-base) | the four books, how words compose, meaning and form, selection, the entry format, the line between the knowledge base and the bench, the gaps and the decision log | you want to know why an entry looks as it does | built, and revised with each sentence |
| [A hundred and thirty sentences, worked](knowledge_base_sentences.md) | each sentence in full: its parse, its verdicts, what it reused and where its code is | you want to see the knowledge base at work | built; every table can be reproduced |
| [From a selected plan to one that runs well](#design-knowledge-base-planning) | pushing a selection down, fusing clauses into passes, reductions as folds | you care what is read and held in memory | a draft; nothing is built |

Open the Lexicon and read the first sentence of the worked page if you have ten minutes, and the design first if you have an hour.

## The literature

A hundred and thirty sentences, in six applications:

| Application | Sentences |
| --- | --- |
| methane | estimate a flux; detect a plume; map a column; rank facilities by methane they did not report; find when an emission rate changed; estimate a detection probability; estimate annual emissions from overpasses; group detections into sources for a watchlist; invert a basin's emissions; attach winds to detections; find facilities near soundings; list facilities upstream of a leak; group facilities into pipeline networks; plan tomorrow's tasking; count the sources seen; carry the wind's error to a flux; find maintenance at a detection; deduplicate delivered detections; average a decade of soundings; whiten the matched filter's target; estimate a background covariance from few pixels; integrate a profile to a column; blur a simulated scene; convolve a spectrum with a line shape; take a conservative plume tendency; advance a plume by splitting; coarsen a plume to a model grid; add up unit plumes; recover source rates from pixels; footprints for a week at a tower; footprints for a year at four towers; find the patterns of simulated plumes; fit a background model by minibatches; decide which detections to notify; how ill posed the unit plumes are; how ill conditioned the background is; soundings in UTM; plume pixels on the map; the parallax of an oblique scene; the Sun at each sounding |
| ocean | map sea level; find the dominant tides; estimate a sea level trend; derive geostrophic currents; track eddies; fill cloud gaps; forecast sea level; give heights above the geoid; give the streamfunction from the vorticity; find modes of sea surface temperature that oscillate at one frequency; integrate an Argo profile; step the quasi-geostrophic model; mix a column; advect temperature with long steps; take a derivative spectrally; interpolate an Argo profile; give a variogram; track virtual drifters; verify the model's order; run a mapping twin; update today's map; rank parameter sensitivity; validate a learned map on unseen regions; score an ensemble forecast; forecast an ensemble with a neural operator; tune an analysis by its hypergradient; intervals around a learned map; close a heat budget; the Gulf Stream's dimensionless numbers; is a twin's error only noise; Argo floats near crossovers; the mean of a 40-year archive; smooth an SST map; an ensemble's covariance over levels; send gliders to eddies; benchmarks in ITRF; a GNSS antenna's motion; times on TAI; drifters from their eddies; model heights at the tracks; contours of the Gulf Stream; the gauge hour of each pass; follow a buoy as days arrive |
| extremes | find heatwaves; estimate a return period; attribute a heatwave to warming; smooth a buoy's temperature; give a rolling maximum temperature; fit many stations together; decide heat warnings; red-noise records at a buoy; the probability of a record summer; a typical summer maximum despite glitches; the chance of a heatwave by soil moisture; the uncertainty of return levels; the drought at each heatwave's onset; the patterns of European summers; the 99th percentile of daily maxima; climate regions; align 2022 with 2003; a histogram of summer maxima; test the red-noise generator |
| floods | map a flood from two radar scenes; follow flooded areas across acquisitions; mask a flood with a threshold; number a basin's river systems; list the reaches below a dam; flag when a river began to rise; despeckle a basin mosaic; clean a basin's flood mask; distance to flood water; a hillshade under the flood map; keep a speckled flood mask |
| geoapps | compare two detectors; measure labeller agreement; choose scenes to label; list the steps to rerun after an input changes; put a 20 m band on the 10 m grid; scenes far from labelled sites; the next zoom level of a mosaic; colour a column for the viewer; serve the most urgent scene; an audit sample; reuse pipeline results; a mask as runs |
| catalogue | find the scenes over a site; find which offered scenes are new; keep the latest granule of each scene; count the scenes across missions; order an archive along a curve |

An application may not build on another: what two of them share has to be an entry of the general layer.

## Where it comes from and where it goes

Everything flows out of the knowledge base; the only thing that flows back is evidence, and only through review.

```mermaid
flowchart TD
  K["Knowledge base<br/>the language: what methods are,<br/>what they claim, when they apply"]
  K -->|generated blocks| C["Courses<br/>teach the language"]
  K -->|plans and claims to test| B["Bench<br/>a chosen truth, a simulated instrument, a score"]
  K -->|links to functions| S["Stack<br/>radtrax, plumax, kernellib, gaussx and the rest"]
  B -->|runs the code| S
  B -.->|evidence with its realism,<br/>after a researcher's review| K
```

| Piece | What crosses to or from the knowledge base | Never holds |
| --- | --- | --- |
| [The courses](#course-hub) | each course names the fundamental methods of its subject, which enter as seeds until a sentence uses them (see [Seeds from the courses](#design-knowledge-base-seeds)); a chapter includes a generated block of the method it teaches, as the three built chapters of [Operators](#course-operators) do | its own copy of a definition |
| The stack | every method has a link to code that was read, or a recorded search that found nothing; a gap found in the code becomes an issue in its library | which method to choose |
| The bench | geobench runs the selected chains against a truth it built; each result comes back as a claim in the encyclopedia, labelled with its scenario and realism; by the rules it never overrules a claim on its own, so selection shows it beside a plan as a caveat | definitions of methods, or numbers stripped of their realism |
| The knowledge base itself | | simulations, scores, its own measurements |

The rules, and where the knowledge base still crosses them, are in [the design](#design-knowledge-base), under "The knowledge base and the bench".

## Look at it yourself

The entries and the tool are in the [`knowledge/`](https://github.com/jejjohnson/geostack/tree/main/knowledge) folder of the repository.
From that folder:

```bash
python -m geokb validate   # every entry and every stored parse
python -m geokb select     # verdicts and plans for each sentence
python -m geokb lexicon    # the Lexicon: dictionary, encyclopedia, grammar, literature
python -m geokb render     # one Markdown page per method
```

`lexicon` writes [the Lexicon](#design-knowledge-base-lexicon), one page for a phone or a laptop: a progress board, then a tab for each book.
The docs build writes it from the entries at every push to `main`, so [the copy on this site](./pages/lexicon.html) is always current.

The counts, the tests and what each command checks are in the last sections of [the design](#design-knowledge-base), under "What exists".

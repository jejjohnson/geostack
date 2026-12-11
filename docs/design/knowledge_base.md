---
label: design-knowledge-base
---

# GeoStack knowledge base: a grammar for geoscience problems

J. Emmanuel Johnson · design started 6 Dec 2026, revised 11 Dec 2026, with a hundred and thirty sentences written as entries

This doc designs one knowledge base for GeoStack.
It turns a geoscience problem into steps someone can act on, picks a justified method for each step, and uses the same source to document, to teach, to advise and to improve itself.
It is built as a grammar: a small typed vocabulary, rules for composing it, and a selection step taken from jejknowledge.
It is kept as four books (Four books, below): a grammar (how concepts combine), a dictionary (one entry per word and method), a literature (the sentences said with it) and an encyclopedia (claims about methods, each with its source).

A hundred and thirty sentences have been written as entries and selected, in ten batches, newest first:

| Written | Batch | Sentences |
| --- | --- | --- |
| 11 Dec 2026 | one whose choice the bytes kept and the requests made decide | 1 |
| 11 Dec 2026 | the last methods the courses seeded: coordinates, drawing, sorting and searching, patches, caches and encodings | 27 |
| 11 Dec 2026 | methane's methods put to work in floods, extremes, the ocean, the catalogue and geoapps | 18 |
| 11 Dec 2026 | the gaps the course batches left | 12 |
| 11 Dec 2026 | the numerical methods and scientific ML courses | 17 |
| 11 Dec 2026 | the operators course | 16 |
| 10 Dec 2026 | the algorithms, data structures, databases, orchestration and geospatial courses | 15 |
| 10 Dec 2026 | the applications, each from a paper: MARS methane, the ocean, extreme events, geoapps | 13 |
| 9 Dec 2026 | the first methods the courses seeded: a change point, tides, a sea level trend, a catalogue search | 4 |
| 6 to 8 Dec 2026 | the first designs: a methane flux, a plume, a methane column, sea level, heatwaves, a return level, unreported emissions | 7 |

The entries and the tools are in [`knowledge/`](../../knowledge/README.md).
This doc states the design the hundred and thirty run on, and [knowledge_base_sentences.md](knowledge_base_sentences.md) shows each one in full: its parse, its selection and its code.
The bench that runs them against a truth it built is a separate experiment, kept in the geobench repository; where the line runs between the two, and around the stack and the courses, is in The knowledge base and the bench.
What comes after a selected plan, rewriting it so that it reads less and makes fewer passes, is a draft in [knowledge_base_planning.md](knowledge_base_planning.md).
Where something is planned and not built, the text says so.

## Motivation

GeoStack's knowledge is written down many times over, and each copy drifts.
The same facts about a retrieval, a grid or a solver appear in thirteen course pages, three campaign pages, a tech-stack page, library design docs and agent skills.
Every copy is kept by hand, so they fall out of step.

The hard part of a GeoStack problem is the chain, not any single step.
Estimating a methane flux is retrieve, then convert units, then mask, then quantify the source.
Mapping sea level is select the valid tracks of each satellite, then map.
Most teaching material, and most of jejknowledge so far, treats steps one at a time.

The same knowledge serves different people.
A maintainer needs one place to record what exists and how it works.
A student needs to learn a method and apply it.
Someone deciding on a system needs the trade-offs and the reasons.
A researcher needs to see where the methods run out.
Today each gets a separate document.

The last attempt, jejknowledge, got the single step right and then grew outward too early: a learner model and a twelve-discipline atlas, over an implementation with four kinds of question and eight concepts.
This design keeps its core and adds what was missing.

## Objectives

The knowledge base succeeds if each of these holds.

1. **Translate.** Any GeoStack problem written in plain words can be broken into steps, each one a noun, a verb and a question, joined by named connectives.
2. **Decide.** For each step, the method is chosen by rule from what the problem declares, and every rejected method keeps its reason.
3. **Compose.** Steps chain into pipelines, and pipelines into larger ones, with a check that each output fits the next input.
4. **Write once, render anywhere.** Each idea is stored once, with math, a shapes-and-units contract and code in as many languages as it needs. Courses, campaigns, decision records and docs are generated from it.
5. **Serve four uses.** The same source lets a maintainer store and document, a student learn and apply, a consultant decipher and advise, and a researcher critique and improve.
6. **Improve with use.** Whatever fails to parse or select becomes a finding, and reviewed findings change the vocabulary.
7. **Stay small.** The top of the vocabulary is closed; growth happens underneath, and only on second use.
8. **Hold every claim to a source.** What the entries say of a method in the world (time, memory, accuracy) names where it comes from; the bench, a separate experiment, runs sentences on instances whose right answer is known, and what it finds comes back as claims.

## The design at a glance

A vocabulary and a syntax parse a problem into steps; selection picks a method for each and costs the whole chain on what the entries declare; what a bench found elsewhere is shown beside a plan as a caveat, never as a cost; four uses read the result.

```mermaid
flowchart TD
  V["Vocabulary<br/>nouns, properties, verbs, strategies, moods"] --> P
  S["Syntax<br/>rungs, connectives"] --> P
  Q(["a problem in words"]) --> P["Parse<br/>problem to clauses, plus what was dropped"]
  P --> X["Select<br/>a verdict per method per clause, then plans for the chain"]
  E(["Evidence<br/>bench runs the entries point at"]) -. caveats .-> X
  X --> D["Document"] & L["Learn"] & C["Decipher"] & I["Improve"]
  D -- new entries --> V
  I -- reviewed findings --> V
```

| Section | Covers | Objective |
| --- | --- | --- |
| Starting point: jejknowledge | what is reused, added and parked | all |
| The vocabulary, Layers of the vocabulary, Four books, How GeoStack fits, Knowledge areas | the words, how they are grouped, and the four kinds of knowledge they hold | 1, 7 |
| Languages | math, contract and code for each strategy | 4 |
| Syntax, Grain | rungs and connectives; how finely a word is split | 3 |
| Constraints, Selection, Decomposition | where constraints live, choosing methods, breaking problems down | 1, 2, 3 |
| Rules against bloat, Entry format, Bench results in the entries, The knowledge base and the bench | keeping the vocabulary small, storing entries, recording what the bench found, what the knowledge base, the bench, the stack and the courses each hold | 4, 7, 8 |
| Four uses, Views | who uses it and what they see | 4, 5 |
| Continuous improvement | how findings change the vocabulary | 6 |
| What exists, Gaps, Next steps, Open questions, Decision log | what is built, what comes next and what is settled | — |

## Starting point: jejknowledge

[jejknowledge](https://github.com/jejjohnson/jejknowledge) already answers one step of a problem: given a noun with its properties, a verb and the question asked, it picks the method.
What it lacks is a way to chain steps.
It records a pipeline as several unrelated problems, and its own spec notes that this loses the hard part.

jejknowledge stores the same things under plain keywords.
This doc pairs each grammar name with its keyword and drops the registry codes.

| Grammar name | Keyword |
| --- | --- |
| knowledge area | category |
| noun | shape |
| adjective | property |
| verb | action |
| adverb | strategy |
| language | notation |
| mood | demanded answer |
| principle | unit of mastery |
| method selection | selection |

**Kept from jejknowledge:** method selection with one verdict per method, the residue check, keeping rejected methods, and the three causes of a dead end.

**Added here:** syntax (the role ladder and connectives), the check between chained steps, and a layered lexicon that GeoStack fills in for geoscience.
Its three uses (teaching, consulting, research) are kept, and documenting is added as the first.

**Parked:** the learner model (belief tracking per learner) and the twelve-discipline atlas.
They are about 700 lines of spec over an implementation with four questions and eight concepts, and none of the eleven sentences needed them.

## The vocabulary

Every word belongs to exactly one part of speech.
A word that passes no membership test stays out.

| Part | Keyword | Membership test | Examples |
| --- | --- | --- | --- |
| Noun | shape | has a state you can store and index | sequence, set, grid field, point set, graph, quantity |
| Adjective | property | changes which strategies are allowed; its value is declared on the problem | Gaussian noise, a declared prior covariance, a known wind direction |
| Verb | action | an intent with no method and no cost | estimate, transform, invert; narrower: map, retrieve, detect |
| Adverb | strategy | a method: a committed way of doing a verb, with a contract, costs and what it needs | by optimal interpolation, by a matched filter, by a threshold mask |
| Mood | the question asked | its kind, what counts as a good reply, and by how much | a value with a calibrated interval; yes or no with at most one false alarm in a hundred |
| Connective | — | builds a phrase out of phrases | then, for each, given, until |
| Principle | unit of mastery | a statement true of the world that explains why a method works or fails; one idea a learner holds or doesn't | sampling adequacy, the detection limit, units bookkeeping |

Every word is also filed under a category (a knowledge area, below), for browsing only; categories play no part in selection.

**A strategy is a method, and nothing else.**
A strategy is one method with one verb.
Its settings are a field inside it, and its `rung` says how big it is (Syntax, below).

**A mood has three parts: a question kind, a requirement and parameters.**
The kind is one of eleven questions (yes or no, which ones, how much, how much and how sure, and so on).
The requirement says what counts as a good reply, and the parameters say by how much.

```yaml
# clause detect_plume
question: {kind: boolean, requirement: false_alarm_rate_at_most, params: {rate: 0.01}}
```

The mood matters because the same noun and verb asked as a different question allow different strategies.
"Map sea level" as a best guess and as a map with calibrated errors are two moods, and plain 4D-Var serves only the first.

**A named method is a word to translate, not a basic word.**
"Matched filter", "integrated mass enhancement" and "4D-Var" are names people hand over, and each hides several steps and choices.
In the knowledge base such a name is an alias for a phrase: an entry that lists its `steps`, each of which is an entry, and a `hides` field that says what the name does not.
The validator refuses a step that has no entry.

```yaml
id: ime_flux
aliases: [integrated mass enhancement, IME]
steps: [masked_sum, extent_along_direction, steady_mass_balance]
hides: >-
  That the last step is an inversion, not an integral: it assumes the plume is steady ...
```

## Layers of the vocabulary

The vocabulary is layered from general to specific.
Each layer only narrows the one above it: a domain word is a compound of general words, and nothing below can add to the core.
GeoStack is not a layer of its own; it is one domain plus one implementation (next section).

| Layer | Holds | Membership test | Examples | Changed by |
| --- | --- | --- | --- | --- |
| Core | the closed lists: eleven verbs, nine noun kinds, eleven kinds of question, twelve criteria, five connectives | needed in every field | estimation, inversion; set, graph, grid field, quantity; a value with its uncertainty | research, after review |
| General | narrower words that scientific computing in any field uses | makes sense to a numerical analyst who has never seen Earth data | map, retrieve, detect; scalar grid field, decision; optimal interpolation, matched filter, threshold mask | research for new words; documenting for strategies under them |
| Domain | the words one field adds, mostly compounds of general words | needs the field to be understood | geoscience: hyperspectral scene, column enhancement, plume, along-track sea level | research for new words; documenting for examples |
| Implementation | what one software stack provides: which function implements which strategy, at which commit | names a repo, file and line | GeoStack: `plumax.geo.IMEEstimate`, `vardax`, `radtrax`, `kernellib` | documenting |

The validator enforces the direction: an entry may build only on its own layer or a more general one.

### Applications inside a domain

The domain layer is split by application, each in its own folder under `domain/geoscience/`: six so far, `methane/`, `ocean/`, `extremes/`, `floods/`, `catalogue/` and `geoapps/`.
An application holds its nouns, its domain strategies, its clauses and its sentences.
Nouns that several applications use, such as the grid a map is asked on, are filed one level up, for the whole field.

One rule keeps the split honest: an application may not build on another application.
What two applications have in common has to be a general word, so reuse between them is forced through the general layer and can be counted.

```text
map_xch4 (methane) builds on sla_field, which belongs to ocean      ← refused by the validator
```

`python -m geokb reuse` counts, for each sentence, what it reaches and where that is filed.
The methane column map was written to test this, by asking of methane what the sea level sentence asks of the ocean. For the first seven sentences:

| Sentence | Entries it reaches | General strategies it reaches | Of those, also serving another application |
| --- | --- | --- | --- |
| estimate a methane flux | 63 | 17 | 2 |
| detect a plume | 45 | 13 | 2 |
| map sea level | 49 | 13 | 8 |
| map a methane column | 31 | 5 | 5 |
| find heatwaves | 39 | 5 | 1 |
| estimate a return period | 65 | 13 | 2 |
| rank facilities | 43 | 7 | 1 |

The column map needed no new strategy and no edit to an existing one: it added seven nouns and two clauses, all its own.
The heatwave sentence, from a third application, reaches 39 entries and five general strategies. One of the five already served methane: the step that joins marked cells that touch, written for plume detection.
The return period sentence, also from extremes, takes two steps from the ocean's assimilation: the downhill update and the error from the curvature, which a likelihood fit uses unchanged once their dims are a symbol.
It also reuses two methods of the heatwave sentence, the quantile and the comparison, which this count does not show because both sentences belong to one application.
The facility ranking sentence has no field in it: its nouns are tables, written as compounds of columns that share a dim.
It reuses the unit conversion of the flux sentence, on facilities in place of cells, and `group by` a third time.
With all six applications, on 11 Dec 2026:

| Application | Sentences | General strategies its plans reach | Of those, also serving another application |
| --- | --- | --- | --- |
| ocean | 43 | 83 | 33 |
| methane | 40 | 88 | 52 |
| extremes | 19 | 39 | 17 |
| geoapps | 12 | 17 | 5 |
| floods | 11 | 22 | 14 |
| catalogue | 5 | 12 | 4 |

Across the whole general layer, 61 of 208 strategies serve two or more applications; 50 serve only the ocean, 36 only methane, 22 only extremes, 12 only geoapps, eight only floods and eight only the catalogue, and 11 are reached by no plan.

### General verbs

Each general verb is one core verb with a narrower intent, stored as `is`.
Selection matches a clause to strategies on the narrower verb, so a method for retrieving a column is not offered for assimilating an ocean state, though both invert.
A clause may also be written with a core verb, which then covers every narrower verb under it.

| Core verb | General verbs in use (strategies under each) | Strategies on the core verb itself |
| --- | --- | --- |
| Estimation | estimate statistics (16), map (7), fit a distribution (5), propagate uncertainty (5), regress (5), smooth (2), verify (2) | 2 |
| Transformation | observe (8), differentiate (7), transform coordinates (7), combine (5), decompose (5), convert units (4), encode (3), summarise a distribution (3), visualise (3), regrid (2), tile (1) | 3 |
| Inversion | quantify a source (4), retrieve (4), solve (4), assimilate (3) | 2 |
| Accumulation | aggregate (13), integrate (6) | 2 |
| Classification | detect (8), mask (6), cluster (3), decide (2) | 0 |
| Simulation | forecast (12) | 1 |
| Filtering | select (12) | 2 |
| Matching | track (2) | 15 |
| Ordering | none | 6 |
| Traversal | none | 6 |
| Flow | none | 2 |

Thirty-one general verbs exist, each added when a sentence needed it, and each used by at least two sentences (`tests/test_gaps.py`).
Ordering, traversal and flow have none, and fifteen of matching's seventeen strategies sit on the core verb itself, so a clause on any of them judges every method of that verb.

Two placements are easy to get wrong.
The matched filter is a retrieval, not a classification: it returns an amount in every pixel, not a label.
Turning a plume into a source rate is an inversion, not an accumulation: it recovers a cause from its effect through an assumed steady plume.

### Domain words are compounds

A domain noun is a general noun plus declared properties, or a compound of general nouns, not a new kind:

- a **column enhancement field** is a scalar grid field in ppm m;
- a **plume** is a column mass field together with the mask of its pixels;
- **along-track sea level** is values, their positions and their quality flags;
- a **plume detection** is a decision, one yes or no about a scene.

```yaml
id: plume
parts: {field: column_mass_field, mask: plume_mask}
main: field
```

Compound nouns also solve a problem of syntax: "then" hands one thing to the next clause, and some steps need two.

Domain strategies are compounds too, but the compound is rarely the one the name suggests.
Integrated mass enhancement reads like "an integral over a plume, times wind speed, divided by plume length".
Translated step by step it is a masked sum, a length, and a mass balance that is an inversion.
If a domain word can't be written as a compound, that is a finding: either a property is missing or the word is genuinely new.
Eddies and heatwaves were the open tests, because both are events in time, not shapes in space; both are now compounds of per-event parts (first step, peak, extent or lifetime) that share an event dim.

## Four books

The layers sort the vocabulary from general to specific; the books sort what the knowledge base holds by kind of knowledge.
A language has four kinds of book, and today the knowledge base is mostly a dictionary and a literature, with a small grammar, and encyclopedic claims mixed into the dictionary's entries.

- **Grammar** is the rules for combining words: the parts of speech (verb, noun, property, clause, connective, question), how clauses build a sentence, preconditions acting as agreement rules, and selection acting as the parser. It is small and closed, and changes only when a researcher shows, through review, that something cannot be said.
- **Dictionary** is one entry per word: what the name hides (its meaning), its notations in TeX, NumPy, JAX and the rest (its translations), its preconditions (usage notes) and its links to the stack (cross-references). It is large and open, and the maintainer adds to it. An entry is attested when a sentence uses it or a chapter teaches it.
- **Literature** is what has been said in the language: the sentences, the applications they belong to, the course chapters, and the papers a consultant parses into the language. Parsed and stored with their plans, it is a treebank: a corpus where every text carries its grammatical analysis.
- **Encyclopedia** is what is true about the things the words name, in the world. "IME adds up the excess mass over the plume and divides by a length" is a dictionary definition; "IME reads 13 to 21 % low on a steady plume seen through a linear spectrometer" is an encyclopedic fact, and so is "IME's accuracy is about 0.5", whoever wrote it. Every claim has a source, a scope (the conditions under which it holds) and a date, and it can be wrong in a way a definition cannot.

| Book | In the knowledge base on 11 Dec 2026 | Changed by |
| --- | --- | --- |
| Grammar | six parts of speech, clause and sentence structure, preconditions, selection | the researcher, through review |
| Dictionary | 210 strategies, 467 nouns, 42 verbs, 39 properties; every strategy says what its name hides and has an equation and code; 199 strategies are attested | the maintainer |
| Literature | 130 sentences in six applications; 3 strategies taught in a built chapter | anyone who brings an application, a course or a paper |
| Encyclopedia | 608 claims about methods: 404 illustrative, 88 that depend on the data, 49 derived, 41 measured, 7 cited, 12 from the bench, 1 code default, 6 not said | evidence: papers and the bench, each with its scope |

```mermaid
flowchart TD
  A["Applications, courses<br/>new problems, chapters, papers to decipher"] -->|parsed into sentences| L["Literature<br/>sentences with their parses: a treebank"]
  B["Bench and studies<br/>experiments at a named rung, published results"] -->|scoped claims| E["Encyclopedia<br/>claims with a source, a scope and a date"]
  L -->|attests each entry| D["Dictionary<br/>one entry per word, cited by the literature using it"]
  L -->|what fails to parse, after review| G["Grammar<br/>parts of speech, clauses, preconditions, selection"]
  E -.->|claims about an entry| D
```

Literature drives the language side: it attests dictionary entries and, through review, forces changes to the grammar.
Evidence drives the encyclopedia, whose claims point at the entries they are about without becoming part of them.
The bench is not a fifth book: it is a laboratory that produces encyclopedic facts about one world at a time (The knowledge base and the bench, below).

Each book is useful in a different way, and none in proportion to its size.
The dictionary is the most used day to day (library docs, agents choosing a function, students looking up what a name hides), and its value grows with attestation, not with entries.
The grammar is the most valuable and the least visible: it lets a sentence nobody wrote before still parse and select, and it is what selection, agents and the planner run on, which is why it moves slowly.
The literature is what makes the knowledge base useful to a consultant or a student, since worked examples are how people learn a language and recognise their own problem; it has grown fastest, and the encyclopedia is now the thinnest in substance, with 404 of its 608 claims illustrative.
The encyclopedia is what decision makers want most and the most dangerous to get wrong: facts go stale, hold only under their conditions, and an idealised one reads like a guarantee.

## How GeoStack fits

GeoStack is the geoscience domain plus one implementation of it.
Its own package layers already follow the lexicon's layers, which gives a direct test of the stack's architecture.

| GeoStack layer | Libraries | Implements words from | Example |
| --- | --- | --- | --- |
| Core | gaussx, functax, integrix, kernellib, argminax, filterax, vardax, pipekit, and others | the general layer | Gaussian linear algebra in gaussx; variational assimilation in vardax; pipelines in pipekit |
| GeoNumerics | gridax, geophysix, spectraldiffx, diagnostix, radiomax, tracerax | general strategies on geophysical grids | finite differences and spectral derivatives on a model grid |
| GeoStack | geotoolz | domain nouns as containers | a grid field is `GeoArray`, a swath `GeoSwath`, a point set `GeoPoints` |
| GeoModels | plumax, radtrax, sesmax | domain strategies | a Gaussian plume model in plumax; a radiative-transfer forward model in radtrax |
| Apps | geoapps | domain sentences run for users | the methane monitoring and attribution pipeline |

GeoStack's three campaigns (methane, land extremes, ocean surface) are the domain's example sentences, and its courses are views over the general and domain layers.

**The rule this gives the stack.**
A library may only implement words from its own lexicon layer or above.
A Core library that imports a GeoNumerics library is implementing a general word with a domain dependency, which is a layering error.
The tech-stack review found three such imports (kernellib and filterax import geophysix; filterax and vardax import diagnostix), so the lexicon turns an existing loose end into a checkable rule.

## Knowledge areas (categories)

The vocabulary splits into regions by part of speech and by where the thing lives: in memory for one call, or at rest and at scale over time.

|  | Nouns | Verbs |
| --- | --- | --- |
| In memory, one call | Data structures | Algorithms |
| At rest or at scale, over time | Databases | Orchestration |

| Area | Holds | Rungs | Seed words |
| --- | --- | --- | --- |
| Data structures | nouns and adjectives in memory | ⓪ | array, grid field, swath, point set, graph, tree, sparse matrix, Kronecker operator; sorted, gridded, low-rank, symmetric positive definite |
| Algorithms | verbs and adverbs in memory | ①–④ | sort, search, solve, factorise, interpolate, filter, optimise; iteratively, recursively, preconditioned |
| Databases | nouns at rest, and the verbs that only apply to stored nouns | ⓪ at rest | table, catalog, chunked store, index, partition, version; query, join, append; partitioned, versioned, spatially indexed |
| Orchestration | mostly connectives at scale | above ⑥ | schedule, fan out, backfill, cache; for each partition, when new data arrives, retry until done |
| Engineering | the rules for writing words down | all | one role per name, naming, tests, versions, deprecation |

Many words exist in more than one area.
"Sort" in memory is "order by" at rest; "map" in an algorithm is "fan out" in orchestration; "index" is both a data structure and a database object.
These are one word with a scale adverb ("at rest", "distributed"), not separate entries.
That keeps translation between areas inside the grammar.

(design-knowledge-base-seeds)=
### Seeds from the courses

The four areas are also four courses, the stack has eight more, and each course names the fundamental methods of its subject before any sentence here needs them.
Such a method enters as a **seed**: a strategy with `status: seed`, the `courses` that teach it (course, chapter and the chapter's subject as its `family`), and the `scales` it lives at (`in_memory`, `at_rest`, `distributed`).

A seed is written like any strategy: a summary, what the name hides, a contract, a mood, costs, a line of code and an equation.
It differs in three ways.

- **Selection does not see it.** A seed is not a candidate for any clause, so adding seeds changes no verdict and no plan.
- **It has no measurement.** It was written from textbook knowledge. Each seed has since been looked for in the stack, and has a link to code that was read or a recorded search that found nothing; none was run through that code.
- **The mark comes off when a clause binds it.** The validator reports a seed that a clause uses, and from then on the second-use rule applies to it as to any other strategy.

The first batch was 48 seeds: 25 from Algorithms, 10 from Data structures, 7 from Databases and 6 from Orchestration, counting each once under the course that taught it first.
Five words that two courses teach at two scales are one entry each, as the paragraph above requires: a hash join is `hash_lookup` at rest, a recursive query is `breadth_first_search` at rest, a roll-up is `group_by_aggregate` over a hierarchy, a chunked read and partition pruning are `range_pruning`, and a streaming aggregation is `map_reduce` with one worker.
Checkpointing a long run and filling one region from a seed cell got no entry: the first is a way of running `model_trajectory`, and the second is `connected_components` for one component.

The second batch was 56 more, from the other courses: 24 from Numerical methods (most of them shared with Maths and Operators), 11 from Geospatial foundations, 7 from Scientific ML, 5 from Operators, 4 from Mathematical modelling, 4 from Visualisation and 1 from Engineering.
Maths and Geo apps seeded nothing of their own: what they teach is already an entry, and those entries name them among their courses.
Engineering seeded one, as the table above expects: it holds the rules for writing words down, and few methods.
With this batch, 44 of the 59 strategies that came from sentences also say which course teaches them; they stay ordinary strategies, with no seed mark.

The first eight seeds were bound by four short sentences (sections 8 to 11 of [knowledge_base_sentences.md](knowledge_base_sentences.md)), which leaves 96; a ninth, `range_pruning`, was bound later as a step of a named method.
Four of the eight had their contract changed as they were bound: a contract written from a textbook says what the method computes, and leaves out what it has to be told (the reference level of a change detector, the box a box search is asked about).
So a seed's contract is a draft until its first binding, and changing it then is expected.
Every other seed has been bound since, by the course batches of 10 and 11 Dec 2026 and last by the twenty-seven sentences of the last seeds (sections 103 to 129 of the same page), so no strategy is a seed now; the mark stays for the methods a course adds later.

Three things the courses teach did not fit and were left out: retrying a failed task, a transaction, and a schedule.
None of them is a method for a verb; they are closer to connectives, which is the open question on code-only detail below.

## Languages

Every strategy has one math entry, one contract of dimensions and units, and any number of code entries (notations): NumPy and SciPy, JAX, SQL, Rust, and whatever comes next.
Math says what it is.
The contract says what goes in and comes out.
Each notation is one way to write it, and every notation must honour the same contract.
The mood is not a language: it is an input that picks the strategy.

Worked entry: *map sea level by optimal interpolation* (verb: map, under Estimation).
Symbols, with shapes for $N$ grid cells and $M$ observations: $\boldsymbol{\mu}_x \in \mathbb{R}^{N}$ is the prior mean of the field, $\mathbf{y} \in \mathbb{R}^{M}$ the observations, $\mathbf{H} \in \mathbb{R}^{M \times N}$ the observation operator that samples the grid at the observation points, $\boldsymbol{\Sigma}_x \in \mathbb{R}^{N \times N}$ the prior covariance, $\boldsymbol{\Sigma}_\varepsilon \in \mathbb{R}^{M \times M}$ the observation-error covariance, $\mathbf{G} \in \mathbb{R}^{N \times M}$ the gain and $\boldsymbol{\mu}_{x \mid y} \in \mathbb{R}^{N}$ the posterior mean.

$$
\mathbf{G} = \boldsymbol{\Sigma}_x \mathbf{H}^\top ( \mathbf{H} \boldsymbol{\Sigma}_x \mathbf{H}^\top + \boldsymbol{\Sigma}_\varepsilon )^{-1}
$$

$$
\boldsymbol{\mu}_{x \mid y} = \boldsymbol{\mu}_x + \mathbf{G} ( \mathbf{y} - \mathbf{H} \boldsymbol{\mu}_x )
$$

| Language | Entry |
| --- | --- |
| Math | the two equations above |
| Contract | observation values (obs), observation locations (obs, coord), grid locations (cell, coord) → mean (cell), variance (cell); values in the field's units, variance in those units squared |
| NumPy and SciPy | `K_gX @ solve(K_XX + noise * eye(M), y)` |
| JAX | the same line with a lineax solve, so it traces under `jit` and differentiates |
| SQL | none: dense linear algebra has no natural SQL form |

The contract is written on arrays with free unit symbols, such as `{value}` and `{length}`, so that one strategy serves sea level in metres and any other field.
The clause that uses it fills the symbols in (Selection, below).

The verb "map" has a math entry too, but only a signature: from observations on a point set to a field on a grid.
The equation belongs to the strategy.

A missing notation is information, not a gap to fill: it says which languages suit which strategies.
The pattern runs the other way too.
"Average sea surface temperature by region" (Accumulation) is natural in SQL (`GROUP BY`), pandas, xarray and Polars, and awkward in raw JAX.

**Notation follows scale.**
In memory is NumPy or JAX; at rest is SQL or DuckDB; served to users is Rust or TypeScript.

**Translations are checked, not trusted.**
Two notations of one strategy must give the same output on the same input, within a tolerance set by the contract.
The bench in geobench checks two today: the methane chain runs its steps through radtrax and plumax, and the sea level bench runs its mapping step through kernellib and gaussx, and tests compare each with the NumPy notation.
Most strategies still have a single NumPy line.

**One meaning, many forms.**
The knowledge base has one language, and it is about meaning; Python, C++, TeX and SQL are notations, and they are about form.
A matched filter is one concept, a whitened projection of each pixel's residual onto a target signature, and it can be written as an equation in TeX, a solve in JAX, a loop in C++ or a paragraph in English.
Linguists draw this line between meaning and form, and machine translation builds on it with an interlingua, one representation of meaning that every language is translated into and out of; the knowledge base plays that role.

```mermaid
flowchart TD
  M["The language: meaning<br/>matched filter: a whitened projection onto a target;<br/>needs independent errors"]
  M --> T["TeX<br/>scene as Y ∈ ℝᴺˣᶜ<br/>ŵ = Σ⁻¹t / tᵀΣ⁻¹t"]
  M --> J["JAX<br/>scene as Array[cell, channel]<br/>lx.linear_solve(Σ, t)"]
  M --> C["C++<br/>scene as a 2-D mdspan<br/>cov.llt().solve(t)"]
  M --> S["SQL<br/>scene as a table of pixel rows<br/>no natural form"]
```

Each notation needs a binding for the nouns (a noun as a type) and a spelling for the steps.
That gives two kinds of rule, and their names are kept apart.
**Grammar** is how concepts combine: a verb takes a noun with certain properties, and a precondition must hold for a strategy to apply; it decides whether a plan means something, and belongs to the language.
**Syntax** is how symbols are arranged: indentation in Python, templates in C++, `\frac` in TeX; it decides whether a text is well formed in its notation, and belongs to each notation.
A program can be well formed and still say something the grammar forbids, such as a matched filter on a scene whose errors are not independent; that is the gap the knowledge base exists to close.

| Piece | Is | Lives in |
| --- | --- | --- |
| The concept | meaning: what a strategy is, its steps, its preconditions | a dictionary entry |
| Its spellings | form: the same concept in TeX, NumPy, JAX, SQL, C++ | the entry's `notations` |
| Bindings | how a noun becomes a type in each notation: a scene as a JAX array or an xarray DataArray, a catalogue as a SQL table, a field as a C++ `mdspan` | a glossary per notation (proposed; see Open questions) |
| Each notation's own syntax and idioms | einx rather than `.T`, a solve rather than an inverse, macros in MyST | the style guides (`style-python`, `style-math`, `style-code-sketch`), not entries |
| Real programs | texts written in a notation | the stack: literature in that notation, linked from the entries |

Translation is not one to one.
Some concepts have no natural form in some notations (a matched filter in SQL), and some features of a notation have no word in the language (C++ templates, Python decorators).
The language needs a notation's feature only when it changes meaning or cost (precision, memory layout, laziness, parallelism), and those sit with the system constraints.
In this design *language* means the knowledge base's own language only; Python, C++, TeX and the rest are *notations* everywhere.

## Syntax: rungs and connectives

Parts of speech say what kind of word something is; the rung says how big a phrase it is.
The two are separate axes.
Rungs and connectives are the syntax jejknowledge was missing.

| Rung | What it is | Stored as | Takes |
| --- | --- | --- | --- |
| structure | a thing the others act on | a noun with properties | — |
| primitive | one equation, no state | a strategy with no steps | arrays |
| algorithm | several primitives joined by connectives | a strategy with `steps` | arrays |
| model | a method that carries fitted state | a strategy that needs a trained or fitted object | arrays |
| step | one method applied to real things | a clause: a verb, an input noun, an output noun and a mood | nouns |
| recipe | steps joined by connectives | a sentence, with its parses | nouns |
| orchestration | when and where recipes run | not designed yet | recipes |

Settings are not a rung.
A threshold has no meaning apart from the method it tunes, so settings are a field of the strategy.

**Connectives** build a rung out of lower rungs.

| Connective | Symbol | What the validator checks at the join | Example |
| --- | --- | --- | --- |
| then | ∘ | the output noun of one clause is the input noun of the next | retrieve, then convert, then mask, then quantify |
| given | \| | the noun is supplied by the sentence | quantify the flux given the wind |
| for each | map | the phrase's input is one element of the collection | for each satellite, select the valid tracks |
| group by | map over groups | every binding in the phrase groups by the same key, and the key is a noun the clause reads | for each day of the year, find the threshold; for each heatwave, summarise it |
| until | fixed point | the phrase's output is its own input | iterate until the cost stops falling |

Orchestration connectives (when new data arrives, retry, backfill) are named in the knowledge areas and not yet entries.

**Rules.**

1. **Calls go down only.** An algorithm contains primitives and algorithms below it; a recipe contains steps.
2. **A recipe of recipes is a recipe.** Sentences nest; that is the recursion. No sentence has used it yet.
3. **Arrays below the step, nouns from the step up.** Strategies are written on arrays. A clause connects a strategy to real things through a **binding**: which noun feeds which slot of the contract, and what the free units are here.
4. **Settings stop at the clause.** A binding may fix a strategy's settings for its clause; a sentence never does.
5. **One role per name.** Every public name in code sits on exactly one rung.

```yaml
# clause retrieve_column: the matched filter knows nothing about methane, the binding does
bindings:
  matched_filter:
    inputs:  {samples: hyperspectral_scene, target: unit_absorption_spectrum}
    outputs: {amount: column_enhancement_field}
    units:   {signal: "uW cm-2 sr-1 nm-1", amount: "ppm m"}
```

**A contract's dims may be symbols, and a binding says what they stand for.**
Units already worked this way; dims did not, so every strategy was written for `[cell]` or `[obs]` and none could take a field over time.
A binding has three ways to fit a strategy to a noun's dims.

| Field of the binding | What it says | Example |
| --- | --- | --- |
| `dims` | what a symbol in the contract stands for here | an element is a cell on a day: `{element: [time, cell]}` |
| `lifted_over` | dims the strategy is applied along independently, which its contract does not mention | a run of days is found in each cell alone: `[cell]` |
| `grouped` | the elements along some dims are split into groups by a key; an argument that holds those dims is one group's members, and any other holds one value per group | the days are grouped by day of the year: `{dims: [time], by: calendar_day, as: calendar_day}` |

```yaml
# clause estimate_heat_threshold: a quantile knows nothing about calendars, the binding does
bindings:
  empirical_quantile:                 # contract: values [{sample}] → quantile []
    inputs:  {values: daily_temperature}        # noun dims [time, cell]
    outputs: {quantile: heat_threshold}         # noun dims [calendar_day, cell]
    dims: {sample: [time]}
    lifted_over: [cell]
    grouped: {dims: [time], by: calendar_day, as: calendar_day}
```

The validator works out the dims each noun must have and compares: `values` is one group's days in one cell, so the noun is `[time, cell]`; `quantile` is one number per group, so the noun is `[calendar_day, cell]`.
`group by` in a parse and `grouped` in a binding say the same thing at two levels, and the validator refuses one without the other.

Four rules follow from lifting.

1. **Dims are names.** Their order carries nothing, and the validator compares them as a set.
2. **An input may lack the lifted dims.** It is then the same for every element along them: the level whose return period is asked is one number, whatever the draw.
3. **Lifting multiplies the cost.** A strategy lifted over cells runs once per cell, so its time and memory are multiplied by the size of the dim, which the sentence has to give.
4. **A point method applied to every draw answers with a distribution.** A fitted model is kept as draws of its parameters. A method that reads one set of parameters and gives one answer, lifted over the dim `draw`, gives one answer per draw, and that is an interval with no error formula assumed.

```yaml
# clause read_block_return_period: the method gives one number; the clause asks for an interval
bindings:
  gev_return_period:                  # satisfies: point_value / best_estimate
    inputs:  {parameters: gev_fit, level: reference_level, covariate: epoch_years}
    outputs: {period: return_period_estimate}   # noun dims [epoch, draw]
    dims: {epoch: [epoch]}
    lifted_over: [draw]               # so it answers distribution / calibrated_interval
    sizes: {p: 4, draw: 4000}
```

**A binding may state a cost of its own.**
Multiplying by a conversion factor is exact; the 3 % error of the column conversion is the air density's, which the factor assumes.
So the error is written on the binding that sets the factor, under `costs`, and the same strategy converts hours to years with none.

**A table is a compound of columns.**
A table is not one noun with a `[record, field]` shape, because its fields have different units.
It is a compound noun whose parts are columns that share a dim: `facility_register` is `facility_locations` in m and `reported_emissions` in t/yr, both over `[facility]`.
A group key can then be one column, `attributed_plumes.facility`.

There are two kinds of leaf, on different axes.
A primitive is where *computation* bottoms out.
A principle is where *understanding* bottoms out.
Every strategy lists the principles it requires.

**What "then" cannot say.**
It passes one noun along a straight chain.
A problem whose steps branch and rejoin needs a connective that does not exist yet; compound nouns have covered every case so far.

## Grain

Parts of speech say what kind of word something is, and rungs how big a phrase is.
Grain is how finely a word is split, and it changes with the level a sentence speaks at.

**Noun or property depends on the sentence.**
The same thing is a noun when a clause takes it in or hands it on, and a property when the sentence only declares a fact about it that rules methods in or out.
In the flux sentence the wind is a noun: it is given, with its uncertainty, and a step multiplies by its speed.
"The wind direction is known" is a property, a fact that admits a method.
The direction itself is a part of the wind noun, because a step reads it: the cross-sectional flux to place its transects, the mass enhancement to measure the plume's length.
In a sentence that estimates the wind, the wind would be a field with properties of its own, such as its height and averaging time.

**The rule for how fine to go:** split a noun into parts only as far as some clause needs those parts.
Grain is separate from scale (in memory or at rest), which the knowledge areas cover.

**Grain is a hierarchy, and the grammar unfolds it from both sides.**
A method unfolds through its `steps`, and a noun through its `parts`.
At each level a reader sees only what that level's clauses read; the rest is implied, carried inside a name.

| Level | What is said | What happens to the wind |
| --- | --- | --- |
| sentence | estimate the flux of a plume | implied: one of the things given |
| clause | quantify the flux, given the wind | a noun, handed over whole: `wind_estimate` |
| method | cross-sectional flux | its two parts are read: `wind_estimate.direction` places the transects, `wind_estimate.speed` scales the flux |
| a sentence of its own | estimate the wind over the plume | a field, with height, averaging time and a source |

```yaml
- id: wind_estimate
  part: noun
  parts: {speed: wind_speed, direction: wind_direction}
  main: speed
```

Moving down a level is the same act on both sides: unfold a name into what it stands for.
A level exists only when some sentence speaks at it, which is the second-use rule applied to grain.
The last row of the table has no entries yet, because no sentence estimates the wind.

## Constraints

A constraint is never a word of its own.
Each one attaches to exactly one place in the grammar, decided by two questions: who states it, and what it limits.

| Kind | Stated by | Limits | Lives on | Keyword | Example |
| --- | --- | --- | --- | --- | --- |
| Fact about the data | the problem | the noun | an adjective | property value | errors are Gaussian; the grid is uniform; concentrations are positive |
| Demand on the answer | the problem | the result | the mood | demanded answer parameters | error below 2 cm; output non-negative; delivered daily |
| Requirement of a method | the method's author | when it may be used | the adverb | strategy preconditions | optimal interpolation needs a declared covariance, and Gaussian noise if its variance is read as an interval |
| System budget | the user or client | time, accuracy and other costs of the answer | the sentence | budgets on criteria | results within an hour; a flux within 25 % |
| Capacity | where it runs | what is available | the platform | platform fields | 16 GB of memory, no GPU, Python only |
| Agreement between steps | the syntax | each join | the connective | compatibility check | same frame, same grid, same units |

**Hard and soft.**
A hard constraint filters: a strategy that breaks one gets a verdict (wrong answer, undetermined, unbound or infeasible) and is out.
A soft constraint ranks: it adds to a strategy's cost but leaves it allowed.
The same physical fact can be either.
Take a methane enhancement $\mathbf{x} \in \mathbb{R}^{N}$ on $N$ pixels, observations $\mathbf{y} \in \mathbb{R}^{M}$, an observation operator $\mathbf{H} \in \mathbb{R}^{M \times N}$, an observation-error covariance $\boldsymbol{\Sigma}_\varepsilon \in \mathbb{R}^{M \times M}$ and the cost $\mathcal{J}(\mathbf{x}) \in \mathbb{R}$.
As a hard demand on the answer, positivity means the strategy must solve

$$
\mathcal{J}(\mathbf{x}) = ( \mathbf{y} - \mathbf{H} \mathbf{x} )^\top \boldsymbol{\Sigma}_\varepsilon^{-1} ( \mathbf{y} - \mathbf{H} \mathbf{x} )
$$

$$
\mathbf{x}^\star = \mathrm{argmin}_{\mathbf{x} \ge \mathbf{0}} \ \mathcal{J}(\mathbf{x})
$$

and an unconstrained least-squares fit is rejected as a wrong answer.
As a soft preference, it becomes a penalty or prior inside a strategy, and the unconstrained fit is only ranked lower.

### System constraints

Memory, speed, accuracy and the like are system constraints.
They work the same way everywhere: every strategy declares its **costs** on a short, closed list of criteria, as functions of the problem's sizes (N grid cells, M observations, T time steps), and the problem declares **budgets** on the same criteria.
Selection compares the two: a cost over a hard budget makes the strategy infeasible, and within budget the costs rank it.

Twelve criteria are declared, in three groups, and two are derived.
The list is closed, like the eleven verbs: a new criterion is a deliberate decision, not something a single problem adds.

| Group | Criterion | A strategy declares | A budget says | Over "then" | Over "for each" |
| --- | --- | --- | --- | --- | --- |
| Resources | Time | run time as a function of size, e.g. O(N³) for a dense solve | results within an hour | adds | multiplies by the count, divides by workers |
| Resources | Memory | peak memory, e.g. O(N²) for a dense covariance | 16 GB per machine | the larger peak, if steps run one at a time | multiplies by workers |
| Resources | Storage | bytes kept at rest, intermediates included | under 2 TB for the archive | adds what is kept | multiplies by the count |
| Resources | I/O | requests to the store, each taking the platform's seconds per request | at most 10 000 requests | adds | multiplies by the count |
| Resources | Latency | the whole wait before the answer is ready, if it waits | within a day of the overpass | adds | multiplies by the count |
| Resources | Human effort | hours a person spends, labelling or reviewing | eight hours of labelling | adds | multiplies by the count |
| Quality | Accuracy | error bound or approximation order | SSH error below 2 cm | propagates; needs an error model | unchanged |
| Quality | Stability | sensitivity to conditioning and precision | stable in float32 | the weakest step | unchanged |
| Quality | Robustness | behaviour with gaps, outliers and missing values | tolerates 30% cloud cover | the weakest step | unchanged |
| Guarantees | Reproducibility | deterministic or not | bit-for-bit reruns | every step must be | every run must be |
| Guarantees | Differentiability | gradients available or not | gradients for training | every step must be | every run must be |
| Guarantees | Splittability | the dimensions it can be split along, such as tiles, time or ensemble members, or whether it streams | runs larger than memory | the intersection of the steps' splits | sets how "for each" can run in parallel |
| Derived | Money | — | under €200 a month | computed from time, storage and I/O at the platform's prices | computed |
| Derived | Energy | — | a carbon budget | computed from time on the platform's hardware | computed |

Money and energy are never declared by a strategy, because they depend on where it runs.
They are computed from the resource criteria and the platform's prices and hardware.

Left out on purpose: maintainability and code quality (engineering rules, not selection), and data freshness ("within three hours of the overpass" is a time budget on the whole pipeline, measured from the data's arrival).

**Costs compose through the syntax.**
Because each connective has a rule for each criterion, a whole pipeline's time, memory and accuracy can be computed from its steps and checked against the budget.
A pipeline can then fail its budget even when every step passes its own, which is exactly the kind of finding a step-by-step check misses.

**Correctness has two halves.**
Whether the answer is the right *kind* of answer is the mood's requirement, and breaking it is a wrong answer, never a cost.
*How* accurate it is sits on the accuracy criterion, as a budget.

**Capacities live in the platform.**
A budget says what the answer may cost; the platform says what is available: memory per machine, accelerators, languages, how many workers.
"Fits in memory" is a relation between the data's size and the machine, not a property of the data.
So the platform is an entry of its own, named by the sentence, and "fits in memory" is a check of a strategy's memory cost against it.
A platform's memory and rate are per worker. A strategy has all its workers only if it spreads over them: if its guarantees name a dim it splits over, or a clause runs it once per element of a lifted dim; otherwise it has one. A sentence may name other platforms under `also_on`, and selection runs it on each, so that a plan ruled out by one machine's memory is shown as the chosen one on another.
The choice of notation falls out of the platform too.

In grammar terms: adjectives describe nouns, mood parameters qualify the question, preconditions belong to adverbs, budgets and the platform are the setting of the sentence, and the compatibility check is agreement between its parts.

## Selection

Selection has two stages, because a chain can break a budget that every step meets on its own.

**Stage one: a verdict per strategy per clause.**
Before it, the residue check rejects a parse whose answer needs a fact the parse dropped.
Then every strategy whose verb matches the clause's gets exactly one verdict, checked in this order.

| Verdict | Meaning |
| --- | --- |
| wrong answer | it has no mood with the clause's question kind and requirement, or a precondition of that mood is violated |
| undetermined | a precondition reads a property the sentence left unknown |
| unbound | it could answer, and the clause has no binding from its nouns to the strategy's contract |
| infeasible | its declared time or memory is over the budget or the platform on its own |
| admitted | none of the above |

A step that cannot answer a question by itself is not a candidate: a strategy with no moods, such as a masked sum, is never offered for a clause.

What a strategy needs depends on the question, so preconditions are listed per mood.
Optimal interpolation as a best linear estimate needs a covariance; only reading its variance as a calibrated interval needs Gaussian noise.

Verdicts for the last clause of the methane sentence:

| Strategy | Verdict | Reason |
| --- | --- | --- |
| mass enhancement | admitted | wind direction and wind uncertainty are declared |
| cross-sectional flux | admitted | the same |
| steady mass balance | unbound | it is a step inside the two above, with no binding of its own |

The rejected rows are kept: they become the edge-case lessons in a course and the trade-off record in a design review.
The verdict says which kind of "no" it is.
For a sea level map with calibrated errors, plain 4D-Var is a wrong answer, and 4D-Var with a Laplace posterior answers the question and is infeasible in the time given: "not possible" and "possible, and too costly here" are different things to tell someone.

**Stage two: plans for the whole chain.**
The admitted strategies are combined, one per clause, and each combination is costed through a rule per criterion.

$$
t = \sum_i n_i t_i
$$

$$
m = \max_i m_i
$$

$$
\varepsilon = \sqrt{ \sum_i \varepsilon_i^2 + \sum_g \varepsilon_g^2 }
$$

Here $t_i$, $m_i$ and $\varepsilon_i$ are the time, memory and relative error of clause $i$, $n_i$ is how many times it repeats inside a "for each", and $\varepsilon_g$ is the relative uncertainty of a given noun $g$, such as the wind.
These are defaults.
Adding errors in quadrature assumes they are independent, so a sentence can name another rule, and a new rule is one line of code:

```yaml
# in a sentence whose errors are not independent
compose: {accuracy: add}
```

Storage, requests, latency and human effort add over the chain, $r = \sum_i r_i$, and are checked only against the budgets a sentence states (`storage_bytes`, `requests`, `latency_seconds`, `human_effort_hours`).
A step that declares no cost on one of them counts zero, except for latency, where it counts its own run time: a step that does not wait is ready when it has run.
A request also takes time, the platform's `seconds_per_request` shared by the workers, so the same lookups are cheap on a local disk and dear on object storage.
A step whose cost depends on the data cannot be checked, and never rules a plan out.

Plans of all accepted parses are ranked together, feasible ones first and fastest first.
Two readings of one sentence can use different verbs, and a strategy has one verb, so "which method is best" is answered across parses, not inside a clause.

**Bench results are caveats, not costs.**
A plan is costed with what the entries declare and nothing else.
When the bench has run exactly that chain on a scenario of the same sentence, what it found is attached to the plan as a caveat, labelled with the scenario and its rung of realism, and read from the bench's file (Bench results in the entries).
A run belongs to a whole plan, not to a step: the bench compares the end of the chain with the truth.
A caveat never changes a rank or a verdict; rule 3 of The knowledge base and the bench says why.

| Plan for the methane flux ends in | Declared error | Bench caveat (`permian_point_source_v1`, referee) | Selection |
| --- | --- | --- | --- |
| cross-sectional flux | 0.25 | relative error −0.18 to −0.06 over 8 seeds | chosen |
| mass enhancement | 0.52, over the 0.25 tolerance | relative error −0.21 to −0.13 over 8 seeds | rejected |

The mass enhancement's 0.52 is plumax's code default of ±50 %.
The bench's smaller error holds in a world built the way the matched filter assumes, so it does not rescue the plan; a researcher who believes it holds more widely writes a new declared claim, with its basis.

**What selection still cannot do.**
When an accuracy cannot be written as one relative error, selection has nothing to compare with a budget.
The two detection tests are both feasible and ranked by time alone; the bench reports that one sees fainter sources, and only a sentence that asks for a sensitivity could use that.

**The type check between clauses.**
Every connective joins the output noun of one clause to the input noun of the next, and the validator requires them to be the same noun, with the same frame, grid and units.
A clause whose verb is `regrid` is the one exception to the grid: putting a field on another grid is what it does, so it keeps the frame only.
This is what rejected the first parse of the methane sentence: the retrieval gives ppm m and the mask takes kg m⁻².
A stored parse marked rejected must keep failing, and a test checks that it does.

## Decomposition

A problem parses top-down in three moves:

1. **Sentence to clauses.** The intake step splits the problem into clauses joined by connectives, and lists the facts it dropped (the residue).
2. **Clause to strategy.** Each clause is one input noun, a verb and a mood, and selection picks its strategy. Joins are type-checked.
3. **Strategy to leaves.** The chosen strategy unfolds through its `steps` to primitives; each lists the principles it requires.

If a clause has no allowed strategy, there are three causes, checked in order: it was parsed wrong, it can't be answered with the data given, or the library has a gap.

```mermaid
flowchart TD
  R["Estimate the methane flux of a point source<br/>from one hyperspectral scene, given the wind"]
  R --> A["retrieve column<br/>retrieve: scene to ppm m"]
  R --> U["convert units<br/>convert: ppm m to kg m⁻²"]
  R --> M["mask plume<br/>mask: field to plume"]
  R --> G["quantify flux<br/>quantify a source: plume to kg s⁻¹"]
  A --> F["matched filter"] --> F1["sample mean and covariance"] & F2["linear amplitude fit"]
  G --> E["mass enhancement"] --> E1["masked sum"] & E2["extent along the wind"] & E3["steady mass balance"]
```

The sentence reads as three steps, and the join check requires the fourth: converting units is a step of its own, with its own assumption about the air's temperature and pressure.

**A sentence keeps every parse that was tried.**
An accepted parse is one reading; a rejected one is kept with its reason.
For detecting a plume, the reading "there is a plume if the flux is above zero" is stored as rejected: it is given a wind the sentence does not supply, and its answer is a rate, not a yes or no.

Swapping one strategy for another changes one line of a plan; the parse keeps its shape.

## Rules against bloat

These rules keep the vocabulary small enough to stay coherent.

1. **Closed lists at the top.** The eleven verbs, the question kinds, the noun kinds and the criteria don't grow without review. Everything new is a narrower version of an existing word. One addition has been made, and is marked proposed: `quantity`, a noun with no dimensions, because a flux is none of the other eight kinds.
2. **Second use.** A word enters the vocabulary only when two sentences need it. Until then it lives inside its sentence. A seed from a course is the one exception, and it is marked as such until a clause binds it (see [Seeds from the courses](#design-knowledge-base-seeds)).
3. **One word, many aliases.** regrid, resample and remap are one verb with aliases. An alias never gets its own entry.
4. **A named method is an alias for a phrase.** It gets an entry that lists its steps and what it hides; it is never a basic word.
5. **A step is an entry.** A method may not name a step that the knowledge base cannot describe.
6. **A method's verb is that of the step that produces its answer.** Integrated mass enhancement ends in a mass balance, so it is an inversion.
7. **Scale is an adverb.** The same word at rest or distributed is one entry with a scale adverb.
8. **Properties must bite.** A property is real only if it changes which strategies are allowed.
9. **Domain nouns are compounds.** A plume or a heatwave is a general noun plus properties until proven otherwise.
10. **Pages are generated.** No page restates a word; it links to it.
11. **No entry without an attestation** (proposed). A lexicographer adds a word because it turns up in use, and every entry cites where: a strategy should cite a sentence that selects it or a chapter that teaches it. The 11 strategies no sentence uses today are not wrong but unattested; they would stay on a list of candidates rather than count as coverage. A chapter shows a word is worth knowing; a sentence shows it is needed.

## Entry format

Every word is one entry, stored once as YAML under `knowledge/kb/`, and every page is generated from entries.
One format serves all parts; fields that don't apply are left out.
Thirteen parts exist: verb, question, criterion, noun, property, connective, principle, strategy, clause, sentence, platform, scenario and implementation.
No scenario is stored here: scenarios are entries of the bench (see Bench results in the entries).

A strategy, as stored (shortened):

```yaml
id: ime_flux
layer: domain                  # core | general | domain | implementation
part: strategy
rung: algorithm                # primitive | algorithm | model
verb: quantify_source          # one verb, core or narrower
aliases: [integrated mass enhancement, IME]
summary: >-
  A name for three steps: add up the plume's mass, measure the plume's length, and turn
  mass per length into a source rate with the wind speed.
hides: >-
  That the last step is an inversion, not an integral ...
math: "IME = A Σ_masked Ω;  L = downwind extent of the mask;  Q = U · IME / L"
steps: [masked_sum, extent_along_direction, steady_mass_balance]
connective: then

contract:                      # on arrays; units may hold free symbols
  inputs:
    column_mass: {dims: [cell], units: "kg m-2"}
    mask:        {dims: [cell], units: "1"}
    wind_speed:  {dims: [],     units: "m s-1"}
  outputs:
    flux:        {dims: [],     units: "kg s-1"}
settings: {length: downwind_extent}

satisfies:                     # moods it can answer, each with what it needs
  - question: point_value
    requirement: best_estimate
    preconditions: {wind_direction_known: true}
  - question: distribution
    requirement: calibrated_interval
    preconditions: {wind_direction_known: true, wind_uncertainty_declared: true}

costs:                         # expressions in the sentence's size symbols
  time:     {expr: "4*P", basis: illustrative}
  memory:   {expr: "2*P", basis: illustrative}
  accuracy: {expr: "0.5", basis: code_default}
exercised_in:                  # where the bench ran it; the numbers stay in the file
  - scenario: permian_point_source_v1
    realism: referee
    evidence: geobench/permian_point_source_v1.json
    sentence: estimate_methane_flux
    plan: [matched_filter, scale_by_constant, threshold_mask, ime_flux]

guarantees: {reproducibility: true, differentiability: false, splittability: []}
requires: [sampling_adequacy, error_propagation, units_bookkeeping]   # principles
notations:
  numpy: "wind_speed * (column_mass[mask].sum() * cell_area) / plume_length"
sources:
  - "Varon et al. (2018), Atmos. Meas. Tech. 11, 5673–5686"
```

Three fields carry most of what running the sentences taught.

- **`basis` on every cost.** A cost says where its number comes from: `illustrative` (chosen by hand), `code_default` (what the linked code reports), `data_dependent` when no number can be declared and the bench must measure it, `cited` (with its `source`), `derived` (with its `derivation`), or `measured`. Time and memory are expressions such as `4*P`, turned into seconds and bytes with the platform's speed, so they can be compared with "within an hour". A cost expression may use `log2` for methods that halve or recurse.
- **A measured cost is a constant times a cited form.** It carries the `form` (`n*log2(n)`), the `source` that gives the form, the `notation` the bench timed and the `evidence` file, and its `expr` is `c*(form)`. A form may have two terms, `[g, f]`, when the source gives a lower-order term or the calls cost something fixed (the term `1`), and then its `expr` is `c1*(g) + c2*(f)`: the ratio of the two constants is the one under which the form spreads least, and the bench must have timed at least two more sizes than the form has terms, so the spread still tests it. The bench times the notation at sizes that bracket the sizes the clauses ask for, and the knowledge base fits `c`, in operations of the machine that ran it; the sentence's platform turns operations into seconds. `python -m geokb evidence` refits the constants from the file and refuses a constant that is not the fit, or a form whose ratio of cost to form spreads more than twice over the timed sizes. Time, memory, storage and requests may be measured without review, since they are facts about the code and the machine that ran it; a measured accuracy needs `reviewed`, because only review turns a bench number into a claim about the world (rule 3).
- **`exercised_in` names the plan.** The bench runs a chain, so the pointer says which one, and holds no number.
- **`hides`.** What a reader of the name alone would get wrong.

The other parts use fewer fields.

| Part | Its own fields |
| --- | --- |
| noun | `kind` or `is`, `dims`, `properties`; a compound has `parts` and `main` |
| clause | `verb`, `input`, `given`, `output`, `preserves`, `question`, `bindings` |
| sentence | `text`, `question`, `declares`, `given`, `residue`, `sizes`, `budgets`, `platform`, `parses`, `alternatives`, `compose` when it overrides a chain rule, and `also_on` when it is asked on other platforms too |
| platform | memory and arithmetic rate per worker, bytes per number, workers, seconds per request to its store, languages |
| scenario | kept with the bench, in geobench |
| implementation | `strategy`, `repo`, `commit`, `symbols` (file, name, line), `status`, `differs` |
| principle | `statement`, and `reveals`: what its absence looks like from outside |

**Links to code.**
An implementation entry ties a strategy to the function that implements it, at a fixed commit, and says how the code differs from the entry.

```yaml
id: plumax.ime_flux
strategy: ime_flux
repo: jejjohnson/plumax
commit: 2a337fc6...
status: run                    # read | run | not_found
symbols:
  - {path: src/plumax/geo/_src/plume.py, name: IMEEstimate, line: 802}
differs: >-
  The plume length is the largest distance between plume pixels ... The mass sum and the
  mass balance are inside one operator; only the length is a function of its own.
```

`read` means the code was checked by eye, `run` that the bench executes it, and `not_found` records a search that found nothing, with what was searched.
The `differs` text is where the knowledge base and the code correct each other: it changed two numbers in the entries, and it produced two design issues in plumax.

**A known weakness.**
A sentence entry mixes the problem (its text and parses) with one run of it (sizes, budgets, platform).
These should be two entries, since one problem is run many times.

## Bench results in the entries

The entries state what a method claims; the bench tests a claim in a world it builds.
An entry holds no bench number.
It holds a pointer, `exercised_in`, to each run: the scenario, its rung of realism, and the evidence file that run wrote; a strategy's pointer also names the sentence and the plan, and a code link's names what it called.

The runs come from a bench: scenarios with known truth that run a selected plan and score it.
The bench is a separate task from the knowledge base, and lives in the [geobench](https://github.com/jejjohnson/geobench) repository: each scenario is a DVC stage there that writes a metrics file, committed, and nothing here imports its code.
A scenario named in a pointer is a name only.

`knowledge/evidence/geobench/` mirrors those files.
`python -m geokb evidence --geobench <checkout>` copies each metrics file committed in a geobench checkout there, with the commit it came from, and then checks every pointer: its rung is one of `referee`, `independent_model` and `real_truth`, its file is there and is its scenario's, a strategy's file holds a measurement of the plan's last step, and a code link's file has every variant as expected.
Without `--geobench` it only checks; a test runs the same check.
Every page that shows what the bench found (a strategy page, a caveat in selection, a claim in the Lexicon) reads the numbers from the mirror at the moment it is written, so a number traces to a file, and the file to the geobench commit whose `dvc.lock` pins the code, the scenario, the libraries and the knowledge base it ran against.

| Pointer of | Evidence file | What is read from it |
| --- | --- | --- |
| a flux strategy | `geobench/permian_point_source_v1.json` | the relative error (smallest and largest over the seeds), and the seeds |
| a plume test | `geobench/empty_and_leaking_scenes_v1.json` | the detection rate per source rate, the scenes, the false alarms |
| a code link that ran | `geobench/geostack/<scenario>.json` | whether every variant behaved as expected |

Eight code links point at a run of the linked GeoStack code, in geobench's `kb_geostack` stage: a pixi environment there installs each library at the commit this repository's submodule holds, so a link's `commit` is the code that ran.
The files under `geobench/geostack/` are those runs.

## The knowledge base and the bench

The knowledge base says what methods are and what they claim; the bench tests a claim in a world it builds; neither speaks for the other.
The knowledge base is a language, and its contents are true by definition, derivation or citation.
The bench (geobench) is an experiment: it chooses a truth, simulates what an instrument would see, runs a plan and scores it, and its results are true of the world it built, at the realism that world has, and no further.
Around these two sit the stack, the code the knowledge base points to and the bench runs, and the courses, which teach the language.

|  | Knowledge base | Bench | Stack | Courses |
| --- | --- | --- | --- | --- |
| Is | a language | an experiment | code | teaching |
| Answers | what is this method, what does its name hide, when does it apply, how do methods chain to answer a question | how does this method behave in this world, at this realism | how do I run it | how do I learn to use it |
| Holds | nouns, verbs, properties, strategies, sentences, preconditions, declared claims with their basis, links to code | scenarios, referees, observers, runners, metrics, realism labels | functions, classes, tests | chapters, exercises, generated blocks from the knowledge base |
| Its truth is | by definition, derivation or citation | true of the world it built | true when its tests pass | true when it matches the knowledge base |
| Grows by | new applications and sentences, decomposing named methods, reviewing the structure | new scenarios, climbing the realism ladder | new functions, closing gaps | new chapters that include more blocks |
| Never holds | simulations, scores, its own measurements | definitions of methods, or numbers stripped of their realism | which method to choose | its own copy of a definition |
| Lives in | geostack, `knowledge/` | geobench | each library's repository | geostack, `docs/courses/` |

A bench result is only as true as the world that produced it, so every result carries its realism, on a ladder of three rungs.
The first is a referee: today's scenarios, a steady Gaussian plume seen through a linear spectrometer with white noise, simple on purpose so that a mechanism can be isolated (the mask misses the faint edges, so the flux comes out low).
The second is an independent model: real scenes with injected plumes, full radiative transfer, puff or LES plumes.
The third is real truth: controlled releases.

Five rules keep the pieces apart.

1. **The knowledge base holds no simulation, score or run.** It may hold a pointer to a bench result, labelled with the scenario, its realism and the commit that produced it.
2. **The bench defines no method.** It runs the plan the knowledge base selects through the code the knowledge base links. A step the bench needs and the knowledge base lacks is a gap in the knowledge base (or in a library), filed there.
3. **A bench number never overrules a claim on its own.** A claim changes when a researcher reviews the evidence and writes a new claim with its basis, for example "measured in `permian_point_source_v1` at the referee rung".
4. **Each piece keeps its own progress board.** The knowledge base counts what the language covers (the Lexicon, below); the bench counts what it has tested (geobench's results page).
5. **A gap goes to its owner.** A missing word or precondition goes to the knowledge base; missing code goes to an issue in the library; a missing test goes to the bench as a scenario.

```mermaid
flowchart TD
  K["Knowledge base<br/>the language: what methods are,<br/>what they claim, when they apply"]
  K -->|generated blocks| C["Courses<br/>teach the language"]
  K -->|plans and claims to test| B["Bench<br/>a chosen truth, a simulated instrument, a score"]
  K -->|links to functions| S["Stack<br/>radtrax, plumax, kernellib, gaussx and the rest"]
  B -->|runs the code| S
  B -.->|evidence with its realism,<br/>after a researcher's review| K
```

Rule 4 holds since the Lexicon, and rules 1 and 3 since two decisions of 10 Dec 2026.
Until then selection let a measured error replace a declared one, and the entries held the bench's numbers.
The numbers were reproducible from a geobench commit; the problem was what they could do.
A number from the referee rung that replaces a declared claim swaps an honest guess for an optimistic one, because the referee's world is the one the matched filter assumes.
Now selection ranks on declared claims and shows bench results beside a plan as caveats with their realism (Selection), and the entries hold pointers (`exercised_in`), with the numbers in the bench's files (Bench results in the entries).
The choice for the methane flux moved from the mass enhancement to the cross-sectional flux as a result.

### The Lexicon

The Lexicon is the page that shows the knowledge base: one HTML file in the four books, one tab each, with a progress board per book as its landing page.
Its dictionary counts the language only; bench runs and measurements are claims in its encyclopedia, and the bench's progress is geobench's results page.
[The Lexicon](#design-knowledge-base-lexicon) says what each tab and board shows and how the page is written from the entries at every docs build.

## Four uses: document, learn, decipher, improve

The same knowledge base serves four people.
Documenting comes first: it is what puts knowledge in.
The other three read it, and all of them parse and select the same way.
They differ in their goal, what they bring, what they get, and what they are allowed to change.
That last column is why they are uses, not just views.

| Use | Who | Goal | Brings | Gets | Rejected strategies become | Wants from the bench | May change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Store and document | maintainer | one accurate record of what exists and how it works | a library, a method, a dataset, a worked example | library docs, agent skills, a searchable reference | the "when not to use this" notes | a pointer to where a strategy was exercised | entries under existing words: new strategies, notations, examples, costs, links to code |
| Learn and apply | student | parse and solve a problem on your own | a sentence, and where the learner is | lessons, exercises, a capstone | edge-case lessons | illustrations, labelled with their realism | nothing in the vocabulary; only the learner's progress |
| Decipher and advise | consultant | turn someone else's vague problem into a clear, answerable one | a client's problem in their own words, their constraints, their context | the parsed problem, what is missing or unanswerable as posed, and ranked options with trade-offs | the trade-offs, each with its reason | caveats beside the ranked options, labelled with their realism | values for this engagement, with their source |
| Critique and improve | researcher | a better vocabulary | sentences that fail to parse or select | findings: gaps, missing properties, new strategies | evidence for or against a strategy | evidence that a claim or a precondition is wrong, cited as the reason for a change | the structure: new top-level words, axes, splits and merges, after review |

Two uses write to the knowledge base, at different depths.
Documenting fills in entries beneath the existing words and follows the rules against bloat.
Research changes the structure itself, and only through review.
Learning and deciphering keep their state on the side (the learner's progress, the client's measurements).
The bench serves all four, always as evidence beside the language and never as part of it; the researcher reads it most closely.

The consultant deciphers; the client decides.
The knowledge base turns a problem stated in someone else's words into one it can answer, says what can't be answered with the data given, and ranks the options with their trade-offs.
The choice between them stays with the person who owns the problem.

**Learning has two modes: study and explore.**
A student studies: a goal, a path ordered by the principles each word requires, exercises, and progress tracked.
A scholar explores: no goal beyond understanding, no assessment, following links from one word to its neighbours across categories (where else does this verb appear, which strategies share this concept, how does this read in SQL and in JAX).
Both change nothing in the vocabulary, so by the permission test they are one use.
The difference is the shape of what they read: a path for study, the graph itself for exploration.
Exploring is also where cross-domain patterns get noticed, such as the same filter appearing in ocean mapping and in methane persistence, so a scholar's observations go into the improvement loop like anyone else's.

## Views

Views are the pages a use renders.
Nothing is authored as a page; every page is a query, so changing a word changes every page that uses it.

| View | Rendered for | Query | Status |
| --- | --- | --- | --- |
| Strategy page | document, learn | one strategy: its fields, its steps, what selection decides for it in each sentence, its code links, where the bench exercised it and what it found | built: `python -m geokb render` |
| Course page | learn | all words in one category, ordered by the principles they require, with sentences as exercises | not built |
| Campaign page | learn, decipher | a set of sentences about one application, parsed and selected | not built |
| Decision record | decipher | one sentence selected under a client's constraints, with every rejection and its reason | the `select` command prints it; no page |
| Gap report | improve | clauses with no allowed strategy, recurring residue, links not found | not built |
| Library docs, agent skills | document | the words one repo implements, with their rung | not built |

The strategy pages are in `pages/strategies/`, and a test fails when they are older than the entries.
A page is also a check on its entry: an entry with no contract, or a step with no entry, shows on the page as a hole.

The GeoStack courses and the three campaigns are still the larger test: if the knowledge base is right, they come out as queries instead of being hand-kept.
That claim is the least supported one here, because entries hold little prose.

## Continuous improvement

Every parse does two jobs.
It translates a question into clauses someone can act on, and whatever fails to parse is a finding about the vocabulary.
The knowledge base improves as a side effect of being used.

```mermaid
flowchart LR
  Pr["Problem"] --> Pa["Parse"] --> Se["Select"] --> Ac["Act"]
  Pa -- unknown word, residue --> Fi["Findings"]
  Se -- no strategy --> Fi
  Ac -- outcome differs --> Fi
  Fi --> Re["Review<br/>second use, no bloat"] --> Vo["Vocabulary"]
  Vo -- used by every parse --> Pa
```

| Signal | Where it shows up | What it becomes |
| --- | --- | --- |
| A word the vocabulary doesn't have | parse | a candidate word; promoted on second use |
| Residue: a dropped fact the mood needed | parse | a missing property on a shape |
| A clause with no allowed strategy | select | a gap, after ruling out a bad parse and missing data |
| A strategy nothing ever rejects | select | a property or mood that is too coarse |
| A ranked-lower strategy that wins in practice | act | a corrected cost or dominance rule |

**Limits of "everything decomposes".**

- **Parses are not unique.** One question can parse several ways; keeping each one's rejections is what makes the difference teachable.
- **Solving every clause is not solving the problem.** The joins between clauses fail on their own: frames, units, timing. That is why the compatibility check exists, and why chaining is its own concept to master.
- **Some questions lose their point when stripped.** The residue check is the guard: if the dropped facts are the ones the answer needs, the parse is rejected.
- **Early on, most parses will fail.** That is the loop working, not the design failing.

**Measure it.**
Two numbers say whether the loop works: the share of incoming problems that parse and select fully should rise, and the rate of new top-level words should fall towards zero while the general and domain layers keep growing underneath.
For the whole, the measure is questions answered, not entries written: sentences parsed and selected, applications deciphered, chapters taught. An entry nobody cites is a word nobody speaks.

**Who runs the review.**
The review step is the critique-and-improve use: findings collect from every parse, from every use, and only a reviewed finding changes the vocabulary.
A learner's failed exercise and a client's surprising outcome are both findings.

## What exists

| Piece | Where | State |
| --- | --- | --- |
| Entries | `knowledge/kb/` | 1355, of twelve parts (scenarios are in geobench); 210 are strategies, none of them a seed now; a hundred and thirty are sentences, in six applications; two platforms |
| Validator | `python -m geokb validate` | references, layers, bindings, joins of every parse, steps, measurements |
| Evidence | `knowledge/evidence/geobench/`, `python -m geokb evidence` | seven metrics files of geobench (four NumPy runs, three GeoStack runs) and two cost files (thirty strategies timed), with the commit they came from; the four strategy pointers and the eight code-link pointers resolve against them, and the 41 measured costs refit to their file |
| Selection | `python -m geokb select` | verdicts, plans on declared costs, chain rules, bench caveats |
| Reuse | `python -m geokb reuse` | for each sentence, how much of what it reaches was already general |
| Pages | `python -m geokb render` | one per strategy |
| Course fragments | `python -m geokb fragment` | a MyST block of a strategy that a course page includes; three so far, one in each built chapter of the [Operators](#course-operators) course |
| Links to GeoStack code | `knowledge/kb/implementation/` | 236: 156 read, 72 searched and not found, and eight that the bench in geobench runs. Of the 161 strategies a course teaches, 115 are in the stack and 46 are not |
| Lexicon | `python -m geokb lexicon` | one HTML page in four books (dictionary, encyclopedia, grammar, literature) with a progress board for each |
| Tests | `pytest` | 405 |

## Gaps

| Gap | Why it matters | Proposal |
| --- | --- | --- |
| Uncertainty that travels | a field goes through the chain with no uncertainty attached, so a reported interval treats a bias as noise | let a noun carry its error, at least as a declared property |
| A clause that knows what comes next | the retrieval clause asks for physical units, which rules out an index that would have served detection | let a clause's answer depend on the clause that consumes it, or write a second clause |
| Branching | "then" is a straight chain | a connective for steps that split and rejoin |
| Ranking feasible plans | time alone decides, so a few operations can choose between two plans | rank on more than one criterion, or report ties |
| Requirements | a requirement is free text, and two that mean the same thing do not match | a closed list, like verbs |
| A value in every cell | no question kind says "a value in every pixel"; a requirement stands in for it | a kind for fields, or a rule for lifting a kind over a grid |
| Gathering | `group by` gathers one result per group; after "for each satellite" the results are still treated as one set, and nothing says so | make `for each` gather as `group by` does |
| The draw dim is a convention | lifting over a dim named `draw` is what turns a point answer into a distribution, and nothing declares which dims are samples | mark a dim as a sample on the noun that carries it |
| Wrong answers by the dozen | candidates are every method of the clause's verb, and the question asked does the choosing: 82 % of all verdicts are wrong answers, and 123 of 176 clauses have one method left | judge only methods that answer the same kind of question, or keep the wrong answers as the "why not" record and hide them on the pages |
| Quality criteria nobody states | stability and robustness are on the closed list, and no strategy declares them or sentence budgets them | declare them where a pair differs on them (float32 against float64, a median against a mean), or take them off the list |
| Ungrounded claims that decide | 136 claims of the 60 strategies that compete in a clause are still illustrative or not said (`tests/ungrounded_claims.yaml`, a list that only shrinks) | cite, derive or measure them, batch by batch |
| Forms that still do not hold | with a second term, the Cholesky solve (a fixed cost and n³), the eigendecomposition (n² and n³), the window aggregate (n and n·w) and, timed at five sizes, the SVD (m n² and n³, spread 1.92) hold; a stable sort costs more per comparison as its keys leave the cache, which no fixed cost lessens, and its clauses ask for n from 40 to 10⁸; the direct convolution costs less per product when the kernel is long | a form that names the level of the memory hierarchy the data sits in, for the sort and the convolution |
| A measured cost outside its timed sizes | a cost fitted at n ≤ 400 is applied wherever a clause binds the strategy, so `streamfunction_from_vorticity` costs a dense Cholesky solve at a size the bench never timed (it is infeasible either way), and `order_an_archive_along_a_curve` a radix sort of 10⁸ keys, timed up to 1.6·10⁷ | record the timed range with the constant, and mark a cost used outside it as extrapolated |
| Rounding left out | a derived accuracy of 0 says a method has no error of its own; for a factorisation, a convolution or a mean, its derivation names the rounding it leaves out, of order κ u for a solve, which an ill-conditioned problem makes large | let an accuracy name the condition number a clause binds, `cond*u` |
| Times that do not reproduce | on the bench's shared two-core machine the arithmetic rate moved 20 % between two runs, and spreads near 2 changed verdict: run again, the SVD went from 1.92 to 2.77, radix sort from 1.83 to 2.22 and the spectral derivative from 1.82 to 2.26, and in the second batch IME flux and cross-sectional flux swapped (1.48 to 2.51, 2.44 to 1.85); every memory constant was the same. The knowledge base still fits the first batch's earlier run, and no time of the second batch is adopted | measure the rate beside each size rather than once a batch, and keep a time only if its form holds on several runs, or time on a machine of its own |
| A size a measured form needs and a clause does not bind | overlap tracking's memory is the labels and one step's overlap matrix, `1.2*(T*N) + 1.99*(E**2)`, but the flood clause that binds it states no number of areas E; the validator does not check that a cost's symbols are bound, and a test caught it | the flood clause states E, or the validator checks every cost's symbols against each binding |
| A cost that depends on the operator | conjugate gradients costs K matrix products, n per product for a stencil and n² for a dense matrix, and one claim serves both clauses | let a strategy's cost name the cost of an operator it applies, which the binding fills |
| A notation that changes the cost | the FFT convolution padded to exactly P + w − 1 cost up to five times what padding to a fast length costs | a measured cost names the notation it timed; a notation is chosen for speed where it changes the claim |
| A plan can mix forms | each clause is selected alone, so nothing checks that the method chosen for one clause fills what the method chosen for the next one reads | check a plan's bindings against each other, not only each against its contract |
| Reuse inside an application | the reuse report counts a method shared by two applications, not by two sentences of one | count reuse between sentences as well |
| A random draw | resampling is filed under the verb for stepping a model in time, for want of a closer one | decide whether drawing at random is a twelfth core verb |
| Words that still name their first use | two steps written for assimilation now serve a likelihood fit, and their arguments are still called the initial state and the analysis | rename an argument when a second use arrives |
| Scattering back | marking the days above their group's threshold writes each group's answer back in place, and the binding says so only by its dims | name the two ways a grouped result returns: one value per group, or one per member |
| Arithmetic | subtracting one column from another needed a new verb, `combine`, filed under transformation | decide whether combining aligned collections is a core verb |
| Fairness of a comparison | the ranking compares what was seen with what was reported, and how often each facility was looked at is in the residue | a property for how a sample was collected, which the average's precondition can read |
| Code tied to two dims | the linked code for joining and for summarising regions takes a two-dimensional map only | say in a link which dims the code accepts |
| Shared contracts | three mapping strategies share one contract and one binding, by repetition | a named contract several strategies point to |
| How general the general layer is | one sentence written to test reuse found it for mapping, and a third application reused three steps; 61 of 208 general strategies now serve two or more applications, and 36 have still only served methane | the same test for the retrieval, the mask and the detection tests, from a field that is not methane |
| Bindings repeated between applications | the column map's clauses copy the sea level ones with other nouns and units | the shared contract below would remove the copy |
| Where general code lives | fourteen general strategies are implemented in radtrax and plumax, where only methane users will find them | the layering rule allows it; decide whether they should move to Core libraries |
| Nested recipes | "a recipe of recipes is a recipe" has never been used | a sentence that contains another |
| Problem and run | a sentence entry mixes the reusable problem with one run of it | two entries |
| Unit arithmetic | units are compared as text, so `m s-1` and `m/s` differ | a units library |
| Namespaces | entry ids are global, and two parts have already collided on a name | a namespace per part |
| Verbs for input/output and delivery | load, store, query, plot, publish, serve and alert fit none of the eleven verbs | decide whether the core needs more verbs, or show each is a narrower existing one |
| Datasets | nouns are kinds, but problems run on real data | datasets as instances of domain nouns, each pointing at a STAC catalog |
| The parser | the intake step is a person or an agent, and neither has an interface yet | expose lookup, parse and select as a small interface agents can call |
| Prose for teaching | entries hold a summary and what a name hides, and no narrative | decide what a course page needs beyond the entries |
| Populating it | the knowledge exists today in 13 courses, the tech-stack page and library docs | extract entries from those pages, sentence by sentence |

## Next steps

The first milestone, one real problem end to end, is passed a hundred and thirty times over.

- [x] Fix the entry format and write the methane sentence's words as entries in it.
- [x] Build the first bench scenario against a Gaussian plume of known rate.
- [x] Add frame, grid and units to nouns, so the check between clauses has something to compare.
- [x] Store a sentence with its parses, and type-check each join.
- [x] Select per clause, then cost the chain.
- [x] Write a second and a third sentence to test the choices of the first.
- [x] Link every strategy to GeoStack code, and run some of the links.
- [x] Render one view from the entries.
- [x] Run the retrieval through radtrax and the sea level map through gaussx and kernellib.
- [ ] Expose as settings the choices the code makes differently (plume length, threshold rule, groups kept).
- [ ] Act on the code findings: plumax issues 484 and 485.
- [x] Split the domain layer by application, and count reuse.
- [x] A sentence written to test reuse: map a methane column with the sea level sentence's methods.
- [x] A sentence with events in time: finding heatwaves.
- [x] Dims as symbols in a contract, and grouping as a connective.
- [x] A sentence that asks how often a temperature is reached and whether that has changed, with two readings and four fitting methods to choose from.
- [x] A sentence with no field in it: ranking facilities by the methane detected over them against what they reported.
- [x] Close four gaps the last three sentences opened: draws as a noun, one way to write a table, cost under lifting, an error per binding.
- [ ] Compute one of the last three sentences, so that its entries meet numbers.
- [ ] A sentence from outside remote sensing, such as a station time series, to test whether the nouns are tied to grids.
- [ ] A course or campaign page, compared with the hand-kept one.
- [ ] Split a sentence into the problem and a run of it.
- [x] Grow the literature before the dictionary: write the next application's sentences first, and add entries only as they attest them (thirteen from the applications, each from a paper).
- [x] Rank plans on declared claims, and show bench results beside a plan as caveats with their realism (rule 3).
- [x] Turn `measured_by` and `ran` into pointers (`exercised_in`: scenario, realism, evidence file), so the numbers stay in geobench (rule 1).
- [x] Let selection budget `latency` and `human_effort`, which the batch from the applications states and nothing compares (with storage and requests, 11 Dec 2026).
- [x] Ground the cost claims of competing strategies: a basis for each, a geobench cost batch, a fit in the knowledge base (first batch: 24 of 160; with two terms, 28).
- [x] Ground the claims that need no new measurement: exact methods' accuracies, cited orders of error, the sketches' published bounds, storage and requests, times that count calls to a cost the clause binds, and memories that count the arrays a method holds (61 of the 132 left).
- [x] Measure the memories of a second cost batch, fifteen strategies whose notation runs as written (13 of the 71 left; overlap tracking's waits for a size its flood clause does not bind).
- [ ] Ground the other 58 (`tests/ungrounded_claims.yaml`): times that reproduce on a shared machine first (see the gap "Times that do not reproduce"), then the claims that need review or a library the bench does not install; and measure each platform's rate on its own machine.
- [ ] Give the batch bench scenarios where geobench already has a referee: the plume for the detection curve, the annual emissions and the detector comparison; the Matérn field for the currents, the cloud gaps and the forecast; draws from a known GEV for the attribution.

## Open questions

- [ ] **Where do bindings live?** Inside the clause today. They could be entries of their own once many clauses share methods. Proposed: a glossary per notation, kept beside the language; a binding is neither the language (a scene means the same thing in every notation) nor the code (the code uses it and does not define it).
- [ ] **How is a model stored?** A model is a strategy that needs fitted state. The three in the knowledge base are all "undetermined" in every sentence, because no trained model is declared, so nothing has tested the format.
- [ ] **Where do events in time go?** Eddies, heatwaves and persistent emitters are not shapes in space.
- [ ] **Where does code-only detail live?** Chunking, caching and IO have no math. Proposed: scale adverbs and orchestration connectives, never new verbs.
- [ ] **How does a sentence ask for a sensitivity?** Detection needs a budget such as "see a source of 50 kg/h nine times in ten" before selection can rank its tests.
- [ ] **Should shared preconditions be stated once?** They are repeated in every mood of a strategy.
- [ ] **Who reads it first?** People browsing generated pages, or agents in the repos.
- [ ] **Who reviews findings?** A person, a pull request, or an automated check with a person signing off.
- [ ] **Is exploring its own use?** Proposed: a mode of learning, since it changes nothing.
- [ ] **Do input/output and delivery need core verbs?**
- [ ] **Where does cadence go?** "Daily" fits as a mood parameter and as a time budget.
- [ ] **Does documenting need a gate?** A strategy needs a link to code or a recorded search. It does not need to pass a scenario.
- [ ] **Is there a verb for validating?** Scenarios have metrics (relative error, skill, calibration, detection rate), and no clause checks an answer.
- [ ] **Which categories do the other courses query?** Maths, geospatial, numerical methods, scientific ML, modelling, operators, visualisation and apps have none.

## Decision log

| Date | Decision | Why |
| --- | --- | --- |
| 6 Dec 2026 | The bench is a core component: generators, referee physics, scenarios with known truth, and flaws that each name the concept, precondition or constraint they test | without known truth, verdicts, costs, translations and parses are unverified claims |
| 6 Dec 2026 | Constraints attach to one place each (property, mood, precondition, budget, compatibility); system constraints are ten declared cost axes plus two derived ones (money, energy), composed through the connectives | lets a whole pipeline be checked against its budget, not only each step |
| 6 Dec 2026 | Four uses (store and document, learn and apply, decipher and advise, critique and improve), separated by what each may change; pages are views those uses render | the uses share one selection but need different permissions; documenting fills in entries, only research changes the structure |
| 6 Dec 2026 | One math entry and contract per strategy, any number of code notations, checked against each other | the same strategy runs in SciPy, JAX, SQL or Rust depending on scale |
| 6 Dec 2026 | Plain keywords (category, shape, property, action, strategy, notation, demanded answer, unit of mastery), no registry codes | the codes carried no meaning and made the design hard to read |
| 6 Dec 2026 | Build on jejknowledge rather than start again; park its learner model and atlas | its selection already works; the parked parts outran the implementation |
| 6 Dec 2026 | Add syntax: the role ladder as phrase size, connectives as composition, nested recipes as recursion | jejknowledge can't express a pipeline, which is where GeoStack problems are hard |
| 6 Dec 2026 | A four-layer lexicon (core, general, domain, implementation); GeoStack is the geoscience domain plus one implementation, and a library may only implement words from its own layer or above | keeps the top of the vocabulary closed while it grows underneath |
| 6 Dec 2026 | The demanded answer is the mood, an input to selection, not a language | the same verb asked as a different question picks a different strategy |
| 6 Dec 2026 | Two leaves: rung ① primitives for computation, units of mastery for understanding | they answer different questions and both are needed |
| 6 Dec 2026 | A model sits on rung ③: a verb bound to its fitted nouns | settles noun versus verb for models |
| 6 Dec 2026 | The compatibility check between clauses is required for sentences | it is the type check that makes a parse valid |
| 8 Dec 2026 | A strategy is a method with one verb and a rung (primitive, algorithm or model); settings are a field of it | "strategy" had three meanings |
| 8 Dec 2026 | Selection has two stages: a verdict per clause, then plans for the chain under a rule per axis; a sentence may replace a rule | a chain can break a budget every step meets, and errors are not always independent |
| 8 Dec 2026 | A clause binds its nouns to a strategy's array contract | methods know nothing about the domain |
| 8 Dec 2026 | Preconditions are per mood | a method can be valid for one question and not another |
| 8 Dec 2026 | A named method is an alias for a phrase of steps, with a field for what it hides; a step must be an entry | names such as "matched filter" hide information |
| 8 Dec 2026 | Narrower verbs, each tied to a core verb, choose the candidates for a clause | a method for retrieving a column should not be offered for assimilating a state |
| 8 Dec 2026 | A method's verb is that of the step that produces its answer | the mass enhancement was filed as an integral and is an inversion |
| 8 Dec 2026 | Every strategy has a link to GeoStack code at a fixed commit, or a recorded search; the link says how the code differs | the code corrected two numbers in the entries, and the entries produced two design issues in the code |
| 8 Dec 2026 | Selection uses what the bench measured for a chain on the same sentence, in place of what its steps declare | a declared 50 % rejected a method the bench found within tolerance |
| 8 Dec 2026 | The knowledge base lives in the geostack repository, under `knowledge/`, with the design in `docs/design/` | it describes the whole stack, not one library |
| 8 Dec 2026 | The wind is one noun with a speed and a direction as parts; both flux methods bind both | each method reads the direction, and a contract that omitted it hid an input |
| 8 Dec 2026 | The bench leaves the knowledge base: runners, scenarios and results are parked in geobench (`dev`, `kb_bench/`), and the entries keep only the measurements | the bench is a separate task, and it was taking the effort the vocabulary needed |
| 8 Dec 2026 | A contract's dims may be symbols that a binding fills, with lifting and grouping; `group by` is the fifth connective | no strategy could take a field over time, and no phrase could loop over groups the data defines |
| 8 Dec 2026 | Two steps written for assimilation (the downhill update, the error from the curvature) take a symbol for their dims and serve a likelihood fit as well | the fit needed exactly those steps, and a second copy would have been the duplication the base exists to prevent |
| 8 Dec 2026 | A table is a compound noun of columns that share a dim; the heatwave table is rewritten so, and the `[record, field]` noun is removed | each column then carries its own units, and a group key can be one column |
| 8 Dec 2026 | A fitted model is kept as draws of its parameters, and a point method lifted over the draws answers with a distribution | a mean and a covariance forced a large-sample error formula on the step after a fit that had just been refused one |
| 8 Dec 2026 | Lifting multiplies time and memory by the size of the lifted dims; an input may lack them | a lifted cost was a number the binding made up |
| 8 Dec 2026 | A binding may state a cost of its own | the error of a conversion belongs to its factor, not to multiplying |
| 8 Dec 2026 | The domain layer is split by application, and an application may not build on another | reuse between applications has to go through the general layer, where it can be counted |
| 9 Dec 2026 | A course may seed a strategy before a sentence needs it; a seed is marked, names its course, chapter and family, and is invisible to selection until a clause binds it | the courses name the fundamentals of each area, and waiting for two sentences to need a sort left the most basic verbs nearly empty |
| 9 Dec 2026 | A strategy says at which scales it lives (in memory, at rest, distributed), and a word two courses teach at two scales is one entry | rule 7 had no field to be written in, and the first batch of seeds held five such doubles |
| 9 Dec 2026 | A strategy that came from a sentence may also name the courses that teach it, without becoming a seed | grouping by course left every older strategy in one pile, and a seed that restated an older one would have been a second entry for one word |
| 9 Dec 2026 | A seed's contract may be changed when a clause first binds it, and not after without a second sentence agreeing | four of the first eight seeds that were bound lacked an input or a dim symbol that only a noun made visible |
| 9 Dec 2026 | A power written after a unit symbol applies to the whole unit, so a unit of several factors is put in parentheses there | the variance of a rate in kg/h was checked against `kg h-12` |
| 9 Dec 2026 | A property `well_sampled` (no gap between two samples is longer than the shortest variation asked about), which linear interpolation needs | the tides sentence has two readings, and only the length of the gaps in the record decides between them |
| 9 Dec 2026 | The reduction of a group-by is a setting of the method | its second use reduced a pair of weights to an amplitude, where the first took a mean |
| 9 Dec 2026 | A property `independent_errors`, which the textbook error of a least squares fit needs; the trend sentence asks for an interval and declares it false | a sentence that reports a rate with no error was the weakest of the eleven, and the plain fit's error is wrong for monthly sea level |
| 9 Dec 2026 | A verb `regress` under estimation, and `map` for the two interpolations | a method filed under a core verb is a rival for every clause of that core; least squares was being judged for a spectrum |
| 9 Dec 2026 | Each of the four seed sentences has a clause where two methods compete, decided by a declared property (`free_of_outliers`, `indexed_on_key`, with the two above) | a sentence with one admitted method per clause tests the entries and not selection |
| 9 Dec 2026 | A strategy that is a step of a bound strategy counts as bound | `range_pruning` is used through the pruned scan; leaving it a seed would hide that |
| 9 Dec 2026 | Every strategy says what its name hides, and has an equation and a line of code; a test keeps it so | the browser's first three bars stood at 137, 100 and 145 of 166, and a page or a chapter that includes an entry showed a gap where one was missing |
| 9 Dec 2026 | The catalogue is a fourth application: sentences asked of the table that describes the data, with no pixel read | filed under methane or the ocean, the table of scenes would belong to one field, and the other could not build on it |
| 9 Dec 2026 | Measured numbers are copied from the bench's committed metrics files with the commit they came from, never typed; a record names its file under `evidence` | the four records had been typed from log lines that nothing kept, so no one could say which run they came from |
| 9 Dec 2026 | A link counts as run, and a strategy as measured, only with an evidence file | the progress bars counted claims; "Were run" falls from 7 to 0 until the GeoStack backend is a stage |
| 9 Dec 2026 | A `ran` record names the GeoStack run of its scenario as evidence, and its link names the commit that ran | geobench's `kb_geostack` stage runs the code at this repository's submodule commits; "Were run" is 7 again, now from files. The links moved to those commits: the linked code is unchanged, and two gaussx lines moved |
| 10 Dec 2026 | The page that shows the knowledge base is the Lexicon, in four books with a board each; its dictionary counts the language only, and bench runs and measurements are claims in its encyclopedia | the bench's progress sat on the knowledge base's board, as if the language were incomplete without it |
| 10 Dec 2026 | Four parts are renamed for what they are: `answer` → `question` (the kind of reply a sentence asks for), `axis` → `criterion` (what a method is judged on), `concept` → `principle` (a statement true of the world), `context` → `platform` (where a sentence is asked); inside a mood, `criterion` → `requirement`. Only verb, noun, property, clause, connective and question are grammar | the old names were not intuitive, and listing all of them as parts of speech hid which book each belongs to |
| 10 Dec 2026 | Five rules set the boundaries between the knowledge base, the bench, the stack and the courses (The knowledge base and the bench); selection ranks on declared claims and bench numbers become pointers (`exercised_in`), both agreed and not built | a number from the referee rung that replaces a declared claim swaps an honest guess for an optimistic one, because the referee's world is the one the matched filter assumes |
| 10 Dec 2026 | Built both: selection costs plans on declared claims only and attaches what the bench found as caveats with the scenario and its rung; `measured_by` and `ran` become `exercised_in` pointers, checked by `python -m geokb evidence` (was `measured`), and pages read the numbers from the mirror of the bench's files | rules 1 and 3 hold; the methane flux now selects the cross-sectional flux, since the mass enhancement's declared ±50 % is over the tolerance and a referee-rung number does not overrule it |
| 10 Dec 2026 | Thirteen sentences from the applications, each from a paper: geoapps and floods become applications with folders of their own, and three verbs (`cluster`, `differentiate`, `track`), fourteen principles, two criteria (`latency`, `human_effort`) and 26 strategies join the vocabulary | to see how the knowledge base grows when the applications, not the courses, ask the questions; no new question kind was needed, and every new clause has a rival method that one declared property rules out |
| 10 Dec 2026 | Fifteen sentences from the courses' tables of contents bind eighteen seeds; union-find moves to `cluster`, and the two ways of carrying an error, with their sampler, to a new verb `propagate_uncertainty` | so that the courses' methods are tested by questions a monitoring system asks; a method under a core verb is offered for every clause of that core, so a seed gets a narrower verb when it is bound |
| 11 Dec 2026 | Sixteen sentences from the operators course bind fourteen seeds; three verbs are added (`solve`, `regrid`, `decompose`), the factorisations and the Fourier transform move to `decompose` and the convolution to `observe`, and a regridding clause keeps the frame and not the grid | so that the operators course's methods meet their rivals on the course's own plume; rivals are given a shared mood where they answer the same question, and each pair has a property, a size or a tolerance that flips it |
| 11 Dec 2026 | Seventeen sentences from the numerical methods and scientific ML courses bind seventeen seeds and add no strategy; two verbs are added (`verify`, `decide`), and five seeds move off a core verb as they are bound | so that the courses' Gulf Stream example tests the stack's numerics and learning; the steppers are costed over a run and scored by the error their order leaves, so that a tolerance can decide between them |
| 11 Dec 2026 | The gaps the course batches left are closed: platforms are per worker and a sentence may be asked on several (`also_on`); reductions get the verb `aggregate`, apart from integrals; a test holds every general verb to two sentences; the expected-loss decision gets a fixed-threshold rival; the rivals the pages named are no longer seeds | so that memory no longer decides only because one machine was assumed, a clause sees only methods of its own kind, the rule of second use is checked and not just stated, and every rival a page names is judged |
| 11 Dec 2026 | Ten sentences bind the operators course's chapters 0, 12 and 15 and the last seeds of the numerical methods, scientific ML and modelling courses; three strategies are added, each linked to the stack | so that no method of those four courses waits as a seed, and the neural operator and the hypergradient each meet the rival their chapter sets against them |
| 11 Dec 2026 | Eighteen sentences for floods, extremes, the ocean, the catalogue and geoapps, each chosen plan a method first written for methane; the covariance contracts lose their methane dims | so that the general layer is tested as general: general strategies serving two or more applications go from 26 to 59, and two pairs of methods choose the other way when another application declares otherwise |
| 11 Dec 2026 | Twenty-seven sentences bind the last 31 seeds; five verbs are added (`transform_coordinates`, `visualise`, `encode`, `tile`, `smooth`) and nineteen seeds move off core verbs; patches loop by `for each`, one in memory at a time | so that every method the courses seeded is used by a sentence; the seed status stays for methods a course adds later |
| 11 Dec 2026 | Selection budgets storage, requests, latency and human effort, each from its criterion's `budget` key; a criterion says what a step that declares nothing counts (`undeclared`: zero, or its own time); a platform states `seconds_per_request`, and requests add to time; strategy pages list every declared criterion | the four were on the closed list and nothing compared them; with them, run lengths and packed bits, a cache and running again, have rivals that the bytes kept and the requests made decide. No earlier plan changes |
| 11 Dec 2026 | A cost's basis may be `cited`, `derived` or `measured`, each with what lets a reader check it; a measured cost is a constant fitted, by the knowledge base, to a geobench cost file at a cited form, and holds only if the form spreads at most twice; time, memory, storage and requests may be measured without review, accuracy only with one; a test holds the claims of competing strategies to a basis, with a list that only shrinks | the 184 claims that decide between methods were chosen by hand. The first batch grounds 24 of them (9 times, 15 memories) and changes no chosen plan; six times stay illustrative because their form does not hold at the sizes the clauses ask for |
| 11 Dec 2026 | A measured form may have two terms, a lower-order or fixed term and the leading one; the constants are those under which the form spreads least, scaled by the median, which for one term is the fit as before, and two more sizes than terms must have been timed | the dense solves spent as much at n ≤ 400 on moving the matrix and on the calls as on the n³ arithmetic: three more times are grounded, and no chosen plan changes |
| 11 Dec 2026 | The cost batch was run again with the SVD at five sizes, and every measured constant refitted to the new run; a constant moves with the machine's noise, and a form is kept only while it holds on the committed run | three sizes left the SVD's two-term fit one size to test it, and on five the form proposed first failed; the form Golub and Van Loan give holds at 1.92, the fourth form tried on that file. All 27 earlier forms still hold, the largest spread 1.83, and no chosen plan changes |
| 11 Dec 2026 | Sixty-one claims are grounded without a new measurement: an exact method's accuracy is derived as 0, with the rounding it leaves out named; orders of error and the sketches' bounds are cited; a time is derived only where it counts calls to a cost the clause binds (F, R, c), and a memory where it counts the arrays the method holds | a flop count derived by hand would sit beside measured operations in another unit, so array arithmetic waits for the bench; four numbers change to what their derivation gives (HyperLogLog's error 0.0163, a Bloom filter's 10 n / 64 numbers and 0.0082 false positives, 16 bytes a run) and no chosen plan changes |
| 11 Dec 2026 | A second cost batch times fifteen strategies whose notation runs as written, the detection tests and fluxes as the backend's own steps; its thirteen memories are measured, with the fewest terms that hold, and its times are held | memories are counts and came out the same on every run; times on the shared machine did not, so adopting a time on one run's spread would follow the noise; no chosen plan changes |

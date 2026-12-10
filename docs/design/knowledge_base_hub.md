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
| [Boundaries](#design-knowledge-base-boundaries) | the knowledge base against the bench, the stack and the courses; the four books; meaning and form; who uses what | you want to know what belongs where | written; two of its three decisions are not built yet |
| [The design](#design-knowledge-base) | the four books, how words compose, selection, the entry format, the gaps and the decision log | you want to know why an entry looks as it does | built, and revised with each sentence |
| [Eleven sentences, worked](knowledge_base_sentences.md) | each sentence in full: its parse, its verdicts, what it reused and where its code is | you want to see the knowledge base at work | built; every table can be reproduced |
| [From a selected plan to one that runs well](#design-knowledge-base-planning) | pushing a selection down, fusing clauses into passes, reductions as folds | you care what is read and held in memory | a draft; nothing is built |

Read the first sentence of the worked page before the design if you have ten minutes, and the boundaries and then the design if you have an hour.

## The literature

Eleven sentences, in four applications:

| Application | Sentences |
| --- | --- |
| methane | estimate a flux; detect a plume; map a column; rank facilities by methane they did not report; find when an emission rate changed |
| ocean | map sea level; find the dominant tides; estimate a sea level trend |
| extremes | find heatwaves; estimate a return period |
| catalogue | find the scenes over a site |

An application may not build on another: what two of them share has to be an entry of the general layer.

## Where it comes from and where it goes

| Link | What crosses it |
| --- | --- |
| [The courses](#course-hub) to the knowledge base | each course names the fundamental methods of its subject, which enter as seeds until a sentence uses them (see [Seeds from the courses](#design-knowledge-base-seeds)) |
| The knowledge base to the courses | a chapter includes a generated block of the method it teaches; the three built chapters of [Operators](#course-operators) each do |
| The knowledge base to the stack | every method has a link to code that was read, or a recorded search that found nothing |
| The knowledge base to the bench | geobench runs chains against a truth it built; each result comes back as a claim in the encyclopedia, labelled with its scenario (see [Boundaries](#design-knowledge-base-boundaries) for what it may and may not change) |

## Look at it yourself

The entries and the tool are in the [`knowledge/`](https://github.com/jejjohnson/geostack/tree/main/knowledge) folder of the repository.
From that folder:

```bash
python -m geokb validate   # every entry and every stored parse
python -m geokb select     # verdicts and plans for each sentence
python -m geokb lexicon    # the Lexicon: dictionary, encyclopedia, grammar, literature
python -m geokb render     # one Markdown page per method
```

`lexicon` writes one page for a phone or a laptop: a progress board, then a tab for each book.
It is not part of this site, because it holds the entries as they are when the command runs.

The counts, the tests and what each command checks are in the last sections of [the design](#design-knowledge-base), under "What exists".

---
title: "The GeoStack knowledge base"
short_title: "Knowledge base"
description: "A grammar for geoscience problems: a problem in plain words is parsed into steps, a method is chosen for each by rule, and the same entries document, teach, advise and improve. This page is the way in."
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
  M --> U["Four uses<br/>document, teach, advise, improve"]
```

## What to read

| Page | Holds | Read it when | State |
| --- | --- | --- | --- |
| [The grammar](#design-knowledge-base) | the vocabulary, the rules for composing it, selection, the entry format, the gaps and the decision log | you want to know why an entry looks as it does | built, and revised with each sentence |
| [Eleven sentences, worked](knowledge_base_sentences.md) | each sentence in full: its parse, its verdicts, what it reused and where its code is | you want to see the grammar do something | built; every table can be reproduced |
| [From a selected plan to one that runs well](#design-knowledge-base-planning) | pushing a selection down, fusing clauses into passes, reductions as folds | you care what is read and held in memory | a draft; nothing is built |

Read the first sentence of the worked page before the grammar if you have ten minutes, and the grammar first if you have an hour.

## The sentences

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
| The knowledge base to the bench | chains are run against known truth in the geobench repository, and what is measured overrules what an entry declares |

## Look at it yourself

The entries and the tool are in the [`knowledge/`](https://github.com/jejjohnson/geostack/tree/main/knowledge) folder of the repository.
From that folder:

```bash
python -m geokb validate   # every entry and every stored parse
python -m geokb select     # verdicts and plans for each sentence
python -m geokb lexicon    # the Lexicon: dictionary, encyclopedia, grammar, literature
python -m geokb render     # one Markdown page per method
```

`browse` writes a page for a phone or a laptop with five tabs (progress, sentences, methods, words, code), search, and groups by verb, course, application or library.
It is not part of this site, because it holds the entries as they are when the command runs.

The counts, the tests and what each command checks are in the last sections of [the grammar](#design-knowledge-base), under "What exists".

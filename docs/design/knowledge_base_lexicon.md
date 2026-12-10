---
title: "The Lexicon: the knowledge base as four books"
subtitle: "Design · the page that shows the knowledge base, written from its entries"
short_title: Lexicon
label: design-knowledge-base-lexicon
description: "The Lexicon is one HTML page, written from the knowledge base's entries at every docs build, that shows the dictionary, the encyclopedia, the grammar and the literature, each with a progress board."
date: 2026-12-10
keywords:
  - knowledge base
  - lexicon
  - geokb
---

+++ {"part": "abstract"}

The Lexicon is the knowledge base read as four books: a dictionary, an encyclopedia, a grammar and a literature, each with a board that says how far it has come. It is one HTML page, written from the entries in `knowledge/kb/` every time the docs are built, so the page on this site is always the knowledge base at the commit the site was built from.

+++

{button}`Open the Lexicon <./pages/lexicon.html>`

**Status.** Built. The page opens on its progress boards; everything below says what it shows and how it is made.

## What it is

The knowledge base is a few hundred YAML entries, and a person cannot read it as files.
The Lexicon is the reader for it: one page that works on a phone and a laptop, with a tab per book, a search over every entry, and a link from each entry to the entries it points at and to those that point at it.
It replaces the page that was called "GeoStack knowledge base"; that name stays with the project (the entries, `geokb`, [the design](#design-knowledge-base)).

The four books are set out in the design; in short:

- the **grammar** is how concepts combine (parts of speech, clauses, preconditions, selection);
- the **dictionary** is one entry per word and method (what the name hides, its notations, its links to the stack);
- the **literature** is what has been said (the sentences with their parses, the applications and the chapters);
- the **encyclopedia** is every claim about a method in the world (time, memory, accuracy, how it behaved on the bench), each with its source.

## The tabs

| Tab | Shows | Each item opens |
| --- | --- | --- |
| Progress | one board per book (below) | the entries a bar counts as missing |
| Dictionary | three lists: **methods**, grouped by verb, course, family, scale or status; **words** (nouns, verbs, properties and the other parts), grouped by part, layer or application; and **links to the stack**, grouped by library, status, stack layer or verb | an entry page: what the name hides, its notations (equation and code), its contract and preconditions, its links to the stack, the sentences and chapters that attest it, and the claims about it |
| Encyclopedia | every claim about a method, grouped by source, by criterion (time, memory, accuracy and the rest) or by verb | the method it is about |
| Grammar | the parts of speech; the verb tree (core verbs, the narrower verbs under them, the nouns each takes in the literature and the methods that carry it out); the properties, with who needs and who declares them; the gaps no sentence exercises | the verbs, nouns, properties and sentences it names |
| Literature | the sentences, grouped by application or by question, each with its parse tree, the verdict on every method in every clause, and its plans; the chapters of the courses that include a generated block | the words and methods in each parse |

The search box looks in every entry's name and text, whatever tab is open.
An entry page has a back button, and every name on it that is an entry is a link, so the page can be read as a graph as well as a list.

## What the boards count

Each book keeps its own board, and none counts what the bench has done: the bench's progress is [geobench's results page](https://github.com/jejjohnson/geobench/blob/main/docs/kb/results.md).

| Book | Counts |
| --- | --- |
| Dictionary | for every strategy: says what its name hides; has an equation; has a line of code; was looked for in the stack; is linked to code in the stack; is used by a sentence; is taught in a built chapter; is attested (used by a sentence or taught). Also the links to the stack by status and by library, and the strategies per course |
| Literature | the sentences by application, the readings accepted and rejected, and the chapters that teach a block |
| Grammar | the verbs, nouns and properties that at least one sentence exercises |
| Encyclopedia | the claims by source (illustrative, depends on the data, the bench, a code default, not said) and by criterion |

A bar that is not full links to what is missing, by name, so the board is also a to-do list.
The dictionary's first bars are full today; its attestation bar is not, and that is the one the design says to fill, by writing sentences rather than entries (Rules against bloat, rule 11).

## How it is made

```mermaid
flowchart TD
  K["knowledge/kb/*.yaml<br/>the entries"] -->|load and check| B["browser_data<br/>one JSON record: entries, grammar, claims, progress"]
  C["docs/courses/<br/>which chapters include a block"] --> B
  B -->|written into| T["lexicon.html, the template<br/>one HTML file, its script and styles inside it"]
  T --> P["docs/design/pages/lexicon.html<br/>the page this site links to"]
```

`python -m geokb lexicon` loads the entries, reads the course pages for the chapters that include a generated block, and turns both into one JSON record: every entry with its fields, the ids it points at and the ids that point at it, the grammar, the claims and the progress.
It writes that record into a template (`knowledge/geokb/_src/lexicon.html`) whose script draws the tabs from it, so the page is one file and needs no server.
Only the maths typesetting (KaTeX) and the fonts are fetched from the web when the page opens.

**The page is deterministic.** Entries, keys and lists are written in a fixed order and nothing reads the clock, so the same entries give the same bytes.
That is what lets the site build it and not keep it: the docs workflow runs `make lexicon` before `myst build`, at every push to `main`, and the file is not committed (`.gitignore`).
A change to an entry therefore reaches the page with the next deploy, and the page cannot fall behind the entries the way a committed copy could.

**It shows, it does not decide.** The Lexicon computes nothing that selection, the validator or the renderer do not compute already; it lays their results out.
A verdict on the page is the verdict `python -m geokb select` prints, and a claim is the claim stored in its entry.

## Write it yourself

```bash
make lexicon                                           # docs/design/pages/lexicon.html
cd knowledge && python -m geokb lexicon --out /tmp/lexicon.html   # anywhere else
```

`make docs` and `make docs-serve` write it first, so the button above works in a local build too.
With `pixi run -e docs docs-build`, run `make lexicon` before it.

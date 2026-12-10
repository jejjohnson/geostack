---
label: design-knowledge-base-boundaries
---

# Boundaries: the knowledge base, the bench and the people who use them

J. Emmanuel Johnson · 10 Dec 2026

The knowledge base says what methods are and what they claim; the bench tests a claim in a world it builds; neither speaks for the other.

The knowledge base is a language.
It names methods, says what each name hides, writes them as equations and code, states when they apply, and composes them into answers to questions.
Everything in it is true by definition, by derivation or by citation.

The bench is an experiment.
It chooses a truth, simulates what an instrument would see, runs a method and scores it.
Everything it produces is true of the world it built, at the realism that world has, and no further.

Around these two sit the stack (the code the knowledge base points to and the bench runs) and the courses (which teach the language).
Four kinds of people use them: the maintainer documents, the student learns, the consultant deciphers, and the researcher critiques.
Each asks different things of each piece, and only two of them may change the language.
How the language itself is built is in [the design](#design-knowledge-base); this page draws the lines around it.

## The four pieces

### The knowledge base: the language

The knowledge base is a vocabulary and a grammar for geoscience computation.
Its nouns are the things we compute on (a scene, a column, a field, a catalogue), its verbs are what we do to them (retrieve, detect, quantify, map, regress), and its properties are the conditions that make a method valid (well sampled, independent errors, free of outliers).
A sentence is a question in that language, such as "estimate the methane flux of this plume".
A strategy is one way to carry out a verb, with its settings inside it.

The knowledge base refuses to be married to a name.
"IME" or "matched filter" is not a word of the language; it is a phrase that hides several steps, and the knowledge base writes those steps out (what the name hides, the equation, the code).
It then says when a strategy applies (its preconditions), what it claims (declared costs and accuracy, each with its basis: a paper, a code default, a derivation), and where it lives in the stack (a link to a function at a commit).
Selection reads all of this to say which strategies can answer a sentence and how they chain.

Nothing in the knowledge base is measured by the knowledge base.
Its contents are definitions, derivations and citations, and a claim it holds is a claim, labelled with where it came from.

### The bench: the experiment

The bench, in the [geobench](https://github.com/jejjohnson/geobench) repository, puts claims to the test in a world it controls.
A scenario chooses a truth (a 500 kg/h leak, a Matérn field), a referee that makes it, an observer that turns it into what an instrument would see, and the variants that bend it (no wind, correlated noise, a tiny plume).
A runner applies the plan the knowledge base selected and scores the answer against the truth.

A bench result is only as true as the world that produced it.
Today's referees are simple on purpose: a steady Gaussian plume seen through a linear spectrometer with white noise.
That is the right first rung for isolating mechanisms (the mask misses the faint edges, so the flux comes out low), but it is not a forecast of how the method does on real scenes.
Every result therefore carries its realism, on a ladder of three rungs: the referee; an independent model (real scenes with injected plumes, full radiative transfer, puff or LES plumes); and real truth (controlled releases).

The bench reads the knowledge base to know what to run.
It never writes into it.

### The stack: the code

The stack is the libraries (radtrax, plumax, kernellib, gaussx and the rest), versioned and tested on their own.
The knowledge base points at their functions, and the bench executes them.
Neither owns the code, and a gap found by either becomes an issue in the library that should hold it.

### The courses: the teaching

The courses teach the language.
A chapter includes the generated block of a strategy (its hidden steps, equation and code) rather than retyping it, so the course and the knowledge base cannot drift apart.
A course may show a bench result as an illustration, labelled with its realism, but it teaches what a method is and when to use it, which is the knowledge base's content.

## Four books: grammar, dictionary, literature, encyclopedia

A language has four kinds of book, and the knowledge base needs to know which one each of its parts belongs to.
Today it is mostly a dictionary, with a small grammar, little literature, and encyclopedic claims mixed into the dictionary's entries.

**Grammar** is the rules for combining words.
In the knowledge base it is the parts of speech (verb, noun, property, clause, connective, question), how clauses build a sentence, preconditions acting as agreement rules, and selection acting as the parser.
It is small and closed: the verb list is fixed, and the grammar changes only when a researcher shows, through review, that something cannot be said.

**Dictionary** is one entry per word: what it means, how it is written in other notations, how it is used, and where else to look.
In the knowledge base each strategy and noun is an entry: what the name hides (its meaning), its notations in TeX, NumPy, JAX and the rest (its translations), its preconditions (usage notes) and its links to the stack (cross-references).
It is large and open, and the maintainer adds to it.

**Literature** is what has been said in the language: texts that use the words to do something.
In the knowledge base it is the sentences, the applications they belong to, the course chapters, and the papers a consultant parses into the language.
Parsed and stored with their plans, it is a treebank: a corpus where every text carries its grammatical analysis.

**Encyclopedia** is what is true about the things the words name, in the world.
"IME adds up the excess mass over the plume and divides by a length" is a dictionary definition.
"IME reads 13 to 21 % low on a steady plume seen through a linear spectrometer" is an encyclopedic fact, and so is "IME's accuracy is about 0.5", whoever wrote it.
Every encyclopedic claim has a source, a scope (the conditions under which it holds) and a date, and it can be wrong in a way a definition cannot.

| Book | Is | In the knowledge base on 10 Dec 2026 | Changed by |
| --- | --- | --- | --- |
| Grammar | the rules for combining words | six parts of speech, clause and sentence structure, preconditions, selection | the researcher, through review |
| Dictionary | one entry per word | 166 strategies, 125 nouns, 27 verbs, 19 properties; every strategy says what its name hides and has an equation and code; 66 strategies are attested | the maintainer |
| Literature | what has been said | 11 sentences in four applications; 3 strategies taught in a built chapter | anyone who brings an application, a course or a paper |
| Encyclopedia | what is true in the world | 470 claims about methods: 391 illustrative, 55 that depend on the data, 12 from the bench, 1 code default, 11 not said | evidence: papers and the bench, each with its scope |

The bench is not a fifth book.
It is a laboratory that produces encyclopedic facts about one world at a time, and those facts enter the encyclopedia labelled with that world.

```mermaid
flowchart TD
  A["Applications, courses<br/>new problems, chapters, papers to decipher"] -->|parsed into sentences| L["Literature<br/>sentences with their parses: a treebank"]
  B["Bench and studies<br/>experiments at a named rung, published results"] -->|scoped claims| E["Encyclopedia<br/>claims about the world, with source, scope, date"]
  L -->|attests each entry| D["Dictionary<br/>one entry per word, cited by the literature using it"]
  L -->|what fails to parse, after review| G["Grammar<br/>parts of speech, clauses, preconditions, selection"]
  E -.->|claims about an entry| D
```

Literature drives the language side: it attests dictionary entries and, through review, forces changes to the grammar.
Evidence drives the encyclopedia, whose claims point at the entries they are about without becoming part of them.

### Opinion: how to build them

The knowledge base was built dictionary first: entries were written from the courses and the stack, and sentences came after.
We think the order should be the other way round, because that is how real dictionaries are made.

- **Literature first.** Choose an application, write its sentences, parse them. What fails to parse shows what is missing.
- **No entry without an attestation.** A lexicographer adds a word because it turns up in use, and every entry cites where. Here, a strategy should cite at least one sentence that selects it, or a course chapter that teaches it. The 100 strategies no sentence uses today are not wrong; they are unattested, and we would keep them on a list of candidates rather than delete them or count them as coverage. Attestation in teaching and attestation in use are worth telling apart: a chapter shows a word is worth knowing, a sentence shows it is needed.
- **Grammar changes only when literature forces it.** A new part of speech, criterion or property should arrive with the sentence that could not be said without it. That keeps the grammar small for a reason, not by decree.
- **The encyclopedia gets its own place.** Declared accuracy and costs move out of the definition into claims, each with a source (a paper, a code default, a derivation, the bench at a named rung), a scope and a date. A dictionary entry then points to the claims about it, and two claims can disagree without either being an error.
- **The literature keeps its parses.** Each application stored with its sentences and plans is a test of the grammar (it must still parse) and the attestation of every word it uses.

### Opinion: how useful each is

Each book serves different people, and its usefulness is measured differently from its size.

- **The dictionary** is the most useful day to day: library docs, agents choosing a function, students looking up what a name hides. Its value grows with attestation, not with entries. Its coverage bars (hides, equation, code, looked for) are full, so more entries add little until literature calls for them.
- **The grammar** is the most valuable and the least visible. It is what lets the knowledge base say something new (a sentence nobody wrote before still parses and selects), and what selection, agents and [the planner](#design-knowledge-base-planning) run on. It is also the hardest part to get right, which is why it should move slowly.
- **The literature** is what makes the knowledge base useful to a consultant or a student: worked examples are how people learn a language and how they recognise their own problem. It is the thinnest book today, and we think it is the one to grow next.
- **The encyclopedia** is what decision makers want most (which method works best for my case?) and the most dangerous to get wrong. Facts go stale, hold only under their conditions, and an idealised one reads like a guarantee. Kept thin, sourced and scoped it is very useful; mixed into definitions, it misleads.

The measure we would use for the whole is questions answered, not entries written: sentences parsed and selected, applications deciphered, chapters taught.
An entry nobody cites is a word nobody speaks.

## Meaning and form

The knowledge base has one language, and it is about meaning; Python, C++, TeX and SQL are notations, and they are about form.

A matched filter is one concept: a whitened projection of each pixel's residual onto a target signature, normalised so that its output is in units of the target.
That is its meaning, and it does not change.
It can be written as an equation in TeX, as a solve in JAX, as a loop in C++ or as a paragraph in English.
Those are its forms, and there are as many as there are notations.
Linguists draw this line between meaning and form, and machine translation builds on it with an interlingua: one representation of meaning in the middle that every natural language is translated into and out of.
The knowledge base plays the role of the interlingua.

```mermaid
flowchart TD
  M["The language: meaning<br/>matched filter: a whitened projection onto a target;<br/>needs independent errors"]
  M --> T["TeX<br/>scene as Y ∈ ℝᴺˣᶜ<br/>ŵ = Σ⁻¹t / tᵀΣ⁻¹t"]
  M --> J["JAX<br/>scene as Array[cell, channel]<br/>lx.linear_solve(Σ, t)"]
  M --> C["C++<br/>scene as a 2-D mdspan<br/>cov.llt().solve(t)"]
  M --> S["SQL<br/>scene as a table of pixel rows<br/>no natural form"]
```

The meaning sits once in the language.
Each notation needs two things to write it, a binding for its nouns (a noun as a type) and a spelling for its steps, and some notations have no natural spelling at all.

### Grammar and syntax

The line gives two kinds of rule, and it helps to keep their names apart.

- **Grammar is how concepts combine.** A verb takes a noun with certain properties; a clause chains steps; a precondition must hold for a strategy to apply. Grammar decides whether a plan means something. It belongs to the language.
- **Syntax is how symbols are arranged.** Indentation and brackets in Python, templates in C++, `\frac` in TeX. Syntax decides whether a text is well formed in its notation. It says nothing about whether the plan is valid, and it belongs to each notation.

A program can be well formed and still say something the grammar forbids, such as a matched filter on a scene whose errors are not independent.
That is the gap the knowledge base exists to close.

### Where each piece lives

| Piece | Is | Lives in |
| --- | --- | --- |
| The concept | meaning: what a strategy is, its steps, its preconditions | a dictionary entry |
| Its spellings | form: the same concept in TeX, NumPy, JAX, SQL, C++ | the entry's `notations`, its translations |
| Bindings | how a noun becomes a type in each notation: a scene as a JAX array or an xarray DataArray, a catalogue as a SQL table, a field as a C++ `mdspan` | a glossary per notation, between the language and the code |
| Each notation's own syntax and idioms | einx rather than `.T`, a solve rather than an inverse, macros in MyST | the style guides (`style-python`, `style-math`, `style-code-sketch`), not entries |
| Real programs | texts written in a notation | the stack: literature in that notation, linked from the entries |

Bindings answer an open question of the design, where the bindings from nouns to arrays should live.
They are neither the language (a scene means the same thing in every notation) nor the code (the code uses them, it does not define them).
They are a glossary per notation, kept beside the language.

### Two caveats

Translation is not one to one.
Some concepts have no natural form in some notations (a matched filter in SQL), and some features of a notation have no word in the language (C++ templates, Python decorators).
The language needs a notation's feature only when it changes meaning or cost: precision, memory layout, laziness, parallelism.
Those already sit with the system constraints.

The names invite confusion.
In the knowledge base, *language* means the knowledge base's own language only, and Python, C++, TeX and the rest are called *notations* everywhere, as the entries already do.

## Line against line

Each piece answers one kind of question, and each has things it must never hold.

|  | Knowledge base | Bench | Stack | Courses |
| --- | --- | --- | --- | --- |
| Is | a language | an experiment | code | teaching |
| Answers | what is this method, what does its name hide, when does it apply, how do methods chain to answer a question | how does this method behave in this world, at this realism | how do I run it | how do I learn to use it |
| Holds | nouns, verbs, properties, strategies, sentences, preconditions, declared claims with their basis, links to code | scenarios, referees, observers, runners, metrics, realism labels | functions, classes, tests | chapters, exercises, generated blocks from the knowledge base |
| Its truth is | by definition, derivation or citation | true of the world it built | true when its tests pass | true when it matches the knowledge base |
| Grows by | new applications and sentences, decomposing named methods, reviewing the structure | new scenarios, climbing the realism ladder | new functions, closing gaps | new chapters that include more blocks |
| Never holds | simulations, scores, its own measurements | definitions of methods, or numbers stripped of their realism | which method to choose | its own copy of a definition |
| Lives in | geostack, `knowledge/` | geobench | each library's repository | geostack, `docs/courses/` |

## The people who use them

Four people use the same knowledge base, and they differ in what they bring, what they want back and what they may change.
The bench serves them too, but always as evidence beside the language, never as part of it.
The four uses, with what each may change, are set out in [the design](#design-knowledge-base); this section adds what each wants from the bench.

**The maintainer documents.**
They bring a library, a method or a worked example and want one accurate record of what exists and how it works.
They write entries beneath the existing words: new strategies, notations, examples, declared costs, links to code.
From the bench they want only a pointer: "this strategy was exercised in scenario X".

**The student learns.**
They bring a question and where they are in the course, and want to parse and solve it on their own.
They read the knowledge base through the courses: what a method hides, why its preconditions matter, which strategies a sentence rules out and why.
A bench result is a good illustration ("here is the mask cutting off the plume's edges, and what it costs"), shown with its realism so that it is not mistaken for an accuracy in the field.

**The consultant deciphers.**
They bring someone else's problem in that person's words, with their constraints and data, and want it turned into a question the knowledge base can answer: the parsed sentence, what cannot be answered with the data given, and the options ranked with their trade-offs.
The ranking uses the declared claims; bench results enter as caveats with their realism ("in the idealised case it reads 13 to 21 % low; real scenes add the error of the wind and of clutter").
The consultant deciphers and the client decides.

**The researcher critiques and improves.**
They bring sentences that fail to parse or select, or methods that misbehave, and want a better vocabulary.
This is the role that reads the bench most closely, because a failing variant is evidence that a precondition is missing or a claim is wrong.
Their output is a change to the structure (a new property, a split strategy, a corrected claim with its basis), made through review.
The bench result is the reason for the change, cited, not its content.

**Machines read the language too.**
Selection reads it to rank plans, an agent reads it to choose functions of the stack, and the planner reads a chain of strategies to build one that reads less.
They follow the same rule as people: they act on what the knowledge base claims, and treat bench results as labelled evidence.

| Role | Brings | Wants from the knowledge base | Wants from the bench | May change |
| --- | --- | --- | --- | --- |
| Maintainer (document) | a library, a method, an example | one accurate record | a pointer to where it was exercised | entries under existing words |
| Student (learn) | a question, their progress | what methods hide and when they apply | illustrations, labelled with realism | nothing; their own progress |
| Consultant (decipher) | a client's problem and data | the parsed question and ranked options | caveats, labelled with realism | values for that engagement, kept on the side |
| Researcher (critique) | failing sentences, misbehaving methods | the structure to improve | evidence that a claim or precondition is wrong | the structure, after review |

## How they connect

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

The courses and the bench both read the knowledge base, and the bench runs the stack through the links the knowledge base holds.
A gap any of them finds in the stack becomes an issue in that library.

## Boundary rules

Five rules keep the pieces apart.

1. **The knowledge base holds no simulation, score or run.** It may hold a pointer to a bench result, labelled with the scenario, its realism and the commit that produced it.
2. **The bench defines no method.** It runs the plan the knowledge base selects through the code the knowledge base links. A step the bench needs and the knowledge base lacks is a gap in the knowledge base (or in a library), filed there.
3. **A bench number never overrules a claim on its own.** A claim changes when a researcher reviews the evidence and writes a new claim with its basis, for example "measured in `permian_point_source_v1` at the referee rung".
4. **Each piece keeps its own progress board.** The knowledge base counts what the language covers: what names hide, equations, code, links to the stack, use by sentences, teaching. The bench counts what it has tested: scenarios per sentence, rungs climbed, strategies exercised.
5. **A gap goes to its owner.** A missing word or precondition goes to the knowledge base; missing code goes to an issue in the library; a missing test goes to the bench as a scenario.

### Where the knowledge base still crosses the line

Rule 4 holds since the Lexicon (geostack #417): the knowledge base's board counts the language only, and the bench's progress is geobench's results page.
Two crossings remain on geostack `main`:

- The `measured_by` records of four strategies hold numbers copied from geobench's metrics files (relative flux error, detection rate), and selection prefers them over the declared claims (rule 3). That was the decision of 8 Dec 2026, made before the realism of the referee was in view.
- The `ran` records of eight code links hold what the bench saw when it ran them (rule 1, in part: they name an evidence file, but the text is a bench outcome), and copies of the bench's metrics files live in `knowledge/evidence/geobench/`.

None of this is wrong data: the numbers are reproducible from a geobench commit.
The problem is where they sit and what they may do.
A number from the referee rung that replaces a declared claim swaps an honest guess for an optimistic one, because the referee's linear world with white noise is the one the matched filter assumes.

## Decisions

Three decisions, taken on 10 Dec 2026, bring the knowledge base back inside its boundary.

| Decision | State |
| --- | --- |
| **Progress boards.** The knowledge base's progress counts the language only; "Were run through that code" and "Have a measured result" leave its board, and the bench's progress is geobench's results page. | built, with the Lexicon (#417) |
| **Selection.** Selection ranks plans on the declared claims. Bench results are shown beside a plan as caveats labelled with their realism, and no longer replace the claims. This reverses the decision of 8 Dec 2026. | agreed; not built |
| **Where bench numbers live.** `measured_by` and `ran` become pointers (`exercised_in`: scenario, realism, evidence file). The numbers stay in geobench, and a strategy's page shows them as labelled claims in the encyclopedia. | agreed; not built |

The Lexicon, the page that shows the four books, and the names of the parts are in [the design](#design-knowledge-base), under "The knowledge base and the bench" and in its decision log.
geobench states the same boundary from its side, in [its design of the bench's results](https://github.com/jejjohnson/geobench/blob/main/docs/design/bench_results.md).

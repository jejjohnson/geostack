---
title: "Built chapters: from a chapter card to a chapter page"
subtitle: "Design · working page · how a course chapter grows from its card into a page you can learn from"
short_title: "Built chapters"
description: "The format for built course chapters: one page per chapter beside the course's syllabus, in a fixed order (TL;DR, where it sits, concepts, trade-offs, the build on the course's running example, pitfalls, exercises, what it gave back), with the course's own running example as the main thread and a second case only where it teaches something the first cannot. The pilot is three chapters of the databases course."
label: "design-built-chapters"
date: 2026-12-11
---

+++ {"part": "abstract"}

Every course here is a syllabus: one page, one card per chapter, each card a gist, a line of concepts, a line of trade-offs, a pitfall and a build step.
A card says what a chapter teaches; it does not teach it.
This page fixes how a chapter is *built*: a page of its own that teaches the card, in a format first tried in the Operators course and in the concept docs folded into the courses in December 2026 ([](#am-group-h)).
It records the format, the rules that keep built chapters consistent across courses, and the order they are built in.

+++

:::{important} TL;DR
- **One page per built chapter**, beside the course page: `docs/courses/course_<course>_ch<N>.md`, label `course-<course>-ch<N>-built`, a child of the course in the toc. The course page stays the syllabus; its card gains a note that links the built page.
- **A fixed order of sections:** TL;DR, where the chapter sits, concepts, trade-offs, the build, pitfalls, exercises, a second case (optional), what the chapter gave back, sources.
- **The course's own running example is the main thread.** A second case appears only where it teaches something the main example cannot, and says so.
- **Every concept is explained, not listed:** a bold name, then two to four sentences that say what it is, why it matters here and what it costs.
- **The build is code that runs on the running example,** in the course's code conventions, with the symbols defined first and the units on every line.
- **Pilot:** databases chapters 2, 18 and 19. Read on the live site before any more are built.
:::

(design-built-chapters-why)=
## Why a page per chapter

A card is a few hundred words; a chapter that teaches is a few thousand.
The databases course has 26 cards on one page of about 3,600 lines; building every chapter in place would make the page unreadable and its contents figure useless.
A page per chapter keeps the syllabus as a map and lets each chapter be read, linked and revised on its own.
The Operators course already does this for three chapters ([](#course-operators-ch1-built) is one).

```text
course_databases.md            the syllabus: one card per chapter
│  card 2 ──── "This chapter is built" ────┐
│  card 18 ─── "This chapter is built" ──┐ │
│  …                                     │ │
│                                        ▼ ▼
├── course_databases_ch2.md    a built chapter, in the format below
├── course_databases_ch18.md
└── course_databases_ch19.md
```

(design-built-chapters-format)=
## The format

| Section | What it holds | Comes from |
| --- | --- | --- |
| Frontmatter and abstract | title, subtitle `GeoStack · <Course> · chapter N, built · <date>`, a short title `N · <name>`, an abstract that names the card it builds | the card |
| TL;DR | five to seven bullets: the chapter's claims, each one a sentence a reader could repeat | the page |
| Where the chapter sits | the running example's stage this chapter serves, what it builds on, what builds on it, and what of the card it leaves out | the card's stages and builds-on |
| Concepts | one bold name per concept, each explained in two to four sentences, with the running example in the explanation; tables where a concept has several cases | the card's concepts line, expanded |
| Trade-offs | one or more tables: choice, what it gains, what it costs | the card's trade-offs line, expanded |
| The build | the card's build step, done on the running example: symbols first, then code in the course's conventions, then what the result shows | the card's build and sketch |
| Pitfalls | each pitfall of the card as a caution with the reason it bites and the fix | the card's pitfall |
| Exercises | three to five, each with a folded solution; at least one design question and one query to write | new |
| A second case | optional: the same patterns on another example, only where it teaches what the main one cannot | the plume-watch material, for the courses it was folded into |
| What the chapter gave back | what the running example now has that it did not before, and which chapters use it next | the page |
| Sources and status | where the content came from, and what was and was not run | the page |

The lead of a section may open with an everyday analogy when the idea is new to most readers (a library catalogue for records and pointers, a cloakroom ticket for keys), as the concept docs did; it is never longer than two sentences.

(design-built-chapters-rules)=
## Rules

- **One running example per course.** Each course already has one (the Spanish station archive for databases, the methane pipeline for orchestration, the fusion library for engineering, geoapps for geo-apps). A built chapter uses it for its concepts, its build and most of its exercises, so the syllabus, its figures and the capstone stay consistent.
- **A second case earns its place.** The Permian plume watch, folded into four courses in December 2026, enters a built chapter only where the main example lacks the situation: model versions and content hashes, pipelines that rerun, people editing rows, operators who dispute a notification. The section says in its first sentence what it adds. Once a chapter is built, the plume-watch dropdown on its card is removed; its content lives in the built page.
- **The card stays.** It is the syllabus entry and keeps its fields; the built page adds, it does not replace. A short `seealso` note after the card's lead links the built page.
- **Code conventions are the course's.** The databases course writes SQL in DuckDB's dialect inside `duckdb.sql` calls, PostgreSQL where the chapter needs it, with the shapes header, the equation and the units above each line ([](#course-databases-code-conventions)). Built pages keep them, and say which blocks were run.
- **Labels.** Sections are labelled `course-<course>-ch<N>-built-<section>`; exercises `ex-course-<course>-ch<N>-built-<name>`.
- **Links go down and across, never to claude.ai.** A built chapter links its card, the chapters it builds on and the other courses' chapters it uses.

(design-built-chapters-order)=
## Order

1. **Pilot: databases chapters 2, 18 and 19** (schema design; versioning, time travel and lineage; data quality, constraints and schema evolution). They are core to the records side of a monitoring system and already carry the most material from the folded concept docs. Read them on the live site and adjust this page before building more.
2. **The rest of the records path:** databases 8, 13 and 17, then geo-apps 9 and 13, which hold the remaining plume-watch dropdowns on the records side.
3. **The orchestration chapters with plume-watch material:** 13, 15, 16, 17 and 19, and chapter 21, which is new and short.
4. **Then course by course,** core chapters first, in the order of each course's core path.

(design-built-chapters-status)=
## Status

| Chapter | Page | Status |
| --- | --- | --- |
| Operators 0, 1, 2 | `course_operators_ch0.md` to `ch2.md` | built before this page; they follow their own derivation-first variant of the format |
| Databases 2 · Schema design | `course_databases_ch2.md` | pilot |
| Databases 18 · Versioning, time travel and lineage | `course_databases_ch18.md` | pilot |
| Databases 19 · Data quality, constraints and schema evolution | `course_databases_ch19.md` | pilot |

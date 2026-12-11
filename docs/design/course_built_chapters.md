---
title: "Built chapters: from a chapter card to a chapter page"
subtitle: "Design · working page · how a course chapter grows from its card into a page you can learn from"
short_title: "Built chapters"
description: "The format for built course chapters: one prose-led page per chapter beside the course's syllabus, starting from a concrete problem on the course's own running example, with every idea explained in paragraphs and the build spread through them, carried by a template (docs/templates/built-chapter.md) and a skill (build-course-chapter). The pilot is three chapters of the databases course, with chapter 18 as the worked example."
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
- **Prose first.** Every idea is explained in paragraphs, on the running example; code, equations and the odd table sit inside the prose, introduced before and interpreted after. This is the rule the pilot's first draft broke, and the one that matters most.
- **A fixed shape:** TL;DR, the problem the chapter starts from, three to five idea sections with the build spread through them, choosing between options, where it goes wrong, exercises, a second case (optional), what the chapter gave back, sources.
- **The course's own running example is the main thread.** A second case appears only where it teaches something the main example cannot, and says so.
- **The build is code that runs on the running example,** in the course's code conventions, in short blocks inside the prose, and every number on the page comes from that run.
- **A template and a skill carry it:** `docs/templates/built-chapter.md` and the `build-course-chapter` skill; [](#course-databases-ch18-built) is the worked example.
- **Pilot:** databases chapters 2, 18 and 19. Read on the live site before any more are built.
:::

(design-built-chapters-why)=
## Why a page per chapter

A card is a few hundred words; a chapter that teaches is a few thousand.
The databases course has 26 cards on one page of about 3,600 lines; building every chapter in place would make the page unreadable and its contents figure useless.
A page per chapter keeps the syllabus as a map and lets each chapter be read, linked and revised on its own.
The Operators course already does this for three chapters ([](#course-operators-ch1-built) is one).

(fig-design-built-chapters-workflow)=
::::{div}
:class: gs-figure

<div class="gs-flow" aria-label="How a chapter is built: from the card and its sources, to the problem, the build run first, the prose, the render, and the merge">
<div class="gs-step gs-step-data"><span class="gs-name">The card and its sources</span><span class="gs-q">the chapter card, the course's running example and conventions, any dropdown or doc it absorbs</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">The problem</span><span class="gs-q">a concrete situation on the running example that the chapter will answer</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-physics"><span class="gs-name">The build, run first</span><span class="gs-q">every number on the page comes from this run; a surprise becomes a pitfall</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name">The prose</span><span class="gs-q">the template filled in: each idea in paragraphs, the code inside them</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-assemble"><span class="gs-name">Rendered for review</span><span class="gs-q">built with the site's theme and read as a page before anything merges</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-orch gs-step-dashed"><span class="gs-name">Merged</span><span class="gs-q">only when asked; the card links the built page</span></div>
</div>

:::{div}
:class: gs-figcap
How a chapter is built, in the order the `build-course-chapter` skill follows. The course page stays the syllabus; each built chapter is a page of its own beside it (`course_<course>_ch<N>.md`), linked from its card.
:::
::::

(design-built-chapters-format)=
## The format

A built chapter reads like a chapter of a good textbook: it starts from a concrete situation on the course's running example, a person with a question and a number that changed, and every section after it helps answer that question, with the last one answering it outright.
The template, `docs/templates/built-chapter.md`, gives the shape and the `build-course-chapter` skill the steps; [](#course-databases-ch18-built) is the page to read before writing one.

| Section | What it holds |
| --- | --- |
| Frontmatter, abstract and TL;DR | the card it builds, the problem, and four to six claims a reader could repeat, the last one with the build's number |
| The problem | two or three paragraphs: the situation, why a naive approach fails, and the question; then where the chapter sits in the course |
| Three to five idea sections | each idea in paragraphs (what it is, why the problem needs it, what it costs), with its part of the build inside: a sentence before each code block and the run's result after it |
| Choosing between options | trade-off pairs in prose, the other options in a sentence each, and a stated opinion |
| Where it goes wrong | one short paragraph per mistake: what people do, why it bites, what to do instead; a pitfall the build hit comes first |
| Exercises | three to five, each with a worked solution in sentences |
| A second case | optional, only where it teaches what the main example cannot |
| What the chapter gave back, sources | what the running example now has, which chapters use it next, and what ran |

**The prose.**
Every idea is explained in sentences; a bold term appears once, inside the sentence that defines it.
Bold-label fragments, tables standing in for explanations, and a folded block of code followed by a table of results are what this format replaces: the pilot's first draft was written that way and read as scaffolding.
Equations are introduced by a sentence and followed by a "where …" clause and one "Intuitively, …" sentence.
**Figures.**
A diagram is an HTML figure in the site's kit, never a Unicode or ASCII drawing in a text block: a labelled `gs-figure` with raw HTML, from the shared classes (`gs-flow`, `gs-step`, `gs-arrow`, …) or a `gs-co-` class added to `geostack.css`, with a caption that says what to notice.
A diagram that needs real geometry (a schema whose connectors run from one column to another, a timeline) is drawn as SVG by a `make_svgs.py` beside it, in a light and a dark file with the colour tokens baked in, and the page shows the one that matches the theme; [](#fig-course-databases-ch2-built-star) is one, and mystmd's sanitiser is why it cannot be inline SVG.
It uses the colour tokens, so it reads in both themes, and it fits a 390 px phone.

The voice is the stack author's teaching voice: "we" walking the reader through, "I" for a judgement, plain words, sentences of uneven length, parentheses for glosses, and no em dashes.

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
4. **Then course by course,** core chapters first, in the order of each course's core path, starting with databases (whose records path is already half built).

(design-built-chapters-status)=
## Status

| Chapter | Page | Status |
| --- | --- | --- |
| Operators 0, 1, 2 | `course_operators_ch0.md` to `ch2.md` | built before this page; they follow their own derivation-first variant of the format |
| Databases 2 · Schema design | `course_databases_ch2.md` | built, merged |
| Databases 18 · Versioning, time travel and lineage | `course_databases_ch18.md` | built, merged; the worked example of the format |
| Databases 19 · Data quality, constraints and schema evolution | `course_databases_ch19.md` | built, merged |
| Databases 8 · Events and detections | `course_databases_ch8.md` | built, merged |
| Databases 13 · Analytical queries | `course_databases_ch13.md` | built, merged |
| Databases 17 · Transactions and concurrency | `course_databases_ch17.md` | built, merged |
| Geo-apps 9 · Identity | `course_geo_apps_ch9.md` | built, merged |
| Geo-apps 13 · Concurrent writes | `course_geo_apps_ch13.md` | built, merged |
| Orchestration 13 · Caching and incremental recompute | `course_orchestration_ch13.md` | built, merged |
| Orchestration 15 · Failure | `course_orchestration_ch15.md` | built, merged |
| Orchestration 16 · Reproducibility and provenance | `course_orchestration_ch16.md` | built, merged |
| Orchestration 17 · Observability and cost | `course_orchestration_ch17.md` | built, merged |
| Orchestration 19 · Training at scale | `course_orchestration_ch19.md` | built, merged |
| Orchestration 21 · Pipelines that read their own records | `course_orchestration_ch21.md` | built, merged |
| Databases 0 · Why databases | `course_databases_ch0.md` | built, merged |
| Databases 1 · Tables and the core operations | `course_databases_ch1.md` | built, merged |
| Databases 3 · Snapshots: reference data | `course_databases_ch3.md` | built, merged |
| Databases 4 · Fixed sites, changing values: time series | `course_databases_ch4.md` | built, merged |
| Databases 5 · Fields over time: datacubes | `course_databases_ch5.md` | built, merged |
| Databases 6 · Model runs and states | `course_databases_ch6.md` | built, merged |
| Databases 7 · Moving objects | `course_databases_ch7.md` | built, merged |
| Databases 9 · Hierarchies | `course_databases_ch9.md` | built, merged |
| Databases 11 · Query processing | `course_databases_ch11.md` | built, merged |
| Databases 12 · Spatial and spatiotemporal queries | `course_databases_ch12.md` | built, merged |
| Databases 14 · Storage engines | `course_databases_ch14.md` | built, merged |
| Databases 15 · Indexes in practice | `course_databases_ch15.md` | built, merged |
| Databases 20 · Object storage | `course_databases_ch20.md` | built, in review |
| Databases 21 · Array stores | `course_databases_ch21.md` | built, in review |
| Databases 22 · Lakehouse | `course_databases_ch22.md` | built, in review |
| Databases 23 · Catalogues and discovery | `course_databases_ch23.md` | built, in review |

---
title: "<Chapter name from the card>: <what this page shows, in a few words>"
subtitle: "GeoStack · <Course> · chapter <N>, built · <D Month YYYY>"
short_title: "<N> · <Short name>, built"
description: "One paragraph: the problem the chapter starts from, what it teaches on the course's running example, and what the build shows. Written as prose, not a list."
label: "course-<course>-ch<N>-built"
date: "<YYYY-MM-DD>"
keywords: ["<course>", "<topic>", "<tool>"]
numbering:
  figure: true
  table: true
  equation: true
---

<!--
How to use this template
========================
Copy it to docs/courses/course_<course>_ch<N>.md, add the page as a child of
its course in myst.yml, and follow .claude/skills/build-course-chapter. The
format and its reasons are in docs/design/course_built_chapters.md; the
worked example is docs/courses/course_databases_ch18.md.

The one rule that matters most: every idea is explained in sentences. A
section is paragraphs; code, equations and the odd table sit inside the
prose, each introduced before and interpreted after. Bold labels with a
clipped sentence after them, tables standing in for explanations, and a
folded block of code with a results table are what this template replaces.

Delete these comments, and every placeholder in angle brackets, before
committing.
-->

+++ {"part": "abstract"}

The <ordinal> chapter of the [<course>](#course-<course>) course, built.
It takes the card for [<chapter name>](#course-<course>-ch<N>) and works through it on the course's <running example>, starting from <the problem in one clause>.
Along the way we build <the two or three things the chapter adds>.

+++

:::{important} TL;DR
<!-- Four to six bullets. Each is a full sentence a reader could repeat to a
colleague, and the last one states what the build showed, with its number. -->
- <The chapter's main idea, stated as a claim.>
- <The second idea.>
- <The third idea.>
- <What the build showed, with the number it produced.>
:::

(course-<course>-ch<N>-built-problem)=
## The problem: <a concrete situation, in a few words>

<!-- Start from a real situation on the running example: a person, a date, a
number that changed, a question someone asks. Two or three paragraphs. Say
why the situation is hard for a naive approach, and end on the question the
rest of the chapter answers. -->

<Then one paragraph that places the chapter: the running example's stage it
serves, the chapters it builds on (as links) and why each is needed.>

(course-<course>-ch<N>-built-<first-idea>)=
## <First idea, named plainly>

<!-- Define the idea in words first, on the running example. Then why the
problem needs it, then what it costs. Two to four paragraphs. Bold a term
once, where it is defined, inside a sentence. -->

(course-<course>-ch<N>-built-<second-idea>)=
## <Second idea>

<!-- Introduce the code before it: what we are about to build and the one
line in it that matters. -->

```python
# Shapes: <the sizes in this block>

# <marker if it calls the stack>
# <the equation this line computes, in Unicode>   [<units>]
<code>
```

<!-- Then say what running it gave, with the actual numbers, and what that
means for the problem. Every number here comes from a run. -->

<!-- An equation is introduced by a sentence, defined symbol by symbol before
it, followed by a "where ..." clause and an "Intuitively, ..." sentence. -->

```{math}
:label: eq-course-<course>-ch<N>-built-<name>
<equation>
```

where <each symbol not yet defined>.
Intuitively, <what it says in words>.

<!-- A diagram is an HTML figure in the site's kit, never a Unicode or ASCII
text block: a labelled {div} of class gs-figure holding raw HTML (gs-flow,
gs-step, gs-arrow, gs-split, gs-pair, or a gs-co- class of its own in
docs/assets/geostack.css), then a gs-figcap that says what to see in it. It
uses the colour tokens so it reads in both themes, and fits a 390 px phone.
See "How a figure is built" in docs/design/courses_migration.md.
A diagram with real geometry (a schema with connectors, a timeline) is a
drawn SVG pair instead, written by a make_svgs.py beside it and shown with
{image} directives classed gs-only-light and gs-only-dark: the ER star of
course_databases_ch2.md and its docs/images/course_databases_ch2/make_svgs.py.
mystmd strips inline <svg>. -->

(fig-course-<course>-ch<N>-built-<name>)=
::::{div}
:class: gs-figure

<div class="gs-flow" aria-label="<what the figure shows, in words>">
<div class="gs-step gs-step-data"><span class="gs-name"><first box></span><span class="gs-q"><what it holds></span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit"><span class="gs-name"><second box></span><span class="gs-q"><what it holds></span></div>
</div>

:::{div}
:class: gs-figcap
<What the figure shows, and what to notice in it.>
:::
::::

(course-<course>-ch<N>-built-<third-idea>)=
## <Third idea>

<!-- Same shape. Three to five idea sections in all; each one ends by tying
back to the problem. The last idea usually answers the opening question
outright, in a sentence. -->

(course-<course>-ch<N>-built-tradeoffs)=
## Choosing <what the reader has to choose>

<!-- Prose, not a table: trade-off pairs ("X ... whereas Y ..."), then the
other options in a sentence each, then a stated opinion for this archive or
pipeline. -->

(course-<course>-ch<N>-built-pitfalls)=
## Where it goes wrong

<!-- Three or four short paragraphs, one mistake each: what people do, why
it bites, what to do instead. Put a pitfall the build hit first. -->

(course-<course>-ch<N>-built-exercises)=
## Exercises

::::{exercise} <Short title>
:label: ex-course-<course>-ch<N>-built-<name>
<A question on the running example: one design question, one query or code
to write, one that changes the situation.>
::::

::::{solution} ex-course-<course>-ch<N>-built-<name>
:class: dropdown
<A worked answer in sentences, with code where the question asks for it.>
::::

(course-<course>-ch<N>-built-second-case)=
## A second case: <the situation the main example lacks>

<!-- Optional. Only where a second example teaches what the main one
cannot. Its first paragraph says what it adds; it ends by showing the
structure carries over. -->

(course-<course>-ch<N>-built-gave)=
## What the chapter gave back

<One paragraph: what the running example has now that it did not, and which
chapters use it next.>

:::{admonition} Sources and status
:class: dropdown
Built on <date> from the chapter card ([](#course-<course>-ch<N>)) and <other sources>. The format is [](#design-built-chapters).
<What ran, on which versions, with which data; what did not run.>
:::

---
name: build-course-chapter
description: Build a course chapter as a page of its own — prose-led, on the course's running example, from the template in docs/templates/built-chapter.md — with a build that runs, then render it with the site's theme for review. Use when asked to build, write, expand or rewrite a course chapter, turn a chapter card into a page, or fold an artifact or concept doc into a chapter.
---

# Build a course chapter

A course page (`docs/courses/course_<course>.md`) is a syllabus: one card per
chapter. A *built* chapter is a page beside it that teaches the card. The
format, its reasons and the order chapters are built in are in
`docs/design/course_built_chapters.md`; the worked example to read before
writing is `docs/courses/course_databases_ch18.md`.

## 1. Gather before writing

1. Read the chapter's card in full (its gist, builds-on, concepts,
   trade-offs, geoscience, ML, toolbox, pitfall and build) and the course's
   running example, stages and code conventions at the top of the course page.
2. Read any plume-watch dropdown on the card, and any concept doc or
   artifact the chapter should absorb. Their content moves into the page and
   the dropdown is removed from the card.
3. Read the chapters the card builds on, at least their cards, so the page
   links them where it uses them.

## 2. Find the problem

Before any section, write down the concrete situation the chapter starts
from: a person, a date, a number that changed, a question someone asks, all
on the course's running example. Chapter 18's is a heat report whose count
of hot days halved after a correction, and a health service asking which
number is right. Every idea section must help answer that question, and the
last one answers it outright.

## 3. Run the build first

Write the build as a script and run it before writing prose, so every
number on the page is real:

- the course's code conventions (databases: DuckDB via `duckdb.sql`, or
  PostgreSQL via `psycopg`, with the shapes header and the equation and units
  above each line);
- illustrative data, said to be illustrative, never presented as a real
  provider's record;
- a local PostgreSQL works as the `postgres` user
  (`su postgres -c initdb …`, `pg_ctl … -o "-k <dir> -p <port>"`); DuckDB is
  `pip install "duckdb<2"` in a scratch venv (2.0 changed the result API the
  course's sketches assume).

When the run surprises you, that is usually the chapter's best pitfall.

## 4. Write it, prose first

Copy `docs/templates/built-chapter.md` and fill it in. The rules that make
it read well:

- **Every idea is explained in sentences.** Two to four paragraphs per idea:
  what it is, on the running example; why the problem needs it; what it
  costs. Bold a term once, inside the sentence that defines it.
- **No bold-label fragments, no explanatory tables.** "**Partial unique
  indexes** say at most one …" as a whole section is what this replaces.
  Tables are for genuinely tabular facts, and trade-offs and pitfalls are
  prose.
- **Code in short blocks inside the prose.** Introduce each block (what we
  build and the line that matters), then say what running it gave, with the
  numbers, and what that means for the problem. No folded build dump with a
  results table.
- **Diagrams are HTML figures, never Unicode or ASCII text.** Use the
  site's kit: a labelled `{div}` of class `gs-figure` with raw HTML inside
  (`gs-flow`, `gs-step`, `gs-arrow`, `gs-split`, `gs-pair`), and a
  `gs-figcap`. A shape the kit lacks gets a `gs-co-` class of its own in
  `docs/assets/geostack.css`, built from the colour tokens so it reads in
  both themes, and fitting a 390 px phone. The rules are in "How a figure
  is built" in `docs/design/courses_migration.md`.
- **A diagram with real geometry** (a schema with connectors, a timeline, a
  graph) is drawn as SVG instead: a `make_svgs.py` in
  `docs/images/<page>/` writes a light and a dark file with the colour
  tokens of `geostack.css` baked in, and the page shows them with two
  `{image}` directives classed `gs-only-light` and `gs-only-dark` inside a
  `gs-co-er-scroll` div (it scrolls sideways on a phone instead of
  shrinking its text). mystmd strips inline `<svg>`, and a raw `<img>` is
  not copied into the site, so use `{image}`. The entity-relationship star
  of `course_databases_ch2.md` is the example. Look at the render, and
  draw it again if it only boxes things up without showing how they
  connect.
- **Equations** are introduced by a sentence, followed by "where …" for any
  symbol not yet defined and one sentence starting "Intuitively,".
- **The voice** is Eman's teaching voice: "we" walking the reader through,
  "I" for a judgement ("For this kind of data I prefer …"), plain words,
  sentences of uneven length chained with "which", "as", "whereas" and "so",
  parentheses for glosses. No em or en dashes. No "moreover",
  "additionally", "crucial", "leverage", "delve", colon reveals or
  three-word punch lines. If the `eman-prose-tech` skill is available, load
  it and run its checker on the page (`--register notes`; a mean sentence
  length up to about 28 words is fine for a chapter).
- **Exercises** stay structured: three to five, each with a worked
  solution in sentences. Run any query a solution gives, or say it was not
  run.

## 5. Wire it in

- Add the page as a child of its course in `myst.yml`.
- On the card, add after the lead
  `:::{seealso}` "This chapter is built: [<title>](#course-<course>-ch<N>-built) …" `:::`,
  and remove the card's plume-watch dropdowns; retarget any links to them
  (`grep -rn "<old label>" docs`).
- Update the status table in `docs/design/course_built_chapters.md` and a
  line in the course's "Sources and status" note.

## 6. Check and render

1. `uv run --group docs myst build --site`: no warnings.
2. `uv run --group lint pre-commit run --files <changed files>`; revert any
   reformatting of files you did not change.
3. Render with the site's theme before asking for review. If the theme
   download is blocked, clone it
   (`git clone --depth 1 https://github.com/myst-templates/book-theme.git <dir>`),
   point `site.template` in `myst.yml` at it for the build only, run
   `myst build --html`, serve `_build/html`, and print the page to PDF with
   Playwright with every `<details>` opened. Afterwards undo only the
   template line (a `sed` back to `template: book-theme`), not the whole file:
   `git checkout -- myst.yml` would also drop the toc entries you added.
   KaTeX and Font Awesome come from npm (`npm install katex@0.15.2
   font-awesome@4.7.0`) routed in place of their CDN URLs if the CDN is
   blocked. Send the PDF; Eman reviews rendered pages before deciding.

Merge only when asked.

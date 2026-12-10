---
title: "Papers"
subtitle: "GeoStack · papers · 10 December 2026"
short_title: "Papers"
description: "The papers planned on top of the stack. Each one has a page here that holds its claim, its model, what was checked before any code was written, the experiments, the libraries that carry it and the work still missing."
label: "papers"
date: "2026-12-10"
---

+++ {"part": "abstract"}

The papers planned on top of the stack. Each one has a page here that holds its claim, its model, what was checked before any code was written, the experiments, the libraries that carry it and the work still missing.

+++

An [application](#app-application-stack) says what the stack is for, and a campaign such as the [methane campaign](#campaign-methane) says in what order it is built. A paper is narrower than both: one claim, tested on data, with a venue and a deadline. Its page is a proposal until the experiments run, and it is rewritten into the write-up as the results arrive.

| Paper | Claim | Application | Status |
|---|---|---|---|
| [Persistency as a latent emission process](#paper-persistency) | A continuous-time hidden Markov model of a methane source predicts held-out overpasses better than independent-overpass persistency | [Sources](#app-sources) | Proposal, version 3 |

## What a paper page holds

1. **The claim**, in one sentence that an experiment can refute.
2. **The model**, with a link to the page that derives it.
3. **The feasibility audit**: what was measured before committing to the claim, and the prototype script under `docs/papers/prototypes/` that prints those numbers.
4. **The plan**: structure, experiments, data and venue.
5. **The stack**: which library carries each part, and the gaps, each with the library it belongs in.
6. **Risks and open questions.**

A number on a proposal page comes from its prototype script and is marked as preliminary. Once the paper's experiments are stages of a pipeline, the page takes its numbers from the pipeline outputs instead.

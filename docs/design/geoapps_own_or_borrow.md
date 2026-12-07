---
title: "geoapps: what to own, what to borrow"
subtitle: "Design · geoapps · the apps over what GeoStack writes, and which of them we build"
short_title: "What to own, what to borrow"
description: "geoapps is the set of apps over what GeoStack writes. One rule decides every tool: own what writes and has rules, build only where the experience is the product, and borrow everything else."
label: "design-geoapps"
date: 2026-12-05
keywords: ['geoapps', 'PostGIS', 'FastAPI', 'eoAPI', 'marimo', 'Keycloak', 'design']
numbering:
  figure: true
  table: true
---

(design-geoapps-tl-dr)=
## TL;DR

geoapps is the set of apps over what GeoStack writes: where people explore results, label and attribute events, track notifications, keep shared tables, and publish. One rule decides every tool: **own what writes and has rules, build only where the experience is the product, and borrow everything else.**

- **Own:** one Postgres with PostGIS and a concrete schema (scene to notification, plus the team tables), history on every row, and a FastAPI that takes writes with rules.
- **Build, from libraries:** one React web app with three areas: the review app (labelling and attribution), the team tables (a grid on react-data-grid), and the power console (the same app with a power role and a lab area).
- **Borrow:** eoAPI for search and tiles, marimo for the research workbench, Prefect for orchestration, MLflow for runs, GeoLibre and RustGIS for viewing, Superset or Metabase for dashboards, and the organisation's Keycloak for sign-in.

The research workbench comes first; then the review app, for one in-house labeller; the team tables as soon as the first views exist; and the public site once there are results to show.

(design-geoapps-own-build-borrow)=
## Own, build, borrow

Every tool in this doc lands in one of three places, decided by what it writes:

|  | What | Why |
| --- | --- | --- |
| Own | the schema, its history and the write rules: Postgres, SQLAlchemy, Alembic, FastAPI | the rules about labels, attributions and notifications are the core of the work, and nobody sells them |
| Build | one React app: review app, team tables, power console | here the experience is the product, and every edit must go through our rules |
| Borrow | serving, tiles, notebooks, orchestration, run tracking, viewers, dashboards, sign-in | good tools exist; we point them at our Postgres and our files |

Even what we build is assembled from maintained libraries (MapLibre, deck.gl, Terra Draw, TanStack, react-data-grid). Nothing is written from scratch that a library already does.

(design-geoapps-the-seam)=
## The seam

The GeoStack libraries stop at open formats and one schema: files on object storage with their STAC items, and rows in our Postgres. Everything below that line reads them; only the write API changes them.

:::{figure} ../images/geoapps_own_or_borrow/seam.svg
:label: fig-design-geoapps-seam
:alt: We own the schema, the write API and one web app; the rest is borrowed
:width: 100%

The seam: what geoapps owns and what it borrows.
:::

The accented boxes are ours. Every other box is a borrowed tool that could be swapped without touching the stack, and Keycloak signs people into all of them.

(design-geoapps-six-kinds-of-app)=
## Six kinds of app

geoapps serves six groups of people, all reading the same seam. They differ in who uses them, how much they may write, and how much we build.

| Kind | Users | Writes | Built by us | Build |
| --- | --- | --- | --- | --- |
| 1. Ad-hoc analysis | analysts, us | rarely | nothing | now |
| 2. Research workbench | researchers improving the ETL and the models | products, through pipelines | notebooks and recipes | first |
| 3. Review app | the internal team: one labeller first, more later | labels, attributions, notifications | the web app and the API | after the workbench |
| 4. Public site | anyone | never | one export step and a static page | once there are results |
| 5. Power console | data engineers on the team | anything, through the API | a power role and a lab area in the web app | grows with the review app |
| 6. Team tables | analysts, government relations, focal points: everyone in the pipeline | notes, contacts, follow-up status, in the columns their role allows | a grid area in the web app, on a curated schema | early: Mathesar first, our grid when ready |

Three of them (3, 5 and 6) are one codebase: one React app and one API, with areas switched on by role.

The campaign's phases map onto them:

| Phase | What happens | Where |
| --- | --- | --- |
| 0 Explore | find and view scenes, layers and candidates | ad-hoc analysis; the public site for results |
| 1 Reference | label candidates | review app |
| 2 Learn | train models, compare versions | research workbench |
| 3 Monitor | scheduled runs and the Watchlist's alerts | Prefect, watched from the power console |
| 4 Attribute | link events to assets, notify operators | review app; team tables for the follow-ups |
| 5 Analyse | persistence, totals, reports | research workbench; reports and dashboards from the views |

Each section below answers the same questions in the same order: who and why, what they use, how it runs, where it touches the stack, and when.

(design-geoapps-1-ad-hoc-analysis)=
### 1. Ad-hoc analysis

**Who and why.** Analysts, and us, want to open a layer, query it, overlay infrastructure and answer a one-off question without writing code. Nothing here is built; the tools exist.

**What they look at.** Three kinds of layer, usually together, with the infrastructure as the backdrop:

| Layer | Examples | Served as | In the tools |
| --- | --- | --- | --- |
| Rasters | scenes, enhancement maps, gridded fluxes | COGs, tiled by TiTiler | styled and stretched; values read at a click |
| Vectors | facility outlines, pipelines, plume masks, country and basin boundaries | PostGIS tables, daily GeoParquet, vector tiles from tipg or PMTiles | styled by attribute; joined and buffered in SQL |
| Points | detections, wells, compressor stations, ground sensors | PostGIS tables, daily GeoParquet | filtered by attribute and time, clustered or binned when zoomed out; a click opens the record |

**Tech.**

- [GeoLibre](https://github.com/opengeos/geolibre): a SQL workspace on DuckDB-WASM Spatial, with vector edits written back to their source. It reads our data two ways: live from STAC and PostGIS, and from the daily GeoParquet files. A browser cannot open a Postgres connection, so the web build reads live data through tipg; direct PostGIS is likely the desktop app. To test before relying on it.
- [RustGIS](https://github.com/opengeos/RustGIS): live PostGIS on desktop, DuckDB Spatial when DuckDB is installed, and a `rustgis` Python package that runs the same engine. It is young, so a user's choice, not a dependency.
- QGIS: the safe choice for heavy PostGIS editing.

**How it runs.** Almost nothing to deploy. Desktop tools are installed on each analyst's machine and connect to Postgres with a read-only database user. GeoLibre's web build is static files, hosted once and pointed at tipg, TiTiler and the GeoParquet bucket; in Jupyter or marimo it is a pip install.

**Where it touches the stack.** Only at the seam: these tools read what geotoolz, xrtoolz and the GeoModels write, and never run our JAX code. GeoLibre's Python package embeds it in notebooks, which is the bridge to the workbench.

**When.** Now: install, point at the files and the database, done.

(design-geoapps-2-research-workbench)=
### 2. Research workbench

**Who and why.** Researchers who improve the ETL and the models want to show layers, change a step, run it and see the output on a map; then run the same change on the archive, see the results and compare model versions. That is an app to look at, a notebook beside it, and scripts and jobs behind it.

**Tech.**

- marimo: the notebook and the app in one (how it works is below). Already used in geostack.
- A map inside it: lonboard (deck.gl in notebooks, fast for millions of features) or leafmap with its MapLibre backend; anywidget for anything custom.
- Scripts: pipekit recipes. The same operator graph runs on one tile in the notebook and on the archive in batch, so the researcher improves the real ETL, not a copy.
- Local tracking: DVC versions data files, label snapshots and model weights beside the code in git, with the files in blob storage; `dvc repro` reruns only the stages whose inputs changed, and `dvc exp` compares experiments on a laptop or a GPU VM.
- Running jobs: a recipe is sent from the notebook to Prefect, or to the cluster, as a backfill over a region or a period; the notebook shows its status and opens the outputs when they land, and Prefect's UI shows the run in full.
- Results and model versions: MLflow lists runs and their metrics side by side; our model\_version table says which labels, retrieval and snapshot each model used; the GeoBench graders score every version on the same cards, so two versions are compared on equal terms.
- Browsing storage: a file browser over the buckets and containers inside the notebook (fsspec or obstore, for Azure Blob, S3 and GCS); a STAC browser for the catalogued products; Icechunk's history to open any past snapshot of a versioned store. What is found there opens on the same map, or in GeoLibre.

An experiment follows one path: DVC on a laptop while it is rough; a Prefect flow once it is worth keeping, with its runs in MLflow; and its model registered in model\_version, where the review app and the reports can see it.

**How marimo works.** A marimo notebook is a plain `.py` file whose cells are reactive: change a slider and every cell that depends on it reruns. The same file opens two ways: `marimo edit` is the notebook with its code, and `marimo run` serves it as a web app that shows only the widgets, maps, tables and plots. Widgets come from Python (`mo.ui` sliders, dropdowns, forms and tables, and any anywidget, such as a lonboard map), so there is no front-end code. It is not a framework with an API to build against: what we build is notebooks, and logic that keeps being reused moves into pipekit or the API, leaving the notebook a thin layer of widgets.

**How it runs.** Three ways, from simplest:

1. On a laptop or a GPU VM: `marimo edit` or `marimo run`, nothing else.
2. Shared with the team: one container image holding the stack, marimo and a folder of notebooks, each served as an app behind Keycloak (through oauth2-proxy). marimo may also mount notebooks inside our FastAPI app (`marimo.create_asgi_app`); to check. Heavy work never runs in that container: it goes to Prefect or the cluster.
3. As a static page: exported to WebAssembly, with no server. JAX and most of the stack do not run there, so only for light pages.

Each viewer of a served notebook gets their own Python process: fine for a team, not for many users. Prefect's server and MLflow's tracking server run as their own containers beside it.

**Where it touches the stack.** Everywhere: geotoolz, pipekit, the GeoModels and the GeoBench graders run live here. This is where the stack is the app.

**When.** First. It is the cheapest to build and the one that improves the science.

(design-geoapps-3-review-app-labelling-and-attribution)=
### 3. Review app: labelling and attribution

**Who and why.** The internal team: one labeller at first, more as the team grows. Labellers draw and judge plume masks; attributors link an event to an asset, see who operates and owns it, send the notification and track the reply. Most of their time goes to browsing infrastructure, events, notifications and reports, mostly as tables that already carry the joins. They need a map, forms, the relationships between entities, roles and an audit trail, and every decision must land in our schema through rules. We build it rather than adopt Label Studio, because building the labeller is how we learn what labelling plumes needs and shape it around scenes and the map.

**What they browse.** Five views, each a table first, with the map and the relationship graph beside it:

- Infrastructure: facilities and assets, with their operator and owner as of a date, the events at each, and when each was last observed.
- Operators and owners: each company with its assets, open events, notifications and how fast it replies; ownership followed up to the parent company.
- Events: each detection with its scene, mask, emission rate and uncertainty, the asset it is attributed to, and the model version and retrieval that produced it.
- Notifications: what was sent, to whom, when and for which events, and the reply; a timeline per operator.
- Reports: the monthly and per-country summaries, each tied to the snapshot it was built from, so a number in a report opens the rows behind it.

**Augmented tables.** The joins live in the database, not the browser. Each view is a Postgres view (materialised where it is slow), served by the API as one endpoint with filtering, sorting and paging done in SQL; the history columns let any table be read as of a past date. In the browser, TanStack Table gives grouping, pinned columns, faceted filters and an expandable row with the joined detail; TanStack Virtual keeps long tables fast; and any cell that names an entity opens it on the map or in the graph. Reports are rendered on the server from the same views, so a report and its table never disagree.

**Relationships.** The infrastructure graph stays in ordinary Postgres tables with dates of validity, queried with recursive SQL and drawn in the browser; a graph extension or a graph database only if traversals become slow, which is unlikely at our scale. Splink links the same company spelled differently across registries, and trigram search finds a company from a half-remembered name.

**Front end.** One React app, assembled from libraries (the shared shell is under Supporting pieces):

| Need | Library |
| --- | --- |
| Map | MapLibre GL JS with deck.gl layers |
| Rasters | COG tiles through TiTiler URLs |
| Vectors | facility outlines, pipelines, masks and boundaries as vector tiles from tipg, drawn by MapLibre; small sets as GeoJSON |
| Points | detections, wells and sensors as deck.gl layers fed by GeoArrow, so millions stay fast; clustered or hex-binned when zoomed out |
| Drawing masks | Terra Draw |
| Relationships | Cytoscape.js or React Flow: source, facility, asset, operator, owner |
| Tables | TanStack Table and TanStack Virtual |
| Data and caching | TanStack Query, with a client generated from the API |
| Sign-in | Keycloak, through keycloak-js or oidc-client-ts |

**Back end.** FastAPI with SQLAlchemy and Alembic, for the writes with rules and the view endpoints; tipg and TiTiler for map reads; and geoapps-workers, fed by Procrastinate, calling the stack when a review needs a model rerun.

**How it runs.** The front end is built with Vite into static files on a static host or CDN. The API and the workers are containers (the workers with a GPU when needed), and Alembic migrations run as a release step before a new API version starts, never by hand. They use the shared services: managed Postgres, eoAPI and Keycloak (see Where everything runs).

**Where it touches the stack.** It writes the reference set the stack trains on and triggers reruns through the workers; it never imports the stack in the browser.

**When.** After the workbench, for one labeller. Start with one screen: the scene and its candidate mask on the map, Terra Draw to fix the mask, accept or reject, next, all writing through the API. Attribution, notifications and the browse views follow as people join. Label Studio, writing through our API, is the fallback if the labeller stalls, and a GeoLibre plugin is worth a test as a middle path.

(design-geoapps-4-public-site)=
### 4. Public site

**Who and why.** Anyone who wants to see the results: events on a map, totals, trends. They read and never write, so there is nothing to secure and no server to run.

**Tech.** Precomputed GeoParquet (partitioned, small row groups), PMTiles for the map and COGs for rasters, on object storage behind a CDN. In the browser, GeoLibre Web, or a small page with DuckDB-Wasm reading GeoParquet by HTTP range requests and MapLibre for the map.

**How it runs.** The daily export, a Prefect flow, writes the files to a public bucket under a dated path, and a small manifest points at the latest day, so a visitor never sees two days mixed. The bucket must allow range requests and CORS, since the browser reads parts of each file. The only costs are storage and traffic.

**Where it touches the stack.** One export step at the end of the pipeline. The one rule: only data meant to be public goes in that bucket.

**When.** Once there are results worth showing.

(design-geoapps-5-power-console)=
### 5. Power console

**Who and why.** Someone inside the team who does a bit of everything: researches, builds and maintains pipelines, runs Prefect, makes features for analysts and tests them. They want one place with every layer, every run, every table and every control, and the freedom to add a panel tomorrow without a design doc.

**Not a separate app.** A second app built from scratch becomes a second product that only its author maintains, and drifts from the one analysts use. So the console is the web app with a power role and a lab area turned on, plus the tools that already have good UIs:

| Need | Where it comes from |
| --- | --- |
| Every layer, every entity, the relationship graph | the web app, power role: all panels, no workflow limits |
| Pipelines, runs, schedules, backfills | Prefect's UI |
| Try a change on a tile, then on the archive | the research workbench: marimo and pipekit recipes |
| Raw access | SQL on Postgres and DuckDB over GeoParquet; psql; the Python client |
| Experiments and models | MLflow |
| An agent at the console | an MCP server over our API, or RustGIS's |

**The lab rules.** Free does not mean anything goes:

- A lab area in the web app (feature flags, a lab tab) where panels need no design doc, no review and no tests to ship to the power role.
- Writes still go through the API: the lab may read anything, but it changes production rows only through the same endpoints, so labels, attributions and history stay valid.
- A feature graduates from the lab to analysts only by passing tests and getting a short note; until then the power role alone sees it.

**How it runs.** Nothing new to deploy: the web app's deployment with the power role and the lab flag on, plus the services already running for the workbench. CI can spin up a preview copy per branch, against a copy of the database, for experiments that should not touch the main deployment.

**Where it touches the stack.** All of it: Prefect runs pipekit, the workbench runs the libraries, the console reads every table. It is also where features are born before they reach analysts.

**When.** Most of it exists before the web app does (Prefect's UI, MLflow, the workbench); the power role and the lab area arrive with the review app.

(design-geoapps-6-team-tables)=
### 6. Team tables

**Who and why.** Analysts, government relations and focal points work in Excel, and at some point so does everyone else in the pipeline. They want a sheet: rows to filter and sort, columns to fill in, links that open a record, and a few charts with the numbers we want to show. Shared spreadsheets give them that, but the files get copied until the latest copy is the truth; anyone can add a column or type "N/A" into a number; nobody can see who changed a status or when; and it is nobody's job to keep it tidy, so it grows without control. This app keeps the sheet and drops the file: Postgres holds the data, we own its structure, and people edit cells, not copies.

**Three ways in, one database.**

- A grid: a spreadsheet-like sheet on our Postgres, with filters, sorting, saved views, link columns that open the related record, and forms. People edit only the cells their role allows.
- Dashboards: charts on read-only views, such as counts per country, operator and month, notification response times, and open cases.
- Excel, as a window: a live, read-only connection (Excel's PostgreSQL connector) that refreshes a sheet from a view, so people pivot as much as they like without making a copy the truth. Bulk edits come back as an upload: the app checks the sheet against the schema, shows what would change, and only accepted rows go in.

**How a table app works.** Under any tool of this kind sit the same five pieces:

1. Metadata: which tables and columns exist, their types, which columns are links, and which are editable and by whom. Most of it is read from Postgres itself (the catalog, foreign keys, grants), plus a small table of our own for display names, column order, descriptions and pick-lists.
2. A query layer: it turns the state of a view (filters, sort, grouping, visible columns, page) into one SQL query, run as the user's own database role so that grants and row-level security apply.
3. A grid: a virtualised table that draws only the rows on screen, fetches more as you scroll, and renders each cell by its type: a number, a date, a pick-list, a link chip, a geometry as a small map.
4. An edit path: a cell edit is one small write (row, column, old value, new value). The server checks that the old value still matches, so two people never overwrite each other silently, writes it, and the history trigger records who and when; other open grids get the change pushed to them.
5. Saved views: stored state (filters, sort, columns, grouping), shared or personal. This is what replaces personal copies of a spreadsheet.

Charts sit on top: an aggregate query built from the same view state.

**Tech.** We build the grid on libraries, and borrow the rest. All of it is free and self-hosted:

| Piece | Tool |
| --- | --- |
| Metadata | SQLAlchemy reflection of the `team` schema, plus a `team_columns` table for labels, order, descriptions and pick-lists |
| Query layer | one FastAPI endpoint that compiles view state to SQL with SQLAlchemy Core and runs it under the user's role (`SET ROLE`) |
| Grid | react-data-grid (MIT, maintained by Comcast): virtualised rows and columns, cell editing, copy-paste, drag-fill, frozen columns, row grouping, custom cells for link chips and pick-lists; compiled into our front end, so it self-hosts with the app |
| Grid, alternative | RevoGrid (MIT core, paid Pro), if we need Excel-style range editing or formulas |
| Edits and live updates | one request per cell, guarded by the old value; history triggers in Postgres; LISTEN/NOTIFY forwarded to browsers by WebSockets or server-sent events |
| Forms | generated from the column metadata as JSON Schema (react-jsonschema-form or similar) |
| Charts in the grid | Vega-Lite, ECharts or Observable Plot on aggregate queries |
| Dashboards | Superset (Apache-2.0) or Metabase's open-source edition (AGPL); Power BI instead if our Microsoft 365 licences already cover it |
| Excel out and in | openpyxl or SheetJS out; uploads checked with Pydantic or pandera, shown as a difference, applied through the API |
| Excel live | Excel's PostgreSQL connector, on a read-only database user |
| Until our grid ships | Mathesar (GPL-3.0, free, non-profit), which works on our existing Postgres with permissions enforced by Postgres roles |

Not chosen: Glide Data Grid (no release since early 2024); Baserow and Teable (they keep their own database, and their roles are paid); Grist (its own storage); NocoBase (a paid plugin for an existing Postgres); NocoDB (no longer open source since January 2026, though free for internal use).

**Why build it.** This is where the experience matters most, and where a borrowed tool would sit outside our rules. Building it means edits go through the API's rules instead of relying only on the database's, and the grid shares one sign-in, map and graph with the review app; in effect it is the review app's table panel made editable. A first version (one schema, the grid, cell edits, saved views, Excel out) is likely a few weeks for one person. react-data-grid already gives copy-paste, drag-fill and keyboard navigation; multi-cell range selection, undo and live co-editing are ours to add, or RevoGrid's.

**Keeping it from growing wild.**

- The grid sits on a curated `team` schema: a few editable tables (notes, contacts, focal points, follow-up status) and read-only views that already do the joins. It never sees the raw tables.
- The structure changes only through migrations: no "add column" or "change type" in the grid for anyone. A new column is a request: someone asks, we add it, and it appears for everyone.
- Changes that carry workflow rules (an attribution, a notification's state) stay in the review app; in the grid those columns are read-only.
- The database enforces the rest, because Mathesar and Excel reach Postgres directly: column-level grants for who may edit what, constraints and types for what a cell may hold, and triggers that write every change to the history tables.

**How it runs.** The grid is part of the web app and the API, so it deploys with them. Superset or Metabase is one container behind Keycloak with a read-only database user; Mathesar is one more while it is in use. Excel connects with a read-only user over the company network.

**Where it touches the stack.** Only through the database: it reads the views that the pipelines and the review app fill, and what it writes (contacts, follow-ups, notes) is reference data that the review app and the reports read back.

**When.** Early, as soon as the first views exist: it retires the shared spreadsheets, and every month they live on is more cleaning later. Mathesar covers the first weeks; our grid replaces it once it does editing, saved views and Excel out.

(design-geoapps-what-we-own-the-schema-and-the-write-rules)=
## What we own: the schema and the write rules

One Postgres with PostGIS, a concrete schema managed by SQLAlchemy and Alembic, and a FastAPI that takes writes with rules and serves the views the apps read. The schema is the data model the data-structures course teaches, so it is reusable across gases, floods and spills without being generic.

| Table | Holds | Written by |
| --- | --- | --- |
| scene | sensor, time, footprint, bands, quality | the stack's ingest |
| retrieval | enhancement map, retrieval version | the stack |
| candidate | outline, detector version, score | the stack |
| label | decision, mask, reviewer, guideline version | the review app, through the API |
| event | onset, peak, duration, rate, interval; misses too | the stack |
| source · facility · asset | the infrastructure graph, links with valid-from and valid-to | the stack, then reviewed |
| operator · owner | who runs and owns each asset, with dates | imported registries, matched with Splink |
| attribution | event to asset, confidence, reviewer | the review app, through the API |
| notification | state, dates, reply, mitigation verified or not | the review app, through the API |
| alert\_rule | the Watchlist's rules, as data | the power console, through the API |
| model\_version · archive\_snapshot | what made each row; frozen sets | the stack |
| report | each published summary and the snapshot it was built from | a Prefect flow |
| team schema: note, contact, focal\_point, follow\_up | the team's own reference data | the team tables |
| saved\_view · team\_columns | grid views and column metadata | the team tables |

- **Concrete, not generic.** No entity-attribute-value tables: they cannot be validated or queried well. Each table has typed columns plus one JSONB column for domain extras (a gas's species, a flood's depth).
- **History on every row.** valid\_from, valid\_to and recorded\_at, so a total can say what was known when.
- **Writes with rules.** Submit a label (roles, optimistic locking, audit), review an attribution, advance a notification through its states, edit a team cell. Everything else is read.
- **Rules in two places.** The API holds the workflow rules; the database holds the ones that must hold for every client: grants, constraints, row-level security and history triggers, with Postgres roles that mirror the Keycloak roles.
- **Files stay files.** Rasters and large vectors live as COG, Zarr, GeoParquet or PMTiles on object storage; the tables hold their STAC items and URLs, never the pixels. pgSTAC keeps its own schema and its own migrations (pypgstac), outside Alembic.

(design-geoapps-sign-in-keycloak)=
## Sign-in: Keycloak

The organisation already runs Keycloak, so it is the one sign-in for every app: nobody gets a separate account per tool, and roles live in one place. Keycloak speaks OpenID Connect (OIDC), which almost everything we use can follow, directly or through a proxy.

**One realm, a client per app, roles as groups.** geoapps gets its own realm, or a set of clients in the organisation's realm, with one client per app. People sit in groups, and the groups carry the roles: viewer, labeller, attributor, analyst, team editor, power user, admin. Joining or leaving the team is one change in Keycloak.

| App | How it signs in |
| --- | --- |
| The web app (review app, team tables, power console) | OIDC with PKCE in the browser; FastAPI checks each token against Keycloak's public keys, maps its roles to rules, switches to the matching Postgres role (`SET ROLE`), and records the user in the audit trail |
| Workbench, MLflow, Prefect UI, STAC browser | behind oauth2-proxy, a small reverse proxy that sends people to Keycloak first |
| Dashboards and the Mathesar stopgap | their own OIDC where the free edition has it, otherwise oauth2-proxy; Superset supports OIDC directly; to check for the others |
| Workers, pipelines, scheduled jobs | Keycloak service accounts, so each job has its own identity and roles |
| Desktop tools and Excel | they reach Postgres directly, which Keycloak does not cover: read-only database users, one per audience |
| Public site | no sign-in |

(design-geoapps-supporting-pieces)=
## Supporting pieces

Everything around the apps is borrowed too, each piece for one job:

| Need | Tool | Why |
| --- | --- | --- |
| Orchestration | Prefect | plain Python flows; schedules, retries, the Watchlist's alerts and the daily exports; its UI is where runs are watched |
| Short jobs the apps trigger | Procrastinate | a task queue kept in Postgres, so a rerun from the review app needs no Redis |
| Run and model tracking | MLflow | runs and metrics side by side; model\_version records what each model was trained on |
| Local tracking | DVC | data and model files versioned beside the code, for experiments before they become flows |
| Matching companies across sources | Splink, and pg\_trgm in Postgres | links the same operator or owner spelled differently; fuzzy lookups in the apps |
| Sending notifications | SMTP or Azure Communication Services, with Jinja templates; Apprise for alerts to Teams and email | the notification's state stays in our schema; only the sending is borrowed |
| Reports | Quarto or Typst, to PDF | rendered from the same views as the tables |
| Front-end shell | React and Vite, TanStack Router, Mantine or shadcn/ui | one shell for the review app, the team tables and the power console |
| Typed API client | openapi-typescript or Orval, from FastAPI's OpenAPI description | front-end types generated from the back end, never written twice |
| Monitoring | OpenTelemetry into Azure Monitor or Grafana; GlitchTip for errors | GlitchTip is open source and speaks Sentry's protocol |
| Infrastructure and secrets | Terraform or Bicep; Azure Key Vault | environments as code; no secrets in images |
| Tests | pytest with Testcontainers; Playwright | a real Postgres in tests; the apps clicked through in a browser |

Three tools track versions, each for its own job: DVC for files in local work, MLflow for runs and models, Icechunk for the large shared stores.

(design-geoapps-where-everything-runs)=
## Where everything runs

| Piece | Runs as |
| --- | --- |
| Postgres with PostGIS | a managed service (Azure Database for PostgreSQL, Flexible Server) |
| FastAPI; geoapps-workers | containers (Azure Container Apps or Kubernetes); the workers with a GPU when needed |
| eoAPI: stac-fastapi, titiler-pgstac, tipg | containers |
| Prefect server; MLflow tracking server | containers |
| marimo notebooks | one container, behind oauth2-proxy |
| Superset or Metabase; Mathesar while in use | containers, behind Keycloak |
| The web app; GeoLibre's web build; a STAC browser | static files on a static host or CDN |
| Public site | static files and data in a public bucket behind a CDN |
| Keycloak | the organisation's own |
| Desktop tools and Excel | users' machines, on read-only database users |

Locally, one Docker Compose file starts all of it, including a Keycloak with a test realm, so development signs in the same way as production. CI builds the images on each merge, deploys them to staging, and promotes the same images to production; Terraform or Bicep describes the environments.

(design-geoapps-geolibre-and-rustgis)=
## GeoLibre and RustGIS

Both come from Qiusheng Wu's opengeos organisation. GeoLibre fits geoapps directly: it is already the DuckDB-Wasm and MapLibre viewer we would otherwise build. RustGIS is a desktop GIS for analysts. Their shared toolbox, geolibre-rust, is set aside: terrain, hydrology and LiDAR are not our domain, and its tools work on files in a sandbox, not arrays.

|  | GeoLibre | RustGIS |
| --- | --- | --- |
| What | cloud-native GIS for viewing, exploring and analysing data, local and private | GIS "in pure Rust" with a ribbon interface |
| Built on | Tauri v2, React, TypeScript, MapLibre, DuckDB-WASM Spatial, deck.gl | Rust crates, egui and wgpu; GDAL and DuckDB used when installed |
| Runs | web, desktop, mobile, Jupyter (Python package) | Windows, macOS, Linux, a web build |
| Data | COG, PMTiles, GeoParquet named; PostGIS edits per its release notes | GeoParquet, COG, Zarr 2 and 3, PMTiles; live PostGIS on desktop; STAC catalogues |
| Extending | plugin API | sandboxed WebAssembly plugins; `rustgis` on PyPI; an MCP server for agents |
| Licence | MIT | Apache-2.0 |

- **GeoLibre is the viewer** for the team (live data) and the public (daily files), and its plugin API is the natural place for one geoapps plugin (show events, open a review) if we want our workflows inside it.
- **RustGIS is a user's choice.** Live PostGIS, Zarr and STAC make it a capable reviewer's tool, and its MCP server is interesting for agent-driven review, but it is young (first releases in 2026).
- **The trade-off** is one developer's very fast release cadence: APIs and plugin interfaces may move under us. We pin versions and keep our side to open formats, so either can be swapped. Neither knows our event model; that stays in our schema and API.

(design-geoapps-the-reference-loop)=
## The reference loop

The loop closes only if every tool reads from and writes to the same Postgres; a tool that keeps its own store (MLflow, Label Studio if we ever use it) is synced into ours, never the other way round.

1. The stack writes candidates, each with its detector and retrieval version.
2. The review app shows them; a decision is written to the label table through the API, with the reviewer and the guideline version.
3. A training flow reads the labels at a frozen snapshot, trains, and registers a model\_version (MLflow tracks the run; our table records which labels and retrieval it used).
4. The stack reprocesses with the new version, and new candidates go back to step 2.
5. Attributions and operator replies, written through the review app, feed the persistence model in the analysis phase the same way.

What breaks the loop: labels or model versions that live only in another tool's store, or a total computed from rows with no snapshot.

(design-geoapps-build-order)=
## Build order

1. Now: ad-hoc analysis on what the stack already writes.
2. The research workbench, with the schema and its migrations: marimo, pipekit, DVC, Prefect and MLflow.
3. Sign-in and the first write endpoints: Keycloak, the API, and the `team` schema with Mathesar on top, so the shared spreadsheets stop growing.
4. The review app's labelling screen, for one labeller; then attribution, notifications and the browse views.
5. Our team-tables grid replaces Mathesar; the power role and the lab area switch on.
6. The public site, once there are results worth showing.

(design-geoapps-decisions-and-open-questions)=
## Decisions and open questions

| Decision | Instead of | Why |
| --- | --- | --- |
| A concrete event schema with JSONB extras | generic entity schemas | validated, queryable, reusable across event kinds |
| SQLAlchemy and Alembic for the schema | an ORM-free SQL folder | migrations as code, already planned |
| FastAPI for writes with rules and view endpoints | a generic CRUD backend | tipg and stac-fastapi already serve the map reads |
| One Postgres as the source of truth | each tool's own store | the reference loop and the versioning thread |
| One React web app for review, team tables and the power console | a separate app per audience | one codebase, one sign-in, one set of rules |
| Labelling in-house, with our own labeller: one person first, the team later | Label Studio, or outside labellers | the labels are the reference set; building the labeller is how we learn what it needs; Label Studio stays the fallback |
| Team tables on react-data-grid, with Mathesar until it ships | shared Excel files, or a borrowed grid for good | one copy of the data, structure owned by us, every change through our rules |
| Superset or Metabase for dashboards | building charts ourselves | free, self-hosted, read-only on views |
| eoAPI for search and tiles | our own tiler | standard, maintained, speaks STAC |
| GeoLibre as the viewer, on live data and daily GeoParquet files | a custom DuckDB-Wasm front end | it already is that front end, MIT |
| marimo for the workbench | a web framework | the stack runs inside it; no front-end code |
| Prefect for orchestration | Dagster | preferred; plain Python flows, and its UI covers the runs the console needs |
| Procrastinate for short jobs from the apps | Celery with Redis | the queue lives in the Postgres we already run |
| DVC for local tracking | ad hoc folders of files | data and model files versioned beside the code |
| Keycloak for sign-in, oauth2-proxy for tools without OIDC | an account per tool | the organisation already runs it; one place for people and roles |
| No geolibre-rust tools | wrapping them as pipekit operators | not our domain; nothing depends on them |

Open questions:

- [ ] What goes into the daily GeoParquet files (events, assets, masks as polygons, notifications?), and does the public site serve the same files or a filtered copy?
- [ ] When a second labeller joins, how are disagreements found and settled: a sample labelled twice, a review queue, or both?
- [ ] Does GeoLibre's live PostGIS connection respect our roles, or does each audience need its own read-only database user?
- [ ] Do react-data-grid's copy-paste and drag-fill cover what the team expects from Excel, or do we need RevoGrid's range editing? Its 7.0 has stayed in beta through many releases, so we pin a version either way.
- [ ] Do UNEP's Microsoft 365 licences already include Power BI for the people who would use the dashboards?
- [ ] Can marimo notebooks be mounted inside our FastAPI app, under the same sign-in?

(design-geoapps-sources)=
## Sources

- [GeoLibre on GitHub](https://github.com/opengeos/geolibre): stack, platforms, licence, toolbox.
- [RustGIS on GitHub](https://github.com/opengeos/RustGIS): stack, formats, Python package, plugins, MCP server, licence.
- [geolibre-wasm on PyPI](https://pypi.org/project/geolibre-wasm/): the geolibre-rust tools from Python.
- [RustGIS release coverage, It's FOSS](https://itsfoss.com/rustgis-open-source-gis-tool/): first releases.
- [eoAPI](https://eoapi.dev/): pgSTAC, stac-fastapi, titiler-pgstac, tipg.
- [geoapps](https://github.com/jejjohnson/geoapps): the current repo, four packages at 0.0.1.
- [GeoStack tech stack](#design-tech-stack): what the stack writes today.

The grid choices (react-data-grid, RevoGrid, Glide Data Grid's last release) and the licences of Mathesar, NocoDB, Baserow and Teable come from their READMEs, licence pages and package registries. Label Studio, MLflow, marimo, Prefect and the supporting pieces are named from general knowledge, not from pages opened for this doc.

:::{admonition} Sources and status
:class: dropdown
From the Claude Doc "geoapps: what to own, what to borrow" of 2026-12-05, converted on 8 December 2026.
Every section, table and code block of the doc is here, in its order; the figure of the seam, a docs widget, became an SVG file with its own light and dark colours.
Not linked, because their pages are not on this site yet: nothing.
:::

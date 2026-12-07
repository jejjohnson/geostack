---
title: "Methane campaign: PostgreSQL schema"
subtitle: "Design · geoapps · the tables the methane campaign keeps in Postgres"
short_title: "Methane campaign: PostgreSQL schema"
description: "A template schema for everything the methane campaign keeps in Postgres: where each product came from, what was seen, what infrastructure it sits on, who was told, and what the team noted."
label: "design-geoapps-schema"
date: 2026-12-07
keywords: ['geoapps', 'PostgreSQL', 'PostGIS', 'schema', 'methane', 'audit', 'design']
numbering:
  figure: true
  table: true
---

(design-geoapps-schema-tl-dr)=
## TL;DR

A template schema for everything the methane campaign keeps in Postgres: where each product came from, what was seen, what infrastructure it sits on, who was told, and what the team noted. It follows the geoapps rule: one Postgres is the source of truth, files stay on object storage and in pgSTAC, and the tables hold their ids and URLs, never the pixels.

The tables live in eight Postgres schemas:

- `lineage`: sensors, recipes, runs, model versions, Icechunk snapshots and products, each product tied to its STAC item; and the providers, datasets and raw-file deliveries that outside data comes from.
- `obs`: the detection chain from scene to plume, plumes other providers report, the wind at each overpass, the sources plumes come from, and their emission and persistence estimates.
- `infra`: organisations and their aliases, facilities, assets and the links between them, and who operated and owned each asset when.
- `attr`: attribution of plumes and sources to assets, notifications and their state machine, and replies.
- `ops`: alert rules, fired alerts and published reports.
- `team`: the team tables (contacts, focal points, notes, follow-ups, saved views and column metadata).
- `audit`: one row-history table and the trigger that fills it.
- `app`: read-only views the apps read.

:::{figure} ../images/geoapps_methane_schema/schemas.svg
:label: fig-design-geoapps-schema-schemas
:alt: Lineage feeds observations; observations and infrastructure meet in attribution
:width: 100%

The eight Postgres schemas and their main tables.
:::

The two accented schemas are where the work happens: `obs` holds what was seen, `attr` what was done about it. Each SQL section below runs in order on an empty database.

(design-geoapps-schema-conventions)=
## Conventions

- **Keys.** Every row has a `uuid` key from `gen_random_uuid()`, so a worker, the API or an import can make ids without a round trip. Sensors and datasets use short readable text keys (`EMIT`, `OGIM-v2.7`). Plumes and notifications also carry a `public_id` (`P-2026-0713-17`, `N-2026-0412`) for letters and reports.
- **Two kinds of time.** Valid time, when something was true in the world, is a `tstzrange` column named `valid` (asset roles, asset links, focal points), with exclusion constraints so that, for example, two operators never overlap. Recorded time, when we knew it, comes from `audit.row_change`: every insert, update and delete on the tables people edit, with the whole row before and after. `audit.as_of(table, id, time)` returns a row as it stood at any past moment.
- **Who.** The API sets `app.actor` to the Keycloak subject in each transaction. `created_by`, `updated_by`, label reviewers, note authors and the audit trail all read it through `audit.actor()`; pipelines and `psql` fall back to the database user.
- **Pipeline outputs are immutable.** Scenes, retrievals and candidates are never edited: a new model version writes new rows. What people review (labels, plumes, attributions, notifications, infrastructure, team tables) carries history, and where two people may edit the same row, a `lock_version` that refuses stale writes.
- **Concrete columns, one JSONB.** Typed columns for everything that is queried; `extras jsonb` for the rest (a sensor's bands, a well's API number).
- **Files stay files.** Rasters and masks live as COGs and GeoParquet on object storage, with their STAC items in pgSTAC. The tables hold the STAC ids and `href`s. pgSTAC keeps its own schema and migrations, outside this one.
- **Geometry.** WGS 84 (SRID 4326) everywhere, with GiST indexes. Plume masks are MultiPolygons; origins and sources are Points; facilities and assets take any geometry (a point, an outline, a pipeline).
- **Units in names.** `q_kg_h`, `wind_speed_m_s`, `length_m`, `total_t`: the unit is in the column name.
- **Rules as data where they change.** The notification state machine is a table of allowed moves, and the Watchlist's alert rules are rows.

(design-geoapps-schema-setup)=
## Setup

Run as the database owner (`geoapps_owner` in production) on PostgreSQL 16 with PostGIS 3. The roles are groups: Keycloak roles map onto them, and the API's login role switches to one per request with `SET LOCAL ROLE`, after `SET LOCAL app.actor` names the person.

```sql
-- Extensions
CREATE EXTENSION IF NOT EXISTS postgis;     -- geometry types and spatial indexes
CREATE EXTENSION IF NOT EXISTS btree_gist;  -- exclusion constraints on (id, time range)
CREATE EXTENSION IF NOT EXISTS pg_trgm;     -- fuzzy search on organisation names
CREATE EXTENSION IF NOT EXISTS citext;      -- case-insensitive email addresses

-- One Postgres schema per part of the campaign
CREATE SCHEMA lineage;  -- where every product came from
CREATE SCHEMA obs;      -- what was seen: scene to plume to source
CREATE SCHEMA infra;    -- organisations, facilities, assets, who ran them when
CREATE SCHEMA attr;     -- attribution and notifications
CREATE SCHEMA ops;      -- alert rules, alerts, reports
CREATE SCHEMA team;     -- the team tables
CREATE SCHEMA audit;    -- row history
CREATE SCHEMA app;      -- read-only views for the apps

-- Group roles. People never log in as these: Keycloak roles map onto them,
-- and the API switches to one per request with SET LOCAL ROLE.
DO $$
DECLARE r text;
BEGIN
  FOREACH r IN ARRAY ARRAY['geoapps_owner', 'geoapps_api', 'geoapps_worker', 'labeller',
                           'attributor', 'team_editor', 'analyst', 'public_export'] LOOP
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
      EXECUTE format('CREATE ROLE %I NOLOGIN', r);
    END IF;
  END LOOP;
END $$;
-- the API's login role may become any of the people-facing roles
GRANT labeller, attributor, team_editor, analyst TO geoapps_api;

-- Who is acting: the API sets app.actor to the Keycloak subject in each transaction
-- (SET LOCAL app.actor = '...'); pipelines and psql fall back to the database user.
CREATE FUNCTION audit.actor() RETURNS text
LANGUAGE sql STABLE AS $$
  SELECT coalesce(nullif(current_setting('app.actor', true), ''), session_user::text)
$$;

-- updated_at and updated_by, kept by trigger rather than by each client
CREATE FUNCTION audit.touch() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
  NEW.updated_at := now();
  NEW.updated_by := audit.actor();
  RETURN NEW;
END $$;

-- Optimistic locking: the client sends back the lock_version it read; a stale one fails
CREATE FUNCTION audit.bump_version() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
  IF NEW.lock_version IS DISTINCT FROM OLD.lock_version THEN
    RAISE EXCEPTION 'stale write on %.%: row changed since it was read',
      TG_TABLE_SCHEMA, TG_TABLE_NAME USING ERRCODE = 'serialization_failure';
  END IF;
  NEW.lock_version := OLD.lock_version + 1;
  RETURN NEW;
END $$;
```

(design-geoapps-schema-lineage)=
## Lineage

The Keep stage of the pipeline: a run of a recipe writes products, a commit makes an Icechunk snapshot, and publishing records the snapshot and recipe as a row. Every row further down points back here, so any number can be traced to the files, code and model that made it. `lineage.upstream(product)` walks the graph back through every run. Outside data is traced the same way: its provider, its dataset and licence, and, for raw files, the delivery they arrived in.

```sql
CREATE TYPE lineage.processing_level AS ENUM ('L0', 'L1', 'L2', 'L3', 'L4');
CREATE TYPE lineage.run_status AS ENUM ('queued', 'running', 'succeeded', 'failed', 'cancelled');
CREATE TYPE lineage.model_kind AS ENUM ('retrieval', 'detector', 'quantifier', 'attribution', 'persistence');

-- Who supplies outside data: space agencies, met services, companies, registries.
-- 'internal' is us.
CREATE TABLE lineage.provider (
  id     text PRIMARY KEY,                    -- 'ECMWF', 'NASA-GMAO', 'CarbonMapper', 'GHGSat'
  name   text NOT NULL,
  kind   text NOT NULL CHECK (kind IN ('space_agency', 'met_service', 'company', 'ngo',
                                       'government', 'research', 'internal')),
  url    text,
  extras jsonb NOT NULL DEFAULT '{}'
);

-- One line of data from one provider, at one version: a scene archive, a wind
-- reanalysis, a plume catalogue, an infrastructure inventory. How we get it and what
-- we may do with it live here, once, instead of on every row.
CREATE TABLE lineage.dataset (
  id               text PRIMARY KEY,          -- 'ERA5-SL', 'GEOS-FP-tavg1', 'CM-plumes-v3', 'OGIM-v2.7'
  provider_id      text NOT NULL REFERENCES lineage.provider,
  title            text NOT NULL,
  kind             text NOT NULL CHECK (kind IN ('scene', 'wind_field', 'wind_station',
                                                 'plume_catalogue', 'infrastructure', 'other')),
  version          text,
  access           text NOT NULL CHECK (access IN ('stac_api', 'https', 'ftp', 'sftp', 's3',
                                                   'email', 'manual')),
  endpoint         text,                      -- STAC API root, FTP host and path, bucket
  stac_collection  text,                      -- when the provider has a STAC collection
  licence          text,
  redistribution   text NOT NULL DEFAULT 'restricted'
                     CHECK (redistribution IN ('open', 'attribution', 'restricted')),
  credit           text,                      -- the line a public product must carry
  retrieved_on     date,
  extras           jsonb NOT NULL DEFAULT '{}',
  created_at       timestamptz NOT NULL DEFAULT now(),
  updated_at       timestamptz,
  updated_by       text
);

-- The inbox: every file that arrives from outside before it is understood. Raw files
-- from an FTP drop, an email attachment, a provider's CSV. The file is copied once,
-- by checksum, to our own storage; a parse run then registers what it holds as products.
CREATE TABLE lineage.delivery (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  dataset_id    text NOT NULL REFERENCES lineage.dataset,
  source_uri    text NOT NULL,                -- 'ftp://ftp.example.com/out/2026/07/G2_0713.h5'
  filename      text NOT NULL,
  bytes         bigint NOT NULL CHECK (bytes >= 0),
  sha256        text NOT NULL,
  stored_href   text NOT NULL,                -- our immutable copy: 'az://raw/ghgsat/<sha256>.h5'
  received_at   timestamptz NOT NULL DEFAULT now(),
  status        text NOT NULL DEFAULT 'received'
                  CHECK (status IN ('received', 'parsed', 'rejected', 'duplicate')),
  error         text,
  parse_run_id  uuid,                         -- FK to lineage.run, added below
  CHECK (status <> 'rejected' OR error IS NOT NULL),
  UNIQUE (dataset_id, sha256)                 -- the same file sent twice is one delivery
);
CREATE INDEX ON lineage.delivery (status) WHERE status = 'received';

-- Instruments, keyed by a short readable id ('EMIT', 'S2A-MSI', 'TROPOMI')
CREATE TABLE lineage.sensor (
  id                    text PRIMARY KEY,
  platform              text NOT NULL,
  kind                  text NOT NULL CHECK (kind IN ('hyperspectral', 'multispectral',
                                                      'point_source_imager', 'area_flux_mapper')),
  gsd_m                 real CHECK (gsd_m > 0),
  revisit_days          real CHECK (revisit_days > 0),
  detection_limit_kg_h  real CHECK (detection_limit_kg_h > 0),
  stac_collection       text,
  extras                jsonb NOT NULL DEFAULT '{}'
);

-- A pipekit recipe: the operator graph and its parameters, versioned
CREATE TABLE lineage.recipe (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name        text NOT NULL,
  version     text NOT NULL,
  git_commit  text,
  definition  jsonb NOT NULL,
  params      jsonb NOT NULL DEFAULT '{}',
  digest      text GENERATED ALWAYS AS (md5(definition::text || params::text)) STORED,
  created_at  timestamptz NOT NULL DEFAULT now(),
  created_by  text NOT NULL DEFAULT audit.actor(),
  UNIQUE (name, version)
);

-- One execution of a recipe, as Prefect ran it
CREATE TABLE lineage.run (
  id             uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  recipe_id      uuid NOT NULL REFERENCES lineage.recipe,
  status         lineage.run_status NOT NULL DEFAULT 'queued',
  orchestrator   text NOT NULL DEFAULT 'prefect',
  external_id    text,                 -- Prefect flow-run id
  mlflow_run_id  text,
  started_at     timestamptz,
  finished_at    timestamptz,
  error          text,
  host           jsonb NOT NULL DEFAULT '{}',
  created_at     timestamptz NOT NULL DEFAULT now(),
  created_by     text NOT NULL DEFAULT audit.actor(),
  CHECK (finished_at IS NULL OR started_at IS NULL OR finished_at >= started_at),
  CHECK (status <> 'failed' OR error IS NOT NULL)
);
CREATE INDEX ON lineage.run (recipe_id);
CREATE UNIQUE INDEX ON lineage.run (orchestrator, external_id) WHERE external_id IS NOT NULL;

-- A frozen version of an Icechunk store
CREATE TABLE lineage.snapshot (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  repo          text NOT NULL,                 -- Icechunk repository URL
  branch        text NOT NULL DEFAULT 'main',
  snapshot_id   text NOT NULL,                 -- Icechunk's own id
  parent_id     uuid REFERENCES lineage.snapshot,
  message       text,
  committed_at  timestamptz NOT NULL,
  run_id        uuid REFERENCES lineage.run,
  UNIQUE (repo, snapshot_id)
);

-- Every trained or configured model that produces rows: retrievals, detectors,
-- quantifiers, attribution and persistence models
CREATE TABLE lineage.model_version (
  id                 uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  kind               lineage.model_kind NOT NULL,
  name               text NOT NULL,
  version            text NOT NULL,
  status             text NOT NULL DEFAULT 'candidate'
                       CHECK (status IN ('candidate', 'production', 'retired')),
  mlflow_model_uri   text,
  trained_by_run_id  uuid REFERENCES lineage.run,
  data_snapshot_id   uuid REFERENCES lineage.snapshot,
  label_snapshot_id  uuid,                    -- FK to obs.label_snapshot, added in obs
  metrics            jsonb NOT NULL DEFAULT '{}',   -- GeoBench card scores
  created_at         timestamptz NOT NULL DEFAULT now(),
  created_by         text NOT NULL DEFAULT audit.actor(),
  UNIQUE (kind, name, version)
);
-- at most one production version per model
CREATE UNIQUE INDEX ON lineage.model_version (kind, name) WHERE status = 'production';

-- Every file the campaign uses, ours or a provider's, with a STAC item. A provider's
-- item stays in their catalogue (catalog = their STAC API root); anything without one,
-- such as a raw FTP file, gets an item we mint in our pgSTAC when it is parsed.
-- pgSTAC keeps the items; this table holds the ids, never the item itself.
CREATE TABLE lineage.product (
  id                uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  kind              text NOT NULL,     -- 'radiance', 'enhancement', 'wind_field', 'plume_mask', 'report_pdf'
  level             lineage.processing_level NOT NULL,
  catalog           text NOT NULL DEFAULT 'pgstac',   -- 'pgstac' or a provider's STAC API root
  stac_collection   text NOT NULL,
  stac_item_id      text NOT NULL,
  dataset_id        text REFERENCES lineage.dataset,  -- whose data; NULL means ours
  provider_item_id  text,                              -- the provider's own granule or file id
  delivery_id       uuid REFERENCES lineage.delivery,  -- the raw file it was parsed from
  href              text NOT NULL,      -- main asset: COG, Zarr, GeoParquet, PDF
  media_type        text,
  bytes             bigint CHECK (bytes >= 0),
  checksum          text,               -- multihash of the file
  footprint         geometry(MultiPolygon, 4326),
  datetime_range    tstzrange,
  run_id            uuid REFERENCES lineage.run,
  snapshot_id       uuid REFERENCES lineage.snapshot,
  public            boolean NOT NULL DEFAULT false,
  created_at        timestamptz NOT NULL DEFAULT now(),
  created_by        text NOT NULL DEFAULT audit.actor(),
  UNIQUE (catalog, stac_collection, stac_item_id)
);
CREATE INDEX ON lineage.product USING gist (footprint);
CREATE INDEX ON lineage.product USING gist (datetime_range);
CREATE INDEX ON lineage.product (run_id);
CREATE INDEX ON lineage.product (dataset_id, provider_item_id);

ALTER TABLE lineage.delivery ADD FOREIGN KEY (parse_run_id) REFERENCES lineage.run;

-- Which products a run read and wrote: the lineage graph
CREATE TABLE lineage.run_io (
  run_id      uuid NOT NULL REFERENCES lineage.run ON DELETE CASCADE,
  product_id  uuid NOT NULL REFERENCES lineage.product,
  role        text NOT NULL CHECK (role IN ('input', 'output')),
  PRIMARY KEY (run_id, product_id, role)
);
CREATE INDEX ON lineage.run_io (product_id, role);

-- Everything a product was made from, however many runs back
CREATE FUNCTION lineage.upstream(p_product uuid)
RETURNS TABLE (product_id uuid, depth integer)
LANGUAGE sql STABLE AS $$
  WITH RECURSIVE up (product_id, depth) AS (
    SELECT p_product, 0
    UNION
    SELECT i.product_id, up.depth + 1
    FROM up
    JOIN lineage.run_io o ON o.product_id = up.product_id AND o.role = 'output'
    JOIN lineage.run_io i ON i.run_id = o.run_id AND i.role = 'input'
    WHERE up.depth < 50
  )
  SELECT product_id, min(depth) FROM up WHERE depth > 0 GROUP BY product_id
$$;
```

(design-geoapps-schema-observations)=
## Observations

The detection chain: a scene, its enhancement map from a retrieval, the candidates a detector flags, a person's label, and the plume a confirmed candidate becomes. Plumes are grouped into sources, places that emit again and again. A plume can carry several emission estimates (IME, CSF, an inversion), one of them marked as the reported one; a source carries persistence estimates per period. Label snapshots copy the labels a model was trained on, so retraining is reproducible after labels change. Provider plume records and wind samples sit beside the chain; the next section explains how they get in.

```sql
CREATE TYPE obs.label_decision AS ENUM ('plume', 'not_plume', 'artefact', 'unsure');
CREATE TYPE obs.plume_status   AS ENUM ('provisional', 'confirmed', 'retracted');
CREATE TYPE obs.quant_method   AS ENUM ('ime', 'csf', 'gaussian_plume', 'inversion', 'provider', 'other');

-- One acquisition by one sensor. A scene we hold points at its L1 product; a scene we
-- only know of, because a provider reported a plume in it, has no product and may
-- have no footprint, but says which dataset told us.
CREATE TABLE obs.scene (
  id              uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  sensor_id       text NOT NULL REFERENCES lineage.sensor,
  acquired_at     timestamptz NOT NULL,
  footprint       geometry(Polygon, 4326),
  granule_id      text,                                 -- the provider's scene or granule id
  product_id      uuid REFERENCES lineage.product,      -- the L1 radiance, when we hold it
  dataset_id      text REFERENCES lineage.dataset,      -- who told us of it, when we do not
  cloud_fraction  real CHECK (cloud_fraction BETWEEN 0 AND 1),
  sza_deg         real CHECK (sza_deg BETWEEN 0 AND 90),
  vza_deg         real CHECK (vza_deg BETWEEN 0 AND 90),
  quality         jsonb NOT NULL DEFAULT '{}',
  extras          jsonb NOT NULL DEFAULT '{}',
  created_at      timestamptz NOT NULL DEFAULT now(),
  CHECK (product_id IS NOT NULL OR dataset_id IS NOT NULL),
  CHECK (product_id IS NULL OR footprint IS NOT NULL),  -- a scene we hold has a footprint
  UNIQUE (sensor_id, granule_id)
);
CREATE INDEX ON obs.scene USING brin (acquired_at);
CREATE INDEX ON obs.scene USING gist (footprint);

-- A methane enhancement map for one scene, by one retrieval version
CREATE TABLE obs.retrieval (
  id                uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  scene_id          uuid NOT NULL REFERENCES obs.scene ON DELETE CASCADE,
  model_version_id  uuid NOT NULL REFERENCES lineage.model_version,   -- matched filter, RT retrieval
  product_id        uuid REFERENCES lineage.product,                  -- the enhancement COG
  units             text NOT NULL DEFAULT 'ppb m',
  noise_ppb_m       real CHECK (noise_ppb_m >= 0),
  background        jsonb NOT NULL DEFAULT '{}',                      -- background mean and covariance, by reference
  run_id            uuid REFERENCES lineage.run,
  created_at        timestamptz NOT NULL DEFAULT now(),
  UNIQUE (scene_id, model_version_id)
);

-- What a detector flagged in a retrieval
CREATE TABLE obs.candidate (
  id                uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  retrieval_id      uuid NOT NULL REFERENCES obs.retrieval ON DELETE CASCADE,
  model_version_id  uuid NOT NULL REFERENCES lineage.model_version,   -- the detector
  outline           geometry(MultiPolygon, 4326) NOT NULL,
  origin            geometry(Point, 4326),
  score             real NOT NULL CHECK (score BETWEEN 0 AND 1),
  area_px           integer CHECK (area_px > 0),
  created_at        timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ON obs.candidate (retrieval_id);
CREATE INDEX ON obs.candidate USING gist (outline);

-- The labelling guideline each decision was made under
CREATE TABLE obs.guideline (
  version       text PRIMARY KEY,
  published_on  date NOT NULL,
  href          text NOT NULL,
  summary       text
);

-- A person's decision on a candidate: one live label per reviewer, earlier ones in audit
CREATE TABLE obs.label (
  id                 uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  candidate_id       uuid NOT NULL REFERENCES obs.candidate ON DELETE CASCADE,
  decision           obs.label_decision NOT NULL,
  mask               geometry(MultiPolygon, 4326),
  confidence         smallint CHECK (confidence BETWEEN 1 AND 3),
  reviewer           text NOT NULL DEFAULT audit.actor(),   -- Keycloak subject
  guideline_version  text NOT NULL REFERENCES obs.guideline,
  comment            text,
  lock_version       integer NOT NULL DEFAULT 1,
  created_at         timestamptz NOT NULL DEFAULT now(),
  updated_at         timestamptz,
  updated_by         text,
  CHECK (decision <> 'plume' OR mask IS NOT NULL),
  UNIQUE (candidate_id, reviewer)
);

-- A frozen set of labels for training: copied, so later edits never change it
CREATE TABLE obs.label_snapshot (
  id           uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name         text NOT NULL UNIQUE,
  frozen_at    timestamptz NOT NULL DEFAULT now(),
  description  text
);
CREATE TABLE obs.label_snapshot_member (
  snapshot_id  uuid NOT NULL REFERENCES obs.label_snapshot ON DELETE CASCADE,
  label_id     uuid NOT NULL REFERENCES obs.label,
  decision     obs.label_decision NOT NULL,
  mask         geometry(MultiPolygon, 4326),
  PRIMARY KEY (snapshot_id, label_id)
);
ALTER TABLE lineage.model_version
  ADD FOREIGN KEY (label_snapshot_id) REFERENCES obs.label_snapshot;

-- A place that emits again and again: plumes are grouped into sources
CREATE TABLE obs.source (
  id           uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name         text,
  location     geometry(Point, 4326) NOT NULL,
  radius_m     real NOT NULL DEFAULT 200 CHECK (radius_m > 0),
  first_seen   timestamptz,
  last_seen    timestamptz,
  status       text NOT NULL DEFAULT 'active'
                 CHECK (status IN ('active', 'dormant', 'mitigated', 'merged')),
  merged_into  uuid REFERENCES obs.source,
  extras       jsonb NOT NULL DEFAULT '{}',
  created_at   timestamptz NOT NULL DEFAULT now(),
  updated_at   timestamptz,
  updated_by   text,
  CHECK ((status = 'merged') = (merged_into IS NOT NULL)),
  CHECK (last_seen IS NULL OR first_seen IS NULL OR last_seen >= first_seen)
);
CREATE INDEX ON obs.source USING gist (location);

-- A plume in one scene. It got here one of three ways: our detector found it and a
-- person confirmed it, a person drew it by hand, or a provider reported it.
CREATE TABLE obs.plume (
  id                     uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  public_id              text NOT NULL UNIQUE,        -- 'P-2026-0713-17'
  scene_id               uuid NOT NULL REFERENCES obs.scene,
  provenance             text NOT NULL DEFAULT 'detected'
                           CHECK (provenance IN ('detected', 'manual', 'imported')),
  candidate_id           uuid UNIQUE REFERENCES obs.candidate,
  source_id              uuid REFERENCES obs.source,
  status                 obs.plume_status NOT NULL DEFAULT 'provisional',
  mask                   geometry(MultiPolygon, 4326) NOT NULL,
  origin                 geometry(Point, 4326) NOT NULL,
  length_m               real CHECK (length_m > 0),
  max_enhancement_ppb_m  real,
  product_id             uuid REFERENCES lineage.product,   -- mask and quicklook
  retracted_reason       text,
  extras                 jsonb NOT NULL DEFAULT '{}',
  created_at             timestamptz NOT NULL DEFAULT now(),
  updated_at             timestamptz,
  updated_by             text,
  CHECK (status <> 'retracted' OR retracted_reason IS NOT NULL),
  CHECK ((provenance = 'detected') = (candidate_id IS NOT NULL))
);
CREATE INDEX ON obs.plume (scene_id);
CREATE INDEX ON obs.plume (source_id);
CREATE INDEX ON obs.plume USING gist (origin);
CREATE INDEX ON obs.plume USING gist (mask);

-- A provider's plume record, exactly as they published it. It is kept apart from
-- obs.plume so that what they said and what we concluded never blur: a matcher links
-- each record to our plume (same scene, close origin) or makes an imported plume.
-- A provider's revision overwrites the row; the audit trail keeps the earlier one.
CREATE TABLE obs.external_plume (
  id                 uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  dataset_id         text NOT NULL REFERENCES lineage.dataset,
  provider_plume_id  text NOT NULL,                       -- their id
  provider_revision  text,
  sensor_id          text REFERENCES lineage.sensor,      -- when it is one we know
  observed_at        timestamptz NOT NULL,
  origin             geometry(Point, 4326) NOT NULL,
  mask               geometry(MultiPolygon, 4326),
  q_kg_h             real CHECK (q_kg_h >= 0),
  q_lo_kg_h          real,
  q_hi_kg_h          real,
  q_sigma_kg_h       real CHECK (q_sigma_kg_h >= 0),     -- some providers give a sigma, not an interval
  raw                jsonb NOT NULL,                      -- the record as received
  product_id         uuid REFERENCES lineage.product,     -- the catalogue file or API page it came in
  plume_id           uuid REFERENCES obs.plume,
  match              text NOT NULL DEFAULT 'pending'
                       CHECK (match IN ('pending', 'matched', 'imported', 'rejected')),
  match_distance_m   real CHECK (match_distance_m >= 0),
  matched_by         text,                                -- 'matcher-v1' or a Keycloak subject
  imported_at        timestamptz NOT NULL DEFAULT now(),
  updated_at         timestamptz,
  updated_by         text,
  CHECK ((match IN ('matched', 'imported')) = (plume_id IS NOT NULL)),
  UNIQUE (dataset_id, provider_plume_id)
);
CREATE INDEX ON obs.external_plume (plume_id);
CREATE INDEX ON obs.external_plume USING gist (origin);
CREATE INDEX ON obs.external_plume (match) WHERE match = 'pending';

-- The wind at one place and time, from one dataset: a reanalysis, a forecast, a
-- mesoscale model or a met station. The fields themselves stay in Zarr or Icechunk as
-- products; this is the value we read from them. Every overpass of a source is
-- sampled, not only the ones with a plume, because persistence needs the wind at
-- the misses too. Several datasets for one plume give a spread, which is part of
-- the rate's uncertainty.
CREATE TABLE obs.wind_sample (
  id                  uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  scene_id            uuid NOT NULL REFERENCES obs.scene ON DELETE CASCADE,
  plume_id            uuid REFERENCES obs.plume ON DELETE CASCADE,
  source_id           uuid REFERENCES obs.source,          -- for overpasses with no plume
  location            geometry(Point, 4326) NOT NULL,
  at                  timestamptz NOT NULL,                -- the time wanted: the overpass
  field_time          timestamptz NOT NULL,                -- the time of the field or station reading used
  lead_time           interval,                            -- forecasts only
  dataset_id          text NOT NULL REFERENCES lineage.dataset,
  product_id          uuid REFERENCES lineage.product,     -- the field or station file read
  height_m            real NOT NULL DEFAULT 10 CHECK (height_m >= 0),
  u_m_s               real NOT NULL,                       -- eastward
  v_m_s               real NOT NULL,                       -- northward
  speed_m_s           real GENERATED ALWAYS AS (sqrt(u_m_s ^ 2 + v_m_s ^ 2)) STORED,
  dir_from_deg        real GENERATED ALWAYS AS               -- meteorological: where it blows from
                        (mod((degrees(atan2(-u_m_s, -v_m_s)) + 360)::numeric, 360)) STORED,
  speed_sd_m_s        real CHECK (speed_sd_m_s >= 0),      -- ensemble spread or variability in the window
  method              text NOT NULL CHECK (method IN ('bilinear', 'nearest', 'ensemble_mean',
                                                      'time_average', 'station')),
  station_distance_m  real CHECK (station_distance_m >= 0),
  run_id              uuid REFERENCES lineage.run,
  created_at          timestamptz NOT NULL DEFAULT now(),
  CHECK (plume_id IS NOT NULL OR source_id IS NOT NULL),
  CHECK ((method = 'station') = (station_distance_m IS NOT NULL)),
  UNIQUE NULLS NOT DISTINCT (scene_id, plume_id, source_id, dataset_id, height_m)
);
CREATE INDEX ON obs.wind_sample (plume_id);
CREATE INDEX ON obs.wind_sample (source_id, at);

-- An emission rate for one plume, with its interval; one per plume is the one reported.
-- Ours carry the model version and the wind sample they used; a provider's carries
-- the external record it came from.
CREATE TABLE obs.emission_estimate (
  id                 uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  plume_id           uuid NOT NULL REFERENCES obs.plume ON DELETE CASCADE,
  method             obs.quant_method NOT NULL,
  model_version_id   uuid REFERENCES lineage.model_version,
  external_plume_id  uuid REFERENCES obs.external_plume,
  q_kg_h             real NOT NULL CHECK (q_kg_h >= 0),
  q_lo_kg_h          real,
  q_hi_kg_h          real,
  interval_level     real NOT NULL DEFAULT 0.9 CHECK (interval_level > 0 AND interval_level < 1),
  wind_sample_id     uuid REFERENCES obs.wind_sample,
  u_eff_m_s          real CHECK (u_eff_m_s >= 0),         -- the effective wind the method used
  is_reported        boolean NOT NULL DEFAULT false,
  created_at         timestamptz NOT NULL DEFAULT now(),
  CHECK (q_lo_kg_h IS NULL OR q_hi_kg_h IS NULL
         OR (q_lo_kg_h <= q_kg_h AND q_kg_h <= q_hi_kg_h)),
  CHECK (model_version_id IS NULL OR external_plume_id IS NULL)
);
CREATE INDEX ON obs.emission_estimate (plume_id);
CREATE UNIQUE INDEX ON obs.emission_estimate (plume_id) WHERE is_reported;

-- How often a source emits and how much in a period, from all its overpasses
CREATE TABLE obs.persistence_estimate (
  id                uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  source_id         uuid NOT NULL REFERENCES obs.source,
  period            tstzrange NOT NULL,
  model_version_id  uuid NOT NULL REFERENCES lineage.model_version,
  overpasses        integer NOT NULL CHECK (overpasses >= 0),
  detections        integer NOT NULL CHECK (detections >= 0),
  p_on              real CHECK (p_on BETWEEN 0 AND 1),
  mean_rate_kg_h    real CHECK (mean_rate_kg_h >= 0),
  total_t           real CHECK (total_t >= 0),
  total_lo_t        real,
  total_hi_t        real,
  snapshot_id       uuid REFERENCES lineage.snapshot,
  created_at        timestamptz NOT NULL DEFAULT now(),
  CHECK (detections <= overpasses),
  CHECK (total_lo_t IS NULL OR total_hi_t IS NULL OR (total_lo_t <= total_t AND total_t <= total_hi_t)),
  UNIQUE (source_id, period, model_version_id)
);
```

(design-geoapps-schema-data-from-outside)=
## Data from outside

Not everything starts in our pipeline. Wind comes from several reanalyses and forecasts, other groups publish plumes, and some providers send raw files over FTP with no STAC item. The schema treats all three with one rule: every file is a product, every outside record says which dataset it came from, and what a provider said is kept apart from what we concluded.

**Who and what.** `lineage.provider` is who supplies the data (ECMWF, NASA GMAO, Carbon Mapper, GHGSat). `lineage.dataset` is one line of their data at one version, with how we fetch it and what the licence allows: `redistribution` is open, attribution or restricted, and `credit` is the line a public product must carry. Infrastructure inventories use the same table, so OGIM and a national registry sit beside ERA5 and a plume catalogue.

**Raw files with no STAC item.** A file that arrives on an FTP drop goes into the inbox first, is copied once by checksum, and only becomes a product when a parse run understands it. The parse run mints a STAC item in our own pgSTAC, so the rule that every product has a STAC item still holds.

```
sftp drop: C4_0713.h5
   │  Prefect sees a new file
   ▼
lineage.delivery        status = received
   │  copied once to az://raw/ghgsat/<sha256>.h5
   │  the same file sent again is refused (dataset, sha256)
   ▼
parse run (lineage.run)
   │  reads time, footprint and granule id from the header
   │  mints a STAC item in our pgSTAC (collection ghgsat-raw)
   ▼
lineage.product         catalog = pgstac, delivery_id, provider_item_id
   ▼
obs.scene               granule_id, product_id
   │
   ▼
the usual chain: retrieval → candidate → label → plume
```

A file that cannot be parsed stays in the inbox as rejected, with its error; `app.delivery_inbox` is the queue. A product that already has an item in a provider's STAC API is not copied: `catalog` holds their API root, so the same item id in two catalogues is two rows.

**Wind.** The fields themselves (ERA5, GEOS-FP, HRRR, a met station's series) stay in Zarr or Icechunk and are registered as products of their dataset. Postgres keeps only what we read from them: `obs.wind_sample` is one row per place, time, dataset and height, with u and v; Postgres computes the speed and the direction the wind blows from. Samples are taken at every overpass of a known source, not only those with a plume, because the persistence model needs the wind at the misses too. An emission estimate points at the sample it used and stores the effective wind its method derived from it. `app.plume_wind` puts all the datasets for one plume side by side, and the spread between them is a fair first guess at the wind's share of the rate's uncertainty.

**Imported plumes.** A provider's plume record is stored as received in `obs.external_plume`, then matched:

```
provider catalogue: API page, CSV or FTP file
   │  stored as a product or a delivery
   ▼
obs.external_plume      the record as received, match = pending
   │  matcher: same sensor and time, origin within a few hundred metres
   │
   ├─ we have the plume   → match = matched, plume_id set;
   │                        their rate becomes a second estimate
   │
   ├─ we do not           → scene found or created from their granule id,
   │                        obs.plume with provenance = imported,
   │                        match = imported
   │
   └─ not a plume         → match = rejected, by a person
```

Their rate becomes an `obs.emission_estimate` with method `provider` and a link to the record, so ours and theirs sit side by side and choosing which to report is the same decision as for any two estimates. When a provider revises a record, the row is overwritten and the audit trail keeps the earlier version. A scene we only know of, because a provider reported a plume in it, has a dataset but no product, and may have no footprint.

The public view respects all of this: a plume known only from a restricted provider stays off it, a restricted rate is blanked, and an attribution licence's credit line travels with the rate.

(design-geoapps-schema-infrastructure)=
## Infrastructure

Organisations, facilities and assets, each record traced to the dataset it came from (lineage.dataset, shared with wind and plume catalogues). Names from different registries are matched by Splink into `organisation_alias`, and a person confirms each match. Who operated, owned or licensed an asset is a row with a validity range: a sale ends one range and starts another, and an exclusion constraint keeps two operators from overlapping. `asset_link` is the infrastructure graph (a well feeds a battery, a station is part of a pipeline system), queried with recursive SQL.

```sql
CREATE TYPE infra.org_kind AS ENUM ('company', 'state_company', 'government', 'joint_venture', 'other');
CREATE TYPE infra.asset_type AS ENUM ('well', 'well_pad', 'compressor_station', 'processing_plant',
  'tank_battery', 'flare', 'pipeline', 'lng_terminal', 'storage', 'coal_mine', 'landfill',
  'wastewater', 'other');
CREATE TYPE infra.role_kind AS ENUM ('operator', 'owner', 'licensee');

-- Companies, state companies, governments, joint ventures
CREATE TABLE infra.organisation (
  id           uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name         text NOT NULL,
  kind         infra.org_kind NOT NULL DEFAULT 'company',
  country      char(2),                      -- ISO 3166-1 alpha-2
  parent_id    uuid REFERENCES infra.organisation,
  identifiers  jsonb NOT NULL DEFAULT '{}',  -- LEI, national registry ids
  website      text,
  extras       jsonb NOT NULL DEFAULT '{}',
  created_at   timestamptz NOT NULL DEFAULT now(),
  updated_at   timestamptz,
  updated_by   text,
  CHECK (parent_id IS NULL OR parent_id <> id)
);
CREATE INDEX ON infra.organisation USING gin (name gin_trgm_ops);

-- Other spellings of a name, from registries, matched by Splink and confirmed by a person
CREATE TABLE infra.organisation_alias (
  organisation_id    uuid NOT NULL REFERENCES infra.organisation ON DELETE CASCADE,
  alias              text NOT NULL,
  dataset_id         text REFERENCES lineage.dataset,
  match_probability  real CHECK (match_probability BETWEEN 0 AND 1),
  confirmed_by       text,
  PRIMARY KEY (organisation_id, alias)
);
CREATE INDEX ON infra.organisation_alias USING gin (alias gin_trgm_ops);

CREATE TABLE infra.facility (
  id             uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name           text,
  facility_type  text NOT NULL,              -- 'oil and gas production site', 'gas plant', 'coal mine'
  country        char(2) NOT NULL,
  geom           geometry(Geometry, 4326) NOT NULL,   -- a point or an outline
  status         text NOT NULL DEFAULT 'operating' CHECK (status IN
                   ('planned', 'operating', 'idle', 'abandoned', 'decommissioned', 'unknown')),
  dataset_id     text REFERENCES lineage.dataset,
  source_ref     text,                       -- the record's id in that dataset
  extras         jsonb NOT NULL DEFAULT '{}',
  created_at     timestamptz NOT NULL DEFAULT now(),
  updated_at     timestamptz,
  updated_by     text
);
CREATE INDEX ON infra.facility USING gist (geom);

CREATE TABLE infra.asset (
  id           uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  facility_id  uuid REFERENCES infra.facility,
  asset_type   infra.asset_type NOT NULL,
  name         text,
  geom         geometry(Geometry, 4326) NOT NULL,
  status       text NOT NULL DEFAULT 'operating' CHECK (status IN
                 ('planned', 'operating', 'idle', 'abandoned', 'decommissioned', 'unknown')),
  dataset_id   text REFERENCES lineage.dataset,
  source_ref   text,
  extras       jsonb NOT NULL DEFAULT '{}',   -- API well number, capacity, depth
  created_at   timestamptz NOT NULL DEFAULT now(),
  updated_at   timestamptz,
  updated_by   text
);
CREATE INDEX ON infra.asset (facility_id);
CREATE INDEX ON infra.asset USING gist (geom);

-- The infrastructure graph: a well feeds a battery, a station is part of a pipeline system
CREATE TABLE infra.asset_link (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  from_asset  uuid NOT NULL REFERENCES infra.asset ON DELETE CASCADE,
  to_asset    uuid NOT NULL REFERENCES infra.asset ON DELETE CASCADE,
  relation    text NOT NULL CHECK (relation IN ('feeds', 'part_of', 'connected_to')),
  valid       tstzrange NOT NULL DEFAULT tstzrange(now(), NULL),
  CHECK (from_asset <> to_asset),
  EXCLUDE USING gist (from_asset WITH =, to_asset WITH =, relation WITH =, valid WITH &&)
);

-- Who operated, owned or held the licence for an asset, and when.
-- Valid time is real-world time; a sale is a new row with a new range.
CREATE TABLE infra.asset_role (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  asset_id         uuid NOT NULL REFERENCES infra.asset ON DELETE CASCADE,
  organisation_id  uuid NOT NULL REFERENCES infra.organisation,
  role             infra.role_kind NOT NULL,
  share_pct        numeric(5, 2) CHECK (share_pct > 0 AND share_pct <= 100),
  valid            tstzrange NOT NULL,
  dataset_id       text REFERENCES lineage.dataset,
  source_ref       text,
  created_at       timestamptz NOT NULL DEFAULT now(),
  -- one operator at a time
  EXCLUDE USING gist (asset_id WITH =, valid WITH &&) WHERE (role = 'operator'),
  -- the same organisation never holds the same role twice at once
  EXCLUDE USING gist (asset_id WITH =, organisation_id WITH =, role WITH =, valid WITH &&)
);
CREATE INDEX ON infra.asset_role (organisation_id);
```

(design-geoapps-schema-attribution-and-notifications)=
## Attribution and notifications

An attribution links a plume, or a whole source, to an asset or facility, with a method and a confidence; a person accepts or rejects it, and only one accepted attribution may stand per plume and per source. A notification goes to the operator (directly, or through a government focal point) about one or more plumes or sources. Its state can only move along the allowed transitions; the trigger refuses any other move, stamps `sent_at` and `closed_at`, and logs every move with who made it and the reason passed in `app.note`. Replies record what the operator claimed, and mitigation checks record whether later overpasses back the claim up.

```sql
CREATE TYPE attr.attribution_status AS ENUM ('proposed', 'accepted', 'rejected');
CREATE TYPE attr.notification_state AS ENUM ('draft', 'ready', 'sent', 'acknowledged',
  'responded', 'mitigation_claimed', 'mitigation_verified', 'no_response', 'closed');

-- A plume or a source linked to the asset (or facility) believed to emit it
CREATE TABLE attr.attribution (
  id                uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  plume_id          uuid REFERENCES obs.plume ON DELETE CASCADE,
  source_id         uuid REFERENCES obs.source ON DELETE CASCADE,
  asset_id          uuid REFERENCES infra.asset,
  facility_id       uuid REFERENCES infra.facility,
  method            text NOT NULL CHECK (method IN ('nearest', 'wind_backtrack', 'model', 'manual')),
  model_version_id  uuid REFERENCES lineage.model_version,
  confidence        real NOT NULL CHECK (confidence BETWEEN 0 AND 1),
  distance_m        real CHECK (distance_m >= 0),
  status            attr.attribution_status NOT NULL DEFAULT 'proposed',
  reviewer          text,
  reviewed_at       timestamptz,
  rationale         text,
  lock_version      integer NOT NULL DEFAULT 1,
  created_at        timestamptz NOT NULL DEFAULT now(),
  created_by        text NOT NULL DEFAULT audit.actor(),
  updated_at        timestamptz,
  updated_by        text,
  CHECK (num_nonnulls(plume_id, source_id) = 1),
  CHECK (num_nonnulls(asset_id, facility_id) >= 1),
  CHECK (status = 'proposed' OR (reviewer IS NOT NULL AND reviewed_at IS NOT NULL))
);
-- at most one accepted attribution per plume and per source
CREATE UNIQUE INDEX ON attr.attribution (plume_id)  WHERE status = 'accepted' AND plume_id  IS NOT NULL;
CREATE UNIQUE INDEX ON attr.attribution (source_id) WHERE status = 'accepted' AND source_id IS NOT NULL;
CREATE INDEX ON attr.attribution (asset_id);

-- A notification to an operator, about one or more plumes or sources
CREATE TABLE attr.notification (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  public_id        text NOT NULL UNIQUE,                 -- 'N-2026-0412'
  organisation_id  uuid NOT NULL REFERENCES infra.organisation,
  via              text NOT NULL DEFAULT 'direct'
                     CHECK (via IN ('direct', 'government_focal_point', 'partner')),
  contact_id       uuid,                                 -- FK to team.contact, added in team
  state            attr.notification_state NOT NULL DEFAULT 'draft',
  sent_at          timestamptz,
  due_at           timestamptz,
  closed_at        timestamptz,
  template         text,
  body_href        text,                                 -- the letter as sent
  lock_version     integer NOT NULL DEFAULT 1,
  created_at       timestamptz NOT NULL DEFAULT now(),
  created_by       text NOT NULL DEFAULT audit.actor(),
  updated_at       timestamptz,
  updated_by       text,
  CHECK (state IN ('draft', 'ready') OR sent_at IS NOT NULL),
  CHECK (due_at IS NULL OR sent_at IS NULL OR due_at > sent_at)
);
CREATE INDEX ON attr.notification (organisation_id);
CREATE INDEX ON attr.notification (state);

CREATE TABLE attr.notification_item (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  notification_id  uuid NOT NULL REFERENCES attr.notification ON DELETE CASCADE,
  plume_id         uuid REFERENCES obs.plume,
  source_id        uuid REFERENCES obs.source,
  attribution_id   uuid REFERENCES attr.attribution,
  CHECK (num_nonnulls(plume_id, source_id) = 1),
  UNIQUE NULLS NOT DISTINCT (notification_id, plume_id, source_id)
);
CREATE INDEX ON attr.notification_item (plume_id);
CREATE INDEX ON attr.notification_item (source_id);

-- The state machine, as data: only these moves are allowed
CREATE TABLE attr.notification_transition (
  from_state  attr.notification_state,
  to_state    attr.notification_state,
  PRIMARY KEY (from_state, to_state)
);
INSERT INTO attr.notification_transition VALUES
  ('draft', 'ready'), ('ready', 'draft'), ('ready', 'sent'),
  ('sent', 'acknowledged'), ('sent', 'responded'), ('sent', 'no_response'),
  ('acknowledged', 'responded'), ('acknowledged', 'no_response'),
  ('no_response', 'responded'), ('no_response', 'closed'),
  ('responded', 'mitigation_claimed'), ('responded', 'closed'),
  ('mitigation_claimed', 'mitigation_verified'), ('mitigation_claimed', 'responded'),
  ('mitigation_verified', 'closed');

-- Every move, with who made it and why
CREATE TABLE attr.notification_event (
  id               bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  notification_id  uuid NOT NULL REFERENCES attr.notification ON DELETE CASCADE,
  from_state       attr.notification_state,
  to_state         attr.notification_state NOT NULL,
  at               timestamptz NOT NULL DEFAULT now(),
  actor            text NOT NULL DEFAULT audit.actor(),
  note             text
);
CREATE INDEX ON attr.notification_event (notification_id, at);

CREATE FUNCTION attr.notification_guard() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
  IF TG_OP = 'INSERT' THEN
    INSERT INTO attr.notification_event (notification_id, from_state, to_state, note)
    VALUES (NEW.id, NULL, NEW.state, current_setting('app.note', true));
    RETURN NEW;
  END IF;
  IF NEW.state IS DISTINCT FROM OLD.state THEN
    IF NOT EXISTS (SELECT 1 FROM attr.notification_transition
                   WHERE from_state = OLD.state AND to_state = NEW.state) THEN
      RAISE EXCEPTION 'notification %: % to % is not allowed', NEW.public_id, OLD.state, NEW.state
        USING ERRCODE = 'check_violation';
    END IF;
    IF NEW.state = 'sent' AND NEW.sent_at IS NULL THEN NEW.sent_at := now(); END IF;
    IF NEW.state = 'closed' THEN NEW.closed_at := now(); END IF;
    INSERT INTO attr.notification_event (notification_id, from_state, to_state, note)
    VALUES (NEW.id, OLD.state, NEW.state, current_setting('app.note', true));
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER notification_guard_upd BEFORE UPDATE OF state ON attr.notification
  FOR EACH ROW EXECUTE FUNCTION attr.notification_guard();
CREATE TRIGGER notification_guard_ins AFTER INSERT ON attr.notification
  FOR EACH ROW EXECUTE FUNCTION attr.notification_guard();

-- What the operator said back
CREATE TABLE attr.reply (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  notification_id  uuid NOT NULL REFERENCES attr.notification ON DELETE CASCADE,
  received_at      timestamptz NOT NULL,
  from_contact_id  uuid,                                 -- FK to team.contact, added in team
  action_claimed   text NOT NULL DEFAULT 'none' CHECK (action_claimed IN
                     ('none', 'investigating', 'repaired', 'shut_in', 'disputed', 'not_ours')),
  summary          text NOT NULL,
  evidence_href    text,
  created_at       timestamptz NOT NULL DEFAULT now(),
  created_by       text NOT NULL DEFAULT audit.actor()
);
CREATE INDEX ON attr.reply (notification_id);

-- Whether a claimed fix shows up in later overpasses
CREATE TABLE attr.mitigation_check (
  id                       uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  notification_id          uuid NOT NULL REFERENCES attr.notification ON DELETE CASCADE,
  source_id                uuid NOT NULL REFERENCES obs.source,
  check_window             tstzrange NOT NULL,
  overpasses               integer NOT NULL CHECK (overpasses >= 0),
  detections               integer NOT NULL CHECK (detections >= 0),
  verdict                  text NOT NULL CHECK (verdict IN ('verified', 'not_verified', 'inconclusive')),
  persistence_estimate_id  uuid REFERENCES obs.persistence_estimate,
  created_at               timestamptz NOT NULL DEFAULT now(),
  created_by               text NOT NULL DEFAULT audit.actor(),
  CHECK (detections <= overpasses)
);
```

(design-geoapps-schema-monitoring-and-reporting)=
## Monitoring and reporting

The Watchlist's rules are rows: an area, countries, sensors and thresholds, and where to send the alert. Prefect evaluates the enabled rules after each run; an alert fires once per rule and plume or source. A report is tied to the snapshot, recipe and run that made it, and every number in it is a row with the query that produced it, so a figure in a PDF opens the rows behind it.

```sql
-- A Watchlist rule, as data: Prefect evaluates enabled rules after each run
CREATE TABLE ops.alert_rule (
  id              uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name            text NOT NULL UNIQUE,
  area            geometry(MultiPolygon, 4326),     -- null: everywhere
  countries       char(2)[],
  sensors         text[],
  min_q_kg_h      real CHECK (min_q_kg_h >= 0),
  min_confidence  real CHECK (min_confidence BETWEEN 0 AND 1),
  filters         jsonb NOT NULL DEFAULT '{}',
  channels        jsonb NOT NULL DEFAULT '[]',      -- Apprise targets, by name of a secret
  enabled         boolean NOT NULL DEFAULT true,
  owner           text NOT NULL DEFAULT audit.actor(),
  created_at      timestamptz NOT NULL DEFAULT now(),
  updated_at      timestamptz,
  updated_by      text
);
CREATE INDEX ON ops.alert_rule USING gist (area);

-- A rule that fired, once per plume or source
CREATE TABLE ops.alert (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  rule_id          uuid NOT NULL REFERENCES ops.alert_rule,
  plume_id         uuid REFERENCES obs.plume,
  source_id        uuid REFERENCES obs.source,
  fired_at         timestamptz NOT NULL DEFAULT now(),
  delivered_at     timestamptz,
  delivery         jsonb NOT NULL DEFAULT '{}',
  acknowledged_by  text,
  acknowledged_at  timestamptz,
  CHECK (num_nonnulls(plume_id, source_id) = 1),
  UNIQUE NULLS NOT DISTINCT (rule_id, plume_id, source_id)
);
CREATE INDEX ON ops.alert USING brin (fired_at);

-- A published summary, tied to the snapshot and recipe that made it
CREATE TABLE ops.report (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  kind          text NOT NULL CHECK (kind IN ('monthly', 'country', 'annual', 'ad_hoc')),
  title         text NOT NULL,
  period        tstzrange NOT NULL,
  country       char(2),
  status        text NOT NULL DEFAULT 'draft'
                  CHECK (status IN ('draft', 'in_review', 'published', 'withdrawn')),
  snapshot_id   uuid REFERENCES lineage.snapshot,
  recipe_id     uuid REFERENCES lineage.recipe,
  run_id        uuid REFERENCES lineage.run,
  product_id    uuid REFERENCES lineage.product,     -- the PDF
  published_at  timestamptz,
  created_at    timestamptz NOT NULL DEFAULT now(),
  created_by    text NOT NULL DEFAULT audit.actor(),
  updated_at    timestamptz,
  updated_by    text,
  CHECK (status <> 'published' OR (published_at IS NOT NULL AND snapshot_id IS NOT NULL))
);

-- Every number in a report, with the query that produced it
CREATE TABLE ops.report_value (
  report_id  uuid NOT NULL REFERENCES ops.report ON DELETE CASCADE,
  key        text NOT NULL,             -- 'confirmed_plumes', 'median_rate_kg_h'
  value      numeric NOT NULL,
  lo         numeric,
  hi         numeric,
  unit       text,
  query      text,
  PRIMARY KEY (report_id, key)
);
```

(design-geoapps-schema-team-tables)=
## Team tables

What analysts, government relations and focal points keep: contacts and who the focal point is in each country (one per country and role at a time), notes and follow-ups on anything, and the grid's saved views and column metadata. Notes and follow-ups point at their subject by kind and id rather than by foreign key, so one table serves plumes, sources, assets, organisations, notifications and contacts; a private note is visible to its author only, through row-level security in the access section.

```sql
-- People: operator contacts, government focal points, partners
CREATE TABLE team.contact (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  name             text NOT NULL,
  organisation_id  uuid REFERENCES infra.organisation,
  title            text,
  email            citext,
  phone            text,
  country          char(2),
  languages        text[],
  consent_note     text,                 -- how and when they agreed to be contacted
  active           boolean NOT NULL DEFAULT true,
  created_at       timestamptz NOT NULL DEFAULT now(),
  created_by       text NOT NULL DEFAULT audit.actor(),
  updated_at       timestamptz,
  updated_by       text
);
CREATE INDEX ON team.contact (organisation_id);
ALTER TABLE attr.notification ADD FOREIGN KEY (contact_id) REFERENCES team.contact;
ALTER TABLE attr.reply ADD FOREIGN KEY (from_contact_id) REFERENCES team.contact;

-- Who the focal point is in a country, and since when
CREATE TABLE team.focal_point (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  country     char(2) NOT NULL,
  contact_id  uuid NOT NULL REFERENCES team.contact,
  role        text NOT NULL CHECK (role IN ('government', 'regulator', 'industry_association', 'partner')),
  valid       tstzrange NOT NULL DEFAULT tstzrange(now(), NULL),
  EXCLUDE USING gist (country WITH =, role WITH =, valid WITH &&)
);

-- Free notes on anything; private ones are visible to their author only (row-level security)
CREATE TABLE team.note (
  id            uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  subject_kind  text NOT NULL CHECK (subject_kind IN ('plume', 'source', 'asset', 'facility',
                                                      'organisation', 'notification', 'contact')),
  subject_id    uuid NOT NULL,
  body          text NOT NULL,
  visibility    text NOT NULL DEFAULT 'team' CHECK (visibility IN ('team', 'private')),
  author        text NOT NULL DEFAULT audit.actor(),
  created_at    timestamptz NOT NULL DEFAULT now(),
  updated_at    timestamptz,
  updated_by    text
);
CREATE INDEX ON team.note (subject_kind, subject_id);

-- Things to do, with an owner and a date
CREATE TABLE team.follow_up (
  id               uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  subject_kind     text NOT NULL CHECK (subject_kind IN ('plume', 'source', 'asset', 'facility',
                                                         'organisation', 'notification', 'contact')),
  subject_id       uuid NOT NULL,
  notification_id  uuid REFERENCES attr.notification,
  title            text NOT NULL,
  owner            text NOT NULL,
  due_on           date,
  status           text NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'waiting', 'done', 'dropped')),
  done_at          timestamptz,
  created_at       timestamptz NOT NULL DEFAULT now(),
  created_by       text NOT NULL DEFAULT audit.actor(),
  updated_at       timestamptz,
  updated_by       text,
  CHECK ((status = 'done') = (done_at IS NOT NULL))
);
CREATE INDEX ON team.follow_up (owner, status);
CREATE INDEX ON team.follow_up (subject_kind, subject_id);

-- A grid's saved state: filters, sort, columns, grouping. Replaces personal copies.
CREATE TABLE team.saved_view (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  owner       text NOT NULL DEFAULT audit.actor(),
  name        text NOT NULL,
  target      text NOT NULL,          -- the view it opens, e.g. 'app.event'
  state       jsonb NOT NULL,
  shared      boolean NOT NULL DEFAULT false,
  created_at  timestamptz NOT NULL DEFAULT now(),
  updated_at  timestamptz,
  updated_by  text,
  UNIQUE (owner, name)
);

-- How the grid shows each column: label, order, help text, pick-list, who may edit
CREATE TABLE team.column_meta (
  table_name   text NOT NULL,
  column_name  text NOT NULL,
  label        text NOT NULL,
  description  text,
  position     smallint,
  picklist     jsonb,
  editable_by  text[] NOT NULL DEFAULT '{}',
  PRIMARY KEY (table_name, column_name)
);
```

(design-geoapps-schema-history-audit-and-access)=
## History, audit and access

One trigger writes every change to the tables people edit into `audit.row_change`: the row before and after, the columns that changed, who and when. Updates that change nothing real are skipped. `audit.as_of` reads a row as it stood at any moment, which is how a report or a disputed notification can show what was known then. Pipeline outputs are left out: they are never edited.

Access follows the roles. Everyone inside reads everything; each role writes only its own tables, and the labeller only some columns of a label. The database enforces the rules for every client, so a grid or `psql` session that skips the API still cannot write what its role may not. Private notes and unshared saved views are filtered by row-level security on `app.actor`. `public_export` reads only the public view.

```sql
-- One history table for every table people edit: each insert, update and delete,
-- the whole row before and after, who did it and when
CREATE TABLE audit.row_change (
  id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  table_name   text NOT NULL,
  row_id       text NOT NULL,
  op           char(1) NOT NULL CHECK (op IN ('I', 'U', 'D')),
  old_row      jsonb,
  new_row      jsonb,
  changed      jsonb,                     -- for updates: only the columns that changed
  actor        text NOT NULL DEFAULT audit.actor(),
  recorded_at  timestamptz NOT NULL DEFAULT clock_timestamp(),
  txid         bigint NOT NULL DEFAULT txid_current()
);
CREATE INDEX ON audit.row_change (table_name, row_id, recorded_at);
CREATE INDEX ON audit.row_change USING brin (recorded_at);

-- Trigger arguments name the key columns; none means 'id'
CREATE FUNCTION audit.capture() RETURNS trigger
LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, public AS $$
DECLARE
  o jsonb;
  n jsonb;
  r jsonb;
  key text := '';
  diff jsonb;
  i integer;
BEGIN
  IF TG_OP <> 'INSERT' THEN o := to_jsonb(OLD); END IF;
  IF TG_OP <> 'DELETE' THEN n := to_jsonb(NEW); END IF;
  r := coalesce(n, o);
  IF TG_NARGS = 0 THEN
    key := r ->> 'id';
  ELSE
    FOR i IN 0 .. TG_NARGS - 1 LOOP
      key := key || CASE WHEN i > 0 THEN '|' ELSE '' END || coalesce(r ->> TG_ARGV[i], '');
    END LOOP;
  END IF;
  IF TG_OP = 'UPDATE' THEN
    SELECT jsonb_object_agg(k, n -> k) INTO diff
    FROM jsonb_object_keys(n) AS k
    WHERE (n -> k) IS DISTINCT FROM (o -> k) AND k NOT IN ('updated_at', 'updated_by', 'lock_version');
    IF diff IS NULL THEN RETURN NULL; END IF;       -- nothing real changed
  END IF;
  INSERT INTO audit.row_change (table_name, row_id, op, old_row, new_row, changed)
  VALUES (TG_TABLE_SCHEMA || '.' || TG_TABLE_NAME, key, left(TG_OP, 1), o, n, diff);
  RETURN NULL;
END $$;

-- The row as it stood at a past moment (bitemporal reads: what we knew then)
CREATE FUNCTION audit.as_of(p_table text, p_row_id text, p_at timestamptz) RETURNS jsonb
LANGUAGE sql STABLE AS $$
  SELECT CASE WHEN op = 'D' THEN NULL ELSE new_row END
  FROM audit.row_change
  WHERE table_name = p_table AND row_id = p_row_id AND recorded_at <= p_at
  ORDER BY recorded_at DESC, id DESC
  LIMIT 1
$$;

-- History on the tables people and reviews change; pipeline outputs
-- (scenes, retrievals, candidates) are immutable and versioned by model instead
DO $$
DECLARE
  t text[];
BEGIN
  FOREACH t SLICE 1 IN ARRAY ARRAY[
    ['lineage.dataset', ''],
    ['obs.label', ''], ['obs.plume', ''], ['obs.source', ''], ['obs.emission_estimate', ''],
    ['obs.external_plume', ''],
    ['infra.organisation', ''], ['infra.organisation_alias', 'organisation_id,alias'],
    ['infra.facility', ''], ['infra.asset', ''], ['infra.asset_link', ''], ['infra.asset_role', ''],
    ['attr.attribution', ''], ['attr.notification', ''], ['attr.notification_item', ''],
    ['attr.reply', ''], ['attr.mitigation_check', ''],
    ['ops.alert_rule', ''], ['ops.report', ''], ['ops.report_value', 'report_id,key'],
    ['team.contact', ''], ['team.focal_point', ''], ['team.note', ''], ['team.follow_up', ''],
    ['team.saved_view', ''], ['team.column_meta', 'table_name,column_name']
  ] LOOP
    EXECUTE format(
      'CREATE TRIGGER audit_capture AFTER INSERT OR UPDATE OR DELETE ON %s '
      'FOR EACH ROW EXECUTE FUNCTION audit.capture(%s)',
      t[1], coalesce(nullif(array_to_string(
        ARRAY(SELECT quote_literal(c) FROM unnest(string_to_array(t[2], ',')) AS c), ', '), ''), ''));
  END LOOP;
END $$;

-- updated_at / updated_by on every table that has them; lock_version where present
DO $$
DECLARE
  r record;
BEGIN
  FOR r IN
    SELECT table_schema, table_name FROM information_schema.columns
    WHERE column_name = 'updated_at'
      AND table_schema IN ('lineage', 'obs', 'infra', 'attr', 'ops', 'team')
  LOOP
    EXECUTE format('CREATE TRIGGER touch BEFORE UPDATE ON %I.%I '
                   'FOR EACH ROW EXECUTE FUNCTION audit.touch()', r.table_schema, r.table_name);
  END LOOP;
  FOR r IN
    SELECT table_schema, table_name FROM information_schema.columns
    WHERE column_name = 'lock_version'
      AND table_schema IN ('lineage', 'obs', 'infra', 'attr', 'ops', 'team')
  LOOP
    EXECUTE format('CREATE TRIGGER bump_version BEFORE UPDATE ON %I.%I '
                   'FOR EACH ROW EXECUTE FUNCTION audit.bump_version()', r.table_schema, r.table_name);
  END LOOP;
END $$;

-- Grants: every role reads what its work needs and writes only its own tables.
GRANT USAGE ON SCHEMA lineage, obs, infra, attr, ops, team, app
  TO geoapps_worker, labeller, attributor, team_editor, analyst;
GRANT USAGE ON SCHEMA app TO public_export;
-- audit.actor(), audit.touch() and the column defaults that call them live in audit
GRANT USAGE ON SCHEMA audit TO geoapps_worker, labeller, attributor, team_editor, analyst;

-- everyone inside reads everything (row-level security still filters private notes)
GRANT SELECT ON ALL TABLES IN SCHEMA lineage, obs, infra, attr, ops, team, app
  TO geoapps_worker, labeller, attributor, team_editor, analyst;
GRANT SELECT ON audit.row_change TO analyst;

-- pipelines write lineage and the detection chain, alerts and report numbers
GRANT INSERT, UPDATE ON ALL TABLES IN SCHEMA lineage TO geoapps_worker;
GRANT INSERT, UPDATE ON obs.scene, obs.retrieval, obs.candidate, obs.plume, obs.source,
  obs.emission_estimate, obs.external_plume, obs.wind_sample, obs.persistence_estimate,
  obs.label_snapshot, obs.label_snapshot_member,
  ops.alert, ops.report, ops.report_value, attr.attribution, attr.mitigation_check TO geoapps_worker;

-- labellers write labels, and only these columns of them
GRANT INSERT ON obs.label TO labeller;
GRANT UPDATE (decision, mask, confidence, comment, guideline_version, lock_version) ON obs.label TO labeller;

-- attributors review attributions, run notifications, record replies and confirm plumes
GRANT INSERT, UPDATE ON attr.attribution, attr.notification, attr.notification_item,
  attr.reply, attr.mitigation_check TO attributor;
GRANT UPDATE (status, source_id, retracted_reason) ON obs.plume TO attributor;
GRANT UPDATE (confirmed_by) ON infra.organisation_alias TO attributor;
GRANT UPDATE (plume_id, match, matched_by) ON obs.external_plume TO attributor;   -- settles pending matches
GRANT INSERT, UPDATE ON infra.organisation, infra.organisation_alias, infra.asset_role TO attributor;
GRANT INSERT ON attr.notification_event TO attributor;   -- through the state trigger

-- team editors keep the team tables; workflow columns stay read-only for them
GRANT INSERT, UPDATE, DELETE ON team.note, team.follow_up, team.saved_view TO team_editor, attributor;
GRANT INSERT, UPDATE ON team.contact, team.focal_point TO team_editor, attributor;

GRANT USAGE ON ALL SEQUENCES IN SCHEMA attr TO attributor;

-- Row-level security: private notes are their author's; saved views are their owner's unless shared
ALTER TABLE team.note ENABLE ROW LEVEL SECURITY;
CREATE POLICY note_read  ON team.note FOR SELECT USING (visibility = 'team' OR author = audit.actor());
CREATE POLICY note_write ON team.note FOR INSERT WITH CHECK (author = audit.actor());
CREATE POLICY note_edit  ON team.note FOR UPDATE USING (author = audit.actor());
CREATE POLICY note_drop  ON team.note FOR DELETE USING (author = audit.actor());

ALTER TABLE team.saved_view ENABLE ROW LEVEL SECURITY;
CREATE POLICY view_read  ON team.saved_view FOR SELECT USING (shared OR owner = audit.actor());
CREATE POLICY view_write ON team.saved_view FOR INSERT WITH CHECK (owner = audit.actor());
CREATE POLICY view_edit  ON team.saved_view FOR UPDATE USING (owner = audit.actor());
CREATE POLICY view_drop  ON team.saved_view FOR DELETE USING (owner = audit.actor());
```

In a request, the API does:

```sql
BEGIN;
SET LOCAL ROLE labeller;                  -- from the Keycloak token's role
SET LOCAL app.actor = 'kc:3f1c…';         -- the token's subject
SET LOCAL app.note = 'mask redrawn';      -- optional reason, logged on notification moves
UPDATE obs.label SET decision = 'plume', mask = $1, lock_version = $2 WHERE id = $3;
COMMIT;
```

(design-geoapps-schema-views-for-the-apps)=
## Views for the apps

The apps read views, not tables. Each view does the joins a person would otherwise do in their head: a plume with its scene, its reported rate, the model versions that found it, its accepted attribution, the asset and the operator *at the time of the overpass*, and the last notification about it. The review app, the team tables, GeoLibre and Superset all read the same rows, so a number is the same everywhere.

- `app.event`: one row per plume, everything joined, including how the plume got here, whose rate is reported, the wind it used and how many providers also reported it.
- `app.infrastructure`: one row per asset, with the current operator, the owners and their shares, and the last plume seen.
- `app.operator_summary`: one row per organisation: assets operated, confirmed plumes in the last year, open notifications, median days to reply.
- `app.notification_timeline`: every move of every notification.
- `app.monthly_country`: a materialized view for dashboards, refreshed by Prefect after each run.
- `app.plume_wind`: every wind reading for a plume, one row per dataset, with the spread between them.
- `app.delivery_inbox`: raw files that arrived, from whom, and what they became.
- `app.public_plume`: what the public site may show. It has no operator and no notification, respects each provider's licence and carries their credit line, and it is the only thing `public_export` can read.

```sql
-- The operator of an asset at a given time, for ad-hoc queries.
-- The views join asset_role directly instead, so that public_export, which cannot
-- read infra, can still read app.public_plume through them.
CREATE FUNCTION infra.operator_at(p_asset uuid, p_at timestamptz) RETURNS uuid
LANGUAGE sql STABLE AS $$
  SELECT organisation_id FROM infra.asset_role
  WHERE asset_id = p_asset AND role = 'operator' AND valid @> p_at
$$;

-- One row per plume, with everything the review app and the team tables join to it
CREATE VIEW app.event AS
SELECT
  p.id, p.public_id, p.status, p.provenance, s.acquired_at, s.sensor_id, sen.platform,
  p.origin, p.mask, p.length_m,
  e.q_kg_h, e.q_lo_kg_h, e.q_hi_kg_h, e.method AS q_method,
  CASE WHEN e.id IS NOT NULL THEN coalesce(qd.id, 'own') END AS q_dataset,   -- whose rate is reported
  CASE WHEN e.id IS NOT NULL THEN coalesce(qd.redistribution, 'open') END AS q_redistribution,
  qd.credit AS q_credit,
  w.speed_m_s AS wind_speed_m_s, w.dir_from_deg AS wind_dir_from_deg, w.dataset_id AS wind_dataset,
  (SELECT count(DISTINCT x.dataset_id) FROM obs.external_plume x
   WHERE x.plume_id = p.id) AS provider_reports,             -- how many providers saw it too
  rmv.name || ' ' || rmv.version AS retrieval_version,
  dmv.name || ' ' || dmv.version AS detector_version,
  p.source_id,
  a.id AS attribution_id, a.confidence AS attribution_confidence,
  ast.id AS asset_id, ast.asset_type,
  f.id AS facility_id, f.name AS facility_name, f.country,
  op.id AS operator_id, op.name AS operator_name,
  n.public_id AS last_notification, n.state AS last_notification_state, n.sent_at AS last_notified_at
FROM obs.plume p
JOIN obs.scene s            ON s.id = p.scene_id
JOIN lineage.sensor sen     ON sen.id = s.sensor_id
LEFT JOIN obs.emission_estimate e ON e.plume_id = p.id AND e.is_reported
LEFT JOIN obs.wind_sample w ON w.id = e.wind_sample_id
LEFT JOIN obs.external_plume qx ON qx.id = e.external_plume_id
LEFT JOIN lineage.dataset qd ON qd.id = qx.dataset_id
LEFT JOIN obs.candidate c   ON c.id = p.candidate_id
LEFT JOIN obs.retrieval r   ON r.id = c.retrieval_id
LEFT JOIN lineage.model_version rmv ON rmv.id = r.model_version_id
LEFT JOIN lineage.model_version dmv ON dmv.id = c.model_version_id
LEFT JOIN LATERAL (
  SELECT * FROM attr.attribution x
  WHERE x.status = 'accepted' AND (x.plume_id = p.id OR x.source_id = p.source_id)
  ORDER BY (x.plume_id IS NULL) LIMIT 1               -- the plume's own attribution first
) a ON true
LEFT JOIN infra.asset ast   ON ast.id = a.asset_id
LEFT JOIN infra.facility f  ON f.id = coalesce(a.facility_id, ast.facility_id)
LEFT JOIN infra.asset_role opr ON opr.asset_id = ast.id AND opr.role = 'operator'
                              AND opr.valid @> s.acquired_at   -- at most one: exclusion constraint
LEFT JOIN infra.organisation op ON op.id = opr.organisation_id
LEFT JOIN LATERAL (
  SELECT nn.* FROM attr.notification_item i
  JOIN attr.notification nn ON nn.id = i.notification_id
  WHERE i.plume_id = p.id OR i.source_id = p.source_id
  ORDER BY nn.sent_at DESC NULLS LAST, nn.created_at DESC LIMIT 1
) n ON true;

-- One row per asset: where it is, who runs and owns it now, its last plume
CREATE VIEW app.infrastructure AS
SELECT
  ast.id, ast.asset_type, ast.name, ast.status, ast.geom,
  f.id AS facility_id, f.name AS facility_name, f.country,
  op.id AS operator_id, op.name AS operator_name,
  (SELECT string_agg(o.name || coalesce(' (' || r.share_pct || ' %)', ''), ', ' ORDER BY r.share_pct DESC NULLS LAST)
   FROM infra.asset_role r JOIN infra.organisation o ON o.id = r.organisation_id
   WHERE r.asset_id = ast.id AND r.role = 'owner' AND r.valid @> now()) AS owners,
  (SELECT max(e.acquired_at) FROM app.event e WHERE e.asset_id = ast.id) AS last_plume_at,
  ast.dataset_id
FROM infra.asset ast
LEFT JOIN infra.facility f ON f.id = ast.facility_id
LEFT JOIN infra.asset_role opr ON opr.asset_id = ast.id AND opr.role = 'operator' AND opr.valid @> now()
LEFT JOIN infra.organisation op ON op.id = opr.organisation_id;

-- One row per organisation: assets it operates, plumes in the last year, notifications, reply speed
CREATE VIEW app.operator_summary AS
SELECT
  o.id, o.name, o.kind, o.country, par.name AS parent_name,
  (SELECT count(*) FROM infra.asset_role r
   WHERE r.organisation_id = o.id AND r.role = 'operator' AND r.valid @> now()) AS assets_operated,
  (SELECT count(*) FROM app.event e
   WHERE e.operator_id = o.id AND e.status = 'confirmed'
     AND e.acquired_at > now() - interval '1 year') AS plumes_last_year,
  (SELECT count(*) FROM attr.notification n
   WHERE n.organisation_id = o.id AND n.state NOT IN ('closed', 'draft')) AS open_notifications,
  (SELECT percentile_cont(0.5) WITHIN GROUP (
            ORDER BY extract(epoch FROM (rp.received_at - n.sent_at)) / 86400)
   FROM attr.notification n
   JOIN LATERAL (SELECT min(received_at) AS received_at FROM attr.reply WHERE notification_id = n.id) rp ON true
   WHERE n.organisation_id = o.id AND rp.received_at IS NOT NULL) AS median_days_to_reply
FROM infra.organisation o
LEFT JOIN infra.organisation par ON par.id = o.parent_id;

-- Every move of every notification, for timelines
CREATE VIEW app.notification_timeline AS
SELECT n.public_id, o.name AS operator_name, ev.from_state, ev.to_state, ev.at, ev.actor, ev.note
FROM attr.notification_event ev
JOIN attr.notification n ON n.id = ev.notification_id
JOIN infra.organisation o ON o.id = n.organisation_id;

-- Monthly counts per country, for dashboards; refreshed by Prefect after each run
CREATE MATERIALIZED VIEW app.monthly_country AS
SELECT
  date_trunc('month', e.acquired_at) AS month,
  e.country,
  count(*) AS confirmed_plumes,
  count(DISTINCT e.source_id) AS sources,
  percentile_cont(0.5) WITHIN GROUP (ORDER BY e.q_kg_h) AS median_q_kg_h
FROM app.event e
WHERE e.status = 'confirmed' AND e.country IS NOT NULL
GROUP BY 1, 2;
CREATE UNIQUE INDEX ON app.monthly_country (month, country);   -- allows REFRESH ... CONCURRENTLY

-- What the public site may show: confirmed plumes, no operator, no notification.
-- A plume known only from a provider whose licence forbids republishing stays off;
-- a rate is shown only if its dataset allows it, with the credit it requires.
CREATE VIEW app.public_plume AS
SELECT public_id, acquired_at, sensor_id, country, ST_AsText(origin) AS origin_wkt,
       CASE WHEN q_redistribution IN ('open', 'attribution') THEN q_kg_h END AS q_kg_h,
       CASE WHEN q_redistribution IN ('open', 'attribution') THEN q_lo_kg_h END AS q_lo_kg_h,
       CASE WHEN q_redistribution IN ('open', 'attribution') THEN q_hi_kg_h END AS q_hi_kg_h,
       CASE WHEN q_redistribution IN ('open', 'attribution') THEN q_credit END AS credit
FROM app.event e
WHERE status = 'confirmed'
  AND NOT (provenance = 'imported' AND NOT EXISTS (
        SELECT 1 FROM obs.external_plume x JOIN lineage.dataset d ON d.id = x.dataset_id
        WHERE x.plume_id = e.id AND d.redistribution <> 'restricted'));

-- Every wind reading for a plume side by side, for the review app and for the spread
CREATE VIEW app.plume_wind AS
SELECT p.public_id, w.plume_id, w.dataset_id, d.provider_id, w.height_m, w.method,
       w.speed_m_s, w.dir_from_deg, w.speed_sd_m_s, w.field_time, w.at - w.field_time AS time_offset,
       max(w.speed_m_s) OVER (PARTITION BY w.plume_id, w.height_m)
         - min(w.speed_m_s) OVER (PARTITION BY w.plume_id, w.height_m) AS speed_range_m_s
FROM obs.wind_sample w
JOIN obs.plume p ON p.id = w.plume_id
JOIN lineage.dataset d ON d.id = w.dataset_id;

-- The raw-file inbox: what arrived, from whom, and what became of it
CREATE VIEW app.delivery_inbox AS
SELECT dl.id, dl.received_at, d.provider_id, dl.dataset_id, dl.filename, dl.bytes, dl.status, dl.error,
       (SELECT count(*) FROM lineage.product pr WHERE pr.delivery_id = dl.id) AS products,
       (SELECT count(*) FROM obs.scene sc JOIN lineage.product pr ON pr.id = sc.product_id
        WHERE pr.delivery_id = dl.id) AS scenes
FROM lineage.delivery dl
JOIN lineage.dataset d ON d.id = dl.dataset_id;

GRANT SELECT ON ALL TABLES IN SCHEMA app TO geoapps_worker, labeller, attributor, team_editor, analyst;
GRANT SELECT ON app.public_plume TO public_export;
```

(design-geoapps-schema-open-questions)=
## Open questions

- **Owner shares.** Nothing checks that the owners of an asset add up to 100 % at any moment. A constraint trigger could, but partial ownership data is the norm, so for now the review app only warns.
- **Notes and follow-ups on anything.** `team.note` and `team.follow_up` point at a subject by table name and id, so there is no foreign key behind them. The alternative is one nullable column per subject type with a check that exactly one is set; it is stricter but grows with every new subject.
- **Partitioning.** `obs.scene`, `obs.candidate`, `obs.wind_sample` and `audit.row_change` grow fastest. Partition them by month once they pass tens of millions of rows; nothing in the schema stops that later.
- **pgSTAC.** `lineage.product` holds the STAC ids and href, and eoAPI serves the catalogue from pgSTAC. Decide whether pgSTAC lives in the same database (one backup, joins across) or its own, and who keeps them in step.
- **Alembic.** These files are the first migration as plain SQL. Port them to an Alembic baseline and keep SQLAlchemy models in step, or generate the models from the database.
- **Sources.** How plumes are clustered into `obs.source` (distance, persistence, asset) is a pipeline decision the schema leaves open.
- **Matching provider plumes.** The distance and time window, and whether a person confirms every match or only the doubtful ones, are matcher settings, not schema. Two providers reporting the same plume each get their own record linked to one plume.
- **Which wind.** Which dataset and height feed the reported rate, per sensor and region, is a recipe parameter. The schema records the choice per estimate; it does not make it.
- **Who keeps the dataset table.** Providers and datasets carry licence terms the public view relies on, so only the owner role edits them for now. A data steward role may be worth adding.
- **Raw-file retention.** Raw deliveries are kept forever by default. A retention rule per dataset, and what happens to products parsed from a deleted file, is still to decide.

(design-geoapps-schema-how-it-was-tested)=
## How it was tested

The nine files load in order into PostgreSQL 16.15 with PostGIS and `btree_gist`, with `ON_ERROR_STOP`. Three seed scripts then checked:

- the exclusion constraint rejects an asset with two operators at once, and allows a change of operator;
- a second reported estimate for a plume is refused, and so is a second accepted attribution for a plume or for a source;
- the notification state machine refuses an illegal move and logs every legal one with its actor and note;
- a stale `lock_version` write is refused, and `lock_version` and `updated_at` move on each update;
- `audit.row_change` records changes with the actor, skips updates that change nothing, and `audit.as_of` returns the earlier row;
- a labeller can change a label's decision but not which candidate it labels, and cannot write a plume or a wind sample;
- a private note is visible to its author and to no one else;
- `app.event` gives the operator at the overpass: a 2025 plume shows the previous operator, a 2026 plume the current one;
- a raw file sent twice is one delivery, a rejected delivery must say why, and a parsed one shows its product and scene in `app.delivery_inbox`;
- a scene must have a product or a dataset, and a scene we hold must have a footprint;
- a provider record cannot be marked matched without a plume, an imported plume cannot carry a detector candidate, and a provider's revision lands in the audit trail;
- one wind sample per plume, dataset and height; a station reading must give its distance; a wind from the south-west reads 216.9 degrees, one from the east 90;
- `public_export` reads `app.public_plume` and is refused on `app.event` and `obs.plume`; a plume known only from a restricted provider is absent from it, and a rate under an attribution licence carries its credit line.

The last check found a bug in the first draft: the views called `infra.operator_at`, which runs with the caller's rights, so `public_export` was refused on its own view. The views now join `asset_role` directly.

:::{admonition} Sources and status
:class: dropdown
From the Claude Doc "Methane campaign: PostgreSQL schema" of 2026-12-07, converted on 8 December 2026.
Every section, table and code block of the doc is here, in its order; the schema diagram, a docs widget, became an SVG file with its own light and dark colours, and now also names the provider, dataset, delivery, external-plume and wind-sample tables the SQL below adds.
Not linked, because their pages are not on this site yet: nothing.
:::

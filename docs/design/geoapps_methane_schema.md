---
title: "Methane campaign: PostgreSQL schema"
subtitle: "Design · geoapps · moved to the geoapps repository"
short_title: "Methane campaign: PostgreSQL schema"
description: "The methane campaign's PostgreSQL schema is designed in the geoapps repository; this page points there and says where the earlier draft's ideas landed."
label: "design-geoapps-schema"
date: 2026-12-11
keywords: ['geoapps', 'PostgreSQL', 'schema', 'methane', 'design']
---

The tables the methane campaign keeps in Postgres are designed where they are built: in geoapps, whose data layer, geoapps-db, is the only code that writes them. Read the [geoapps data model](https://github.com/jejjohnson/geoapps/blob/main/docs/design/03-data-model.md) for the objects, schemas, clocks, provenance, persistence and every table.

This page used to hold a draft of 7 December 2026, a template schema in eight Postgres schemas (`lineage`, `obs`, `ext`, `infra`, `attr`, `ops`, `team`, `audit`). It was retired when geoapps-db became the base (geoapps#1), as group H of the [artifacts migration](#am-group-h) records (AM-D8):

- its patterns (keys, constraints, valid and recorded time, lineage as a graph, people editing rows, roles, views as contracts) are taught in the databases and geo-apps courses, in the plume-watch dropdowns that start from [](xref:geoknowledge#course-databases-plume-watch);
- what geoapps took from it, and what it plans to add (a source's discovery detection, why a look was invalid, the notification state machine), is §13 of the geoapps data model;
- the two flows that write it are the methane campaign's [monitoring flow](xref:geoknowledge#campaign-methane-monitoring) and [training and release](xref:geoknowledge#campaign-methane-training).

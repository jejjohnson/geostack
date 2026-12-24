---
paths:
  - "references/**"
  - ".gitmodules"
  - "pixi.toml"
  - "scripts/capabilities.py"
  - "scripts/dependency_graph.py"
  - "scripts/skill_shelf.py"
  - "scripts/skill_tree.py"
  - "scripts/templates/**"
  - "plugins/**"
  - "skill_tree/**"
  - ".claude-plugin/**"
---

# The submodules, the dependency graph and the skill tree

## The libraries

- Read a submodule for the real API. Change it in its own repository, not here. georeader is never changed ("Boundaries" in `AGENTS.md`).
- A new library is a submodule in its layer's folder, a row in its layer's table in `scripts/capabilities.py` (`UPSTREAM`, `NUMERICS`, `GEOML`, `GEOMODELS`) that lists the root and every public submodule that adds names, a layer and tier in `TIERS` in `scripts/dependency_graph.py`, and a path in `[pypi-options.dependency-overrides]` in `pixi.toml`. A third-party one also joins `READ_ONLY` in `scripts/check_readonly_submodules.py`.
- A runtime dependency goes into `pixi.toml`, conda-forge first and PyPI second, and `pixi.lock` is committed with it.

## The dependency graph

- Each repository, or a group of packages inside one, has a tier and imports only lower tiers. Every library edge counts (extras, lazy and guarded imports) except dev, docs and tutorial groups, and every import is declared.
- A reverse edge is fixed by moving code, never by a re-export. `KNOWN` in `scripts/dependency_graph.py` lists where the graph breaks these rules today and only shrinks.

## After moving a pin or changing one of these scripts

```bash
git submodule update --remote references/<layer>/<name>   # when moving a pin
pixi lock
pixi run capabilities        # docs/api/capabilities*.md
pixi run dependency-graph    # README.md and docs/api/dependency_graph.md
pixi run skill-shelves       # the measured tables of docs/design/skill_tree_*.md
pixi run skill-tree          # .claude-plugin/marketplace.json, and prints the tree
```

Commit the submodule pointer, `pixi.lock` and the generated files together.

## Skills, plugins and contract cards

- `plugins/geostack/` is read by every repository of the stack, so a skill there names no path that exists only here. Skills for work inside this repository are in `.claude/skills/`.
- `skill_tree/cards/` holds the contract cards of libraries that ship none. Each `package.name` a card writes must be public.
- `tests/test_skill_tree.py` holds descriptions, skills and cards to their budgets. `python scripts/skill_tree.py --write <repo>` writes a repository's "Builds on" blocks.
- `scripts/templates/` holds the files the libraries copy. A change there reaches a library only when it takes the new copy.

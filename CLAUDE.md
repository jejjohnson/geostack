# CLAUDE.md

@AGENTS.md

## Claude Code specifics

- **The geostack plugin is not loaded here by default.** Its skills (`review`, `role-ladder`, `data-levels`, `modeling-cycle`, `six-step-cycle`, `three-stacks`, the `repo-*` standards for a library's README, figures, maths reference, tutorials and design docs, and the `style-*` house styles) are in `plugins/geostack/skills/`, and its seven reviewers in `plugins/geostack/agents/`. When one fits the task and is not in your skill list, read its `SKILL.md` from there. To load them all from this checkout, start Claude Code with `claude --plugin-dir plugins/geostack`.
- **Subagents.** Run `reuse-reviewer` and `reproducibility-reviewer` (`.claude/agents/`, both read-only) on a diff that adds code, configs or pipeline stages, once, before the pull request.
- **georeader's guards** are a deny rule and a PreToolUse hook in `.claude/settings.json`. The hook reads Bash commands only: the rule in "Boundaries" also holds for the GitHub MCP tools.

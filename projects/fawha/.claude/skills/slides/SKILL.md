---
name: slides
description: Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies.
argument-hint: "[topic] [slide-count]"
metadata:
  author: claudekit
  version: "1.0.0"
---

# Slides

> **Fawha project override (added 2026-12-01, read this first).**
> - `projects/fawha/tokens.md` (Clean Pantry: ink, white and saffron only; Manrope and Inter) and `projects/fawha/brief-interrogated.md` win over anything this skill suggests. Results are advice; a conflict is reported to Sabbir, not applied.
> - Ask Sabbir before anything that writes token or brand files, installs packages (npm, npx, pip), calls an outside API, or needs an API key.
> - Do not "fix" this skill's scripts on your own when they fail; report the error.
> - Never send client data (prices, names, phone numbers, photos) to an outside service.
> - Use it for the Fawha case study deck, in Clean Pantry tokens. Numbers come from `after/change-report.md`, never invented.



Strategic HTML presentation design with data visualization.

## When to Use

- Marketing presentations and pitch decks
- Data-driven slides with Chart.js
- Strategic slide design with layout patterns
- Copywriting-optimized presentation content

## Subcommands

| Subcommand | Description | Reference |
|------------|-------------|-----------|
| `create` | Create strategic presentation slides | `references/create.md` |

## Script Paths

Script paths in this skill and its `references/` are relative to the directory that contains this SKILL.md, not to the project: `scripts/<file>` is this skill's own `scripts/` folder, and `../<skill>/scripts/<file>` is a sibling sub-skill installed alongside it. Build the full path from that directory (Claude Code reports it as the skill's base directory when the skill loads) and keep the working directory at the project root — the scripts read and write project files such as `docs/brand-guidelines.md`, `assets/design-tokens.json` or `src/` relative to it.

## References (Knowledge Base)

| Topic | File |
|-------|------|
| Layout Patterns | `references/layout-patterns.md` |
| HTML Template | `references/html-template.md` |
| Copywriting Formulas | `references/copywriting-formulas.md` |
| Slide Strategies | `references/slide-strategies.md` |

## Routing

1. Parse subcommand from `$ARGUMENTS` (first word)
2. Load corresponding `references/{subcommand}.md`
3. Execute with remaining arguments

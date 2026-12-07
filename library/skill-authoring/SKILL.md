---
name: skill-authoring
description: create skill author SKILL.md frontmatter agent instructions workflow modular reusable
---
# Skill Authoring

## Workflow
1. Define clear skill trigger scope and name.
2. write valid YAML frontmatter (name and description).
3. author concise actionable workflows and verification checklists.
4. validate structure and encoding.
5. test matching with manager.py.

## When to Use
- Creating reusable custom skills for recurring coding, design, content, or automation workflows
- Refactoring ad-hoc prompts into clean, portable `SKILL.md` bundles

## Core Practices & Standards
- Use lowercase kebab-case `name` (<= 64 chars) matching the parent directory name.
- Keep `description` rich with domain trigger terms so `manager.py` matches tasks accurately.
- Structure instructions cleanly: Workflow, Core Practices, Deliverables/Verification, and explicit tool/safety boundaries.

## Deliverables & Verification Checklist
- [ ] `manager.py validate` passes with zero errors
- [ ] Skill matches intended tasks via `manager.py search`
- [ ] No hardcoded local secrets or brittle machine-only paths

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `skill-creator agent skills template`
- `SKILL.md specification validator`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

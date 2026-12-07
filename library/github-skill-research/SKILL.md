---
name: github-skill-research
description: github skill research discover install audit commit pin agent skills repository search
---
# Github Skill Research

## Workflow
1. Formulate targeted capability keywords.
2. search public GitHub repositories for SKILL.md bundles.
3. inspect repository health, commit SHA, license, and file tree.
4. run security scans for scripts or prompt injection.
5. install commit-pinned bundles safely after review.

## When to Use
- Discovering new specialized agent skills on GitHub for unfamiliar tools, frameworks, or workflows
- Vetting and commit-pinning external SKILL.md bundles before adding them to an agent workspace

## Core Practices & Standards
- Run `manager.py search "<task>" --online` or `github_engine.py inspect <owner/repo> <path>` before installing.
- Prefer repositories with clear licenses, active maintenance, readable SKILL.md instructions, and no hidden executables.
- Never blindly auto-execute downloaded scripts; review warnings and pin exact 40-char commit SHAs via `.install-source.json`.

## Deliverables & Verification Checklist
- [ ] Search queries target concrete capability terms rather than filler words
- [ ] External bundle scanned for shell commands, credential access, and prompt overrides
- [ ] Installed skill recorded with exact repo, path, and commit SHA

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `agent-skills SKILL.md`
- `claude-skills codex-skills`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

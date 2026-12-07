---
name: git-github-workflows
description: git github branch rebase merge pull request pr actions workflow release tag semver issues monorepo
---
# Git Github Workflows

## Workflow
1. Inspect repository status, branch history, and conventions.
2. isolate changes in clean feature branches.
3. write clear atomic commits and PR descriptions.
4. configure GitHub Actions CI checks.
5. verify merges and release tags.

## When to Use
- Managing Git branches, resolving merge/rebase conflicts, or writing PR reviews
- Creating or debugging GitHub Actions CI/CD workflows, releases, and repository automation

## Core Practices & Standards
- Keep commits small, focused, and reversible; never force-push shared main branches.
- Pin third-party GitHub Actions to commit SHAs or trusted major tags and grant minimal `permissions:`.
- Exclude secrets, build artifacts, and local caches via `.gitignore` before committing.

## Deliverables & Verification Checklist
- [ ] `git diff` and `git status` reviewed cleanly before committing
- [ ] CI workflow YAML validates with minimal token permissions
- [ ] Release notes and version tags align with semantic versioning

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `github actions workflow skill`
- `git branching release automation skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

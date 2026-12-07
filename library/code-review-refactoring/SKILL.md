---
name: code-review-refactoring
description: code review refactor clean code solid modularity tech debt maintainability complexity diff audit
---
# Code Review Refactoring

## Workflow
1. Read surrounding context and existing tests.
2. identify correctness, security, and maintainability risks.
3. refactor in small behavior-preserving steps.
4. re-run tests after each step.
5. document rationale clearly.

## When to Use
- Reviewing pull requests or auditing existing codebases for bugs and design issues
- Refactoring messy, duplicated, or tightly coupled code safely without breaking behavior

## Core Practices & Standards
- Ensure existing behavior is locked down by characterization/unit tests before refactoring.
- Prioritize correctness, security, and clarity over personal stylistic nitpicks.
- Separate pure refactors from functional changes so diffs remain easy to review and bisect.

## Deliverables & Verification Checklist
- [ ] Behavior preserved and all tests pass after each refactoring step
- [ ] Cyclomatic complexity and duplication measurably reduced
- [ ] Review comments include concrete actionable fixes

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `code review checklist skill`
- `refactoring clean architecture skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

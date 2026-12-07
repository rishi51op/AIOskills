---
name: testing
description: testing unit integration quality assurance test e2e pytest unittest jest vitest playwright mocking tdd qa coverage
---
# Testing

## Workflow
1. Define expected behavior.
2. create positive and negative tests.
3. run and report results.

## When to Use
- Writing unit, integration, contract, or end-to-end tests for codebases
- Designing QA test plans, edge-case matrices, and regression suites

## Core Practices & Standards
- Test observable behavior and contracts rather than brittle private implementation details.
- Include happy paths, boundary values, invalid inputs, error states, and concurrency/timeouts.
- Keep unit tests fast, isolated, and deterministic with zero hidden external dependencies.

## Deliverables & Verification Checklist
- [ ] Tests fail when the bug/regression is present and pass with the fix
- [ ] No flaky sleeps or uncleaned temporary files/state
- [ ] Exact test command and output recorded

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `testing pytest playwright tdd skill`
- `quality assurance automation skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

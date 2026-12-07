---
name: debugging
description: debugging debug bug fixing errors troubleshooting fix crash stacktrace exception breakpoint profiler root cause analysis logs
---
# Debugging

## Workflow
1. Reproduce error.
2. inspect logs and minimal example.
3. isolate cause.
4. patch and add regression tests.

## When to Use
- Diagnosing crashes, wrong outputs, flaky behavior, build failures, or runtime exceptions
- Isolating root causes in backend, frontend, scripts, or environment configurations

## Core Practices & Standards
- Reproduce the failure reliably with a minimal test case before changing production code.
- Read the full stack trace, logs, and recent diffs instead of guessing symptoms.
- Fix the root cause rather than masking errors, and add a regression test proving the fix.

## Deliverables & Verification Checklist
- [ ] Minimal reproduction confirms the bug before the fix and passes after
- [ ] Root cause is documented clearly without introducing unrelated regressions
- [ ] All existing tests continue to pass

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `debugging root cause analysis skill`
- `troubleshooting logs profiler skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

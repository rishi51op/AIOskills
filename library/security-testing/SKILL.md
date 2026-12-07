---
name: security-testing
description: bug hunting security audit vulnerability testing pentest owasp appsec threat model sast dast code review
---
# Security Testing

## Workflow
1. Confirm explicit scope and authorization.
2. use non-destructive checks.
3. document evidence, risk and remediation.
4. avoid accessing third-party data.

## When to Use
- Auditing owned applications, APIs, configs, or authorized bug bounty targets
- Identifying misconfigurations, injection flaws, broken auth, or dependency vulnerabilities

## Core Practices & Standards
- Confirm explicit scope, target boundaries, and rules of engagement before testing.
- Prefer static review and non-destructive proof-of-concept verification over intrusive payloads.
- Report each finding with severity, reproduction steps, impact, and concrete remediation.

## Deliverables & Verification Checklist
- [ ] Written authorization and exact scope verified
- [ ] No third-party data accessed or modified
- [ ] Remediation verified with regression tests or config checks

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `security audit owasp skill`
- `appsec vulnerability review skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

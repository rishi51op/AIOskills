---
name: cybersecurity-hardening
description: cybersecurity defense hardening owasp secrets encryption tls headers csp iam threat modeling secure coding
---
# Cybersecurity Hardening

## Workflow
1. Map assets, entry points, and trust boundaries.
2. eliminate common vulnerability classes (OWASP Top 10).
3. harden auth, headers, dependencies, and secrets.
4. enable audit logging.
5. verify fixes via automated checks.

## When to Use
- Hardening web apps, APIs, servers, CI pipelines, or developer environments
- Implementing secure authentication, password hashing, encryption, and secret hygiene

## Core Practices & Standards
- Hash passwords with Argon2id/bcrypt, enforce HTTPS/HSTS, and configure strict CORS/CSP headers.
- Scan dependencies for known CVEs, lock versions, and rotate any accidentally exposed tokens immediately.
- Apply defense-in-depth: input validation, least privilege, rate limiting, and tamper-evident logs.

## Deliverables & Verification Checklist
- [ ] No secrets in repository, logs, or client bundles
- [ ] Security headers, auth checks, and dependency audits verified
- [ ] Threat model covers highest-impact abuse scenarios

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `cybersecurity secure coding skill`
- `owasp hardening checklist skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

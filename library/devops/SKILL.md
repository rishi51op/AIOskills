---
name: devops
description: devops deployment docker cloud ci cd compose kubernetes github actions nginx systemd deploy staging rollback monitoring
---
# Devops

## Workflow
1. Inspect environment.
2. define repeatable deployment.
3. test in staging.
4. plan rollback.

## When to Use
- Containerizing apps, building CI/CD pipelines, automating deployments, or configuring servers
- Managing environment variables, health checks, logs, and rollback procedures

## Core Practices & Standards
- Pin base images and dependencies, use multi-stage Docker builds, and run containers as non-root.
- Keep secrets out of git history and Docker layers; inject them securely at runtime.
- Automate health checks, zero-downtime or staged rollouts, and verified rollback paths.

## Deliverables & Verification Checklist
- [ ] Fresh build and deployment tested in staging or local container environment
- [ ] Health checks, structured logs, and alerts verified
- [ ] Rollback command/procedure documented and tested

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `devops docker cicd skill`
- `deployment automation skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

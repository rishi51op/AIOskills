---
name: automation
description: automation workflow scripts productivity cron batch scheduling zapier n8n cli bots file processing repetitive tasks
---
# Automation

## Workflow
1. Map inputs and outputs.
2. handle failure and retries.
3. test dry run before actions.

## When to Use
- Automating repetitive file, data, browser, notification, or developer workflows
- Building resilient unattended scripts with logging, retries, and dry-run modes

## Core Practices & Standards
- Support a `--dry-run` flag and idempotent execution so reruns never duplicate or corrupt data.
- Handle transient failures with bounded retries/backoff and clear exit codes.
- Log every action with timestamps and keep credentials strictly in environment variables or secret stores.

## Deliverables & Verification Checklist
- [ ] Dry-run output verified before executing destructive or external actions
- [ ] Idempotency confirmed on repeated runs
- [ ] Error handling and notifications behave cleanly on failure

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `workflow automation python scripts skill`
- `productivity cli automation skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

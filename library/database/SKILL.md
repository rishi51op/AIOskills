---
name: database
description: database sql mongodb storage migration mysql postgresql sqlite redis schema indexing orm migrations queries transactions
---
# Database

## Workflow
1. Design schema.
2. validate queries.
3. backup before migration.
4. test performance.

## When to Use
- Designing relational/NoSQL schemas, writing complex SQL queries, or optimizing slow tables
- Planning safe schema migrations, backups, and indexing strategies

## Core Practices & Standards
- Normalize transactional schemas appropriately, enforce foreign keys/constraints, and index real query patterns.
- Always use parameterized queries to eliminate SQL injection.
- Take verified backups and test reversible up/down migrations before touching production data.

## Deliverables & Verification Checklist
- [ ] EXPLAIN / query plans checked for full table scans on hot paths
- [ ] Migrations are idempotent or safely reversible with backup verified
- [ ] Constraints, transactions, and null handling cover edge cases

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `database sql optimization skill`
- `postgres mysql migrations skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

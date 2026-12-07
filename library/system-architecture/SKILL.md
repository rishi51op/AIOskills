---
name: system-architecture
description: architecture distributed systems microservices monolith caching queues event-driven scalability adr
---
# System Architecture

## Workflow
1. Clarify functional and non-functional requirements (scale, latency, budget).
2. evaluate architectural patterns and trade-offs.
3. map components, data flow, and failure modes.
4. document decisions in ADRs.
5. validate bottlenecks with prototypes.

## When to Use
- Designing scalable backend systems, real-time apps, or multi-service architectures
- Deciding between monolith vs microservices, SQL vs NoSQL, caching, and async queues

## Core Practices & Standards
- Start with the simplest architecture (e.g., modular monolith) that meets real load before adding distributed complexity.
- Design explicitly for failure: timeouts, retries with jitter, circuit breakers, idempotency, and backpressure.
- Capture key trade-offs and rejected options in short Architecture Decision Records (ADRs).

## Deliverables & Verification Checklist
- [ ] Latency, throughput, storage, and cost envelopes estimated
- [ ] Single points of failure and recovery strategies identified
- [ ] Clear component and data-flow diagram documented

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `system design architecture skill`
- `distributed systems adr skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

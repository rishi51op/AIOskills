---
name: performance-optimization
description: performance profiling benchmark latency memory cpu lighthouse core web vitals caching bottleneck tuning
---
# Performance Optimization

## Workflow
1. Establish reproducible baseline metrics.
2. profile CPU, memory, I/O, network, or SQL queries to find real bottlenecks.
3. optimize the highest-impact hotspot first.
4. re-benchmark under identical conditions.
5. verify no functional regressions.

## When to Use
- Speeding up slow code, high memory usage, sluggish web pages, or overloaded databases
- Optimizing Core Web Vitals, bundle sizes, API p95 latency, or batch job throughput

## Core Practices & Standards
- Never optimize blindly—measure first with real profilers (`cProfile`, flamegraphs, Chrome DevTools, `EXPLAIN ANALYZE`).
- Fix algorithmic complexity and N+1 queries before micro-tuning syntax.
- Watch cache invalidation complexity and memory trade-offs whenever introducing caching.

## Deliverables & Verification Checklist
- [ ] Before-and-after benchmarks recorded under matching workload
- [ ] Correctness and output equivalence verified after optimization
- [ ] Resource ceilings (RAM/CPU/network) confirmed

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `performance profiling optimization skill`
- `web vitals latency tuning skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

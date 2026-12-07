---
name: data-engineering
description: data engineering etl elt pipeline polars spark airflow dbt parquet jsonl streaming warehouse data quality
---
# Data Engineering

## Workflow
1. Define source schemas, SLAs, and target data models.
2. implement idempotent partitioned ingestion and transforms.
3. add schema and quality assertions.
4. handle backfills and late-arriving records.
5. monitor pipeline runtimes and row counts.

## When to Use
- Building ETL/ELT pipelines, batch/streaming processors, or analytical data warehouses
- Converting large CSV/JSON feeds into clean Parquet/SQL tables with quality checks

## Core Practices & Standards
- Design every pipeline step to be idempotent and replayable by partition/date without duplicating rows.
- Enforce explicit schemas, null/uniqueness assertions, and dead-letter handling for malformed records.
- Use columnar formats (Parquet) and vectorized engines (Polars/DuckDB/Spark) for large datasets.

## Deliverables & Verification Checklist
- [ ] Row counts, schema checks, and duplicate checks pass end-to-end
- [ ] Backfill/rerun produces identical target output
- [ ] Memory usage and runtime scale cleanly with data growth

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `data engineering etl dbt skill`
- `polars duckdb pipeline skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

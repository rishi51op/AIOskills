---
name: ai-machine-learning
description: ai machine learning model training inference llm ml deep pytorch tensorflow scikit-learn fine-tuning evaluation embeddings nlp vision
---
# Ai Machine Learning

## Workflow
1. Define metrics and baseline.
2. inspect datasets.
3. avoid leakage.
4. evaluate and document limitations.

## When to Use
- Building, training, evaluating, or deploying classical ML, deep learning, or LLM systems
- Designing feature pipelines, benchmarks, and inference optimization

## Core Practices & Standards
- Split train/validation/test data strictly before scaling or feature engineering to prevent leakage.
- Establish a simple baseline first and evaluate on task-appropriate metrics (F1, PR-AUC, latency, cost).
- Document dataset biases, failure modes, hardware requirements, and reproducibility seeds.

## Deliverables & Verification Checklist
- [ ] Zero data leakage between training and evaluation splits
- [ ] Baseline comparison and metric trade-offs recorded
- [ ] Model artifacts, seeds, and inference dependencies are reproducible

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `machine learning pytorch evaluation skill`
- `llm training inference skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

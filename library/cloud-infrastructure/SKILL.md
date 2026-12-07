---
name: cloud-infrastructure
description: cloud aws gcp azure render vercel cloudflare terraform iac serverless dns tls ssl networking cost
---
# Cloud Infrastructure

## Workflow
1. Define workload, region, and budget constraints.
2. express infrastructure declaratively (IaC) where possible.
3. enforce least-privilege IAM and TLS.
4. configure observability and budget alerts.
5. verify teardown and failover.

## When to Use
- Deploying applications to Render, Vercel, Cloudflare, AWS, GCP, or Azure
- Writing Terraform/IaC configs, setting up custom domains/TLS, or optimizing cloud spend

## Core Practices & Standards
- Enforce least-privilege IAM roles, private networking for databases, and HTTPS/TLS everywhere.
- Tag all cloud resources, configure billing alerts, and avoid idle oversized instances.
- Store infrastructure config in version control and plan state/secrets backup cleanly.

## Deliverables & Verification Checklist
- [ ] TLS certificates, DNS records, and health checks verified
- [ ] Least-privilege permissions and secret injection confirmed
- [ ] Cost estimate and rollback/destroy path documented

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `cloud terraform aws gcp skill`
- `deployment render cloudflare skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

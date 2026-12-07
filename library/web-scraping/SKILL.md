---
name: web-scraping
description: web scraping crawling extraction parsing beautifulsoup playwright scrapy selenium html json rss rate limit
---
# Web Scraping

## Workflow
1. Prefer public APIs.
2. respect access restrictions and rate limits.
3. validate extracted data.

## When to Use
- Collecting structured public data from websites, feeds, or public endpoints
- Parsing HTML/XML/JSON into clean CSV, JSONL, or database tables

## Core Practices & Standards
- Prefer official public APIs or RSS/data exports before scraping HTML pages.
- Respect robots.txt, terms of service, authentication boundaries, and polite rate limits/caching.
- Validate extracted schemas, handle missing selectors gracefully, and log skipped records.

## Deliverables & Verification Checklist
- [ ] Target source permissions and rate limits respected
- [ ] Extracted dataset validated for completeness, encoding, and duplicates
- [ ] Parser survives minor missing fields without crashing

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `web scraping playwright scrapy skill`
- `html data extraction skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

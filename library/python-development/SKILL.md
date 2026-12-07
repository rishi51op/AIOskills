---
name: python-development
description: python py python3 venv pip pyproject pytest asyncio typing dataclasses fastapi django flask scripts
---
# Python Development

## Workflow
1. Set up isolated environment and Python 3.10+ structure.
2. design typed modular functions and classes.
3. handle errors and UTF-8 I/O explicitly.
4. write pytest or unittest coverage.
5. lint and verify execution.

## When to Use
- Writing Python applications, CLI utilities, automation scripts, APIs, or data tools
- Upgrading, typing, packaging, or debugging Python 3.10+ codebases

## Core Practices & Standards
- Use `pathlib.Path`, explicit `encoding='utf-8'` for file I/O (critical on Windows), and type annotations.
- Prefer Python standard library when lightweight portability matters; pin external deps cleanly in `pyproject.toml` or `requirements.txt`.
- Avoid bare `except:`, mutable default arguments, and global mutable state.

## Deliverables & Verification Checklist
- [ ] Code runs cleanly on target Python version with zero syntax/import errors
- [ ] Automated unit tests pass for normal and edge cases
- [ ] File paths and encodings work across Windows and Linux/macOS

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `python best practices coding skill`
- `fastapi django pytest skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

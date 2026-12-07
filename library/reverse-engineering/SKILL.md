---
name: reverse-engineering
description: reverse engineering reserve binary analysis interoperability disassembly decompiler elf pe apk protocol format inspection ghidra radare2
---
# Reverse Engineering

## Workflow
1. Confirm authorization and scope.
2. inspect file formats and behavior in isolation.
3. document findings without bypassing access controls.

## When to Use
- Analyzing legacy file formats, proprietary protocols, crash dumps, or authorized binaries
- Documenting interoperability behavior or recovering lost specifications

## Core Practices & Standards
- Verify written authorization and legal/licensing scope before analyzing any artifact.
- Run untrusted binaries or parsers strictly inside isolated sandboxes/VMs with no network access.
- Document structures, offsets, and state machines cleanly without bypassing DRM or access controls.

## Deliverables & Verification Checklist
- [ ] Authorization and scope are explicitly confirmed
- [ ] Analysis performed in an isolated environment
- [ ] Findings are reproducible with byte offsets, hashes, or traces

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `reverse engineering binary analysis skill`
- `protocol file format analysis skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

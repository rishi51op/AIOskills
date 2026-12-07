---
name: linux-shell-scripting
description: linux bash sh zsh powershell ps1 windows cli cmd ssh permissions systemd cron grep awk sed
---
# Linux Shell Scripting

## Workflow
1. Identify target shell and OS environment.
2. write defensive scripts with strict error handling.
3. quote variables and handle spaces in paths safely.
4. test with dry-run inputs.
5. document usage and exit codes.

## When to Use
- Writing Bash/Zsh scripts on Linux/macOS or PowerShell scripts on Windows
- Automating CLI tasks, server administration, SSH operations, or cross-platform developer tooling

## Core Practices & Standards
- Use `set -euo pipefail` in Bash and `$ErrorActionPreference = 'Stop'` in PowerShell.
- Always double-quote file paths and variables to avoid word-splitting or glob injection bugs.
- Avoid parsing `ls` output or running destructive `rm -rf` without path validation.

## Deliverables & Verification Checklist
- [ ] Passes `shellcheck` (Bash) or `PSScriptAnalyzer` (PowerShell) when available
- [ ] Handles paths with spaces and missing arguments gracefully
- [ ] Exit codes and usage help verified

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `bash shell scripting skill`
- `powershell windows automation skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.

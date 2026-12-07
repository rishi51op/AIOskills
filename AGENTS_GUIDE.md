# Multi-Agent Setup & Usage Guide

`universal-skill-manager` runs on **Python 3.10+** using only the Python standard library (zero `pip install` needed).

## Supported Agent Profiles (`--agent`)

| Profile | Default Workspace Skill Folder |
| :--- | :--- |
| `antigravity` | `.agents/skills` |
| `codex` | `.agents/skills` |
| `claude-code` | `.claude/skills` |
| `gemini-cli` | `.gemini/skills` |
| `cursor` | `.cursor/skills` |
| `grok-build` | `.grok/skills` |
| `opencode` | `.opencode/skills` |
| `generic` | `.agents/skills` |
| `windsurf` | `.windsurf/skills` |
| `copilot` | `.github/skills` |
| `cline` | `.cline/skills` |
| `roo-code` | `.roo/skills` |
| `continue` | `.continue/skills` |
| `all` | Installs into all unique skill roots above |

Use `--root /custom/skills/path` to override the profile path at any time.

## Windows (PowerShell) Quick Start

```powershell
# Bootstrap the skill manager into your project
python "C:\path\to\universal-skill-manager\manager.py" --agent antigravity --workspace "C:\path\to\project" bootstrap

# Ensure and apply skills for a coding task
python "C:\path\to\universal-skill-manager\manager.py" --agent antigravity --workspace "C:\path\to\project" apply "build php mysql speed test website with security hardening"

# Optional: Set GITHUB_TOKEN in the current session to raise GitHub API limits from 60 to 5,000 req/hr
$env:GITHUB_TOKEN = "ghp_your_token_here"
python "C:\path\to\universal-skill-manager\manager.py" --agent antigravity --workspace "C:\path\to\project" ensure "django rest api" --online --apply
```

## Linux / macOS Quick Start

```bash
python3 /path/to/universal-skill-manager/manager.py --agent all --workspace /path/to/project bootstrap
python3 /path/to/universal-skill-manager/manager.py --agent claude-code --workspace /path/to/project apply "debug python asyncio websocket server" --online
```

## Customizing GitHub Skill Discovery (`registry.json`)

Edit `registry.json` to:
- Add trusted team or community GitHub repos (`"owner/repo"`) inside `"custom_repos"` so they are always included in `--online` discovery.
- Add extra `"search_templates"` using `{terms}` as the placeholder.
- Add domain-specific `"synonyms"` so shorthand terms (e.g., `"k8s"`, `"py"`, `"ts"`, `"yt"`) route directly to your preferred skills.

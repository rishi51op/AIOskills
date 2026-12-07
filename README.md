# Universal Skill Manager
Python 3.10+, standard library only. No credentials required.
From extracted folder:

    python manager.py --agent all --workspace /path/to/project bootstrap
    python manager.py --agent all --workspace /path/to/project ensure "video editing youtube script SEO"
    python manager.py --agent codex --workspace /path/to/project ensure "debug python" --online
    python manager.py catalog

Windows: replace /path/to/project with a quoted Windows path. --root overrides profile paths. Profiles are workspace defaults, not guarantees for every client version. Generic agents can read SKILL.md manually. Web chat clients without local filesystem access cannot use this installer directly. The library is authored workflow guidance, not actual video editors or other tools. Install necessary external applications separately after review. Online discovery uses anonymous public GitHub REST requests, subject to limits. Only one qualifying external bundle per invocation; scanner is heuristic and may miss malicious content. External bundles containing scripts or suspicious instructions are not auto-installed. Existing folders are never overwritten. No background monitoring or autonomous execution. The original github_engine.py also provides interactive inspection and managed removal; its interactive mode requires human review. Use only authorized security testing and reverse engineering.

---

## Extended Capabilities (v2 Additive Upgrade — Zero Removals)

All original files, commands, agent profiles, and all 32 original library skills are preserved intact. The following capabilities and skills were added on top:

### What Was Added
- **54 Total Built-In Skills (32 original enriched + 22 new):** Full coverage for software engineering, Python, JavaScript/TypeScript, PHP/Laravel/WordPress, Systems (Rust/Go/C/C++), Backend API Design, System Architecture, Git & GitHub Workflows, Code Review & Refactoring, Performance Optimization, Cloud Infrastructure, Linux/Windows Shell Scripting, Prompt & AI Agents (MCP/RAG), Cybersecurity Hardening, Technical Documentation, Desktop GUI, Blockchain/Web3, Data Engineering, Networking/Protocols, Math/Algorithms/DSA, Social Media Content, GitHub Skill Research, and Skill Authoring.
- **Apply Skills Directly (`skill_applier.py` & `manager.py apply`):** Compiles all matched local + GitHub-installed `SKILL.md` files into a single structured Execution Brief (Markdown or JSON).
- **Upgraded GitHub Research (`github_engine.py` & `registry.json`):** Optional `GITHUB_TOKEN` / `GH_TOKEN` support (zero credentials still works by default), `inspect` command for safe dry-run bundle review, `rate-limit` status check, custom repo bookmarks in `registry.json`, stemming + 110+ coding/domain synonyms, and separation of plain documentation links (`https://`) from high-risk security warnings (use `--strict` for strict blocking).
- **Validation, Diagnostics & Tests (`validator.py`, `tests/test_skill_manager.py`):** Verify frontmatter, UTF-8 encoding, `catalog.json` ↔ `library/` sync, workspace health (`validate`, `doctor`), and run the full offline unit test suite (`python -m unittest discover -s tests`).
- **Expanded Agent Profiles (13 total):** Original 8 (`antigravity`, `codex`, `claude-code`, `gemini-cli`, `cursor`, `grok-build`, `opencode`, `generic`) plus `windsurf`, `copilot`, `cline`, `roo-code`, and `continue`.

### New Quick-Start Commands

    # 1. Run health check & validate all 54 local skills
    python manager.py doctor
    python manager.py validate

    # 2. Match, install, and compile an Execution Brief for any coding or multi-domain task
    python manager.py --agent antigravity --workspace /path/to/project apply "build python fastapi backend with docker and pytest"
    python manager.py --agent all --workspace /path/to/project ensure "react typescript socketio multiplayer game" --online --apply

    # 3. Search, inspect, and install a specific GitHub skill safely (commit-pinned)
    python manager.py search "nextjs tailwind" --online
    python github_engine.py inspect owner/repo path/to/SKILL.md
    python manager.py --agent antigravity --workspace /path/to/project install-github owner/repo path/to/SKILL.md

    # 4. Inspect any local/installed skill or create a new custom skill
    python manager.py info python-development
    python manager.py --workspace /path/to/project create my-custom-workflow --description "custom deployment checklist" --steps "Check env; Run tests; Deploy"

    # 5. Check GitHub API quota & run offline unit tests
    python github_engine.py rate-limit
    python -m unittest discover -s tests -v

See `AGENTS_GUIDE.md` for Windows PowerShell & multi-agent setup details and `CHANGELOG.md` for the complete list of additions.

## GitHub prefix search (v3)

```sh
python manager.py --agent codex --workspace . "github: video editing"
python manager.py --agent all github "youtube seo"
python manager.py github "animation" --list-only --json
```

Choose `1,3` to install selected bundles, `i 2` to inspect, `all` to select all, or `0` to cancel. Selected bundles are commit-pinned and scanned; high-risk findings block installation. Existing skills are not overwritten. Public GitHub REST API works without a key, subject to rate limits. Chat hosts should present choices and preserve exact commit/path for follow-up installation. No downloaded code is executed. Only repositories with matching SKILL.md bundles are offered.

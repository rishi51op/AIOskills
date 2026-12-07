# Changelog

## v2.0.0 — Additive Upgrade (Zero Removals)

### Preserved Strictly Intact
- All 6 original root files (`README.md`, `SKILL.md`, `catalog.json`, `manager.py`, `github_engine.py`, `build.py`).
- All 32 original skills in `library/`, keeping original folder names, original keywords, original numbered workflow steps, and original safety footer.
- All 8 original agent profiles (`antigravity`, `codex`, `claude-code`, `gemini-cli`, `cursor`, `grok-build`, `opencode`, `generic`) and all original CLI commands (`bootstrap`, `catalog`, `list`, `ensure`, `search`, `install`, `remove`).

### Added
- **22 new skills** (54 total in `library/` & `catalog.json`): `github-skill-research`, `skill-authoring`, `python-development`, `javascript-typescript`, `backend-api-design`, `systems-programming`, `php-laravel-wordpress`, `git-github-workflows`, `code-review-refactoring`, `system-architecture`, `cloud-infrastructure`, `linux-shell-scripting`, `prompt-ai-agents`, `cybersecurity-hardening`, `performance-optimization`, `technical-documentation`, `desktop-gui-development`, `blockchain-web3`, `data-engineering`, `networking-protocols`, `math-algorithms-dsa`, `social-media-content`.
- **Enriched all 32 original skills** with *When to Use*, *Core Practices & Standards*, *Deliverables & Verification Checklist*, and *GitHub Skill Research Queries*.
- **New modules:** `skill_applier.py`, `validator.py`, `registry.json`, `AGENTS_GUIDE.md`, `CHANGELOG.md`, and `tests/test_skill_manager.py`.
- **New CLI commands:** `apply`, `info`, `install-github`, `create`, `validate`, `doctor`, `remove` in `manager.py`; `inspect` and `rate-limit` in `github_engine.py`; `--check` in `build.py`.
- **Reliability & cross-platform fixes:** Explicit UTF-8 I/O everywhere (Windows safe), optional `GITHUB_TOKEN`/`GH_TOKEN` support with clear rate-limit diagnostics, warning severity partitioning (`high_risk` vs plain `https://` doc links), synonym + stem matching, and full-package bundling in `bootstrap`.
- **5 additional agent profiles:** `windsurf`, `copilot`, `cline`, `roo-code`, `continue`.

## v3
- Added prefix-based interactive GitHub skill discovery and selection.
- Added repository license and update metadata.

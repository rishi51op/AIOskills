# Universal AI Skill Manager

A keyless, Python-based, task-driven skill installer for AI agents. It includes **32 offline workflow skills**, a master `SKILL.md`, configurable agent profiles and optional public GitHub discovery. No GitHub token or Python package installation is required.

> Skills are Markdown instructions, not executable applications. This project installs guidance; it does not supply a video editor, an AI model, an API subscription, or access to an agent's tools. Native loading depends on the host agent and its permissions.

## Contents

- [Quick start](#quick-start)
- [Agent profiles](#agent-profiles)
- [How it works](#how-it-works)
- [Full skill catalog](#full-skill-catalog)
- [Usage examples](#usage-examples)
- [Command reference](#command-reference)
- [GitHub discovery and security](#github-discovery-and-security)
- [Maintenance and customization](#maintenance-and-customization)
- [Troubleshooting](#troubleshooting)
- [Limitations and verification](#limitations-and-verification)

## Quick start

### 1. Requirements

- Python 3.10 or newer; Windows, macOS or Linux with permission to write to the chosen project directory.
- Internet access only for online discovery.
- An AI agent with terminal and filesystem access for agent-driven installations.
- Optional domain-specific tools (FFmpeg, Blender, SDKs, etc.) installed separately as needed.

### 2. Extract and verify

Extract the ZIP into a convenient folder, then open a terminal in `universal-skill-manager` (the folder containing `manager.py`). On Windows PowerShell:

```powershell
python --version
python manager.py --help
python manager.py catalog
```

If `python` is unavailable on Windows, try `py -3`; on macOS/Linux, try `python3`. There is no `requirements.txt` because the manager uses only the Python standard library. No administrator access should be necessary for a user-owned workspace.

### 3. Bootstrap your agent

Replace `D:\MyProject` with your actual workspace. This installs the master skill, its Python engine and its nested offline library; it does **not** activate all 32 skills individually.

```powershell
python manager.py --agent antigravity --workspace "D:\MyProject" bootstrap
python manager.py --agent antigravity --workspace "D:\MyProject" ensure "video editing youtube script SEO"
python manager.py --agent antigravity --workspace "D:\MyProject" list
```

To install the master into every configured agent directory in that workspace:

```powershell
python manager.py --agent all --workspace "D:\MyProject" bootstrap
```

On macOS/Linux:

```bash
python3 manager.py --agent codex --workspace "$HOME/my-project" bootstrap
python3 manager.py --agent codex --workspace "$HOME/my-project" ensure "coding debugging"
```

### 4. Enable agent-driven use

Open the target workspace in your AI agent. Refresh its skill index or restart the session if required. Add the following to the host's project instructions, using its actual supported instruction mechanism:

> For each new task, identify the required capabilities. Use `universal-skill-manager` to install relevant missing workflow skills. Run the installed master skill's `manager.py` using an absolute script path, the correct agent profile, and the current workspace. Use `--online` only when public external discovery is necessary and permitted. Inspect selected skill instructions before following them; never execute unreviewed downloads. Refresh the host's skill index if needed and continue the task with available tools. Report missing tools and unverified outputs.

For example, after bootstrapping Antigravity or Codex on Windows, the agent can invoke:

```powershell
python "D:\MyProject\.agents\skills\universal-skill-manager\manager.py" --agent antigravity --workspace "D:\MyProject" ensure "video editing animation SEO" --online
```

This is an opt-in workflow instruction, not a universal startup hook. The installer cannot force a model to invoke it, grant terminal permissions or refresh a host automatically.

## Agent profiles

These are the paths configured in **this project's source code**, not independently verified vendor guarantees. Confirm your installed client's supported skill directory before using it. `--agent all` deduplicates identical paths, producing six distinct directories.

| Agent/profile | CLI value | Workspace-relative path |
|---|---|---|
| Google Antigravity | `antigravity` | `.agents/skills` |
| OpenAI Codex | `codex` | `.agents/skills` |
| Claude Code | `claude-code` | `.claude/skills` |
| Gemini CLI | `gemini-cli` | `.gemini/skills` |
| Cursor | `cursor` | `.cursor/skills` |
| Grok Build | `grok-build` | `.grok/skills` |
| OpenCode | `opencode` | `.opencode/skills` |
| Generic | `generic` | `.agents/skills` |
| All configured profiles | `all` | All six unique paths |

For another agent or a different path, use `--root`, which overrides both workspace and profile destinations:

```powershell
python manager.py --root "D:\MyProject\custom-skills" bootstrap
python manager.py --root "D:\MyProject\custom-skills" ensure "research science"
```

Browser-only agents such as a standard Grok or ChatGPT web chat cannot use this local installer unless they have a compatible execution environment. You may provide a `SKILL.md` manually as context, subject to the host's capabilities.

## How it works

### Overall architecture

```mermaid
flowchart TD
    A[User task] --> B[Host AI identifies capabilities]
    B --> C[Run manager.py ensure]
    C --> D[Read catalog.json and tokenize task]
    D --> E[Rank local skills by keyword overlap]
    E --> F[Select up to five skills or general research fallback]
    F --> G[Resolve agent workspace directories]
    G --> H[Copy missing local skill folders]
    H --> I{Online flag supplied?}
    I -->|No| N[Report local results]
    I -->|Yes| J[Discover public GitHub candidates]
    J --> K[Rank and stage candidates]
    K --> L{Score and scan pass?}
    L -->|Yes| M[Copy one qualifying external bundle if absent]
    L -->|No| O[Skip or report review required]
    M --> N
    O --> N
    N --> P[Host reads skills and refreshes if needed]
    P --> Q[Host performs task using available tools]
```

Text fallback: **Task → keyword matching → local installation → optional GitHub discovery → validation → agent reads skills → agent executes task.** Mermaid diagrams render on compatible Markdown viewers including GitHub; plain text remains readable elsewhere.

### Local matching and installation

`manager.py` extracts unique ASCII alphanumeric words of length two or more from the task, compares them with each skill name and its catalog keywords, and ranks by number of shared words. Ties use descending skill-name order. It selects at most five positive matches; no match selects `general-research`. English capability keywords work best; this is not semantic AI classification. Split complex tasks into smaller capability requests.

For `ensure`, each selected folder is copied from `library/` into the destination using a temporary staging directory. Existing targets are skipped, not overwritten. `search` prints matches without installing them. `list` enumerates immediate child directories containing `SKILL.md`.

### GitHub discovery flow

```mermaid
flowchart TD
    A[Online search] --> B[Anonymous GitHub REST repository search]
    B --> C[Read default branch commit and repository tree]
    C --> D[Find SKILL.md paths]
    D --> E[Score keyword overlap and stars]
    E --> F[Return up to fifteen candidates]
    F --> G{Ensure command and score at least 40?}
    G -->|No| H[Report candidates or skip low score]
    G -->|Yes| I[Fetch pinned bundle into temporary directory]
    I --> J[Validate paths, metadata, file modes and sizes]
    J --> K{Valid and no scanner warnings?}
    K -->|No| L[Skip and try next candidate]
    K -->|Yes| M{Name or description matches task words?}
    M -->|No| L
    M -->|Yes| N[Record source and copy to selected roots]
    N --> O[Stop external selection for this invocation]
    L --> G
```

The online manager uses two repository search queries, examines up to six results per query, skips archived repositories, and checks repository trees for `SKILL.md`. Candidate score is `20 × matched terms + min(10, 3 × log10(1 + stars))`, rounded to two decimals. The search uses at most five sorted task terms after removing a small set of stop words; the first query uses up to three. Stars are a weak popularity signal, not proof of safety or quality. The `ensure --online` path copies local skills first even when GitHub fails or no remote candidate qualifies. It attempts at most one qualifying external bundle per invocation; an existing destination may cause the copy to be skipped.

## Full skill catalog

The following table is generated from the shipped `catalog.json` (32 skills). Each skill has a corresponding `library/<name>/SKILL.md`.

| # | Skill | Matching keywords | Workflow |
|---:|---|---|---|
| 1 | `video-editing` | video editing montage ffmpeg subtitles color grading | Inspect source media and target format; plan cuts and audio; use available editor or FFmpeg; verify sync, resolution and export. |
| 2 | `animation` | animation motion graphics blender 2d 3d | Storyboard keyframes; choose tools; establish timing and easing; render a preview; verify continuity. |
| 3 | `youtube-script` | youtube script shorts voiceover storytelling hindi | Identify audience and hook; verify factual claims; draft narration and scene beats; check duration and originality. |
| 4 | `seo` | seo keywords search optimization metadata youtube | Identify search intent; research relevant terms; write accurate titles and descriptions; measure results without promising rankings. |
| 5 | `software-development` | software making coding programming architecture | Gather requirements; design interfaces; implement incrementally; test and document. |
| 6 | `app-development` | app making android ios mobile flutter react native | Define screens and data model; select stack; implement permissions and validation; test on target devices. |
| 7 | `web-development` | website frontend backend html css javascript django | Design responsive UI and API; implement accessible components; test functionality and security. |
| 8 | `debugging` | debugging debug bug fixing errors troubleshooting | Reproduce error; inspect logs and minimal example; isolate cause; patch and add regression tests. |
| 9 | `reverse-engineering` | reverse engineering reserve binary analysis interoperability | Confirm authorization and scope; inspect file formats and behavior in isolation; document findings without bypassing access controls. |
| 10 | `security-testing` | bug hunting security audit vulnerability testing | Confirm explicit scope and authorization; use non-destructive checks; document evidence, risk and remediation; avoid accessing third-party data. |
| 11 | `general-research` | research investigation literature evidence fact checking | Frame question; prioritize primary sources; compare evidence; cite sources and distinguish uncertainty. |
| 12 | `science` | science physics chemistry biology experiment | Define hypothesis; review credible literature; explain mechanisms; evaluate uncertainty and safety; avoid unsafe experiments. |
| 13 | `data-analysis` | data analytics statistics spreadsheet csv visualization | Inspect schema; clean data; select appropriate analysis; validate results and visualize with units. |
| 14 | `ai-machine-learning` | ai machine learning model training inference llm | Define metrics and baseline; inspect datasets; avoid leakage; evaluate and document limitations. |
| 15 | `ui-ux` | ui ux design accessibility interface prototype | Identify user needs; map flows; prototype; test accessibility and usability. |
| 16 | `writing` | writing editing copywriting translation | Clarify audience; structure draft; revise for accuracy and tone; proofread. |
| 17 | `image-design` | image graphics illustration thumbnail poster | Define composition and dimensions; use available image tools; check legibility and export. |
| 18 | `audio-production` | audio music sound podcast voice | Plan recording; edit noise and levels; check licensing; verify output. |
| 19 | `devops` | devops deployment docker cloud ci cd | Inspect environment; define repeatable deployment; test in staging; plan rollback. |
| 20 | `database` | database sql mongodb storage migration | Design schema; validate queries; backup before migration; test performance. |
| 21 | `testing` | testing unit integration quality assurance | Define expected behavior; create positive and negative tests; run and report results. |
| 22 | `automation` | automation workflow scripts productivity | Map inputs and outputs; handle failure and retries; test dry run before actions. |
| 23 | `web-scraping` | web scraping crawling extraction parsing | Prefer public APIs; respect access restrictions and rate limits; validate extracted data. |
| 24 | `education` | education tutoring lessons exam mathematics | Determine level; explain concepts; provide examples and exercises; check answers. |
| 25 | `business` | business strategy marketing planning operations | Define objectives; assess evidence and constraints; compare options; propose measurable next steps. |
| 26 | `finance` | finance budgeting accounting investment | Check assumptions and calculations; distinguish facts from forecasts; disclose risks. |
| 27 | `health-information` | health wellness medical information | Use credible sources; explain uncertainty; avoid diagnosis and recommend appropriate professional care. |
| 28 | `legal-information` | legal law compliance contracts | Identify jurisdiction and date; consult authoritative sources; distinguish information from legal advice. |
| 29 | `game-development` | game development unity unreal multiplayer | Define mechanics; prototype; test game state and networking; measure performance. |
| 30 | `robotics` | robotics electronics embedded hardware | Identify hardware constraints; simulate first; follow electrical and mechanical safety; validate behavior. |
| 31 | `translation` | translation hindi assamese english localization | Preserve meaning and register; review terminology; flag ambiguous passages. |
| 32 | `project-management` | project management roadmap tasks schedule | Define scope and milestones; identify dependencies and risks; track deliverables. |

## Usage examples

Run these from the extracted manager folder. Unless specified, the workspace defaults to the current directory and the agent defaults to Antigravity. For a real project outside this folder, always provide `--workspace` or `--root`.

```powershell
# Preview matching skills without installing
python manager.py search "video editing animation youtube script SEO"

# Install relevant local skills into a specific project
python manager.py --agent all --workspace "D:\MyProject" ensure "video editing animation youtube script SEO"

# Explore GitHub without installing
python manager.py search "video editing ffmpeg" --online

# Software, apps, debugging and tests
python manager.py --agent codex --workspace "D:\MyProject" ensure "software development coding debugging testing"
python manager.py --agent antigravity --workspace "D:\MyProject" ensure "app development Android Flutter database"

# Research, science and AI
python manager.py --agent claude-code --workspace "D:\MyProject" ensure "research science data analysis machine learning"

# Authorized security work only
python manager.py --agent codex --workspace "D:\MyProject" ensure "security audit bug hunting reverse engineering"

# Optional keyless GitHub discovery and automatic low-risk bundle installation
python manager.py --agent codex --workspace "D:\MyProject" ensure "web scraping" --online

# Inspect installed skills
python manager.py --agent all --workspace "D:\MyProject" list
```

Example agent requests:

| Request | Relevant workflows | External tools that may be needed (not bundled) |
|---|---|---|
| Create a two-minute Hindi YouTube Short | YouTube script, video editing, SEO, image design | Editor, FFmpeg, image/voice tools |
| Animate a mythology story | Animation, image design, audio production | Blender or animation software |
| Fix a Python application | Software development, debugging, testing | Python, project dependencies |
| Make a mobile app | App development, UI/UX, database | Android SDK, Flutter or other selected stack |
| Audit my own application's security | Security testing, debugging, testing | Authorized test environment and suitable tools |
| Analyze scientific evidence | General research, science, data analysis | Sources, datasets and analysis tools |

For broader coverage, run several focused `ensure` requests instead of one long prompt. The manager does not automatically infer tool installations or install all 32 skills in one command.

## Command reference

### Main manager

```text
python manager.py [--agent PROFILE] [--workspace PATH] [--root PATH] COMMAND
```

| Command | Behavior |
|---|---|
| `bootstrap` | Copies master skill, engine, catalog, README and nested local library into the destination. |
| `catalog` | Prints the 32 built-in skill names. |
| `list` | Prints installed immediate-child skill directories for each destination. |
| `search "TASK"` | Prints local matches without installing. |
| `search "TASK" --online` | Prints local matches and GitHub candidates without installing. |
| `ensure "TASK"` | Copies up to five matching local skills, or the research fallback. |
| `ensure "TASK" --online` | Copies local skills and attempts one qualifying GitHub bundle. |
| `--help` | Shows options and commands. |

Place global options **before** the subcommand and `--online` **after** `search` or `ensure`. The main manager has no `--auto` flag; `ensure` already copies qualifying skills automatically.

### Lower-level GitHub engine

`github_engine.py` also has an independent CLI for more precise control. It uses a single root, defaulting to `.agents/skills` relative to the current directory. Start with a search and inspect the repository, its license and its source before installation.

```powershell
python github_engine.py search "animation"
python github_engine.py --root "D:\MyProject\.agents\skills" ensure "animation"
python github_engine.py --root "D:\MyProject\.agents\skills" list
```

The interactive `ensure` command offers a zero-based candidate index; pressing Enter cancels. It may return early if an existing skill shares at least two query words. Explicit repository installation accepts the GitHub `owner/repo`, the repository-relative path to `SKILL.md`, and an optional full commit SHA:

```powershell
# Replace placeholders with an actual reviewed repository, path and commit.
python github_engine.py --root "D:\MyProject\.agents\skills" install "OWNER/REPO" "skills/example/SKILL.md" --ref "FULL_COMMIT_SHA"
```

The engine prints a temporary staging path and scan warnings, then asks for confirmation. Inspect that directory in a second terminal before accepting. Do not approve untrusted instructions or scripts. `--auto` is supported by this lower-level engine for `ensure` and `install` and blocks bundles with scanner warnings; `ensure --auto --min-score 40` uses the specified threshold for the top candidate. Prefer interactive review for third-party content.

## GitHub discovery and security

### No GitHub API key required

The engine uses `urllib.request` and the public `https://api.github.com` REST API anonymously. It does not read `GITHUB_TOKEN`, use authenticated requests, scrape HTML, bypass rate limits, access private repositories, or maintain a persistent search cache. GitHub may throttle or reject anonymous requests. See [GitHub REST API rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) for provider details. Offline skills remain available.

### Security controls and limits

- Downloads are staged from a full commit SHA; source metadata for external installs is recorded in `.install-source.json`.
- The scanner validates `SKILL.md` front matter using a limited regular-expression parser, validates names and paths, rejects symlinks/submodules and hidden files, checks case collisions and Windows reserved filenames.
- Bundle limits: up to 100 files, 8,000,000 declared bytes total and 2,000,000 bytes per blob; the API response limit is 25,000,000 bytes.
- Warnings cover shell/process commands, network references, credentials, instruction overrides, dependency installation, binary files and executable/non-document resources. Even benign URLs can trigger warnings.
- Automatic mode skips warning-bearing bundles. Interactive mode can accept warnings after human review; it does not make them safe. The installer does not execute downloaded scripts or install dependencies.
- A heuristic scan is not a sandbox or malware detector. Review all external instructions, licensing, dependencies, permissions and repository trust before allowing an agent to use them. Do not expose secrets to third-party skills. Use least privilege and authorized systems only.

## Maintenance and customization

### Project structure

```text
universal-skill-manager/
├── README.md           # This guide
├── SKILL.md            # Master agent workflow
├── manager.py          # Agent profiles and local/online orchestration
├── github_engine.py    # Public GitHub search, staging and validation
├── catalog.json        # Skill keywords and workflow descriptions
├── build.py            # Regenerates the bundled catalog and skills
└── library/            # 32 workflow skill folders
    ├── video-editing/SKILL.md
    ├── youtube-script/SKILL.md
    ├── seo/SKILL.md
    └── ...
```

### Add a new offline skill

1. In the source project, create `library/my-skill/SKILL.md` with the example structure below.
2. Add a `my-skill` entry to `catalog.json` with a two-element array: `["matching keywords", "Workflow description"]`. Keep valid JSON and unique names.
3. Run `python manager.py search "matching keywords"`, then `ensure` for the intended workspace.
4. To persist the change across regeneration, also update the hardcoded `raw` catalog in `build.py`. Running `python build.py` from the source directory overwrites its generated catalog and skill Markdown; back up custom edits first.

```markdown
---
name: my-skill
description: matching keywords describing the task
---
# My Skill

## Workflow
1. Identify requirements and constraints.
2. Use available approved tools.
3. Verify the result and report limitations.
```

### Update, remove and recover

The main manager never overwrites existing skill folders. There is no automatic update, uninstall-all or rollback command. Back up a folder outside the active skills directory before removing or replacing it, and refresh your agent afterward. For an externally installed skill bearing `.install-source.json`, the lower-level engine supports interactive removal:

```powershell
python github_engine.py --root "D:\MyProject\.agents\skills" remove "example-skill"
```

For bundled skills or the master, manually back up and remove only the exact intended folder using your file manager. Re-run `bootstrap` or `ensure` to reinstall. To recover an earlier version, restore your backup or reinstall a reviewed pinned commit. To update the master, keep a backup and bootstrap a newer source after removing the old master folder. Existing separate skills are unaffected unless you explicitly replace them.

## Troubleshooting

| Problem | What to do |
|---|---|
| `python` not recognized | Install Python 3.10+ and reopen terminal, or try `py -3`/`python3`. |
| `manager.py` not found | Change directory to the extracted source folder or use its absolute path. |
| `unrecognized arguments: --auto` | Use `manager.py ensure`; `--auto` belongs to the lower-level engine. |
| Incorrect install directory | Provide `--workspace` before the command, or use `--root`. |
| Agent cannot see a skill | Confirm host-native directory, project root and permissions; reload/restart if supported. |
| `Already present` | Existing target is intentionally skipped; inspect or back it up before replacing. |
| Unexpected or missing matches | Use explicit English skill keywords and split large requests. |
| GitHub HTTP 403/429 or connection failure | Respect rate limits; retry when permitted or omit `--online`. |
| No online candidate qualifies | Refine keywords; use the offline library or inspect a known repository interactively. |
| `Review required` | Inspect manually; do not bypass the warning simply to complete installation. |
| Missing YAML metadata / unsafe path | External bundle is unsupported or invalid; use a compliant, reviewed skill. |
| Video/editor/SDK not found | Install the relevant external tool separately after reviewing its official instructions. |
| Mermaid not rendered | View README on GitHub or a Mermaid-compatible Markdown viewer; use the text workflow fallback. |

## Limitations and verification

- Broad A–Z coverage means extensible guidance, not guaranteed skill availability for every task or agent.
- Matching is lexical, not semantic. Online results are bounded and dependent on anonymous GitHub access; the engine has no HTML scraping fallback.
- Skill folders are installed, not automatically executed. No background service, permanent monitoring, automatic package installation, or native host integration is provided.
- Agent paths are configurable assumptions. Verify them with the installed client before using `all`.
- This README revision documents the existing implementation; it does not change Python behavior. Local CLI smoke tests are performed separately; live network discovery and native agent skill loading are not verified by this documentation update.

Related specifications and references: [Agent Skills specification](https://agentskills.io/specification), [GitHub REST API documentation](https://docs.github.com/en/rest), [Python downloads](https://www.python.org/downloads/).

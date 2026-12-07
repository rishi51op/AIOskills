# Universal Skill Manager
Python 3.10+, standard library only. No credentials required.
From extracted folder:

    python manager.py --agent all --workspace /path/to/project bootstrap
    python manager.py --agent all --workspace /path/to/project ensure "video editing youtube script SEO"
    python manager.py --agent codex --workspace /path/to/project ensure "debug python" --online
    python manager.py catalog

Windows: replace /path/to/project with a quoted Windows path. --root overrides profile paths. Profiles are workspace defaults, not guarantees for every client version. Generic agents can read SKILL.md manually. Web chat clients without local filesystem access cannot use this installer directly. The library is authored workflow guidance, not actual video editors or other tools. Install necessary external applications separately after review. Online discovery uses anonymous public GitHub REST requests, subject to limits. Only one qualifying external bundle per invocation; scanner is heuristic and may miss malicious content. External bundles containing scripts or suspicious instructions are not auto-installed. Existing folders are never overwritten. No background monitoring or autonomous execution. The original github_engine.py also provides interactive inspection and managed removal; its interactive mode requires human review. Use only authorized security testing and reverse engineering.

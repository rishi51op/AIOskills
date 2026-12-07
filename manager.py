#!/usr/bin/env python3
"""Universal Skill Manager CLI.

Routes arbitrary tasks to local skills, discovers and safely installs commit-pinned
GitHub skills, compiles ready-to-apply execution briefs, creates custom skills, and
validates skill bundles across agent workspaces. Python 3.10+, standard library only.
"""
import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

import github_engine as gh
import skill_applier as applier
import validator

BASE = Path(__file__).resolve().parent

PROFILES = {
    "antigravity": ".agents/skills",
    "codex": ".agents/skills",
    "claude-code": ".claude/skills",
    "gemini-cli": ".gemini/skills",
    "cursor": ".cursor/skills",
    "grok-build": ".grok/skills",
    "opencode": ".opencode/skills",
    "generic": ".agents/skills",
    "windsurf": ".windsurf/skills",
    "copilot": ".github/skills",
    "cline": ".cline/skills",
    "roo-code": ".roo/skills",
    "continue": ".continue/skills",
}

CATALOG = json.loads((BASE / "catalog.json").read_text(encoding="utf-8"))
REGISTRY = gh.load_registry(BASE)


def roots(a) -> list[Path]:
    if a.root:
        return [Path(a.root).expanduser().resolve()]
    agents = PROFILES if a.agent == "all" else [a.agent]
    return sorted({(Path(a.workspace).resolve() / PROFILES[x]).resolve() for x in agents})


def match_scores(task: str, top_k: int = 5) -> list[tuple[int, str]]:
    """Score catalog skills against a task using exact tokens, stems, and synonyms."""
    synonyms = REGISTRY.get("synonyms", {})
    raw_w = gh.words(task)
    exp_w = gh.expanded_words(task, synonyms=synonyms)
    scored = []
    for k, v in CATALOG.items():
        key_words = gh.words(k)
        kw_words = gh.words(k + " " + v[0])
        kw_exp = gh.expanded_words(k + " " + v[0])
        exact_hits = len(raw_w & kw_words)
        key_hits = len(exp_w & key_words)
        exp_hits = len(exp_w & kw_exp)
        score = exact_hits * 3 + key_hits * 2 + exp_hits
        if score > 0:
            scored.append((score, k))
    scored.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return scored[:top_k]


def matches(task: str, top_k: int = 5) -> list[str]:
    scored = match_scores(task, top_k=top_k)
    return [k for _, k in scored] or ["general-research"]


def workspace_matching_skills(task: str, rs: list[Path], already: set[str]) -> list[Path]:
    """Find additional installed workspace skills (e.g., GitHub or custom) relevant to task."""
    synonyms = REGISTRY.get("synonyms", {})
    exp_w = gh.expanded_words(task, synonyms=synonyms)
    found: list[Path] = []
    seen_names = set(already)
    for r in rs:
        if not r.is_dir():
            continue
        for sf in sorted(r.glob("*/SKILL.md")):
            if sf.is_symlink() or sf.parent.is_symlink():
                continue
            try:
                name, desc = gh.metadata(sf.read_text(encoding="utf-8"))
            except (ValueError, OSError):
                continue
            if name in seen_names or name in {"universal-skill-manager", "github-skill-manager"}:
                continue
            if len(exp_w & gh.expanded_words(name + " " + desc)) >= 2:
                seen_names.add(name)
                found.append(sf)
    return found


def copy_skill(src: Path, root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    target = root / src.name
    if target.exists() or target.is_symlink():
        print("Already present:", target)
        return
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        stage = Path(tmp) / src.name
        shutil.copytree(src, stage)
        stage.rename(target)
    print("Installed:", target)


def install_master(root: Path) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "universal-skill-manager"
        src.mkdir()
        core_files = [
            "SKILL.md",
            "manager.py",
            "github_engine.py",
            "build.py",
            "skill_applier.py",
            "validator.py",
            "catalog.json",
            "registry.json",
            "README.md",
            "AGENTS_GUIDE.md",
            "CHANGELOG.md",
        ]
        for f in core_files:
            fp = BASE / f
            if fp.is_file():
                shutil.copy2(fp, src / f)
        shutil.copytree(BASE / "library", src / "library")
        if (BASE / "tests").is_dir():
            shutil.copytree(BASE / "tests", src / "tests")
        copy_skill(src, root)


def _online_discover_and_install(
    task: str,
    rs: list[Path],
    do_install: bool,
    max_online: int = 1,
    strict: bool = False,
    min_score: float = 40.0,
    extra_repos: list[str] | None = None,
    max_results: int = 15,
) -> tuple[list[dict], list[Path]]:
    installed_skill_files: list[Path] = []
    candidates: list[dict] = []
    try:
        candidates = gh.discover(task, extra_repos=extra_repos, max_results=max_results)
        print(json.dumps(candidates, indent=2))
        if do_install:
            installed_count = 0
            for c in candidates:
                if installed_count >= max_online:
                    break
                if c["score"] < min_score:
                    continue
                try:
                    with tempfile.TemporaryDirectory() as tmp:
                        st = Path(tmp) / "bundle"
                        st.mkdir()
                        name, desc, warnings = gh.stage(c["repo"], c["commit"], c["path"], st)
                        high_risk, info_warnings = gh.partition_warnings(warnings)
                        blocking = warnings if strict else high_risk
                        if blocking:
                            print("Review required:", name, blocking)
                            continue
                        if info_warnings:
                            print("Note (doc links detected):", name, info_warnings)
                        if not (gh.expanded_words(task) & gh.expanded_words(name + " " + desc)):
                            continue
                        named = st.rename(Path(tmp) / name)
                        (named / ".install-source.json").write_text(
                            json.dumps(c, indent=2) + "\n", encoding="utf-8"
                        )
                        for r in rs:
                            copy_skill(named, r)
                            sf = r / name / "SKILL.md"
                            if sf.is_file():
                                installed_skill_files.append(sf)
                        installed_count += 1
                except (ValueError, RuntimeError, OSError) as e:
                    print("Skipped:", e)
    except (ValueError, RuntimeError, OSError) as e:
        print("Online discovery unavailable; local library remains usable:", e)
    return candidates, installed_skill_files


def _resolve_skill_files(keys: list[str], rs: list[Path], extra_files: list[Path] | None = None) -> list[Path]:
    files: list[Path] = []
    seen = set()
    for k in keys:
        chosen = None
        for r in rs:
            cand = r / k / "SKILL.md"
            if cand.is_file():
                chosen = cand
                break
        if chosen is None:
            lib_cand = BASE / "library" / k / "SKILL.md"
            if lib_cand.is_file():
                chosen = lib_cand
        if chosen and chosen.resolve() not in seen:
            seen.add(chosen.resolve())
            files.append(chosen)
    for ef in extra_files or []:
        if ef.is_file() and ef.resolve() not in seen:
            seen.add(ef.resolve())
            files.append(ef)
    return files


def cmd_create(a, rs: list[Path]) -> None:
    if not gh.NAME.fullmatch(a.name) or len(a.name) > 64:
        raise ValueError("Skill name must be lowercase kebab-case (max 64 chars), e.g. 'my-coding-skill'")
    steps = [s.strip().rstrip(".") for s in a.steps.split(";") if s.strip()]
    if not steps:
        steps = [
            "Clarify task requirements and constraints",
            "Design and implement incrementally",
            "Verify outputs with concrete checks",
        ]
    title = a.name.replace("-", " ").title()
    md = "\n".join([
        "---",
        f"name: {a.name}",
        f"description: {a.description.strip()}",
        "---",
        f"# {title}",
        "",
        "## Workflow",
        *[f"{i}. {st}." for i, st in enumerate(steps, 1)],
        "",
        "## Deliverables & Verification Checklist",
        "- [ ] Outputs verified against requirements",
        "- [ ] Missing dependencies or assumptions clearly reported",
        "",
        "Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.",
        "",
    ])
    targets = [BASE / "library"] if a.in_library else rs
    for root in targets:
        target_dir = root / a.name
        if target_dir.exists() or target_dir.is_symlink():
            print("Already present:", target_dir)
            continue
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / "SKILL.md").write_text(md, encoding="utf-8")
        print("Created skill:", target_dir)
    if a.in_library and a.name not in CATALOG:
        CATALOG[a.name] = [a.description.strip(), "; ".join(steps) + "."]
        (BASE / "catalog.json").write_text(json.dumps(CATALOG, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("Updated catalog.json with:", a.name)


def choose_github(a, rs):
    candidates = gh.discover(a.task, extra_repos=a.repo, max_results=a.max_results)
    if not candidates:
        print("No matching SKILL.md bundles found. Try other keywords or --repo.")
        return
    def show(value):
        return re.sub(r"[\x00-\x1f\x7f-\x9f]", " ", str(value or ""))
    for i, c in enumerate(candidates, 1):
        print(f"[{i}] {show(c['repo'])} | {show(c['path'])} | stars: {c['stars']} | score: {c['score']}")
        print(f"    {show(c['description'])} | license: {show(c.get('license') or 'unknown')} | updated: {show(c.get('updated_at'))}")
        print(f"    {show(c['url'])}")
    if a.json:
        print(json.dumps(candidates, indent=2))
    if a.list_only:
        return
    selection = a.select
    while selection is None:
        try:
            answer = input("Choose numbers (1,3), all, 0 to cancel, or i 2 to inspect: ").strip()
        except EOFError:
            print("No selection supplied; nothing installed.")
            return
        if answer.startswith("i "):
            try:
                n = int(answer[2:]); assert 1 <= n <= len(candidates)
                c = candidates[n-1]
                print(json.dumps(gh.inspect_remote(c['repo'], c['path'], c['commit']), indent=2))
            except (ValueError, AssertionError, RuntimeError, OSError) as e:
                print("Inspection unavailable:", e)
            continue
        selection = answer
    if selection.strip() in {"0", "", "q"}:
        return
    if selection.strip().lower() == "all":
        indices = list(range(1, len(candidates)+1))
    else:
        indices = list(dict.fromkeys(int(x.strip()) for x in selection.split(",")))
        if any(n < 1 or n > len(candidates) for n in indices):
            raise ValueError("Selection outside displayed range")
    for n in indices:
        c = candidates[n-1]
        try:
            with tempfile.TemporaryDirectory() as tmp:
                st = Path(tmp) / "bundle"; st.mkdir()
                name, desc, warnings = gh.stage(c['repo'], c['commit'], c['path'], st)
                high, info = gh.partition_warnings(warnings)
                print(f"Selected: {show(name)} — {show(desc)}")
                if high or (a.strict and warnings):
                    print("Blocked by safety scanner:", [show(w) for w in warnings]); continue
                if info:
                    print("Informational warnings:", [show(w) for w in info])
                named = st.rename(Path(tmp) / name)
                (named / ".install-source.json").write_text(json.dumps(c, indent=2), encoding="utf-8")
                for r in rs:
                    copy_skill(named, r)
        except (ValueError, RuntimeError, OSError) as e:
            print("Skipped:", show(e))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--agent", choices=[*PROFILES, "all"], default="antigravity")
    p.add_argument("--workspace", default=".")
    p.add_argument("--root")
    s = p.add_subparsers(dest="cmd", required=True)

    g = s.add_parser("github", help="Search GitHub and select skill bundles to install")
    g.add_argument("task")
    g.add_argument("--repo", action="append", default=[])
    g.add_argument("--max-results", type=int, choices=range(1, 51), default=15)
    g.add_argument("--select", help="Comma-separated result numbers or all")
    g.add_argument("--list-only", action="store_true")
    g.add_argument("--json", action="store_true")
    g.add_argument("--strict", action="store_true")

    s.add_parser("bootstrap", help="Install universal-skill-manager into target agent skill root(s)")

    cat = s.add_parser("catalog", help="List available local library skills")
    cat.add_argument("--search", help="Filter catalog by keyword")
    cat.add_argument("--json", action="store_true", help="Output full catalog as JSON")

    lst = s.add_parser("list", help="List installed skills in target agent root(s)")
    lst.add_argument("--verbose", action="store_true", help="Show GitHub provenance metadata")

    for cmd in ["ensure", "search"]:
        q = s.add_parser(cmd, help=f"{cmd.title()} matching local and optional GitHub skills")
        q.add_argument("task")
        q.add_argument("--online", action="store_true", help="Discover matching public GitHub skills")
        q.add_argument("--top", type=int, default=5, help="Max local skills to match (default: 5)")
        q.add_argument("--repo", action="append", default=[], help="Extra GitHub owner/repo to search")
        q.add_argument("--max-results", type=int, default=15, help="Max GitHub candidates to display")
        if cmd == "ensure":
            q.add_argument("--max-online", type=int, default=1, help="Max GitHub bundles to install (default: 1)")
            q.add_argument("--strict", action="store_true", help="Block auto-install even on plain https:// doc links")
            q.add_argument("--min-score", type=float, default=40.0, help="Minimum online score (default: 40)")
            q.add_argument("--apply", action="store_true", help="Also generate an Applied Skill Execution Brief")
            q.add_argument("--format", choices=["md", "json"], default="md")
            q.add_argument("--out", help="Optional output file path for --apply brief")

    ap = s.add_parser("apply", help="Ensure needed skills and compile an agent-ready Execution Brief")
    ap.add_argument("task")
    ap.add_argument("--online", action="store_true", help="Also discover/install qualifying GitHub skills")
    ap.add_argument("--no-install", action="store_true", help="Do not copy skills to workspace; read from library/installed only")
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--max-online", type=int, default=1)
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--repo", action="append", default=[])
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--out", help="Write compiled Execution Brief to file")

    inf = s.add_parser("info", help="Display full SKILL.md details for a local or installed skill")
    inf.add_argument("skill")

    ig = s.add_parser("install-github", help="Install a specific commit-pinned GitHub SKILL.md bundle")
    ig.add_argument("repo", help="GitHub repository in owner/repo format")
    ig.add_argument("path", help="Path ending with SKILL.md inside the repo")
    ig.add_argument("--ref", help="Branch, tag, or commit SHA (defaults to default branch)")
    ig.add_argument("--auto", action="store_true", help="Skip interactive confirmation if scanner passes")
    ig.add_argument("--allow-doc-links", action="store_true", help="Allow plain https:// links in docs with --auto")

    rm = s.add_parser("remove", help="Remove a managed skill from target agent root(s)")
    rm.add_argument("name")
    rm.add_argument("--yes", action="store_true")
    rm.add_argument("--force", action="store_true", help="Allow removing local copied skills without .install-source.json")

    cr = s.add_parser("create", help="Scaffold a new valid SKILL.md bundle")
    cr.add_argument("name", help="Lowercase kebab-case skill name")
    cr.add_argument("--description", required=True, help="Keywords and trigger description")
    cr.add_argument("--steps", default="", help="Semicolon-separated workflow steps")
    cr.add_argument("--in-library", action="store_true", help="Add to universal-skill-manager/library and catalog.json")

    val = s.add_parser("validate", help="Validate local library and/or installed workspace skills")
    val.add_argument("--workspace-only", action="store_true")
    val.add_argument("--json", action="store_true")

    doc = s.add_parser("doctor", help="Run full environment, package, workspace, and optional GitHub diagnostics")
    doc.add_argument("--check-online", action="store_true", help="Check live GitHub API rate limits")

    argv = sys.argv[1:]
    # Quoted natural-language prefix also works after global options.
    for i, token in enumerate(argv):
        m = re.fullmatch(r"(?:github:|/github\s+|github search\s+)(.+)", token, re.I)
        if m:
            argv[i:i+1] = ["github", m.group(1).strip()]
            break
    a = p.parse_args(argv)
    rs = roots(a)
    if a.cmd == "github":
        choose_github(a, rs)
        return

    if a.cmd == "catalog":
        items = CATALOG
        if a.search:
            q_exp = gh.expanded_words(a.search, synonyms=REGISTRY.get("synonyms", {}))
            items = {k: v for k, v in CATALOG.items() if q_exp & gh.expanded_words(k + " " + v[0])}
        if a.json:
            print(json.dumps(items, indent=2, ensure_ascii=False))
        else:
            print("\n".join(items))
        return

    if a.cmd == "list":
        for r in rs:
            skills = sorted(x.parent for x in r.glob("*/SKILL.md"))
            if not a.verbose:
                print(r, [x.name for x in skills])
            else:
                print(f"Root: {r}")
                for sk in skills:
                    src = sk / ".install-source.json"
                    tag = ""
                    if src.is_file():
                        try:
                            meta = json.loads(src.read_text(encoding="utf-8"))
                            tag = f" [github: {meta.get('repo')}@{str(meta.get('commit', ''))[:10]}]"
                        except (OSError, json.JSONDecodeError):
                            tag = " [external]"
                    print(f"  - {sk.name}{tag}")
        return

    if a.cmd == "bootstrap":
        for r in rs:
            install_master(r)
        return

    if a.cmd == "info":
        candidates = [BASE / "library" / a.skill / "SKILL.md"] + [r / a.skill / "SKILL.md" for r in rs]
        for cand in candidates:
            if cand.is_file():
                print(f"# Source: {cand}\n")
                print(cand.read_text(encoding="utf-8"))
                return
        raise ValueError(f"Skill not found in library or target workspace roots: {a.skill}")

    if a.cmd == "install-github":
        commit, _ = gh.tree(a.repo, a.ref)
        c = dict(repo=a.repo, commit=commit, path=a.path)
        for r in rs:
            ns = argparse.Namespace(root=str(r), auto=a.auto, allow_doc_links=a.allow_doc_links)
            gh.install(ns, c)
        return

    if a.cmd == "remove":
        if not gh.NAME.fullmatch(a.name):
            raise ValueError("Invalid skill name")
        for r in rs:
            t = r / a.name
            if not t.exists():
                print("Not present:", t)
                continue
            if t.is_symlink():
                raise ValueError(f"Refusing to remove symlink: {t}")
            if not (t / ".install-source.json").is_file() and not a.force:
                raise ValueError(f"Not an external managed skill ({t}); pass --force to remove local copy")
            if a.yes or input(f"Remove {t}? [y/N] ").lower() == "y":
                shutil.rmtree(t)
                print("Removed:", t)
        return

    if a.cmd == "create":
        cmd_create(a, rs)
        return

    if a.cmd == "validate":
        report = {}
        if not a.workspace_only:
            report["package"] = validator.validate_package(BASE)
        report["workspaces"] = validator.validate_workspace_roots(rs)
        if a.json:
            print(json.dumps(report, indent=2))
        else:
            ok = True
            if "package" in report:
                pkg = report["package"]
                print(f"Library package: {'OK' if pkg['ok'] else 'FAILED'} ({pkg['total_library_skills']} skills)")
                for e in pkg["errors"]:
                    print("  ERROR:", e)
                    ok = False
            for w in report["workspaces"]:
                print(f"Workspace root {w['root']}: {len(w['skills'])} skill(s)")
                for sk in w["skills"]:
                    status = "OK" if sk["ok"] else "FAILED"
                    print(f"  - {sk['name']}: {status}")
                    for e in sk["errors"]:
                        print("      ERROR:", e)
                        ok = False
                    for warn in sk["warnings"]:
                        print("      WARN:", warn)
            if not ok:
                sys.exit(1)
        return

    if a.cmd == "doctor":
        rep = validator.doctor(BASE, rs, check_online=a.check_online)
        print(json.dumps(rep, indent=2))
        if not rep["package_ok"] or not rep["python_supported"]:
            sys.exit(1)
        return

    keys = matches(a.task, top_k=a.top)
    print("Matched:", ", ".join(keys))

    should_install = (a.cmd == "ensure") or (a.cmd == "apply" and not a.no_install)
    if should_install:
        for r in rs:
            for k in keys:
                copy_skill(BASE / "library" / k, r)

    online_candidates: list[dict] = []
    online_installed_files: list[Path] = []
    if a.online:
        online_candidates, online_installed_files = _online_discover_and_install(
            a.task,
            rs,
            do_install=should_install,
            max_online=getattr(a, "max_online", 1),
            strict=getattr(a, "strict", False),
            min_score=getattr(a, "min_score", 40.0),
            extra_repos=getattr(a, "repo", []),
            max_results=getattr(a, "max_results", 15),
        )

    if a.cmd == "apply" or (a.cmd == "ensure" and getattr(a, "apply", False)):
        ws_extra = workspace_matching_skills(a.task, rs, set(keys))
        skill_files = _resolve_skill_files(keys, rs, extra_files=online_installed_files + ws_extra)
        brief = applier.build_execution_brief(
            a.task,
            skill_files,
            online_candidates=online_candidates,
            workspace=a.workspace,
        )
        output_text = (
            json.dumps(brief, indent=2, ensure_ascii=False)
            if a.format == "json"
            else applier.render_brief_markdown(brief)
        )
        if a.out:
            out_path = Path(a.out).expanduser().resolve()
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(output_text, encoding="utf-8")
            print("Saved applied skill brief:", out_path)
        else:
            print("\n" + output_text)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError, OSError, EOFError) as e:
        print("Error:", e, file=sys.stderr)
        sys.exit(1)

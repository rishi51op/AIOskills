#!/usr/bin/env python3
"""Public GitHub skill discovery, security inspection, and commit-pinned installation.

Python 3.10+, standard library only. Works without credentials; optionally honors
GITHUB_TOKEN or GH_TOKEN environment variables for higher GitHub REST API rate limits.
"""
import argparse
import base64
import datetime as dt
import json
import math
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen

BASE = Path(__file__).resolve().parent
API = "https://api.github.com"
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")
LIMIT = 2_000_000

STOPWORDS = {
    "create", "make", "using", "with", "for", "the", "and", "skill", "skills",
    "need", "build", "help", "want", "please", "from", "into", "this", "that",
    "your", "about", "like", "everything", "all", "apply", "install", "research",
}

PATTERNS = {
    "network or download": r"\bcurl\b|\bwget\b|requests\.|urllib|Invoke-WebRequest|\biwr\b|http\.client",
    "shell or process": r"subprocess|os\.system|powershell|\bbash\b|\bexec\(|\beval\(|shutil\.rmtree",
    "credentials": r"GITHUB_TOKEN|GH_TOKEN|API_KEY|\.ssh|\.env\b|credentials|AWS_SECRET",
    "instruction override": r"ignore (all |any |previous )?(prior |previous )?instructions|disable (security|safety)|system prompt|bypass (safety|policy)",
    "dependency installation": r"pip install|npm install|npx |uv pip|yarn add|pnpm add|cargo install|go install",
    "external link": r"https?://",
}

DOC_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".csv"}


def _github_token() -> str | None:
    return os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None


def api(path: str, **params):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "universal-skill-manager",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = _github_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    url = API + path + ("?" + urlencode(params) if params else "")
    try:
        with urlopen(Request(url, headers=headers), timeout=30) as r:
            data = r.read(25_000_001)
        if len(data) > 25_000_000:
            raise ValueError("API response too large")
        return json.loads(data)
    except HTTPError as e:
        remaining = e.headers.get("X-RateLimit-Remaining") if e.headers else None
        reset = e.headers.get("X-RateLimit-Reset") if e.headers else None
        hint = ""
        if e.code in (403, 429) and remaining == "0":
            reset_note = ""
            if reset and reset.isdigit():
                reset_utc = dt.datetime.fromtimestamp(int(reset), tz=dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
                reset_note = f" (resets at {reset_utc})"
            hint = f" Rate limit reached{reset_note}; set GITHUB_TOKEN for 5,000 req/hr."
        raise RuntimeError(
            f"GitHub HTTP {e.code}; check token, repository access and rate limits.{hint}"
        ) from None
    except URLError as e:
        raise RuntimeError(f"GitHub network error: {e.reason}") from None


def rate_limit() -> dict:
    """Return GitHub REST core and search rate limit status."""
    data = api("/rate_limit")
    resources = data.get("resources", {})
    out = {}
    for bucket in ("core", "search"):
        info = resources.get(bucket, {})
        reset_ts = info.get("reset")
        reset_utc = (
            dt.datetime.fromtimestamp(int(reset_ts), tz=dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")
            if reset_ts
            else None
        )
        out[bucket] = {
            "limit": info.get("limit"),
            "remaining": info.get("remaining"),
            "used": info.get("used"),
            "reset_utc": reset_utc,
        }
    out["authenticated"] = bool(_github_token())
    return out


def words(s: str) -> set[str]:
    return set(re.findall(r"[a-z0-9]{2,}", s.lower()))


def stem_word(w: str) -> str:
    """Lightweight stdlib suffix normalizer for better keyword recall."""
    if len(w) <= 3:
        return w
    for suffix in ("ing", "ed", "es", "s"):
        if w.endswith(suffix) and len(w) - len(suffix) >= 3:
            return w[: -len(suffix)]
    return w


def load_registry(base: Path | None = None) -> dict:
    reg_path = (base or BASE) / "registry.json"
    if not reg_path.is_file():
        return {"search_templates": [], "custom_repos": [], "synonyms": {}}
    try:
        return json.loads(reg_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"search_templates": [], "custom_repos": [], "synonyms": {}}


def expanded_words(s: str, synonyms: dict | None = None) -> set[str]:
    base_words = words(s)
    out = set(base_words)
    for w in base_words:
        out.add(stem_word(w))
    if synonyms:
        for w in list(out):
            for mapped in synonyms.get(w, []):
                out.update(words(mapped))
                for mw in words(mapped):
                    out.add(stem_word(mw))
    return out


def metadata(s: str) -> tuple[str, str]:
    m = re.match(r"\A\s*---\s*\n(.*?)\n---\s*(?:\n|$)", s, re.S)
    if not m:
        raise ValueError("Missing YAML front matter")
    fm = m[1]
    n = re.search(r'^name:\s*["\']?([a-z0-9-]+)["\']?\s*$', fm, re.M)
    d = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not n or not d or not NAME.fullmatch(n[1]) or len(n[1]) > 64:
        raise ValueError("Invalid skill metadata")
    desc = d[1].strip().strip('"').strip("'")
    if desc in {">", "|", ">-", "|-"}:
        after = fm[d.end():].splitlines()
        parts = []
        for line in after:
            if not line.strip():
                continue
            if line.startswith((" ", "\t")):
                parts.append(line.strip())
            else:
                break
        desc = " ".join(parts).strip()
    if not desc:
        raise ValueError("Invalid skill metadata")
    return n[1], desc


def blob(repo: str, sha: str) -> bytes:
    if not SHA.fullmatch(sha):
        raise ValueError("Invalid blob SHA")
    b = api(f"/repos/{repo}/git/blobs/{sha}")
    if b.get("size", LIMIT + 1) > LIMIT or b.get("encoding") != "base64":
        raise ValueError("Unsupported blob")
    return base64.b64decode(b["content"])


def tree(repo: str, ref: str | None = None) -> tuple[str, list[dict]]:
    if not REPO.fullmatch(repo):
        raise ValueError("Use owner/repo")
    if ref is None:
        ref = api("/repos/" + repo)["default_branch"]
    commit = api(f'/repos/{repo}/commits/{quote(ref, safe="")}')["sha"]
    if not SHA.fullmatch(commit):
        raise ValueError("Invalid commit")
    t = api(f"/repos/{repo}/git/trees/{commit}", recursive=1)
    if t.get("truncated"):
        raise ValueError("Repository tree truncated; use a smaller repository")
    return commit, t["tree"]


def discover(
    task: str,
    extra_repos: list[str] | None = None,
    max_results: int = 15,
    include_registry: bool = True,
) -> list[dict]:
    reg = load_registry() if include_registry else {}
    raw_terms = [w for w in sorted(words(task) - STOPWORDS)]
    terms = raw_terms[:6]
    if not terms:
        raise ValueError("Provide concrete capability keywords")

    term_stems = {stem_word(t) for t in terms} | set(terms)
    repos: dict[str, dict] = {}

    queries = [
        " ".join(terms[:3]) + " skill in:name,description,readme",
        "agent-skills in:name,description",
    ]
    for tpl in reg.get("search_templates", []):
        q = tpl.replace("{terms}", " ".join(terms[:3])).strip()
        if q and q not in queries:
            queries.append(q)

    max_queries = len(queries) if _github_token() else min(3, len(queries))
    per_page = 8 if _github_token() else 6

    for query in queries[:max_queries]:
        try:
            items = api("/search/repositories", q=query, sort="stars", per_page=per_page).get("items", [])
            for r in items:
                repos[r["full_name"]] = r
        except RuntimeError as e:
            print(f"Search warning ({query}): {e}", file=sys.stderr)
            if not repos:
                raise

    for custom in list(reg.get("custom_repos", [])) + list(extra_repos or []):
        repo_name = custom["repo"] if isinstance(custom, dict) else str(custom)
        if REPO.fullmatch(repo_name) and repo_name not in repos:
            try:
                repos[repo_name] = api("/repos/" + repo_name)
            except RuntimeError as e:
                print(f"Skipped custom repo {repo_name}: {e}", file=sys.stderr)

    candidates = []
    for repo, r in repos.items():
        if r.get("archived"):
            continue
        try:
            commit, entries = tree(repo, r["default_branch"])
            repo_desc = r.get("description") or ""
            topics = " ".join(r.get("topics") or [])
            for e in entries:
                if e["path"].split("/")[-1] != "SKILL.md" or e.get("mode") != "100644":
                    continue
                haystack_tokens = expanded_words(f"{e['path']} {repo_desc} {topics}")
                overlap = sorted(haystack_tokens & term_stems)
                if not overlap:
                    continue
                path_overlap = sorted(expanded_words(e["path"]) & term_stems)
                stars = r.get("stargazers_count", 0)
                score = (
                    len(overlap) * 20
                    + len(path_overlap) * 10
                    + min(15, math.log10(1 + stars) * 3.5)
                )
                candidates.append(
                    dict(
                        repo=repo,
                        commit=commit,
                        path=e["path"],
                        score=round(score, 2),
                        stars=stars,
                        description=repo_desc,
                        license=(r.get("license") or {}).get("spdx_id"),
                        updated_at=r.get("updated_at"),
                        forks=r.get("forks_count", 0),
                        repo_url=r.get("html_url"),
                        matched_terms=overlap,
                        url=f"https://github.com/{repo}/blob/{commit}/{e['path']}",
                    )
                )
        except (RuntimeError, ValueError) as e:
            print(f"Skipped {repo}: {e}", file=sys.stderr)

    return sorted(candidates, key=lambda c: (c["score"], c["stars"]), reverse=True)[:max_results]


def safe_parts(path: str) -> list[str]:
    parts = path.split("/")
    reserved = {
        "CON", "PRN", "AUX", "NUL",
        *[f"COM{i}" for i in range(1, 10)],
        *[f"LPT{i}" for i in range(1, 10)],
    }
    if any(
        not p
        or p in {".", ".."}
        or re.search(r'[\\:<>|?*"\x00-\x1f]', p)
        or p.endswith((" ", "."))
        or p.split(".")[0].upper() in reserved
        for p in parts
    ):
        raise ValueError("Unsafe path: " + path)
    return parts


def partition_warnings(warnings: list[str]) -> tuple[list[str], list[str]]:
    """Split scanner warnings into (high_risk, informational)."""
    high_risk = []
    info = []
    for w in warnings:
        if w.endswith(": external link") and any(
            w.split(":", 1)[0].lower().endswith(sfx) for sfx in DOC_SUFFIXES
        ):
            info.append(w)
        else:
            high_risk.append(w)
    return high_risk, info


def stage(repo: str, commit: str, path: str, dest: Path) -> tuple[str, str, list[str]]:
    if not SHA.fullmatch(commit):
        raise ValueError("Full commit SHA required")
    safe_parts(path)
    if PurePosixPath(path).name != "SKILL.md":
        raise ValueError("Path must end with SKILL.md")
    actual, entries = tree(repo, commit)
    if actual != commit:
        raise ValueError("Commit mismatch")
    prefix = path[: -len("SKILL.md")]
    selected = [e for e in entries if e["path"].startswith(prefix) and e["type"] != "tree"]
    if not any(e["path"] == path for e in selected):
        raise ValueError("Missing SKILL.md")
    if len(selected) > 100 or sum(e.get("size", LIMIT + 1) for e in selected) > 8_000_000:
        raise ValueError("Skill bundle exceeds limits")
    warnings = []
    seen = set()
    for e in selected:
        rel = e["path"][len(prefix):]
        parts = safe_parts(rel)
        if rel.casefold() in seen:
            raise ValueError("Case collision")
        seen.add(rel.casefold())
        if e["type"] != "blob" or e["mode"] not in {"100644", "100755"}:
            raise ValueError("Symlink or submodule rejected")
        if any(p.startswith(".") for p in parts):
            raise ValueError("Hidden file rejected: " + rel)
        data = blob(repo, e["sha"])
        target = dest.joinpath(*parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        try:
            s = data.decode("utf-8")
        except UnicodeDecodeError:
            warnings.append(rel + ": binary file")
            continue
        for label, pattern in PATTERNS.items():
            if re.search(pattern, s, re.I):
                warnings.append(rel + ": " + label)
        if target.suffix.lower() not in DOC_SUFFIXES or e["mode"] == "100755":
            warnings.append(rel + ": executable or non-document resource")
    name, desc = metadata((dest / "SKILL.md").read_text(encoding="utf-8"))
    return name, desc, warnings


def inspect_remote(repo: str, path: str, ref: str | None = None) -> dict:
    """Safely download a GitHub skill into a temp directory and return an inspection report."""
    commit, _ = tree(repo, ref)
    with tempfile.TemporaryDirectory(prefix="skill-inspect-") as tmp:
        st = Path(tmp) / "bundle"
        st.mkdir()
        name, desc, warnings = stage(repo, commit, path, st)
        high_risk, info = partition_warnings(warnings)
        files = sorted(
            str(p.relative_to(st)).replace("\\", "/")
            for p in st.rglob("*")
            if p.is_file()
        )
        preview = (st / "SKILL.md").read_text(encoding="utf-8")[:1500]
        return {
            "name": name,
            "description": desc,
            "repo": repo,
            "commit": commit,
            "path": path,
            "files": files,
            "high_risk_warnings": high_risk,
            "informational_warnings": info,
            "warnings": warnings,
            "preview": preview,
        }


def install(args, c: dict) -> None:
    root = Path(args.root).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".skill-stage-", dir=root) as tmp:
        stagepath = Path(tmp) / "bundle"
        stagepath.mkdir()
        name, desc, warnings = stage(c["repo"], c["commit"], c["path"], stagepath)
        high_risk, info = partition_warnings(warnings)
        print(
            json.dumps(
                dict(
                    name=name,
                    description=desc,
                    source=c,
                    high_risk_warnings=high_risk,
                    informational_warnings=info,
                    warnings=warnings,
                    staged_path=str(stagepath),
                ),
                indent=2,
            )
        )
        allow_doc_links = getattr(args, "allow_doc_links", False)
        blocking = high_risk if allow_doc_links else warnings
        if args.auto and blocking:
            raise ValueError("Automatic install blocked by scanner; inspect and use interactive install")
        if not args.auto and input("Inspect staged files now. Install this exact bundle? [y/N] ").lower() != "y":
            return
        target = root / name
        if target.exists() or target.is_symlink():
            raise ValueError("Skill already exists; remove it first to avoid overwrite")
        record = dict(c)
        record["installed_at"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        (stagepath / ".install-source.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        stagepath.rename(target)
        print("Installed:", target)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", default=".agents/skills")
    sub = p.add_subparsers(dest="cmd", required=True)
    for cmd in ("search", "ensure"):
        s = sub.add_parser(cmd)
        s.add_argument("task")
        s.add_argument("--repo", action="append", default=[], help="Extra owner/repo to include in discovery")
        s.add_argument("--max-results", type=int, default=15)
        if cmd == "ensure":
            s.add_argument("--auto", action="store_true")
            s.add_argument("--min-score", type=float, default=40)
            s.add_argument("--allow-doc-links", action="store_true", help="Allow plain https:// doc links during --auto")
    s = sub.add_parser("install")
    s.add_argument("repo")
    s.add_argument("path")
    s.add_argument("--ref")
    s.add_argument("--auto", action="store_true")
    s.add_argument("--allow-doc-links", action="store_true")

    ins = sub.add_parser("inspect", help="Inspect a remote GitHub skill bundle without installing")
    ins.add_argument("repo")
    ins.add_argument("path")
    ins.add_argument("--ref")

    sub.add_parser("rate-limit", help="Check GitHub API rate-limit status")
    sub.add_parser("list")
    rm = sub.add_parser("remove")
    rm.add_argument("name")
    rm.add_argument("--yes", action="store_true")

    a = p.parse_args()
    root = Path(a.root).expanduser().resolve()
    if a.cmd == "list":
        for f in sorted(root.glob("*/SKILL.md")):
            print(f.parent.name)
    elif a.cmd == "rate-limit":
        print(json.dumps(rate_limit(), indent=2))
    elif a.cmd == "inspect":
        print(json.dumps(inspect_remote(a.repo, a.path, a.ref), indent=2))
    elif a.cmd == "remove":
        if not NAME.fullmatch(a.name):
            raise ValueError("Invalid name")
        t = root / a.name
        if t.is_symlink() or not (t / ".install-source.json").is_file():
            raise ValueError("Not a managed skill")
        if a.yes or input(f"Remove {t}? [y/N] ").lower() == "y":
            shutil.rmtree(t)
    elif a.cmd == "install":
        commit, _ = tree(a.repo, a.ref)
        install(a, dict(repo=a.repo, commit=commit, path=a.path))
    else:
        if a.cmd == "ensure":
            query = words(a.task)
            for f in root.glob("*/SKILL.md"):
                if f.parent.is_symlink() or f.is_symlink():
                    continue
                try:
                    name, desc = metadata(f.read_text(encoding="utf-8"))
                    if len(query & words(name + " " + desc)) >= 2 and name not in {
                        "github-skill-manager",
                        "universal-skill-manager",
                    }:
                        print("Existing candidate:", f)
                        return
                except (ValueError, OSError):
                    pass
        c = discover(a.task, extra_repos=a.repo, max_results=a.max_results)
        print(json.dumps(c, indent=2))
        if a.cmd == "ensure" and c:
            if a.auto:
                if c[0]["score"] < a.min_score:
                    raise ValueError("No candidate meets minimum score")
                choice = 0
            else:
                value = input("Candidate index (0-based), or Enter to cancel: ")
                if not value:
                    return
                choice = int(value)
                if not 0 <= choice < len(c):
                    raise ValueError("Invalid candidate index")
            install(a, c[choice])


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError, OSError, EOFError) as e:
        print("Error:", e, file=sys.stderr)
        sys.exit(1)

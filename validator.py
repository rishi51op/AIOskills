#!/usr/bin/env python3
"""Validate SKILL.md bundles, catalog sync, security warnings, and environment health.

Python 3.10+, standard library only.
"""
import json
import os
import re
import sys
from pathlib import Path
import github_engine as gh


def validate_skill_dir(skill_dir: Path) -> dict:
    """Validate a single skill folder and return structured diagnostics."""
    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append("Missing SKILL.md")
        return {
            "dir": str(skill_dir),
            "name": skill_dir.name,
            "ok": False,
            "errors": errors,
            "warnings": warnings,
            "info": info,
        }

    try:
        text = skill_md.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append("SKILL.md is not valid UTF-8")
        return {
            "dir": str(skill_dir),
            "name": skill_dir.name,
            "ok": False,
            "errors": errors,
            "warnings": warnings,
            "info": info,
        }

    parsed_name = None
    try:
        parsed_name, desc = gh.metadata(text)
        if parsed_name != skill_dir.name:
            errors.append(f"Folder name '{skill_dir.name}' does not match frontmatter name '{parsed_name}'")
        if len(desc.strip()) < 5:
            warnings.append("Description is very short (< 5 characters)")
    except ValueError as e:
        errors.append(str(e))

    is_master = parsed_name == "universal-skill-manager"
    if not is_master:
        for f in sorted(skill_dir.rglob("*")):
            if not f.is_file():
                continue
            rel = str(f.relative_to(skill_dir)).replace("\\", "/")
            if rel == ".install-source.json":
                continue
            try:
                content = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                warnings.append(f"{rel}: binary file")
                continue
            file_warnings = []
            for label, pattern in gh.PATTERNS.items():
                if re.search(pattern, content, re.I):
                    file_warnings.append(f"{rel}: {label}")
            high_risk, benign = gh.partition_warnings(file_warnings)
            warnings.extend(high_risk)
            info.extend(benign)
            if f.suffix.lower() not in gh.DOC_SUFFIXES:
                warnings.append(f"{rel}: non-document resource")

    return {
        "dir": str(skill_dir),
        "name": parsed_name or skill_dir.name,
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "info": info,
    }


def validate_package(base_dir: Path) -> dict:
    """Validate the universal-skill-manager package itself and all local library skills."""
    errors: list[str] = []
    required_files = [
        "SKILL.md",
        "README.md",
        "catalog.json",
        "manager.py",
        "github_engine.py",
        "build.py",
        "skill_applier.py",
        "validator.py",
        "registry.json",
    ]
    for fname in required_files:
        if not (base_dir / fname).is_file():
            errors.append(f"Missing core file: {fname}")

    master_res = validate_skill_dir(base_dir)
    if not master_res["ok"]:
        for e in master_res["errors"]:
            errors.append(f"Root SKILL.md: {e}")

    catalog = {}
    catalog_path = base_dir / "catalog.json"
    if catalog_path.is_file():
        try:
            catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
            if not isinstance(catalog, dict):
                errors.append("catalog.json must be a JSON object")
        except (OSError, json.JSONDecodeError) as e:
            errors.append(f"Invalid catalog.json: {e}")

    reg_path = base_dir / "registry.json"
    if reg_path.is_file():
        try:
            reg = json.loads(reg_path.read_text(encoding="utf-8"))
            if not isinstance(reg, dict):
                errors.append("registry.json must be a JSON object")
        except (OSError, json.JSONDecodeError) as e:
            errors.append(f"Invalid registry.json: {e}")

    lib_dir = base_dir / "library"
    skill_reports = []
    lib_names = set()
    if lib_dir.is_dir():
        for child in sorted(lib_dir.iterdir()):
            if child.is_dir():
                lib_names.add(child.name)
                rep = validate_skill_dir(child)
                skill_reports.append(rep)
                if not rep["ok"]:
                    for e in rep["errors"]:
                        errors.append(f"library/{child.name}: {e}")
    else:
        errors.append("Missing library/ directory")

    for key in sorted(set(catalog.keys()) - lib_names):
        errors.append(f"catalog.json entry missing in library/: {key}")
    for key in sorted(lib_names - set(catalog.keys())):
        errors.append(f"library/ folder missing in catalog.json: {key}")

    return {
        "base_dir": str(base_dir),
        "ok": len(errors) == 0,
        "total_library_skills": len(lib_names),
        "errors": errors,
        "skill_reports": skill_reports,
    }


def validate_workspace_roots(roots: list[Path]) -> list[dict]:
    """Validate all installed skills across target agent workspace roots."""
    reports = []
    for root in roots:
        root_info = {"root": str(root), "exists": root.is_dir(), "skills": []}
        if root.is_dir():
            for child in sorted(root.iterdir()):
                if child.is_dir():
                    rep = validate_skill_dir(child)
                    rep["managed_external"] = (child / ".install-source.json").is_file()
                    root_info["skills"].append(rep)
        reports.append(root_info)
    return reports


def doctor(base_dir: Path, roots: list[Path], check_online: bool = False) -> dict:
    """Run full environment, package, workspace, and optional GitHub diagnostics."""
    pkg = validate_package(base_dir)
    ws = validate_workspace_roots(roots)
    py_ok = sys.version_info >= (3, 10)
    result = {
        "python_version": sys.version.split()[0],
        "python_supported": py_ok,
        "github_token_configured": bool(os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")),
        "package_ok": pkg["ok"],
        "total_library_skills": pkg["total_library_skills"],
        "package_errors": pkg["errors"],
        "workspace_roots": [
            {
                "root": r["root"],
                "exists": r["exists"],
                "installed_count": len(r["skills"]),
                "invalid_skills": [s["name"] for s in r["skills"] if not s["ok"]],
                "external_managed_count": sum(1 for s in r["skills"] if s.get("managed_external")),
            }
            for r in ws
        ],
    }
    if check_online:
        try:
            result["github_rate_limit"] = gh.rate_limit()
        except (RuntimeError, ValueError, OSError) as e:
            result["github_rate_limit_error"] = str(e)
    return result

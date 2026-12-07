#!/usr/bin/env python3
"""Offline unit test suite for Universal Skill Manager (stdlib unittest only)."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE))

import github_engine as gh
import manager
import skill_applier as applier
import validator


class TestUniversalSkillManager(unittest.TestCase):
    def test_package_and_library_valid(self):
        report = validator.validate_package(BASE)
        self.assertTrue(report["ok"], msg=f"Package errors: {report['errors']}")
        self.assertGreaterEqual(report["total_library_skills"], 54)

    def test_all_original_32_skills_present(self):
        original_32 = {
            "ai-machine-learning", "animation", "app-development", "audio-production",
            "automation", "business", "data-analysis", "database", "debugging", "devops",
            "education", "finance", "game-development", "general-research",
            "health-information", "image-design", "legal-information", "project-management",
            "reverse-engineering", "robotics", "science", "security-testing", "seo",
            "software-development", "testing", "translation", "ui-ux", "video-editing",
            "web-development", "web-scraping", "writing", "youtube-script",
        }
        for name in original_32:
            self.assertIn(name, manager.CATALOG)
            self.assertTrue((BASE / "library" / name / "SKILL.md").is_file())

    def test_coding_and_synonym_matching(self):
        py_matches = manager.matches("fix python fastapi pytest bug")
        self.assertIn("python-development", py_matches)
        self.assertIn("debugging", py_matches)

        web_matches = manager.matches("build react ts socketio app with docker")
        self.assertIn("javascript-typescript", web_matches)
        self.assertTrue("devops" in web_matches or "cloud-infrastructure" in web_matches)

        php_matches = manager.matches("vanilla php mysql website security")
        self.assertIn("php-laravel-wordpress", php_matches)

        gh_matches = manager.matches("research github agent skills")
        self.assertIn("github-skill-research", gh_matches)

        fallback = manager.matches("xyzzy qwertyuiop")
        self.assertEqual(fallback, ["general-research"])

    def test_github_engine_security_and_path_guards(self):
        with self.assertRaises(ValueError):
            gh.safe_parts("../escape/SKILL.md")
        with self.assertRaises(ValueError):
            gh.safe_parts("CON/SKILL.md")
        with self.assertRaises(ValueError):
            gh.metadata("# No frontmatter here")

        name, desc = gh.metadata("---\nname: demo-skill\ndescription: A clean demo skill\n---\n# Demo\n")
        self.assertEqual(name, "demo-skill")
        self.assertEqual(desc, "A clean demo skill")

        high, info = gh.partition_warnings([
            "SKILL.md: external link",
            "run.sh: shell or process",
            "SKILL.md: instruction override",
        ])
        self.assertEqual(info, ["SKILL.md: external link"])
        self.assertEqual(len(high), 2)

    def test_cli_bootstrap_ensure_apply_create_validate_doctor(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp) / "project"
            ws.mkdir()

            def run_cli(*args):
                res = subprocess.run(
                    [sys.executable, str(BASE / "manager.py"), "--agent", "antigravity", "--workspace", str(ws), *args],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(res.returncode, 0, msg=f"CLI failed ({args}): {res.stderr}\n{res.stdout}")
                return res.stdout

            # bootstrap
            out_boot = run_cli("bootstrap")
            self.assertIn("Installed:", out_boot)
            master_dir = ws / ".agents" / "skills" / "universal-skill-manager"
            self.assertTrue((master_dir / "SKILL.md").is_file())
            self.assertTrue((master_dir / "skill_applier.py").is_file())
            self.assertTrue((master_dir / "validator.py").is_file())
            self.assertTrue((master_dir / "registry.json").is_file())

            # ensure + apply markdown
            brief_file = ws / "brief.md"
            run_cli("apply", "build python rest api with pytest and docker", "--out", str(brief_file))
            self.assertTrue(brief_file.is_file())
            brief_text = brief_file.read_text(encoding="utf-8")
            self.assertIn("# Applied Skill Execution Brief", brief_text)
            self.assertIn("python-development", brief_text)

            # apply JSON
            out_json = run_cli("apply", "debug sql query", "--no-install", "--format", "json")
            json_start = out_json.index("{")
            payload = json.loads(out_json[json_start:])
            self.assertEqual(payload["task"], "debug sql query")
            self.assertTrue(len(payload["skills_applied"]) >= 1)

            # create custom skill in workspace
            run_cli(
                "create", "custom-test-skill",
                "--description", "custom testing helper skill",
                "--steps", "Inspect files; Run checks; Summarize results",
            )
            self.assertTrue((ws / ".agents" / "skills" / "custom-test-skill" / "SKILL.md").is_file())

            # validate & doctor
            out_val = run_cli("validate")
            self.assertIn("Library package: OK", out_val)
            out_doc = run_cli("doctor")
            doc_data = json.loads(out_doc)
            self.assertTrue(doc_data["package_ok"])
            self.assertTrue(doc_data["python_supported"])

    def test_build_check_in_sync(self):
        res = subprocess.run(
            [sys.executable, str(BASE / "build.py"), "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(res.returncode, 0, msg=res.stderr + res.stdout)


if __name__ == "__main__":
    unittest.main()

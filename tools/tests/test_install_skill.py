"""Exercise the installer and installed CLIs in disposable projects and homes."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import install_skill


class SkillInstall(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.project = Path(directory.name).resolve() / "sample project"
        self.project.mkdir()
        self.home = self.project.parent / "personal"
        self.home.mkdir()
        self.dest = self.project / ".agents" / "skills" / "removing-ai-slop"

    def cli(self, *args, status=0):
        proc = subprocess.run(
            [sys.executable, "-B", TOOLS / "install_skill.py", *args],
            cwd=self.project, capture_output=True, text=True, encoding="utf-8",
            env=dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home),
                     PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"),
        )
        self.assertEqual(proc.returncode, status, proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        return proc.stdout if status == 0 else proc.stderr

    def test_scope_is_explicit_and_dry_run_writes_nothing(self):
        self.cli("codex", status=2)
        self.cli("codex", "--user", "--project", ".", status=2)
        self.cli("codex", "--project", "absent", status=2)
        preview = self.cli("codex", "--project", ".", "--dry-run")
        self.assertIn(str(self.dest), preview)
        self.assertIn("tools/grade.py", preview)
        self.assertEqual(list(self.project.iterdir()), [])
        self.assertEqual(list(self.home.iterdir()), [])

    def test_project_and_personal_locations(self):
        for host, project_root, user_root in (
            ("codex", ".agents", ".agents"), ("claude", ".claude", ".claude"),
            ("gemini", ".gemini", ".gemini"), ("copilot", ".github", ".copilot"),
        ):
            with self.subTest(host=host):
                self.cli(host, "--project", self.project)
                self.cli(host, "--user")
                for path in (self.project / project_root, self.home / user_root):
                    skill = path / "skills" / "removing-ai-slop"
                    for name in ("SKILL.md", "LICENSE", "chapters/games.md", "references/README.md",
                                 "docs/PROFILES.md", ".slopgate.json.example"):
                        self.assertEqual((skill / name).read_bytes(),
                                         (TOOLS.parent / name).read_bytes())
                    for name in ("corpus", "assets", "reports", ".git", "tools/tests"):
                        self.assertFalse((skill / name).exists())

    def test_installed_tools_run_outside_the_source_checkout(self):
        self.cli("codex", "--project", ".")
        (self.project / "draft.md").write_text("The pump ran for six minutes.", encoding="utf-8")
        for tool, key in (("grade", "score"), ("slopgate", "overall_score")):
            with self.subTest(tool=tool):
                report = subprocess.check_output(
                    [sys.executable, "-B", self.dest / "tools" / (tool + ".py"),
                     "draft.md", "--format", "json"], cwd=self.project,
                )
                self.assertEqual(json.loads(report)[key], 100)

    def test_update_preserves_notes_and_is_idempotent(self):
        # Treat one temporary copy as a checkout and another as an installation.
        self.cli("codex", "--project", ".")
        self.assertIn("Already current", self.cli("codex", "--project", "."))
        old = (self.dest / "SKILL.md").read_bytes()
        with patch.object(install_skill, "ROOT", self.dest):
            install_skill.install("claude", self.project)
            copy = self.project / ".claude" / "skills" / "removing-ai-slop"
            notes = copy / "local.md"
            notes.write_text("Keep these notes.", encoding="utf-8")
            (self.dest / "SKILL.md").write_bytes(old + b"\nChanged.\n")
            with self.assertRaisesRegex(ValueError, "--update"):
                install_skill.install("claude", self.project)
            preview = install_skill.install("claude", self.project, update=True, dry_run=True)
            self.assertIn("SKILL.md", preview)
            self.assertEqual((copy / "SKILL.md").read_bytes(), old)
            install_skill.install("claude", self.project, update=True)
            self.assertEqual((copy / "SKILL.md").read_bytes(), old + b"\nChanged.\n")
            self.assertIn("Already current", install_skill.install("claude", self.project))
        self.assertEqual(notes.read_text(encoding="utf-8"), "Keep these notes.")

    def test_update_refuses_modified_and_unmanaged_skills(self):
        self.dest.mkdir(parents=True)
        self.assertIn("Unmanaged", self.cli("codex", "--project", ".", "--update", status=2))
        self.dest.rmdir()
        self.cli("codex", "--project", ".")
        chapter = self.dest / "chapters" / "ux.md"
        chapter.write_bytes(b"My own review.\n")
        self.assertIn("Local changes", self.cli("codex", "--project", ".", "--update", status=2))
        self.assertEqual(chapter.read_bytes(), b"My own review.\n")

    def test_linked_parent_cannot_redirect_installation(self):
        try:
            (self.project / ".agents").symlink_to(self.home, target_is_directory=True)
        except OSError as exc:
            self.skipTest(f"Directory symlinks unavailable on this account ({exc})")
        self.assertIn("Linked path", self.cli("codex", "--project", ".", status=2))
        self.assertEqual(list(self.home.iterdir()), [])


if __name__ == "__main__":
    unittest.main()

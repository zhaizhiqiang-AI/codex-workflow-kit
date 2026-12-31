import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class KitTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.dest = self.home / ".codex"

    def call(self, *args, code=0):
        result = subprocess.run([sys.executable, *args], cwd=self.home,
                                env=dict(os.environ, CODEX_HOME="", HOME=str(self.home), USERPROFILE=str(self.home)),
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout

    def manage(self, *args):
        self.call(ROOT / "manage.py", *args)

    def test_install_repeat_and_remove(self):
        self.manage("install", "--dry-run")
        self.assertFalse(self.dest.exists())
        self.manage("install")
        self.manage("install")
        self.assertEqual(len(list(self.dest.glob("skills/*/SKILL.md"))), 8)
        self.manage("uninstall", "--dry-run")
        self.assertTrue((self.dest / "AGENTS.md").exists())
        self.manage("uninstall")
        self.assertFalse(any(p.is_file() for p in self.dest.rglob("*")))
        self.assertFalse((self.dest / "AGENTS.md").exists())

    def test_existing_and_modified(self):
        old = self.dest / "skills/tool-selector/SKILL.md"
        old.parent.mkdir(parents=True)
        rules = self.dest / "AGENTS.md"
        for file in [old, rules]:
            file.write_text("custom")
        self.manage("install")
        edited = self.dest / "skills/task-planning/plan.md"
        edited.write_text("edited")
        self.manage("uninstall")
        for file in [old, rules]:
            self.assertEqual(file.read_text(), "custom")
        self.assertEqual(edited.read_text(), "edited")
        self.assertTrue(edited.with_name("SKILL.md").exists())

    def test_preferences(self):
        self.manage("install", "--skills-only")
        self.assertFalse((self.dest / "AGENTS.md").exists())
        pref = self.dest / "skills/long-term-memory/scripts/preferences.py"
        self.call(pref, "set", "slides", "ratio", "16:9")
        self.call(pref, "set", "slides", "ratio", "4:3")
        self.call(pref, "set", "web", "style", "简洁")
        self.assertEqual(self.call(pref, "get", "slides").strip(), "slides.ratio = 4:3")
        self.call(pref, "forget", "slides", "ratio")
        self.manage("uninstall")
        self.assertEqual(self.call(ROOT / pref.relative_to(self.dest), "list").strip(),
                         "web.style = 简洁")

    def test_incomplete_package(self):
        package = self.home / "package"
        shutil.copytree(ROOT / "skills", package / "skills")
        shutil.copy(ROOT / "manage.py", package)
        shutil.copy(ROOT / "AGENTS.md", package)
        (package / "skills/long-term-memory/scripts/preferences.py").unlink()
        self.call(package / "manage.py", "install", code=2)
        self.assertFalse(self.dest.exists())

    def test_verify(self):
        check = ROOT / "skills/self-verification/scripts/check_files.py"
        sample = self.home / "sample.json"
        sample.write_text("{}")
        self.call(check, sample)
        sample.write_text("{")
        self.call(check, sample, code=1)
        self.call(check, "missing", code=1)

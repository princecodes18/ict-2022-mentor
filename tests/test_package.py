"""Installer and release tests in throwaway home and project folders: python -m unittest discover -s tests"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO), str(REPO / "skills/ict-2022-mentor/scripts")]
sys.dont_write_bytecode = True
import build_release  # noqa: E402
import test_lookup  # noqa: E402

LISTED = (REPO / "release-files.txt").read_text(encoding="utf-8").split()
SKILL = "skills/ict-2022-mentor"


class Install(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="ict téšt ")
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        self.home, self.project, self.clone = self.tmp / "home Zoë", self.tmp / "my prøject", self.tmp / "a clone"
        self.home.mkdir(), self.project.mkdir()
        for name in LISTED:
            (self.clone / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO / name, self.clone / name)
        self.env = {k: v for k, v in os.environ.items() if k not in ("ICT_2022_LIBRARY", "CODEX_HOME")}
        self.env.update(HOME=str(self.home), USERPROFILE=str(self.home), PYTHONDONTWRITEBYTECODE="1")
        self.claude, self.agents = (self.home / d / SKILL for d in (".claude", ".agents"))

    def run_py(self, *args, code=0):
        r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, encoding="utf-8", env=self.env, cwd=self.tmp)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return r.stdout + r.stderr

    def install(self, *args, code=0):
        return self.run_py(self.clone / "install.py", *args, code=code)

    def helper(self, folder, *args, code=0):
        return self.run_py(folder / "scripts/lookup.py", *args, code=code)

    def library(self):
        lib = self.tmp / "my librarý"
        test_lookup.episode(lib / "x", test_lookup.HEADINGS)
        shutil.move(str(lib / "x" / "Ep 1 é"), str(lib / "Episode 1 é"))
        return lib

    def test_all_clients_work_after_the_clone_is_deleted(self):
        self.install()
        for folder in (self.claude, self.agents):
            files = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
            self.assertEqual(files, {n[len(SKILL) + 1:] for n in LISTED if n.startswith(SKILL)} | {".install.json"})
        shutil.rmtree(self.clone)
        for folder in (self.claude, self.agents):
            self.assertIn("OK (skill files only)", self.helper(folder, "check"))
            self.assertIn("E41:S32", self.helper(folder, "search", "what is his rule after a losing trade"))
            quiz = self.helper(folder, "quiz", "41")
            self.assertEqual(len(re.findall(r"^\d\. ", quiz, re.M)), 3)
            self.assertIn("A: ", self.helper(folder, "answer", "41", "1"))

    def test_repeat_and_dry_run(self):
        self.assertIn("Would install", self.install("--dry-run"))
        self.assertEqual(list(self.home.iterdir()), [])
        self.install()
        self.assertIn("(0 files to write, 0 to remove", self.install("update"))
        self.assertIn("files intact", self.install("status"))

    def test_project_scope_and_single_target(self):
        out = self.install("--project", self.project, "--target", "claude")
        self.assertTrue((self.project / ".claude" / SKILL / "SKILL.md").is_file())
        self.assertFalse((self.project / ".agents").exists() or (self.home / ".claude").exists(), out)

    def test_update_keeps_config_and_removes_obsolete_files(self):
        lib = self.library()
        (self.clone / SKILL / "old.md").write_text("old", encoding="utf-8")
        with open(self.clone / "release-files.txt", "a", encoding="utf-8") as f:
            f.write(f"{SKILL}/old.md\n")
        self.install("--library", lib)
        shutil.copyfile(REPO / "release-files.txt", self.clone / "release-files.txt")
        (self.clone / "VERSION").write_text("9.9.9\n", encoding="utf-8")
        (self.claude / "mine.md").write_text("mine", encoding="utf-8")
        self.install()
        self.assertFalse((self.claude / "old.md").exists())
        self.assertTrue((self.claude / "mine.md").is_file())
        self.assertEqual(json.loads((self.claude / "config.json").read_text(encoding="utf-8"))["library_root"], str(lib))
        self.assertIn("slide_001.png", self.helper(self.claude, "chart", "1", "00:00:05"))
        lib.rename(self.tmp / "moved")
        self.assertIn("Library root not found", self.helper(self.claude, "check", code=1))
        self.install("--library", self.tmp / "moved")
        self.assertIn("slide_001.png", self.helper(self.claude, "chart", "1", "1"))

    def test_older_unmanaged_copy_is_backed_up_not_overwritten(self):
        """The 24-episode version was copied by hand, so it has no install record."""
        shutil.copytree(self.clone / SKILL, self.agents)
        guide = self.agents / "references/episodes.md"
        guide.write_text(guide.read_text(encoding="utf-8").split("## Episode 25\n")[0], encoding="utf-8")
        shutil.rmtree(self.agents / "references/lessons")
        (self.agents / "config.json").write_text('{"library_root": "/somewhere"}', encoding="utf-8")
        before = guide.read_bytes()
        self.assertIn("was not made by this installer", self.install(code=1))
        self.assertEqual(guide.read_bytes(), before)
        self.assertFalse(self.claude.exists(), "one conflict must stop every target")
        self.install("--force")
        self.assertIn("## Episode 41", guide.read_text(encoding="utf-8"))
        self.assertIn("/somewhere", (self.agents / "config.json").read_text(encoding="utf-8"))
        backup, = (self.home / ".ict-2022-mentor-backups").iterdir()
        self.assertEqual((backup / "references/episodes.md").read_bytes(), before)

    def test_local_edits_survive_update_and_uninstall(self):
        self.install("--target", "claude")
        skill = self.claude / "SKILL.md"
        skill.write_text("my edit", encoding="utf-8")
        self.assertIn("has local edits", self.install("--target", "claude", code=1))
        self.assertIn("edited: SKILL.md", self.install("status"))
        self.assertIn("edited files kept: SKILL.md", self.install("uninstall"))
        self.assertEqual([p.name for p in self.claude.rglob("*")], ["SKILL.md"])

    def test_uninstall_respects_the_shared_copy_and_config(self):
        self.install()
        (self.agents / "config.json").write_text("{}", encoding="utf-8")
        self.assertIn("still used by antigravity", self.install("uninstall", "--target", "codex"))
        self.assertTrue((self.agents / "SKILL.md").is_file())
        self.install("uninstall", "--target", "antigravity", "--target", "claude")
        self.assertFalse(self.claude.exists())
        self.assertEqual([p.name for p in self.agents.iterdir()], ["config.json"])

    def test_duplicates_are_reported(self):
        old = self.home / ".codex" / SKILL
        old.mkdir(parents=True)
        (old / "SKILL.md").write_text("old", encoding="utf-8")
        self.assertIn(f"another copy: {old}", self.install())
        self.assertIn(f"another copy: {self.claude}", self.install("--project", self.project))

    def test_incomplete_download_and_wrong_library_change_nothing(self):
        self.assertIn("No episode folders", self.install("--library", self.project, code=1))
        (self.clone / SKILL / "references/lessons/episode-41.md").unlink()
        self.assertIn("episode-41.md is missing", self.install(code=1))
        self.assertEqual(list(self.home.iterdir()), [])


class Release(unittest.TestCase):
    def test_guide_covers_every_episode(self):
        """Fails when the guide stops early, whatever the lookup helper reports."""
        guide = (REPO / SKILL / "references/episodes.md").read_text(encoding="utf-8")
        entries = dict(re.findall(r"^## Episode (\d+)\n(.*?)(?=^## |\Z)", guide, re.M | re.S))
        self.assertEqual(sorted(map(int, entries)), list(range(1, 42)))
        for n, body in entries.items():
            self.assertGreater(len(body), 400, f"Episode {n}")
            self.assertIn(f"E{n}:", body)
        skill = (REPO / SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(skill, r"\A---\nname: ict-2022-mentor\ndescription: .*Episodes 1-41")
        self.assertLess(len(re.search(r"description: (.*)", skill)[1]), 1025)

    def test_zip_holds_exactly_the_listed_text_files(self):
        with tempfile.TemporaryDirectory() as d:
            with zipfile.ZipFile(build_release.build(Path(d))) as z:
                names = z.namelist()
                self.assertEqual([n.split("/", 1)[1] for n in names], LISTED)
                for n in names:
                    self.assertRegex(n, r"(\.(md|py|yaml|yml|txt)|/VERSION|/\.git(ignore|attributes))$")
                    text = z.read(n).decode("utf-8")
                    self.assertNotRegex(text, r"[A-Za-z]:\\+Users|/(Users|home)/[a-z]|gh[pousr]_\w{20}|[\w.]+@gmail", n)

    @unittest.skipUnless((REPO / ".git").exists(), "not a clone")
    def test_git_tracks_exactly_the_listed_files(self):
        out = subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True, text=True, check=True).stdout
        self.assertEqual(sorted(out.split()), sorted(LISTED))


if __name__ == "__main__":
    unittest.main()

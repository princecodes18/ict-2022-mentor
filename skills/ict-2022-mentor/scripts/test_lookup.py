"""Regression tests: python scripts/test_lookup.py

Parser uses synthetic notes. Standalone tests a copy of the skill with no library. Library needs the real one and is skipped without it.
"""
import contextlib
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
import lookup as L

HEADINGS = """## 8.1 Conceptual questions

1. Q one?
2. Q two?
   - with a second line

## 8.2 Application questions

1. Q three?

## 8.3 Answers

**8.1**

1. A one.
2. A two,
   continued.

**8.2**

1. A three.
"""
BOLD = re.sub(r"^## (.*)$", r"**\1**", HEADINGS, flags=re.M)
CONTINUOUS = "## 8.1 Questions\n\n1. Q one?\n\n## 8.2 More\n\n2. Q two?\n\n## 8.5 Answers\n\n**1.** A one.\n\n**2.** A two.\n"


def episode(folder, part8, row="| 1 | `slide_001.png` | 00:00:05 | 00:00:00 – 00:00:10 | T | D |"):
    d = Path(folder) / "Ep 1 é"
    (d / "screenshots").mkdir(parents=True, exist_ok=True)
    (d / "screenshots" / "slide_001.png").write_bytes(b"\x89PNG")
    (d / L.INDEX).write_text(row + "\n", encoding="utf-8")
    (d / L.NOTES).write_text("# Mentorship — Episode 1 (Final)\n## Title\n\n# Part 1 — O\n\n**1.1 Bold label**\n\nx\n\n"
                             "## Slide 1 — T\n\nbody\n\n# Part 8 — Self-Assessment\n\n" + part8, encoding="utf-8")
    return L.Episode(d / L.NOTES)


class Parser(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="ict test ")
        self.addCleanup(self.tmp.cleanup)

    def test_heading_and_bold_formats_agree(self):
        qa = episode(self.tmp.name, HEADINGS).questions()
        self.assertEqual(qa, episode(self.tmp.name, BOLD).questions())
        self.assertEqual(len(qa), 3)
        self.assertEqual(qa[1], ("Q two?\n   - with a second line", "A two,\n   continued."))
        self.assertEqual(qa[2], ("Q three?", "A three."))  # numbering restarts at the boundary

    def test_continuous_numbering_with_bold_answers(self):
        self.assertEqual(episode(self.tmp.name, CONTINUOUS).questions(), [("Q one?", "A one."), ("Q two?", "A two.")])

    def test_bad_quizzes_are_reported(self):
        for bad in ("", "1. Orphan?\n", BOLD.replace("1. A three.\n", ""), BOLD.replace("2. A two,", "3. A two,"),
                    # Right numbers, wrong subsection: an answer moved across the boundary.
                    "**8.1 Q**\n\n1. a?\n\n**8.2 Q**\n\n1. b?\n\n**8.3 Answers**\n\n**8.2**\n\n1. b\n\n**8.1**\n\n1. a\n"):
            with self.subTest(bad), self.assertRaisesRegex(ValueError, "E1:P8"):
                episode(self.tmp.name, bad).questions()

    def test_bold_sections_and_malformed_rows(self):
        ep = episode(self.tmp.name, BOLD, "| 1 | `slide_001.png` | 00:00:05 | T | D |")
        self.assertIn("1.1", ep.sections)
        self.assertIn("malformed slide row", ep.problems[0])

    def test_missing_episode_fails_check(self):
        episode(self.tmp.name, BOLD)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertFalse(L.check(Path(self.tmp.name), L.load(Path(self.tmp.name))))
        self.assertIn("E41 is missing", out.getvalue())


def run(*args, **kw):
    return subprocess.run([sys.executable, "-B", str(L.SKILL / "scripts" / "lookup.py"), *args],
                          capture_output=True, text=True, encoding="utf-8", **kw)


class Standalone(unittest.TestCase):
    """A fresh copy without config.json or a library, as a new user would install it."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="ict copy ")
        self.addCleanup(tmp.cleanup)
        self.skill = Path(tmp.name) / "ict-2022-mentor"
        shutil.copytree(L.SKILL, self.skill, ignore=shutil.ignore_patterns("config.json", "__pycache__"))
        self.env = {k: v for k, v in os.environ.items() if k != "ICT_2022_LIBRARY"}

    def run_copy(self, *args):
        r = subprocess.run([sys.executable, "-B", str(self.skill / "scripts" / "lookup.py"), *args],
                           capture_output=True, text=True, encoding="utf-8", env=self.env)
        return r.returncode, r.stdout + r.stderr

    def damaged(self, name, old, new):
        path = self.skill / "references" / name
        text = path.read_text(encoding="utf-8")
        self.assertRegex(text, old)
        path.write_text(re.sub(old, new, text, count=1, flags=re.S), encoding="utf-8")
        code, out = self.run_copy("check")
        self.assertEqual(code, 1, out)
        path.write_text(text, encoding="utf-8")
        self.assertEqual(self.run_copy("check")[0], 0)
        return out

    def test_every_episode_has_questions_and_answers(self):
        self.assertEqual(self.run_copy("check")[0], 0)
        for ep in ("1", "24", "25", "41"):
            quiz, answer = self.run_copy("quiz", ep), self.run_copy("answer", ep, "3")
            self.assertEqual((quiz[0], answer[0]), (0, 0))
            self.assertEqual(len(re.findall(r"^\d\. ", quiz[1], re.M)), 3)
            self.assertIn(f"E{ep}:S", answer[1])
            self.assertNotIn(f"E{ep}:", quiz[1])
        self.assertEqual(self.run_copy("answer", "41", "4")[0], 1)

    def test_plain_questions_reach_the_lesson(self):
        for question, expected in (("does a liquidity void have to fill completely", "E38:S7"),
                                   ("why did he wait for 3,915.25", "E33:S8"),
                                   ("what is his rule after a losing trade", "E41:S32"),
                                   ("NQ makes a lower low but ES does not, which do I buy", "E29:S9"),
                                   ("did episode 28 have any narration", "E28:S1")):
            with self.subTest(question):
                self.assertIn(expected, self.run_copy("search", question, "--limit", "3")[1])

    def test_unsupported_topics_and_charts_are_refused(self):
        self.assertTrue(self.run_copy("concept", "what is an inversion fair value gap")[1].startswith("## Not taught"))
        self.assertTrue(self.run_copy("concept", "IFVG")[1].startswith("## Not taught"))
        code, out = self.run_copy("chart", "23", "12")
        self.assertEqual(code, 1)
        self.assertIn("Do not describe the chart", out)

    def test_missing_late_episode_is_reported(self):
        out = self.damaged("episodes.md", r"## Episode 41\n.*", "")
        self.assertIn("Episode 41 has no usable guide entry", out)
        self.assertNotIn("Episode 40", out)

    def test_guide_truncated_at_24_is_reported(self):
        out = self.damaged("episodes.md", r"## Episode 25\n.*", "")
        self.assertEqual(re.findall(r"Episode (\d+) has no usable", out), [str(n) for n in range(25, 42)])

    def test_missing_lesson_or_wrong_citation_is_reported(self):
        self.assertIn("lessons/episode-41.md: 0 teaching points", self.damaged("lessons/episode-41.md", r"- \*\*.*", ""))
        self.assertIn("cites no passage of Episode 41", self.damaged("lessons/episode-41.md", r"\(E41:[^)]*\)", "(E40:S1)"))
        self.assertIn("expected 3", self.damaged("practice-answers.md", r"## Episode 41\n.*", ""))


@unittest.skipIf(run("chart", "1", "1").returncode, "library not connected")
class Library(unittest.TestCase):
    def ok(self, *args, **kw):
        r = run(*args, **kw)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r.stdout

    def test_check(self):
        self.assertTrue(self.ok("check").rstrip().endswith("OK"))

    def test_known_charts(self):
        for ep, time, slide, still in (("23", "00:05:45", 12, "00:05:30"), ("41", "00:31:45", 32, "00:31:13")):
            out = self.ok("chart", ep, time)
            self.assertIn(f"slide {slide}:", out)
            self.assertIn(f"still captured {still}", out)
            self.assertTrue(Path(re.search(r"\]\(<([^>]+\.png)>", out)[1]).is_file())
        self.assertIn("diagram_03_may5_no_setup.png", self.ok("show", "E24:D3"))

    def test_broken_citation_fails_check(self):
        with tempfile.TemporaryDirectory(prefix="ict copy ") as d:
            skill = shutil.copytree(L.SKILL, Path(d) / "skill", ignore=shutil.ignore_patterns("__pycache__"))
            path = skill / "references" / "lessons" / "episode-41.md"
            path.write_text(path.read_text(encoding="utf-8").replace("E41:S2,", "E41:S99,", 1), encoding="utf-8")
            root = Path(re.search(r"\]\(<([^>]+\.png)>", self.ok("chart", "41", "1"))[1]).parents[3]
            r = subprocess.run([sys.executable, "-B", str(skill / "scripts" / "lookup.py"), "--root", str(root), "check"],
                               capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.returncode, 1)
            self.assertIn("ERROR episode-41.md: E41:S99 does not resolve", r.stdout)

    def test_overlapping_slides_and_restarted_quiz_numbers(self):
        self.assertIn("covers", self.ok("show", "E3:S25", "E3:S26"))
        self.assertIn("overlap in the source index", self.ok("check"))
        for ep in ("31", "32"):
            count = len(re.findall(r"^\d+\. ", self.ok("quiz", ep), re.M))
            self.assertGreaterEqual(count, 5)
            for q in range(1, count + 1):
                self.assertIn("\nA: ", self.ok("answer", ep, str(q)))

    def test_episode_41_boundary(self):
        quiz = self.ok("quiz", "41")
        self.assertEqual(len(re.findall(r"^\d+\. ", quiz, re.M)), 10)
        self.assertNotIn("5 micros", quiz)
        self.assertIn("5 micros", self.ok("answer", "41", "7"))

    def test_search_never_shows_the_answer_key(self):
        self.assertNotRegex(self.ok("search", "answers", "--limit", "500"), r"E\d+:(8\.|P8)")

    def test_other_directory_with_spaces(self):
        with tempfile.TemporaryDirectory(prefix="some dir ") as d:
            self.assertIn("slide 32:", self.ok("chart", "41", "31:45", cwd=d))
            self.assertNotEqual(run("--root", d, "check").returncode, 0)
            self.assertNotEqual(run("check", env={**os.environ, "ICT_2022_LIBRARY": d}).returncode, 0)


if __name__ == "__main__":
    unittest.main()

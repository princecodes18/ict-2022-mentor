# Changelog

## 1.0.0

First GitHub release. It replaces hand-copied versions, including the 24-episode one.

- Covers all 41 episodes: 41 lesson files with 618 cited teaching points, and 123 practice questions with separate answers.
- Works without the lecture library. Connecting a library adds the original notes, charts and full quizzes.
- Accepts plain-language questions, dates and episode numbers.
- `check` fails if a late episode is missing, even when the library itself is complete.
- One installer for Claude Code, Codex and Antigravity. It backs up older copies and keeps `config.json` and your edits.

**Upgrading a hand-copied version:** run `python install.py`. If it stops because the existing copy differs, run `python install.py --force`. That saves the whole old folder in `~/.ict-2022-mentor-backups/` first. An old copy in `~/.codex/skills/` is reported, not changed; see the README.

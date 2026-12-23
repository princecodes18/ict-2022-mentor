# ICT 2022 Mentor

A study skill for the 2022 ICT Mentorship, YouTube Episodes 1–41. It explains lessons, compares them, quizzes you one question at a time, and finds the slide for a lecture time. It runs in Claude Code, OpenAI Codex and Google Antigravity on Windows, macOS and Linux.

The skill contains original study summaries and practice questions. It does not contain the lecture notes, PDFs or screenshots. You can study without them; with your own copy connected, it can also open the notes and charts.

This is education on historical charts, not trading advice.

## Install

You need Python 3.9 or later, and Git with the [GitHub CLI](https://cli.github.com/). This repository is private, so sign in once with an account that has access: `gh auth login`.

**Windows (PowerShell)**

```powershell
gh repo clone princecodes18/ict-2022-mentor
python ict-2022-mentor/install.py
```

**macOS and Linux**

```bash
gh repo clone princecodes18/ict-2022-mentor
python3 ict-2022-mentor/install.py
```

If `python` is not found on Windows, use `py`. The rest of this page writes `python`; use `python3` on macOS and Linux. No administrator rights are needed, and you can delete the clone afterwards.

### Install from the ZIP

Download the ZIP and its checksum from the [releases page](https://github.com/princecodes18/ict-2022-mentor/releases), or run:

```bash
gh release download v1.0.0 -R princecodes18/ict-2022-mentor
```

Compare the checksum with the `.sha256` file: `Get-FileHash ict-2022-mentor-1.0.0.zip` on Windows, `shasum -a 256 -c ict-2022-mentor-1.0.0.zip.sha256` on macOS, `sha256sum -c ict-2022-mentor-1.0.0.zip.sha256` on Linux. Extract it and run `python install.py` in the extracted folder.

To install without the script, copy `skills/ict-2022-mentor` into one of the folders below.

## Choose where it goes

| Client | Personal (default) | Project (`--project DIR`) |
|---|---|---|
| Claude Code | `~/.claude/skills/ict-2022-mentor/` | `.claude/skills/ict-2022-mentor/` |
| Codex and Antigravity | `~/.agents/skills/ict-2022-mentor/` | `.agents/skills/ict-2022-mentor/` |

```bash
python install.py --target claude              # or codex, or antigravity; repeat for several
python install.py --project path/to/project    # one project only
python install.py --dry-run                    # show the changes without making them
python install.py status                       # versions, local edits and duplicates
```

Codex and Antigravity share one folder, so installing for either makes the skill visible to both.

## Start using it

| Client | Load the skill | Ask for it |
|---|---|---|
| Claude Code | Picked up automatically. If it is missing, run `/reload-skills` or restart. | `/ict-2022-mentor` |
| Codex | Picked up automatically. If it is missing, restart Codex and look in `/skills`. | `$ict-2022-mentor` |
| Antigravity | Start a new conversation; restart the app if it is missing. | `/ict-2022-mentor`, or mention it by name |

Name the skill in Codex: recent versions do not show the model a skill's description until it is chosen.

Try:

- "Use ict-2022-mentor: what does Episode 41 teach about moving the stop?"
- "Use ict-2022-mentor to quiz me on Episode 41, one question at a time."
- "Use ict-2022-mentor: what is on the chart in Episode 41 at 00:31:45?" (needs the library)

These are local skills. Cloud or remote sessions do not read your home folder; use a project install and commit it to that repository.

## Connect your lecture library

If you have the lecture folders (`Episode2_Lecture_Study_Notes` and so on), copy them to the computer and run:

```bash
python install.py --library "path/to/library"
```

The path is saved in `config.json` inside each installed copy and survives updates. The library is only read. Run the same command again if you move it. For one session, set the environment variable `ICT_2022_LIBRARY` instead. The order is `--root`, then `ICT_2022_LIBRARY`, then `config.json`.

## Check, update, roll back, remove

**Check** the lessons, the library and every reference:

```bash
python ~/.claude/skills/ict-2022-mentor/scripts/lookup.py check
```

It ends in `OK`, or `OK (skill files only)` without a library. For the other clients use `~/.agents/skills`.

**Update** from the clone:

```bash
git pull
python install.py
```

The installer keeps `config.json` and any files you added. If you edited a skill file, it stops before changing anything. `--force` copies the whole folder to `~/.ict-2022-mentor-backups/` and then replaces the file.

**Upgrade the 24-episode version.** It was copied by hand, so the installer stops and lists the files that differ. Run `python install.py --force` to back it up and replace it. If `status` reports a copy in `~/.codex/skills/`, Codex may list the skill twice. Install with `--library` so the new copy knows your library, then move the old folder out of `~/.codex/skills/`.

**Roll back** with `git checkout v1.0.0` (any release tag) and `python install.py`, or copy a folder back from `~/.ict-2022-mentor-backups/`.

**Remove** with `python install.py uninstall`, adding `--target` or `--project` as you did when installing. `config.json` and edited files stay. The shared Codex and Antigravity copy stays until you remove both.

## If the skill is missing or outdated

Run `python install.py status`. A second copy can hide the new one: Claude Code prefers a personal copy over a project copy, and Antigravity prefers `~/.gemini/config/skills/` over `~/.agents/skills/`. Codex lists both copies.

**Codex on Windows says it cannot run Python.** Its sandbox can block a Python installed in your user folder. Codex then uses its bundled Python or reads the lesson files directly, so answers still work. Approving the command when Codex asks also works.

## Development

```bash
python -m unittest discover -s tests
python skills/ict-2022-mentor/scripts/test_lookup.py
python build_release.py
```

`release-files.txt` lists every file that may be installed or released. Tests fail if the repository holds anything else. Library tests run only when a library is connected; the automated runs use made-up notes.

## Rights

No licence is granted. The mentorship belongs to its author, and this project is not affiliated with them.

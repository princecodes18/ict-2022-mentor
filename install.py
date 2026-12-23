#!/usr/bin/env python3
"""Install, update, inspect or remove the ict-2022-mentor skill. Python 3.9+, standard library only.

    python install.py                      install or update for Claude Code, Codex and Antigravity
    python install.py status               show installed copies, local edits and duplicates
    python install.py uninstall            remove unmodified skill files (config.json is kept)
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path, PurePosixPath

NAME = "ict-2022-mentor"
REPO = Path(__file__).resolve().parent
SOURCE = REPO / "skills" / NAME
CLIENTS = {"claude": ".claude/skills", "codex": ".agents/skills", "antigravity": ".agents/skills"}
RECORD = ".install.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def release_files():
    """Skill files named in release-files.txt, as {relative path: hash}. Nothing else is ever copied."""
    prefix = f"skills/{NAME}/"
    names = [x[len(prefix):] for x in (REPO / "release-files.txt").read_text(encoding="utf-8").split("\n") if x.startswith(prefix)]
    missing = [n for n in names if not (SOURCE / n).is_file()]
    if missing or "SKILL.md" not in names:
        sys.exit(f"This download is incomplete: {', '.join(missing) or 'SKILL.md'} is missing. Nothing was changed.")
    return {n: digest(SOURCE / n) for n in names}


def record(folder):
    """What this installer last wrote here, or None for a hand-made or older copy."""
    try:
        data = json.loads((folder / RECORD).read_text(encoding="utf-8"))
        data["files"] = {n: h for n, h in data["files"].items() if not PurePosixPath(n).is_absolute() and ".." not in PurePosixPath(n).parts}
        return data
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        return None


def write(path, data):
    """Replace a file in one step, so an interrupted run never leaves half a file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def write_json(path, data):
    write(path, (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


def is_link(folder):
    return folder.is_symlink() or (folder.exists() and folder.resolve() != folder.parent.resolve() / folder.name)


def edited(folder, new=()):
    """Files that are neither what was installed nor what is about to be installed."""
    old = (record(folder) or {"files": {}})["files"]
    return [n for n in sorted({*old, *new}) if (folder / n).is_file() and digest(folder / n) not in (old.get(n), dict(new).get(n))]


def duplicates(folders, project):
    """Other copies of the skill that the same clients would also find."""
    home, codex = Path.home(), Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    places = {home / ".claude/skills": "Claude Code uses this personal copy instead of a project copy",
              home / ".agents/skills": "Codex and Antigravity read this personal copy",
              codex / "skills": "Codex may list this older location as a second copy",
              home / ".gemini/config/skills": "Antigravity prefers this copy over ~/.agents/skills",
              home / ".gemini/skills": "the Antigravity command line also reads this location",
              home / ".gemini/antigravity-cli/skills": "the Antigravity command line also reads this location",
              home / ".gemini/antigravity/skills": "an older Antigravity location"}
    if project:
        places.update({project / ".claude/skills": "project copy for Claude Code", project / ".agents/skills": "project copy for Codex and Antigravity",
                       project / ".agent/skills": "older Antigravity project location"})
    return [(p / NAME, why) for p, why in places.items() if (p / NAME / "SKILL.md").is_file() and p / NAME not in folders]


def install(folders, args):
    new, version = release_files(), (REPO / "VERSION").read_text(encoding="utf-8").strip()
    if args.library and not any(Path(args.library).expanduser().glob("*Episode*")):
        sys.exit(f"No episode folders found in {args.library}. Nothing was changed.")
    blocked = False
    for folder in folders:
        if is_link(folder):
            sys.exit(f"{folder} is a link to another folder. Remove the link first. Nothing was changed.")
        changes = edited(folder, new)
        if changes and not args.force:
            blocked = True
            reason = "has local edits" if record(folder) else "was not made by this installer and differs from this version"
            print(f"STOP  {folder} {reason}:\n      " + "\n      ".join(changes))
    if blocked:
        sys.exit("Nothing was changed. Run again with --force to back up the folder and then replace these files.")
    for folder, clients in folders.items():
        old = record(folder) or {"files": {}, "clients": []}
        write_files = [n for n in new if not (folder / n).is_file() or digest(folder / n) != new[n]]
        obsolete = [n for n in old["files"] if n not in new and (folder / n).is_file()]
        print(f"{'Would install' if args.dry_run else 'Installing'} {version} in {folder} "
              f"({len(write_files)} files to write, {len(obsolete)} to remove; was {old.get('version', 'unmanaged' if folder.exists() else 'absent')})")
        if edited(folder, new):
            backup = Path.home() / f".{NAME}-backups" / f"{time.strftime('%Y%m%d-%H%M%S')}-{time.time_ns() % 10**6:06d}{folder.parent.parent.name}"
            print(f"  {'Would back up' if args.dry_run else 'Backed up'} the current folder to {backup}")
            if not args.dry_run:
                shutil.copytree(folder, backup)
        if args.dry_run:
            continue
        for n in write_files:
            write(folder / n, (SOURCE / n).read_bytes())
        for n in obsolete:
            (folder / n).unlink()
        write_json(folder / RECORD, {"version": version, "clients": sorted({*old.get("clients", []), *clients}), "files": new})
        if args.library:
            write_json(folder / "config.json", {"library_root": str(Path(args.library).expanduser().resolve())})
    if any(f.parent.parent.name == ".agents" for f in folders):
        print("Codex and Antigravity share .agents/skills, so both can see that copy.")


def uninstall(folders, args):
    for folder, clients in folders.items():
        old = record(folder)
        if not old:
            print(f"Skipped {folder}: " + ("not made by this installer; remove it by hand if you no longer need it" if folder.exists() else "not installed"))
            continue
        left = [c for c in old.get("clients", []) if c not in clients]
        if left:
            print(f"Kept {folder}: still used by {', '.join(left)}. Add --target {' --target '.join(left)} to remove it.")
            if not args.dry_run:
                write_json(folder / RECORD, {**old, "clients": left})
            continue
        keep = edited(folder)
        print(f"{'Would remove' if args.dry_run else 'Removed'} {folder}" + (f"; edited files kept: {', '.join(keep)}" if keep else ""))
        if args.dry_run:
            continue
        for n in old["files"]:
            if n not in keep:
                (folder / n).unlink(missing_ok=True)
        (folder / RECORD).unlink()
        shutil.rmtree(folder / "scripts" / "__pycache__", ignore_errors=True)
        for d in sorted((p for p in [folder, *folder.rglob("*")] if p.is_dir()), reverse=True):
            if not any(d.iterdir()):
                d.rmdir()
        if folder.exists():
            print("  Left in place: " + ", ".join(sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())))


def status(folders, args):
    for folder in folders:
        old = record(folder)
        if not (folder / "SKILL.md").is_file():
            print(f"absent     {folder}")
        elif not old:
            print(f"unmanaged  {folder}")
        else:
            gone = [n for n in old["files"] if not (folder / n).is_file()]
            notes = [f"edited: {', '.join(edited(folder))}"] * bool(edited(folder)) + [f"missing: {', '.join(gone)}"] * bool(gone)
            print(f"{old['version']:<10} {folder} [{', '.join(old['clients'])}] {'; '.join(notes) or 'files intact'}"
                  f"{'; library configured' if (folder / 'config.json').is_file() else ''}")


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("action", nargs="?", choices=("install", "update", "status", "uninstall"), default="install", help="install and update do the same")
    p.add_argument("--target", action="append", choices=("all", *CLIENTS), help="repeat for several; default all")
    p.add_argument("--project", type=Path, metavar="DIR", help="install in this project instead of your home folder")
    p.add_argument("--library", metavar="DIR", help="folder with your own lecture notes; saved in config.json")
    p.add_argument("--dry-run", action="store_true", help="show what would happen")
    p.add_argument("--force", action="store_true", help="replace edited or unmanaged files after a backup")
    args = p.parse_args()
    if args.project and not args.project.is_dir():
        sys.exit(f"Project folder not found: {args.project}")
    base = args.project.resolve() if args.project else Path.home()
    chosen = list(CLIENTS) if not args.target or "all" in args.target else args.target
    folders = {}
    for c in chosen:
        folders.setdefault(base / CLIENTS[c] / NAME, []).append(c)
    {"install": install, "update": install, "status": status, "uninstall": uninstall}[args.action](folders, args)
    for path, why in duplicates(folders, args.project and base):
        print(f"NOTE  another copy: {path} ({why})")


if __name__ == "__main__":
    main()

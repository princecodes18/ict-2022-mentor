#!/usr/bin/env python3
"""Look up the 2022 ICT Mentorship notes library. Read-only, standard library only.

  lookup.py concept "order block"      curated concept entry with evidence refs; plain questions work too
  lookup.py search "sweep" --ep 23     lesson points, then full-text search over sections and slides
  lookup.py show E3:S16 E4:3.3 E24:D3  source text (or image link) for a ref
  lookup.py chart 23 00:05:45          slide(s) covering a lecture time, or: chart 23 12
  lookup.py quiz 2                     self-assessment questions WITHOUT answers
  lookup.py answer 2 5                 the notes' answer to question 5
  lookup.py check                      reconcile episode coverage, inventory, links and all skill refs

Without a library, concept, search, quiz, answer and check use the lessons and practice files in the skill;
show lists the lesson points that cite a ref, and chart is unavailable.

Refs: E<episode>: + S<slide> | <section, e.g. 3.3> | P<part> | D<diagram>
Library root: --root, else $ICT_2022_LIBRARY, else config.json beside SKILL.md.
"""
import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
# Fixed on purpose: never derive these from what is on disk, or a missing episode would pass.
EXPECTED = {"episodes": 41, "notes": 41, "indexes": 41, "pdfs": 41, "screenshots": 1963, "diagrams": 121}
REF = re.compile(r"\bE(\d+):(S\d+|D\d+|P\d|\d\.\d+)")
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
NOTES, INDEX, PDF = "Complete_Study_Notes.md", "screenshot_index.md", "Complete_Study_Notes.pdf"
# Episodes 1-31 write "## 8.1 Title"; later ones write "**8.1 Title**" for some or all subsections.
SUBSECTION = re.compile(r"(?:## |\*\*)(\d\.\d+) +(.+?)(?:\*\*)?\s*$")
ANSWER_GROUP = re.compile(r"\*\*(8\.\d+)\*\*\s*$")


def seconds(text):
    parts = [int(p) for p in text.split(":")]
    if not 2 <= len(parts) <= 3 or any(p > 59 for p in parts[1:]):
        raise ValueError(f"bad time {text!r}; use HH:MM:SS or MM:SS")
    total = 0
    for p in parts:
        total = total * 60 + p
    return total


def is_png(path):
    with path.open("rb") as f:
        return f.read(4) == b"\x89PNG"


def link(label, path, line=None):
    # Angle brackets keep the spaces in the library path valid in Markdown links.
    label = label.replace("[", "(").replace("]", ")")
    return f"[{label}](<{Path(path).as_posix()}{f':{line}' if line else ''}>)"


class Episode:
    def __init__(self, notes):
        self.dir, self.notes, self.index = notes.parent, notes, notes.parent / INDEX
        self.lines = notes.read_text(encoding="utf-8").split("\n")
        m = re.search(r"Episode (\d+)", self.lines[0])
        if not m:
            raise ValueError(f"no episode number in the title of {notes}")
        self.num = int(m[1])
        self.title = self.lines[1].lstrip("# ").replace(" — Complete Lecture Notes and Study Guide", "")
        self.slides, self.diagrams, self.problems = {}, {}, []
        rows = self.index.read_text(encoding="utf-8").split("\n") if self.index.is_file() else []
        if not rows:
            self.problems.append(f"missing or empty {self.index}")
        for i, line in enumerate(rows, 1):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if re.match(r"\|\s*\d+\s*\|", line):
                try:
                    num, name, frame, covers, title, description = cells
                    start, end = covers.split(" – ")
                    row = {"file": self.dir / "screenshots" / name.strip("`"), "frame": frame, "start": seconds(start),
                           "end": seconds(end), "covers": covers, "title": title, "description": description}
                    seconds(frame)
                except ValueError as e:
                    self.problems.append(f"{INDEX} line {i}: malformed slide row ({e})")
                    continue
                if int(num) in self.slides:
                    self.problems.append(f"{INDEX} line {i}: slide {num} listed twice")
                self.slides[int(num)] = row
            elif m := re.match(r"\|\s*`(diagrams/diagram_(\d+)[^`]*)`", line):
                self.diagrams[int(m[2])] = {"file": self.dir / m[1], "description": cells[1]}
        self.sections = self._sections()

    def _sections(self):
        """Map S16 / 3.3 / P6 to (heading, first line number, body lines)."""
        found = []
        for i, line in enumerate(self.lines):
            if m := re.match(r"## Slide (\d+)\b", line):
                found.append((i, 2, f"S{int(m[1])}"))
            elif m := SUBSECTION.match(line):
                found.append((i, 2, m[1]))
            elif m := re.match(r"# Part (\d)(?!\.)", line):
                found.append((i, 1, f"P{m[1]}"))
            elif re.match(r"#{1,2} ", line):
                found.append((i, 1, None))
        out = {}
        for pos, (i, level, key) in enumerate(found):
            if key:
                # A part runs to the next part; anything else runs to the next heading.
                later = (j for j, lv, _ in found[pos + 1:] if level == 2 or lv == 1)
                body = self.lines[i:next(later, len(self.lines))]
                if key[0] == "S":
                    # Each PNG sits just BEFORE its slide heading, so a trailing one is the next slide's.
                    body = [b for b in body if "](screenshots/" not in b]
                if key in out:
                    self.problems.append(f"{key} appears twice (second at line {i + 1})")
                out[key] = (self.lines[i].strip("#* "), i + 1, body)
        return out

    def questions(self):
        """Pair Part 8 questions with answers in order. Some episodes restart numbering in each subsection."""
        if "P8" not in self.sections:
            raise ValueError(f"E{self.num}:P8 self-assessment is missing")
        qs, ans, target, group = [], [], None, None
        for line in self.sections["P8"][2][1:]:
            if m := SUBSECTION.match(line):
                group, target = (None, ans) if "Answers" in m[2] else (m[1], qs)
            elif m := ANSWER_GROUP.match(line):
                group = m[1]
            elif m := re.match(r"\*{0,2}(\d+)\.\*{0,2} +(.*)", line):
                if target is None:
                    raise ValueError(f"E{self.num}:P8 item {m[1]} comes before any subsection label")
                target.append([group, m[1], m[2]])
            elif target and line.strip() and line.strip() != "---":
                target[-1][2] += "\n" + line
        if not qs or not ans:
            raise ValueError(f"E{self.num}:P8 has {len(qs)} questions and {len(ans)} answers")
        # Answer groups (**8.1**) are optional; when present they must match the question's subsection too.
        for i in range(max(len(qs), len(ans))):
            q, a = (x[i] if i < len(x) else [None, "nothing", ""] for x in (qs, ans))
            if q[1] != a[1] or (a[0] and a[0] != q[0]):
                raise ValueError(f"E{self.num}:P8 pairing breaks at item {i + 1}: question {q[0]}/{q[1]}, answer {a[0]}/{a[1]}")
            if not q[2].strip() or not a[2].strip():
                raise ValueError(f"E{self.num}:P8 item {i + 1} is empty")
        return [(q[2], a[2]) for q, a in zip(qs, ans)]


def load(root):
    if not root.is_dir():
        sys.exit(f"Library root not found: {root}\nSet $ICT_2022_LIBRARY or edit {SKILL / 'config.json'}")
    eps = {}
    for notes in root.rglob(NOTES):
        ep = Episode(notes)
        if ep.num in eps:
            sys.exit(f"Episode {ep.num} found twice: {notes} and {eps[ep.num].notes}")
        eps[ep.num] = ep
    if not eps:
        sys.exit(f"No {NOTES} under {root}")
    return dict(sorted(eps.items()))


def get(eps, num):
    if num not in eps:
        sys.exit(f"No Episode {num}; the library has {min(eps)}-{max(eps)}")
    return eps[num]


def slide_card(ep, n):
    s = ep.slides[n]
    return (f"{link(f'Episode {ep.num}, slide {n}: ' + s['title'], s['file'])}\n"
            f"  Original screenshot | still captured {s['frame']} | covers {s['covers']} (lecture time)\n"
            f"  Index description: {s['description']}\n"
            f"  Notes: {link(f'E{ep.num}:S{n}', ep.notes, ep.sections[f'S{n}'][1])}")


def diagram_card(ep, n):
    d = ep.diagrams[n]
    return (f"{link(f'Episode {ep.num}, diagram {n}', d['file'])}\n"
            f"  Note-taker's explanatory diagram, NOT a video frame\n  {d['description']}")


def exists(ep, key):
    return int(key[1:]) in ep.diagrams if key[0] == "D" else key in ep.sections


def show(ep, key):
    if not exists(ep, key):
        sys.exit(f"E{ep.num}:{key} does not exist")
    if key[0] == "D":
        return diagram_card(ep, int(key[1:]))
    heading, line, body = ep.sections[key]
    text = IMAGE.sub(lambda m: link(m[1], ep.dir / m[2]), "\n".join(body[1:]).strip())
    head = slide_card(ep, int(key[1:])) if key[0] == "S" else link(f"E{ep.num}:{key} {heading}", ep.notes, line)
    return f"{head}\n\n{text}"


def norm(s):
    return " ".join(re.sub(r"[^a-z0-9%]+", " ", s.lower().replace("'", "").replace("\u2019", "")).split())


STOPWORDS = set("a an and are as at be been but by can did do does for from get had has have he his how i if in into is it its "
                "me my of on or she should so that the their them then there they this to up was we were what when where which "
                "while who why will with would you your episode ict "
                # Words that frame a question without naming its subject.
                "explain happen happens lesson mean means rule rules say says teach teaches tell".split())

IRREGULAR = {form: base for base, forms in {"lose": "loss losses losing lost loses loser", "buy": "bought", "sell": "sold", "run": "ran",
             "break": "broke broken", "fall": "fell fallen", "hold": "held", "take": "took taken", "rise": "rose"}.items() for form in forms.split()}


def terms(text):
    """Content words, crudely stemmed so that trade/trades/trading and stop/stopped agree."""
    out = []
    for w in norm(text).split():
        w = IRREGULAR.get(w, w)
        if w not in STOPWORDS:
            if len(w) > 4 and not w[0].isdigit():
                w = re.sub(r"(ing|ed|es|s|e)$", "", w)
                w = re.sub(r"([bdgklmnprt])\1$", r"\1", w)
                w = w[:6]
            out.append(w)
    return out


def rank(query, docs, hint=""):
    """BM25 over (title, text) pairs; title words count three times, hint words a quarter. Returns indexes, best first."""
    want = {**dict.fromkeys(terms(hint), 0.25), **dict.fromkeys(terms(query), 1)}
    bags = [terms(title) * 3 + terms(text) for title, text in docs]
    mean = sum(map(len, bags)) / max(1, len(bags))
    weight = {}
    for w, share in want.items():
        n = sum(w in b for b in bags)
        weight[w] = share * math.log(1 + (len(bags) - n + 0.5) / (n + 0.5)) if n else 0
    scored = []
    for i, b in enumerate(bags):
        score = sum(weight[w] * 2.2 * b.count(w) / (b.count(w) + 1.2 * (0.25 + 0.75 * len(b) / mean)) for w in want if w in b)
        if score:
            scored.append((-score, i))
    return [i for _, i in sorted(scored)]


def reference(name):
    path = SKILL / "references" / name
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def lesson_points(only=None):
    """Every teaching point in references/lessons as (episode, title, whole line, the lesson's date and market line)."""
    out = []
    for n in range(1, EXPECTED["episodes"] + 1):
        if only in (None, n):
            text = reference(f"lessons/episode-{n:02d}.md")
            when = "\n".join(text.split("\n")[2:3])
            out += [(n, m[1], m[0][2:], when) for m in re.finditer(r"^- \*\*(.+?)\.?\*\*.*$", text, re.M)]
    return out


def practice(ep):
    """The skill's own (question, answer) pairs for an episode."""
    def items(name):
        body = re.search(rf"^## Episode {ep}\n(.*?)(?=^## |\Z)", reference(name), re.M | re.S)
        return re.findall(r"^\d+\. (.+)$", body[1], re.M) if body else []
    return list(zip(items("practice.md"), items("practice-answers.md")))


def matching_points(query, only=None, limit=8):
    points, named = lesson_points(only), re.search(r"\bepisode (\d+)\b", query, re.I)
    best = rank(query, [(p[1], p[2] + p[3]) for p in points], hint(query))
    if named:
        # The named episode comes first, but a neighbour may hold the answer ("the review of Episode 28").
        own = [i for i in best if points[i][0] == int(named[1])][:max(1, limit - 2)]
        best = own + [i for i in best if i not in own]
    return ["- " + points[i][2] for i in best[:limit]]


def aliases(block):
    lines = block.split("\n")[:2]
    return [a for a in map(norm, [lines[0], *lines[1].removeprefix("Aliases:").split(",")] if lines[1:] and lines[1].startswith("Aliases:") else lines[:1]) if a]


def concept_blocks():
    return [b.strip() for b in re.split(r"^(?=#{2,3} )", reference("concepts.md"), flags=re.M) if b.startswith(("### ", "## Not taught"))]


def contained(query):
    """Concept blocks with a name or alias inside a longer question, longest alias first."""
    q, hits = f" {norm(query)} ", []
    for b in concept_blocks():
        found = [len(a) for a in aliases(b) if f" {a} " in q or f" {a}s " in q]
        if found:
            hits.append((-max(found), b))
    return [b for _, b in sorted(hits, key=lambda h: h[0])]


def hint(query):
    """The concept's own name when the question uses one of its aliases (DOL -> draw on liquidity)."""
    return " ".join(b.split("\n")[0] for b in contained(query)[:2] if b.startswith("### "))


def concept(query):
    """Exact name/alias, words in the name/aliases, a name inside the question, literal text, then closest entries."""
    q = norm(query)
    if not q:
        return []
    word = re.compile(rf"\b{re.escape(re.sub('s$', '', q))}s?(?![a-z0-9])")
    blocks = concept_blocks()
    exact = [b for b in blocks if q in aliases(b)]
    named = [b for b in blocks if word.search(" ".join(aliases(b)))]
    literal = [b for b in blocks if word.search(norm(b))]
    return exact or named or contained(query)[:3] or literal or [blocks[i] for i in rank(query, [(" ".join(aliases(b)), b) for b in blocks])[:3]]


def search_lessons(query, only, limit=8):
    points = matching_points(query, only, limit)
    if points:
        print("Lesson points in this skill (paraphrased; open the refs before quoting):\n" + "\n".join(points) + "\n")
    return bool(points)


def search(eps, query, only, limit):
    words, hits, others = query.lower().split(), [], []
    for ep in eps.values():
        if only and ep.num != only:
            continue
        for key, (heading, line, body) in ep.sections.items():
            # Skip whole parts that have subsections, and Part 8 so quiz answers never leak.
            if key.startswith("8.") or (key[0] == "P" and (key == "P8" or any(k[:2] == key[1] + "." for k in ep.sections))):
                continue
            text = "\n".join(body)
            if key[0] == "S":
                text += "\n" + ep.slides[int(key[1:])]["description"]
            low = text.lower()
            others.append((ep.num, key, heading, line, text, ep))
            if all(w in low for w in words):
                score = (query.lower() in heading.lower(), all(w in heading.lower() for w in words), low.count(query.lower()))
                snippet = next((t for t in text.split("\n")[1:] if any(w in t.lower() for w in words)), "").strip()
                hits.append((score, ep.num, key, heading, line, snippet, ep))
    hits.sort(key=lambda h: h[0], reverse=True)
    if not hits:
        best = rank(query, [(o[2], o[4]) for o in others], hint(query))[:limit]
        hits = [(0, *others[i][:4], next((t.strip() for t in others[i][4].split("\n")[1:] if set(terms(t)) & set(terms(query))), ""), others[i][5]) for i in best]
        print(f"0 sections contain every word; {len(hits)} closest by shared words")
    else:
        print(f"{len(hits)} matching sections" + (f"; showing {limit}" if len(hits) > limit else ""))
    for _, num, key, heading, line, snippet, ep in hits[:limit]:
        print(f"- {link(f'E{num}:{key} {heading}', ep.notes, line)}\n    {snippet[:220]}")
    return bool(hits)


def coverage():
    """Problems with the skill's own files: all episodes must be in the guide, lessons, practice and concept index."""
    errors, numbers = [], range(1, EXPECTED["episodes"] + 1)
    guide = {int(n): body for n, body in re.findall(r"^## Episode (\d+)\n(.*?)(?=^## |\Z)", reference("episodes.md"), re.M | re.S)}
    cited = {int(n) for n, _ in REF.findall(reference("concepts.md"))}
    for n in numbers:
        if len(guide.get(n, "").split()) < 40 or not re.search(rf"\bE{n}:", guide.get(n, "")):
            errors.append(f"episodes.md: Episode {n} has no usable guide entry")
        if n not in cited:
            errors.append(f"concepts.md: Episode {n} is never cited")
        points = lesson_points(n)
        if len(points) < 5:
            errors.append(f"lessons/episode-{n:02d}.md: {len(points)} teaching points")
        errors += [f"lessons/episode-{n:02d}.md: '{t}' cites no passage of Episode {n}" for _, t, line, _ in points
                   if {int(e) for e, _ in REF.findall(line)} != {n}]
        if len(practice(n)) != 3:
            errors.append(f"practice files: Episode {n} has {len(practice(n))} question/answer pairs, expected 3")
    for name, found in (("episodes.md", set(guide)), ("lessons", {int(p.stem[-2:]) for p in (SKILL / "references/lessons").glob("episode-??.md")})):
        errors += [f"{name}: unexpected Episode {n}" for n in sorted(found - set(numbers))]
    print(f"skill episodes {len(set(guide) & set(numbers)):3} (expected {len(numbers)}); {len(lesson_points())} teaching points")
    return errors


def check(root, eps):
    errors, notes, quizzes = coverage(), [], 0
    actual = {"episodes": len(eps), "notes": len(eps), "indexes": len(list(root.rglob(INDEX))),
              "pdfs": len(list(root.rglob(PDF))),
              "screenshots": len(list(root.rglob("screenshots/*.png"))), "diagrams": len(list(root.rglob("diagrams/*.png")))}
    for k, v in EXPECTED.items():
        print(f"{k:12} {actual[k]:5} (expected {v})")
        if actual[k] != v:
            errors.append(f"{k}: {actual[k]} != {v}")
    errors += [f"E{n} is missing: no {NOTES} titled Episode {n} under {root}" for n in range(1, EXPECTED["episodes"] + 1) if n not in eps]
    for n, ep in eps.items():
        errors += [f"E{n}: {x}" for x in ep.problems]
        if not (ep.dir / PDF).is_file():
            errors.append(f"E{n}: missing {ep.dir / PDF}")
        if sorted(ep.slides) != list(range(1, len(ep.slides) + 1)):
            errors.append(f"E{n}: slide numbers in {INDEX} are not 1-{len(ep.slides)}")
        # Part 2 is only a container for the slides, which are checked one by one.
        errors += [f"E{n}:P{p} is missing" for p in (1, 3, 4, 5, 6, 7, 8) if f"P{p}" not in ep.sections]
        for p in "1345678":
            subs = [int(k[2:]) for k in ep.sections if k.startswith(p + ".")]
            if subs != list(range(1, len(subs) + 1)):
                errors.append(f"E{n}: Part {p} subsections are numbered {subs}")
        errors += [f"E{n}:{k} has no content" for k, (_, _, body) in ep.sections.items() if k != "P2" and not "".join(body[1:]).strip()]
        for folder, listed in (("screenshots", ep.slides), ("diagrams", ep.diagrams)):
            disk, named = {p.name for p in (ep.dir / folder).glob("*.png")}, {s["file"].name for s in listed.values()}
            errors += [f"E{n} {folder}: {x} is only {'on disk' if x in disk else 'in the index'}" for x in sorted(disk ^ named)]
        if {f"S{s}" for s in ep.slides} != {k for k in ep.sections if k[0] == "S"}:
            errors.append(f"E{n}: slide headings and index rows differ")
        errors += [f"E{n}: broken image link {p}" for _, p in IMAGE.findall("\n".join(ep.lines)) if not (ep.dir / p).is_file()]
        errors += [f"E{n}: not a PNG: {x['file']}" for x in [*ep.slides.values(), *ep.diagrams.values()]
                   if x["file"].is_file() and not is_png(x["file"])]
        previous = None
        for s, row in sorted(ep.slides.items()):
            if not row["start"] <= seconds(row["frame"]) <= row["end"]:
                errors.append(f"E{n}:S{s} frame time is outside its Covers interval")
            if previous is not None and row["start"] < previous:
                notes.append(f"E{n}:S{s} Covers starts before the previous slide ends (overlap in the source index)")
            elif previous is not None and row["start"] > previous + 1:
                errors.append(f"E{n}:S{s} leaves a gap in lecture coverage")
            previous = row["end"]
        try:
            quizzes += len(ep.questions())
        except ValueError as e:
            errors.append(str(e))
    refs = 0
    for md in [SKILL / "SKILL.md", *(SKILL / "references").rglob("*.md")]:
        text = md.read_text(encoding="utf-8")
        for num, key in REF.findall(text):
            refs += 1
            if int(num) not in eps or not exists(eps[int(num)], key):
                errors.append(f"{md.name}: E{num}:{key} does not resolve")
        # Catch refs the strict pattern would silently skip.
        errors += [f"{md.name}: malformed ref {b}" for b in re.findall(r"\bE\d+:\S+", text) if not REF.match(b)]
    print(f"quiz pairs   {quizzes:5}\nskill refs   {refs:5} checked")
    print("\n".join([f"NOTE  {x}" for x in notes] + [f"ERROR {x}" for x in errors]) or "")
    print("FAILED" if errors else "OK")
    return not errors


def standalone(args):
    """Commands that still work from the skill's own files when no library is configured."""
    note = "No library connected (--root, $ICT_2022_LIBRARY, or library_root in config.json)"
    if args.cmd == "chart":
        sys.exit(f"{note}: original screenshots are unavailable. Do not describe the chart from memory.")
    if args.cmd == "check":
        errors = coverage()
        print("\n".join([f"ERROR {e}" for e in errors] + [f"{note}: source files and refs were not checked."]))
        print("FAILED" if errors else "OK (skill files only)")
        return not errors
    if args.cmd == "search":
        return search_lessons(args.query, args.ep, args.limit) or print("No lesson point matches.")
    if args.cmd == "show":
        for ref in args.refs:
            ref = ref if ref.startswith("E") else "E" + ref
            if not REF.fullmatch(ref):
                sys.exit(f"Bad ref {ref!r}; expected e.g. E3:S16, E3:6.1, E4:P6, E24:D3")
            points = [line for _, _, line, _ in lesson_points() if re.search(rf"\b{re.escape(ref)}(?![\d.])", line)]
            print(f"{ref}: {note}, so the source text is unavailable. Lesson points citing it:\n" + ("\n".join("- " + x for x in points) or "none") + "\n")
        return True
    qa = practice(args.episode)
    if not qa:
        sys.exit(f"No Episode {args.episode}; the skill has 1-{EXPECTED['episodes']}")
    if args.cmd == "quiz":
        print(f"Episode {args.episode}: practice questions from the skill\nAsk ONE of these, then stop and wait.\n")
        print("\n".join(f"{i}. {q}" for i, (q, _) in enumerate(qa, 1)))
    elif 1 <= args.question <= len(qa):
        print("Q: {}\nA: {}".format(*qa[args.question - 1]))
    else:
        sys.exit(f"Episode {args.episode} has practice questions 1-{len(qa)}")
    return True


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--root", help="library root override")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("concept").add_argument("query")
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--ep", type=int)
    s.add_argument("--limit", type=int, default=12)
    sub.add_parser("show").add_argument("refs", nargs="+")
    c = sub.add_parser("chart")
    c.add_argument("episode", type=int)
    c.add_argument("where", help="slide number, or lecture time HH:MM:SS / MM:SS")
    sub.add_parser("quiz").add_argument("episode", type=int)
    a = sub.add_parser("answer")
    a.add_argument("episode", type=int)
    a.add_argument("question", type=int)
    sub.add_parser("check")
    args = p.parse_args()

    if args.cmd == "concept":
        found = concept(args.query)
        print("\n\n".join(found[:6]) or "No concept entry. Try: search")
        if len(found) > 6:
            print("\nAlso mentioned in: " + "; ".join(b.split("\n")[0].lstrip("# ") for b in found[6:]))
        if found:
            print()
            search_lessons(args.query, None, 5)
        return bool(found)

    root, config = args.root or os.environ.get("ICT_2022_LIBRARY"), SKILL / "config.json"
    if not root and config.is_file():
        root = json.loads(config.read_text(encoding="utf-8")).get("library_root")
    if not root:
        return standalone(args)
    root = Path(root)
    eps = load(root)
    if args.cmd == "search":
        found = search_lessons(args.query, args.ep)
        return search(eps, args.query, args.ep, args.limit) or found
    if args.cmd == "check":
        return check(root, eps)
    if args.cmd == "show":
        out = []
        for ref in args.refs:
            m = REF.fullmatch(ref if ref.startswith("E") else "E" + ref)
            if not m:
                sys.exit(f"Bad ref {ref!r}; expected e.g. E3:S16, E3:6.1, E4:P6, E24:D3")
            out.append(show(get(eps, int(m[1])), m[2]))
        print("\n\n---\n\n".join(out))
        return True
    ep = get(eps, args.episode)
    if args.cmd == "chart":
        if ":" in args.where:
            try:
                t = seconds(args.where)
            except ValueError as e:
                sys.exit(str(e))
            found = [n for n, r in ep.slides.items() if r["start"] <= t <= r["end"]]
        else:
            found = [int(args.where)] if args.where.isdigit() and int(args.where) in ep.slides else []
        if not found:
            last = max(ep.slides)
            sys.exit(f"Episode {ep.num} has slides 1-{last}, ending at {ep.slides[last]['covers'].split(' – ')[1]}; nothing matches {args.where}")
        if len(found) > 1:
            print("Overlapping Covers intervals in the source index; every match is listed.\n")
        print("\n\n".join(slide_card(ep, n) for n in found))
        return True
    qa = ep.questions()
    if args.cmd == "quiz":
        print(f"Episode {ep.num}: {ep.title}\nAsk ONE of these, then stop and wait.\n")
        print("\n".join(f"{i}. {q}" for i, (q, _) in enumerate(qa, 1)))
    elif 1 <= args.question <= len(qa):
        q, a = qa[args.question - 1]
        print(f"Q: {q}\nA: {a}\nSource: {link(f'E{ep.num}:P8', ep.notes, ep.sections['P8'][1])}")
    else:
        sys.exit(f"Episode {ep.num} has questions 1-{len(qa)}")
    return True


if __name__ == "__main__":
    sys.exit(0 if main() else 1)

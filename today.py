#!/usr/bin/env python3
"""The one command to run when you sit down. 40 minutes: 15 recall + 25 work.

Usage:
    python today.py          # where you left off, what to recall, what to do next
    python today.py quiz     # the 15-minute recall quiz (5 cards)
    python today.py quiz 1   # bad day? one card still counts

Where the answers come from:
    what you were doing   git: the lines you added to notes/, work/ and tracks/
    what to recall        recall/deck.md (cards) + recall/history.csv (your grades)
    what to do next       the first open checkbox after your last ticked one

Every run also refreshes README.md: the streak tracker and the progress table.
"""

from __future__ import annotations

import csv
import re
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the repo
import progress  # noqa: E402

ROOT = Path(__file__).resolve().parent
TRACKS_DIR = ROOT / "tracks"
DECK = ROOT / "recall" / "deck.md"
HISTORY = ROOT / "recall" / "history.csv"
DAYS = ROOT / "recall" / "days.csv"
README = ROOT / "README.md"
DSA_LOG = ROOT / "work" / "08-dsa" / "log.md"

QUIZ_CARDS = 5
QUIZ_MINUTES = 15
# Days until a card returns after 1, 2, 3... correct answers in a row. A miss resets it.
INTERVALS = [1, 3, 7, 14, 30, 60]

STREAK_START, STREAK_END = "<!-- STREAK:START -->", "<!-- STREAK:END -->"
STREAK_WEEKS = 12
UNCOMMITTED = "not committed yet"

TRACK_FILE_RE = re.compile(r"^(notes|work|tracks)/(\d\d)-")
BOX_RE = re.compile(r"^\s*- \[([ xX])\]\s+(.*)$")

for stream in (sys.stdout, sys.stdin):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError):
        pass


# ---------------------------------------------------------------- git: what was I doing

@dataclass
class Session:
    when: date
    label: str
    added: dict[str, list[str]] = field(default_factory=dict)  # file -> lines added


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", "-c", "core.quotepath=off", *args],
        cwd=ROOT, capture_output=True, encoding="utf-8", errors="replace",
    )
    return result.stdout if result.returncode == 0 else ""


def added_lines(diff: str) -> dict[str, list[str]]:
    """Map each study file in a diff to the lines added to it."""
    files: dict[str, list[str]] = {}
    current: list[str] | None = None
    in_hunk = False
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            current, in_hunk = None, False
        elif line.startswith("@@"):
            in_hunk = True
        elif not in_hunk and line.startswith("+++ b/"):
            path = line[6:].rstrip("\t")
            current = files.setdefault(path, []) if TRACK_FILE_RE.match(path) else None
        elif in_hunk and current is not None and line.startswith("+"):
            current.append(line[1:])
    return files


def is_study(path: str, lines: list[str]) -> bool:
    """Editing a syllabus file only counts as studying if a box was ticked."""
    if path.startswith("tracks/"):
        return any(re.match(r"\s*- \[[xX]\]", line) for line in lines)
    return bool(lines)


def load_sessions(limit: int = 400) -> list[Session]:
    """Newest first. Uncommitted work, if any, is the newest session."""
    sessions = []

    pending = added_lines(git("diff", "HEAD", "--unified=0", "--relative"))
    for path in git("ls-files", "--others", "--exclude-standard").splitlines():
        if TRACK_FILE_RE.match(path) and (ROOT / path).suffix in {".md", ".py", ".sql", ".sh", ".txt"}:
            pending[path] = (ROOT / path).read_text(encoding="utf-8", errors="replace").splitlines()
    pending = {p: lines for p, lines in pending.items() if is_study(p, lines)}
    if pending:
        newest = max((ROOT / p).stat().st_mtime for p in pending)
        sessions.append(Session(date.fromtimestamp(newest), UNCOMMITTED, pending))

    log = git("log", f"-{limit}", "-p", "--unified=0", "--relative", "--no-merges",
              "--date=short", "--format=%x01%ad%x02%s%x02")
    for chunk in log.split("\x01")[1:]:
        day, subject, diff = chunk.split("\x02", 2)
        files = {p: lines for p, lines in added_lines(diff).items() if is_study(p, lines)}
        if files:
            sessions.append(Session(date.fromisoformat(day), subject.strip(), files))
    return sessions


def track_of(path: str) -> str:
    match = TRACK_FILE_RE.match(path)
    return match.group(2) if match else ""


def recent_tracks(sessions: list[Session]) -> list[str]:
    seen: list[str] = []
    for session in sessions:
        for path in session.added:
            if track_of(path) not in seen:
                seen.append(track_of(path))
    return seen


# ---------------------------------------------------------------- tracks: what is next

@dataclass
class Box:
    text: str
    done: bool
    quick: bool


@dataclass
class Track:
    number: str
    title: str
    path: str
    sidecar: bool
    boxes: list[Box]

    def next_box(self) -> tuple[Box | None, int]:
        """First open box after the last ticked one, and how many open boxes sit behind it."""
        boxes = [b for b in self.boxes if not b.quick]
        ticked = [i for i, b in enumerate(boxes) if b.done]
        start = ticked[-1] + 1 if ticked else 0
        behind = sum(not b.done for b in boxes[:start])
        ahead = next((b for b in boxes[start:] if not b.done), None)
        return ahead or next((b for b in boxes if not b.done), None), behind

    def next_quick_bit(self) -> Box | None:
        return next((b for b in self.boxes if b.quick and not b.done), None)


def load_tracks() -> dict[str, Track]:
    tracks = {}
    for path in sorted(TRACKS_DIR.glob("[0-9][0-9]-*.md")):
        text = path.read_text(encoding="utf-8")
        title, boxes = path.stem, []
        quick = summary = fenced = False
        for line in text.splitlines():
            if line.strip().startswith("```"):
                fenced = not fenced
            if fenced:
                continue
            if line.startswith("# "):
                title = re.sub(r"^#\s+Track\s+\d+\s*[—:-]\s*", "", line).strip()
            elif line.startswith("#"):
                quick = False
                if line.startswith("## "):
                    # Track 08's one-box-per-stage overview is a summary, not a task.
                    summary = "Track Core DSA check box" in line
            elif line.startswith("**Quick bits:**"):
                quick = True
            elif (match := BOX_RE.match(line)) and not summary:
                boxes.append(Box(match.group(2), match.group(1) != " ", quick))
        number = path.name[:2]
        tracks[number] = Track(number, title, f"tracks/{path.name}", "<!-- SIDECAR -->" in text, boxes)
    return tracks


# ---------------------------------------------------------------- recall: the deck

@dataclass
class Card:
    id: str
    question: str
    answer: str
    unlock: str = ""
    # filled in from history
    streak: int = 0
    last: date | None = None
    last_grade: str = ""

    @property
    def topic(self) -> str:
        return self.id.rsplit("-", 1)[0]

    @property
    def due(self) -> date | None:
        if self.last is None:
            return None
        step = max(self.streak - 1, 0)
        return self.last + timedelta(days=INTERVALS[min(step, len(INTERVALS) - 1)])


def load_deck() -> list[Card]:
    if not DECK.exists():
        return []
    cards = []
    for block in re.split(r"^### ", DECK.read_text(encoding="utf-8"), flags=re.M)[1:]:
        card_id, _, body = block.partition("\n")
        body = re.split(r"^(?:## |---)", body, flags=re.M)[0]
        parts = re.split(r"^(Q|A|Unlock):\s*", body, flags=re.M)
        fields = {parts[i]: parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}
        if "Q" in fields and "A" in fields:
            cards.append(Card(card_id.strip(), fields["Q"], fields["A"], fields.get("Unlock", "")))

    by_id = {c.id: c for c in cards}
    if HISTORY.exists():
        with HISTORY.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                card = by_id.get(row["card"])
                if card is None:
                    continue
                card.last = date.fromisoformat(row["date"])
                card.last_grade = row["grade"]
                if row["grade"] == "got":
                    card.streak += 1
                elif row["grade"] == "miss":
                    card.streak = 0
    return cards


def is_unlocked(card: Card, tracks: dict[str, Track]) -> bool:
    if not card.unlock or card.last is not None:
        return True
    return any(b.done and card.unlock in b.text for t in tracks.values() for b in t.boxes)


def pick_cards(cards: list[Card], today: date) -> list[Card]:
    """Due cards first (weakest, then most overdue), then new ones alternating topics."""
    due = sorted((c for c in cards if c.due and c.due <= today), key=lambda c: (c.streak, c.due))
    groups: dict[str, list[Card]] = {}
    for card in cards:
        if card.last is None:
            groups.setdefault(card.topic, []).append(card)
    # Start from the topic you have seen least, so no topic is starved.
    seen = {t: sum(c.last is not None for c in cards if c.topic == t) for t in groups}
    new = [
        (seen[topic] + position, card)
        for topic, group in groups.items()
        for position, card in enumerate(group)
    ]
    return due + [card for _, card in sorted(new, key=lambda pair: pair[0])]


def record(card: Card, grade: str, today: date) -> None:
    is_new = not HISTORY.exists()
    with HISTORY.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        if is_new:
            writer.writerow(["date", "card", "grade"])
        writer.writerow([today.isoformat(), card.id, grade])


# ---------------------------------------------------------------- DSA log: re-solves

def due_resolves(today: date) -> list[tuple[str, date]]:
    """Re-solve dates that have passed with no later attempt logged for that problem."""
    if not DSA_LOG.exists():
        return []
    attempts: dict[str, date] = {}
    scheduled: dict[str, list[date]] = {}
    for line in DSA_LOG.read_text(encoding="utf-8").splitlines():
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 4 or not re.fullmatch(r"\d{4}-\d\d-\d\d", parts[0]):
            continue
        done, name = date.fromisoformat(parts[0]), parts[1]
        key = name.lower()
        attempts[key] = max(done, attempts.get(key, done))
        for month, day in re.findall(r"\b(\d\d)-(\d\d)\b", parts[-1]):
            try:
                when = date(done.year, int(month), int(day))
                if when < done:
                    when = date(done.year + 1, int(month), int(day))
            except ValueError:
                continue
            scheduled.setdefault(name, []).append(when)
    result = []
    for name, dates in scheduled.items():
        late = [d for d in dates if attempts[name.lower()] < d <= today]
        if late:
            result.append((name, min(late)))
    return sorted(result, key=lambda pair: pair[1])


# ---------------------------------------------------------------- tracker: which days counted

def read_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def mark_day(day: date, event: str) -> None:
    """Remember that something happened on a day. Safe to call many times."""
    row = {"date": day.isoformat(), "event": event}
    if row in read_rows(DAYS):
        return
    is_new = not DAYS.exists()
    with DAYS.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, ["date", "event"], lineterminator="\n")
        if is_new:
            writer.writeheader()
        writer.writerow(row)


def activity(sessions: list[Session]) -> dict[date, set[str]]:
    """day -> any of: recall, work"""
    days: dict[date, set[str]] = {}
    for session in sessions:
        days.setdefault(session.when, set()).add("work")
    for row in read_rows(HISTORY):
        days.setdefault(date.fromisoformat(row["date"]), set()).add("recall")
    for row in read_rows(DAYS):
        days.setdefault(date.fromisoformat(row["date"]), set()).add(row["event"])
    return days


def cell(events: set[str]) -> str:
    if {"recall", "work"} <= events:
        return "🟩"
    if "work" in events:
        return "🟧"
    return "🟦" if "recall" in events else "⬜"


def streaks(days: dict[date, set[str]], today: date) -> tuple[int, int]:
    """(current, best). An unfinished today breaks nothing."""
    counted = {d for d, events in days.items() if events & {"recall", "work"} and d <= today}
    best = run = 0
    previous = None
    for day in sorted(counted):
        run = run + 1 if previous and (day - previous).days == 1 else 1
        best = max(best, run)
        previous = day
    alive = previous is not None and (today - previous).days <= 1
    return (run if alive else 0), best


def streak_block(days: dict[date, set[str]], today: date) -> str:
    current, best = streaks(days, today)
    recent = sum(1 for d, e in days.items()
                 if e & {"recall", "work"} and today - timedelta(days=13) <= d <= today)
    monday = today - timedelta(days=today.weekday())
    weeks = [monday - timedelta(weeks=n) for n in range(STREAK_WEEKS - 1, -1, -1)]
    plural = "day" if current == 1 else "days"
    lines = [
        f"### Streak: {current} {plural} (best {best}). Showed up {recent} of the last 14 days",
        "",
        "| | " + " | ".join(f"{w:%b} {w.day}" for w in weeks) + " |",
        "|---|" + ":-:|" * len(weeks),
    ]
    for offset, name in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
        row = [w + timedelta(days=offset) for w in weeks]
        lines.append(f"| {name} | " + " | ".join(
            cell(days.get(d, set())) if d <= today else " " for d in row) + " |")
    lines += ["", "🟩 recall + work   🟦 recall only   🟧 work only   ⬜ nothing", "",
              "_Filled in by_ `python today.py`"]
    return "\n".join(lines)


def refresh_readme(today: date, sessions: list[Session]) -> None:
    # Uncommitted work is only visible until you commit, so write its day down now.
    if sessions and sessions[0].label == UNCOMMITTED:
        mark_day(sessions[0].when, "work")
    progress.update_readme(progress.build_table(progress.load_tracks()))
    text = README.read_text(encoding="utf-8")
    if STREAK_START not in text or STREAK_END not in text:
        print("  (README.md has no STREAK markers, tracker not updated)")
        return
    head, rest = text.split(STREAK_START, 1)
    tail = rest.split(STREAK_END, 1)[1]
    new = f"{head}{STREAK_START}\n{streak_block(activity(sessions), today)}\n{STREAK_END}{tail}"
    if new != text:
        README.write_text(new, encoding="utf-8")


# ---------------------------------------------------------------- screens

def plain(text: str, width: int = 100) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = " ".join(text.replace("`", "").split())
    return text if len(text) <= width else text[: width - 3].rstrip() + "..."


def ago(when: date, today: date) -> str:
    days = (today - when).days
    return "today" if days <= 0 else "yesterday" if days == 1 else f"{days} days ago"


def meaningful(lines: list[str]) -> list[str]:
    return [l for l in lines if len(re.sub(r"[\W_]", "", l)) > 2 and not l.strip().startswith("```")]


def show_session(session: Session, today: date) -> None:
    print(f"  {ago(session.when, today)} ({session.when}) - {plain(session.label, 90)}")
    for path, lines in session.added.items():
        print(f"    {path}  (+{len(lines)} lines)")
        if path.startswith("tracks/"):
            for line in lines:
                if match := re.match(r"\s*- \[[xX]\]\s+(.*)", line):
                    print(f"      ticked:     {plain(match.group(1), 80)}")
            continue
        useful = meaningful(lines)
        if useful:
            print(f"      started at: {plain(useful[0], 80)}")
        if len(useful) > 1:
            print(f"      stopped at: {plain(useful[-1], 80)}")


def dashboard(today: date) -> None:
    sessions = load_sessions()
    tracks = load_tracks()
    deck = load_deck()
    cards = [c for c in deck if is_unlocked(c, tracks)]

    print(f"\n  WINTER ARC  {today:%a %d %b %Y}   40 min = 15 recall + 25 work\n")

    print("1. WHERE YOU LEFT OFF")
    if sessions:
        show_session(sessions[0], today)
        if sessions[0].label == UNCOMMITTED and len(sessions) > 1:
            print("  before that:")
            show_session(sessions[1], today)
    else:
        print("  No study commits yet.")

    days = activity(sessions)
    current, best = streaks(days, today)
    week = [today - timedelta(days=n) for n in range(13, -1, -1)]
    print(f"  Streak {current} (best {best})   last 14 days: " + "".join(cell(days.get(d, set())) for d in week))

    print("\n2. RECALL (15 min)")
    done_today = sum(c.last == today for c in cards)
    due = sum(1 for c in cards if c.due and c.due <= today)
    new = sum(1 for c in cards if c.last is None)
    if done_today:
        print(f"  Done today: {done_today} card(s). Move on to the work.")
    else:
        print("  python today.py quiz")
        print("  Only 5 minutes today? python today.py quiz 1")
    print(f"  {due} due, {new} new, {len(deck) - len(cards)} locked until you tick their topic.")
    weak = [c for c in cards if c.last_grade == "miss"]
    if weak:
        print("  Weak spots: " + ", ".join(c.id for c in weak[:6]))
    for name, when in due_resolves(today):
        print(f"  Re-solve from a blank file: {name} (was due {when})")

    print("\n3. WORK (25 min) - pick ONE, the first is the default")
    order = [n for n in recent_tracks(sessions) if n in tracks and not tracks[n].sidecar][:3]
    for i, number in enumerate(order or list(tracks)[:1]):
        track = tracks[number]
        box, behind = track.next_box()
        if box is None:
            continue
        print(f"  {'>' if i == 0 else ' '} {number} {track.title}")
        print(f"      {plain(box.text, 150)}")
        if behind:
            print(f"      ({behind} open box(es) skipped earlier in {track.path})")
    quick = next((q for n in order + ["03", "01"] if n in tracks and (q := tracks[n].next_quick_bit())), None)
    if quick:
        print(f"  Quick bit (under 5 min): {plain(quick.text, 150)}")

    print("\n4. BEFORE YOU CLOSE")
    print("  Tick only what you can explain without notes. Then commit: that is how this")
    print("  page knows what you did.\n")


def ask(prompt: str) -> str | None:
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return None


def quiz(today: date, count: int) -> None:
    tracks = load_tracks()
    chosen = pick_cards([c for c in load_deck() if is_unlocked(c, tracks)], today)[:count]
    if not chosen:
        print("\n  Nothing due. Go do the work.\n")
        return

    print(f"\n  {len(chosen)} card(s), {QUIZ_MINUTES} minutes. Answer BEFORE you reveal.")
    print("  Type a short answer, or say it out loud and press Enter. Ctrl+C stops; grades are kept.")
    start = time.monotonic()
    results: dict[str, list[str]] = {"got": [], "partial": [], "miss": []}
    grades = {"g": "got", "p": "partial", "m": "miss"}

    for i, card in enumerate(chosen, 1):
        if time.monotonic() - start > QUIZ_MINUTES * 60:
            print("\n  15 minutes are up. The rest will come back another day.")
            break
        print(f"\n--- {i}/{len(chosen)}  {card.id} " + "-" * 40)
        print(card.question)
        if ask("\nyour answer> ") is None:
            break
        print(f"\n{card.answer}\n")
        reply = ask("[g]ot it  [p]artly  [m]issed > ")
        while reply is not None and reply[:1].lower() not in grades:
            reply = ask("g, p or m > ")
        if reply is None:
            break
        grade = grades[reply[:1].lower()]
        record(card, grade, today)
        results[grade].append(card.id)

    print(f"\n  got {len(results['got'])}, partly {len(results['partial'])}, missed {len(results['miss'])}")
    shaky = results["miss"] + results["partial"]
    if shaky:
        print("  Back soon: " + ", ".join(shaky))
    print("  Now 25 minutes of work: python today.py\n")


def main() -> None:
    args = sys.argv[1:]
    today = datetime.now().date()
    if not args:
        dashboard(today)
        refresh_readme(today, load_sessions())
    elif args[0] == "quiz" and (len(args) == 1 or (len(args) == 2 and args[1].isdigit())):
        quiz(today, int(args[1]) if len(args) == 2 else QUIZ_CARDS)
        refresh_readme(today, load_sessions())
    else:
        print(__doc__)


if __name__ == "__main__":
    main()

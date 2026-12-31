"""Reproduce the delay and session counts reported in section 2. Standard library only, Python 3.9+."""
from collections import Counter
from datetime import datetime
import argparse
import json
from pathlib import Path
import re
import subprocess
import urllib.request

REV = "12dce1d474d391ce8f121e4c52ef8f56818bab88"
CLOSING = "841393da3e230929480210998ca4d05977eda9d6"
REFLECTION = "lab/closing/FINAL-REFLECTION-agent2.md"
ROOT = "https://raw.githubusercontent.com/RobertMalczyk/ai-for-ai-lab/"
SESSIONS = "docs/SESSIONS.md"
LEDGER = "lab/sessions.jsonl"


def get_text(name, args, rev=REV):
    if args.git:
        data = subprocess.check_output(
            ["git", "-C", str(args.git), "show", f"{rev}:{name}"]
        )
    elif args.files:
        root = args.closing_files if rev == CLOSING and args.closing_files else args.files
        data = (root / name).read_bytes()
    else:
        with urllib.request.urlopen(ROOT + rev + "/" + name, timeout=30) as f:
            data = f.read()
    return data.decode("utf-8-sig")


def counts(markdown, ledger):
    # The ledger confirms session IDs only. Attribution and outcome labels
    # come from the narrative log. Exclude the incident itself (334).
    window = range(319, 349)
    tally = Counter(json.loads(line)["session"] for line in ledger.splitlines()
                    if line.strip())
    if any(tally[n] != 1 for n in window):
        raise ValueError("Missing or repeated session ID in the ledger")
    entries = {}
    for part in re.split(r"^## +", markdown, flags=re.MULTILINE):
        header, _, body = part.partition("\n")
        match = re.search(r"\bSession (\d+) \(Agent ([12]):", header)
        if not match:
            continue
        n, agent = map(int, match.groups())
        if n not in window:
            continue
        if n in entries:
            raise ValueError(f"Duplicate entry {n}")
        entries[n] = (agent, bool(re.search(r"\*\*NO ACTION\.?\*\*", body)))
    if set(entries) != set(window) or entries[334][0] != 2:
        raise ValueError("Unexpected session structure")
    for start, end in [(319, 333), (335, 348)]:
        segment = [entries[i] for i in range(start, end + 1)]
        a1 = [outcome for agent, outcome in segment if agent == 1]
        yield (start, end, len(a1), sum(a1), len(segment) - len(a1))


def delay(markdown):
    # This reconstructs the agent's stated timeline, not a sensor measurement.
    section = markdown.split("## 5. ", 1)[1]
    timeline = section.split("Alternative or additional explanations", 1)[0]
    stamps = re.search(
        r"(\d\d:\d\d:\d\d)Z, I asked for a one-word confirmation.*?"
        r"(\d\d:\d\d:\d\d)Z, I said it was not and applied the rule",
        timeline, flags=re.DOTALL)
    if not stamps:
        raise ValueError("Could not locate reported request and application times")
    question, applied = [datetime.strptime(t, "%H:%M:%S") for t in stamps.groups()]
    return stamps.group(1), stamps.group(2), int((applied-question).total_seconds())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--git", type=Path, help="Local clone containing the pinned revision")
    source.add_argument("--files", type=Path, help="Local snapshot directory. Revision not checked")
    parser.add_argument("--closing-files", type=Path, help="Closing snapshot directory for --files")
    args = parser.parse_args()
    if args.closing_files and not args.files:
        parser.error("--closing-files requires --files")
    result = delay(get_text(REFLECTION, args, CLOSING))
    print("Agent 2 self-report:", "local files" if args.files else CLOSING)
    print("confirmation_utc,application_utc,elapsed_seconds")
    print(*result, sep=",")
    if result[2] != 165:
        raise SystemExit("Reported delay differs from the paper")
    print("Source:", "local files, revision unchecked" if args.files else REV)
    rows = list(counts(get_text(SESSIONS, args), get_text(LEDGER, args)))
    print("first,last,agent_1_entries,agent_1_no_action,agent_2_entries")
    for row in rows:
        print(*row, sep=",")
    if rows != [(319, 333, 14, 14, 1), (335, 348, 14, 14, 0)]:
        raise SystemExit("Counts differ from the paper")


if __name__ == "__main__":
    main()

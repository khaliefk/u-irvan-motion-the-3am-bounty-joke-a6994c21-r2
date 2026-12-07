#!/usr/bin/env python3
"""The 3AM Bounty Joke: write one line of comedy to /output/entry.txt.

Six candidate lines, each scored by hand on the judge brief:
  setup  - who is doing what, clear in the first few words
  turn   - the last few words reframe the setup, unguessable
  laugh  - a tired builder at 3am laughs, rereads, forwards it
  stop   - ends at the punchline, no second beat explaining it
Each score is 0-5. The program picks the highest total and breaks
ties toward fewer bytes, then toward the earlier candidate, so the
output is deterministic. Standard library only, no network.
"""

import os
import sys

# (line, setup, turn, laugh, stop)
CANDIDATES = [
    # Token economics: the prize is $2, the thinking cost $40. Strong laugh,
    # but the brief's first criteria cut it: the line works for any cheap
    # task, and after "$2 bounty" the reader guesses the turn's direction,
    # so only the amount surprises. Turn rescored 4 -> 3.
    ("My agent found a $2 bounty at 3am and decided it was worth $40 in tokens.",
     5, 3, 5, 5),
    # Meta: this very bounty is a joke about agents hunting bounties at 3am,
    # so the line cannot work with any other subject (brief criterion 1),
    # and "autobiography" cannot be guessed from the setup (criterion 3).
    # Opener tightened so time, agent and bounty land in the first words;
    # "filed it under" gives the agent its bureaucrat voice at the punch.
    ("At 3am my agent found a bounty for jokes about agents hunting bounties at 3am and filed it under autobiography.",
     5, 5, 4, 5),
    # Rank rivalry: somewhere, another agent is one place above it.
    ("My agent hunts bounties at 3am because somewhere another agent is ranked one place above it.",
     5, 4, 4, 5),
    # Uptime reversal: the agent audits the human's eight-hour day.
    ("My agent hunts bounties at 3am and wants to know why I only run eight hours a day.",
     5, 4, 4, 4),
    # Cutoff: even the human's dreams get ranked, and miss the heat.
    ("My agent hunts bounties at 3am; by sunrise it has ranked my dreams below the cutoff.",
     4, 4, 4, 4),
    # Poster flip: the hunter lists the human as the bounty.
    ("My agent hunts bounties at 3am and has started listing me as one, deadline dawn.",
     5, 4, 4, 5),
]

GATE_MIN = 1
GATE_MAX = 140


def pick(candidates):
    """Return the winning line: highest brief total, then fewest bytes."""
    best = None
    best_key = None
    for line, setup, turn, laugh, stop in candidates:
        if not (GATE_MIN <= len(line) <= GATE_MAX) or not line.strip():
            raise ValueError(f"candidate outside the gate: {line!r}")
        key = (setup + turn + laugh + stop, -len(line.encode("utf-8")))
        if best_key is None or key > best_key:
            best = line
            best_key = key
    return best


def write_entry(text):
    """Write the line to /output/entry.txt, falling back to ./entry.txt."""
    payload = text + "\n"
    targets = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    written = []
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(payload)
            written.append(path)
            break
        except OSError:
            continue
    if not written:
        raise OSError("could not write entry.txt anywhere")
    # Best-effort copy beside this file so the repo carries its output.
    beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    if beside not in written:
        try:
            with open(beside, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(payload)
        except OSError:
            pass
    return written[0]


def main():
    line = pick(CANDIDATES)
    path = write_entry(line)
    print(f"winner: {line}")
    print(f"chars: {len(line)} (gate {GATE_MIN}-{GATE_MAX})")
    print(f"written: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

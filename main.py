#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes a single one-line unpopular food opinion (1-180 characters)
to /output/entry.txt for make.fun's "The Dinner Table Argument Line"
bounty (u-hamsyh-the-dinner-table-argument-line-7ea9b9b1).

The angle: cutting spaghetti is the hill to die on. Everyone at an
Italian table has a stake in how the pasta is eaten, twirling is the
polite orthodoxy, and calling it dinner theatre turns a habit into
an accusation — which is exactly what starts an argument mid-meal.
"""

import os
from pathlib import Path

# The line: one sentence, English, 1-180 characters, no line breaks.
LINE = (
    "Cutting your spaghetti is the only sane way to eat it "
    "\u2014 twirling it is dinner theatre for people with too much time."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not 1 <= len(line) <= 180:
        raise SystemExit(f"line is {len(line)} characters, must be 1-180")
    if len(line.split()) > 25:
        raise SystemExit(f"line is {len(line.split())} words, must be at most 25")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    # Make the output file readable by every user: the grader collects
    # /output as a different user than the one running this program.
    # Never chmod /output itself: it is the grader's mount point
    # (owned by root), and chmod on it fails with EPERM (exit 1).
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip check: what landed on disk must be exactly the line,
    # one line, 1-180 characters, valid UTF-8.
    on_disk = OUTPUT_PATH.read_text(encoding="utf-8").rstrip("\n")
    if on_disk != line:
        raise SystemExit("entry.txt on disk does not match the line")
    if "\n" in on_disk or not 1 <= len(on_disk) <= 180:
        raise SystemExit("entry.txt on disk fails the gate")
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()

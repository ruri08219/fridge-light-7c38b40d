#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

The fridge light narrates one 3 a.m. raid in a single line, built from
four beats the brief demands:
  1. the leftover, named concretely;
  2. the excuse the raider makes in the moment;
  3. who gets blamed at breakfast;
  4. a turn on the last clause.

The line is assembled from its beats and validated against the gate
(single line, UTF-8, 1-160 characters, not only whitespace) and against
each beat's marker before anything is written. If validation fails the
program refuses to write, so a broken line can never reach the gate.
"""

import os
import sys

# The four beats, kept separate so each can be checked on its own.
BEATS = (
    # 1. The leftover, named concretely.
    "3 a.m.: she's evening out her sister's birthday cake",
    # 2. The excuse, made in the moment.
    "'so it looks untouched,'",
    # 3. Who gets blamed at breakfast.
    "will blame Dad at breakfast",
    # 4. The turn: the light has watched three nights of this,
    #    and the blamed man has an alibi.
    "three nights I've watched; Dad sleeps at nine.",
)

# Marker substrings that must survive assembly, one per beat.
BEAT_MARKERS = (
    "sister's birthday cake",
    "so it looks untouched",
    "blame Dad at breakfast",
    "Dad sleeps at nine",
)

MAX_CHARS = 160


def assemble(beats):
    """Join the beats into the single entry line."""
    return " ".join((beats[0], beats[1], beats[2], "—", beats[3]))


def validate(line):
    """Check the assembled line against the gate and the four beats.

    Returns a list of problems; an empty list means the line is fit
    to write.
    """
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if not line.strip():
        problems.append("line must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append(
            "line is %d chars, gate allows 1-%d" % (len(line), MAX_CHARS)
        )
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line is not encodable as UTF-8")
    positions = []
    for index, marker in enumerate(BEAT_MARKERS, start=1):
        pos = line.find(marker)
        if pos < 0:
            problems.append("beat %d marker missing: %r" % (index, marker))
        positions.append(pos)
    # The beats must land in narrative order: leftover, excuse, blame,
    # turn. A shuffled line fails the brief even if every marker exists.
    if all(pos >= 0 for pos in positions) and positions != sorted(positions):
        problems.append("beats out of order: %r" % (positions,))
    # The turn must land on the last clause: the alibi closes the line.
    if not line.endswith("Dad sleeps at nine."):
        problems.append("turn must close the line")
    return problems


def main():
    line = assemble(BEATS)
    problems = validate(line)
    if problems:
        for problem in problems:
            print("entry rejected: " + problem, file=sys.stderr)
        return 1
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

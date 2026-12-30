# SPDX-License-Identifier: MIT
"""One-sentence excuse from a bus that drove past your stop.

The bus is not denying anything; it is pleading priorities.
Seat four rang the bell three times for the next stop, the
timetable said six minutes late, and in the wing mirror the
waving rider looked exactly like a traffic cone the bus was
legally required to ignore.
"""

import os
import sys

LIMIT = 240

# The beats of the excuse, in the order the bus pleads them.
CONFESSION = "I saw you waving,"
BELL = "but seat four had rung my bell three times for the next stop,"
TIMETABLE = "my timetable said six minutes late,"
VERDICT = (
    "and in my wing mirror you looked exactly like a traffic cone "
    "I was legally required to ignore."
)


def build_line() -> str:
    """Assemble confession, bell, timetable, and verdict in one line."""
    return f"{CONFESSION} {BELL} {TIMETABLE} {VERDICT}"


def validate(line: str) -> str:
    """Enforce the gate: one sentence, within the character limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if not 0 < len(line) <= LIMIT:
        raise ValueError(f"length {len(line)} outside 1..{LIMIT}")
    if "http" in line or "@" in line:
        raise ValueError("no links or handles")
    if line.count(".") != 1 or "!" in line or "?" in line:
        raise ValueError("exactly one declarative sentence")
    for anchor in ("seat four", "bell three times", "timetable", "wing mirror"):
        if anchor not in line:
            raise ValueError(f"specific detail missing: {anchor}")
    for beat in (CONFESSION, BELL, TIMETABLE, VERDICT):
        if beat not in line:
            raise ValueError(f"beat missing from line: {beat}")
    if not line.endswith("legally required to ignore."):
        raise ValueError("the verdict must land in the last words")
    if not line.isascii():
        raise ValueError("line must be ASCII English text")
    return line


def main() -> int:
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""I'm The Doctor.

One text from an empty desk mug at 3 PM, begging for a refill. The
voice is a medical chart note: the mug is the patient, empty since
noon, vitals dropping, refusing decaf. The treatment is one refill
by 3:05, and the authority behind the order is revealed only in the
final sentence -- the mug is also the doctor.

Chosen as a hybrid from eight scored candidates (mug voice,
specificity, comic timing, originality; 38/40). Crowded field angles
(ghosted dating texts, spreadsheets, staplers, pen holders) were
avoided in favour of the near-empty medical angle.
"""

import os
import sys

# The entry: exactly one text, at most 160 characters.
# Beat 1 (the chart): patient, empty since noon, vitals dropping.
# Beat 2 (the character): refusing decaf -- standards, even now.
# Beat 3 (the ask): one refill by 3:05, a precise treatment window.
# Beat 4 (the twist): doctor's orders, and the mug is the doctor.
ENTRY = (
    "3pm chart note: patient is your mug, empty since noon, vitals "
    "dropping, refusing decaf. treatment: one refill by 3:05. "
    "doctor's orders. i'm the doctor."
)

MAX_CHARS = 160
REQUIRED_PROPS = ("3pm", "your mug", "empty since noon", "decaf", "3:05")
TWIST_ENDING = "i'm the doctor."


def validate(line):
    """Return a list of gate failures; empty means the text is legal."""
    problems = []
    if not line.strip():
        problems.append("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        problems.append("entry must be exactly one text, one line")
    if len(line) > MAX_CHARS:
        problems.append(f"entry is {len(line)} chars, limit {MAX_CHARS}")
    for prop in REQUIRED_PROPS:
        if prop not in line:
            problems.append(f"missing chart detail: {prop}")
    if "refill" not in line:
        problems.append("the mug must actually beg for the refill")
    if not line.endswith(TWIST_ENDING):
        problems.append("the doctor reveal must land in the final words")
    return problems


def output_dir():
    """Grader output dir: MAKEFUN_OUTPUT_DIR, OUTPUT_DIR, else /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(f"chart filed: entry.txt ({len(ENTRY)}/{MAX_CHARS} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

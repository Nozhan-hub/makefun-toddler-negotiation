#!/usr/bin/env python3
"""Deliver the one-liner for the make.fun toddler negotiation bounty.

The bounty asks for one funny line, at most 120 characters, that a
toddler says while negotiating bedtime, vegetables, or one more
story. The joke is pure toddler logic: the child denies being tired
while their eyes are already closing, then bargains for another
story with a promise to sleep through the boring parts. This
program validates the line against the bounty rules and writes it
out for the grader.
"""

import os
import sys

# The entry line. Keep the wording exact: "just resting" is the
# toddler's whole legal defence, and the boring-parts promise is
# the concession that seals the negotiation.
LINE = (
    "I'm not tired, my eyes are just resting, so read one more "
    "story and I'll sleep during the boring parts."
)

MAX_CHARS = 120
ENTRY_NAME = "entry.txt"


def output_folder() -> str:
    """Where the grader expects the entry; overridable for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_line(line: str) -> None:
    """Refuse anything that breaks the one-line / 120-char rules."""
    if not line.strip():
        raise SystemExit("line must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"line is {len(line)} characters; the bounty allows {MAX_CHARS}"
        )
    if "\n" in line:
        raise SystemExit("line must not contain line breaks")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("line must be exactly one sentence ending in '.'")


def deliver() -> str:
    """Write the line into the output folder; return its path."""
    check_line(LINE)
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, ENTRY_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return target


def verify_written(path: str) -> None:
    """Read the delivered file back and confirm nothing was mangled."""
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit(f"{path} does not match the entry line")
    check_line(written)


def main() -> int:
    target = deliver()
    verify_written(target)
    print(f"entry ready: {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

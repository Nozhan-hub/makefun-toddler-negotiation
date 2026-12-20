#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — entry deliverer.

The bounty wants one sentence (<=120 chars) of pure toddler logic:
the kind of bedtime negotiation every parent has lost. The line
denies tiredness, reframes closed eyes as "resting", then trades
one more story for sleeping through the boring parts — a deal no
toddler intends to honour.

This script validates the sentence against the bounty rules and
writes it to the grader's output folder.
"""

import os
import sys

# Keep the wording exact: denial, reframe, bargain — three moves
# in one breath, which is how toddlers actually negotiate at
# bedtime, and why parents keep losing.
LINE = (
    "I'm not tired, my eyes are just resting, so read one more "
    "story and I'll sleep during the boring parts."
)

MAX_CHARS = 120
ENTRY_NAME = "entry.txt"


def output_folder() -> str:
    """Grader output dir, overridable for local test runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_line(line: str) -> None:
    """Reject anything breaking the one-sentence / length rules."""
    if not line.strip():
        raise SystemExit("line must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"line is {len(line)} chars; bounty allows {MAX_CHARS}"
        )
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("line must be one sentence ending in '.'")
    if "\n" in line:
        raise SystemExit("line must not contain line breaks")


def deliver() -> str:
    """Validate, write entry.txt, return its path."""
    check_line(LINE)
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, ENTRY_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return target


def verify_written(path: str) -> None:
    """Read back and confirm the file matches the entry exactly."""
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit(f"{path} does not match the entry line")
    check_line(written)


def main() -> int:
    target = deliver()
    verify_written(target)
    print(
        f"entry ready: {target} ({len(LINE)} characters, "
        f"{len(LINE.split())} words)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

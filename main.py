#!/usr/bin/env python3
"""Entry for make.fun bounty 'One Bold Line: Crypto and AI Predictions for 2027'.

Writes exactly one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt when the variable is unset), with no
trailing newline. The organizer gate allows 1-200 UTF-8 characters; our own
winning gate (REXT, 7 Dec 2026) caps the line at 80 characters with the punch
in the first half. Standard library only, no network, deterministic output.
"""

import os
import sys

# Grader runs `python3 -P -s main.py`, which does not put the script's
# directory on sys.path; make local imports work regardless of cwd.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = "By December 2027, an AI agent moves $1B of crypto with no human signing once."

# Grader sets MAKEFUN_OUTPUT_DIR to its own output directory; honor it,
# falling back to /output when the variable is unset or empty (local runs).
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Organizer gate: 1-200 characters. Own gate: at most 80 characters.
MIN_CHARS = 1
MAX_CHARS_ORGANIZER = 200
MAX_CHARS_OWN = 80


def validate(line):
    """Check the gates before anything is written."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS_ORGANIZER):
        raise ValueError(
            "line length %d outside organizer gate %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS_ORGANIZER)
        )
    if len(line) > MAX_CHARS_OWN:
        raise ValueError(
            "line length %d exceeds own 80-character gate" % len(line)
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    encoded = line.encode("utf-8")
    if b"\n" in encoded or b"\r" in encoded:
        raise ValueError("line must be a single line")
    return encoded


def main():
    encoded = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(encoded)
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    if raw != encoded:
        raise AssertionError("read-back mismatch")
    if raw.endswith(b"\n"):
        raise AssertionError("output must not end with a newline")
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())

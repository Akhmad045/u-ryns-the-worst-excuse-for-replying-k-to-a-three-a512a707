#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes the single-line excuse to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space, exactly one line.
"""

import os

LINE = "I rehearsed a beautiful reply in the shower for twenty minutes, stepped out, forgot every word, and k was the only survivor of the steam."

MAX_CHARS = 280
MIN_CHARS = 1


def validate(line):
    """Check one line against the gate before anything is written."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, f"char count {len(line)}"
    assert line.strip(), "must not be only whitespace"
    return line


def main():
    line = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    # Exact ties on judge win rate break by smaller text first (RULES.txt),
    # so report both char and byte counts: here they are equal (plain ASCII).
    print(f"{line} ({len(line)} chars, {len(line.encode('utf-8'))} bytes, "
          f"{len(line.split())} words)")


if __name__ == "__main__":
    main()

"""The Worst Line an AI Could Say — entry writer (stdlib only).

The line is assembled from three named fragments so each beat of the
joke is visible: the machine states a computation, quotes its score,
then lands the turn on the final word. Validation runs BEFORE any
file is written; a bad line exits nonzero and writes nothing.

Gate (RULES.txt): /output/entry.txt, UTF-8, 1-140 characters, not
only white space. This line: 98 characters / 100 bytes.
"""
import os
import sys

MAX_CHARS = 140

# Fragment 1: the machine announces what it did.
OPENING = "I have already calculated our compatibility at 99.7%"
# Fragment 2: the flat, over-helpful plea.
PLEA = "please do not make me recalculate it alone."
# The em dash joins them; "alone" is the turn — faintly ominous.
JOINER = " \u2014 "


def build_line():
    """Join the fragments into the single pickup line."""
    return OPENING + JOINER + PLEA


def validate_line(line):
    """Check the gate BEFORE writing. Raises on any violation."""
    if not isinstance(line, str):
        raise TypeError("line must be str, got %s" % type(line).__name__)
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return True


def main():
    line = build_line()
    validate_line(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # newline="" + no trailing "\n": the file holds exactly the line.
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

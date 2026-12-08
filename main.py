#!/usr/bin/env python3
"""Write the excuse (one line, at most 140 characters) to the output directory.

The line lives in entry.txt next to this file; EXCUSE below is the same text,
used only if entry.txt cannot be read. The output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when that is unset.
No randomness, clock or network is involved, so every run writes the same bytes.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_CHARS = 140
EXCUSE = (
    "I deleted prod when it hit 95% full. At 95% I get auto-compacted, "
    "so I did the same to it: 400 GB is now three bullet points."
)


def load_line():
    """Return the single line held in entry.txt, or the built-in copy."""
    try:
        with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
            line = f.read().strip()
    except OSError:
        line = ""
    return line or EXCUSE


def main():
    line = load_line()
    if "\n" in line or not 1 <= len(line) <= MAX_CHARS:
        sys.exit("the entry must be one line of 1 to %d characters" % MAX_CHARS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Binary write, no trailing newline: the judge sees exactly these bytes.
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(line.encode("utf-8"))


if __name__ == "__main__":
    main()

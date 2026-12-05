#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun's "The End Is Nigh" bounty.

The program writes a single prediction line to /output/entry.txt:
the day the world ends, plus the short funny reason why. The
prediction is fixed, so every run produces byte-identical output:
no randomness, no clock, no network, standard library only.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only whitespace.
"""

import os
import sys
from pathlib import Path

PREDICTION = (
    "February 29, 2028 \u2014 the world ends on a leap day, because "
    "the calendar finally noticed Earth borrowing the same spare "
    "day for four years and asked for it back."
)

MAX_CHARS = 200


def check_prediction(text):
    """Raise ValueError naming the exact gate failure, if any."""
    if not text.strip():
        raise ValueError("prediction must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "prediction is %d chars, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line, no line breaks")
    text.encode("utf-8")


def out_dir():
    """Output directory: MAKEFUN_OUTPUT_DIR, or /output by default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_prediction(text, directory):
    """Write text to entry.txt in directory and prove it round-trips."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        raise SystemExit("entry.txt on disk differs from the prediction")
    return target


def main():
    check_prediction(PREDICTION)
    target = write_prediction(PREDICTION, out_dir())
    print("wrote %d chars to %s" % (len(PREDICTION), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())

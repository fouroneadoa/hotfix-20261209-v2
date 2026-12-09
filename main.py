#!/usr/bin/env python3
"""Friday 5 PM Hotfix entry: write the one-line commit message to entry.txt.

Standard library only. The output directory comes from MAKEFUN_OUTPUT_DIR,
falling back to OUT_DIR when the former is not set.
"""

import os
import sys

ENTRY = "fix: revert 17:02 deploy double-charging 1,847 shoppers; refunds Monday"


def _checked_length(text):
    """Gate helper 1: the sealed scorer accepts 1 to 100 characters."""
    if not 1 <= len(text) <= 100:
        raise SystemExit("entry must be 1-100 characters, got %d" % len(text))
    return text


def _output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    raise SystemExit("no output directory: set MAKEFUN_OUTPUT_DIR or OUT_DIR")


def _checked_single_line(text):
    """Gate helper 2: exactly one line, no line breaks or edge whitespace."""
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    return text


def main():
    text = _checked_single_line(_checked_length(ENTRY))
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

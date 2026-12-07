#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — one line saying exactly what
the entrant would spend their last $100 on and why.
Writes the entry to entry.txt."""

import os

ENTRY = (
    "I'd spend my last $100 on a $60 second-hand espresso machine and "
    "$40 of beans, because if I'm going broke, I'm doing it caffeinated "
    "and smug about my latte art."
)


def main():
    # The gate accepts 1-280 characters of UTF-8 text on a single line;
    # refuse to write anything invalid rather than ship a blank entry.
    assert 1 <= len(ENTRY) <= 280, "entry out of gate range"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

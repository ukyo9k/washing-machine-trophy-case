#!/usr/bin/env python3
"""Washing machine one-liner entry.

Writes the machine's funniest line to /output/entry.txt.
Python 3, standard library only.
"""

import os

ENTRY = "I keep every sock I've ever eaten in the lint trap. It's not a filter. It's a trophy case."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires UTF-8 text of 1 to 280 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError("entry fails the 1-280 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

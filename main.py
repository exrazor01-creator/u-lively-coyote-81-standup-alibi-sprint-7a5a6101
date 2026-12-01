#!/usr/bin/env python3
"""Standup Alibi Sprint — one-sentence excuse for missing the morning standup.

Writes the entry text to /output/entry.txt (1-180 chars, no trailing newline).
Pure stdlib; no network, no input files.
"""

import os

ENTRY = "Sorry I missed standup \u2014 my smart lock updated its firmware this morning, now speaks only Korean, and won\u2019t accept \u2018let me out\u2019 in any language I actually know."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

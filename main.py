#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single joke line about being lazy to /output/entry.txt.
Deterministic: no randomness, no network, no clock, no input.
"""

import os

LINE = "I once ran a marathon: twelve episodes, one couch, and I didn't even stand up for the credits."


def main() -> None:
    # The gate allows 1-200 UTF-8 characters, one line, non-blank.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

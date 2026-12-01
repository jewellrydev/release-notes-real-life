#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog-style release note for an everyday habit
to /output/entry.txt (1-160 chars, one line).
"""

import os

ENTRY = "v2.4.1: Fixed bug where checking the time on my phone unlocked 40 minutes of scrolling and zero answers. (BUG-1147)"


def main():
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

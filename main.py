#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun bounty entry.

Writes one line describing my cat to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, one line only.
"""

import os

ENTRY = (
    "Mochi, a ginger tabby with one torn ear, wakes me at 4:12 a.m. by sitting "
    "on my chest and purring in my face until I feed him \u2014 he has also "
    "murdered three houseplants."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

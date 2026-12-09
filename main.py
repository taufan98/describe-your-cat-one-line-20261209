#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun bounty entry.

Writes one line describing my cat to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, one line only.

Comic beat: the line escalates from a cute wake-up ritual (4:12 a.m.,
sitting on my chest, purring in my face) to a deadpan criminal record
(three murdered houseplants) — specific, observed, unmistakable.
"""

import os

# Named parts so each detail of the cat is visible and editable on its own.
NAME_AND_LOOKS = "Mochi, a ginger tabby with one torn ear,"
WAKE_UP_RITUAL = (
    "wakes me at 4:12 a.m. by sitting on my chest and purring "
    "in my face until I feed him"
)
CRIMINAL_RECORD = "he has also murdered three houseplants."

# Reassembled with single spaces and an em dash before the punchline.
ENTRY = f"{NAME_AND_LOOKS} {WAKE_UP_RITUAL} \u2014 {CRIMINAL_RECORD}"


def main() -> None:
    # Guard the gate before writing anything.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

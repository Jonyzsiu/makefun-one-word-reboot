#!/usr/bin/env python3
"""One Word Monday entry.

Writes exactly one word summing up Monday to /output/entry.txt.

The word: "reboot".
Monday is the weekly reboot: the weekend powers down, Monday
boots the whole system back up - alarms, inbox, meetings, all of it.
It lands the feeling at once, it is fresher than the obvious
"tired" / "coffee" / "ugh", and it carries a wry warmth instead
of a flat label.
"""

import os

WORD = "reboot"
OUTPUT_PATH = "/output/entry.txt"


def validate(word: str) -> None:
    """Enforce the gate before writing anything.

    The sealed scorer requires /output/entry.txt to be UTF-8 text of
    1 to 16 characters, not only white space. The judge brief
    requires exactly one word or one emoji, so a word with any
    whitespace in it is rejected here too. Failing loudly keeps a
    bad entry from ever being submitted instead of silently
    writing a file the gate would score 0.
    """
    if not isinstance(word, str):
        raise TypeError("entry must be a string")
    word.encode("utf-8")  # raises on non-UTF-8-encodable text
    if not 1 <= len(word) <= 16:
        raise ValueError(f"entry must be 1-16 characters, got {len(word)}")
    if not word.strip():
        raise ValueError("entry must not be only white space")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word (no whitespace)")


def main() -> None:
    validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Re-read and re-validate what actually landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    assert written == WORD, "written entry differs from the chosen word"


if __name__ == "__main__":
    main()

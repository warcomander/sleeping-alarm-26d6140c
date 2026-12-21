#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

The joke: the sleeper heard the alarm perfectly well. The problem was
that, in the dream, he had just won the argument with his brother from
2019 -- seven years of being right, finally conceded -- and his brother
was reaching for his wallet. Nobody wakes up before the payment lands.
"""

import os

ENTRY = (
    "I heard the alarm. In my dream I'd just won the argument with my "
    "brother from 2019, and he was reaching for his wallet."
)


def main() -> None:
    # The bounty caps the entry at 140 characters; fail loudly rather
    # than ship an over-long line if the text is ever edited.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, cap is 140")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one clean line, no stray whitespace")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

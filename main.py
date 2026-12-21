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


def check_entry(text: str) -> str:
    """Guard the sealed scorer's contract before anything is written."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, cap is 140")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be one clean line, no stray whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    entry = check_entry(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

The joke: the sleeper heard the alarm fine. The problem was that, in the
dream, the cat was finally apologising -- for the vase, for the sofa, and
for every 4 a.m. face-sitting since 2017. That apology was nine years
overdue, and cats do not apologise twice, so waking up mid-sentence would
have let her off the hook. The only sane choice was to stay asleep and
let her finish.
"""

import os

ENTRY = (
    "In my dream my cat apologised for the vase, the sofa, and every "
    "4 a.m. face-sitting since 2017. Nine years. I let her finish."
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

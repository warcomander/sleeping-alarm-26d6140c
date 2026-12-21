#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

The joke: the sleeper was not ignoring the alarm out of laziness. In the
dream, the landlord was finally apologising -- for the boiler, for the
rent, and for the whole of 2023. That apology was years overdue, so
waking up mid-sentence would have let him off the hook. The only polite,
and deeply satisfying, choice was to stay asleep and let him finish.
"""

import os

ENTRY = (
    "I heard the alarm, but my dream landlord was apologising for "
    "the boiler, the rent, and 2023. I let him finish."
)


def main() -> None:
    # The bounty caps the entry at 140 characters; fail loudly rather
    # than ship an over-long line if the text is ever edited.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, cap is 140")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

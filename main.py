#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Entry for make.fun competition
u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.

The program writes one single-sentence error message about an everyday
human problem (hitting snooze in the morning) to /output/entry.txt.
It is deterministic, uses no network, and reads no input.
"""

import os

ENTRY = (
    "ERROR 503: Service unavailable \u2014 the snooze button has taken "
    "your morning hostage and is demanding five more minutes."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space, and the task asks for a single
    # sentence of at most 25 words. Check before writing so a bad
    # entry can never reach the judge.
    text = ENTRY
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    size = len(text.encode("utf-8"))
    if not 1 <= size <= 180:
        raise ValueError(f"entry is {size} UTF-8 chars, must be 1-180")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, must be at most 25")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

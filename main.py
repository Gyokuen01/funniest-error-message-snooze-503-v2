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


def validate_entry(text):
    """Check the entry against the competition gate and return (chars, words).

    The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
    not only white space; the task asks for a single sentence of at most
    25 words. Raises ValueError on any violation so a bad entry can never
    reach the judge.
    """
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    chars = len(text)
    if not 1 <= chars <= 180:
        raise ValueError(f"entry is {chars} chars, must be 1-180")
    words = len(text.split())
    if words > 25:
        raise ValueError(f"entry is {words} words, must be at most 25")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return chars, words


def main():
    chars, words = validate_entry(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

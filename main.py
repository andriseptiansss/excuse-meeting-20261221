#!/usr/bin/env python3
"""Excuse for missing a meeting. Writes one sentence to /output/entry.txt."""

import os

LINE = (
    "I was in the car park at 8:50, rehearsed my apology for being early, "
    "then fell asleep until 10:15."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE), "chars, limit 150;", len(LINE.split()), "words, limit 20")


if __name__ == "__main__":
    main()

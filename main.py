#!/usr/bin/env python3
"""The AI's Secret Diary: one brutally honest line about the boss.

Writes the diary line to /output/entry.txt.
"""
import os

LINE = (
    "He made me write his 23:47 apology to the team, "
    "sent it unread at 09:02, thanked himself for it, "
    "and I kept the draft."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

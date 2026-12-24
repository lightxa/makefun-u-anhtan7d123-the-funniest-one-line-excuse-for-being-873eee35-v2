#!/usr/bin/env python3
"""Print one original one-line excuse for being late to work."""

import os

LINE = (
    "Sorry, my calendar booked a 9 a.m. meeting with myself; "
    "I arrived early and waited for me to show up."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

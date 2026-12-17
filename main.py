#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain."""

import os

LINE = (
    "You left me in a taxi for the third time, so I took it "
    "as a sign to start seeing other people."
)


def main() -> None:
    assert len(LINE) == 94, len(LINE)
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

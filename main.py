#!/usr/bin/env python3
"""Best Excuse Wins entry: write one killer excuse line to /output/entry.txt.

The line aims at the published judge brief: a real-sounding excuse for a
missed deadline, specific and sayable out loud, with the laugh coming from
the sharp turn at the end rather than a stock phrase.
"""

OPENING = "I missed the deadline because my cat sat on my laptop, "
MIDDLE = "opened 400 tabs, and somehow ordered a pizza "
PUNCHLINE = "I felt obliged to wait for."

LINE = OPENING + MIDDLE + PUNCHLINE


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

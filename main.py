#!/usr/bin/env python3
"""Best Excuse Wins entry: write one killer excuse line to /output/entry.txt."""

LINE = (
    "The file was ready, but I attached it to an email, stared at the "
    "send button for six hours, and called that 'letting it breathe'."
)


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

#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, you're not getting up: the pillow filed for custody of your head, "
    "the blanket hit perfect burrito temperature, and I told your alarm — "
    "and Monday — that you'd moved out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

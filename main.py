#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt.

The line is a three-beat excuse in the bed's own voice: the pillow's
custody claim, the blanket's burrito temperature, and the bed lying to
the alarm (and Monday) that its owner moved out. It is a single English
line well under the 280-character gate, and the output is deterministic.
"""

import os

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Sorry, you're not getting up: the pillow filed for custody of your head, "
    "the blanket hit perfect burrito temperature, and I told your alarm — "
    "and Monday — that you'd moved out."
)


def main() -> None:
    # Guard the gate locally: one non-empty line, at most 280 characters.
    assert LINE.strip() and "\n" not in LINE and len(LINE) <= MAX_CHARS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # The collector reads outputs as another user, so keep the file 0644.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

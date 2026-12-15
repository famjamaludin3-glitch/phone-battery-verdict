#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins.

Writes one line in the voice of a phone battery at its last 3%
to /output/entry.txt. The line must be 25 words or fewer
(and under 140 characters).
"""

import os

LINE = (
    "I'm at 3% because you watched a 40-minute 'save your battery' "
    "video at full brightness. Lesson learned, apparently not."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "entry must be 25 words or fewer"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

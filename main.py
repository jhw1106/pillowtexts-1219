#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight.

Writes one funny line (at most 140 characters, ending with a period):
the 12 a.m. text a pillow sends the person sleeping on it,
to /output/entry.txt.
"""

import os

LINE = (
    "12:00 a.m. — your ear's folded in half, you're drooling on my "
    "good corner, and somehow I'm the one who needs adjusting again."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()

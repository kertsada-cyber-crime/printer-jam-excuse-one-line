#!/usr/bin/env python3
"""Printer jam excuse one-liner (make.fun entry).

Writes exactly one line of English, in the printer's own first-person
voice, to /output/entry.txt — no trailing newline, deterministic.
"""

import os

LINE = (
    "I waited until page 47 of your 48-page report, blinked my one "
    "orange light, and ate the last sheet \u2014 the cartridge you "
    "swore was full is my alibi."
)


def main() -> None:
    # Gate (RULES.txt): UTF-8 text, 1-160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

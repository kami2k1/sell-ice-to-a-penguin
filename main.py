#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line (make.fun).

The entry is a single pitch line of at most 199 characters. The grader runs
this program in a sandbox with no network; it writes the line to
/output/entry.txt, and a judge model then pairs the lines and ranks the
funniest, most convincing and most original pitch highest.
"""

import os

LINE = (
    "Why stand on free ice when you can own the only cube in Antarctica "
    "with a certificate, a serial number and a waiting list? Limited "
    "edition, hand-chipped, and guaranteed to impress the neighbours."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE == LINE.strip() and "\n" not in LINE, "line must be one line"
    # Second revision: the entry line must be plain ASCII so it renders anywhere.
    assert LINE.isascii(), "line must be ASCII-only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

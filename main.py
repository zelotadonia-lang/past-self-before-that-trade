#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single line, the warning to my past self before that trade,
to /output/entry.txt. Deterministic: the same line on every run.
"""

import os

LINE = "The liquidity pool holds $800 and your buy is $5,000; after you click, you are the pool."


def main():
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

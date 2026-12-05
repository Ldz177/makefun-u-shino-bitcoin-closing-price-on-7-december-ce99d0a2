#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes one exact price call plus one sentence of reasoning to
/output/entry.txt. Deterministic: standard library only, no network,
no randomness, no files read. The entry text is a constant, so every
run writes byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $43,643. "
    "The bounce off the $41,949 crash low stalls at the 10% retracement "
    "of the $58,890\u2013$41,949 drop, and $1.25B of ETF outflows on 3\u20134 December "
    "drag Monday's close back toward the $42,000 low."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

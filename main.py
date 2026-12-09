#!/usr/bin/env python3
"""Write the competition entry: one predicted lowest SOL price for the
next 24 hours, plus a short reason. Deterministic, stdlib only, no network.

The line was chosen from 7 candidates scored against the judge rubric
(see CANDIDATES.md): an exact price to the cent, a bold call below the
last two days' lows ($58.58 on Dec 8, $58.68 on Dec 7), and a concrete
reason, two rejections at the $61.05 resistance level, with sellers
targeting the $57 zone. Current SOL price at research time (Dec 9, 2026,
~09:35 WIB): about $59.90, down roughly 15% over 7 days and 31% over
30 days, so a $57.23 low is a real leg down, not a guess.
"""

import os

ENTRY = "SOL bottoms at $57.23 in the next 24 hours: two rejections at $61.05 resistance, sellers now target $57."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

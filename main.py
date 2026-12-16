#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M. — make.fun entry.

Blind pairwise: 8 candidates (94%-full bowl, hallway noise,
gravity test, closed door, zoomies meeting, red dot, face-sit
breakfast reminder, moth in shoe) judged shuffled on the kit
criteria (funny payoff, human texting voice, originality,
specificity). Food/zoomies/door lines are the crowded field;
the moth stored in a shoe is a fresh two-beat scene and won.
"""

import os

ENTRY = "3:07am update: caught the moth. it's in your shoe now, for safekeeping. you're welcome"


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars, 1 line)")


if __name__ == "__main__":
    main()

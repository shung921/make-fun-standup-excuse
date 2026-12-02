#!/usr/bin/env python3
"""Worst Excuse for Missing the 9AM Standup.

Writes one deadpan Slack sentence excusing a missed 9AM standup to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic:
the same sentence, byte for byte, every run. No network, no randomness.
"""

import os

ENTRY = (
    "I was locked out of my own apartment by the smart lock "
    "I installed to stop getting locked out."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters, not
# only white space. The sentence is written with no trailing newline: on
# an exact tie the smaller text (fewer bytes) places first, so every byte
# counts. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry fails the gate"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

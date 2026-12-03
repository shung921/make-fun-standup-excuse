#!/usr/bin/env python3
"""Worst Excuse for Missing the 9AM Standup.

Writes one deadpan Slack sentence excusing a missed 9AM standup to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic:
the same sentence, byte for byte, every run. No network, no randomness.

After writing, the file is read back and checked byte for byte against
the sentence: an exact match and no trailing newline, or the run fails
loudly instead of shipping a corrupted entry.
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
assert not ENTRY.endswith("\n"), "entry must not end with a newline"
# One Slack message is one line: no embedded newline or carriage return
# may hide inside the sentence either.
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back self-check: the file on disk must be the sentence, byte
    # for byte, with no trailing newline. If the write was truncated,
    # re-encoded or altered, fail loudly instead of shipping it.
    with open(path, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "entry.txt differs from ENTRY"
    assert not written.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Word for Your Wi-Fi — make.fun entry.

Writes a single word describing the entrant's Wi-Fi to
$MAKEFUN_OUTPUT_DIR/entry.txt. The word must be exactly one word,
1-20 characters, with no stray whitespace and no trailing newline.
"""

import os
import sys

ENTRY = "Noncommittal"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out") or "out"
    # Guards: one word, letters only, within the 1-20 character limit.
    # The judge compares single words pairwise, so any extra whitespace
    # or punctuation would cost the entry before it is even read.
    if not ENTRY.isalpha():
        print("error: entry must be letters only", file=sys.stderr)
        return 1
    if " " in ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be exactly one word", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 20:
        print(f"error: entry is {len(ENTRY)} chars, must be 1-20",
              file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Read-back verification: what landed on disk must be exactly ENTRY.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

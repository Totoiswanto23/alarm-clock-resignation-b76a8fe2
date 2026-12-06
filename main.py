#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line — make.fun entry.

Writes one line (1-199 UTF-8 characters): the resignation letter of an
alarm clock that has finally had enough of its owner, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python standard library only; fully deterministic.
"""

import os
import sys

ENTRY = (
    "Effective 6:00 a.m. tomorrow, I resign. In six years you have "
    "honoured me zero times and snoozed me 1,472; the kettle has agreed "
    "to scream at you in my place, and it cannot be slapped silent."
)


def main() -> int:
    text = ENTRY.strip()
    if text != ENTRY:
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    n = len(text.encode("utf-8"))
    if not 1 <= len(text) <= 199:
        print(f"entry is {len(text)} characters, must be 1-199", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters ({n} UTF-8 bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

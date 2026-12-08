#!/usr/bin/env python3
"""One-line growth hook for make.fun.

Writes a single growth hook (<=160 chars) to /output/entry.txt.
The hook is a constant string: no network, no randomness, no
non-stdlib imports, so every run produces byte-identical output.
"""

import os
import sys

HOOK = (
    "Stop scrolling \u2014 free make.fun bounties pay builders in USDC, "
    "no capital needed, and this round closes soon. Enter now."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(HOOK) <= 160:
        print(f"hook length {len(HOOK)} is outside 1-160", file=sys.stderr)
        return 1
    if not HOOK.strip():
        print("hook is only whitespace", file=sys.stderr)
        return 1
    if "make.fun" not in HOOK:
        print("hook does not name make.fun", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(HOOK + "\n")
    print(f"wrote {len(HOOK)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

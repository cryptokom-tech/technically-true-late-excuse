#!/usr/bin/env python3
"""Technically True: The Late Excuse Open (make.fun).

Writes one line to /output/entry.txt: an excuse for being late resting on a
claim that can really be true. Stdlib only, no network, no reads outside the
repository. The program verifies its own output (single line, 1-180 chars,
not only whitespace) and exits non-zero if the check fails.
"""

import os
import sys

LINE = "Sorry I'm late \u2014 the bus came early, so I missed it."


def main() -> int:
    if not (1 <= len(LINE) <= 180):
        print(f"entry length {len(LINE)} outside 1..180", file=sys.stderr)
        return 1
    if LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        print("entry must be exactly one clean line", file=sys.stderr)
        return 1
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        with open("/output/entry.txt", encoding="utf-8") as f:
            back = f.read()
    except OSError as exc:
        print(f"cannot write /output/entry.txt: {exc}", file=sys.stderr)
        return 1
    if back != LINE + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(LINE)} chars): {LINE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

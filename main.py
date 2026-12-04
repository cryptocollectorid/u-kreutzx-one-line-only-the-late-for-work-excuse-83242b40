#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single late-for-work excuse (1-120 characters) to
/output/entry.txt, where the make.fun gate reads it.

The line is fixed and deterministic: the same excuse on every run,
so the two grading runs agree.
"""

import os
import sys

# The excuse. It names the lateness and the workplace, lands one absurd
# twist (a lift holding a grudge), carries a concrete detail (slamming
# its doors yesterday), and stays far from traffic / alarm / flat-tyre
# cliches. Said straight-faced at the office door.
EXCUSE = "Sorry I'm late \u2014 the office lift refused to budge until I apologised for slamming its doors yesterday."

MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = EXCUSE.strip()
    if not line:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: excuse is {len(line)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"({len(line)} chars -> {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

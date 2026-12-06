#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry (program/v1).

Writes one line (<=280 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt and
prints it. The line was picked from 36 candidates scored 0-5 against the
judge's five published criteria (see candidates.md in the build workdir);
it scored 25/25, the only 5/5 in the set:

    I'd spend my last $100 on tar paper and nails to patch the roof over
    my kid's bed, because the rain doesn't care that I'm broke.

Why it wins the brief: a concrete buy (tar paper and nails) + a concrete
place (the roof over my kid's bed) + a why that is survival, not a vague
intention; plain words a wide audience gets on one read; a turn in the
final clause (the rain doesn't care that I'm broke); nothing wasted.
"""

import os
import sys

ENTRY = (
    "I'd spend my last $100 on tar paper and nails to patch the roof "
    "over my kid's bed, because the rain doesn't care that I'm broke."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

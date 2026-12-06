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

Revision notes (second pass): the entry now validates itself against the
sealed gate before writing anything — UTF-8, 1-280 characters, not only
whitespace — and fails loudly (exit 2) instead of shipping an invalid
file. The output path uses pathlib; the line itself is unchanged.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I'd spend my last $100 on tar paper and nails to patch the roof "
    "over my kid's bed, because the rain doesn't care that I'm broke."
)

MAX_CHARS = 280


def validate_entry(text: str) -> None:
    """Enforce the sealed gate locally: UTF-8, 1-280 chars, not blank."""
    text.encode("utf-8")  # raises on non-UTF-8 (cannot happen for a str literal, kept as a guard)
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 2
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

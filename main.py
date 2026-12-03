#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun entry (v4).

The program prints nothing and takes no input: it writes a single
one-sentence store review of adult life to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output), mode 0644.

The joke this time is the weekly grocery shop. Every adult knows the
ritual: a whole paycheck disappears into bags of food, the bags get
put away with great ceremony -- and then you open the fridge, stare
into it, and conclude there is nothing to eat. The twist is that the
"nothing to eat" is not a shortage; it is the punchline of having
just bought everything. Short, specific, and in the voice of a buyer
who would not recommend the product.

Deliberately writes to exactly one place: the output directory given
by the environment. It never writes under the program's own directory
(the grader mounts that read-only), so it exits 0 in the sandbox.
"""

import os
from pathlib import Path

REVIEW = (
    "One star: I spent my whole paycheck on groceries, "
    "put them away, and now there's nothing to eat."
)

MAX_CHARS = 160
MAX_WORDS = 25


def check(review):
    """Enforce the bounty gate before writing anything."""
    if not review or review != review.strip():
        raise ValueError("entry must be non-blank text with no edge whitespace")
    if len(review) > MAX_CHARS:
        raise ValueError(f"entry is {len(review)} chars, over the {MAX_CHARS} cap")
    if len(review.split()) > MAX_WORDS:
        raise ValueError("entry is over the 25-word cap")
    if any(c in review for c in "\r\n"):
        raise ValueError("entry must be one line, no line breaks")
    if review.count(".") != 1 or review[-1] != ".":
        raise ValueError("entry must be exactly one sentence ending in a period")


def main():
    check(REVIEW)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()

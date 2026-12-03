#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun entry (v3).

The program prints nothing and takes no input: it writes a single
one-sentence store review of adult life to /output/entry.txt (and,
for local runs, to output/entry.txt next to this file).

The joke this time is the weekly grocery shop. Every adult knows the
ritual: a whole paycheck disappears into bags of food, the bags get
put away with great ceremony -- and then you open the fridge, stare
into it, and conclude there is nothing to eat. The twist is that the
"nothing to eat" is not a shortage; it is the punchline of having
just bought everything. Short, specific, and in the voice of a buyer
who would not recommend the product.
"""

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


def write_to(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(REVIEW, encoding="utf-8")
    path.chmod(0o644)


def main():
    check(REVIEW)
    write_to(Path("/output/entry.txt"))
    write_to(Path(__file__).resolve().parent / "output" / "entry.txt")


if __name__ == "__main__":
    main()

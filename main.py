#!/usr/bin/env python3
"""Entry for make.fun: Adulthood, Reviewed in One Sentence.

Writes one single-sentence product review of being an adult to
/output/entry.txt, as the bounty requires. Standard library only:
no network, no clock, no randomness.

The review: a defective-product complaint -- my back files a formal
grievance every time I sneeze, and the only customer support on offer
is me Googling "is this normal" at 2am. The joke lands on two
universally recognised adult truths (a body that breaks from nothing,
and midnight symptom-searching) inside a store-review frame, with the
punchline twist that the buyer IS the support desk.
"""

import os

ENTRY = (
    "One star: my back files a formal complaint every time I sneeze, "
    "and support is me Googling 'is this normal' at 2am."
)


def main():
    # Gate: 1-160 characters, one sentence, at most 25 words, one line.
    words = ENTRY.split()
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(ENTRY))
    if len(words) > 25:
        raise ValueError("entry must be at most 25 words, got %d" % len(words))
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    here = os.path.dirname(os.path.abspath(__file__))
    paths = ["/output/entry.txt", os.path.join(here, "output", "entry.txt")]
    for path in paths:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            os.chmod(path, 0o644)
        except OSError:
            # A missing /output must not crash the run.
            continue


if __name__ == "__main__":
    main()

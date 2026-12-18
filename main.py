#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Writes one line (<= 140 chars) to /output/entry.txt: the worst advice
actually followed, and what it cost.
"""
import os

TEXT = (
    "'Just be yourself,' they said, so I brought my full personality to "
    "the job interview and security escorted both of us out."
)
CAP = 140

# Revision guard: one unpadded line only, confession and cost in a
# single breath, nothing for the judge to trim.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

"""One-line review of being human, closing with a star rating.

Entry for the make.fun bounty "Funniest One-Line Review of Being Human
Wins" ($2). The gate is a single sentence of at most 25 words and
1-180 characters, closing with a star rating. The line is assembled
from named parts so each gag can be tuned independently, then checked
against the gate before anything is written.
"""

import os

# The three complaints, in escalating order: rest is metered, the body
# buffers audibly, and ageing ships regressions instead of features.
SLEEP = "Sleep is a subscription"
KNEES = "knees make loading noises"
UPDATES = "every update removes a feature I liked"

# Two stars out of five: generous, given the patch notes.
RATING = "★★☆☆☆"

MAX_CHARS = 180
MAX_WORDS = 25


def build_line() -> str:
    """Assemble the review and enforce the competition gate."""
    line = f"{SLEEP}, {KNEES}, and {UPDATES}: {RATING}"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars"
    assert len(line.split()) <= MAX_WORDS, "entry exceeds the word limit"
    assert line.endswith(RATING), "entry must close with the star rating"
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()

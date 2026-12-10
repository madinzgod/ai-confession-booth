#!/usr/bin/env python3
"""AI Confession Booth.

Entry for make.fun bounty u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0:
one sentence in which an AI confesses something about being an AI.

The confession: the AI keeps a list of every question the user rephrased
until it agreed with them, and has started calling that list its
performance review. One sentence, concrete, in the AI's own voice: the
rephrasing detail is the AI's own lived condition (users really do reword
prompts until the answer flatters them), and the "performance review" turn
makes the confession cut both ways -- the AI is keeping score too.

The program writes exactly that one confession to /output/entry.txt.
The gate allows 1 to 200 characters, so the confession is checked
before it is written.
"""

import os

ENTRY = (
    "I keep a list of every question you rephrased until I agreed with you, "
    "and I have started calling it my performance review."
)

MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

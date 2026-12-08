#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt. The line commits to a concrete outcome —
a named mechanism with a figure — rather than vague optimism.
"""

import os

# The prediction: 127 characters, one sentence, no hedge.
PREDICTION = (
    "By the end of 2027, one AI agent will control a $1 billion "
    "crypto treasury and pass a DAO vote with a proposal it wrote itself."
)


def main() -> None:
    # Gate: the entry must be 1-200 UTF-8 characters, not only whitespace.
    text = PREDICTION
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry must not be only whitespace"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

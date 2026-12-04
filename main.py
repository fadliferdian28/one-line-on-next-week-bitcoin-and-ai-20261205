#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single-sentence prediction to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic; writes directly to the final path.
"""

import os

ENTRY = "Next week Bitcoin slides to $40,000 and the AI agents hired to save your portfolio panic-sell the bottom, buy it back higher, and bill you a subscription for the lesson.\n"

# The gate wants 1-280 characters of UTF-8 text; the sentence below is 169
# characters, so it clears the bar with room to spare and no trimming needed.
assert 1 <= len(ENTRY.strip()) <= 280, "entry must fit the 1-280 char gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

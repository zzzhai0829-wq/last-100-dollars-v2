#!/usr/bin/env python3
"""What You'd Do With Your Last $100 entry (revision: docstring only).

Writes one sentence saying what the author would do with their last
$100 to /output/entry.txt. The entry must follow the bounty rules: a
single line of at most 280 UTF-8 characters. This file's sentence is
170 characters long, well inside the limit.
"""

import os

SENTENCE = (
    "I'd spend $87 on a month of groceries \u2014 rice, eggs, cooking oil "
    "\u2014 and keep $13 in my pocket, because my last $100 isn't for a "
    "dream, it's for making sure I eat next week."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

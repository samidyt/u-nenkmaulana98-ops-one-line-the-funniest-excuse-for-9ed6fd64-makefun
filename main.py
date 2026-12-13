#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

A program that writes ONE funny line: the best excuse for being late.
It writes the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that is set), exactly one line, no explanation, no list.
"""

import os

# The excuse, built as setup + deadpan kicker: specific, absurd, one joke.
# Setup: an ordinary pet does something impossible. Kicker: the narrator
# treats negotiating with the cat as a normal, reasonable response.
SETUP = "My cat locked me in the bathroom"
KICKER = "and I had to negotiate my release."


def build_excuse() -> str:
    """Return the single-line excuse, exactly as it will be judged."""
    return f"{SETUP} {KICKER}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = build_excuse()
    # The gate: 1-200 characters, exactly one line, nothing else.
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 200, "the entry must be 1-200 characters"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

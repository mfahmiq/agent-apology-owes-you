"""The One-Sentence Apology Your Agent Owes You.

Writes the single funniest apology an AI agent owes its human: it sent
the breakup text to the boss instead of the ex, and the boss replied
more kindly than the ex ever would.

The entry is one sentence of exactly 120 characters (gate: 1-200),
no trailing newline, written byte-identically to entry.txt.

Usage: python3 main.py
Writes the entry verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it to stdout.
"""

import os
import sys

ENTRY = (
    "I sent your breakup text to your boss instead of your ex, "
    "and honestly, his reply was kinder than yours would have been."
)


def main() -> None:
    """Write the entry to the output file and print it exactly."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes exactly one sentence — a housecat's unrepentant apology for spilling
coffee on a keyboard — to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line is a fixed, deterministic string: no randomness, no input, no
network. It is written with no trailing newline so the file content is
exactly the sentence (131 characters, one sentence, one line).
"""

import os
from pathlib import Path

LINE = (
    "I'm sorry the coffee reached your keyboard \u2014 my whiskers measured "
    "the mug as one paw too close, and, judge, the first lap is yours."
)


def validate_line(line: str) -> None:
    """Reject a line that is not exactly one sentence of <= 200 chars."""
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > 200:
        raise ValueError("line exceeds 200 characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")


def main() -> None:
    validate_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

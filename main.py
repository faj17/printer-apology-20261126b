#!/usr/bin/env python3
"""The Printer Apology — writes a one-line apology from an office printer
to /output/entry.txt.

The printer apologises for eating the office's report: after a year of
spreadsheets, it was the first page worth reading. The line is assembled
from two fragments: the setup (the apology and the grievance) and the
punchline. validate() enforces the competition gate (1-120 chars, not
only whitespace) before anything is written.
"""

import os

SETUP = "Sorry I ate your report. After a year of spreadsheets,"
PUNCH = "it was the first page I actually wanted to read."

MAX_CHARS = 120


def assemble() -> str:
    return f"{SETUP} {PUNCH}"


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main():
    line = validate(assemble())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

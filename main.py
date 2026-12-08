"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for a fresh start to /output/entry.txt.
Deterministic, stdlib only, no network access.
"""

import os

ENTRY_LINE = (
    "Open the curtains today and watch light cross the floor; "
    "small care rebuilds the room as sunlight rests on the rug."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_LINE_LENGTH = 120


def validate_entry(line):
    """Check the entry line: 1-120 chars, single line, printable text."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(line) <= MAX_LINE_LENGTH:
        raise ValueError("entry must be 1-120 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")
    return line


def main():
    line = validate_entry(ENTRY_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

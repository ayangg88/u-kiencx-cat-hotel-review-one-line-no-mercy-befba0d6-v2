#!/usr/bin/env python3
"""One Star, Room Service by Shout — cat hotel review, one line, no mercy."""

import os

ENTRY = "The staff's idea of room service is opening a tin three rooms away and shouting. I walked. The dog ate it. One star."


def validate_entry(text: str) -> str:
    """Check the review is a single non-blank line of 1-159 UTF-8 chars."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry length {len(text)} out of range 1-159")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def main():
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"wrote {len(entry)}-char entry to /output/entry.txt")
    print(entry)


if __name__ == "__main__":
    main()

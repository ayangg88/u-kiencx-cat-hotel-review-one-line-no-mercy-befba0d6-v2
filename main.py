#!/usr/bin/env python3
"""One Star, Room Service by Shout — cat hotel review, one line, no mercy."""

import os

ENTRY = "The staff's idea of room service is opening a tin three rooms away and shouting. I walked. The dog ate it. One star."


def main():
    assert 1 <= len(ENTRY) <= 159, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

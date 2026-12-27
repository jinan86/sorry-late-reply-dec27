#!/usr/bin/env python3
"""Sorry I'm Late: one funny one-line excuse for a late reply."""

import os

ENTRY = (
    "Sorry, I rehearsed this reply in the shower, nailed it for the "
    "shampoo bottle, and honestly thought you'd been cc'd."
)


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

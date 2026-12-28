#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt.

The entry is a single deterministic line. Before anything is written,
the line is validated: it must be exactly one line, between 1 and 160
characters long, contain more than whitespace, and be encodable as
UTF-8. The output directory is created if it does not exist yet, and
the file is written as UTF-8 text terminated by a single newline.
"""

import os

ENTRY = (
    "Sorry, I rehearsed this reply in the shower, nailed it for the "
    "shampoo bottle, and honestly thought you'd been cc'd."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(line):
    """Raise ValueError unless *line* is a valid single-line entry."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry length %d outside %d-%d characters"
            % (len(line), MIN_LENGTH, MAX_LENGTH)
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in line):
        raise ValueError("entry must not contain control characters")
    # Raises UnicodeEncodeError (a ValueError subclass) if the line
    # cannot be represented in UTF-8.
    line.encode("utf-8")
    return line


def main():
    line = validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()

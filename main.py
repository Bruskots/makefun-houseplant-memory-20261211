#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes the note a neglected houseplant leaves for the person who forgot
to water it: one line, polite on the surface and cutting underneath.
"""

import os

ENTRY = (
    "Don't mind me \u2014 my leaves have learned to bow "
    "to the empty watering can, and bowing, I've found, "
    "is terribly good manners."
)

# The gate requires 1 to 200 characters of UTF-8 text, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    stripped = text.strip()
    if not (MIN_CHARS <= len(stripped) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(stripped)}"
        )
    if text != stripped:
        raise ValueError("entry must not start or end with whitespace")
    return text


def main() -> None:
    entry = validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()

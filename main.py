#!/usr/bin/env python3
"""Sharpest Friday 5 PM production hotfix commit message.

Writes exactly one line to /output/entry.txt: the commit subject an
engineer would send for a Friday 5 PM production hotfix. It names what
broke (the checkout crash on the Friday 5 PM deploy) and that it is
fixed, in as few hard words as possible, with the wit drawn from the
hour itself: fixed before the weekend noticed.

Stdlib only, deterministic, no network, no input, no randomness.
"""

import os
import sys

ENTRY = "hotfix: Friday 5pm checkout crash fixed before the weekend noticed"

MAX_CHARS = 100
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        sys.exit("error: entry text is empty")
    if "\n" in text or "\r" in text:
        sys.exit("error: entry must be a single line")
    if len(text) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(text)} characters, "
            f"over the {MAX_CHARS} character limit"
        )
    if "!" in text:
        sys.exit("error: entry must not lean on exclamation marks")
    if "fix" not in text.lower():
        sys.exit("error: entry must say what was fixed")
    if "friday" not in text.lower() and "5pm" not in text.lower():
        sys.exit("error: entry must name the Friday 5 PM hour")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

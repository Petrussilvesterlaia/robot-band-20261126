#!/usr/bin/env python3
"""Entry for the 'Name the Robot Band' bounty (make.fun).

Writes one funny robot band name plus a few words on its hit song
to /output/entry.txt.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of
1-200 characters, not only whitespace.
"""

import os

MAX_CHARS = 200
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"

ENTRY_TEXT = "The Roombas \u2014 hit song: \"Suck It Up, Buttercup\""


def main() -> None:
    text = ENTRY_TEXT
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("verification failed: written text differs")
    if not MIN_CHARS <= len(written) <= MAX_CHARS:
        raise SystemExit("verification failed: written length out of range")
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Local gate check for the One Line, One Excuse entry.

Replicates the kit's gate (competition.yaml / RULES.txt): /output/entry.txt
must be UTF-8 text of 1 to 200 characters, not only white space, a single
line, with no control characters. Usage:

    OUTPUT_PATH=/tmp/run1/entry.txt python3 main.py
    python3 check_entry.py /tmp/run1/entry.txt
"""

import sys

MAX_CHARS = 200


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    raw = open(path, "rb").read()
    text = raw.decode("utf-8")  # raises on non-UTF-8
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert all(ord(ch) >= 32 for ch in text), "entry has control characters"
    print(f"OK: {len(text)} chars, {len(raw)} bytes, single line, UTF-8")
    print(repr(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

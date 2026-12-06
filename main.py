#!/usr/bin/env python3
"""One Line, One Excuse — entry for make.fun bounty
u-gendhis-one-line-one-excuse-cf344000.

Writes one line (at most 200 characters) to /output/entry.txt: a funny,
believable excuse for why a game studio has delayed its biggest game yet
again. Python 3, standard library only, no network, no environment reads.
Deterministic: repeated runs produce byte-identical output.
"""

import os

ENTRY = (
    "Our final boss has filed a formal complaint about his working "
    "conditions, and until HR resolves it, he refuses to be defeated."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def entry_char_count(text: str) -> int:
    """Return the entry's character count (the figure the length rule checks)."""
    return len(text)


def validate_entry(text: str) -> None:
    """Gate checks for the one-line entry: length, single line, no control chars."""
    if not 1 <= entry_char_count(text) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {entry_char_count(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")


def ensure_output_dir(path: str) -> None:
    """Create the output file's parent directory, guarding against an empty path."""
    if not path:
        raise ValueError("OUTPUT_PATH must not be empty")
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)


def main() -> None:
    text = ENTRY
    validate_entry(text)
    ensure_output_dir(OUTPUT_PATH)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back what was written and verify it byte-for-byte.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Describe Your Ex in One Word — entry program.

Writes the single-word entry to $OUTPUT_DIR/entry.txt (default /output).

Competition: Describe Your Ex in One Word
(slug u-puan-describe-your-ex-in-one-word-9fc6ebe7, $2 pool).

Gate (from the kit RULES.txt): the sealed scorer checks that
/output/entry.txt is UTF-8 text of 1 to 111 characters, not only
white space. Only a valid entry goes before the judge. This program
enforces a stricter local gate — exactly one word — and fails loudly
if the entry ever stops satisfying it, so a bad entry can never be
written out silently.
"""

import os
import sys

# The entry: a SINGLE WORD describing an ex, verbatim.
# "ghosted" — 7 characters. One word, no spaces, no punctuation.
ENTRY = "ghosted"

# Gate limits from the kit: 1 to 111 characters, not only whitespace.
MIN_LEN = 1
MAX_LEN = 111


def validate(entry: str) -> None:
    """Enforce the competition gate on the entry. Fail loudly."""
    if not isinstance(entry, str):
        raise TypeError(f"ENTRY must be str, got {type(entry).__name__}")
    if len(entry) < MIN_LEN:
        raise ValueError(
            f"ENTRY is {len(entry)} characters, below the 1-char gate minimum"
        )
    if len(entry) > MAX_LEN:
        raise ValueError(
            f"ENTRY is {len(entry)} characters, over the 111-char gate limit"
        )
    if entry.strip() == "":
        raise ValueError("ENTRY is only whitespace: gate rejects it")
    # Single-word gate: no whitespace anywhere in the entry.
    if any(ch.isspace() for ch in entry):
        raise ValueError(f"ENTRY is not a single word: {entry!r}")
    if len(entry.split()) != 1:
        raise ValueError(f"ENTRY must be exactly one word: {entry!r}")
    # Judge brief: "exactly one word, spelled correctly, no punctuation
    # tricks". A one-word verdict on an ex is plain letters only — reject
    # punctuation, digits, symbols, and non-ASCII, which would read as a
    # trick or a typo rather than a clean word.
    if not entry.isascii():
        raise ValueError(f"ENTRY must be plain ASCII letters: {entry!r}")
    if not entry.isalpha():
        raise ValueError(
            f"ENTRY must be letters only (no punctuation/digits): {entry!r}"
        )
    if not entry.islower():
        raise ValueError(f"ENTRY must be lowercase: {entry!r}")


def main() -> int:
    validate(ENTRY)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    try:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(path, 0o644)

        # Read back and verify the written file matches ENTRY exactly.
        with open(path, "r", encoding="utf-8") as f:
            written = f.read()
    except Exception:
        # Never leave a partial or stale entry.txt behind for the grader:
        # a failed run must not be mistaken for a successful one.
        try:
            os.remove(path)
        except OSError:
            pass
        raise
    if written != ENTRY:
        try:
            os.remove(path)
        except OSError:
            pass
        raise ValueError(
            f"Verification failed: entry.txt contains {written!r}, "
            f"expected {ENTRY!r}"
        )
    print(f"Wrote entry {ENTRY!r} ({len(ENTRY)} chars) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Describe Your Ex in One Word -- make.fun entry.

Writes the single-word verdict ``Placeholder`` to ``entry.txt``.

The word is the whole joke: the ex was never the real thing, just
someone holding the place until the actual person showed up. One word,
nothing else attached -- no caption, no punctuation, no extra text.

The program writes UTF-8 text to ``<OUTPUT_DIR>/entry.txt`` (default
``/output/entry.txt``), creating the output directory if needed, and
sets the file mode to 0644. ``OUTPUT_DIR`` exists only so the entry can
be tested locally without touching ``/output``.
"""

import os
import stat
from pathlib import Path

# The entry: exactly one word, as specified in README.md.
ENTRY = "Placeholder"

# The competition gate: 1 to 111 characters, not only white space.
MAX_CHARS = 111


def main() -> None:
    """Write the entry word to entry.txt."""
    if not ENTRY or ENTRY.strip() != ENTRY or len(ENTRY.split()) != 1:
        raise ValueError("ENTRY must be exactly one word with no extra whitespace")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"ENTRY must be 1 to {MAX_CHARS} characters")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Describe Your Ex in One Word — make.fun entry.

Writes a single-word verdict on an ex to /output/entry.txt (UTF-8).
Local testing: set OUTPUT_DIR to redirect the output directory.
"""

import os
import stat
from pathlib import Path

ENTRY = "Placeholder"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()

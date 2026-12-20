#!/usr/bin/env python3
"""Write the one-line birthday excuse entry."""

import os
from pathlib import Path

LINE = (
    "Sorry, Dad, I remembered at 11:58, wished the wrong Harold "
    "happy birthday, he cried — dinner's on me Sunday, and "
    "Harold's already invited."
)


def main() -> None:
    # Competition gate: entry.txt must be 1-200 characters.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, outside 1-200")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()

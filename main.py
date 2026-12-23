#!/usr/bin/env python3
"""Write the suitcase's one line to the output directory."""

import os
from pathlib import Path

ENTRY = "'Priority,' my tag said — then you sat on my zipper, crammed in three 'light' fridge magnets, and left me by the door for a week."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

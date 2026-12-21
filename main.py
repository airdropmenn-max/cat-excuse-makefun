#!/usr/bin/env python3
"""Write the cat's one-line excuse to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "You bought a 'shatterproof' bowl in March. "
    "I have peer-reviewed that claim. It is false."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

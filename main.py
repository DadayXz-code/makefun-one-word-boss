#!/usr/bin/env python3
"""One Word for the Boss.

Writes exactly one word describing the boss to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).

The word is "Hoverer": the boss who stands behind your chair, watching
every keystroke. One real word, funny on its own, true of bosses
everywhere, and fresh next to the usual "Micromanager".

SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

WORD = "Hoverer"


def main() -> None:
    """Write the single word to entry.txt, and nowhere else."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    # Exactly the word, no trailing newline: the gate counts characters.
    (out / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()

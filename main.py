#!/usr/bin/env python3
"""Write the entry artifact: one line, the excuse, as UTF-8 to entry.txt.

The line itself lives in entry.txt beside this script, so the program is a
plain copy: same bytes out on every run, no clock, no randomness.
"""

import sys
from pathlib import Path
from os import environ

SOURCE = Path(__file__).resolve().parent / "entry.txt"


def excuse() -> str:
    """The entry text, stripped of any stray surrounding whitespace."""
    return SOURCE.read_text(encoding="utf-8").strip()


def main() -> int:
    out_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and fewer bytes is the
    # leaderboard's tie-break.
    (out_dir / "entry.txt").write_bytes(excuse().encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Write the Friday 4 December 2026 world broadsheet to /output/entry.png.

The artwork ships with this repository as entry.png (drawn by draw.py);
this program copies it byte-for-byte so the output is deterministic
and does not depend on system fonts or any network access.
"""
# One image, one day: Friday 4 December 2026, 28 dated stories.
import shutil
import sys
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


if __name__ == "__main__":
    main()

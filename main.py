"""Write the day's news image for make.fun news-image-20261204.

The program copies entry.png, which sits beside this file, to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when the variable is
unset). The bytes are never transformed, so two runs of the grader produce
identical output.
"""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def destination() -> Path:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(root) / "entry.png"


def main() -> int:
    if not SOURCE.is_file():
        print("entry.png is missing beside main.py", file=sys.stderr)
        return 1
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    print("wrote %s (%d bytes)" % (target, target.stat().st_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""make.fun bounty entry: news-image-20261204.

Copies entry.png, which sits beside this script, to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png) without altering a
single byte, so repeated runs always produce the same image.
"""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEFAULT_OUTPUT_DIR = "/output"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def output_path() -> Path:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(root) / "entry.png"


def main() -> None:
    if not SOURCE.is_file():
        sys.exit(f"entry.png is missing beside the script: {SOURCE}")
    size = SOURCE.stat().st_size
    if size > MAX_BYTES:
        sys.exit(f"entry.png is {size} bytes, over the {MAX_BYTES} byte limit")
    with SOURCE.open("rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        sys.exit("entry.png does not start with the PNG signature")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    print(f"entry.png written: {target.stat().st_size} bytes")


if __name__ == "__main__":
    main()

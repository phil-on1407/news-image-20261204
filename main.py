"""Copy the day's entry image for make.fun news-image-20261204.

The program copies entry.png, which sits beside this file, to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when the variable is
unset). The bytes are copied unchanged, so repeated runs produce identical
output.

Before copying, the source is checked to be a PNG no larger than 1 MiB; the
copy itself stays byte-exact so the output remains deterministic.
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
MAX_SOURCE_BYTES = 1048576


def output_path() -> Path:
    root = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(root) / "entry.png"


def source_problem() -> str | None:
    """Return why the source is unusable, or None when it looks fine."""
    if not SOURCE.is_file():
        return f"source image not found: {SOURCE}"
    size = SOURCE.stat().st_size
    if size > MAX_SOURCE_BYTES:
        return (
            f"source image is {size} bytes, over the "
            f"{MAX_SOURCE_BYTES} byte limit: {SOURCE}"
        )
    with SOURCE.open("rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        return f"source image does not start with the PNG signature: {SOURCE}"
    return None


def main() -> int:
    problem = source_problem()
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target.stat().st_size} bytes to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

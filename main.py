"""make.fun bounty entry: news-image-20261204.

Copies entry.png beside this script to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png) without changing a byte.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def parse_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def validate_source(path: Path) -> int:
    if not path.is_file():
        sys.exit(f"entry.png is missing beside the script: {path}")
    size = path.stat().st_size
    if size > MAX_BYTES:
        sys.exit(f"entry.png is {size} bytes, over the {MAX_BYTES} byte limit")
    with path.open("rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            sys.exit("entry.png does not start with the PNG signature")
    return size


def write_entry(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


def main() -> None:
    size = validate_source(SOURCE)
    target = parse_output_dir() / "entry.png"
    write_entry(SOURCE, target)
    print(f"destination: {target.resolve()}")
    print(f"bytes: {size}")


if __name__ == "__main__":
    main()

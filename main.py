#!/usr/bin/env python3
"""make.fun news-image-20261203 entry (Python 3.13, standard library only).

The repository holds one finished front-page image, entry.png, drawn for
this contest from the world news of Thursday 3 December 2026. This
program copies that image, byte for byte, to the output directory as
entry.png, so two runs always write exactly the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The gate's limits are checked before copying: the picture must be a
whole PNG of at most 1 MiB and at most 1024 by 1024 pixels. A picture
past a limit is still copied, but each refusal is named on stderr so a
local run shows it before submission.
"""

import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def picture_size(data: bytes) -> tuple[int, int] | None:
    """Width and height from a PNG IHDR header, or None if not a PNG."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def picture_refusals(path: Path) -> list[str]:
    """One line per gate limit the picture at path is past."""
    data = path.read_bytes()
    found: list[str] = []
    if len(data) > MAX_BYTES:
        found.append(f"picture cap: {path.name} is {len(data):,} bytes (max {MAX_BYTES:,})")
    size = picture_size(data)
    if size is None:
        found.append(f"picture: {path.name} is not a PNG whose size can be read")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: {path.name} is {size[0]}x{size[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    return found


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"main.py: {source} is missing from the repository", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    data = source.read_bytes()
    target.write_bytes(data)
    size = picture_size(data)
    if size is not None:
        print(f"main.py: wrote {target} ({len(data):,} bytes, {size[0]}x{size[1]} pixels)")
    for line in picture_refusals(source):
        print(line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Cutest Cat Picture Showdown - make.fun entry.

Writes the AI-generated cat picture (cat.jpg, bundled in this repo) to
/output/entry.png, the single image the judge compares pairwise.

The picture itself was generated once, at build time, by an AI image model:
a tiny fluffy orange tabby kitten caught mid-yawn, wedged snugly into a
small cardboard box, big round amber eyes, warm golden-hour light, clean
soft background. It is committed as cat.jpg; this program only delivers it.
It validates the gate first (whole JPEG, at most 1 MiB, at most 1024x1024)
and then copies the bytes unchanged, so every run - including the grader's
two runs - produces a byte-identical /output/entry.png.

Python 3.13, standard library only, no network, deterministic.
"""

import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "cat.jpg"
OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUTPUT = OUTPUT_DIR / "entry.png"

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Read width/height from a JPEG's SOF marker (stdlib only)."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (missing SOI marker)")
    i = 2
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        size = struct.unpack(">H", data[i + 2:i + 4])[0]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + size
    raise ValueError("no SOF marker found")


def main() -> int:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"gate fail: {len(data)} bytes > {MAX_BYTES}", file=sys.stderr)
        return 1
    width, height = jpeg_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        print(f"gate fail: {width}x{height} > {MAX_DIM}x{MAX_DIM}", file=sys.stderr)
        return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    os.chmod(OUTPUT, 0o644)
    print(f"wrote {OUTPUT} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

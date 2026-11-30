#!/usr/bin/env python3
"""Cutest Cat Picture Showdown - entry program.

Validates the bundled AI-generated cat picture (cat.jpg) against the
bounty gate, then copies it byte-for-byte to /output/entry.png.

Gate (from competition.yaml):
  - input must be a whole JPEG (magic bytes FF D8)
  - dimensions from the SOF marker must be 1024 x 1024
  - file size at most 1 MiB (1,048,576 bytes)

Standard library only. Deterministic: the output is a byte-for-byte copy
of the input, written with mode 0644.

Revision (30 Nov 2026, ~23:00 WIB): --input/--output CLI flags, output
directory auto-creation, sha256 verification of the written copy, SOF2
(progressive JPEG) explicitly supported with zero-dimension rejection,
and distinct exit codes (2 not a JPEG, 3 wrong dimensions, 4 over the
size limit, 5 output verification failed).
"""

import argparse
import hashlib
import os
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576
JPEG_SOI = b"\xff\xd8"
OUTPUT_MODE = 0o644

# SOF markers that carry width/height (baseline/extended/progressive).
SOF_MARKERS = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
               0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}


def fail(message, code=1):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(code)


# Exit codes: 1 generic/structural error, 2 input is not a JPEG,
# 3 wrong dimensions, 4 input over the 1 MiB size limit,
# 5 output verification failed.
EXIT_NOT_JPEG = 2
EXIT_BAD_DIMENSIONS = 3
EXIT_TOO_LARGE = 4
EXIT_VERIFY_FAILED = 5


def jpeg_dimensions(data):
    """Return (width, height) parsed from the first SOF marker."""
    if len(data) < 2 or data[:2] != JPEG_SOI:
        fail("input is not a JPEG (missing FFD8 SOI marker)",
             code=EXIT_NOT_JPEG)
    pos = 2
    while pos + 1 < len(data):
        if data[pos] != 0xFF:
            fail(f"invalid JPEG marker at offset {pos}")
        marker = data[pos + 1]
        if marker == 0xFF:  # fill byte, skip
            pos += 1
            continue
        # Standalone markers with no length field.
        if marker == 0xD8 or marker == 0x01 or 0xD0 <= marker <= 0xD9:
            pos += 2
            continue
        if pos + 4 > len(data):
            fail("truncated JPEG segment header")
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            fail("truncated JPEG segment")
        if marker in SOF_MARKERS:
            # SOF0 (0xC0, baseline) and SOF2 (0xC2, progressive) share the
            # same layout: precision byte, then height, then width.
            segment = data[pos + 4:pos + 2 + length]
            if len(segment) < 5:
                fail("truncated SOF segment")
            height = struct.unpack(">H", segment[1:3])[0]
            width = struct.unpack(">H", segment[3:5])[0]
            if width == 0 or height == 0:
                fail(f"SOF marker 0x{marker:02X} has zero dimension "
                     f"({width}x{height})", code=EXIT_BAD_DIMENSIONS)
            return width, height
        pos += 2 + length
    fail("no SOF marker found in JPEG")


def parse_args(argv):
    """Parse CLI arguments. Defaults keep the original behaviour."""
    here = os.path.dirname(os.path.abspath(__file__))
    parser = argparse.ArgumentParser(
        description="Validate cat.jpg against the bounty gate and copy "
                    "it byte-for-byte to the output path.")
    parser.add_argument("--input", default=os.path.join(here, "cat.jpg"),
                        help="input JPEG (default: cat.jpg next to main.py)")
    parser.add_argument("--output", default="/output/entry.png",
                        help="output path (default: /output/entry.png)")
    return parser.parse_args(argv)


def main(argv):
    args = parse_args(argv[1:])
    input_path = args.input
    output_path = args.output

    # Refuse to clobber the input: input and output must be different files.
    if os.path.abspath(input_path) == os.path.abspath(output_path):
        fail("input and output must be different files: "
             f"{input_path} == {output_path}")

    if not os.path.isfile(input_path):
        fail(f"input file not found: {input_path}")
    size = os.path.getsize(input_path)
    if size > MAX_BYTES:
        fail(f"input is {size} bytes, over the 1 MiB ({MAX_BYTES} byte) limit",
             code=EXIT_TOO_LARGE)
    with open(input_path, "rb") as fh:
        data = fh.read()
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail(f"dimensions are {width}x{height}, expected "
             f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}",
             code=EXIT_BAD_DIMENSIONS)

    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(output_path, "wb") as fh:
        fh.write(data)
    os.chmod(output_path, OUTPUT_MODE)
    # Verify the copy: re-read the output and compare its sha256 with the
    # input. A mismatch (e.g. a short write) is a hard failure.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        fail(f"output verification failed: {output_path} does not match "
             f"{input_path} (sha256 mismatch)",
             code=EXIT_VERIFY_FAILED)
    print(f"ok: {input_path} ({size} bytes, {width}x{height} JPEG) "
          f"-> {output_path} (mode 0644, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

#!/usr/bin/env python3
"""Entrypoint for the make.fun news-image-20261203 entry.

Copies the finished newspaper image (entry.png, stored beside this
script) into the output directory the grader provides through the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output when
the variable is unset. The PNG is validated before and after the copy
so a truncated or corrupt file fails loudly instead of shipping.
Standard library only; the copy is a plain byte transfer, so repeated
runs produce byte-identical output.
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def check_chunk_crcs(data):
    """Walk every PNG chunk and verify its stored CRC32.

    Raises ValueError on a truncated chunk, a CRC mismatch, a missing
    IEND chunk, or trailing bytes after IEND. This catches corruption
    anywhere in the file, not only at the tail.
    """
    offset = len(PNG_SIGNATURE)
    saw_iend = False
    while offset < len(data):
        if offset + 8 > len(data):
            raise ValueError("entry.png ends inside a chunk header")
        (length,) = struct.unpack(">I", data[offset : offset + 4])
        chunk_type = data[offset + 4 : offset + 8]
        data_start = offset + 8
        data_end = data_start + length
        crc_end = data_end + 4
        if crc_end > len(data):
            raise ValueError(
                "entry.png chunk %s is truncated" % chunk_type.decode("ascii", "replace")
            )
        (stored_crc,) = struct.unpack(">I", data[data_end:crc_end])
        computed_crc = zlib.crc32(data[offset + 4 : data_end]) & 0xFFFFFFFF
        if computed_crc != stored_crc:
            raise ValueError(
                "entry.png chunk %s has a bad CRC (stored %08x, computed %08x)"
                % (chunk_type.decode("ascii", "replace"), stored_crc, computed_crc)
            )
        offset = crc_end
        if chunk_type == b"IEND":
            saw_iend = True
            break
    if not saw_iend:
        raise ValueError("entry.png has no IEND chunk")
    if offset != len(data):
        raise ValueError("entry.png has %d trailing bytes after IEND" % (len(data) - offset))


def check_png(path):
    """Return the sha256 of the file, raising ValueError if it is not
    a well-formed 1024x1024 PNG within the size cap."""
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk after the signature")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if not data.rstrip().endswith(b"IEND\xaeB`\x82"):
        raise ValueError("entry.png does not end with a complete IEND chunk")
    check_chunk_crcs(data)
    return hashlib.sha256(data).hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found beside main.py", file=sys.stderr)
        return 1
    digest = check_png(source)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")

    # Write atomically: copy to a temporary file in the same directory,
    # validate it there, then rename over the target with os.replace so
    # a reader never sees a half-written entry.png.
    tmp_target = target + ".tmp"
    try:
        shutil.copyfile(source, tmp_target)
        copied = check_png(tmp_target)
        if copied != digest:
            print("copied file digest mismatch", file=sys.stderr)
            return 1
        os.replace(tmp_target, target)
    finally:
        if os.path.exists(tmp_target):
            os.remove(tmp_target)

    size = os.path.getsize(target)
    print(
        "wrote %s %dx%d %d bytes sha256 %s"
        % (target, EXPECTED_WIDTH, EXPECTED_HEIGHT, size, copied)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

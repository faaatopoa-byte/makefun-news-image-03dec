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

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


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
    shutil.copyfile(source, target)

    copied = check_png(target)
    if copied != digest:
        print("copied file digest mismatch", file=sys.stderr)
        return 1
    print("wrote %s sha256 %s" % (target, copied))
    return 0


if __name__ == "__main__":
    sys.exit(main())

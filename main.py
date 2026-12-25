#!/usr/bin/env python3
"""Entry program: write the shopfront picture to /output/entry.png.

THE THUMB-STOPPER STUDIO (No. 112 on The Street) sells e-commerce main
images so bold that scrolling thumbs stop, so its shop is a giant
smartphone: the screen is the shop window, a hero product sits on a
pedestal under a spotlight between price-tag starbursts, and a shopping
cart waits by the door.

The picture itself is assets/entry.png (600x800), composed from the
image-model base art in assets/shopfront-base.webp by tools/compose.py,
which letters the shop name onto the sign and the number onto the plaque
beside the door. This program is standard-library only: it checks the
picture is a 600x800 PNG within the size gate, then copies it out.
"""

import binascii
import os
import shutil
import struct
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(ROOT, "assets", "entry.png")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1024 * 1024


def png_size(path):
    """Return (width, height) from a PNG file's IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    return struct.unpack(">II", header[16:24])


def check_whole_png(path):
    """Walk every PNG chunk, verifying lengths and CRCs, through IEND.

    The gate takes only a whole PNG, so a truncated or corrupted picture
    should fail here, loudly, rather than at grading time.
    """
    data = open(path, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG file")
    offset = 8
    seen_iend = False
    while offset + 8 <= len(data):
        (length,) = struct.unpack(">I", data[offset : offset + 4])
        kind = data[offset + 4 : offset + 8]
        end = offset + 8 + length
        if end + 4 > len(data):
            raise ValueError(f"{path} is truncated inside chunk {kind!r}")
        (crc,) = struct.unpack(">I", data[end : end + 4])
        if binascii.crc32(data[offset + 4 : end]) & 0xFFFFFFFF != crc:
            raise ValueError(f"{path} has a bad CRC in chunk {kind!r}")
        offset = end + 4
        if kind == b"IEND":
            seen_iend = True
            break
    if not seen_iend:
        raise ValueError(f"{path} has no IEND chunk")
    return len(data)


def main():
    width, height = png_size(SOURCE)
    if (width, height) != (600, 800):
        raise ValueError(f"entry picture is {width}x{height}, expected 600x800")
    size = check_whole_png(SOURCE)
    if size > MAX_BYTES:
        raise ValueError(f"entry picture is {size} bytes, over the 1 MiB gate")

    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT}: {width}x{height} PNG, {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

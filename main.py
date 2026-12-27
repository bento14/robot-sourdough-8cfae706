#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Writes exactly one image to /output/entry.png: a tiny earnest
cream-white kitchen robot dusted in flour, flour handprints on its
belly, proudly lifting overhead like a trophy a hilariously lopsided
sourdough loaf bigger than itself -- one side ballooned golden, the
other drooping into a sagging tail, a crooked ear flap sticking up.
Eyes squeezed shut in pride, one foot kicked up for balance on the
floury countertop. No text, no caption.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT = "/output/entry.png"

# Competition gate: /output/entry.png must be a whole PNG or JPEG,
# exactly 1024x1024 and at most 1 MiB. Verify before copying so a
# bad asset fails loudly here instead of scoring Valid = 0.
MAX_BYTES = 1_048_576
SIDE = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_gate(path: str) -> tuple[int, int, int]:
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != PNG_SIGNATURE or header[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a whole PNG (bad signature/IHDR)")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (SIDE, SIDE):
        raise SystemExit(f"entry.png is {width}x{height}, gate wants 1024x1024")
    return width, height, size


def main() -> None:
    width, height, size = check_gate(SOURCE)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT}: {width}x{height} PNG, {size} bytes")


if __name__ == "__main__":
    main()

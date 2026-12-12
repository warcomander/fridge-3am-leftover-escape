#!/usr/bin/env python3
"""Build entry.png for "One Image: The Fridge at 3 A.M." -- The Great Leftover Escape.

The source scene is square: leftover spaghetti has pried open its own
container on the top shelf and braided itself into a rope, while a
meatball with a flashlight and a broccoli lookout hold the line below.
The clock reads exactly 3. No crop: the vertical rope is the joke, and
cropping would cut either the escapee or the lookout team.

This script only re-encodes the source as a 1024x1024 palette PNG under
the 1 MiB gate, deterministically: same input, same output bytes.
"""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source.webp"
OUTPUT = HERE / "entry.png"

TARGET = 1024
MAX_BYTES = 1024 * 1024


def build() -> Path:
    with Image.open(SOURCE) as opened:
        # RGBA, not RGB: libimagequant quantizes an RGB input to a
        # single colour on this Pillow build (verified: 222-byte entry).
        image = opened.convert("RGBA")

    if image.size != (TARGET, TARGET):
        # Resize only, never crop: the rope runs the full height of the
        # frame and both shelves must survive at thumbnail size.
        image = image.resize((TARGET, TARGET), Image.LANCZOS)

    # An adaptive 256-colour palette keeps the bulb glow, the braided
    # rope and the flashlight cone clean at a fraction of the cap.
    try:
        palette = image.quantize(colors=256, method=Image.Quantize.LIBIMAGEQUANT)
    except Exception:
        palette = image.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
    palette.save(OUTPUT, format="PNG", optimize=True, compress_level=9)

    size = OUTPUT.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")

    print(f"entry.png: {TARGET}x{TARGET}, {size} bytes")
    return OUTPUT


if __name__ == "__main__":
    build()

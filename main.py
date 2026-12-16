#!/usr/bin/env python3
"""Snowman on His First Beach Job — make.fun entry.

Writes one square picture to the output directory as entry.png: a proud
snowman ice cream seller on a sunny beach whose own melting arm pours in a
perfect soft-serve swirl into a waffle cone held up by a tiny crab customer.
He gives a brave thumbs-up, pretending he is not melting, while a scoop is
missing from his belly and a puddle spreads under his cart.

The picture ships in this repository as cartoon.jpg (1024x1024, under the
1 MiB cap) and is copied byte for byte to the output path. Deterministic:
the same bytes on every run. No network, no input, no randomness.
"""

import os

IMAGE_FILE = "cartoon.jpg"
MAX_BYTES = 1_048_576


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_FILE)
    with open(src, "rb") as f:
        data = f.read()
    if not data:
        raise ValueError("cartoon.jpg is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"cartoon is {len(data)} bytes, over the {MAX_BYTES} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()

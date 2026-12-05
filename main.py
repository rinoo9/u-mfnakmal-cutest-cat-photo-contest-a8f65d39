#!/usr/bin/env python3
"""Cutest Cat Photo Contest - make.fun entry.

Writes one picture of a cat to /output/entry.png: a tiny orange tabby
kitten with huge amber eyes, one paw raised, sitting in a sunny window
beside a small succulent - cute first, charming second, warm throughout.

The picture ships in this repository as cat.jpg (a JPEG, 1024x1024,
186,007 bytes). This program copies it byte for byte to /output/entry.png
using only the Python standard library, so it runs anywhere Python 3
runs, needs no network and no third-party packages, and two runs produce
byte-identical output.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "cat.jpg")
    if not os.path.isfile(src):
        raise FileNotFoundError(f"cat.jpg not found: {src}")
    if os.path.getsize(src) == 0:
        raise ValueError(f"cat.jpg is empty: {src}")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()

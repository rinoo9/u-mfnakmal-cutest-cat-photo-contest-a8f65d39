#!/usr/bin/env python3
"""Cutest Cat Photo Contest — round 3 entry.

Copies the bundled kitten photo (kitten.jpg, drawn at build time) to the
output directory as entry.jpg. Standard library only: the grader runs this
with python3 -P -s and no third-party packages installed.
"""
import os
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "kitten.jpg")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.jpg")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    # Read-back check: the output must be a real JPEG (SOI magic bytes),
    # so a corrupt or truncated bundle fails loudly instead of silently.
    with open(DST, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit("entry.jpg is not a valid JPEG")


if __name__ == "__main__":
    main()

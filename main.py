"""Cutest Cat Photo Contest — round 2 entry.

Copies the kitten photo shipped with this repo (cat.jpg, a grey-and-white
kitten batting at a ball of red yarn) to the output directory as entry.png.
Pure standard library, deterministic: the same bytes every run.
"""

import os
import shutil

PHOTO_NAME = "cat.jpg"
ENTRY_NAME = "entry.png"


def entry_path():
    """Absolute path of the photo next to this script, wherever it is run from."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, PHOTO_NAME)


def output_path():
    """Where the graded entry goes: MAKEFUN_OUTPUT_DIR, or /output by default."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, ENTRY_NAME)


def main():
    src = entry_path()
    dst = output_path()
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    # Read-back check: the graded file must exist and hold the whole photo.
    assert os.path.isfile(dst), f"missing output {dst}"
    size = os.path.getsize(dst)
    assert size == os.path.getsize(src), "output size differs from photo"
    assert size > 0, "output is empty"
    print(f"wrote {size} bytes to {dst} (verified)")


if __name__ == "__main__":
    main()

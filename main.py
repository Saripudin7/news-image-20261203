#!/usr/bin/env python3
"""news-image-20261203 entrypoint.

Copies the pre-rendered infographic (entry.png, built by render.py with
Pillow at build time) into the output directory. Standard library only:
the grading sandbox has no network and no Pillow, so nothing is rendered
here. Deterministic: both runs write byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: {SOURCE} missing; run render.py first",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
